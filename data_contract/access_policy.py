"""V3 fail-closed access policy (Phase 1A / 1A.1). PURE decision layer: no filesystem, no logging, no clock.

decide(identity, request, records, now_utc) -> Decision(allow, code, reason, record)
 - identity must be a VerifiedIdentity created by attest(). PHASE 1A LIMIT: inside one Python process attest() is NOT a security boundary
   (any code can call it). The real boundary will be the future broker, which builds identities from the OS process context and exports no
   attest() to clients. Plain dicts / caller-supplied strings are never identity.
 - now_utc is a TEST SEAM in Phase 1A, NOT a trusted clock. The future broker must pass its own clock and must never accept a time from a client.
 - Time validity: registered_utc <= now < expires_utc (start inclusive, expiry EXCLUSIVE). now < registered_utc or now >= expires_utc -> DENY.
 - records are the already-parsed registry lines (registry_contract.parse_registry_text). Legacy records never allow. Non-dict records -> DENY.
 - Failure boundary: EXPECTED malformed input (rc.MalformedInput: non-JSON values, unsupported types) -> explicit DENY 'MALFORMED_INPUT'.
   UNEXPECTED internal errors (programming errors) are NOT swallowed: they propagate. The future broker must treat any exception as DENY and log it.
Anything not explicitly allowed is DENY.
"""
from dataclasses import dataclass, field
import registry_contract as rc

_ATTEST = object()


@dataclass(frozen=True)
class VerifiedIdentity:
    experiment_id: str
    component: int
    commit: str
    tree: str
    entrypoint: str
    env_sha256: str
    _proof: object = field(default=None, repr=False, compare=False)


def attest(experiment_id, component, commit, tree, entrypoint, env_sha256):
    """Phase 1A stand-in for the broker's attestation. NOT forgery-resistant in-process; do not expose to clients (Phase 1B removes it)."""
    return VerifiedIdentity(experiment_id, component, commit, tree, entrypoint, env_sha256, _ATTEST)


@dataclass(frozen=True)
class AccessRequest:
    source: str
    period: tuple
    role: object = None
    purpose: object = None


@dataclass(frozen=True)
class Decision:
    allow: bool
    code: str
    reason: str
    record: object = None  # {'id','line','record_sha256'} of the registry record the decision rests on, or None


def _deny(code, reason, record=None):
    return Decision(False, code, reason, record)


def _ref(i, rec):
    return {'id': rec.get('id'), 'line': i + 1, 'record_sha256': rc.record_sha256(rec)}


def decide(identity, request, records, now_utc):
    try:
        return _decide(identity, request, records, now_utc)
    except rc.MalformedInput as e:
        return _deny('MALFORMED_INPUT', 'unsupported or non-JSON input: %s' % e)


def _decide(identity, request, records, now_utc):
    if not isinstance(identity, VerifiedIdentity) or identity._proof is not _ATTEST:
        return _deny('IDENTITY_NOT_ATTESTED', 'identity was not produced by attest() (caller-supplied identity is not proof)')
    if not isinstance(request, AccessRequest):
        return _deny('BAD_REQUEST', 'request is not an AccessRequest')
    try:
        now = rc.parse_ts(now_utc)
    except ValueError:
        return _deny('BAD_CLOCK', 'now_utc is not a canonical UTC timestamp')
    if request.role is None or request.role not in rc.ROLES:
        return _deny('ROLE_MISSING_OR_INVALID', 'period role is missing or not one of %s' % (list(rc.ROLES),))
    perr = rc.request_period_errors(request.source, request.period)
    if perr:
        return _deny('PERIOD_INVALID', '; '.join(perr))
    lock = rc.MANUALLY_LOCKED.get(request.source)
    if lock and any(rc._day(d) >= rc._day(lock) for d in request.period):
        return _deny('MANUALLY_LOCKED', '%s days >= %s need Emo\'s explicit manual decision and a code change (loader rule)' % (request.source, lock))
    if not isinstance(records, (list, tuple)):
        return _deny('REGISTRY_UNREADABLE', 'registry records are not a list')
    for r in records:
        if not isinstance(r, dict):
            return _deny('REGISTRY_MALFORMED', 'registry contains a non-object record (%s); fail closed' % type(r).__name__)
        if '__malformed__' in r:
            return _deny('REGISTRY_MALFORMED', 'registry has an unparseable line %s; fail closed' % r['__malformed__'])
    eid = identity.experiment_id
    mine = [(i, r) for i, r in enumerate(records) if r.get('id') == eid]
    if not mine:
        return _deny('NOT_REGISTERED', 'experiment %r is not registered' % (eid,))
    kinds = [(i, r, rc.classify(r)) for i, r in mine]
    for i, r, k in kinds:
        if k == 'legacy':
            return _deny('LEGACY_RECORD', 'legacy record has no role/protocol identity/component/expiry; legacy is evidence, never permission', _ref(i, r))
        if k == 'unknown':
            return _deny('RECORD_UNKNOWN', 'record with unknown schema/type for this experiment', _ref(i, r))
    regs = [(i, r) for i, r, k in kinds if k == 'registration']
    revs = [(i, r) for i, r, k in kinds if k == 'revocation']
    if revs:
        i, r = revs[0]
        errs = rc.validate_revocation(r)
        return _deny('REVOKED', 'experiment is revoked%s' % ('' if not errs else ' (revocation record also malformed: %s)' % '; '.join(errs)), _ref(i, r))
    if len(regs) != 1:
        return _deny('REGISTRATION_AMBIGUOUS', '%d registrations for one experiment id; ids are immutable' % len(regs), _ref(regs[1][0], regs[1][1]) if len(regs) > 1 else None)
    i, reg = regs[0]
    ref = _ref(i, reg)
    errs = rc.validate_registration(reg)
    if errs:
        return _deny('REGISTRATION_INVALID', '; '.join(errs), ref)
    p = reg['protocol']
    for k, mine_v in (('commit', identity.commit), ('tree', identity.tree), ('entrypoint', identity.entrypoint), ('env_sha256', identity.env_sha256)):
        if p[k] != mine_v:
            return _deny('PROTOCOL_MISMATCH', 'protocol identity field %s differs from the registered one' % k, ref)
    if type(identity.component) is not int or identity.component != reg['component']:
        return _deny('COMPONENT_MISMATCH', 'component %r is not the registered component %r' % (identity.component, reg['component']), ref)
    if now < rc.parse_ts(reg['registered_utc']):
        return _deny('NOT_YET_VALID', 'authorisation starts at %s' % reg['registered_utc'], ref)
    if now >= rc.parse_ts(reg['expires_utc']):
        return _deny('EXPIRED', 'authorisation expired at %s' % reg['expires_utc'], ref)
    if request.role not in rc.ACCESS_MATRIX.get(identity.component, frozenset()):
        return _deny('MATRIX_DENIED', 'component %s may not use role %s (access matrix)' % (identity.component, request.role), ref)
    need = rc.CONDITIONAL_PURPOSE.get((identity.component, request.role))
    if need and request.purpose != need:
        return _deny('PURPOSE_DENIED', 'component %s may use role %s only for purpose %r' % (identity.component, request.role, need), ref)
    granted = reg['roles'].get(request.role)
    if not granted:
        return _deny('ROLE_NOT_AUTHORISED', 'registration does not grant role %s' % request.role, ref)
    toks = granted.get(request.source)
    if not toks:
        return _deny('SOURCE_NOT_AUTHORISED', 'role %s is not granted for source %s' % (request.role, request.source), ref)
    out = [t for t in request.period if not rc.covers(request.source, toks, t)]
    if out:
        return _deny('PERIOD_NOT_AUTHORISED', 'periods %s are outside the authorised scope' % (out[:5],), ref)
    return Decision(True, 'ALLOW', 'exact experiment, protocol, component, role, source and period are authorised', ref)
