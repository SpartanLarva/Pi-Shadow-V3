"""V3-RESEARCH-ARCH-001-R67 offline SOURCE-LEVEL tests for sql/rss_register_generation.sql (F2), sql/rss_finalize_generation.sql (F3),
sql/rss_register_kind_contract.sql, sql/rss_kind_contract_format_schema.sql, sql/r67_publication_roles_grants.sql and the first L2 definition file.

What this file is: static checks on the text of the SQL sources (comments stripped first) and an independent recomputation of the L2 canonical bytes and
SHA-256 from the committed definition file. It executes no SQL, starts no database and imports no database driver.
What this file is NOT: it does not run any function; syntax, name resolution, runtime branches, locking, grants and triggers are verified only by the Lab harness.

Run: python3 -m pytest -q -p no:cacheprovider sql/test_rss_register_finalize_generation.py"""
import hashlib
import json
import os
import re
import sys
import unicodedata

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)


def _read(p):
    with open(p, encoding='utf8') as f:
        return f.read()


def _strip(text):
    out = []
    for line in text.split('\n'):
        res, in_str, i = [], False, 0
        while i < len(line):
            ch = line[i]
            if ch == "'":
                in_str = not in_str
            if not in_str and line.startswith('--', i):
                break
            res.append(ch)
            i += 1
        out.append(''.join(res))
    return '\n'.join(out)


def _norm(path):
    return re.sub(r'\s+', ' ', _strip(_read(os.path.join(HERE, path)))).strip()


F2 = _norm('rss_register_generation.sql')
F3 = _norm('rss_finalize_generation.sql')
KW = _norm('rss_register_kind_contract.sql')
SCH = _norm('rss_kind_contract_format_schema.sql')
GR = _norm('r67_publication_roles_grants.sql')


def _in_order(text, tokens):
    pos = -1
    for t in tokens:
        i = text.find(t, pos + 1)
        assert i >= 0, 'missing or out of order: %r' % t
        pos = i


# ---------------------------------------------------------------- F2
def test_f2_attributes():
    assert "SECURITY DEFINER SET search_path = pg_catalog, rss SET rss.writer_ctx = 'controlled'" in F2
    assert 'RETURNS rss.op_result' in F2
    for bad in ('COMMIT', 'ROLLBACK', 'WHEN OTHERS', 'pg_advisory', 'pg_sleep', 'available_symbols'):
        assert bad not in F2, bad


def test_f2_clause_order():
    _in_order(F2, ['rss.barrier_open()', 'P_REQUIRED_ARGUMENT_NULL', 'P_BYTE_LENGTH_NEGATIVE', 'P_DIGEST_LENGTH_MISMATCH', 'P_COMPLETENESS_CLASS_UNKNOWN',
                   'P_SEAM_RESULT_UNKNOWN', 'P_SEAM_FIELDS_INCONSISTENT', 'P_PARENT_IDS_NULL', 'P_PARENT_IDS_ELEMENT_NULL', 'P_SCOPE_INTERVAL_INVALID',
                   "'REJECTED_NO_SUCH_ATTEMPT'", 'FROM rss.artifact_publication_slot s', 'FOR UPDATE', 'FROM rss.artifact_production_attempt a WHERE a.artifact_attempt_id = p_artifact_attempt_id FOR UPDATE',
                   "'STALE_FENCE'", "'REJECTED_GENERATION_ALREADY_REGISTERED'", "'REJECTED_ATTEMPT_NOT_RUNNING'", "'REJECTED_SLOT_NOT_OPEN'", 'p_fence_token <> v_slot_fence',
                   "'REJECTED_PARENT_MISMATCH'", "'REJECTED_COMPLETENESS'", "'REJECTED_FORMAT_CONTRACT'", "'REJECTED_RECOVERY_LINK'", 'v_ref',
                   "INSERT INTO rss.artifact_generation", 'rss.open_conflict('])


def test_f2_barrier_first_statement_and_no_write_before_it():
    body = F2[F2.index('BEGIN IF rss.barrier_open()'):]
    assert body.startswith('BEGIN IF rss.barrier_open() THEN RETURN ROW(\'REJECTED_RESTORE_BARRIER\', NULL, NULL, NULL, NULL, NULL)::rss.op_result; END IF;')


def test_f2_replay_before_state_checks_and_format_pair_after_replay():
    assert F2.index("'REJECTED_GENERATION_ALREADY_REGISTERED'") < F2.index("'REJECTED_ATTEMPT_NOT_RUNNING'")
    assert F2.index("'REJECTED_GENERATION_ALREADY_REGISTERED'") < F2.index("'REJECTED_FORMAT_CONTRACT'")
    assert F2.index("'STALE_FENCE'") < F2.index("'REJECTED_GENERATION_ALREADY_REGISTERED'")


def test_f2_format_pair_fail_closed_is_null_safe():
    assert 'p_format_contract_id IS DISTINCT FROM v_k_fmt_id OR p_format_contract_version IS DISTINCT FROM v_k_fmt_ver' in F2


def test_f2_replay_compares_every_persisted_request_value():
    for col in ('content_digest', 'content_digest_alg', 'byte_length', 'format_contract_id', 'format_contract_version', 'payload_locator_ref', 'payload_storage_generation',
                'completeness_class', 'scope_interval', 'seam_policy_version', 'seam_reconciliation_result', 'recovers_generation_id', 'verified_at'):
        assert re.search(r'v_gen\.%s\s+IS NOT DISTINCT FROM' % col, F2), col
    assert 'v_gen_parents IS NOT DISTINCT FROM p_parent_generation_ids' in F2


def test_f2_current_truth_replay_uses_incident_observation():
    assert 'i.observed_generation_id = v_gen.artifact_generation_id' in F2
    _in_order(F2, ["RETURN ROW('CONFLICT_HOLD', p_artifact_attempt_id, v_gen.artifact_generation_id, NULL, v_incident, NULL)",
                   "RETURN ROW('REGISTERED', p_artifact_attempt_id, v_gen.artifact_generation_id, v_att_fence, NULL, NULL)"])


def test_f2_reference_is_smallest_id_among_differing_digests_only():
    assert re.search(r'WHERE g\.artifact_key = v_key AND g\.content_digest <> p_content_digest ORDER BY g\.artifact_generation_id LIMIT 1', F2)
    assert 'generation_state' not in F2[F2.index('-- F2-13') if '-- F2-13' in F2 else F2.index('g.content_digest <> p_content_digest') - 200:F2.index('g.content_digest <> p_content_digest') + 120]


def test_f2_sentinel_handler_only_and_barrier_result_after_block():
    assert F2.count("WHEN SQLSTATE 'R6701'") == 1 and F2.count('EXCEPTION WHEN') == 1
    assert "USING ERRCODE = 'R6701'" in F2
    assert F2.index("EXCEPTION WHEN SQLSTATE 'R6701'") < F2.index('IF v_barrier_hit THEN')
    assert "v_f5.result_code IS DISTINCT FROM 'CONFLICT_HOLD' THEN RAISE EXCEPTION" in F2


def test_f2_f5_call_arguments():
    assert "rss.open_conflict(v_key, 'CONTENT_DIGEST_MISMATCH', v_new_id, v_ref, NULL, p_artifact_attempt_id)" in F2


def test_f2_inserts_precede_f5_and_parents_copied_from_slot_parent_rows():
    assert F2.rindex('INSERT INTO rss.artifact_parent') < F2.index('rss.open_conflict(')
    assert 'SELECT v_new_id, v_key, sp.parent_ordinal, sp.parent_role, u.gid, sp.parent_artifact_key, sp.parent_content_digest' in F2


def test_f2_parent_checks():
    assert "g.generation_state = 'FINALIZED'" in F2 and 'g.content_digest = sp.parent_content_digest' in F2 and 'g.artifact_key = sp.parent_artifact_key' in F2
    assert 'ORDER BY g.artifact_generation_id FOR SHARE' in F2


def test_f2_scope_matrix_and_composed_seam_equality():
    assert "IF p_completeness_class = 'FULL' THEN IF p_scope_interval IS NOT NULL AND isempty(p_scope_interval)" in F2
    assert 'p_scope_interval IS NULL OR isempty(p_scope_interval) OR lower_inf(p_scope_interval) OR upper_inf(p_scope_interval)' in F2
    assert "p_completeness_class = 'COMPOSED' AND p_seam_policy_version IS DISTINCT FROM v_k_inc_version" in F2


def test_f2_native_23505_not_caught():
    assert 'unique_violation' not in F2 and '23505' not in F2


def test_f2_no_detail_code_populated():
    for m in re.finditer(r"RETURN ROW\(([^;]*)\)::rss\.op_result", F2):
        fields = [x.strip() for x in m.group(1).split(',')]
        assert len(fields) >= 6 and fields[-1] == 'NULL', m.group(0)


# ---------------------------------------------------------------- F3
def test_f3_attributes_and_no_exception_block():
    assert "SECURITY DEFINER SET search_path = pg_catalog, rss SET rss.writer_ctx = 'controlled'" in F3
    for bad in ('COMMIT', 'ROLLBACK', 'EXCEPTION WHEN', 'WHEN OTHERS', 'pg_advisory', 'RAISE EXCEPTION USING ERRCODE = \'22023\''):
        assert bad not in F3, bad
    assert "22023" not in F3


def test_f3_clause_order():
    _in_order(F3, ['rss.barrier_open()', "'REJECTED_NO_SUCH_ATTEMPT'", 'FROM rss.artifact_publication_slot s WHERE s.artifact_key = v_key FOR UPDATE',
                   'FROM rss.artifact_production_attempt a WHERE a.artifact_attempt_id = v_attempt_id FOR UPDATE', 'ORDER BY g.artifact_generation_id', 'FOR UPDATE', 'FOR SHARE',
                   "'STALE_FENCE'", "v_gen.generation_state = 'FINALIZED' AND v_cur_state = 'SUCCEEDED'", "'REJECTED_ATTEMPT_NOT_RUNNING'", "'REJECTED_SLOT_NOT_OPEN'",
                   'p_fence_token <> v_slot_fence', "'REJECTED_GENERATION_NOT_DRAFT'", "'REJECTED_PARENT_NOT_FINALIZED'", "'REJECTED_INCOMPLETE_ARTIFACT'",
                   "'FINALIZED'", "'REUSED_FINALIZED'", 'rss.open_conflict('])


def test_f3_replay_is_after_fence_and_before_state_checks():
    assert F3.index("'STALE_FENCE'") < F3.index("v_gen.generation_state = 'FINALIZED' AND v_cur_state = 'SUCCEEDED'") < F3.index("'REJECTED_ATTEMPT_NOT_RUNNING'")


def test_f3_eligibility_rule():
    assert "v_gen.completeness_class = 'PARTIAL' OR (v_gen.completeness_class = 'COMPOSED' AND v_gen.seam_reconciliation_result IS DISTINCT FROM 'RECONCILED')" in F3


def test_f3_first_finalization_writes_three_things_and_clears_current():
    for tok in ("VALUES (p_artifact_generation_id, v_key, v_gen_seq + 1, 'DRAFT', 'FINALIZED')", "SET generation_state = 'FINALIZED'",
                "VALUES (v_attempt_id, v_cur_seq + 1, 'RUNNING', 'SUCCEEDED', NULL)", 'SET is_current = false'):
        assert tok in F3, tok


def test_f3_reused_and_hold_write_nothing_before_f5():
    tail = F3[F3.index("IF v_fin_digest = v_gen.content_digest"):]
    assert 'INSERT' not in tail and 'UPDATE' not in tail
    assert "rss.open_conflict(v_key, 'CONTENT_DIGEST_MISMATCH', p_artifact_generation_id, v_fin_id, NULL, v_attempt_id)" in F3
    assert "RETURN ROW(v_f5.result_code, NULL, NULL, NULL, NULL, NULL)" in F3


def test_f3_no_write_before_decision_tree():
    head = F3[:F3.index('F3-11') if 'F3-11' in F3 else F3.index('-- x') if '-- x' in F3 else F3.index('SELECT g.artifact_generation_id, g.content_digest INTO v_fin_id')]
    assert 'INSERT INTO' not in head and 'UPDATE rss.' not in head


# ---------------------------------------------------------------- kind-contract writer, schema, grants
def test_kind_writer_is_the_only_insert_path_and_checks():
    assert KW.count('INSERT INTO rss.artifact_kind_contract') == 1 and 'UPDATE rss.artifact_kind_contract' not in KW and 'DELETE' not in KW
    for tok in ("p_canonicalization <> 'L2-CANON-1'", 'octet_length(p_definition_digest) <> 32', 'P_REQUIRED_ARGUMENT_NULL', "'REPLAYED'", "'REJECTED_KIND_CONTRACT_EXISTS'"):
        assert tok in KW, tok
    assert KW.index('rss.barrier_open()') < KW.index('INSERT INTO rss.artifact_kind_contract')


def test_schema_change_adds_exactly_four_columns_and_constraints_only():
    for col in ('format_contract_id rss.opaque_ref', 'format_contract_version rss.version_label', 'definition_digest rss.digest_bytes', 'canonicalization rss.opaque_ref'):
        assert 'ADD COLUMN ' + col in SCH, col
    for tok in ('num_nonnulls(format_contract_id, format_contract_version, definition_digest, canonicalization) IN (0, 4)', 'octet_length(definition_digest) = 32',
                "canonicalization = 'L2-CANON-1'"):
        assert tok in SCH, tok
    for bad in ('CREATE TABLE', 'CREATE TRIGGER', 'DROP', 'DISABLE TRIGGER', 'CREATE INDEX'):
        assert bad not in SCH, bad


def test_grants_follow_s4():
    assert 'CREATE ROLE rss_publication NOLOGIN NOSUPERUSER' in GR and 'CREATE ROLE rss_kind_registrar NOLOGIN NOSUPERUSER' in GR
    assert 'FROM PUBLIC, rss_writer' in GR and GR.count('FROM PUBLIC, rss_writer') == 3
    assert 'TO rss_publication' in GR and 'TO rss_kind_registrar' in GR and 'TO rss_writer' not in GR.replace('FROM PUBLIC, rss_writer', '')
    assert 'ALTER DEFAULT PRIVILEGES' not in GR and 'GRANT rss_' not in GR and 'WITH GRANT OPTION' not in GR and 'GRANT ALL' not in GR
    assert 'GRANT EXECUTE ON FUNCTION rss.finalize_generation(uuid, bigint) TO rss_publication' in GR
    assert 'PUBLIC' not in GR.replace('FROM PUBLIC, rss_writer', ''), 'PUBLIC appears only in the three explicit REVOKE statements'
    assert GR.count('REVOKE ALL ON FUNCTION') == 3 and GR.count('GRANT EXECUTE ON FUNCTION') == 3


def test_f3_lock_modes_candidate_for_update_parents_for_share():
    assert 'WHERE g.artifact_generation_id = r.gid FOR UPDATE' in F3 and 'WHERE g.artifact_generation_id = r.gid FOR SHARE' in F3
    assert F3.index('= r.gid FOR UPDATE') < F3.index('= r.gid FOR SHARE')


def test_kind_writer_serializes_same_key_writers_before_reading_the_row():
    _in_order(KW, ['rss.barrier_open()', 'pg_advisory_xact_lock(', 'INSERT INTO rss.artifact_kind_contract'])


# ---------------------------------------------------------------- L2 definition: independent recomputation
L2DIR = os.path.join(REPO, 'data_contract', 'l2')


def _load_strict(text):
    def no_dup(pairs):
        keys = [k for k, _ in pairs]
        assert len(keys) == len(set(keys)), 'duplicate member name'
        return dict(pairs)

    def no_float(s):
        raise AssertionError('non-integer number lexeme ' + s)

    def strict_int(s):
        # json.loads hands over the ORIGINAL integer lexeme here, before any conversion (DL-084 D-2). Fractions and exponents never reach this
        # callback: they go to parse_float above. This is an offline source/definition verification helper, not a production parser.
        assert s != '-0', 'negative zero lexeme -0'
        v = int(s)
        assert abs(v) <= 2 ** 53 - 1, 'integer outside +-(2^53-1): ' + s
        return v
    return json.loads(text, object_pairs_hook=no_dup, parse_float=no_float, parse_int=strict_int,
                      parse_constant=lambda s: (_ for _ in ()).throw(AssertionError(s)))


def _validate_semantic(v, path='semantic'):
    """Stage M of L2-CANON-1 for this file: object/array/string/integer/boolean only, ASCII member names, NFC strings, no control characters, no null."""
    if isinstance(v, dict):
        for k, x in v.items():
            assert re.fullmatch(r'[a-z][a-z0-9_]{0,63}', k), path + '.' + k
            _validate_semantic(x, path + '.' + k)
    elif isinstance(v, list):
        for x in v:
            _validate_semantic(x, path + '[]')
    elif isinstance(v, bool):
        pass
    elif isinstance(v, int):
        assert abs(v) <= 2 ** 53 - 1
    elif isinstance(v, str):
        assert unicodedata.normalize('NFC', v) == v and not re.search(r'[\x00-\x1f\x7f-\x9f]', v), path
    else:
        raise AssertionError('type not allowed at ' + path)


def _canonical(semantic):
    return json.dumps(semantic, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode('utf-8')


L2_VERSIONS = (  # (definition, canonical bytes, digest file, format version); 1.0.0 is immutable lineage and must stay byte-identical
    ('ohlcv_bars.l2.json', 'ohlcv_bars.l2.canonical.json', 'ohlcv_bars.l2.sha256', '1.0.0'),
    ('ohlcv_bars.1.0.1.l2.json', 'ohlcv_bars.1.0.1.l2.canonical.json', 'ohlcv_bars.1.0.1.l2.sha256', '1.0.1'),
)
L2_100_DIGEST = 'd445d96e962a2509ef3906e7f7dc799feb1599965b1b7543a8eb4d5eca508626'  # the digest persisted by R67; pinned so a silent edit of 1.0.0 fails


def test_l2_definition_conforms_and_digest_reproduces():
    for jname, cname, sname, fver in L2_VERSIONS:
        raw = _read(os.path.join(L2DIR, jname))
        assert not raw.startswith('\ufeff')
        doc = _load_strict(raw)
        assert sorted(doc) == ['non_semantic', 'semantic'] and isinstance(doc['non_semantic'], dict)
        sem = doc['semantic']
        assert sem['canonicalization'] == 'L2-CANON-1'
        assert sem['format'] == {'contract_id': 'ohlcv.bars.records', 'contract_version': fver}
        _validate_semantic(sem)
        for name in ('decimal_columns', 'instant_columns'):
            assert sem['record'][name] == sorted(set(sem['record'][name])), name + ' must be a strictly ascending set'
        assert re.fullmatch(r'[a-z][a-z0-9_.-]{0,127}', sem['validator']['contract_id']) and re.fullmatch(r'[0-9]+\.[0-9]+\.[0-9]+', sem['validator']['semantic_version'])
        canon = _canonical(sem)
        with open(os.path.join(L2DIR, cname), 'rb') as f:
            assert f.read() == canon
        digest = hashlib.sha256(canon).hexdigest()
        assert _read(os.path.join(L2DIR, sname)).split()[0] == digest
        assert not canon.endswith(b'\n') and b'\n' not in canon


def test_l2_100_is_preserved_and_101_declares_integer_instant_encoding():
    d100 = _load_strict(_read(os.path.join(L2DIR, 'ohlcv_bars.l2.json')))['semantic']
    d101 = _load_strict(_read(os.path.join(L2DIR, 'ohlcv_bars.1.0.1.l2.json')))['semantic']
    assert hashlib.sha256(_canonical(d100)).hexdigest() == L2_100_DIGEST
    assert 'instant_encoding' not in d100['time']
    assert d101['time'] == {'timezone': 'UTC', 'instant_unit': 'EPOCH_MILLISECONDS', 'instant_encoding': 'INTEGER'}
    assert d101['record']['instant_columns'] == ['open_time']
    assert hashlib.sha256(_canonical(d101)).hexdigest() != L2_100_DIGEST
    # the only semantic differences are the format version and the added encoding member
    rest100 = json.loads(json.dumps(d100)); rest101 = json.loads(json.dumps(d101))
    rest100['format']['contract_version'] = rest101['format']['contract_version'] = 'X'
    del rest101['time']['instant_encoding']
    assert rest100 == rest101


def test_l2_non_semantic_change_does_not_change_digest_and_semantic_change_does():
    doc = _load_strict(_read(os.path.join(L2DIR, 'ohlcv_bars.l2.json')))
    base = hashlib.sha256(_canonical(doc['semantic'])).hexdigest()
    doc['non_semantic']['extra'] = None
    assert hashlib.sha256(_canonical(doc['semantic'])).hexdigest() == base
    doc['semantic']['record']['bar_interval_seconds'] = 301
    assert hashlib.sha256(_canonical(doc['semantic'])).hexdigest() != base


def test_l2_strict_loader_rejects_negative_zero_lexeme_before_conversion():
    # the exact, unmodified raw token -0 (int('-0') == 0 would otherwise hide it); the rejection must come from the lexeme check itself
    text = '{"a":-0}'
    assert '-0' in text and '1.5' not in text
    try:
        _load_strict(text)
    except AssertionError as e:
        assert 'negative zero' in str(e)
    else:
        raise AssertionError('accepted: ' + text)
    assert _load_strict('{"a":0}') == {'a': 0}
    assert _load_strict('{"a":-1}') == {'a': -1}


def test_l2_strict_loader_safe_integer_boundaries():
    top, bottom = 2 ** 53 - 1, -(2 ** 53 - 1)
    assert _load_strict('{"a":%d}' % top) == {'a': top}
    assert _load_strict('{"a":%d}' % bottom) == {'a': bottom}
    for n in (top + 1, bottom - 1, 10 ** 30):
        try:
            _load_strict('{"a":%d}' % n)
        except AssertionError as e:
            assert 'outside' in str(e)
        else:
            raise AssertionError('accepted: %d' % n)


def test_l2_strict_loader_fraction_and_exponent_use_the_float_path():
    for bad in ('{"a":1.5}', '{"a":1e2}', '{"a":1E+2}', '{"a":-0.0}', '{"a":-0e0}', '{"a":0.0}'):
        try:
            _load_strict(bad)
        except AssertionError as e:
            assert 'non-integer number lexeme' in str(e)
        else:
            raise AssertionError('accepted: ' + bad)


def test_l2_rejections():
    for bad in ('{"a":1.0}', '{"a":1e2}', '{"a":1E2}', '{"a":1.5}', '{"a":-0}', '{"a":-0.0}', '{"a":-0e0}', '{"a":1,"a":2}', '{"a":NaN}', '{"a":Infinity}',
                '{"a":9007199254740992}', '{"a":-9007199254740992}'):
        try:
            _load_strict(bad)
        except (AssertionError, ValueError):
            continue
        raise AssertionError('accepted: ' + bad)
    for bad in ({'A': 1}, {'a': None}, {'a': 2 ** 53}, {'a': 'e\u0301'}):
        try:
            _validate_semantic(bad)
        except AssertionError:
            continue
        raise AssertionError('accepted: %r' % (bad,))
