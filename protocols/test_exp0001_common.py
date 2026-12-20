"""V3-TERRITORY-006 tests for protocols/exp0001_common.py (EXP-0001 common reader routed through the territory authority and the central loader).
SYNTHETIC temporary fixtures only: no market data, no holdout data, no network. Run:
python3 -m pytest -q -p no:cacheprovider protocols/test_exp0001_common.py"""
import ast, hashlib, json, os, sys, zipfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import pandas as pd
import pytest
import exp0001_common as C
import loader                       # same module object that exp0001_common imported (data_contract is put on sys.path by it)
import observation_territory as ot

CALLERS = ['exp0001_events.py', 'exp0001_g_selection.py', 'exp0001_power_table.py', 'exp0001_independent_check.py']
SRC = open(os.path.join(HERE, 'exp0001_common.py'), encoding='utf8').read()


# ------------------------------------------------------------------ static: no direct reader remains ---------------------------------
def test_module_has_no_direct_file_reader_or_disk_discovery():
    tree = ast.parse(SRC)
    imported = {a.name.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    imported |= {n.module.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.ImportFrom) and n.module}
    assert not ({'zipfile', 'glob', 'pathlib', 'shutil', 'fnmatch'} & imported)
    called = {n.func.attr for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)}
    called |= {n.func.id for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)}
    assert not ({'read_csv', 'read_parquet', 'ZipFile', 'open', 'glob', 'listdir', 'scandir', 'walk', 'exists'} & called)
    assert not hasattr(C, 'V')                                  # no data-root constant of its own
    assert 'vision_5m' not in SRC


def test_callers_use_only_the_preserved_wrapper_surface():
    for f in CALLERS:
        tree = ast.parse(open(os.path.join(HERE, f), encoding='utf8').read())
        used = {n.attr for n in ast.walk(tree) if isinstance(n, ast.Attribute) and isinstance(n.value, ast.Name) and n.value.id == 'C'}
        assert used and used <= {'MONTHS', 'load', 'symbols'}, (f, used)
    assert C.MONTHS == ['2026-%02d' % m for m in range(1, 12)]


# ------------------------------------------------------------------ symbols() --------------------------------------------------------
def _boom(*a, **k):
    raise AssertionError('disk access attempted')


def test_symbols_are_exactly_the_authority_sorted_and_never_from_disk(monkeypatch, tmp_path):
    import glob
    for obj, name in ((glob, 'glob'), (os, 'listdir'), (os, 'scandir'), (os, 'walk'), (zipfile, 'ZipFile'), (pd, 'read_csv')):
        monkeypatch.setattr(obj, name, _boom)
    s = C.symbols()
    t = ot.get_observation_territory()
    assert isinstance(s, list) and len(s) == 910 and s == sorted(t) and set(s) == set(t)
    assert C.symbols() == s                                      # deterministic
    assert 'BTCUSDT' in s


def test_symbols_ignore_files_on_disk(monkeypatch, tmp_path):
    (tmp_path / '2026-01').mkdir()
    for n in ('ZZZZUSDT', 'BTCUSDT'):
        (tmp_path / '2026-01' / f'{n}-5m-2026-01.zip').write_bytes(b'x')
    monkeypatch.setattr(loader, 'V', str(tmp_path))
    assert 'ZZZZUSDT' not in C.symbols() and len(C.symbols()) == 910


def test_symbols_result_is_a_copy_and_does_not_expose_the_authority_object():
    s = C.symbols()
    s.append('FOOUSDT')
    assert 'FOOUSDT' not in C.symbols() and len(ot.get_observation_territory()) == 910


# ------------------------------------------------------------------ load() through the central loader ----------------------------------
@pytest.fixture
def env(tmp_path, monkeypatch):
    for n in ('reg', 'v'):
        (tmp_path / n).mkdir()
    monkeypatch.setattr(loader, 'REG', str(tmp_path / 'reg'))
    monkeypatch.setattr(loader, 'V', str(tmp_path / 'v'))
    return tmp_path


def _zip(env, sym, month, df):
    p = env / 'v' / month / f'{sym}-5m-{month}.zip'
    p.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(p, 'w') as z:
        z.writestr('x.csv', df.to_csv(index=False))


def _frame(times, base=1.0):
    n = len(times)
    d = {'open_time': times}
    for i, c in enumerate(C.COLS):
        d[c] = [base + i + k * 0.5 for k in range(n)]
    d['ignore'] = [0] * n                                         # extra column present in real archives must not leak
    return pd.DataFrame(d)


def _old_reference(env, sym, months):
    """Verbatim logic of the pre-TERRITORY-006 reader, applied to the same synthetic files, as the semantic reference."""
    parts = []
    for m in months:
        p = f'{env}/v/{m}/{sym}-5m-{m}.zip'
        if not os.path.exists(p):
            continue
        z = zipfile.ZipFile(p)
        parts.append(pd.read_csv(z.open(z.namelist()[0]), usecols=['open_time'] + C.COLS))
    if not parts:
        return None
    d = pd.concat(parts).drop_duplicates('open_time').sort_values('open_time').reset_index(drop=True)
    d['source'] = 'vision'
    return d


def _log(env):
    p = env / 'reg' / 'access_log.jsonl'
    return [json.loads(l) for l in open(p)] if p.exists() else []


def test_member_load_matches_old_semantics(env):
    _zip(env, 'BTCUSDT', '2026-02', _frame([300000, 900000, 600000]))
    f2 = _frame([300000, 900000, 600000]); f1 = _frame([0, 300000, 100000])
    f1.loc[1, C.COLS] = f2.loc[0, C.COLS].values                       # 300000 duplicated across months with IDENTICAL values (the only case where the old tie-break is irrelevant)
    _zip(env, 'BTCUSDT', '2026-01', f1)                                 # unsorted rows, month order [02, 01]
    months = ['2026-02', '2026-01', '2026-03']                          # 2026-03 has no file
    new = C.load('BTCUSDT', months)
    ref = _old_reference(env, 'BTCUSDT', months)
    assert list(new.columns) == ['open_time'] + C.COLS + ['source']
    assert new.open_time.is_monotonic_increasing and new.open_time.is_unique
    assert list(new.open_time) == [0, 100000, 300000, 600000, 900000]
    assert (new.source == 'vision').all() and isinstance(new.index, pd.RangeIndex)
    pd.testing.assert_frame_equal(new, ref)
    rec = _log(env)[-1]
    assert rec['allowed'] and rec['symbol'] == 'BTCUSDT' and rec['months'] == months      # went through the central loader and its log


def test_none_when_no_month_file_exists(env):
    assert C.load('BTCUSDT', ['2026-01', '2026-02']) is None
    assert _log(env)[-1]['allowed'] is True and _log(env)[-1]['rows'] == 0


def test_every_member_symbol_form_is_accepted_by_the_wrapper(env):
    _zip(env, 'PAXGUSDT', '2026-01', _frame([0, 300000]))               # name-excluded member of the 910, outside family_v1
    assert len(C.load('PAXGUSDT', ['2026-01'])) == 2


# ------------------------------------------------------------------ guards are the central loader's ----------------------------------
@pytest.mark.parametrize('sym', ['NOSUCHUSDT', 'BTC_USDT', 'btcusdt', '', None, 5])
def test_out_of_territory_rejected_before_any_file_access(env, monkeypatch, sym):
    _zip(env, 'BTCUSDT', '2026-01', _frame([0]))
    for obj, name in ((os.path, 'exists'), (zipfile, 'ZipFile'), (pd, 'read_csv')):
        monkeypatch.setattr(obj, name, _boom)
    with pytest.raises(SystemExit) as e:
        C.load(sym, ['2026-01'])
    assert 'TERRITORY' in str(e.value)
    rec = _log(env)[-1]
    assert rec['allowed'] is False and rec['reason'].startswith('TERRITORY')


def test_out_of_territory_file_on_disk_is_not_readable_through_the_wrapper(env):
    _zip(env, 'ZZZZUSDT', '2026-01', _frame([0]))                       # archive exists on disk but is not a member
    with pytest.raises(SystemExit):
        C.load('ZZZZUSDT', ['2026-01'])


def test_holdout_months_still_denied_without_registration(env, monkeypatch):
    _zip(env, 'BTCUSDT', '2026-08', _frame([0, 300000]))
    _zip(env, 'BTCUSDT', '2026-11', _frame([0]))
    for m in ('2026-08', '2026-11'):
        with pytest.raises(SystemExit) as e:
            C.load('BTCUSDT', ['2026-01', m])
        assert 'registered hypothesis_id is required' in str(e.value)
    with pytest.raises(SystemExit):
        C.load('BTCUSDT', ['2026-08'], 'NOT_REGISTERED')
    assert all(r['allowed'] is False for r in _log(env))
    # denial happens before any data read
    for obj, name in ((os.path, 'exists'), (zipfile, 'ZipFile'), (pd, 'read_csv')):
        monkeypatch.setattr(obj, name, _boom)
    with pytest.raises(SystemExit):
        C.load('BTCUSDT', ['2026-09'])


def test_registered_hypothesis_passes_through_to_the_central_guard(env):
    hyp = env / 'h.md'
    hyp.write_text('h')
    (env / 'reg' / 'hypotheses.jsonl').write_text(json.dumps(dict(id='T1', file=str(hyp), sha256=hashlib.sha256(b'h').hexdigest(), allowed_months=['2026-08'])) + '\n')
    _zip(env, 'BTCUSDT', '2026-08', _frame([0, 300000]))
    assert len(C.load('BTCUSDT', ['2026-08'], 'T1')) == 2
    with pytest.raises(SystemExit) as e:
        C.load('BTCUSDT', ['2026-09'], 'T1')
    assert 'not in allowed_months' in str(e.value)
    hyp.write_text('edited')
    with pytest.raises(SystemExit) as e:
        C.load('BTCUSDT', ['2026-08'], 'T1')
    assert 'sha256 mismatch' in str(e.value)


def test_default_arguments_cannot_reach_holdout_through_the_wrapper(env):
    _zip(env, 'BTCUSDT', '2026-08', _frame([0]))
    with pytest.raises(SystemExit):
        C.load('BTCUSDT', C.MONTHS)                                    # full MONTHS list includes guarded months; the callers use MONTHS[:6]
    _zip(env, 'BTCUSDT', '2026-06', _frame([0]))
    assert len(C.load('BTCUSDT', C.MONTHS[:6])) == 1


def test_conflicting_duplicates_fail_explicitly_instead_of_guessing(env):
    _zip(env, 'BTCUSDT', '2026-01', _frame([0, 300000], base=1.0))
    _zip(env, 'BTCUSDT', '2026-02', _frame([300000, 600000], base=7.0))   # same open_time, different values
    with pytest.raises(ValueError):
        C.load('BTCUSDT', ['2026-01', '2026-02'])
    assert len(C.load('BTCUSDT', ['2026-01'])) == 2                         # no duplicates -> fine
