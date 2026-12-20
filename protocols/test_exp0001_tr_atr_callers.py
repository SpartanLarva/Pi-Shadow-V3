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
