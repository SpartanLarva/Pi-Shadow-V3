"""V3-FEATURE-002 tests for protocols/exp0001_tr_atr.py. SYNTHETIC arrays only: no market data, no loader, no network.
Reference = the inline expression of the EXP-0001 scripts, copied verbatim below. Run:
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider protocols/test_exp0001_tr_atr.py"""
import ast, os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import pytest
import exp0001_tr_atr as M


def ref(h, l, c):                       # verbatim reference expression
    pc = np.concatenate([[c[0]], c[:-1]]); tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    atr = np.convolve(tr, np.ones(14) / 14, mode='full')[:len(tr)]
    return tr, atr


def walk(n, seed):
    r = np.random.default_rng(seed)
    c = 100 + np.cumsum(r.normal(size=n)); o = np.concatenate([[100.0], c[:-1]])
    h = np.maximum(o, c) + r.random(n); l = np.minimum(o, c) - r.random(n)
    return h, l, c


def flat(n, v=50.0):
    a = np.full(n, v); return a.copy(), a.copy(), a.copy()


FIX = {
    'len1': lambda: (np.array([2.0]), np.array([1.0]), np.array([1.5])),
    'len5': lambda: walk(5, 1),
    'len13': lambda: walk(13, 2),
    'len14': lambda: walk(14, 3),
    'first_close_outside_range': lambda: (np.array([10.0, 10.5, 11.0]), np.array([9.0, 9.5, 10.0]), np.array([12.0, 10.0, 10.5])),
    'len15': lambda: walk(15, 4),
    'flat_zero_range': lambda: flat(30),
    'repeated_closes_nonzero_range': lambda: (np.full(40, 11.0), np.full(40, 9.0), np.full(40, 10.0)),
    'flat_then_move': lambda: tuple(np.concatenate([a, b]) for a, b in zip(flat(20), walk(20, 5))),
    'walk_10000': lambda: walk(10000, 6),
    'walk_25000_other_seed': lambda: walk(25000, 7),
}


@pytest.mark.parametrize('name', sorted(FIX))
def test_both_outputs_bit_equal_to_reference(name):
    h, l, c = FIX[name]()
    tr, atr = M.tr_atr14(h, l, c); rt, ra = ref(h, l, c)
    assert tr.dtype == rt.dtype == np.float64 and atr.dtype == ra.dtype == np.float64
    assert tr.shape == rt.shape == atr.shape == ra.shape == (len(c),)
    assert np.array_equal(tr, rt) and np.array_equal(atr, ra)


def test_required_sizes_are_covered():
    sizes = {len(FIX[k]()[2]) for k in FIX}
    assert 1 in sizes and 14 in sizes and any(s < 14 for s in sizes) and max(sizes) >= 10000


def test_first_row_uses_its_own_close_as_previous_close():
    h, l, c = np.array([12.0, 13.0]), np.array([9.0, 10.0]), np.array([10.0, 11.0])
    tr, _ = M.tr_atr14(h, l, c)
    assert tr[0] == max(12.0 - 9.0, abs(12.0 - 10.0), abs(9.0 - 10.0)) == 3.0       # pc[0] == c[0]
    assert tr[1] == max(13.0 - 10.0, abs(13.0 - 10.0), abs(10.0 - 10.0))            # pc[1] == c[0]
    h, l, c = np.array([10.0]), np.array([10.0]), np.array([10.0])
    assert M.tr_atr14(h, l, c)[0][0] == 0.0
    # first close outside [low, high] (synthetic, deliberately inconsistent OHLC) separates 'pc[0]=c[0]' from 'pc[0]=high/low/open-like' choices
    h, l, c = np.array([10.0, 10.0]), np.array([9.0, 9.0]), np.array([12.0, 9.5])
    tr, _ = M.tr_atr14(h, l, c)
    assert tr[0] == 3.0 and tr[1] == max(1.0, abs(10.0 - 12.0), abs(9.0 - 12.0)) == 3.0
    h, l, c = np.array([10.0]), np.array([9.0]), np.array([5.0])
    assert M.tr_atr14(h, l, c)[0][0] == 5.0                                           # |h-c0| = 5, not h-l = 1


def test_first_13_outputs_keep_the_division_by_14_deflation():
    h, l, c = walk(60, 11)
    tr, atr = M.tr_atr14(h, l, c)
    for i in range(13):                                                              # i+1 observations, still divided by 14
        assert np.isclose(atr[i], tr[:i + 1].sum() / 14, rtol=1e-12, atol=0)
        assert i == 0 or not np.isclose(atr[i], tr[:i + 1].mean(), rtol=1e-9)             # not the mean of the available rows
    assert np.isclose(atr[13], tr[:14].mean(), rtol=1e-12)                           # first full window
    assert np.isclose(atr[30], tr[17:31].mean(), rtol=1e-12)                         # 14 rows, current row included
    h, l, c = np.full(20, 11.0), np.full(20, 9.0), np.full(20, 10.0)                 # constant TR = 2
    tr, atr = M.tr_atr14(h, l, c)
    assert np.array_equal(tr, np.full(20, 2.0))
    assert np.allclose(atr[:13], 2.0 * np.arange(1, 14) / 14) and np.allclose(atr[13:], 2.0)


def test_input_arrays_are_not_modified():
    h, l, c = walk(50, 12); before = (h.copy(), l.copy(), c.copy())
    M.tr_atr14(h, l, c)
    assert all(np.array_equal(a, b) for a, b in zip((h, l, c), before))


def test_module_is_pure_arithmetic_with_no_io_loader_or_territory_access():
    src = open(os.path.join(HERE, 'exp0001_tr_atr.py'), encoding='utf8').read(); tree = ast.parse(src)
    imported = {a.name.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    imported |= {n.module.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
    assert imported == {'numpy'}
    called = {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    assert not ({'open', 'exec', 'eval', '__import__'} & called)
    assert not any(isinstance(n, (ast.Global, ast.Nonlocal)) for n in ast.walk(tree))
    assert [n.name for n in tree.body if isinstance(n, ast.FunctionDef)] == ['tr_atr14']
    code = src.split('"""', 2)[2]                                                  # after the module docstring
    assert 'loader' not in code and 'territory' not in code and 'open(' not in code
