"""V3 registry contract v2 (Implementation Phase 1A). PURE: no filesystem, no network, no logging.

Extends the existing JSONL registry (registry/hypotheses.jsonl) WITHOUT a new table. Legacy records (no "schema" key:
{id,file,sha256,allowed_months,git_head,registered_utc}) stay as historical evidence and are NEVER interpreted as permission.

v2 record kinds (one JSON object per line, strict key sets, unknown keys are invalid):
  registration: {schema:"registry/v2", type:"registration", id, component:int 1..12,
                 protocol:{commit(40 hex), tree(40 hex), entrypoint(relative posix path), env_sha256(64 hex)},
                 roles:{<period role>:{<source>:[period tokens]}}, registered_utc, expires_utc}
  revocation:   {schema:"registry/v2", type:"revocation", id, revoked_utc, reason}
Period tokens: month sources (vision_*) -> "YYYY-MM"; quotes_1m -> "YYYY-MM-DD" or "YYYY-MM-DD/YYYY-MM-DD" (inclusive).
"" / "none" / empty lists are invalid. A period may not be authorised for two roles of the same registration/source.
"""
import calendar, hashlib, json, posixpath, re
from datetime import date, datetime
from types import MappingProxyType

SCHEMA = 'registry/v2'
ROLES = ('Discovery', 'Validation Holdout', 'Strategy Development', 'Economic Evaluation', 'Final Confirmation')
MONTH_SOURCES = ('vision_5m', 'vision_funding', 'vision_premium')
DAY_SOURCES = ('quotes_1m',)
SOURCES = MONTH_SOURCES + DAY_SOURCES
COMPONENTS = tuple(range(1, 13))
# Access matrix of docs/V3_BACKBONE_SPEC_DRAFT.md section 7 (real data only). Components not listed have NO raw-data access
# here (7 Calibration works on synthetic data; 10 sees results only; 1-4 and 6 are not period-role consumers).
ACCESS_MATRIX = MappingProxyType({  # read-only view: accidental mutation raises (rebinding the module attribute is NOT prevented)
    5: frozenset({'Discovery'}),
    8: frozenset({'Discovery', 'Validation Holdout', 'Final Confirmation'}),
    9: frozenset({'Economic Evaluation'}),
    11: frozenset({'Strategy Development'}),
    12: frozenset({'Strategy Development'}),
})
CONDITIONAL_PURPOSE = MappingProxyType({(11, 'Strategy Development'): 'conformance'})  # Bot Factory: Strategy Development only for Conformance
# Same rule as data_contract/loader.py: these days are never readable without Emo's explicit manual decision and a code change.
MANUALLY_LOCKED = MappingProxyType({'quotes_1m': '2026-12-05'})

# Strict canonical formats: ASCII only, FULL-string match (fullmatch; no '$'-before-newline), then a parse + exact round-trip check.
_A = re.ASCII
_MONTH = re.compile(r'[0-9]{4}-(0[1-9]|1[0-2])', _A)
_DAY = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', _A)
_TS = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z', _A)
_H40 = re.compile(r'[0-9a-f]{40}', _A)
_H64 = re.compile(r'[0-9a-f]{64}', _A)


class MalformedInput(ValueError):
    """EXPECTED failure: input that cannot be interpreted (non-JSON values, unsupported types). The policy turns it into an explicit DENY.
    Any other exception is an unexpected internal error: it is NOT swallowed (see access_policy.decide)."""
REG_KEYS = frozenset({'schema', 'type', 'id', 'component', 'protocol', 'roles', 'registered_utc', 'expires_utc'})
REV_KEYS = frozenset({'schema', 'type', 'id', 'revoked_utc', 'reason'})
PROTO_KEYS = frozenset({'commit', 'tree', 'entrypoint', 'env_sha256'})


def parse_ts(s):
    if not isinstance(s, str) or not _TS.fullmatch(s):
        raise ValueError('bad timestamp %r' % (s,))
    dt = datetime.strptime(s, '%Y-%m-%dT%H:%M:%SZ')
    if dt.strftime('%Y-%m-%dT%H:%M:%SZ') != s:
        raise ValueError('non-canonical timestamp %r' % (s,))
    return dt


def _day(s):
    if not isinstance(s, str) or not _DAY.fullmatch(s):
        raise ValueError('bad day %r' % (s,))
    d = date(int(s[:4]), int(s[5:7]), int(s[8:10]))
    if d.isoformat() != s:
        raise ValueError('non-canonical day %r' % (s,))
    return d


def token_interval(tok):
    """(first_day, last_day) of a month / day / day-range token; ValueError if invalid."""
    if not isinstance(tok, str):
        raise ValueError('period token must be a string')
    if _MONTH.fullmatch(tok):
        y, m = int(tok[:4]), int(tok[5:7])
        return date(y, m, 1), date(y, m, calendar.monthrange(y, m)[1])
    if _DAY.fullmatch(tok):
        d = _day(tok); return d, d
    if tok.count('/') == 1:
        a, b = (_day(x) for x in tok.split('/'))
        if a > b:
            raise ValueError('range start after end')
        return a, b
    raise ValueError('bad period token %r' % (tok,))


def auth_tokens_errors(source, tokens):
    if source not in SOURCES:
        return ['unknown source %r' % (source,)]
    if not isinstance(tokens, list) or not tokens:
        return ['%s: period list must be a non-empty list' % source]
    errs = []
    for t in tokens:
        try:
            token_interval(t)
        except ValueError as e:
            errs.append('%s: %s' % (source, e)); continue
        if source in MONTH_SOURCES and not _MONTH.fullmatch(t):
            errs.append('%s: only YYYY-MM tokens allowed, got %r' % (source, t))
        if source in DAY_SOURCES and _MONTH.fullmatch(t):
            errs.append('%s: only day or day-range tokens allowed, got %r' % (source, t))
    return errs


def request_period_errors(source, period):
    if source not in SOURCES:
        return ['unknown source %r' % (source,)]
    if not isinstance(period, (list, tuple)) or not period:
        return ['requested period is empty or not a list']
    errs = []
    for t in period:
        if not isinstance(t, str):
            errs.append('period item is not a string'); continue
        ok = _MONTH.fullmatch(t) if source in MONTH_SOURCES else _DAY.fullmatch(t)
        if not ok:
            errs.append('%s: invalid requested period item %r' % (source, t)); continue
        try:
            token_interval(t)  # real calendar date + exact canonical round trip
        except ValueError as e:
            errs.append(str(e))
    return errs


def covers(source, auth_tokens, req):
    """True iff the requested month (month sources, exact token) or day (quotes: inside a day/range token) is authorised."""
    if source in MONTH_SOURCES:
        return req in auth_tokens
    d = _day(req)
    return any(a <= d <= b for a, b in (token_interval(t) for t in auth_tokens))


def _overlap(t1, t2):
    a1, b1 = token_interval(t1); a2, b2 = token_interval(t2)
    return a1 <= b2 and a2 <= b1


def validate_registration(rec):
    """List of error strings; empty list == valid. Never raises on malformed input."""
    if not isinstance(rec, dict):
        return ['record is not an object']
    errs = []
    if set(rec) != REG_KEYS:
        return ['registration keys must be exactly %s (got %s)' % (sorted(REG_KEYS), sorted(map(str, rec)))]
    if rec['schema'] != SCHEMA or rec['type'] != 'registration':
        errs.append('schema/type mismatch')
    i = rec['id']
    if not isinstance(i, str) or not i or i != i.strip() or len(i) > 128:
        errs.append('id must be a non-empty trimmed string up to 128 chars')
    c = rec['component']
    if type(c) is not int or c not in COMPONENTS:
        errs.append('component must be an int 1..12')
    p = rec['protocol']
    if not isinstance(p, dict) or set(p) != PROTO_KEYS:
        errs.append('protocol must have exactly commit, tree, entrypoint, env_sha256')
    else:
        if not (isinstance(p['commit'], str) and _H40.fullmatch(p['commit'])): errs.append('protocol.commit must be 40 lowercase hex')
        if not (isinstance(p['tree'], str) and _H40.fullmatch(p['tree'])): errs.append('protocol.tree must be 40 lowercase hex')
        if not (isinstance(p['env_sha256'], str) and _H64.fullmatch(p['env_sha256'])): errs.append('protocol.env_sha256 must be 64 lowercase hex')
        e = p['entrypoint']
        if not (isinstance(e, str) and e and not e.startswith('/') and '\\' not in e and posixpath.normpath(e) == e and not e.startswith('..')):
            errs.append('protocol.entrypoint must be a normalised relative posix path')
    ts = {}
    for k in ('registered_utc', 'expires_utc'):
        try:
            ts[k] = parse_ts(rec[k])
        except ValueError as ex:
            errs.append('%s: %s' % (k, ex))
    if len(ts) == 2 and ts['expires_utc'] <= ts['registered_utc']:
        errs.append('expires_utc must be after registered_utc')
    roles = rec['roles']
    if not isinstance(roles, dict) or not roles:
        errs.append('roles must be a non-empty object')
    else:
        per_source = {}
        for role, srcs in roles.items():
            if role not in ROLES:
                errs.append('unknown period role %r' % (role,)); continue
            if not isinstance(srcs, dict) or not srcs:
                errs.append('role %s: sources must be a non-empty object' % role); continue
            if type(c) is int and role not in ACCESS_MATRIX.get(c, frozenset()):
                errs.append('access matrix: component %s may not hold role %s' % (c, role))
            for s, toks in srcs.items():
                te = auth_tokens_errors(s, toks)
                errs += ['role %s: %s' % (role, x) for x in te]
                if not te:
                    per_source.setdefault(s, []).append((role, toks))
        for s, lst in per_source.items():
            for x in range(len(lst)):
                for y in range(x + 1, len(lst)):
                    if any(_overlap(a, b) for a in lst[x][1] for b in lst[y][1]):
                        errs.append('%s: period authorised for two roles (%s, %s)' % (s, lst[x][0], lst[y][0]))
    return errs


def validate_revocation(rec):
    if not isinstance(rec, dict) or set(rec) != REV_KEYS:
        return ['revocation keys must be exactly %s' % sorted(REV_KEYS)]
    errs = []
    if rec['schema'] != SCHEMA or rec['type'] != 'revocation': errs.append('schema/type mismatch')
    if not isinstance(rec['id'], str) or not rec['id']: errs.append('id must be a non-empty string')
    if not isinstance(rec['reason'], str) or not rec['reason'].strip(): errs.append('reason must be non-empty')
    try: parse_ts(rec['revoked_utc'])
    except ValueError as ex: errs.append('revoked_utc: %s' % ex)
    return errs


def make_registration(id, component, commit, tree, entrypoint, env_sha256, roles, registered_utc, expires_utc):
    rec = dict(schema=SCHEMA, type='registration', id=id, component=component,
               protocol=dict(commit=commit, tree=tree, entrypoint=entrypoint, env_sha256=env_sha256),
               roles=roles, registered_utc=registered_utc, expires_utc=expires_utc)
    errs = validate_registration(rec)
    if errs: raise ValueError('; '.join(errs))
    return rec


def make_revocation(id, revoked_utc, reason):
    rec = dict(schema=SCHEMA, type='revocation', id=id, revoked_utc=revoked_utc, reason=reason)
    errs = validate_revocation(rec)
    if errs: raise ValueError('; '.join(errs))
    return rec


def record_sha256(rec):
    try:
        raw = json.dumps(rec, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False).encode('utf-8')
    except (TypeError, ValueError, UnicodeError, RecursionError) as e:
        raise MalformedInput('record is not canonical-JSON serialisable: %s' % type(e).__name__)
    return hashlib.sha256(raw).hexdigest()


def classify(rec):
    """'registration' | 'revocation' | 'legacy' (no schema key) | 'unknown'."""
    if not isinstance(rec, dict): return 'unknown'
    if 'schema' not in rec: return 'legacy'
    if rec.get('schema') == SCHEMA and rec.get('type') in ('registration', 'revocation'): return rec['type']
    return 'unknown'


def parse_registry_text(text):
    """Pure text -> list of records. A malformed non-blank line becomes {'__malformed__': line_no} (the policy denies on it)."""
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except ValueError:
            out.append({'__malformed__': n}); continue
        out.append(r if isinstance(r, dict) else {'__malformed__': n})
    return out
