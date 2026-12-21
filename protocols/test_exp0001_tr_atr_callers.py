"""V3-FEATURE-003 tests: the three EXP-0001 scripts take True Range + ATR14 from protocols/exp0001_tr_atr.py and keep no inline copy.
SYNTHETIC only: the loader wrapper is replaced by a function returning a small synthetic frame; no market data, no network. Run:
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider protocols/test_exp0001_tr_atr_callers.py"""
import ast, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import pandas as pd
import pytest
import exp0001_common as C
import exp0001_tr_atr as H
import exp0001_g_selection as G
import exp0001_events as E
import exp0001_power_table as P

FILES = ['exp0001_g_selection.py', 'exp0001_events.py', 'exp0001_power_table.py']
MODS = {'exp0001_g_selection.py': G, 'exp0001_events.py': E, 'exp0001_power_table.py': P}


def _tree(f):
    return ast.parse(open(os.path.join(HERE, f), encoding='utf8').read())


@pytest.mark.parametrize('f', FILES)
def test_imports_the_shared_helper_and_calls_it_with_h_l_c(f):
    t = _tree(f)
    imp = [n for n in ast.walk(t) if isinstance(n, ast.ImportFrom) and n.module == 'exp0001_tr_atr']
    assert len(imp) == 1 and [a.name for a in imp[0].names] == ['tr_atr14'] and imp[0].names[0].asname is None
    calls = [n for n in ast.walk(t) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == 'tr_atr14']
    assert len(calls) == 1 and [a.id for a in calls[0].args] == ['h', 'l', 'c'] and not calls[0].keywords
    assign = [n for n in ast.walk(t) if isinstance(n, ast.Assign) and n.value is calls[0]]
    assert len(assign) == 1 and ast.dump(assign[0].targets[0]) == ast.dump(ast.parse('_, atr = 0').body[0].targets[0])


@pytest.mark.parametrize('f', FILES)
def test_no_inline_true_range_or_atr14_copy_remains(f):
    src = open(os.path.join(HERE, f), encoding='utf8').read(); t = ast.parse(src)
    assert 'np.convolve' not in src and 'np.ones(14)' not in src and 'np.abs(h-pc)' not in src and 'np.abs(l-pc)' not in src
    names = {n.id for n in ast.walk(t) if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Store)}
    assert not ({'pc', 'tr'} & names)


def test_helper_is_the_same_function_object_in_all_callers():
    assert G.tr_atr14 is E.tr_atr14 is P.tr_atr14 is H.tr_atr14


def _frame(n=60, seed=3):
    r = np.random.default_rng(seed)
    c = 100 + np.cumsum(r.normal(size=n)); o = np.concatenate([[100.0], c[:-1]])
    d = pd.DataFrame(dict(open_time=1767225600000 + 300000 * np.arange(n), open=o, high=np.maximum(o, c) + r.random(n), low=np.minimum(o, c) - r.random(n), close=c))
    for k in ('volume', 'quote_volume', 'count', 'taker_buy_volume', 'taker_buy_quote_volume'):
        d[k] = 10.0
    d['source'] = 'vision'
    return d


@pytest.mark.parametrize('f', FILES)
def test_work_invokes_the_helper_with_the_loaded_columns_and_returns_unchanged_shape(f, monkeypatch):
    d = _frame(); seen = []
    def spy(h, l, c):
        seen.append((h.copy(), l.copy(), c.copy())); return H.tr_atr14(h, l, c)
    mod = MODS[f]
    monkeypatch.setattr(C, 'load', lambda sym, months, hypothesis_id=None: d)
    monkeypatch.setattr(mod, 'tr_atr14', spy)
    if hasattr(mod, 'BTC'): monkeypatch.setattr(mod, 'BTC', None)
    out = mod.work('BTCUSDT')
    assert len(seen) >= 1
    h, l, c = seen[0]
    assert np.array_equal(h, d.high.to_numpy(float)) and np.array_equal(l, d.low.to_numpy(float)) and np.array_equal(c, d.close.to_numpy(float))
    assert out in ([], None)                                   # 60 bars never reach the 2000-bar gate: no events, no rows


def test_protocol_parameters_and_entry_points_unchanged():
    for mod in (E, P):
        assert (mod.G, mod.H, mod.COOL, mod.WS, mod.QS, mod.SL) == (10, 12, 12, (2016, 8640), (0.05, 0.10, 0.20), 300000)
    for mod in (G, E, P):
        assert callable(mod.work)
        assert '__main__' in open(mod.__file__, encoding='utf8').read()


# ================================================================ V3-FEATURE-004: post-gate, full-path parity ==========================
# One long, COMPLETE synthetic 5m grid (generated in memory, never written anywhere) passes the 2000-bar gate, exercises the per-day loops
# and both configured fit windows (W=2016 and W=8640 slots). Each caller is run twice on the same input: once with the shared helper and once
# with a test-local verbatim copy of the former inline expression; the complete outputs must be exactly equal.
import functools

T0_MS = 1767225600000                  # 2026-01-01 00:00 UTC
N_DAYS = 79                            # 2026-01-01 .. 2026-03-20 inclusive: 22752 rows
TICK = 0.01
PLANT_DAY = 45                         # planted bars (index of the day inside the grid)


def _ref_tr_atr14(h, l, c):            # verbatim former inline expression of the three callers
    pc = np.concatenate([[c[0]], c[:-1]])
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    atr = np.convolve(tr, np.ones(14) / 14, mode='full')[:len(tr)]
    return tr, atr


@functools.lru_cache(maxsize=1)
def _long_frames():
    """(symbol frame, BTC frame). Prices are integer ticks of 0.01; log-range depends on log-volume, hour and weekend, plus noise, so the OLS is non-trivial."""
    n = N_DAYS * 288; r = np.random.default_rng(20261221)
    ot = T0_MS + 300000 * np.arange(n, dtype='int64')
    hour = (ot // 3600000) % 24; wkd = (((ot // 86400000) + 3) % 7 >= 5).astype(float)
    v = np.round(np.exp(r.normal(7.0, 0.8, n)) * 2) / 2 * 2             # even values: exact half-volume is representable
    v[r.random(n) < 0.01] = 0.0                                          # zero-volume bars stay in the grid
    lr = 2.8 + 0.25 * (np.log(np.maximum(v, 1)) - 7.0) + 0.3 * np.sin(2 * np.pi * hour / 24) + 0.2 * wkd + r.normal(0, 0.35, n)
    R = np.maximum(np.round(np.exp(lr)).astype('int64'), 1)
    body = np.clip(np.round(r.normal(0, 1, n) * R / 3).astype('int64'), -R, R)
    tb = np.round(v * r.uniform(0.2, 0.8, n) / 2) * 2 / 2
    # planted clusters of zero-range, large-volume bars (candidates for the lowest residuals): taker-buy 90% (accepted events on the floor r=1),
    # exactly half the volume (sign 0), and the last 13 rows of the grid (no exit row t+1+H)
    base = PLANT_DAY * 288
    plant = {i: 0.9 for i in range(base + 100, base + 115)}
    plant.update({i: 0.5 for i in range(base + 150, base + 165)})
    plant.update({i: 0.9 for i in range(n - 13, n)})
    for i, f in plant.items():
        R[i] = 0; body[i] = 0; v[i] = 60000.0; tb[i] = 60000.0 * f
    v[base + 215] = 0.0; tb[base + 215] = 0.0
    start = 100000
    oo = np.zeros(n, dtype='int64'); cc = np.zeros(n, dtype='int64'); hh = np.zeros(n, dtype='int64'); ll = np.zeros(n, dtype='int64')
    prev = start; u = r.random(n)
    for i in range(n):
        o_ = prev; c_ = o_ + int(body[i]); Ri = int(R[i])
        slack = Ri - abs(int(body[i])); lo_ = min(o_, c_) - int(u[i] * (slack + 1))
        oo[i], cc[i], ll[i], hh[i] = o_, c_, lo_, lo_ + Ri; prev = c_
    f = lambda x: x.astype(float) * TICK
    d = pd.DataFrame(dict(open_time=ot, open=f(oo), high=f(hh), low=f(ll), close=f(cc), volume=v))
    d['quote_volume'] = v * 100.0; d['count'] = 10.0; d['taker_buy_volume'] = tb; d['taker_buy_quote_volume'] = tb * 100.0; d['source'] = 'vision'
    rb = np.random.default_rng(7); steps = np.cumsum(rb.normal(0, 3, n)).round().astype('int64'); bo = (100000 + steps).astype(float) * TICK
    b = d.copy(); b['open'] = bo; b['close'] = bo; b['high'] = bo; b['low'] = bo
    b = b.drop(index=rb.choice(n, 120, replace=False)).reset_index(drop=True)      # holes in the BTC grid -> some btc_ret are NaN
    return d, b


def _run(mod, monkeypatch, fn):
    """Run mod.work('SYNTHUSDT') with loader wrapper replaced by the synthetic frames and tr_atr14 replaced by fn; returns (output, number of helper calls)."""
    d, b = _long_frames(); calls = []
    def spy(h, l, c):
        calls.append(len(c)); return fn(h, l, c)
    monkeypatch.setattr(C, 'load', lambda sym, months, hypothesis_id=None: (b if sym == 'BTCUSDT' else d).copy())
    monkeypatch.setattr(mod, 'tr_atr14', spy)
    if hasattr(mod, 'BTC'): monkeypatch.setattr(mod, 'BTC', None)
    out = mod.work('SYNTHUSDT')
    return out, calls


def _both(mod, monkeypatch):
    new, c1 = _run(mod, monkeypatch, H.tr_atr14)
    ref, c2 = _run(mod, monkeypatch, _ref_tr_atr14)
    assert c1 == c2 == [N_DAYS * 288]                     # the helper (resp. the reference) was called once, on the full synthetic series
    return new, ref


def test_fixture_is_a_complete_grid_with_the_planted_structure():
    d, b = _long_frames()
    assert len(d) == N_DAYS * 288 == 22752 and (np.diff(d.open_time.to_numpy()) == 300000).all()
    assert (d.volume == 0).sum() > 100 and len(b) == len(d) - 120
    assert G.derive(np.concatenate([d.open[d.volume > 0], d.high[d.volume > 0], d.low[d.volume > 0], d.close[d.volume > 0]])) == TICK
    h, l, c = (d[k].to_numpy(float) for k in ('high', 'low', 'close'))
    assert np.median(H.tr_atr14(h, l, c)[1]) / TICK >= 10                                   # the data-sufficiency/gate threshold G=10 is cleared by a wide margin
    assert np.array_equal(H.tr_atr14(h, l, c)[1], _ref_tr_atr14(h, l, c)[1])


def test_g_selection_full_path_output_equals_inline_reference(monkeypatch):
    new, ref = _both(G, monkeypatch)
    assert isinstance(new, list) and len(new) >= 40                                         # per-day loop ran for most of the 49 days 2026-01-31 .. 2026-03-20
    assert new == ref
    assert {r[0] for r in new} == {'SYNTHUSDT'} and {r[3] for r in new} == {TICK} and all(r[4] >= 10 for r in new)
    assert new[0][1] == '2026-01-31' and new[-1][1] == '2026-03-20' and all(r[5] > 0 for r in new)


def test_events_full_path_output_equals_inline_reference(monkeypatch):
    new, ref = _both(E, monkeypatch)
    assert new is not None and len(new) > 0 and list(new.columns) == ['symbol', 'W', 'q', 'day', 'slot', 'sign', 'ret', 'btc_ret', 'pct', 'floor_r1']
    pd.testing.assert_frame_equal(new, ref, check_exact=True)                              # identical dtypes, index, values; NaN == NaN
    assert set(new.W) == {2016, 8640} and set(new.q) == {0.05, 0.10, 0.20}                 # both windows and all quantiles produced events
    assert new.groupby('W').size().min() > 100 and new.btc_ret.isna().any() and new.btc_ret.notna().any() and new.floor_r1.sum() > 0
    assert (new.day >= np.datetime64('2026-01-31').astype(int)).all() and new.day.max() <= np.datetime64('2026-03-20').astype(int)


def test_power_table_full_path_output_equals_inline_reference(monkeypatch):
    new, ref = _both(P, monkeypatch)
    assert isinstance(new, list) and len(new) > 0
    assert new == ref
    cols = ['symbol', 'month', 'W', 'q', 'eligible_symbol_days', 'events', 'event_days', 'excl_entry_vol0', 'excl_sign0', 'excl_no_exit_row', 'events_on_floor_r1', 'days_insufficient_fit']
    df = pd.DataFrame(new, columns=cols)
    assert set(df.W) == {2016, 8640} and set(df.q) == {0.05, 0.10, 0.20}
    for W in (2016, 8640):
        x = df[df.W == W]
        assert x.eligible_symbol_days.sum() > 0 and x.events.sum() > 100 and x.event_days.sum() > 0
    assert df[df.W == 8640].days_insufficient_fit.sum() > 0                                 # the sufficiency branch of the W=8640 window was reached too
    assert df.excl_entry_vol0.sum() > 0 and df.excl_sign0.sum() > 0 and df.excl_no_exit_row.sum() > 0 and df.events_on_floor_r1.sum() > 0


def test_event_builder_and_power_table_agree_on_synthetic_event_counts(monkeypatch):
    ev, _ = _run(E, monkeypatch, H.tr_atr14); pt, _ = _run(P, monkeypatch, H.tr_atr14)
    df = pd.DataFrame(pt, columns=['symbol', 'month', 'W', 'q', 'eligible_symbol_days', 'events', 'event_days', 'x1', 'x2', 'x3', 'x4', 'x5'])
    a = ev.groupby(['W', 'q']).size(); b = df.groupby(['W', 'q']).events.sum()
    assert a.to_dict() == b.to_dict()


def _scaled(k):
    def fn(h, l, c):
        tr, atr = _ref_tr_atr14(h, l, c); return tr, atr * k
    return fn


@pytest.mark.parametrize('mod,k,expect_diff', [(G, 0.01, True), (E, 0.01, True), (P, 0.01, True), (G, 1.05, True)], ids=['g_sel-gate-fails', 'events-gate-fails', 'power-gate-fails', 'g_sel-value-1.05'])
def test_the_exact_comparison_detects_a_changed_atr(mod, k, expect_diff, monkeypatch):
    """Sensitivity: the comparison is not vacuous. A helper whose ATR is scaled down so that the gate fails changes every caller's output; a 5% scaling
    changes the gate VALUE written by G-selection. (Event builder and power table use ATR only for the boolean gate; value-level parity is the helper tests' job.)"""
    a, _ = _run(mod, monkeypatch, H.tr_atr14); b, _ = _run(mod, monkeypatch, _scaled(k))
    same = (a.equals(b) if isinstance(a, pd.DataFrame) else a == b) if b is not None else a is None
    assert (not same) == expect_diff
