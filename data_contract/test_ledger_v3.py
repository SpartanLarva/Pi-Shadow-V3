"""Phase 1B step 1 tests: strict JSON, ledger rules/state machines, store (concurrency, crash/recovery, corruption).
Run: PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider data_contract/test_ledger_v3.py
Only temporary directories are written. The historical registry is read as BYTES (genesis prefix) and never modified."""
import hashlib
import json
import os
import signal
import subprocess
import sys
import threading
from datetime import datetime, timedelta

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ledger_store as ls  # noqa: E402
import ledger_v3 as lv  # noqa: E402
import strict_json as sj  # noqa: E402

ROOT = os.path.dirname(HERE)
HIST = os.path.join(ROOT, 'registry', 'hypotheses.jsonl')
HIST_SHA = '69dec0e8bcf642d78239977a599f9d6355df0426c6ee0498691b4eab43d75267'
T0 = datetime(2026, 12, 8, 12, 0, 0)
fmt = lv.fmt_ts
D = lambda s: datetime.strptime(s, '%Y-%m-%d')  # noqa: E731
PROTO = {'commit': 'a' * 40, 'tree': 'b' * 40, 'entrypoint': 'exp/run.py', 'env_sha256': 'c' * 64, 'args': []}


def claim(role='Validation Holdout', s='2026-09-01', e='2026-10-01', src='vision_5m', syms=('BTCUSDT',), ops=('READ',), purpose='validation'):
    return {'role': role, 'start': s + 'T00:00:00Z', 'end': e + 'T00:00:00Z',
            'grants': [{'source': src, 'ops': list(ops), 'purpose': purpose, 'symbols': list(syms)}]}


def reg(xid, claims=None, comp=8, now=T0, ttl_days=30, max_lease=3600):
    return lv.make_registration(xid, comp, dict(PROTO), claims or [claim()], max_lease, fmt(now), fmt(now + timedelta(days=ttl_days)))


def launch_rec(st, xid, n=1, now=T0, kind='launch'):
    exp = st.exps[xid]
    lease = now + timedelta(seconds=min(exp['max_lease_s'], int((exp['expires'] - now).total_seconds())))
    return {'type': kind, 'id': xid, 'launch_id': 'launch-%s-%d' % (xid, n), 'invocation_id': ('%032x' % (hash((xid, n)) & (2 ** 128 - 1))),
            'unit': 'pishadow-exp-%s-%d.service' % (xid, n), 'lease_expires_utc': fmt(lease)}


def expo(xid, cid, s, e, src='vision_5m', op='READ', sym='BTCUSDT', corr='corr-0001-aaaa'):
    return {'type': 'exposure', 'id': xid, 'claim_id': cid, 'source': src, 'op': op, 'symbol': sym,
            'start': s + 'T00:00:00Z', 'end': e + 'T00:00:00Z', 'corr_id': corr}


def ap(st, rec, now=T0):
    env = lv.make_envelope(st.seq + 1, st.head, fmt(now), rec)
    lv.apply_envelope(st, env)
    return env


def code_of(st, rec, now=T0):
    with pytest.raises(lv.LedgerRuleError) as ei:
        ap(st, rec, now)
    return ei.value.code


def running(st, xid, now=T0):
    ap(st, launch_rec(st, xid, now=now), now)


# ---------------------------------------------------------------------------------------------------------- strict JSON
@pytest.mark.parametrize('raw', [b'{"a":1,"a":2}', b'{"a":NaN}', b'{"a":Infinity}', b'{"a":-Infinity}', b'{"a":1.5}', b'{"a":1e3}',
                                 b'\xef\xbb\xbf{"a":1}', b'[1]', b'"x"', b'{"a":', b'\xff{"a":1}', b'{"a":' + b'[' * 20 + b']' * 20 + b'}'])
def test_strict_rejects(raw):
    with pytest.raises(sj.StrictJSONError):
        sj.parse(raw)


def test_strict_size_and_canonical():
    with pytest.raises(sj.StrictJSONError):
        sj.parse(b'{"a":"' + b'x' * 20000 + b'"}')
    assert sj.parse(b' { "a" : 1 } ') == {'a': 1}
    for raw in (b' {"a":1}', b'{"b":1,"a":2}', b'{"a": 1}', b'{"a":"\xc3\xa9"}', b'{"a":1}\n'):
        with pytest.raises(sj.StrictJSONError):
            sj.parse_canonical(raw)
    assert sj.parse_canonical(b'{"a":1,"b":[true,null]}') == {'a': 1, 'b': [True, None]}
    with pytest.raises(sj.StrictJSONError):
        sj.canonical({'a': float('nan')})


# -------------------------------------------------------------------------------------------------------- claim identity
def test_claim_ids_deterministic_and_validated():
    st = lv.State()
    r = reg('x1', [claim(), claim('Discovery', '2026-01-01', '2026-02-01')])
    assert [c['claim_id'] for c in r['claims']] == ['x1/c1', 'x1/c2']
    ap(st, r)
    bad = reg('x2')
    bad['claims'][0]['claim_id'] = 'x1/c1'
    assert code_of(st, bad) == 'BAD_RECORD'
    bad2 = reg('x3', [claim(), claim('Discovery', '2026-01-01', '2026-02-01')])
    bad2['claims'][0]['claim_id'], bad2['claims'][1]['claim_id'] = bad2['claims'][1]['claim_id'], bad2['claims'][0]['claim_id']
    assert code_of(st, bad2) == 'BAD_RECORD'
    assert code_of(st, reg('x1')) == 'DUPLICATE_ID'


def test_resolve_claim_uses_launch_identity_not_client():
    st = lv.State()
    ap(st, reg('a1'))
    ap(st, reg('b1', [claim('Discovery', '2026-01-01', '2026-02-01')], comp=5))
    la = launch_rec(st, 'a1')
    ap(st, la)
    assert lv.find_launch(st, la['unit'], la['invocation_id'], T0) == 'a1'
    assert lv.find_launch(st, la['unit'], '0' * 32, T0) is None
    assert lv.find_launch(st, 'pishadow-exp-zzz.service', la['invocation_id'], T0) is None
    assert lv.find_launch(st, la['unit'], la['invocation_id'], T0 + timedelta(seconds=3600)) is None   # lease over
    assert lv.find_launch(st, launch_rec(st, 'b1')['unit'], '0' * 32, T0) is None                     # b1 not launched
    s, e = '2026-09-02T00:00:00Z', '2026-09-03T00:00:00Z'
    assert lv.resolve_claim(st, 'a1', 'a1/c1', 'vision_5m', 'READ', 'BTCUSDT', s, e, T0)[0] == 'ALLOW'
    # a claim of another experiment is indistinguishable from an unknown one
    assert lv.resolve_claim(st, 'a1', 'b1/c1', 'vision_5m', 'READ', 'BTCUSDT', s, e, T0)[0] == 'UNKNOWN_CLAIM'
    assert lv.resolve_claim(st, 'a1', 'zz/c9', 'vision_5m', 'READ', 'BTCUSDT', s, e, T0)[0] == 'UNKNOWN_CLAIM'
    assert lv.resolve_claim(st, 'a1', 'a1/c1', 'vision_5m', 'READ', 'ETHUSDT', s, e, T0)[0] == 'NOT_AUTHORISED'
    assert lv.resolve_claim(st, 'a1', 'a1/c1', 'vision_5m', 'LIST', 'BTCUSDT', s, e, T0)[0] == 'NOT_AUTHORISED'
    assert lv.resolve_claim(st, 'a1', 'a1/c1', 'vision_funding', 'READ', 'BTCUSDT', s, e, T0)[0] == 'NOT_AUTHORISED'
    assert lv.resolve_claim(st, 'a1', 'a1/c1', 'vision_5m', 'READ', 'BTCUSDT', '2026-08-31T00:00:00Z', e, T0)[0] == 'OUT_OF_CLAIM'
    assert lv.resolve_claim(st, 'a1', 'a1/c1', 'vision_5m', 'READ', 'BTCUSDT', e, s, T0)[0] == 'BAD_REQUEST'
    assert lv.resolve_claim(st, 'a1', 'a1/c1', 'vision_5m', 'READ', 'BTCUSDT', 'x', e, T0)[0] == 'BAD_RECORD'
    assert lv.resolve_claim(st, 'a1', ['a1/c1'], 'vision_5m', 'READ', 'BTCUSDT', s, e, T0)[0] == 'UNKNOWN_CLAIM'
    assert lv.resolve_claim(st, 'b1', 'b1/c1', 'vision_5m', 'READ', 'BTCUSDT', s, e, T0)[0] == 'EXPERIMENT_CLOSED'  # not RUNNING


def test_overlapping_reusable_claims_selected_unambiguously():
    st = lv.State()
    r = reg('d1', [claim('Discovery', '2026-01-01', '2026-03-01', syms=('BTCUSDT',)), claim('Discovery', '2026-02-01', '2026-04-01', syms=('ETHUSDT',))])
    ap(st, r)
    running(st, 'd1')
    s, e = '2026-02-10T00:00:00Z', '2026-02-11T00:00:00Z'      # inside BOTH claims
    assert lv.resolve_claim(st, 'd1', 'd1/c1', 'vision_5m', 'READ', 'BTCUSDT', s, e, T0)[0] == 'ALLOW'
    assert lv.resolve_claim(st, 'd1', 'd1/c1', 'vision_5m', 'READ', 'ETHUSDT', s, e, T0)[0] == 'NOT_AUTHORISED'
    assert lv.resolve_claim(st, 'd1', 'd1/c2', 'vision_5m', 'READ', 'ETHUSDT', s, e, T0)[0] == 'ALLOW'
    assert lv.resolve_claim(st, 'd1', 'd1/c2', 'vision_5m', 'READ', 'BTCUSDT', s, e, T0)[0] == 'NOT_AUTHORISED'


# ----------------------------------------------------------------------------------------------------- registration rules
def test_registration_validation():
    st = lv.State()
    cases = []
    r = reg('v1'); r['extra'] = 1; cases.append(r)
    r = reg('v2', comp=7); cases.append(r)                                   # component without raw access
    r = reg('v3'); r['claims'][0]['role'] = 'Economic Evaluation'; cases.append(r)  # role not allowed for component 8
    r = reg('v4'); r['claims'][0]['start'], r['claims'][0]['end'] = r['claims'][0]['end'], r['claims'][0]['start']; cases.append(r)
    r = reg('v5'); r['claims'][0]['grants'][0]['ops'] = ['READ', 'LIST']; cases.append(r)   # not sorted
    r = reg('v6'); r['claims'][0]['grants'][0]['ops'] = ['AGGREGATE']; cases.append(r)
    r = reg('v7'); r['claims'][0]['grants'][0]['symbols'] = []; cases.append(r)
    r = reg('v8'); r['claims'][0]['grants'][0]['symbols'] = ['btc']; cases.append(r)
    r = reg('v9'); r['claims'][0]['grants'][0]['source'] = 'nope'; cases.append(r)
    r = reg('v10'); r['max_lease_s'] = 10; cases.append(r)
    r = reg('v11'); r['max_lease_s'] = True; cases.append(r)
    r = reg('v12'); r['registered_utc'] = fmt(T0 + timedelta(seconds=1)); cases.append(r)
    r = reg('v13'); r['expires_utc'] = fmt(T0); cases.append(r)
    r = reg('v14'); r['protocol']['entrypoint'] = '../x.py'; cases.append(r)
    r = reg('v15'); r['protocol']['commit'] = 'A' * 40; cases.append(r)
    r = reg('v16'); r['id'] = 'bad id'; cases.append(r)
    r = reg('v17'); r['claims'] = []; cases.append(r)
    r = reg('v18'); r['claims'][0]['grants'] = []; cases.append(r)
    r = reg('v19'); r['component'] = True; cases.append(r)
    r = reg('v20', [claim(src='quotes_1m', s='2026-12-04', e='2026-12-06')]); cases.append(r)  # reaches manually locked day
    r = reg('v21', [claim('Strategy Development', purpose='research')], comp=11); cases.append(r)  # conformance only
    for rec in cases:
        with pytest.raises(lv.LedgerRuleError):
            ap(st, rec)
    assert st.seq == 0 and not st.exps
    ap(st, reg('okq', [claim(src='quotes_1m', s='2026-12-03', e='2026-12-05')]))
    ap(st, reg('okc', [claim('Strategy Development', purpose='conformance')], comp=11))


def test_r1_conflicts_independent_of_source_and_experiment():
    st = lv.State()
    ap(st, reg('h1', [claim(src='vision_5m')]))
    assert code_of(st, reg('h2', [claim(src='vision_funding', s='2026-09-15', e='2026-09-16')])) == 'HOLDOUT_CONFLICT'
    assert code_of(st, reg('h3', [claim('Final Confirmation', s='2026-08-15', e='2026-09-02', src='vision_premium')])) == 'HOLDOUT_CONFLICT'
    assert code_of(st, reg('h4', [claim(s='2026-10-01', e='2026-11-01')], comp=9)) == 'MATRIX_DENIED'
    ap(st, reg('h5', [claim('Economic Evaluation', s='2026-10-01', e='2026-11-01', purpose='evaluation')], comp=9))   # adjacent: half-open OK


def test_w1_same_experiment_and_w2_reusable_overlap():
    st = lv.State()
    r = reg('w1', [claim('Validation Holdout', '2026-09-01', '2026-10-01'), claim('Discovery', '2026-09-15', '2026-09-20')])
    assert code_of(st, r) == 'HOLDOUT_CONFLICT'
    ap(st, reg('w2', [claim('Discovery', '2026-01-01', '2026-03-01'), claim('Discovery', '2026-02-01', '2026-04-01'),
                      claim('Validation Holdout', '2026-09-01', '2026-10-01')]))


def test_r2_reusable_exposure_vs_spent_claim_and_contamination():
    st = lv.State()
    ap(st, reg('s1', [claim()]))                       # spent claim DECLARED (not launched)
    ap(st, reg('d1', [claim('Discovery', '2026-08-15', '2026-09-15')], comp=5))
    running(st, 'd1')
    assert code_of(st, expo('d1', 'd1/c1', '2026-09-05', '2026-09-06')) == 'HOLDOUT_PERIOD_SPENT'
    ap(st, expo('d1', 'd1/c1', '2026-08-20', '2026-08-21'))      # outside the spent claim: fine
    # a Discovery exposure permanently contaminates: a spent claim over it is refused
    assert code_of(st, reg('s2', [claim('Final Confirmation', '2026-08-01', '2026-08-31')])) == 'HOLDOUT_CONFLICT'
    ap(st, reg('s3', [claim('Final Confirmation', '2026-08-22', '2026-08-31')]))


def test_launch_lease_and_uniqueness():
    st = lv.State()
    ap(st, reg('l1', ttl_days=30, max_lease=3600))
    bad = launch_rec(st, 'l1'); bad['lease_expires_utc'] = fmt(T0 + timedelta(hours=2))
    assert code_of(st, bad) == 'BAD_RECORD'
    la = launch_rec(st, 'l1')
    ap(st, la)
    assert st.exps['l1']['launch']['lease_expires'] == T0 + timedelta(seconds=3600)
    assert st.claims['l1/c1']['state'] == 'RESERVED'
    assert code_of(st, launch_rec(st, 'l1', 2)) == 'INVALID_TRANSITION'            # already RUNNING
    ap(st, reg('l2', [claim(s='2027-01-01', e='2027-02-01')]))
    dup = launch_rec(st, 'l2'); dup['unit'] = la['unit']
    assert code_of(st, dup) == 'DUPLICATE_ID'
    short = reg('l3', [claim(s='2027-03-01', e='2027-04-01')], ttl_days=0)
    short['expires_utc'] = fmt(T0 + timedelta(seconds=600))
    ap(st, short)
    l3 = launch_rec(st, 'l3')
    assert l3['lease_expires_utc'] == fmt(T0 + timedelta(seconds=600))               # capped by registration expiry
    ap(st, l3)


def test_exposure_validation_and_consumption():
    st = lv.State()
    ap(st, reg('e1'))
    assert code_of(st, expo('e1', 'e1/c1', '2026-09-02', '2026-09-03')) == 'EXPERIMENT_CLOSED'   # not launched
    running(st, 'e1')
    assert code_of(st, expo('e1', 'e1/c1', '2026-09-02', '2026-09-03', sym='ETHUSDT')) == 'NOT_AUTHORISED'
    assert code_of(st, expo('e1', 'e1/c1', '2026-09-02', '2026-09-03', op='METADATA')) == 'NOT_AUTHORISED'
    assert code_of(st, expo('e1', 'e1/c1', '2026-08-31', '2026-09-03')) == 'OUT_OF_CLAIM'
    assert code_of(st, expo('e1', 'e1/c1', '2026-09-03', '2026-09-03')) == 'OUT_OF_CLAIM'
    bad = expo('e1', 'e1/c1', '2026-09-02', '2026-09-03'); bad['x'] = 1
    assert code_of(st, bad) == 'BAD_RECORD'
    assert st.claims['e1/c1']['state'] == 'RESERVED'
    ap(st, expo('e1', 'e1/c1', '2026-09-02', '2026-09-03'))
    assert st.claims['e1/c1']['state'] == 'CONSUMED'
    assert code_of(st, expo('e1', 'e1/c1', '2026-09-04', '2026-09-05')) == 'DUPLICATE_ID'        # same corr_id
    ap(st, expo('e1', 'e1/c1', '2026-09-04', '2026-09-05', corr='corr-0002-aaaa'))
    assert st.exposures == [(D('2026-09-02'), D('2026-09-03')), (D('2026-09-04'), D('2026-09-05'))]


def test_consumed_period_never_reverts_close_revoke_expiry():
    st = lv.State()
    ap(st, reg('k1'))
    la = launch_rec(st, 'k1'); ap(st, la)
    ap(st, expo('k1', 'k1/c1', '2026-09-02', '2026-09-03'))
    ap(st, {'type': 'close', 'id': 'k1', 'launch_id': la['launch_id'], 'outcome': 'complete'})
    assert st.claims['k1/c1']['state'] == 'CONSUMED' and st.exps['k1']['state'] == 'CLOSED_COMPLETE'
    late = T0 + timedelta(days=400)
    assert code_of(st, reg('k2', now=late), late) == 'HOLDOUT_CONFLICT'                           # still spent long after expiry
    assert code_of(st, {'type': 'revocation', 'id': 'k1', 'reason': 'x'}) == 'INVALID_TRANSITION'
    assert code_of(st, launch_rec(st, 'k1', 2)) == 'INVALID_TRANSITION'
    # revoked experiment with a consumed claim: claim stays CONSUMED
    ap(st, reg('r1', [claim(s='2027-01-01', e='2027-02-01')]))
    lr = launch_rec(st, 'r1'); ap(st, lr)
    ap(st, expo('r1', 'r1/c1', '2027-01-02', '2027-01-03', corr='corr-0009-aaaa'))
    ap(st, {'type': 'revocation', 'id': 'r1', 'reason': 'test'})
    assert st.exps['r1']['state'] == 'REVOKED' and st.claims['r1/c1']['state'] == 'CONSUMED'
    assert code_of(st, reg('r2', [claim(s='2027-01-01', e='2027-02-01')])) == 'HOLDOUT_CONFLICT'


def test_revocation_release_expiry_free_unexposed_periods():
    st = lv.State()
    ap(st, reg('f1'))
    assert code_of(st, reg('f2')) == 'HOLDOUT_CONFLICT'
    ap(st, {'type': 'revocation', 'id': 'f1', 'reason': 'mistake'})
    assert st.claims['f1/c1']['state'] == 'RELEASED'
    ap(st, reg('f2'))
    assert code_of(st, {'type': 'release', 'id': 'f2', 'claim_id': 'f1/c1'}) == 'UNKNOWN_CLAIM'
    ap(st, {'type': 'release', 'id': 'f2', 'claim_id': 'f2/c1'})
    ap(st, reg('f3'))
    ap(st, reg('f4', [claim(s='2027-05-01', e='2027-06-01')]))
    late = T0 + timedelta(days=31)                                    # f3 and f4 expired unexposed -> interval free again (lazy)
    ap(st, reg('f5', now=late), late)
    ap(st, {'type': 'release', 'id': 'f5', 'claim_id': 'f5/c1'}, late)
    assert st.claims['f5/c1']['state'] == 'RELEASED'
    assert code_of(st, {'type': 'release', 'id': 'f5', 'claim_id': 'f5/c1'}, late) == 'INVALID_TRANSITION'


def test_lease_lapse_close_resume():
    st = lv.State()
    ap(st, reg('z1', max_lease=60))
    la = launch_rec(st, 'z1'); ap(st, la)
    ap(st, expo('z1', 'z1/c1', '2026-09-02', '2026-09-03'))
    late = T0 + timedelta(seconds=61)
    assert code_of(st, expo('z1', 'z1/c1', '2026-09-04', '2026-09-05', corr='corr-0002-aaaa'), late) == 'LEASE_EXPIRED'
    assert code_of(st, launch_rec(st, 'z1', 2, late), late) == 'INVALID_TRANSITION'                # launch is not resume
    rs = launch_rec(st, 'z1', 2, late, kind='resume'); ap(st, rs, late)
    assert st.exps['z1']['state'] == 'RUNNING' and st.claims['z1/c1']['state'] == 'CONSUMED'
    ap(st, expo('z1', 'z1/c1', '2026-09-04', '2026-09-05', corr='corr-0002-aaaa'), late)
    ap(st, {'type': 'close', 'id': 'z1', 'launch_id': rs['launch_id'], 'outcome': 'aborted'}, late)
    assert st.exps['z1']['state'] == 'CLOSED_ABORTED'
    assert code_of(st, {'type': 'close', 'id': 'z1', 'launch_id': rs['launch_id'], 'outcome': 'complete'}, late) == 'INVALID_TRANSITION'
    ap(st, launch_rec(st, 'z1', 3, late, kind='resume'), late)
    assert code_of(st, launch_rec(st, 'z1', 4, late, kind='resume'), late) == 'INVALID_TRANSITION'   # RUNNING, lease valid


def test_reservation_lapses_back_but_stays_blocking():
    st = lv.State()
    ap(st, reg('p1', max_lease=60))
    ap(st, launch_rec(st, 'p1'))
    late = T0 + timedelta(seconds=120)
    assert code_of(st, reg('p2', now=late), late) == 'HOLDOUT_CONFLICT'     # lapsed reservation w/o exposure still holds the period
    ap(st, launch_rec(st, 'p1', 2, late, kind='resume'), late)


# ----------------------------------------------------------------------------------------------------- envelope / chain
def test_chain_tamper_detection():
    st = lv.State()
    env = ap(st, reg('c1'))
    line = lv.encode_line(env)[:-1]
    assert lv.parse_line(line)['hash'] == env['hash']
    for mutate in (lambda e: dict(e, seq=2), lambda e: dict(e, ts='2026-12-08T12:00:01Z'), lambda e: dict(e, hash='0' * 64),
                   lambda e: dict(e, extra=1), lambda e: {k: v for k, v in e.items() if k != 'prev'}):
        with pytest.raises(lv.LedgerRuleError):
            lv.parse_line(sj.canonical(mutate(env)))
    with pytest.raises(lv.LedgerRuleError):
        lv.parse_line(b' ' + line)
    st2 = lv.State()
    with pytest.raises(lv.LedgerRuleError):
        lv.apply_envelope(st2, lv.make_envelope(2, st2.head, fmt(T0), reg('c1')))           # seq gap
    with pytest.raises(lv.LedgerRuleError):
        lv.apply_envelope(st2, lv.make_envelope(1, '1' * 64, fmt(T0), reg('c1')))           # wrong prev
    ap(st2, reg('c1'))
    with pytest.raises(lv.LedgerRuleError):
        ap(st2, reg('c2', [claim(s='2027-01-01', e='2027-02-01')], now=T0 - timedelta(seconds=1)), T0 - timedelta(seconds=1))


def test_failed_record_leaves_state_untouched():
    st = lv.State()
    ap(st, reg('t1'))
    before = (st.seq, st.head, dict(st.claims), list(st.exposures))
    with pytest.raises(lv.LedgerRuleError):
        ap(st, reg('t2'))
    assert (st.seq, st.head, dict(st.claims), list(st.exposures)) == before and 't2' not in st.exps


# --------------------------------------------------------------------------------------------------------------- store
def new_ledger(tmp_path, name='ledger.jsonl', **kw):
    return ls.Ledger(str(tmp_path / name), create=True, **kw)


def test_store_append_reopen_snapshot(tmp_path):
    led = new_ledger(tmp_path)
    e1 = led.append(reg('s1'), now=T0)
    e2 = led.append(reg('s2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    assert led.identity() == (2, e2['hash']) and e2['prev'] == e1['hash'] and e1['prev'] == '0' * 64
    st, tail = ls.load_state(led.path)
    assert (st.seq, st.head, tail) == (2, e2['hash'], b'')
    led2 = ls.Ledger(led.path)
    assert led2.identity() == (2, e2['hash'])
    with pytest.raises(lv.LedgerRuleError):
        led2.append(reg('s3'), now=T0)                       # conflicts with s1
    assert led2.identity() == (2, e2['hash'])
    with pytest.raises(ls.HeadMoved):
        led.append(reg('s4', [claim(s='2028-01-01', e='2028-02-01')]), now=T0, expect_head='f' * 64)
    # a handle sees what another handle appended
    e3 = led2.append(reg('s5', [claim(s='2029-01-01', e='2029-02-01')]), now=T0, expect_head=e2['hash'])
    assert led.refresh() == (3, e3['hash'])


def test_store_legacy_prefix_is_frozen_genesis(tmp_path):
    data = open(HIST, 'rb').read()
    assert hashlib.sha256(data).hexdigest() == HIST_SHA and len(data) == 2086 and data.endswith(b'\n')
    p = tmp_path / 'reg.jsonl'
    p.write_bytes(data)
    led = ls.Ledger(str(p), prefix_len=len(data), prefix_sha256=HIST_SHA)
    e = led.append(reg('g1'), now=T0)
    assert e['prev'] == HIST_SHA
    assert p.read_bytes()[:len(data)] == data
    led.close()
    for bad in (data[:-1] + b'X\n', data[:100] + data[101:] + b'\n', b''):
        q = tmp_path / 'bad.jsonl'
        q.write_bytes(bad)
        with pytest.raises(ls.LedgerDegraded):
            ls.Ledger(str(q), prefix_len=len(data), prefix_sha256=HIST_SHA)
    # a ledger WITHOUT the frozen prefix must not pass as one
    q = tmp_path / 'noprefix.jsonl'
    q.write_bytes(lv.encode_line(lv.make_envelope(1, '0' * 64, fmt(T0), reg('g2'))))
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(str(q), prefix_len=len(data), prefix_sha256=HIST_SHA)


def _three(tmp_path):
    led = new_ledger(tmp_path)
    envs = [led.append(reg('r%d' % i, [claim(s='2026-0%d-01' % (i + 1), e='2026-0%d-02' % (i + 1))]), now=T0) for i in range(3)]
    led.close()
    return str(tmp_path / 'ledger.jsonl'), envs


def test_recovery_truncated_at_every_byte_of_last_frame(tmp_path):
    path, envs = _three(tmp_path)
    full = open(path, 'rb').read()
    last = len(lv.encode_line(envs[2]))
    base = len(full) - last
    for cut in range(1, last):                               # includes the cut that removes only the final '\n'
        p = tmp_path / ('c%d.jsonl' % cut)
        p.write_bytes(full[:base + cut])
        led = ls.Ledger(str(p))
        assert led.identity() == (2, envs[1]['hash']), cut
        assert p.read_bytes() == full[:base], cut
        assert len(led.quarantined) == 1 and open(led.quarantined[0], 'rb').read() == full[base:base + cut]
        led.append(reg('after%d' % cut, [claim(s='2030-01-01', e='2030-02-01')]), now=T0)   # usable after recovery
        led.close()
    p = tmp_path / 'whole.jsonl'
    p.write_bytes(full)
    led = ls.Ledger(str(p))
    assert led.identity() == (3, envs[2]['hash']) and not led.quarantined


def test_snapshot_never_modifies_incomplete_tail(tmp_path):
    path, envs = _three(tmp_path)
    full = open(path, 'rb').read()
    open(path, 'wb').write(full[:-5])
    st, tail = ls.load_state(path)
    assert st.seq == 2 and len(tail) > 0 and open(path, 'rb').read() == full[:-5]


def test_complete_bad_record_degrades_without_repair(tmp_path):
    path, envs = _three(tmp_path)
    full = open(path, 'rb').read()
    lines = full.split(b'\n')[:-1]
    for idx in (0, 1, 2):                                    # first, middle, LAST complete line
        for kind in ('flip', 'garbage', 'blank'):
            ls_ = list(lines)
            if kind == 'flip':
                b = bytearray(ls_[idx]); b[40] ^= 1; ls_[idx] = bytes(b)
            elif kind == 'garbage':
                ls_[idx] = b'not json'
            else:
                ls_[idx] = b''
            blob = b'\n'.join(ls_) + b'\n'
            p = tmp_path / ('d%d%s.jsonl' % (idx, kind))
            p.write_bytes(blob)
            with pytest.raises(ls.LedgerDegraded):
                ls.Ledger(str(p))
            assert p.read_bytes() == blob                    # never truncated or rewritten
    # duplicate record (replayed line) breaks the chain
    p = tmp_path / 'dup.jsonl'
    p.write_bytes(full + lines[2] + b'\n')
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(str(p))
    # a handle that goes bad while open degrades and refuses appends
    led = ls.Ledger(path)
    open(path, 'ab').write(b'garbage line\n')
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('zzz', [claim(s='2031-01-01', e='2031-02-01')]), now=T0)
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('zzy', [claim(s='2032-01-01', e='2032-02-01')]), now=T0)
    assert led.degraded


def test_file_replaced_or_shrunk_degrades(tmp_path):
    path, envs = _three(tmp_path)
    led = ls.Ledger(path)
    os.truncate(path, 10)
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('q1', [claim(s='2031-01-01', e='2031-02-01')]), now=T0)


def test_clock_regression_rejected(tmp_path):
    led = new_ledger(tmp_path)
    led.append(reg('t1'), now=T0)
    with pytest.raises(lv.LedgerRuleError) as ei:
        led.append(reg('t2', [claim(s='2027-01-01', e='2027-02-01')], now=T0 - timedelta(seconds=5)), now=T0 - timedelta(seconds=5))
    assert ei.value.code == 'CLOCK_REGRESSION'


def test_exposure_coalescing(tmp_path):
    led = new_ledger(tmp_path)
    led.append(reg('co', [claim('Discovery', '2026-01-01', '2026-03-01')], comp=5), now=T0)
    la = launch_rec(led.state, 'co')
    led.append(la, now=T0)
    head, envs = led.expose(expo('co', 'co/c1', '2026-01-01', '2026-01-10'), now=T0)
    assert len(envs) == 1
    head, envs = led.expose(expo('co', 'co/c1', '2026-01-05', '2026-01-15', corr='corr-0002-aaaa'), now=T0)
    assert len(envs) == 1 and envs[0]['rec']['start'] == '2026-01-10T00:00:00Z' and envs[0]['rec']['end'] == '2026-01-15T00:00:00Z'
    seq = led.state.seq
    head, envs = led.expose(expo('co', 'co/c1', '2026-01-02', '2026-01-12', corr='corr-0003-aaaa'), now=T0)
    assert envs == [] and led.state.seq == seq               # already covered: nothing written, still validated
    with pytest.raises(lv.LedgerRuleError):
        led.expose(expo('co', 'co/c1', '2026-01-02', '2026-01-12', sym='ETHUSDT', corr='corr-0004-aaaa'), now=T0)
    head, envs = led.expose(expo('co', 'co/c1', '2026-01-08', '2026-01-20', corr='corr-0005-aaaa'), now=T0)
    assert len(envs) == 1 and led.state.exposures == [(D('2026-01-01'), D('2026-01-20'))]


# ------------------------------------------------------------------------------------------------------------ concurrency
def test_concurrent_threads_exactly_one_winner(tmp_path):
    path = str(tmp_path / 'ledger.jsonl')
    ls.Ledger(path, create=True).close()
    results, lock = [], threading.Lock()
    srcs = ['vision_5m', 'vision_funding', 'vision_premium', 'quotes_1m']

    def worker(i):
        led = ls.Ledger(path)
        try:
            led.append(reg('t%d' % i, [claim(src=srcs[i % 4], s='2026-09-01', e='2026-09-20')]), now=T0)
            r = 'ok'
        except lv.LedgerRuleError as e:
            r = e.code
        with lock:
            results.append(r)
    th = [threading.Thread(target=worker, args=(i,)) for i in range(16)]
    [t.start() for t in th]
    [t.join() for t in th]
    assert results.count('ok') == 1 and results.count('HOLDOUT_CONFLICT') == 15
    st, tail = ls.load_state(path)
    assert st.seq == 1 and tail == b''


WORKER = r'''
import sys, json
sys.path.insert(0, sys.argv[1])
import ledger_store as ls, ledger_v3 as lv
from datetime import datetime
a = json.loads(sys.argv[2])
T0 = datetime(2026, 12, 8, 12, 0, 0)
led = ls.Ledger(a['path'])
out = []
for rec in a['recs']:
    try:
        led.append(rec, now=T0); out.append('ok')
    except lv.LedgerRuleError as e:
        out.append(e.code)
print(json.dumps(out))
'''


def test_concurrent_processes_atomic_reservation_and_chain(tmp_path):
    path = str(tmp_path / 'ledger.jsonl')
    ls.Ledger(path, create=True).close()
    procs, plan = [], []
    for w in range(6):
        recs = [reg('w%d-hold' % w, [claim(s='2026-09-01', e='2026-10-01', src=['vision_5m', 'vision_funding', 'vision_premium'][w % 3])])]
        for j in range(8):    # disjoint spent claims: each worker its own month range -> must ALL succeed
            y = 2030 + w
            recs.append(reg('w%d-n%d' % (w, j), [claim(s='%d-%02d-01' % (y, j + 1), e='%d-%02d-28' % (y, j + 1))]))
        plan.append(recs)
        procs.append(subprocess.Popen([sys.executable, '-I', '-c', WORKER, HERE, json.dumps({'path': path, 'recs': recs})], stdout=subprocess.PIPE))
    outs = [json.loads(p.communicate(timeout=120)[0]) for p in procs]
    assert all(p.returncode == 0 for p in procs)
    flat_hold = [o[0] for o in outs]
    assert flat_hold.count('ok') == 1 and flat_hold.count('HOLDOUT_CONFLICT') == 5
    assert all(x == 'ok' for o in outs for x in o[1:])
    st, tail = ls.load_state(path)
    assert tail == b'' and st.seq == 1 + 6 * 8
    lines = open(path, 'rb').read().split(b'\n')[:-1]
    prev = '0' * 64
    for i, ln in enumerate(lines, 1):
        e = lv.parse_line(ln)
        assert e['seq'] == i and e['prev'] == prev
        prev = e['hash']
    assert prev == st.head


# ------------------------------------------------------------------------------------------------- purity / compatibility
def test_pure_modules_do_no_io():
    import ast
    for name in ('ledger_v3.py', 'strict_json.py'):
        tree = ast.parse(open(os.path.join(HERE, name)).read())
        mods = {n.names[0].name.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.Import)}
        mods |= {n.module.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
        assert not mods & {'os', 'sys', 'time', 'socket', 'subprocess', 'pathlib', 'shutil', 'fcntl', 'threading', 'logging'}, (name, mods)
        calls = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
        assert not calls & {'open', 'print', 'exec', 'eval', '__import__'}, (name, calls)
        src = open(os.path.join(HERE, name)).read()
        assert 'now()' not in src and 'utcnow' not in src


def test_historical_files_untouched():
    assert hashlib.sha256(open(HIST, 'rb').read()).hexdigest() == HIST_SHA
    assert hashlib.sha256(open(os.path.join(ROOT, 'registry', 'access_log.jsonl'), 'rb').read()).hexdigest().startswith('17c854c9')
    assert hashlib.sha256(open(os.path.join(HERE, 'loader.py'), 'rb').read()).hexdigest().startswith('b5967ea0')


# ======================================================================================= review fixes (Phase 1B, round 2)
def _only_fd(fd, fn_name, impl):
    """Patch os.<fn_name> so it misbehaves ONLY for the ledger fd (markers/quarantine use other fds)."""
    real = getattr(os, fn_name)

    def wrapper(f, *a):
        return impl(real, f, *a) if f == fd else real(f, *a)
    return wrapper


def _bad_fsync(real, f, *a):
    raise OSError(5, 'injected fsync failure')


def _bad_trunc(real, f, *a):
    raise OSError(5, 'injected ftruncate failure')


def _two(tmp_path):
    led = new_ledger(tmp_path)
    led.append(reg('u1'), now=T0)
    return led


def test_uncertain_landed_survives_restart_and_recovers(tmp_path, monkeypatch):
    """pwrite OK, fsync fails, ftruncate fails: the line may be on disk. A NEW handle must refuse; recovery proves LANDED."""
    led = _two(tmp_path)
    path = led.path
    monkeypatch.setattr(os, 'fsync', _only_fd(led.fd, 'fsync', _bad_fsync))
    monkeypatch.setattr(os, 'ftruncate', _only_fd(led.fd, 'ftruncate', _bad_trunc))
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('u2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    monkeypatch.undo()
    assert os.path.exists(path + '.uncertain')
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(path)                                      # restart: refuses, no ALLOW on uncertain state
    with pytest.raises(ls.LedgerDegraded):
        ls.load_state(path)
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('u3', [claim(s='2028-01-01', e='2028-02-01')]), now=T0)
    assert ls.recover_uncertain(path) == 'LANDED'
    assert not os.path.exists(path + '.uncertain') and len([f for f in os.listdir(tmp_path) if '.uncertain.resolved.' in f]) == 1
    led2 = ls.Ledger(path)
    assert led2.identity()[0] == 2 and 'u2' in led2.state.exps
    led2.append(reg('u3', [claim(s='2028-01-01', e='2028-02-01')]), now=T0)
    with pytest.raises(ls.LedgerDegraded):
        ls.recover_uncertain(path)                           # nothing left to recover


def test_uncertain_absent_and_partial_tail(tmp_path, monkeypatch):
    led = _two(tmp_path)
    path = led.path
    before = open(path, 'rb').read()
    real = os.pwrite

    def half(f, data, off):
        if f == led.fd:
            real(f, bytes(data[:7]), off)
            raise OSError(28, 'disk full')
        return real(f, data, off)
    monkeypatch.setattr(os, 'pwrite', half)
    monkeypatch.setattr(os, 'ftruncate', _only_fd(led.fd, 'ftruncate', _bad_trunc))
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('u2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    monkeypatch.undo()
    assert open(path, 'rb').read() == before + open(path, 'rb').read()[len(before):] and len(open(path, 'rb').read()) == len(before) + 7
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(path)
    assert ls.recover_uncertain(path) == 'ABSENT'
    assert open(path, 'rb').read() == before                  # partial tail removed...
    q = [f for f in os.listdir(tmp_path) if '.quarantine.' in f]
    assert len(q) == 1 and len(open(os.path.join(tmp_path, q[0]), 'rb').read()) == 7   # ...but kept as evidence
    led2 = ls.Ledger(path)
    assert led2.identity()[0] == 1
    # clean absent (nothing written, rollback worked): marker still forces explicit recovery
    monkeypatch.setattr(os, 'pwrite', _only_fd(led2.fd, 'pwrite', lambda r, f, d, o: (_ for _ in ()).throw(OSError(5, 'x'))))
    with pytest.raises(ls.LedgerDegraded):
        led2.append(reg('u9', [claim(s='2029-01-01', e='2029-02-01')]), now=T0)
    monkeypatch.undo()
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(path)
    assert ls.recover_uncertain(path) == 'ABSENT'
    assert ls.Ledger(path).identity()[0] == 1


def test_uncertain_unresolvable_stays_degraded(tmp_path, monkeypatch):
    led = _two(tmp_path)
    path = led.path
    monkeypatch.setattr(os, 'fsync', _only_fd(led.fd, 'fsync', _bad_fsync))
    monkeypatch.setattr(os, 'ftruncate', _only_fd(led.fd, 'ftruncate', _bad_trunc))
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('u2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    monkeypatch.undo()
    data = open(path, 'rb').read()
    first = data.index(b'\n') + 1
    open(path, 'wb').write(data[:first // 2])                # cut INSIDE record 1: the file proves neither the old head nor the attempted line
    with pytest.raises(ls.LedgerDegraded):
        ls.recover_uncertain(path)
    assert os.path.exists(path + '.uncertain')               # marker kept
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(path)


def test_pwrite_zero_is_failure_not_endless_loop(tmp_path, monkeypatch):
    led = _two(tmp_path)
    monkeypatch.setattr(os, 'pwrite', _only_fd(led.fd, 'pwrite', lambda r, f, d, o: 0))
    signal.alarm(20)
    try:
        with pytest.raises(ls.LedgerDegraded):
            led.append(reg('z2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    finally:
        signal.alarm(0)
    monkeypatch.undo()
    assert os.path.exists(led.path + '.uncertain')


def test_short_writes_still_complete(tmp_path, monkeypatch):
    led = new_ledger(tmp_path)
    real = os.pwrite
    monkeypatch.setattr(os, 'pwrite', lambda f, d, o: real(f, bytes(d[:3]), o))
    e = led.append(reg('sw1'), now=T0)
    monkeypatch.undo()
    st, tail = ls.load_state(led.path)
    assert st.head == e['hash'] and tail == b''


def test_quarantine_write_all_and_evidence_kept_on_failure(tmp_path, monkeypatch):
    path, envs = _three(tmp_path)
    full = open(path, 'rb').read()
    cut = full[:-9]
    tailbytes = cut[len(full) - len(lv.encode_line(envs[2])):]
    # (a) short writes: quarantine must still contain ALL tail bytes
    p = tmp_path / 'a.jsonl'
    p.write_bytes(cut)
    real = os.pwrite
    monkeypatch.setattr(os, 'pwrite', lambda f, d, o: real(f, bytes(d[:5]), o))
    led = ls.Ledger(str(p))
    monkeypatch.undo()
    assert open(led.quarantined[0], 'rb').read() == tailbytes and p.read_bytes() == full[:len(full) - len(lv.encode_line(envs[2]))]
    # (b) no progress while copying evidence: original tail must stay, ledger refuses
    p = tmp_path / 'b.jsonl'
    p.write_bytes(cut)
    monkeypatch.setattr(os, 'pwrite', lambda f, d, o: 0)
    signal.alarm(20)
    try:
        with pytest.raises(ls.LedgerDegraded):
            ls.Ledger(str(p))
    finally:
        signal.alarm(0)
    monkeypatch.undo()
    assert p.read_bytes() == cut
    # (c) quarantine fsync fails: original untouched
    p = tmp_path / 'c.jsonl'
    p.write_bytes(cut)
    monkeypatch.setattr(os, 'fsync', _bad_fsync_all)
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(str(p))
    monkeypatch.undo()
    assert p.read_bytes() == cut


def _bad_fsync_all(fd):
    raise OSError(5, 'injected')


def _big_reg(total, xid='big'):
    grants_per = 4
    claims, left = [], total
    ci = 0
    while left > 0 and ci < 16:
        gs = []
        for g in range(grants_per):
            n = min(2000, left)
            if n <= 0:
                break
            gs.append({'source': ['vision_5m', 'vision_funding', 'vision_premium', 'quotes_1m'][g], 'ops': ['READ'], 'purpose': 'research',
                       'symbols': ['S%08d' % i for i in range(n)]})
            left -= n
        claims.append({'role': 'Discovery', 'start': '2026-01-01T00:00:00Z', 'end': '2026-02-01T00:00:00Z', 'grants': gs})
        ci += 1
    return lv.make_registration(xid, 5, dict(PROTO), claims, 3600, fmt(T0), fmt(T0 + timedelta(days=30)))


def _fits(total):
    try:
        lv.encode_line(lv.make_envelope(1, '0' * 64, fmt(T0), _big_reg(total)))
        return True
    except lv.LedgerRuleError as e:
        assert e.code == 'RECORD_TOO_LARGE'
        return False


def test_written_record_always_replays_size_boundary(tmp_path):
    lo, hi = 1, 16 * 4 * 2000
    assert not _fits(hi)                                    # the maximal formally valid registration is > limit (about 3 MB)
    while lo < hi - 1:
        mid = (lo + hi) // 2
        lo, hi = (mid, hi) if _fits(mid) else (lo, mid)
    assert _fits(lo) and not _fits(lo + 1)
    led = new_ledger(tmp_path)
    e = led.append(_big_reg(lo), now=T0)                    # largest accepted record
    size_ok = os.path.getsize(led.path)
    assert size_ok <= lv.MAX_LINE_BYTES
    led.close()
    led2 = ls.Ledger(led.path)                              # replay accepts what append accepted
    assert led2.identity() == (1, e['hash'])
    for n in (lo + 1, 16 * 4 * 2000):                       # one over, and the absolute formal maximum
        with pytest.raises(lv.LedgerRuleError) as ei:
            led2.append(_big_reg(n, 'big2'), now=T0)
        assert ei.value.code == 'RECORD_TOO_LARGE'
    assert os.path.getsize(led.path) == size_ok and led2.identity() == (1, e['hash']) and not os.path.exists(led.path + '.uncertain')
    led2.append(reg('after', [claim(s='2030-01-01', e='2030-02-01')]), now=T0)     # ledger fully usable


def test_expose_prevalidates_all_generated_records(tmp_path):
    led = new_ledger(tmp_path)
    led.append(reg('ex', [claim('Discovery', '2026-01-01', '2026-03-01')], comp=5), now=T0)
    led.append(launch_rec(led.state, 'ex'), now=T0)
    led.expose(expo('ex', 'ex/c1', '2026-01-01', '2026-01-10'), now=T0)
    led.expose(expo('ex', 'ex/c1', '2026-01-12', '2026-01-13', corr='corr-0002-aaaa-1'), now=T0)    # takes the id the next call would generate
    seq, head = led.identity()
    size = os.path.getsize(led.path)
    with pytest.raises(lv.LedgerRuleError) as ei:
        led.expose(expo('ex', 'ex/c1', '2026-01-05', '2026-01-20', corr='corr-0002-aaaa'), now=T0)   # gaps [10,12) and [13,20)
    assert ei.value.code == 'DUPLICATE_ID'
    assert led.identity() == (seq, head) and os.path.getsize(led.path) == size                       # nothing was written
    head2, envs = led.expose(expo('ex', 'ex/c1', '2026-01-05', '2026-01-20', corr='corr-0003-aaaa'), now=T0)
    assert len(envs) == 2


def test_lapsed_reservation_still_blocks_after_restart(tmp_path):
    led = new_ledger(tmp_path)
    led.append(reg('lp', max_lease=60), now=T0)
    led.append(launch_rec(led.state, 'lp'), now=T0)
    led.close()
    late = T0 + timedelta(seconds=120)
    led2 = ls.Ledger(led.path)
    with pytest.raises(lv.LedgerRuleError) as ei:
        led2.append(reg('lp2', now=late), now=late)
    assert ei.value.code == 'HOLDOUT_CONFLICT'
    led2.append(launch_rec(led2.state, 'lp', 2, late, kind='resume'), now=late)
    assert led2.state.exps['lp']['state'] == 'RUNNING' and led2.state.claims['lp/c1']['state'] == 'RESERVED'


# ----------------------------------------------------------------------------------------------------- strict JSON, round 2
@pytest.mark.parametrize('raw', [b'{"x":"\\ud800"}', b'{"x":"\\udfff"}', b'{"\\ud800":1}', b'{"x":["a","\\udc00"]}', b'{"x":"\\ud83d"}',
                                 b'{"x":"\\ude00\\ud83d"}'])
def test_strict_rejects_lone_surrogates(raw):
    with pytest.raises(sj.StrictJSONError):
        sj.parse(raw)
    with pytest.raises(sj.StrictJSONError):
        sj.parse_canonical(raw)
    with pytest.raises(sj.StrictJSONError):
        sj.canonical(json.loads(raw))


def test_strict_unicode_big_ints_trailing_deep():
    pair = b'{"x":"\\ud83d\\ude00"}'                          # valid surrogate PAIR = one real character
    assert sj.parse_canonical(pair) == {'x': '\U0001F600'}
    for raw in ('{"x":"\u2028"}', '{"x":"\u2029"}', '{"x":"\x85"}', '{"x":"\u00e9"}', '{"x":"\ufeff"}'):   # raw separators/non-ASCII must be escaped
        with pytest.raises(sj.StrictJSONError):
            sj.parse_canonical(raw.encode('utf-8'))
    assert sj.parse_canonical(b'{"x":"\\u2028"}') == {'x': '\u2028'}
    with pytest.raises(sj.StrictJSONError):
        sj.parse(b'{"x":' + b'9' * 5000 + b'}')             # int too large for the interpreter limit
    assert sj.parse(b'{"x":' + b'9' * 40 + b'}')['x'] == int('9' * 40)
    for raw in (b'{"a":1}x', b'{"a":1}{"a":1}', b'{"a":1}\n\n', b'{"a":1}\x00', b'{"a":1} '):
        with pytest.raises(sj.StrictJSONError):
            sj.parse_canonical(raw)
    for raw in (b'{"a":1}x', b'{"a":1}{"a":1}', b'{"a":1}\x00'):
        with pytest.raises(sj.StrictJSONError):
            sj.parse(raw)
    deep = b'{"a":' * 9 + b'1' + b'}' * 9
    with pytest.raises(sj.StrictJSONError):
        sj.parse(deep)
    with pytest.raises(sj.StrictJSONError):
        sj.parse(b'{"a":' + b'[' * 100000 + b']' * 100000 + b'}', max_bytes=1 << 20)


# ============================================================================================== round 3: intent-marker durability
import stat  # noqa: E402
import time  # noqa: E402

CRASH_CHILD = r"""
import os, stat, sys, json
sys.path.insert(0, sys.argv[1])
import ledger_store as ls
from datetime import datetime
a = json.loads(sys.argv[2])
led = ls.Ledger(a['path'])
fd = led.fd
rp, rf = os.pwrite, os.fsync
point = a['point']
def die():
    os._exit(137)
def is_dir(f):
    return stat.S_ISDIR(os.fstat(f).st_mode)
if point == 'marker_empty':
    os.pwrite = lambda f, d, o: die() if f != fd else rp(f, d, o)
elif point == 'marker_partial':
    def pw(f, d, o):
        if f != fd:
            rp(f, bytes(d[:5]), o); die()
        return rp(f, d, o)
    os.pwrite = pw
elif point == 'marker_unsynced':
    os.fsync = lambda f: die() if (f != fd and not is_dir(f)) else rf(f)
elif point == 'before_first_byte':
    os.pwrite = lambda f, d, o: die() if f == fd else rp(f, d, o)
elif point == 'partial':
    def pw(f, d, o):
        if f == fd:
            rp(f, bytes(d[:7]), o); die()
        return rp(f, d, o)
    os.pwrite = pw
elif point == 'full_no_fsync':
    os.fsync = lambda f: die() if f == fd else rf(f)
elif point == 'after_fsync':
    ls._resolve_intent = lambda p: die()
elif point == 'unlinked_before_dirfsync':
    def res(p):
        os.unlink(ls._marker_path(p)); die()
    ls._resolve_intent = res
led.append(a['rec'], now=datetime(2026, 12, 8, 12, 0, 0))
"""

# point -> (marker survives the crash?, expected recovery outcome, ledger seq afterwards, bytes quarantined)
CRASH_MATRIX = {
    'marker_empty': (True, 'DEGRADED', 1, 0),       # killed while writing the marker: an unreadable marker proves nothing -> operator
    'marker_partial': (True, 'DEGRADED', 1, 0),
    'marker_unsynced': (True, 'ABSENT', 1, 0),
    'before_first_byte': (True, 'ABSENT', 1, 0),
    'partial': (True, 'ABSENT', 1, 7),
    'full_no_fsync': (True, 'LANDED', 2, 0),
    'after_fsync': (True, 'LANDED', 2, 0),
    'unlinked_before_dirfsync': (False, None, 2, 0),
}


@pytest.mark.parametrize('point', sorted(CRASH_MATRIX))
def test_process_kill_at_every_point_never_yields_a_usable_uncertain_ledger(tmp_path, point):
    marker_survives, outcome, seq_after, qbytes = CRASH_MATRIX[point]
    led = new_ledger(tmp_path)
    led.append(reg('b1'), now=T0)
    led.close()
    path = led.path
    before = open(path, 'rb').read()
    r = subprocess.run([sys.executable, '-I', '-c', CRASH_CHILD, HERE, json.dumps({'path': path, 'point': point, 'rec': reg('b2', [claim(s='2027-01-01', e='2027-02-01')])})], timeout=60)
    assert r.returncode == 137, 'child must have been killed at %s' % point
    assert os.path.exists(path + '.uncertain') == marker_survives
    if marker_survives:
        with pytest.raises(ls.LedgerDegraded):
            ls.Ledger(path)                                     # a new process cannot continue
        with pytest.raises(ls.LedgerDegraded):
            ls.load_state(path)                                 # nor read a snapshot to authorise from
        if outcome == 'DEGRADED':
            ledger_bytes, marker_bytes = open(path, 'rb').read(), open(path + '.uncertain', 'rb').read()
            with pytest.raises(ls.LedgerDegraded):
                ls.recover_uncertain(path)                          # no positive proof: nothing is changed
            assert open(path, 'rb').read() == ledger_bytes and open(path + '.uncertain', 'rb').read() == marker_bytes
            assert not [f for f in os.listdir(tmp_path) if '.resolved.' in f or '.quarantine.' in f]
            with pytest.raises(ls.LedgerDegraded):
                ls.Ledger(path)
            os.rename(path + '.uncertain', path + '.uncertain.operator-inspected')      # explicit manual operator step
        else:
            assert ls.recover_uncertain(path) == outcome
            qs = [f for f in os.listdir(tmp_path) if '.quarantine.' in f]
            assert (len(open(os.path.join(tmp_path, qs[0]), 'rb').read()) if qs else 0) == qbytes
            assert len([f for f in os.listdir(tmp_path) if '.uncertain.resolved.' in f]) == 1
    led2 = ls.Ledger(path)
    assert led2.identity()[0] == seq_after
    if outcome in ('ABSENT', 'DEGRADED'):
        assert open(path, 'rb').read() == before                # nothing of the failed attempt remains in the ledger
    led2.append(reg('after', [claim(s='2031-01-01', e='2031-02-01')]), now=T0)
    st, tail = ls.load_state(path)
    assert st.seq == seq_after + 1 and tail == b''


def inject(monkeypatch, led, spec):
    """Fail the n-th occurrence of an operation class: marker_write, marker_fsync, dir_fsync, ledger_write, ledger_fsync, unlink."""
    cnt = {}
    rp, rf, ru = os.pwrite, os.fsync, os.unlink

    def hit(k):
        cnt[k] = cnt.get(k, 0) + 1
        return spec.get(k) == cnt[k]

    def pw(f, d, o):
        k = 'ledger_write' if f == led.fd else 'marker_write'
        if hit(k):
            raise OSError(5, 'injected ' + k)
        return rp(f, d, o)

    def fs(f):
        k = 'ledger_fsync' if f == led.fd else ('dir_fsync' if stat.S_ISDIR(os.fstat(f).st_mode) else 'marker_fsync')
        if hit(k):
            raise OSError(5, 'injected ' + k)
        return rf(f)

    def un(p, *a, **kw):
        if hit('unlink'):
            raise OSError(5, 'injected unlink')
        return ru(p, *a, **kw)
    monkeypatch.setattr(os, 'pwrite', pw)
    monkeypatch.setattr(os, 'fsync', fs)
    monkeypatch.setattr(os, 'unlink', un)
    return cnt


@pytest.mark.parametrize('spec', [{'marker_write': 1}, {'marker_fsync': 1}, {'dir_fsync': 1}])
def test_marker_failure_means_append_never_starts(tmp_path, monkeypatch, spec):
    led = _two(tmp_path)
    path = led.path
    before = open(path, 'rb').read()
    cnt = inject(monkeypatch, led, spec)
    with pytest.raises(ls.LedgerDegraded) as ei:
        led.append(reg('m2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    monkeypatch.undo()
    assert 'append not started' in str(ei.value)
    assert cnt.get('ledger_write', 0) == 0 and cnt.get('ledger_fsync', 0) == 0         # not one ledger operation was attempted
    assert open(path, 'rb').read() == before
    assert not os.path.exists(path + '.uncertain')                                     # certain state: marker kept as aborted evidence
    assert len([f for f in os.listdir(tmp_path) if '.uncertain.aborted.' in f]) == 1
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('m3', [claim(s='2028-01-01', e='2028-02-01')]), now=T0)          # this handle stays degraded (fail closed)
    assert ls.Ledger(path).identity()[0] == 1                                           # a new handle sees the certain old state


def test_marker_open_failure_means_append_never_starts(tmp_path, monkeypatch):
    led = _two(tmp_path)
    before = open(led.path, 'rb').read()
    real = os.open

    def op(p, flags, *a, **kw):
        if str(p).endswith('.uncertain'):
            raise OSError(13, 'injected marker open failure')
        return real(p, flags, *a, **kw)
    monkeypatch.setattr(os, 'open', op)
    with pytest.raises(ls.LedgerDegraded) as ei:
        led.append(reg('m2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    monkeypatch.undo()
    assert 'append not started' in str(ei.value) and open(led.path, 'rb').read() == before and not os.path.exists(led.path + '.uncertain')


def test_resolution_failures_after_durable_append(tmp_path, monkeypatch):
    # (a) unlink fails: record is durable and returned, marker stays -> restart refuses until LANDED recovery
    led = _two(tmp_path)
    path = led.path
    inject(monkeypatch, led, {'unlink': 1})
    env = led.append(reg('r2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    monkeypatch.undo()
    assert env['seq'] == 2 and led.degraded and os.path.exists(path + '.uncertain')
    with pytest.raises(ls.LedgerDegraded):
        led.append(reg('r3', [claim(s='2028-01-01', e='2028-02-01')]), now=T0)
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(path)
    assert ls.recover_uncertain(path) == 'LANDED'
    assert ls.Ledger(path).identity() == (2, env['hash'])
    # (b) directory fsync after the unlink fails: marker already gone from the namespace, record durable; this handle degrades
    led2 = new_ledger(tmp_path, 'second.jsonl')
    led2.append(reg('q1'), now=T0)
    inject(monkeypatch, led2, {'dir_fsync': 2})                     # 1st dir fsync = marker creation, 2nd = marker removal
    env2 = led2.append(reg('q2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
    monkeypatch.undo()
    assert env2['seq'] == 2 and led2.degraded
    assert ls.Ledger(led2.path).identity() == (2, env2['hash'])


def test_ledger_write_and_fsync_failures_keep_marker(tmp_path, monkeypatch):
    # first ledger fsync fails but the best-effort rollback (truncate + fsync) works -> file is back at the old head: ABSENT.
    # (the LANDED case with a failing rollback is covered by test_uncertain_landed_survives_restart_and_recovers)
    for i, spec in enumerate(({'ledger_write': 1}, {'ledger_fsync': 1})):
        sub = tmp_path / ('s%d' % i)
        sub.mkdir()
        led = _two(sub)
        before = open(led.path, 'rb').read()
        inject(monkeypatch, led, spec)
        with pytest.raises(ls.LedgerDegraded):
            led.append(reg('w2', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
        monkeypatch.undo()
        assert os.path.exists(led.path + '.uncertain')              # even though the rollback worked, a new process must not trust it
        with pytest.raises(ls.LedgerDegraded):
            ls.Ledger(led.path)
        assert ls.recover_uncertain(led.path) == 'ABSENT'
        assert open(led.path, 'rb').read() == before and ls.Ledger(led.path).identity()[0] == 1


def test_recover_without_marker_refuses(tmp_path):
    led = _two(tmp_path)
    with pytest.raises(ls.LedgerDegraded):
        ls.recover_uncertain(led.path)


# ----------------------------------------------------------------------------- load_state vs append synchronisation (B2)
def test_load_state_concurrent_with_appends_always_consistent(tmp_path):
    led = new_ledger(tmp_path)
    stop, errs, seqs = threading.Event(), [], []

    def writer():
        try:
            for j in range(120):
                led.append(reg('cw%d' % j, [month_claim_t(j)]), now=T0)
        except BaseException as e:
            errs.append(('w', e))
        finally:
            stop.set()

    def reader():
        try:
            while not stop.is_set():
                st, tail = ls.load_state(led.path)
                assert tail == b''                                    # never a half-written line
                seqs.append(st.seq)
        except BaseException as e:
            errs.append(('r', e))
    ts = [threading.Thread(target=writer)] + [threading.Thread(target=reader) for _ in range(3)]
    [t.start() for t in ts]
    [t.join(timeout=120) for t in ts]
    assert not errs, errs
    assert seqs and all(b >= 0 for b in seqs) and ls.load_state(led.path)[0].seq == 120


def month_claim_t(i):
    y, m = 2030 + i // 12, i % 12 + 1
    return claim(s='%d-%02d-01' % (y, m), e='%d-%02d-02' % (y, m))


def _blocked_append(tmp_path, monkeypatch, fail):
    led = _two(tmp_path)
    started, gate, res = threading.Event(), threading.Event(), {}
    rf, rt = os.fsync, os.ftruncate

    def fs(f):
        if f == led.fd:
            started.set()
            assert gate.wait(30)
            if fail:
                raise OSError(5, 'injected')
        return rf(f)
    monkeypatch.setattr(os, 'fsync', fs)
    if fail:
        monkeypatch.setattr(os, 'ftruncate', lambda f, n: (_ for _ in ()).throw(OSError(5, 'x')) if f == led.fd else rt(f, n))

    def w():
        try:
            res['w'] = led.append(reg('bl', [claim(s='2027-01-01', e='2027-02-01')]), now=T0)
        except BaseException as e:
            res['w'] = e

    def r():
        try:
            res['r'] = ls.load_state(led.path)
        except BaseException as e:
            res['r'] = e
    tw = threading.Thread(target=w)
    tw.start()
    assert started.wait(30)                                    # append is in flight: marker exists, line written, fsync pending
    tr = threading.Thread(target=r)
    tr.start()
    tr.join(0.6)
    assert tr.is_alive() and 'r' not in res                    # the snapshot WAITS for the append; it did not read mid-flight
    gate.set()
    tw.join(30)
    tr.join(30)
    monkeypatch.undo()
    return led, res


def test_load_state_waits_for_inflight_append(tmp_path, monkeypatch):
    led, res = _blocked_append(tmp_path, monkeypatch, fail=False)
    assert res['w']['seq'] == 2
    st, tail = res['r']
    assert st.seq == 2 and tail == b''                          # saw the committed record, never a partial state


def test_load_state_refuses_if_inflight_append_became_uncertain(tmp_path, monkeypatch):
    led, res = _blocked_append(tmp_path, monkeypatch, fail=True)
    assert isinstance(res['w'], ls.LedgerDegraded)
    assert isinstance(res['r'], ls.LedgerDegraded)             # marker was created before the failure: reader refuses


# ================================================================================ round 4: recovery is fail-closed (positive proof only)
def _crash(tmp_path, point):
    """Base ledger with record b1, then a child killed at `point` while appending b2. Returns (path, base_bytes)."""
    led = new_ledger(tmp_path)
    led.append(reg('b1'), now=T0)
    led.close()
    path = led.path
    base = open(path, 'rb').read()
    r = subprocess.run([sys.executable, '-I', '-c', CRASH_CHILD, HERE,
                        json.dumps({'path': path, 'point': point, 'rec': reg('b2', [claim(s='2027-01-01', e='2027-02-01')])})], timeout=60)
    assert r.returncode == 137
    return path, base


def _snap(path, tmp_path):
    return open(path, 'rb').read(), open(path + '.uncertain', 'rb').read(), sorted(os.listdir(tmp_path))


def _assert_degraded_untouched(path, tmp_path):
    before = _snap(path, tmp_path)
    with pytest.raises(ls.LedgerDegraded):
        ls.recover_uncertain(path)
    assert _snap(path, tmp_path) == before                          # ledger bytes, marker bytes and the directory listing are identical
    with pytest.raises(ls.LedgerDegraded):
        ls.Ledger(path)
    with pytest.raises(ls.LedgerDegraded):
        ls.load_state(path)


MALFORMED = {
    'empty': b'',
    'garbage': b'not json at all\n',
    'no_newline': None,                                              # valid JSON without the terminating newline (filled in per test)
    'truncated': None,
    'extra_key': None,
    'missing_key': None,
    'duplicate_key': b'{"line_len":1,"line_len":2,"line_sha256":"%s","old_head":"%s","old_offset":1,"seq":1,"ts":"2026-12-08T12:00:00Z"}\n' % (b'a' * 64, b'b' * 64),
    'non_canonical': None,
    'bom': None,
}


def _malformed_bytes(kind, valid):
    if MALFORMED[kind] is not None:
        return MALFORMED[kind]
    if kind == 'no_newline':
        return valid.rstrip(b'\n')
    if kind == 'truncated':
        return valid[:len(valid) // 2]
    if kind == 'extra_key':
        return sj.canonical(dict(json.loads(valid), extra=1)) + b'\n'
    if kind == 'missing_key':
        d = json.loads(valid); d.pop('ts'); return sj.canonical(d) + b'\n'
    if kind == 'non_canonical':
        return b' ' + valid
    if kind == 'bom':
        return b'\xef\xbb\xbf' + valid


@pytest.mark.parametrize('kind', sorted(MALFORMED))
@pytest.mark.parametrize('point', ['before_first_byte', 'partial', 'after_fsync'])      # old state / partial append / fully written append
def test_malformed_marker_is_degraded_whatever_the_ledger_looks_like(tmp_path, point, kind):
    path, base = _crash(tmp_path, point)
    valid = open(path + '.uncertain', 'rb').read()
    open(path + '.uncertain', 'wb').write(_malformed_bytes(kind, valid))
    full = open(path, 'rb').read()
    assert (full == base) == (point == 'before_first_byte') and (len(full) > len(base)) == (point != 'before_first_byte')
    _assert_degraded_untouched(path, tmp_path)


def test_valid_marker_proves_absent_and_landed(tmp_path):
    for point, outcome, seq in (('before_first_byte', 'ABSENT', 1), ('partial', 'ABSENT', 1), ('full_no_fsync', 'LANDED', 2), ('after_fsync', 'LANDED', 2)):
        sub = tmp_path / point
        sub.mkdir()
        path, base = _crash(sub, point)
        assert ls.recover_uncertain(path) == outcome
        assert ls.Ledger(path).identity()[0] == seq
        if outcome == 'ABSENT':
            assert open(path, 'rb').read() == base


def _mutate_marker(path, **changes):
    d = json.loads(open(path + '.uncertain', 'rb').read())
    for k, v in changes.items():
        d[k] = v
    open(path + '.uncertain', 'wb').write(sj.canonical(d) + b'\n')
    return d


@pytest.mark.parametrize('point', ['before_first_byte', 'partial', 'full_no_fsync', 'after_fsync'])
@pytest.mark.parametrize('field,values', [
    ('old_offset', [0, 1, -1, 10 ** 9, '5', True, None]),
    ('seq', [0, -1, 5, 10 ** 9, '2', True, None]),
    ('ts', ['2026-12-08T12:00:00', '2026-12-08 12:00:00Z', '2026-13-01T00:00:00Z', 'x', 5, None]),
    ('line_len', [0, -3, 1, 10 ** 9, lv.MAX_LINE_BYTES + 1, '9', True, None]),
    ('line_sha256', ['A' * 64, 'a' * 63, 'g' * 64, '', 7, None]),
    ('old_head', ['A' * 64, 'a' * 63, 'g' * 64, '', 7, None]),
])
def test_marker_metadata_that_is_invalid_or_unproven_is_degraded(tmp_path, point, field, values):
    for i, v in enumerate(values):
        sub = tmp_path / ('c%d' % i)
        sub.mkdir()
        path, base = _crash(sub, point)
        valid = json.loads(open(path + '.uncertain', 'rb').read())
        if valid[field] == v and type(valid[field]) is type(v):
            continue
        _mutate_marker(path, **{field: v})
        _assert_degraded_untouched(path, sub)


@pytest.mark.parametrize('point', ['full_no_fsync', 'after_fsync'])
def test_landed_requires_exact_record_match(tmp_path, point):
    """Well-formed but WRONG metadata must not be accepted as LANDED: line sha, ts, old offset, old head, length, seq."""
    for field, delta in (('line_sha256', '0' * 64), ('ts', '2026-12-08T12:00:01Z'), ('old_head', '1' * 64)):
        sub = tmp_path / field
        sub.mkdir()
        path, _ = _crash(sub, point)
        _mutate_marker(path, **{field: delta})
        _assert_degraded_untouched(path, sub)
    for field, f in (('old_offset', lambda v: v + 1), ('old_offset', lambda v: v - 1), ('line_len', lambda v: v - 1), ('line_len', lambda v: v + 1), ('seq', lambda v: v + 1)):
        sub = tmp_path / ('%s_%d' % (field, id(f)))
        sub.mkdir()
        path, _ = _crash(sub, point)
        cur = json.loads(open(path + '.uncertain', 'rb').read())[field]
        _mutate_marker(path, **{field: f(cur)})
        _assert_degraded_untouched(path, sub)


@pytest.mark.parametrize('point', ['before_first_byte', 'partial'])
def test_absent_requires_old_seq_head_offset_and_short_tail(tmp_path, point):
    for field, f in (('old_offset', lambda v: v + 1), ('old_offset', lambda v: v - 1), ('seq', lambda v: v + 1), ('seq', lambda v: v - 1)):
        sub = tmp_path / ('%s_%d' % (field, id(f)))
        sub.mkdir()
        path, _ = _crash(sub, point)
        cur = json.loads(open(path + '.uncertain', 'rb').read())[field]
        _mutate_marker(path, **{field: f(cur)})
        _assert_degraded_untouched(path, sub)
    sub = tmp_path / 'head'
    sub.mkdir()
    path, _ = _crash(sub, point)
    _mutate_marker(path, old_head='2' * 64)
    _assert_degraded_untouched(path, sub)
    if point == 'partial':                                             # tail 7 bytes, but the marker claims the whole line is only 7 bytes long -> not "shorter than"
        sub = tmp_path / 'tail'
        sub.mkdir()
        path, _ = _crash(sub, point)
        _mutate_marker(path, line_len=7)
        _assert_degraded_untouched(path, sub)


def test_tampered_ledger_with_valid_marker_is_degraded(tmp_path):
    path, base = _crash(tmp_path, 'after_fsync')
    data = bytearray(open(path, 'rb').read())
    data[-20] ^= 1                                                     # corrupt the attempted record itself
    open(path, 'wb').write(bytes(data))
    _assert_degraded_untouched(path, tmp_path)


# ================================================================================ round 5: partial tail must be an exact prefix of the intended line
def _old_state_with_tail(tmp_path, tail_fn):
    """Ledger b1 + valid marker for b2 (killed before the first byte), then `tail_fn(intended_line)` bytes appended to the ledger file."""
    path, base = _crash(tmp_path, 'before_first_byte')
    m = json.loads(open(path + '.uncertain', 'rb').read())
    import base64
    line = base64.b64decode(m['line_b64'])
    tail = tail_fn(line)
    with open(path, 'ab') as f:
        f.write(tail)
    return path, base, line, tail


def _flip(b, i):
    b = bytearray(b)
    b[i] ^= 0x01
    return bytes(b)


@pytest.mark.parametrize('n', [0, 1, 7, 50, 'last'])
def test_exact_prefix_tail_proves_absent(tmp_path, n):
    path, base, line, tail = _old_state_with_tail(tmp_path, lambda ln: ln[:(len(ln) - 1 if n == 'last' else n)])
    assert ls.recover_uncertain(path) == 'ABSENT'
    assert open(path, 'rb').read() == base
    q = [f for f in os.listdir(tmp_path) if '.quarantine.' in f]
    assert len(q) == (1 if tail else 0)
    if tail:
        assert open(os.path.join(tmp_path, q[0]), 'rb').read() == tail
    assert ls.Ledger(path).identity()[0] == 1


@pytest.mark.parametrize('which', ['first', 'middle', 'last', 'same_length_other_content', 'all_zero', 'whole_line_but_no_newline_swapped'])
def test_tail_that_is_not_a_prefix_is_degraded_untouched(tmp_path, which):
    def mk(ln):
        if which == 'first':
            return _flip(ln[:7], 0)
        if which == 'middle':
            return _flip(ln[:20], 10)
        if which == 'last':
            return _flip(ln[:7], 6)
        if which == 'same_length_other_content':
            return b'X' * 7
        if which == 'all_zero':
            return b'\0' * 7
        return _flip(ln[:-1], len(ln) - 2)                      # almost the whole line, last byte before the newline differs
    path, base, line, tail = _old_state_with_tail(tmp_path, mk)
    assert tail != line[:len(tail)]
    _assert_degraded_untouched(path, tmp_path)
    assert not [f for f in os.listdir(tmp_path) if '.quarantine.' in f or '.resolved.' in f]


def test_tail_as_long_as_the_line_or_longer_is_degraded(tmp_path):
    path, base, line, tail = _old_state_with_tail(tmp_path, lambda ln: ln + b'x')
    _assert_degraded_untouched(path, tmp_path)


def test_real_crash_after_partial_append_is_provable(tmp_path):
    path, base = _crash(tmp_path, 'partial')
    import base64
    m = json.loads(open(path + '.uncertain', 'rb').read())
    tail = open(path, 'rb').read()[len(base):]
    assert 0 < len(tail) < m['line_len'] and base64.b64decode(m['line_b64'])[:len(tail)] == tail
    assert ls.recover_uncertain(path) == 'ABSENT'
    assert open(path, 'rb').read() == base
    q = [f for f in os.listdir(tmp_path) if '.quarantine.' in f]
    assert len(q) == 1 and open(os.path.join(tmp_path, q[0]), 'rb').read() == tail


@pytest.mark.parametrize('how', ['not_base64', 'other_valid_line', 'missing', 'not_string', 'extra_padding', 'no_newline'])
def test_marker_line_field_invalid_is_degraded(tmp_path, how):
    import base64
    path, base = _crash(tmp_path, 'partial')
    m = json.loads(open(path + '.uncertain', 'rb').read())
    line = base64.b64decode(m['line_b64'])
    if how == 'missing':
        m.pop('line_b64')
    elif how == 'not_base64':
        m['line_b64'] = '!!!' + m['line_b64'][3:]
    elif how == 'other_valid_line':
        m['line_b64'] = base64.b64encode(_flip(line, 5)).decode()      # sha / length no longer match
    elif how == 'not_string':
        m['line_b64'] = 5
    elif how == 'extra_padding':
        m['line_b64'] += '='
    else:
        nl = line[:-1] + b'x'
        m['line_b64'] = base64.b64encode(nl).decode()
        m['line_sha256'] = hashlib.sha256(nl).hexdigest()
    open(path + '.uncertain', 'wb').write(sj.canonical(m) + b'\n')
    _assert_degraded_untouched(path, tmp_path)


def test_largest_line_marker_fits_limit_and_recovers(tmp_path, monkeypatch):
    lo, hi = 1, 16 * 4 * 2000
    while lo < hi - 1:
        mid = (lo + hi) // 2
        lo, hi = (mid, hi) if _fits(mid) else (lo, mid)
    big = _big_reg(lo)
    assert len(lv.encode_line(lv.make_envelope(1, '0' * 64, fmt(T0), big))) <= lv.MAX_LINE_BYTES
    led = new_ledger(tmp_path)
    led.append(reg('b1'), now=T0)
    real = os.pwrite

    def half(f, data, off):
        if f == led.fd:
            real(f, bytes(data[:100000]), off)
            raise OSError(28, 'disk full')
        return real(f, data, off)
    monkeypatch.setattr(os, 'pwrite', half)
    monkeypatch.setattr(os, 'ftruncate', _only_fd(led.fd, 'ftruncate', _bad_trunc))
    with pytest.raises(ls.LedgerDegraded):
        led.append(big, now=T0)
    monkeypatch.undo()
    msize = os.path.getsize(led.path + '.uncertain')
    assert msize <= ls.MARKER_MAX_BYTES and msize > lv.MAX_LINE_BYTES * 0.9      # the marker really carries the line (base64) and still fits
    assert ls.recover_uncertain(led.path) == 'ABSENT'
    assert ls.Ledger(led.path).identity()[0] == 1


def test_largest_line_landed_is_proven_and_marker_bound_is_sound(tmp_path, monkeypatch):
    lo, hi = 1, 16 * 4 * 2000
    while lo < hi - 1:
        mid = (lo + hi) // 2
        lo, hi = (mid, hi) if _fits(mid) else (lo, mid)
    led = new_ledger(tmp_path)
    monkeypatch.setattr(ls, '_resolve_intent', lambda p: (_ for _ in ()).throw(OSError(5, 'io')))
    led.append(_big_reg(lo), now=T0)                        # durable append, marker resolution failed: envelope returned, handle degraded
    assert led.degraded
    monkeypatch.undo()
    assert ls.recover_uncertain(led.path) == 'LANDED'
    assert ls.Ledger(led.path).identity()[0] == 1
    # worst-case marker: base64 of MAX_LINE_BYTES plus generous metadata stays below the bound
    assert ((lv.MAX_LINE_BYTES + 2) // 3) * 4 + 512 <= ls.MARKER_MAX_BYTES


# ================================================================================ round 6: the intended line must itself be a valid envelope matching the metadata
def _marker_with_line(path, line, **override):
    import base64
    m = json.loads(open(path + '.uncertain', 'rb').read())
    m.update(line_b64=base64.b64encode(line).decode(), line_len=len(line), line_sha256=hashlib.sha256(line).hexdigest())
    m.update(override)
    open(path + '.uncertain', 'wb').write(sj.canonical(m) + b'\n')
    return m


def _intended_env(path):
    import base64
    return lv.parse_line(base64.b64decode(json.loads(open(path + '.uncertain', 'rb').read())['line_b64'])[:-1])


@pytest.mark.parametrize('point', ['before_first_byte', 'partial'])
def test_marker_with_consistent_base64_but_invalid_envelope_is_degraded(tmp_path, point):
    for name, mk in (('not_json', lambda env: b'this is not json\n'),
                     ('not_object', lambda env: b'[1,2,3]\n'),
                     ('missing_keys', lambda env: sj.canonical({'seq': env['seq']}) + b'\n'),
                     ('bad_hash', lambda env: sj.canonical(dict(env, hash='0' * 64)) + b'\n'),
                     ('tampered_rec', lambda env: sj.canonical(dict(env, rec=dict(env['rec'], id='tampered'))) + b'\n'),
                     ('non_canonical', lambda env: json.dumps(env, indent=1).encode() + b'\n')):
        sub = tmp_path / name
        sub.mkdir()
        path, base = _crash(sub, point)
        env = _intended_env(path)
        line = mk(env)
        _marker_with_line(path, line)                    # base64, length and sha256 are all consistent with `line`
        _assert_degraded_untouched(path, sub)


@pytest.mark.parametrize('point', ['before_first_byte', 'partial', 'full_no_fsync', 'after_fsync'])
def test_valid_envelope_with_mismatching_metadata_is_degraded(tmp_path, point):
    for field, mk in (('seq', lambda e: lv.make_envelope(e['seq'] + 1, e['prev'], e['ts'], e['rec'])),
                      ('prev', lambda e: lv.make_envelope(e['seq'], '1' * 64, e['ts'], e['rec'])),
                      ('ts', lambda e: lv.make_envelope(e['seq'], e['prev'], '2026-12-08T12:00:07Z', e['rec']))):
        sub = tmp_path / field
        sub.mkdir()
        path, base = _crash(sub, point)
        env = _intended_env(path)
        _marker_with_line(path, lv.encode_line(mk(env)))   # internally valid envelope (own hash ok), but not what the marker metadata says
        _assert_degraded_untouched(path, sub)


def test_valid_envelope_with_matching_metadata_proves_absent_and_landed(tmp_path):
    for point, outcome in (('before_first_byte', 'ABSENT'), ('partial', 'ABSENT'), ('full_no_fsync', 'LANDED'), ('after_fsync', 'LANDED')):
        sub = tmp_path / point
        sub.mkdir()
        path, base = _crash(sub, point)
        env = _intended_env(path)
        m = json.loads(open(path + '.uncertain', 'rb').read())
        assert (env['seq'], env['prev'], env['ts']) == (m['seq'], m['old_head'], m['ts'])
        assert ls.recover_uncertain(path) == outcome


def test_oversized_marker_is_refused_before_reading(tmp_path, monkeypatch):
    path, base = _crash(tmp_path, 'before_first_byte')
    with open(path + '.uncertain', 'ab') as f:
        f.truncate(ls.MARKER_MAX_BYTES + 1)
    reads = []
    real = ls._pread_all
    monkeypatch.setattr(ls, '_pread_all', lambda fd, off, n: reads.append(n) or real(fd, off, n))
    before = _snap(path, tmp_path)
    with pytest.raises(ls.LedgerDegraded):
        ls.recover_uncertain(path)
    assert all(n <= ls.MARKER_MAX_BYTES for n in reads) and _snap(path, tmp_path) == before
