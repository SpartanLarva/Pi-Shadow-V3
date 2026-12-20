"""V3-ACCESS-002 tests: the legacy loader guard fails closed, with ONE logged denial, on any registry line it cannot safely interpret.
SYNTHETIC fixtures only (temporary directories): no market data, no holdout data, no real registry, no network, no Lab.
The loader's roots are placeholders in the published source, so every test points them at temporary directories (monkeypatch).
Run: python3 -m pytest -q -p no:cacheprovider data_contract/test_loader_legacy_registry.py"""
import hashlib, io, json, os, sys, zipfile
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pandas as pd
import pytest
import loader

SYM = 'BTCUSDT'            # a member of the observation territory
GUARDED, OPEN = '2026-08', '2026-01'
C40, E64 = 'a' * 40, 'b' * 64
CALLS = {                                   # every loader function that goes through the legacy guard
    'load': lambda m, h: loader.load(SYM, [m], h),
    'load_funding': lambda m, h: loader.load_funding(SYM, [m], h),
    'load_premium': lambda m, h: loader.load_premium(SYM, [m], h),
    'check_funding_months': lambda m, h: loader.check_funding_months([m], h),
    'check_premium_months': lambda m, h: loader.check_premium_months([m], h),
}


@pytest.fixture
def env(tmp_path, monkeypatch):
    for name in ('reg', 'v', 'vf', 'vp', 'q'):
        (tmp_path / name).mkdir()
    for attr, name in (('REG', 'reg'), ('V', 'v'), ('VF', 'vf'), ('VP', 'vp'), ('QUOTES', 'q')):
        monkeypatch.setattr(loader, attr, str(tmp_path / name))
    return tmp_path


def _zip(path, df, name='data.csv'):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    buf = io.StringIO(); df.to_csv(buf, index=False)
    with zipfile.ZipFile(path, 'w') as z:
        z.writestr(name, buf.getvalue())


def _put_data(env, month):
    k = pd.DataFrame({c: [1, 2] for c in loader.COLS})
    _zip(str(env / 'v' / month / f'{SYM}-5m-{month}.zip'), k)
    _zip(str(env / 'vf' / month / f'{SYM}-fundingRate-{month}.zip'),
         pd.DataFrame({'calc_time': [1, 2], 'funding_interval_hours': [8, 8], 'last_funding_rate': [0.1, 0.2]}))
    _zip(str(env / 'vp' / month / f'{SYM}-5m-{month}.zip'), k[['open_time', 'open', 'high', 'low', 'close']])


def _registry(env, *lines):
    """Write registry lines (dict -> JSON, str -> raw text, bytes -> raw bytes)."""
    out = b''
    for x in lines:
        raw = x if isinstance(x, bytes) else (x if isinstance(x, str) else json.dumps(x)).encode('utf-8')
        out += raw + b'\n'
    (env / 'reg' / 'hypotheses.jsonl').write_bytes(out)


def _legacy(env, hid='H1', months=(GUARDED,), content=b'hypothesis'):
    f = env / ('%s.md' % hid); f.write_bytes(content)
    return dict(id=hid, file=str(f), sha256=hashlib.sha256(content).hexdigest(), allowed_months=list(months),
                git_head=C40, registered_utc='2026-12-01T00:00:00Z')


def _v2_registration(hid='H1'):
    return dict(schema='registry/v2', type='registration', id=hid, component=5,
                protocol=dict(commit=C40, tree=C40, entrypoint='protocols/x.py', env_sha256=E64),
                roles={'Discovery': {'vision_5m': [GUARDED]}}, registered_utc='2026-12-01T00:00:00Z', expires_utc='2026-12-31T00:00:00Z')


def _v2_revocation(hid='H1'):
    return dict(schema='registry/v2', type='revocation', id=hid, revoked_utc='2026-12-10T00:00:00Z', reason='synthetic')


def _v3_envelope():
    return dict(seq=1, prev='0' * 64, ts='2026-12-05T00:00:00Z', rec=dict(type='registration', id='H1'), hash='1' * 64)


def _log(env):
    p = env / 'reg' / 'access_log.jsonl'
    return [json.loads(l) for l in open(p)] if p.exists() else []


@pytest.fixture
def no_disk(monkeypatch):
    """Any attempt to open a data file after the denial fails the test."""
    def boom(*a, **k):
        raise AssertionError('data read attempted')
    monkeypatch.setattr(loader.zipfile, 'ZipFile', boom)
    monkeypatch.setattr(loader.pd, 'read_csv', boom)
    monkeypatch.setattr(loader.pd, 'read_parquet', boom)


def _assert_one_denial(env, fn, hid='H1', month=GUARDED):
    before = len(_log(env))
    with pytest.raises(SystemExit) as e:
        CALLS[fn](month, hid)
    assert 'LOADER GUARD' in str(e.value)
    log = _log(env)
    assert len(log) == before + 1 and log[-1]['allowed'] is False and log[-1]['reason'] in str(e.value)
    return log[-1]['reason']


# ---------------------------------------------------------------- AC-01 / AC-02: registry/v2 records ------------------------------------
@pytest.mark.parametrize('fn', sorted(CALLS))
def test_ac01_v2_registration_denied_and_logged(env, no_disk, fn):
    _registry(env, _v2_registration())
    reason = _assert_one_denial(env, fn)
    assert 'not a legacy hypothesis record' in reason and "is the record of hypothesis_id 'H1'" in reason


@pytest.mark.parametrize('fn', sorted(CALLS))
def test_ac02_v2_registration_plus_revocation_denied_and_logged(env, no_disk, fn):
    _registry(env, _v2_registration(), _v2_revocation())
    reason = _assert_one_denial(env, fn)
    assert 'not a legacy hypothesis record' in reason


def test_v2_record_of_another_id_also_denies(env, no_disk):
    _registry(env, _legacy(env), _v2_registration('OTHER'))
    reason = _assert_one_denial(env, 'load')
    assert 'not a legacy hypothesis record' in reason and 'record of hypothesis_id' not in reason


# ---------------------------------------------------------------- AC-03: registry/v3 envelope; unguarded unchanged -----------------------
@pytest.mark.parametrize('fn', sorted(CALLS))
def test_ac03_v3_envelope_denies_every_guarded_request(env, no_disk, fn):
    _registry(env, _v3_envelope())
    _assert_one_denial(env, fn)
    _assert_one_denial(env, fn, hid=None)               # no id at all: the existing 'id required' denial happens first and is still one line


def test_ac03_envelope_denies_even_with_a_valid_legacy_record_present(env, no_disk):
    _registry(env, _legacy(env), _v3_envelope())
    _assert_one_denial(env, 'load')


@pytest.mark.parametrize('bad', [_v3_envelope(), _v2_registration(), 'not json', '[1, 2]'], ids=['v3', 'v2', 'text', 'array'])
def test_ac03_unguarded_months_keep_existing_behaviour(env, bad):
    _put_data(env, OPEN)
    _registry(env, bad)
    assert len(CALLS['load'](OPEN, None)) == 2
    assert len(CALLS['load_funding'](OPEN, None)) == 2
    assert len(CALLS['load_premium'](OPEN, None)) == 2
    CALLS['check_funding_months'](OPEN, None); CALLS['check_premium_months'](OPEN, None)
    log = _log(env)
    assert len(log) == 5 and all(r['allowed'] is True for r in log)


# ---------------------------------------------------------------- AC-04: malformed registry text / values --------------------------------
@pytest.mark.parametrize('bad', ['this is not json', '{"id": "H1", ', '{', 'null', '42', '"H1"', '[1, 2, 3]', 'true', '[{"id": "H1"}]'])
def test_ac04_non_json_and_non_object_values_denied(env, no_disk, bad):
    _registry(env, bad)
    reason = _assert_one_denial(env, 'load')
    assert 'registry line 1 is not' in reason


def test_ac04_malformed_line_after_a_valid_legacy_record_still_denies(env, no_disk):
    _registry(env, _legacy(env), 'garbage')
    assert 'registry line 2 is not valid JSON' in _assert_one_denial(env, 'load')


def test_ac04_deeply_nested_json_does_not_escape_as_recursion_error(env, no_disk):
    _registry(env, '[' * 200000)
    _assert_one_denial(env, 'load')


def test_ac04_non_utf8_bytes_denied(env, no_disk):
    _registry(env, b'\xff\xfe\x00{"id":"H1"}')
    reason = _assert_one_denial(env, 'load')
    assert 'cannot be read' in reason or 'not valid JSON' in reason


@pytest.mark.parametrize('mutate', [lambda r: r.pop('file'), lambda r: r.pop('sha256'), lambda r: r.pop('allowed_months'), lambda r: r.pop('id'),
                                     lambda r: r.update(id=7), lambda r: r.update(file=None), lambda r: r.update(sha256=5),
                                     lambda r: r.update(allowed_months='2026-08'), lambda r: r.update(schema='registry/v9')],
                         ids=['no-file', 'no-sha', 'no-months', 'no-id', 'int-id', 'null-file', 'int-sha', 'str-months', 'schema-key'])
def test_ac04_record_without_the_legacy_shape_denied(env, no_disk, mutate):
    rec = _legacy(env); mutate(rec)
    _registry(env, rec)
    assert 'not a legacy hypothesis record' in _assert_one_denial(env, 'load')


def test_each_denial_is_exactly_one_log_line_over_many_calls(env, no_disk):
    _registry(env, _v2_registration())
    for i in range(1, 6):
        _assert_one_denial(env, 'load')
        assert len(_log(env)) == i


def test_territory_check_still_comes_first_and_unconditionally(env, no_disk):
    _registry(env, _v3_envelope())
    with pytest.raises(SystemExit) as e:
        loader.load('NOSUCHUSDT', [GUARDED], 'H1')
    assert 'TERRITORY' in str(e.value)
    log = _log(env)
    assert len(log) == 1 and log[0]['allowed'] is False and log[0]['reason'].startswith('TERRITORY')


# ---------------------------------------------------------------- AC-05: valid legacy semantics preserved --------------------------------
def test_valid_legacy_registration_still_loads_and_logs_allowed(env):
    _put_data(env, GUARDED)
    _registry(env, _legacy(env))
    assert len(loader.load(SYM, [GUARDED], 'H1')) == 2
    assert _log(env)[-1]['allowed'] is True and _log(env)[-1]['hypothesis_id'] == 'H1'


def test_last_matching_legacy_record_wins(env):
    _put_data(env, GUARDED)
    first = _legacy(env, months=('2026-09',)); second = _legacy(env, months=(GUARDED,))
    _registry(env, first, second)
    assert len(loader.load(SYM, [GUARDED], 'H1')) == 2
    _registry(env, second, first)
    with pytest.raises(SystemExit) as e:
        loader.load(SYM, [GUARDED], 'H1')
    assert 'not in allowed_months' in str(e.value)


@pytest.mark.parametrize('lines,n', [(('',), 1), (('   ',), 1), (('\t',), 1), (('', 'LEGACY'), 1), (('LEGACY', ''), 2), (('LEGACY', '   '), 2),
                                     (('   ', 'LEGACY'), 1), (('LEGACY', '\t ', 'LEGACY'), 2)],
                         ids=['empty', 'spaces', 'tab', 'empty-before', 'empty-after', 'spaces-after', 'spaces-before', 'spaces-between'])
@pytest.mark.parametrize('fn', sorted(CALLS))
def test_blank_and_whitespace_lines_denied_and_logged_once(env, no_disk, fn, lines, n):
    _registry(env, *[_legacy(env) if x == 'LEGACY' else x for x in lines])
    reason = _assert_one_denial(env, fn)
    assert 'registry line %d is blank or whitespace-only' % n in reason


def test_blank_line_does_not_affect_unguarded_months(env):
    _put_data(env, OPEN)
    _registry(env, '', '   ', _legacy(env))
    assert len(CALLS['load'](OPEN, None)) == 2
    assert len(CALLS['load_funding'](OPEN, None)) == 2
    assert len(CALLS['load_premium'](OPEN, None)) == 2
    assert all(r['allowed'] is True for r in _log(env)) and len(_log(env)) == 3


def test_missing_registry_file_still_means_not_registered(env, no_disk):
    assert 'is not registered' in _assert_one_denial(env, 'load', hid='ZZ')


def test_unregistered_id_hash_mismatch_and_month_denials_unchanged(env, no_disk):
    _registry(env, _legacy(env))
    assert 'is not registered' in _assert_one_denial(env, 'load', hid='ZZ')
    assert 'not in allowed_months' in _assert_one_denial(env, 'load', month='2026-10')
    (env / 'H1.md').write_bytes(b'edited')
    assert 'sha256 mismatch' in _assert_one_denial(env, 'load')


def test_legacy_records_with_extra_keys_are_accepted(env):
    _put_data(env, GUARDED)
    rec = _legacy(env); rec['note'] = 'extra'
    _registry(env, rec)
    assert len(loader.load(SYM, [GUARDED], 'H1')) == 2
