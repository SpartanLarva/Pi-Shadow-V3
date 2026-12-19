"""V3 registry/ledger, registry/v3 (Phase 1B, step 1). PURE: no filesystem, no network, no clock (callers pass `now`).

Envelope (one canonical-JSON line per record):  {"seq":n,"prev":<hex64>,"ts":"...Z","rec":{...},"hash":<hex64>}
  hash = sha256(canonical({seq,prev,ts,rec})); prev of the first envelope = genesis_prev (sha256 of the frozen legacy prefix).
Record types: registration, revocation, launch, resume, exposure, close, release.
Claim = (experiment, role, [start,end) UTC) with source grants {source, ops, purpose, symbols}. claim_id = "<experiment_id>/c<N>"
(deterministic, unique; it is NOT an identity and grants nothing by itself - see resolve_claim).
Rules: R1 spent-role claim vs any exposure / any live spent claim (any source, any experiment); R2 exposure on a reusable role
vs a live spent claim; W1 spent claims do not overlap any other claim of the same experiment; W2 reusable claims may overlap.
Time-based transitions (expiry, lease lapse) are evaluated lazily from `now`; they never rewrite a CONSUMED claim.
SOURCE SEMANTICS (time unit / open_time / calc_time / event-vs-availability time, alignment) are deliberately NOT encoded here.
"""
import hashlib
import posixpath
import re
from datetime import datetime, timedelta

import registry_contract as rc
import strict_json as sj

SCHEMA = 'registry/v3'
OPS = ('READ', 'LIST', 'METADATA')
SPENT_ROLES = frozenset({'Validation Holdout', 'Economic Evaluation', 'Final Confirmation'})
REUSABLE_ROLES = frozenset({'Discovery', 'Strategy Development'})
assert SPENT_ROLES | REUSABLE_ROLES == frozenset(rc.ROLES) and not (SPENT_ROLES & REUSABLE_ROLES)

_A = re.ASCII
_ID = re.compile(r'[A-Za-z0-9._-]{1,64}', _A)
_REF = re.compile(r'[A-Za-z0-9-]{8,64}', _A)
_INV = re.compile(r'[0-9a-f]{32}', _A)
_UNIT = re.compile(r'pishadow-exp-[A-Za-z0-9._-]{1,120}\.service', _A)
_SYM = re.compile(r'[A-Z0-9]{2,20}', _A)
_PURPOSE = re.compile(r'[a-z_]{1,32}', _A)
_ARG = re.compile(r'[\x20-\x7e]{0,256}', _A)
_REASON = re.compile(r'[\x20-\x7e]{1,200}', _A)
_H40, _H64 = rc._H40, rc._H64

REG_KEYS = frozenset({'type', 'id', 'component', 'protocol', 'claims', 'max_lease_s', 'registered_utc', 'expires_utc'})
PROTO_KEYS = frozenset({'commit', 'tree', 'entrypoint', 'env_sha256', 'args'})
CLAIM_KEYS = frozenset({'claim_id', 'role', 'start', 'end', 'grants'})
GRANT_KEYS = frozenset({'source', 'ops', 'purpose', 'symbols'})
REV_KEYS = frozenset({'type', 'id', 'reason'})
LAUNCH_KEYS = frozenset({'type', 'id', 'launch_id', 'invocation_id', 'unit', 'lease_expires_utc'})
EXPO_KEYS = frozenset({'type', 'id', 'claim_id', 'source', 'op', 'symbol', 'start', 'end', 'corr_id'})
CLOSE_KEYS = frozenset({'type', 'id', 'launch_id', 'outcome'})
RELEASE_KEYS = frozenset({'type', 'id', 'claim_id'})
ENV_KEYS = frozenset({'seq', 'prev', 'ts', 'rec', 'hash'})
GENESIS_EMPTY = '0' * 64


class LedgerRuleError(Exception):
    """A record is invalid or not allowed in the current state. `code` is a stable machine-readable reason."""
    def __init__(self, code, reason):
        super().__init__('%s: %s' % (code, reason))
        self.code, self.reason = code, reason


def _bad(reason):
    return LedgerRuleError('BAD_RECORD', reason)


def parse_ts(s):
    try:
        return rc.parse_ts(s)
    except ValueError as e:
        raise _bad(str(e)) from None


def fmt_ts(dt):
    return dt.strftime('%Y-%m-%dT%H:%M:%SZ')


def _keys(d, keys, what):
    if not isinstance(d, dict) or set(d) != set(keys):
        raise _bad('%s: exact key set required' % what)


def _str(d, k, rx):
    v = d[k]
    if not isinstance(v, str) or not rx.fullmatch(v):
        raise _bad('bad %s' % k)
    return v


def _int(d, k, lo, hi):
    v = d[k]
    if type(v) is not int or not lo <= v <= hi:
        raise _bad('bad %s' % k)
    return v


def _overlap(a0, a1, b0, b1):
    return a0 < b1 and b0 < a1


def _merge(lst, s, e):
    out, placed = [], False
    for a, b in lst:
        if b < s or a > e:
            out.append((a, b))
        else:
            s, e = min(s, a), max(e, b)
    out.append((s, e))
    out.sort()
    return out


def _gaps(lst, s, e):
    gaps, cur = [], s
    for a, b in lst:
        if b <= cur:
            continue
        if a >= e:
            break
        if a > cur:
            gaps.append((cur, min(a, e)))
        cur = max(cur, b)
        if cur >= e:
            break
    if cur < e:
        gaps.append((cur, e))
    return gaps


class State:
    def __init__(self, genesis_prev=GENESIS_EMPTY):
        self.genesis = genesis_prev
        self.seq, self.head, self.last_ts = 0, genesis_prev, None
        self.exps, self.claims = {}, {}
        self.exposures = []            # merged (start,end) of ALL exposures, any role/experiment: permanent contamination
        self.claim_exposed = {}        # claim_id -> merged exposure intervals made through that claim
        self.units, self.launch_ids, self.invocations, self.corr_ids = {}, set(), set(), set()


def exp_state(exp, now):
    st = exp['state']
    if st in ('REVOKED', 'CLOSED_COMPLETE'):
        return st
    if now >= exp['expires']:
        return 'EXPIRED'
    if st == 'RUNNING' and now >= exp['launch']['lease_expires']:
        return 'LEASE_LAPSED'
    return st


def claim_live(state, c, now):
    s = c['state']
    if s == 'RELEASED':
        return False
    if s == 'CONSUMED':
        return True
    return exp_state(state.exps[c['exp']], now) not in ('EXPIRED', 'REVOKED', 'CLOSED_COMPLETE')


def _spent_conflict(state, s, e, now, skip_claim=None):
    for a, b in state.exposures:
        if _overlap(s, e, a, b):
            return 'overlaps an existing exposure'
    for c in state.claims.values():
        if c['claim_id'] != skip_claim and c['role'] in SPENT_ROLES and claim_live(state, c, now) and _overlap(s, e, c['start'], c['end']):
            return 'overlaps live spent claim %s' % c['claim_id']
    return None


# ----------------------------------------------------------------- record preparation (validate first, mutate only in closure)
def _prep_registration(st, now, rec):
    _keys(rec, REG_KEYS, 'registration')
    xid = _str(rec, 'id', _ID)
    if xid in st.exps:
        raise LedgerRuleError('DUPLICATE_ID', 'experiment id exists')
    comp = rec['component']
    if type(comp) is not int or comp not in rc.ACCESS_MATRIX:
        raise _bad('component has no raw-data access')
    allowed_roles = rc.ACCESS_MATRIX[comp]
    p = rec['protocol']
    _keys(p, PROTO_KEYS, 'protocol')
    _str(p, 'commit', _H40), _str(p, 'tree', _H40), _str(p, 'env_sha256', _H64)
    ep = p['entrypoint']
    if (not isinstance(ep, str) or not ep or ep != posixpath.normpath(ep) or ep.startswith('/') or ep.split('/')[0] == '..'
            or not re.fullmatch(r'[A-Za-z0-9._/-]{1,200}', ep, _A)):
        raise _bad('bad entrypoint')
    if not isinstance(p['args'], list) or len(p['args']) > 16 or any(not isinstance(a, str) or not _ARG.fullmatch(a) for a in p['args']):
        raise _bad('bad args')
    max_lease = _int(rec, 'max_lease_s', 60, 604800)
    if _str(rec, 'registered_utc', rc._TS) != fmt_ts(now):
        raise _bad('registered_utc must equal the ledger timestamp')
    expires = parse_ts(rec['expires_utc'])
    if _str(rec, 'expires_utc', rc._TS) and expires <= now:
        raise _bad('expires_utc must be after registration')
    claims_in = rec['claims']
    if not isinstance(claims_in, list) or not 1 <= len(claims_in) <= 16:
        raise _bad('claims: 1..16 required')
    claims = []
    for i, c in enumerate(claims_in):
        _keys(c, CLAIM_KEYS, 'claim')
        if c['claim_id'] != '%s/c%d' % (xid, i + 1):
            raise _bad('claim_id must be <id>/c<N> in order')
        role = c['role']
        if role not in allowed_roles:
            raise LedgerRuleError('MATRIX_DENIED', 'role not allowed for component')
        s, e = parse_ts(_str(c, 'start', rc._TS) and c['start']), parse_ts(_str(c, 'end', rc._TS) and c['end'])
        if s >= e:
            raise _bad('claim interval must have start < end')
        grants_in = c['grants']
        if not isinstance(grants_in, list) or not 1 <= len(grants_in) <= 4:
            raise _bad('grants: 1..4 required')
        grants = {}
        for g in grants_in:
            _keys(g, GRANT_KEYS, 'grant')
            src = g['source']
            if src not in rc.SOURCES or src in grants:
                raise _bad('unknown or duplicate source')
            ops = g['ops']
            if (not isinstance(ops, list) or not ops or ops != sorted(set(ops)) or any(o not in OPS for o in ops)):
                raise _bad('ops: sorted unique subset of READ/LIST/METADATA')
            pur = _str(g, 'purpose', _PURPOSE)
            cp = rc.CONDITIONAL_PURPOSE.get((comp, role))
            if cp is not None and pur != cp:
                raise LedgerRuleError('PURPOSE_DENIED', 'purpose must be %s' % cp)
            syms = g['symbols']
            if (not isinstance(syms, list) or not 1 <= len(syms) <= 2000 or syms != sorted(set(syms))
                    or any(not isinstance(x, str) or not _SYM.fullmatch(x) for x in syms)):
                raise _bad('symbols: 1..2000 sorted unique')
            lock = rc.MANUALLY_LOCKED.get(src)
            if lock is not None and e > parse_ts(lock + 'T00:00:00Z'):
                raise LedgerRuleError('MANUALLY_LOCKED', 'interval reaches a manually locked period')
            grants[src] = {'ops': tuple(ops), 'purpose': pur, 'symbols': frozenset(syms)}
        claims.append({'claim_id': c['claim_id'], 'exp': xid, 'role': role, 'start': s, 'end': e, 'grants': grants, 'state': 'DECLARED'})
    for i, c in enumerate(claims):
        if c['role'] in SPENT_ROLES:
            for j, o in enumerate(claims):
                if i != j and _overlap(c['start'], c['end'], o['start'], o['end']):
                    raise LedgerRuleError('HOLDOUT_CONFLICT', 'W1: spent claim overlaps another claim of the same experiment')
            why = _spent_conflict(st, c['start'], c['end'], now)
            if why:
                raise LedgerRuleError('HOLDOUT_CONFLICT', 'R1: ' + why)
    exp = {'id': xid, 'component': comp, 'registered': now, 'expires': expires, 'max_lease_s': max_lease, 'state': 'REGISTERED',
           'launch': None, 'claim_ids': [c['claim_id'] for c in claims]}

    def apply():
        st.exps[xid] = exp
        for c in claims:
            st.claims[c['claim_id']] = c
    return apply


def _exp_of(st, rec):
    xid = _str(rec, 'id', _ID)
    exp = st.exps.get(xid)
    if exp is None:
        raise LedgerRuleError('UNKNOWN_EXPERIMENT', 'unknown experiment')
    return exp


def _release_open_claims(st, exp):
    for cid in exp['claim_ids']:
        c = st.claims[cid]
        if c['state'] in ('DECLARED', 'RESERVED'):
            c['state'] = 'RELEASED'


def _prep_revocation(st, now, rec):
    _keys(rec, REV_KEYS, 'revocation')
    exp = _exp_of(st, rec)
    _str(rec, 'reason', _REASON)
    if exp['state'] not in ('REGISTERED', 'RUNNING', 'CLOSED_ABORTED'):
        raise LedgerRuleError('INVALID_TRANSITION', 'experiment is %s' % exp['state'])

    def apply():
        exp['state'] = 'REVOKED'
        _release_open_claims(st, exp)
    return apply


def _prep_launch(st, now, rec, kind):
    _keys(rec, LAUNCH_KEYS, kind)
    exp = _exp_of(st, rec)
    eff = exp_state(exp, now)
    if kind == 'launch' and eff != 'REGISTERED':
        raise LedgerRuleError('INVALID_TRANSITION', 'launch needs REGISTERED, experiment is %s' % eff)
    if kind == 'resume' and eff not in ('CLOSED_ABORTED', 'LEASE_LAPSED'):
        raise LedgerRuleError('INVALID_TRANSITION', 'resume needs CLOSED_ABORTED, experiment is %s' % eff)
    lid, inv, unit = _str(rec, 'launch_id', _REF), _str(rec, 'invocation_id', _INV), _str(rec, 'unit', _UNIT)
    if lid in st.launch_ids or inv in st.invocations or unit in st.units:
        raise LedgerRuleError('DUPLICATE_ID', 'launch_id/invocation_id/unit already used')
    lease = now + timedelta(seconds=min(exp['max_lease_s'], int((exp['expires'] - now).total_seconds())))
    if rec['lease_expires_utc'] != fmt_ts(lease):
        raise _bad('lease_expires_utc must equal ts + min(max_lease_s, time to expiry)')
    todo = []
    for cid in exp['claim_ids']:
        c = st.claims[cid]
        if c['state'] in ('DECLARED', 'RESERVED'):
            if c['role'] in SPENT_ROLES:
                why = _spent_conflict(st, c['start'], c['end'], now, skip_claim=cid)
                if why:
                    raise LedgerRuleError('HOLDOUT_CONFLICT', 'reservation: ' + why)
            todo.append(c)

    def apply():
        exp['state'] = 'RUNNING'
        exp['launch'] = {'launch_id': lid, 'invocation_id': inv, 'unit': unit, 'lease_expires': lease}
        st.launch_ids.add(lid), st.invocations.add(inv)
        st.units[unit] = (exp['id'], lid, inv)
        for c in todo:
            c['state'] = 'RESERVED'
    return apply


def _access(st, xid, claim_id, source, op, symbol, start, end, now):
    exp = st.exps.get(xid)
    if exp is None:
        raise LedgerRuleError('UNKNOWN_EXPERIMENT', 'unknown experiment')
    es = exp_state(exp, now)
    if es == 'LEASE_LAPSED':
        raise LedgerRuleError('LEASE_EXPIRED', 'lease expired')
    if es != 'RUNNING':
        raise LedgerRuleError('EXPERIMENT_CLOSED', 'experiment is %s' % es)
    c = st.claims.get(claim_id) if isinstance(claim_id, str) else None
    if c is None or c['exp'] != xid:
        raise LedgerRuleError('UNKNOWN_CLAIM', 'claim does not belong to this experiment')
    if c['state'] not in ('RESERVED', 'CONSUMED'):
        raise LedgerRuleError('INVALID_TRANSITION', 'claim is %s' % c['state'])
    g = c['grants'].get(source)
    if g is None or op not in g['ops'] or (symbol is not None and symbol not in g['symbols']):
        raise LedgerRuleError('NOT_AUTHORISED', 'source/op/symbol not granted by this claim')
    if not (c['start'] <= start < end <= c['end']):
        raise LedgerRuleError('OUT_OF_CLAIM', 'interval outside the claim')
    if c['role'] in REUSABLE_ROLES:
        for o in st.claims.values():
            if o['role'] in SPENT_ROLES and claim_live(st, o, now) and _overlap(start, end, o['start'], o['end']):
                raise LedgerRuleError('HOLDOUT_PERIOD_SPENT', 'interval overlaps live spent claim %s' % o['claim_id'])
    return c


def _prep_exposure(st, now, rec):
    _keys(rec, EXPO_KEYS, 'exposure')
    xid = _str(rec, 'id', _ID)
    corr = _str(rec, 'corr_id', _REF)
    if corr in st.corr_ids:
        raise LedgerRuleError('DUPLICATE_ID', 'corr_id already recorded')
    sym = rec['symbol']
    if sym is not None and (not isinstance(sym, str) or not _SYM.fullmatch(sym)):
        raise _bad('bad symbol')
    if rec['op'] not in OPS:
        raise _bad('bad op')
    s, e = parse_ts(_str(rec, 'start', rc._TS) and rec['start']), parse_ts(_str(rec, 'end', rc._TS) and rec['end'])
    c = _access(st, xid, rec['claim_id'], rec['source'], rec['op'], sym, s, e, now)

    def apply():
        st.corr_ids.add(corr)
        st.exposures = _merge(st.exposures, s, e)
        st.claim_exposed[c['claim_id']] = _merge(st.claim_exposed.get(c['claim_id'], []), s, e)
        if c['role'] in SPENT_ROLES:
            c['state'] = 'CONSUMED'
    return apply


def _prep_close(st, now, rec):
    _keys(rec, CLOSE_KEYS, 'close')
    exp = _exp_of(st, rec)
    if rec['outcome'] not in ('complete', 'aborted'):
        raise _bad('bad outcome')
    if exp['state'] != 'RUNNING' or exp['launch']['launch_id'] != _str(rec, 'launch_id', _REF):
        raise LedgerRuleError('INVALID_TRANSITION', 'close needs the RUNNING launch')
    out = rec['outcome']

    def apply():
        if out == 'complete':
            exp['state'] = 'CLOSED_COMPLETE'
            _release_open_claims(st, exp)
        else:
            exp['state'] = 'CLOSED_ABORTED'
    return apply


def _prep_release(st, now, rec):
    _keys(rec, RELEASE_KEYS, 'release')
    exp = _exp_of(st, rec)
    c = st.claims.get(rec['claim_id']) if isinstance(rec['claim_id'], str) else None
    if c is None or c['exp'] != exp['id']:
        raise LedgerRuleError('UNKNOWN_CLAIM', 'claim does not belong to this experiment')
    if c['state'] not in ('DECLARED', 'RESERVED'):
        raise LedgerRuleError('INVALID_TRANSITION', 'claim is %s' % c['state'])

    def apply():
        c['state'] = 'RELEASED'
    return apply


def prepare(st, now, rec):
    """Validate `rec` against `st` at time `now` and return a closure that applies it. Raises LedgerRuleError; never mutates."""
    t = rec.get('type') if isinstance(rec, dict) else None
    if t == 'registration':
        return _prep_registration(st, now, rec)
    if t == 'revocation':
        return _prep_revocation(st, now, rec)
    if t in ('launch', 'resume'):
        return _prep_launch(st, now, rec, t)
    if t == 'exposure':
        return _prep_exposure(st, now, rec)
    if t == 'close':
        return _prep_close(st, now, rec)
    if t == 'release':
        return _prep_release(st, now, rec)
    raise _bad('unknown record type')


# ----------------------------------------------------------------------------------------------------------- envelope / chain
def envelope_hash(seq, prev, ts, rec):
    return hashlib.sha256(sj.canonical({'seq': seq, 'prev': prev, 'ts': ts, 'rec': rec})).hexdigest()


def make_envelope(seq, prev, ts, rec):
    return {'seq': seq, 'prev': prev, 'ts': ts, 'rec': rec, 'hash': envelope_hash(seq, prev, ts, rec)}


MAX_LINE_BYTES = 1 << 20   # ONE limit for write and replay: a line (incl. its '\n') longer than this is never written, so every written line replays


def encode_line(env):
    b = sj.canonical(env) + b'\n'
    if len(b) > MAX_LINE_BYTES:
        raise LedgerRuleError('RECORD_TOO_LARGE', 'envelope line is %d bytes, limit %d' % (len(b), MAX_LINE_BYTES))
    return b


def parse_line(line):
    """`line` WITHOUT the trailing newline. Raises LedgerRuleError(BAD_RECORD/BAD_CHAIN)."""
    try:
        env = sj.parse_canonical(line, max_bytes=MAX_LINE_BYTES - 1)
    except sj.StrictJSONError as e:
        raise _bad('envelope: %s' % e) from None
    if set(env) != ENV_KEYS or type(env['seq']) is not int or env['seq'] < 1 or not isinstance(env['rec'], dict):
        raise _bad('envelope shape')
    if not isinstance(env['prev'], str) or not _H64.fullmatch(env['prev']) or not isinstance(env['hash'], str) or not _H64.fullmatch(env['hash']):
        raise _bad('envelope hashes')
    parse_ts(env['ts'])
    if envelope_hash(env['seq'], env['prev'], env['ts'], env['rec']) != env['hash']:
        raise LedgerRuleError('BAD_CHAIN', 'hash mismatch')
    return env


def apply_envelope(st, env):
    """Verify chain position + time monotonicity + rules, then apply. State is untouched if anything raises."""
    if env['seq'] != st.seq + 1 or env['prev'] != st.head:
        raise LedgerRuleError('BAD_CHAIN', 'seq/prev does not continue the chain')
    now = parse_ts(env['ts'])
    if st.last_ts is not None and now < st.last_ts:
        raise LedgerRuleError('CLOCK_REGRESSION', 'timestamp goes backwards')
    prepare(st, now, env['rec'])()
    st.seq, st.head, st.last_ts = env['seq'], env['hash'], now


# ------------------------------------------------------------------------------------------ broker-facing pure helpers
def find_launch(st, unit, invocation_id, now):
    """Experiment id from the LAUNCH RECORD matching the OS-attested unit instance; None if not a currently valid launch."""
    ent = st.units.get(unit)
    if ent is None or ent[2] != invocation_id:
        return None
    exp = st.exps[ent[0]]
    if exp['state'] != 'RUNNING' or exp['launch']['launch_id'] != ent[1] or exp_state(exp, now) != 'RUNNING':
        return None
    return exp['id']


def resolve_claim(st, experiment_id, claim_id, source, op, symbol, start, end, now):
    """Pure decision: ('ALLOW', claim) or (code, reason). `experiment_id` MUST come from find_launch(), never from the client."""
    try:
        s, e = parse_ts(start), parse_ts(end)
        if s >= e:
            return 'BAD_REQUEST', 'start must be before end'
        return 'ALLOW', _access(st, experiment_id, claim_id, source, op, symbol, s, e, now)
    except LedgerRuleError as ex:
        return ex.code, ex.reason


def uncovered(st, claim_id, start, end):
    """Sub-intervals of [start,end) not yet exposed through this claim (exposure records need only cover these)."""
    return _gaps(st.claim_exposed.get(claim_id, []), start, end)


# ------------------------------------------------------------------------------------------------------------- builders
def make_registration(xid, component, protocol, claims, max_lease_s, registered_utc, expires_utc):
    """claims: [{role, start, end, grants:[{source, ops, purpose, symbols}]}] -> record with deterministic claim_ids."""
    return {'type': 'registration', 'id': xid, 'component': component, 'protocol': protocol, 'max_lease_s': max_lease_s,
            'registered_utc': registered_utc, 'expires_utc': expires_utc,
            'claims': [dict(c, claim_id='%s/c%d' % (xid, i + 1)) for i, c in enumerate(claims)]}
