"""Phase 1A negative/regression tests for registry_contract + access_policy. No data access, no logging, no registry writes.
Run: python3 -m pytest -q -p no:cacheprovider data_contract/test_access_policy.py   (or: python3 data_contract/test_access_policy.py)"""
import hashlib, os, sys, itertools
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import registry_contract as rc
import access_policy as ap

HIST = '<V3_REPO>/registry/hypotheses.jsonl'
C40, T40, E64 = 'a' * 40, 'b' * 40, 'c' * 64
NOW = '2026-12-09T00:00:00Z'
REG_T, EXP_T = '2026-12-08T00:00:00Z', '2027-01-08T00:00:00Z'
ROLES_8 = {'Discovery': {'vision_5m': ['2026-02', '2026-03']}, 'Validation Holdout': {'vision_5m': ['2026-10'], 'quotes_1m': ['2026-12-05/2026-12-31']},
           'Final Confirmation': {'vision_5m': ['2026-11']}}


def reg(eid='E1', comp=8, roles=None, exp=EXP_T, **kw):
    return rc.make_registration(eid, comp, kw.get('commit', C40), kw.get('tree', T40), kw.get('entry', 'protocols/e1.py'), kw.get('env', E64),
                                roles if roles is not None else ROLES_8, REG_T, exp)


def ident(eid='E1', comp=8, commit=C40, tree=T40, entry='protocols/e1.py', env=E64):
    return ap.attest(eid, comp, commit, tree, entry, env)


def req(role='Validation Holdout', src='vision_5m', period=('2026-10',), purpose=None):
    return ap.AccessRequest(src, tuple(period), role, purpose)


def dec(records, identity=None, request=None, now=NOW):
    return ap.decide(identity or ident(), request or req(), records, now)


def deny(d, code):
    assert not d.allow and d.code == code, (d.allow, d.code, d.reason)


# ---- required negative cases --------------------------------------------------------------------------------------------------
def test_legacy_record_denied():
    legacy = {'id': 'E1', 'file': '/x', 'sha256': 'f' * 64, 'allowed_months': ['2026-10'], 'git_head': C40, 'registered_utc': REG_T}
    d = dec([legacy]); deny(d, 'LEGACY_RECORD'); assert d.record['line'] == 1 and len(d.record['record_sha256']) == 64


def test_legacy_invalid_allowed_months_denied():
    for am in ([''], ['none'], [], None):
        deny(dec([{'id': 'E1', 'file': '/x', 'sha256': 'f' * 64, 'allowed_months': am, 'git_head': C40, 'registered_utc': REG_T}]), 'LEGACY_RECORD')


def test_missing_or_invalid_role_denied():
    for r in (None, '', 'discovery', 'Admin', 5):
        deny(dec([reg()], request=req(role=r)), 'ROLE_MISSING_OR_INVALID')


def test_empty_or_invalid_period_denied():
    for p in ((), [''], ['none'], ['2026-13'], ['2026-1'], ['2026-10-01'], ['x'], [None], '2026-10', ['2026-10 ']):
        assert not dec([reg()], request=ap.AccessRequest('vision_5m', p, 'Validation Holdout')).allow, p
    for p in (['2026-12-32'], ['2026-02-30'], ['2026-10'], ['20261201'], ['0000-01-01']):
        assert not dec([reg()], request=ap.AccessRequest('quotes_1m', p, 'Validation Holdout')).allow, p
    deny(dec([reg()], request=ap.AccessRequest('unknown_src', ('2026-10',), 'Validation Holdout')), 'PERIOD_INVALID')


def test_protocol_identity_mismatch_denied():
    for kw in (dict(commit='d' * 40), dict(tree='d' * 40), dict(entry='protocols/other.py'), dict(env='d' * 64)):
        deny(dec([reg()], identity=ident(**kw)), 'PROTOCOL_MISMATCH')


def test_component_mismatch_denied():
    for c in range(1, 13):
        if c != 8: deny(dec([reg()], identity=ident(comp=c)), 'COMPONENT_MISMATCH')
    for c in (True, '8', 8.0, None): deny(dec([reg()], identity=ident(comp=c)), 'COMPONENT_MISMATCH')


def test_expired_denied():
    deny(dec([reg()], now=EXP_T), 'EXPIRED'); deny(dec([reg()], now='2027-06-01T00:00:00Z'), 'EXPIRED')
    assert dec([reg()], now='2027-01-07T23:59:59Z').allow


def test_revoked_denied():
    rev = rc.make_revocation('E1', '2026-12-08T12:00:00Z', 'test')
    deny(dec([reg(), rev]), 'REVOKED'); deny(dec([rev, reg()]), 'REVOKED')
    assert dec([reg(), rc.make_revocation('OTHER', '2026-12-08T12:00:00Z', 'x')]).allow


def test_validation_holdout_unauthorised_component_denied():
    for c in (5, 9, 11, 12, 7, 10, 1, 4):
        r = dict(reg(comp=8)); r['component'] = c  # forged registration for a component that is not allowed to hold the role
        deny(dec([r], identity=ident(comp=c), request=req('Validation Holdout')), 'REGISTRATION_INVALID')
    deny(dec([reg(comp=12, roles={'Strategy Development': {'vision_5m': ['2026-09']}})], identity=ident(comp=12), request=req('Validation Holdout')), 'MATRIX_DENIED')
    deny(dec([reg(comp=9, roles={'Economic Evaluation': {'vision_5m': ['2026-09']}})], identity=ident(comp=9), request=req('Validation Holdout')), 'MATRIX_DENIED')


def test_final_confirmation_unauthorised_component_denied():
    for c in (5, 9, 11, 12):
        d = dec([reg(comp=c, roles={list(rc.ACCESS_MATRIX[c])[0]: {'vision_5m': ['2026-09']}})], identity=ident(comp=c),
                request=req('Final Confirmation', period=('2026-09',)))
        assert not d.allow and d.code in ('MATRIX_DENIED', 'ROLE_NOT_AUTHORISED'), (c, d)
    r = dict(reg(comp=12, roles={'Strategy Development': {'vision_5m': ['2026-09']}})); r['roles'] = {'Final Confirmation': {'vision_5m': ['2026-11']}}
    deny(dec([r], identity=ident(comp=12), request=req('Final Confirmation', period=('2026-11',))), 'REGISTRATION_INVALID')


def test_exact_scope_allowed():
    d = dec([reg()]); assert d.allow and d.code == 'ALLOW' and d.record['id'] == 'E1' and d.record['line'] == 1
    assert dec([reg()], request=req('Discovery', period=('2026-02', '2026-03'))).allow
    assert dec([reg()], request=ap.AccessRequest('quotes_1m', ('2026-12-05',), 'Validation Holdout')).code == 'MANUALLY_LOCKED'


# ---- additional fail-closed cases ---------------------------------------------------------------------------------------------
def test_unattested_identity_denied():
    class Fake: experiment_id, component, commit, tree, entrypoint, env_sha256 = 'E1', 8, C40, T40, 'protocols/e1.py', E64
    for i in (Fake(), {'experiment_id': 'E1'}, 'E1', None, ap.VerifiedIdentity('E1', 8, C40, T40, 'protocols/e1.py', E64)):
        d = ap.decide(i, req(), [reg()], NOW); deny(d, 'IDENTITY_NOT_ATTESTED')


def test_not_registered_and_ambiguous():
    deny(dec([]), 'NOT_REGISTERED'); deny(dec([reg('OTHER')]), 'NOT_REGISTERED')
    deny(dec([reg(), reg()]), 'REGISTRATION_AMBIGUOUS')
    legacy = {'id': 'E1', 'file': '/x', 'sha256': 'f' * 64, 'allowed_months': ['2026-10'], 'git_head': C40, 'registered_utc': REG_T}
    deny(dec([legacy, reg()]), 'LEGACY_RECORD'); deny(dec([reg(), legacy]), 'LEGACY_RECORD')


def test_malformed_registry_fails_closed():
    recs = rc.parse_registry_text('{"id": "x"\n' + '{"a":1}\n[1]\n')
    assert [r.get('__malformed__') for r in recs if '__malformed__' in r] == [1, 3]
    deny(dec(recs + [reg()]), 'REGISTRY_MALFORMED'); deny(ap.decide(ident(), req(), 'nope', NOW), 'REGISTRY_UNREADABLE')


def test_invalid_registrations():
    base = dict(reg())
    def bad(**ch):
        r = dict(base); r.update(ch); return rc.validate_registration(r)
    assert not rc.validate_registration(base)
    for ch in (dict(component=13), dict(component=True), dict(id=''), dict(expires_utc='2026-12-08T00:00:00Z'), dict(expires_utc='tomorrow'),
               dict(roles={}), dict(roles={'Nope': {'vision_5m': ['2026-10']}}), dict(roles={'Discovery': {'vision_5m': ['none']}}),
               dict(roles={'Discovery': {'vision_5m': ['']}}), dict(roles={'Discovery': {'vision_5m': []}}), dict(roles={'Discovery': {'vision_5m': ['2026-10-01']}}),
               dict(roles={'Discovery': {'quotes_1m': ['2026-12']}}), dict(roles={'Discovery': {'bad_src': ['2026-10']}}),
               dict(protocol=dict(base['protocol'], commit='A' * 40)), dict(protocol=dict(base['protocol'], entrypoint='/abs.py')),
               dict(protocol=dict(base['protocol'], entrypoint='../x.py')), dict(protocol={'commit': C40}), dict(extra=1), dict(schema='v1')):
        assert bad(**ch), ch
    r = dict(base); r.pop('expires_utc'); assert rc.validate_registration(r)
    overlap = {'Discovery': {'vision_5m': ['2026-10']}, 'Validation Holdout': {'vision_5m': ['2026-10']}}
    assert any('two roles' in e for e in bad(roles=overlap))
    qover = {'Discovery': {'quotes_1m': ['2026-11-11/2026-11-20']}, 'Validation Holdout': {'quotes_1m': ['2026-11-20']}}
    assert any('two roles' in e for e in bad(roles=qover))


def test_bot_factory_only_for_conformance():
    r = reg(comp=11, roles={'Strategy Development': {'vision_5m': ['2026-09']}}); i = ident(comp=11)
    q = lambda purpose: req('Strategy Development', period=('2026-09',), purpose=purpose)
    deny(dec([r], identity=i, request=q(None)), 'PURPOSE_DENIED'); deny(dec([r], identity=i, request=q('optimisation')), 'PURPOSE_DENIED')
    assert dec([r], identity=i, request=q('conformance')).allow


def test_period_and_source_scope_is_exact():
    r = reg()
    deny(dec([r], request=req(period=('2026-10', '2026-11'))), 'PERIOD_NOT_AUTHORISED')
    deny(dec([r], request=req(src='vision_funding')), 'SOURCE_NOT_AUTHORISED')
    deny(dec([r], request=req('Discovery', period=('2026-10',))), 'PERIOD_NOT_AUTHORISED')
    deny(dec([r], request=req('Economic Evaluation')), 'MATRIX_DENIED')
    q = reg(roles={'Validation Holdout': {'quotes_1m': ['2026-11-11/2026-11-20']}})
    assert dec([q], request=ap.AccessRequest('quotes_1m', ('2026-11-11', '2026-11-20'), 'Validation Holdout')).allow
    deny(dec([q], request=ap.AccessRequest('quotes_1m', ('2026-11-21',), 'Validation Holdout')), 'PERIOD_NOT_AUTHORISED')
    deny(dec([q], request=ap.AccessRequest('quotes_1m', ('2026-12-05',), 'Validation Holdout')), 'MANUALLY_LOCKED')


def test_policy_has_no_filesystem_access():
    for f in ('registry_contract.py', 'access_policy.py'):
        s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f)).read()
        for bad in ('open(', 'import os', 'import sys', 'pathlib', 'subprocess', 'socket', 'time.time', 'datetime.now', 'getpass'):
            assert bad not in s, (f, bad)


# ---- historical registry: read-only backward compatibility -------------------------------------------------------------------
def _sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def test_historical_registry_unchanged_and_all_legacy_denied():
    before = (_sha(HIST), os.stat(HIST).st_mtime_ns)
    recs = rc.parse_registry_text(open(HIST).read())
    assert len(recs) == 7 and all(rc.classify(r) == 'legacy' for r in recs)
    for r in recs:
        for role in rc.ROLES:
            for src, per in (('vision_5m', ('2026-09',)), ('vision_funding', ('2026-08',)), ('vision_premium', ('2026-10',)), ('quotes_1m', ('2026-11-20',))):
                for comp in range(1, 13):
                    d = ap.decide(ident(eid=r['id'], comp=comp), ap.AccessRequest(src, per, role), recs, NOW)
                    assert not d.allow and d.code == 'LEGACY_RECORD'
    assert (_sha(HIST), os.stat(HIST).st_mtime_ns) == before


# ---- Phase 1A.1 hardening regression tests ----------------------------------------------------------------------------------
MONTH_ALIASES = ['2026-10\n', ' 2026-10', '2026-10 ', '\t2026-10', '\u0662\u0660\u0662\u0666-10', '\uff12\uff10\uff12\uff16-\uff11\uff10', '2026\u201110',
                 '2026-1', '2026/10', '2026-10-01', '2026-13', '2026-00', '0000-10', '+026-10', '2026-10\x00', '']
DAY_ALIASES = ['2026-11-12\n', ' 2026-11-12', '2026-11-12 ', '\u0662\u0660\u0662\u0666-11-12', '2026-\u0661\u0661-12', '\uff12\uff10\uff12\uff16-11-12',
               '2026-11-1', '2026-11-31', '2026-02-29', '2026-11-12/2026-11-13', '20261112', '2026-11-12\x00', '2026/11/12']


def test_future_registration_denied():
    far = reg(); far = dict(far, registered_utc='2027-12-01T00:00:00Z', expires_utc='2028-01-01T00:00:00Z')
    deny(dec([far]), 'NOT_YET_VALID')


def test_now_before_registration_denied_start_inclusive():
    deny(dec([reg()], now='2026-12-07T23:59:59Z'), 'NOT_YET_VALID'); deny(dec([reg()], now='2000-01-01T00:00:00Z'), 'NOT_YET_VALID')
    assert dec([reg()], now=REG_T).allow                      # start is inclusive


def test_expiry_boundary_remains_exclusive():
    deny(dec([reg()], now=EXP_T), 'EXPIRED'); assert dec([reg()], now='2027-01-07T23:59:59Z').allow


def test_clock_aliases_denied():
    for n in (NOW + '\n', ' ' + NOW, '2026-12-09T00:00:00+00:00', '2026-12-09t00:00:00z', '2026-12-09T00:00:00.5Z', '\u0662\u0660\u0662\u0666-12-09T00:00:00Z',
              '2026-12-09 00:00:00Z', None, 123, ''):
        deny(dec([reg()], now=n), 'BAD_CLOCK')


def test_period_aliases_denied_in_requests():
    for a in MONTH_ALIASES: deny(dec([reg()], request=ap.AccessRequest('vision_5m', (a,), 'Validation Holdout')), 'PERIOD_INVALID')
    q = reg(roles={'Validation Holdout': {'quotes_1m': ['2026-11-11/2026-11-20']}})
    for a in DAY_ALIASES: deny(dec([q], request=ap.AccessRequest('quotes_1m', (a,), 'Validation Holdout')), 'PERIOD_INVALID')
    assert dec([q], request=ap.AccessRequest('quotes_1m', ('2026-11-12',), 'Validation Holdout')).allow  # canonical form still works


def test_period_aliases_rejected_in_registrations():
    for a in MONTH_ALIASES: assert rc.auth_tokens_errors('vision_5m', [a]), a
    for a in [x for x in DAY_ALIASES if x != '2026-11-12/2026-11-13'] + ['2026-11-11/2026-11-20\n', '2026-11-11\n/2026-11-20', '2026-11-20/2026-11-11']:
        assert rc.auth_tokens_errors('quotes_1m', [a]), a
    assert not rc.auth_tokens_errors('quotes_1m', ['2026-11-11/2026-11-20', '2026-11-25']) and not rc.auth_tokens_errors('vision_5m', ['2026-10'])


def test_hash_aliases_denied():
    base = dict(reg()); ok = base['protocol']
    bad = ['a' * 39 + '\n', '\n' + 'a' * 39, ' ' + 'a' * 39, 'a' * 39 + ' ', 'A' * 40, 'a' * 39 + '\u0662', 'a' * 39 + '\uff11', 'a' * 41, 'a' * 39, '', None, 5]
    for field, good_len in (('commit', 40), ('tree', 40)):
        for b in bad: assert rc.validate_registration(dict(base, protocol=dict(ok, **{field: b}))), (field, b)
    for b in ['c' * 63 + '\n', ' ' + 'c' * 63, 'C' * 64, 'c' * 63 + '\u0662', 'c' * 65, 'c' * 63, '', None]:
        assert rc.validate_registration(dict(base, protocol=dict(ok, env_sha256=b))), b
    assert not rc.validate_registration(base)


def test_timestamp_aliases_rejected_in_registrations():
    base = dict(reg())
    for field in ('registered_utc', 'expires_utc'):
        for b in ('2026-12-08T00:00:00Z\n', ' 2026-12-08T00:00:00Z', '2026-12-08T00:00:00+00:00', '2026-12-08t00:00:00z', '\u0662\u0660\u0662\u0666-12-08T00:00:00Z', 5, None):
            assert rc.validate_registration(dict(base, **{field: b})), (field, b)


def test_policy_constants_are_immutable():
    import types
    for obj in (rc.ACCESS_MATRIX, rc.MANUALLY_LOCKED, rc.CONDITIONAL_PURPOSE): assert isinstance(obj, types.MappingProxyType)
    def blocked(fn):
        try: fn()
        except (TypeError, AttributeError): return True
        return False
    assert blocked(lambda: rc.ACCESS_MATRIX.__setitem__(12, frozenset({'Validation Holdout'})))
    assert blocked(lambda: rc.MANUALLY_LOCKED.__setitem__('quotes_1m', '2099-01-01'))
    assert blocked(lambda: rc.MANUALLY_LOCKED.clear()) and blocked(lambda: rc.ACCESS_MATRIX.pop(5)) and blocked(lambda: rc.CONDITIONAL_PURPOSE.clear())
    assert blocked(lambda: rc.ACCESS_MATRIX[5].add('Validation Holdout')) and blocked(lambda: rc.ACCESS_MATRIX[12].update({'Validation Holdout'}))
    assert rc.ACCESS_MATRIX[12] == frozenset({'Strategy Development'}) and rc.MANUALLY_LOCKED['quotes_1m'] == '2026-12-05'   # semantics preserved
    deny(dec([reg(comp=12, roles={'Strategy Development': {'vision_5m': ['2026-10']}})], identity=ident(comp=12), request=req('Validation Holdout')), 'MATRIX_DENIED')


def test_non_object_records_denied():
    for bad in (None, 1, 'x', [1], 3.5, True):
        deny(dec([reg(), bad]), 'REGISTRY_MALFORMED'); deny(dec([bad, reg()]), 'REGISTRY_MALFORMED')
    deny(dec(None), 'REGISTRY_UNREADABLE'); deny(dec('x'), 'REGISTRY_UNREADABLE'); deny(dec({'id': 'E1'}), 'REGISTRY_UNREADABLE')


def test_non_json_values_in_records_denied_explicitly():
    legacy = {'id': 'E1', 'file': '/x', 'sha256': 'f' * 64, 'allowed_months': ['2026-10'], 'git_head': C40, 'registered_utc': REG_T}
    for bad in (dict(legacy, x={1, 2}), dict(legacy, x=b'bytes'), dict(legacy, x=float('nan')), dict(legacy, x=float('inf')), {'id': 'E1', 1: 2},
                dict(legacy, x=object())):
        deny(dec([bad]), 'MALFORMED_INPUT')
    r = dict(reg()); r['roles'] = {'Validation Holdout': {'vision_5m': {'2026-10'}}}
    deny(dec([r]), 'MALFORMED_INPUT')


def test_unexpected_internal_errors_are_not_swallowed():
    orig = rc.validate_registration
    def boom(rec): raise RuntimeError('programming error')
    rc.validate_registration = boom
    try:
        try: dec([reg()]); raised = False
        except RuntimeError: raised = True
    finally:
        rc.validate_registration = orig
    assert raised and dec([reg()]).allow


def test_quotes_lock_boundary():
    q = reg(roles={'Validation Holdout': {'quotes_1m': ['2026-11-11/2026-12-04']}}); r = lambda *d: ap.AccessRequest('quotes_1m', tuple(d), 'Validation Holdout')
    assert dec([q], request=r('2026-12-04')).allow and dec([q], request=r('2026-11-11', '2026-12-04')).allow      # allowed only because authorised
    deny(dec([q], request=r('2026-12-05')), 'MANUALLY_LOCKED'); deny(dec([q], request=r('2026-12-06')), 'MANUALLY_LOCKED')
    deny(dec([q], request=r('2027-01-01')), 'MANUALLY_LOCKED'); deny(dec([q], request=r('2026-12-04', '2026-12-05')), 'MANUALLY_LOCKED')
    narrow = reg(roles={'Validation Holdout': {'quotes_1m': ['2026-11-11/2026-11-20']}})
    deny(dec([narrow], request=r('2026-12-04')), 'PERIOD_NOT_AUTHORISED')                                       # 12-04 is not a free pass
    wide = reg(roles={'Validation Holdout': {'quotes_1m': ['2026-12-05/2026-12-31']}})
    deny(dec([wide], request=r('2026-12-05')), 'MANUALLY_LOCKED')                                               # authorised but still locked


if __name__ == '__main__':
    n = f = 0
    for name, fn in sorted((k, v) for k, v in globals().items() if k.startswith('test_') and callable(v)):
        n += 1
        try: fn(); print('PASS', name)
        except Exception as e: f += 1; print('FAIL', name, repr(e)[:300])
    print('%d tests, %d failed' % (n, f)); sys.exit(1 if f else 0)
