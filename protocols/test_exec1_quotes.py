"""V3-TERRITORY-008 tests: EXEC-1 quote reads go through loader.load_quotes (symbols=None, exact days/columns, EXEC-1 purpose).
SYNTHETIC temporary parquet files only; no raw data. Scripts are executed with runpy inside a temporary working directory; execution is stopped by a spy
immediately after the quote call, so no analysis runs and nothing can be written under protocols/results/. Run:
python3 -m pytest -q -p no:cacheprovider protocols/test_exec1_quotes.py"""
import ast, hashlib, json, os, runpy, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, 'data_contract'))
import numpy as np
import pandas as pd
import pytest
import loader

SCRIPTS = {'exec1.py': ['timestamp', 'symbol', 'spr_bps_med', 'bid_usd_med', 'ask_usd_med', 'mid_last'],
           'exec1_report.py': ['symbol', 'spr_bps_med', 'bid_usd_med', 'ask_usd_med']}
DAYS = [str(d.date()) for d in pd.date_range('2026-11-11', '2026-12-04')]
RESULT = 'protocols/results/EXEC1_placements_20261208.parquet'


class Stop(Exception):
    pass


def _src(name):
    return open(os.path.join(HERE, name), encoding='utf8').read()


def _tree_hash(d):
    h = hashlib.sha256()
    for r, _, fs in sorted(os.walk(d)):
        for f in sorted(fs):
            h.update(os.path.join(r, f).encode()); h.update(open(os.path.join(r, f), 'rb').read())
    return h.hexdigest()


# ------------------------------------------------------------------ static boundary ----------------------------------------------------
@pytest.mark.parametrize('name', list(SCRIPTS))
def test_no_direct_quote_discovery_or_read_remains(name):
    tree = ast.parse(_src(name))
    imported = {a.name.split('.')[0] for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert 'glob' not in imported and 'zipfile' not in imported
    assert 'raw/quotes_1m' not in _src(name).split('"""', 2)[2]          # the data-root constant is gone from code (docstring may mention the source)
    assert '<DATA_ROOT>' not in _src(name)
    calls = [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)]
    reads = [c for c in calls if c.func.attr == 'read_parquet']
    if name == 'exec1.py':
        assert reads == []
    else:                                                                   # only the derived-result read is allowed, with its literal path unchanged
        assert len(reads) == 1 and ast.literal_eval(reads[0].args[0]) == RESULT
    lq = [c for c in calls if c.func.attr == 'load_quotes' and isinstance(c.func.value, ast.Name) and c.func.value.id == 'loader']
    assert len(lq) == 1
    kw = {k.arg for k in lq[0].keywords}
    assert kw == {'purpose', 'columns'}                                     # no symbols= argument: the loader resolves None to the territory
    assert [ast.literal_eval(e) for e in next(k for k in lq[0].keywords if k.arg == 'columns').value.elts] == SCRIPTS[name]
    assert "assert days[-1]<'2026-12-05'" in _src(name).replace(' ', '') or "days[-1]<'2026-12-05'" in _src(name)


def test_exec1_report_result_read_is_still_before_the_quote_read():
    s = _src('exec1_report.py')
    assert s.index(RESULT) < s.index('loader.load_quotes')


# ------------------------------------------------------------------ synthetic data --------------------------------------------------
def _quotes(env, day, rows):
    d = env / 'q' / day[:7] / day
    d.mkdir(parents=True, exist_ok=True)
    n = len(rows)
    df = pd.DataFrame({'timestamp': pd.to_datetime([f'{day} 00:{i:02d}:00' for i in range(n)], utc=True),
                       'symbol': [r[0] for r in rows], 'n': np.arange(n), 'spr_bps_min': 1.0, 'spr_bps_med': [r[1] for r in rows], 'spr_bps_p90': 2.0, 'spr_bps_max': 3.0,
                       'bid_usd_med': 100.0 + np.arange(n), 'ask_usd_med': 200.0 + np.arange(n), 'mid_last': 10.0 + np.arange(n)})
    df.to_parquet(d / 'a.parquet')
    return df


@pytest.fixture
def env(tmp_path, monkeypatch):
    for n in ('reg', 'q'):
        (tmp_path / n).mkdir()
    monkeypatch.setattr(loader, 'REG', str(tmp_path / 'reg'))
    monkeypatch.setattr(loader, 'QUOTES', str(tmp_path / 'q'))
    _quotes(tmp_path, '2026-11-11', [('BTC_USDT', 1.5), ('ETH_USDT', 2.5), ('NOSUCH_USDT', 9.0), ('BTCUSDT', 3.5)])
    _quotes(tmp_path, '2026-11-12', [('ETH_USDT', 4.5), ('BTC_USDT', 5.5)])
    _quotes(tmp_path, '2026-12-05', [('BTC_USDT', 6.5)])               # holdout day present on disk: must never be returned
    _quotes(tmp_path, '2026-12-06', [('BTC_USDT', 6.5)])
    work = tmp_path / 'work'
    (work / 'protocols' / 'results').mkdir(parents=True)
    pd.DataFrame({'sym': ['BTC_USDT'], 'day': [pd.Timestamp('2026-11-11')], 'spr0': [1.0]}).to_parquet(work / RESULT)
    monkeypatch.chdir(work)
    return tmp_path


def _log(env):
    p = env / 'reg' / 'access_log.jsonl'
    return [json.loads(l) for l in open(p)] if p.exists() else []


def _run(name, monkeypatch):
    """Execute the real script file; capture the arguments of its load_quotes call and the real loader result; stop right after the call."""
    seen = {}
    real = loader.load_quotes

    def spy(days, *a, **k):
        seen['days'], seen['a'], seen['k'] = days, a, k
        seen['frame'] = real(days, *a, **k)
        raise Stop()
    monkeypatch.setattr(loader, 'load_quotes', spy)
    monkeypatch.setattr(pd.DataFrame, 'to_parquet', lambda *a, **k: (_ for _ in ()).throw(AssertionError('result write attempted')))
    with pytest.raises(Stop):
        runpy.run_path(os.path.join(HERE, name), run_name='__main__')
    return seen


def _old_reader(env, columns):
    """The pre-TERRITORY-008 logic: sorted glob over the day folders in range, read the columns of each file, concatenate (members only, for parity)."""
    import glob
    fs = [f for f in sorted(glob.glob(str(env / 'q') + '/20*/20*/*.parquet')) if '2026-11-11' <= os.path.basename(os.path.dirname(f)) <= '2026-12-04']
    return pd.concat([pd.read_parquet(f, columns=columns) for f in fs], ignore_index=True)


# ------------------------------------------------------------------ script-level wiring and parity -----------------------------------------
@pytest.mark.parametrize('name', list(SCRIPTS))
def test_script_calls_central_loader_with_exact_arguments(env, monkeypatch, name):
    seen = _run(name, monkeypatch)
    assert seen['days'] == DAYS and len(DAYS) == 24 and DAYS[0] == '2026-11-11' and DAYS[-1] == '2026-12-04'
    assert seen['a'] == () and set(seen['k']) == {'purpose', 'columns'} and 'symbols' not in seen['k']
    assert seen['k']['columns'] == SCRIPTS[name]
    assert 'EXEC-1' in seen['k']['purpose'] and 'execution' in seen['k']['purpose'].lower()
    if name == 'exec1.py':
        assert 'markout' in seen['k']['purpose'].lower()                 # price-direction use is stated, not hidden behind 'descriptive' alone
    else:
        assert 'no price direction' in seen['k']['purpose'].lower()


@pytest.mark.parametrize('name', list(SCRIPTS))
def test_parity_with_old_reader_on_member_rows_and_legacy_spelling(env, monkeypatch, name):
    seen = _run(name, monkeypatch)
    new = seen['frame']
    old = _old_reader(env, SCRIPTS[name])
    old = old[old.symbol != 'NOSUCH_USDT'].reset_index(drop=True)         # the only intended difference: non-members are removed
    assert list(new.columns) == SCRIPTS[name]                            # selected columns only ('n', spr_* extras absent), same order
    pd.testing.assert_frame_equal(new, old)                              # values, row order, dtypes
    assert set(new.symbol) == {'BTC_USDT', 'ETH_USDT', 'BTCUSDT'}        # legacy spelling preserved as stored
    assert not (new.symbol == 'NOSUCH_USDT').any()


@pytest.mark.parametrize('name', list(SCRIPTS))
def test_non_member_counted_and_access_logged_with_purpose_and_reserve_overlap(env, monkeypatch, name):
    seen = _run(name, monkeypatch)
    rec = _log(env)[-1]
    assert rec['kind'] == 'quotes' and rec['allowed'] is True
    assert rec['purpose'] == seen['k']['purpose'] and rec['symbols'] == 'territory'
    assert rec['rows_outside_territory'] == 1 and rec['rows'] == len(seen['frame']) == 5
    assert rec['reserve_overlap'] is True                                # 2026-11-11.. overlaps QUOTES_RESERVE_FROM (2026-10-01); logged, not denied
    assert rec['days'] == ['2026-11-11', '2026-12-04'] and rec['n_days'] == 24


@pytest.mark.parametrize('name', list(SCRIPTS))
def test_holdout_days_on_disk_are_not_returned(env, monkeypatch, name):
    seen = _run(name, monkeypatch)
    if 'timestamp' in seen['frame']:
        assert seen['frame'].timestamp.max() < pd.Timestamp('2026-12-05', tz='UTC')
    assert len(seen['frame']) == 5                                       # 3 member rows (day 1) + 2 (day 2); the 12-05 and 12-06 files add nothing


# ------------------------------------------------------------------ loader denials the scripts rely on ------------------------------------
def test_holdout_day_denied_and_logged(env):
    for days in (['2026-12-05'], DAYS + ['2026-12-05'], ['2026-12-31']):
        with pytest.raises(SystemExit) as e:
            loader.load_quotes(days, purpose='EXEC-1 execution friction')
        assert 'holdout' in str(e.value)
    assert all(r['allowed'] is False for r in _log(env)) and len(_log(env)) == 3


@pytest.mark.parametrize('purpose', [None, '', '   ', '\t\n'])
def test_missing_or_blank_purpose_denied_and_logged(env, purpose):
    with pytest.raises(SystemExit) as e:
        loader.load_quotes(DAYS, purpose=purpose, columns=SCRIPTS['exec1.py'])
    assert 'purpose' in str(e.value)
    rec = _log(env)[-1]
    assert rec['allowed'] is False and 'purpose' in rec['reason']


# ------------------------------------------------------------------ historical preservation ------------------------------------------------
def test_results_directory_not_touched_by_running_the_scripts(env, monkeypatch):
    repo_results = os.path.join(ROOT, 'protocols', 'results')
    before = _tree_hash(repo_results)
    for name in SCRIPTS:
        _run(name, monkeypatch)
    assert _tree_hash(repo_results) == before
    assert os.listdir(os.path.join(os.getcwd(), 'protocols', 'results')) == ['EXEC1_placements_20261208.parquet']   # cwd copy untouched too
