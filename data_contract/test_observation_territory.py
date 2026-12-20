"""V3-TERRITORY-005 tests: the global observation-territory authority and its enforcement in data_contract/loader.py.
SYNTHETIC fixtures only (temporary directories). No market data, no holdout data, no real registry, no network.
The loader's data roots are placeholders in the published source, so every test points them at temporary directories (monkeypatch).
Run: python3 -m pytest -q -p no:cacheprovider data_contract/test_observation_territory.py"""
import csv, hashlib, io, json, os, sys, zipfile
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import pandas as pd
import pytest
import observation_territory as ot
import loader

MANIFEST = os.path.join(HERE, ot.MANIFEST_NAME)
S5 = os.path.join(HERE, 'symbol_classification_20261206.csv')
S6 = os.path.join(HERE, 'vision_symbol_month_contract_v1_1_20261206.csv')


def _rows(p):
    return list(csv.DictReader(open(p, encoding='utf8')))


# ---------------------------------------------------------------- authority: membership ------------------------------------------------
def test_territory_is_exactly_the_reviewed_910():
    t = ot.get_observation_territory()
    s5 = {r['symbol'] for r in _rows(S5)}
    s6 = {r['symbol'] for r in _rows(S6)}
    assert len(t) == 910 and t == s5 == s6
    assert hashlib.sha256(('\n'.join(sorted(t)) + '\n').encode('utf8')).hexdigest() == ot.PINNED_SYMBOLS_SHA256


def test_territory_is_immutable_and_stable():
    t = ot.get_observation_territory()
    assert isinstance(t, frozenset) and ot.get_observation_territory() is t
    with pytest.raises(AttributeError):
        t.add('FOOUSDT')
    with pytest.raises(AttributeError):
        t.discard('BTCUSDT')


def test_membership_is_by_archive_presence_not_class_or_status():
    t = ot.get_observation_territory()
    rows = _rows(S5)
    fam = {r['symbol'] for r in rows if r['family_v1'] == 'True'}
    non = {r['symbol'] for r in rows if r['family_v1'] != 'True'}
    assert len(fam) == 655 and len(non) == 255
    assert fam < t and non < t                                  # family is a strict subset; all 255 non-family members are inside
    assert {'PAXGUSDT', 'XAUTUSDT', 'USDCUSDT'} <= t
    assert {'AERGOUSDT', 'BDXNUSDT', 'BTCSTUSDT', 'SXPUSDT'} <= t   # the 4 manually classified delisted symbols
    assert sum(1 for r in rows if r['status_today'] == 'SETTLING' and r['symbol'] in t) == 137
    assert not any(r['class_source'] == 'manual' and r['symbol'] not in t for r in rows)


def test_non_members_and_spellings_are_outside():
    t = ot.get_observation_territory()
    for s in ('NOSUCHUSDT', 'BTCUSDC', 'BTC_USDT', 'btcusdt', 'BTCUSDT ', ''):
        assert s not in t


def test_manifest_has_no_class_or_status_fields_per_symbol():
    m = json.load(open(MANIFEST, encoding='utf8'))
    assert all(isinstance(s, str) for s in m['symbols']) and m['symbol_count'] == 910 and m['symbol_format'] == 'BASEUSDT'
    assert m['provenance']['classification']['git_blob_sha1'] == '0769a811999064836c016b6973a770dd09ddc975'
    assert m['provenance']['symbol_month_contract']['git_blob_sha1'] == '81df309584e7f62fcd201c6ce8505df948d4d689'
    assert any('NOT VERIFIED' in x for x in m['provenance']['not_verified'])


# ---------------------------------------------------------------- authority: integrity -----------------------------------------------
def _variant(tmp_path, mutate):
    m = json.load(open(MANIFEST, encoding='utf8'))
    mutate(m)
    p = tmp_path / 'm.json'
    p.write_text(json.dumps(m, ensure_ascii=False), encoding='utf8')
    return str(p)


def _rehash(m):
    m['symbol_count'] = len(m['symbols'])
    m['symbols_sha256'] = ot._symbols_sha256(m['symbols'])


def test_manifest_variants_fail_explicitly(tmp_path):
    assert ot._load(MANIFEST) == ot.get_observation_territory()
    cases = {
        'extra symbol, consistent hash': lambda m: (m['symbols'].append('ZZZZUSDT'), _rehash(m)),
        'dropped symbol, consistent hash': lambda m: (m['symbols'].pop(5), _rehash(m)),
        'extra symbol, stale hash': lambda m: m['symbols'].append('ZZZZUSDT'),
        'unsorted': lambda m: m['symbols'].reverse(),
        'duplicate symbol': lambda m: (m['symbols'].insert(1, m['symbols'][0]), _rehash(m)),
        'legacy spelling inside manifest': lambda m: (m['symbols'].__setitem__(0, 'BTC_USDT'), _rehash(m)),
        'wrong format tag': lambda m: m.__setitem__('symbol_format', 'BASE_USDT'),
        'bad count': lambda m: m.__setitem__('symbol_count', 909),
        'no symbols': lambda m: m.__setitem__('symbols', []),
    }
    for name, f in cases.items():
        with pytest.raises(ot.TerritoryError):
            ot._load(_variant(tmp_path, f))
    with pytest.raises(ot.TerritoryError):
        ot._load(str(tmp_path / 'missing.json'))
    (tmp_path / 'junk.json').write_bytes(b'\xff\xfe not json')
    with pytest.raises(ot.TerritoryError):
        ot._load(str(tmp_path / 'junk.json'))
    (tmp_path / 'dupkey.json').write_text('{"symbols": [], "symbols": []}')
    with pytest.raises(ot.TerritoryError):
        ot._load(str(tmp_path / 'dupkey.json'))


# ---------------------------------------------------------------- single spelling boundary ---------------------------------------------
def test_canonicalize_table():
    assert ot.canonicalize('BTCUSDT') == 'BTCUSDT'
    assert ot.canonicalize('1000PEPEUSDT') == '1000PEPEUSDT'
    assert ot.canonicalize('币安人生USDT') == '币安人生USDT'
    assert ot.canonicalize('BTC_USDT', allow_legacy=True) == 'BTCUSDT'
    assert ot.canonicalize('币安人生_USDT', allow_legacy=True) == '币安人生USDT'
    bad = ['', ' ', 'BTCUSDT ', ' BTCUSDT', 'BTC USDT', 'BTC/USDT', 'USDT', '_USDT', 'BTC_USD', 'BTC_USDC', 'BTC__USDT', 'A_B_USDT', 'BTCUSD', 'BTCUSDC',
           'BTCUSDT_250328', 'BTC_USDT_250328', None, 5, b'BTCUSDT', ['BTCUSDT']]
    for b in bad:
        with pytest.raises(ot.TerritoryError):
            ot.canonicalize(b, allow_legacy=True)
    with pytest.raises(ot.TerritoryError):
        ot.canonicalize('BTC_USDT')                                # legacy not accepted unless asked


def test_require_in_territory_never_intersects():
    assert ot.require_in_territory(['BTCUSDT', 'ETHUSDT', 'BTCUSDT']) == frozenset({'BTCUSDT', 'ETHUSDT'})
    with pytest.raises(ot.TerritoryError) as e:
        ot.require_in_territory(['BTCUSDT', 'NOSUCHUSDT', 'NOPEUSDT'])
    assert 'NOPEUSDT' in str(e.value) and 'NOSUCHUSDT' in str(e.value)


# ---------------------------------------------------------------- loader fixtures ---------------------------------------------------
@pytest.fixture
def env(tmp_path, monkeypatch):
    for name in ('reg', 'v', 'vf', 'vp', 'q'):
        (tmp_path / name).mkdir()
    monkeypatch.setattr(loader, 'REG', str(tmp_path / 'reg'))
    monkeypatch.setattr(loader, 'V', str(tmp_path / 'v'))
    monkeypatch.setattr(loader, 'VF', str(tmp_path / 'vf'))
    monkeypatch.setattr(loader, 'VP', str(tmp_path / 'vp'))
    monkeypatch.setattr(loader, 'QUOTES', str(tmp_path / 'q'))
    return tmp_path


def _zip_csv(path, df):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr('x.csv', df.to_csv(index=False))


def _klines():
    return pd.DataFrame({c: [1, 2] for c in loader.COLS})


def _log(env):
    p = env / 'reg' / 'access_log.jsonl'
    return [json.loads(l) for l in open(p)] if p.exists() else []


def _put_5m(env, sym, month):
    _zip_csv(str(env / 'v' / month / f'{sym}-5m-{month}.zip'), _klines())


def _put_funding(env, sym, month):
    _zip_csv(str(env / 'vf' / month / f'{sym}-fundingRate-{month}.zip'), pd.DataFrame({'calc_time': [1, 2], 'funding_interval_hours': [8, 8], 'last_funding_rate': [0.1, 0.2]}))


def _put_premium(env, sym, month):
    _zip_csv(str(env / 'vp' / month / f'{sym}-5m-{month}.zip'), _klines())


def _put_quotes(env, day='2026-11-11'):
    d = env / 'q' / day[:7] / day
    d.mkdir(parents=True)
    rows = [('BTC_USDT', 1), ('ETH_USDT', 2), ('BTC_USDT', 3), ('BTCUSDT', 4), ('FOO_USDT', 5), ('FOOUSDT', 6), ('bad sym', 7), ('BTC_USDT_250328', 8), ('USDC_USDC', 9), ('币安人生_USDT', 10)]
    pd.DataFrame({'timestamp': [r[1] for r in rows], 'symbol': [r[0] for r in rows], 'mid': [1.0] * len(rows)}).to_parquet(d / 'a.parquet')
    pd.DataFrame({'timestamp': [11], 'symbol': [None], 'mid': [1.0]}).to_parquet(d / 'b.parquet')


def _no_disk(monkeypatch):
    """Any attempt to open a data file or glob the disk fails the test: proves the denial happens before reading."""
    def boom(*a, **k):
        raise AssertionError('data read attempted')
    monkeypatch.setattr(loader.zipfile, 'ZipFile', boom)
    monkeypatch.setattr(loader.pd, 'read_csv', boom)
    monkeypatch.setattr(loader.pd, 'read_parquet', boom)
    import glob
    monkeypatch.setattr(glob, 'glob', boom)


# ---------------------------------------------------------------- loader: load / load_funding / load_premium ---------------------------
def test_members_are_read_and_logged(env):
    for s in ('BTCUSDT', 'PAXGUSDT', 'AERGOUSDT'):                       # includes a name-excluded and a delisted member
        _put_5m(env, s, '2026-01'); _put_funding(env, s, '2026-01'); _put_premium(env, s, '2026-01')
        assert len(loader.load(s, ['2026-01'])) == 2
        assert len(loader.load_funding(s, ['2026-01'])) == 2
        assert len(loader.load_premium(s, ['2026-01'])) == 2
    log = _log(env)
    assert len(log) == 9 and all(r['allowed'] for r in log)


@pytest.mark.parametrize('sym', ['NOSUCHUSDT', 'BTCUSDC', 'BTC_USDT', 'btcusdt', '', ' BTCUSDT', 'BTC/USDT', None, 5, ['BTCUSDT']])
def test_out_of_territory_or_malformed_denied_before_any_read(env, monkeypatch, sym):
    _no_disk(monkeypatch)
    for fn in (loader.load, loader.load_funding, loader.load_premium):
        with pytest.raises(SystemExit) as e:
            fn(sym, ['2026-01'])
        assert 'TERRITORY' in str(e.value)
    log = _log(env)
    assert len(log) == 3 and all((not r['allowed']) and r['reason'].startswith('TERRITORY') for r in log)


def test_territory_denial_applies_even_with_registered_holdout_access(env, monkeypatch):
    hyp = env / 'h.md'; hyp.write_text('hypothesis')
    entry = dict(id='T1', file=str(hyp), sha256=hashlib.sha256(b'hypothesis').hexdigest(), allowed_months=['2026-08'])
    (env / 'reg' / 'hypotheses.jsonl').write_text(json.dumps(entry) + '\n')
    _put_5m(env, 'BTCUSDT', '2026-08')
    assert len(loader.load('BTCUSDT', ['2026-08'], 'T1')) == 2             # holdout path still works for a member
    _no_disk(monkeypatch)
    with pytest.raises(SystemExit) as e:
        loader.load('NOSUCHUSDT', ['2026-08'], 'T1')
    assert 'TERRITORY' in str(e.value)


# ---------------------------------------------------------------- loader: existing guards preserved -----------------------------------
def test_holdout_and_registration_guards_unchanged(env):
    _put_5m(env, 'BTCUSDT', '2026-08'); _put_5m(env, 'BTCUSDT', '2026-01')
    for fn in (loader.load, loader.load_funding, loader.load_premium):
        with pytest.raises(SystemExit) as e:
            fn('BTCUSDT', ['2026-08'])
        assert 'registered hypothesis_id is required' in str(e.value)
    with pytest.raises(SystemExit) as e:
        loader.load('BTCUSDT', ['2026-09'], 'ZZ')
    assert 'not registered' in str(e.value)
    hyp = env / 'h.md'; hyp.write_text('x')
    entry = dict(id='T1', file=str(hyp), sha256=hashlib.sha256(b'x').hexdigest(), allowed_months=['2026-08'])
    (env / 'reg' / 'hypotheses.jsonl').write_text(json.dumps(entry) + '\n')
    assert len(loader.load('BTCUSDT', ['2026-08'], 'T1')) == 2
    with pytest.raises(SystemExit) as e:
        loader.load('BTCUSDT', ['2026-10'], 'T1')
    assert 'not in allowed_months' in str(e.value)
    hyp.write_text('x edited')
    with pytest.raises(SystemExit) as e:
        loader.load('BTCUSDT', ['2026-08'], 'T1')
    assert 'sha256 mismatch' in str(e.value)
    assert len(loader.load('BTCUSDT', ['2026-01'])) == 2                    # pre-guard month needs no id
    loader.check_funding_months(['2026-06']); loader.check_premium_months(['2026-06'])
    with pytest.raises(SystemExit):
        loader.check_funding_months(['2026-08'])
    with pytest.raises(SystemExit):
        loader.check_premium_months(['2026-09'])
    assert all('ts' in r and 'user' in r and 'script_sha256' in r for r in _log(env))     # logging fields intact


# ---------------------------------------------------------------- loader: quotes -----------------------------------------------------
def test_quotes_none_means_territory_not_disk(env):
    _put_quotes(env)
    x = loader.load_quotes(['2026-11-11'], purpose='test')
    assert sorted(x.symbol.unique()) == sorted(['BTC_USDT', 'ETH_USDT', 'BTCUSDT', '币安人生_USDT'])   # on-disk spelling preserved
    assert len(x) == 5                                                      # 2 BTC_USDT + ETH + BTCUSDT + CJK; FOO*, malformed, USDC_USDC and None excluded
    rec = _log(env)[-1]
    assert rec['allowed'] and rec['symbols'] == 'territory' and rec['rows_outside_territory'] == 6 and rec['rows'] == 5


def test_quotes_explicit_canonical_and_legacy(env):
    _put_quotes(env)
    x = loader.load_quotes(['2026-11-11'], symbols=['BTC_USDT'], purpose='test')
    assert set(x.symbol) == {'BTC_USDT', 'BTCUSDT'} and len(x) == 3         # legacy request equals the canonical symbol; both on-disk spellings match
    y = loader.load_quotes(['2026-11-11'], symbols=['BTCUSDT', 'ETH_USDT'], purpose='test')
    assert set(y.symbol) == {'BTC_USDT', 'BTCUSDT', 'ETH_USDT'}
    z = loader.load_quotes(['2026-11-11'], symbols=('ETHUSDT',), purpose='test', columns=['timestamp'])
    assert list(z.columns) == ['timestamp'] and len(z) == 1                  # symbol column used for filtering is not leaked when not requested
    w = loader.load_quotes(['2026-11-11'], symbols=['ETHUSDT'], purpose='test', columns=['timestamp', 'symbol'])
    assert list(w.columns) == ['timestamp', 'symbol']


@pytest.mark.parametrize('req', [['BTC_USDT', 'FOO_USDT'], ['BTCUSDT', 'NOSUCHUSDT'], ['BTC_USDT_250328'], ['bad sym'], [''], [None], [5], [], 'BTCUSDT', b'BTCUSDT', 5, ['BTC_USD']])
def test_quotes_bad_requests_denied_before_read(env, monkeypatch, req):
    _put_quotes(env)
    _no_disk(monkeypatch)
    with pytest.raises(SystemExit) as e:
        loader.load_quotes(['2026-11-11'], symbols=req, purpose='test')
    assert 'TERRITORY' in str(e.value)
    rec = _log(env)[-1]
    assert rec['allowed'] is False and rec['reason'].startswith('TERRITORY')


def test_quotes_existing_guards_preserved(env, monkeypatch):
    _put_quotes(env)
    with pytest.raises(SystemExit) as e:
        loader.load_quotes(['2026-11-11'])
    assert 'purpose' in str(e.value)
    with pytest.raises(SystemExit) as e:
        loader.load_quotes(['2026-12-05'], purpose='test')
    assert 'holdout' in str(e.value)
    with pytest.raises(SystemExit):
        loader.load_quotes(['2026-12-04', '2026-12-06'], purpose='test')
    with pytest.raises(SystemExit):
        loader.check_quotes_days(['2026-12-08'], purpose='test')
    loader.check_quotes_days(['2026-11-20'], purpose='test')
    x = loader.load_quotes(['2026-11-11'], symbols=['ETH_USDT'], purpose='test')
    assert len(x) == 1 and _log(env)[-1]['purpose'] == 'test'


def test_quotes_no_files_returns_none_without_error(env):
    assert loader.load_quotes(['2026-11-12'], purpose='test') is None


def test_manifest_failure_denies_instead_of_falling_back(env, monkeypatch):
    def broken():
        raise ot.TerritoryError('manifest unreadable')
    monkeypatch.setattr(ot, 'get_observation_territory', broken)
    for call in (lambda: loader.load('BTCUSDT', ['2026-01']), lambda: loader.load_quotes(['2026-11-11'], purpose='t'),
                 lambda: loader.load_quotes(['2026-11-11'], symbols=['BTCUSDT'], purpose='t')):
        with pytest.raises(SystemExit) as e:
            call()
        assert 'TERRITORY' in str(e.value)
