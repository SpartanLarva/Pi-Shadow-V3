"""V3-RESEARCH-ARCH-001-R63-C1 (correcting R63) offline SOURCE-LEVEL tests for sql/rss_reserve_artifact_attempt.sql (F1).

What this file is: static checks on the text of the SQL source and on the implementation-reference text of the R50-C1 document (section 7.5).
It executes no SQL, starts no database, opens no connection and imports no database driver.

What this file is NOT: it does not run the function. It does not verify PL/pgSQL syntax, name resolution, types, runtime branch behavior, locking,
concurrency, trigger interaction or grants. Those are covered only by the separate Lab harness and evidence of the R63 report.
Comments in the SQL are stripped before every check.

Run: python3 -m pytest -q -p no:cacheprovider sql/test_rss_reserve_artifact_attempt.py"""
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SQL_PATH = os.path.join(HERE, 'rss_reserve_artifact_attempt.sql')
CONTRACT_PATH = os.path.join(REPO, 'reviews', 'V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md')


def _read(p):
    with open(p, encoding='utf8') as f:
        return f.read()


def _blob(path):
    with open(path, 'rb') as f:
        data = f.read()
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


RAW = _read(SQL_PATH)
CONTRACT = _read(CONTRACT_PATH)


def _strip_comments(text):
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


CODE = _strip_comments(RAW)
NORM = re.sub(r'\s+', ' ', CODE).strip()
_m = re.search(r'\$reserve_artifact_attempt\$(.*)\$reserve_artifact_attempt\$', CODE, re.S)
assert _m, 'dollar-quoted function body not found'
BODY = _m.group(1)
BODY_NORM = re.sub(r'\s+', ' ', BODY).strip()
BEGIN_AT = BODY_NORM.index('BEGIN ')
EXEC = BODY_NORM[BEGIN_AT:]


def _pos(token, text=EXEC, start=0):
    i = text.find(token, start)
    assert i >= 0, 'token not found: %r' % token
    return i


def _step9_pos():
    # the idempotency lookup of step 9 is the LAST one (the first belongs to the new-key branch of step 5)
    return EXEC.rindex("i.idempotency_scope = 'ARTIFACT_RESERVE'")


def _contract_f1():
    i = CONTRACT.index('### 7.5 F1')
    j = CONTRACT.index('### 7.5R F1R')
    return CONTRACT[i:j]


F1 = _contract_f1()
PARENT_CASES = ('P_PARENTS_NULL', 'P_PARENTS_NOT_ARRAY', 'P_PARENTS_ELEMENT_NOT_OBJECT', 'P_PARENTS_ELEMENT_FIELD_SET', 'P_PARENTS_FIELD_NOT_TEXT',
                'P_PARENTS_ROLE_INVALID', 'P_PARENTS_KEY_NOT_HEX64', 'P_PARENTS_DIGEST_NOT_HEX64')
RESULT_CODES = ('REJECTED_RESTORE_BARRIER', 'REJECTED_KEY_DIGEST_MISMATCH', 'REJECTED_KIND_CONTRACT', 'REJECTED_SPEC_MISMATCH',
                'REJECTED_PARENT_NOT_FINALIZED', 'REJECTED_CONFLICT_HOLD', 'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST', 'REUSED_FINALIZED',
                'ATTACHED_TO_ACTIVE', 'RESERVED', 'CONFLICT_HOLD')


def test_single_function_no_block_comments_and_no_forbidden_constructs():
    assert '/*' not in RAW and '*/' not in RAW
    assert len(re.findall(r'\bCREATE\b', CODE, re.I)) == 1
    assert 'CREATE OR REPLACE FUNCTION rss.reserve_artifact_attempt(' in NORM
    for bad in ('WHEN OTHERS', 'EXCEPTION WHEN', 'COMMIT', 'ROLLBACK', 'pg_sleep', 'advisory', 'DELETE', 'TRUNCATE', 'EXECUTE ', 'SAVEPOINT',
                'session_replication_role', 'DISABLE TRIGGER', 'ALTER ', 'GRANT', 'REVOKE', 'DROP ', 'CREATE TABLE', 'CREATE TRIGGER'):
        assert bad not in CODE, bad


def test_signature_matches_the_contract_exactly():
    sig = re.search(r'rss\.reserve_artifact_attempt\((.*?)\) RETURNS rss\.op_result', NORM)
    assert sig
    params = [tuple(p.strip().split(None, 1)) for p in sig.group(1).split(',')]
    assert params == [('p_idempotency_key', 'rss.opaque_ref'), ('p_artifact_key', 'rss.digest_bytes'), ('p_canonical_request', 'bytea'),
                      ('p_canonicalization_profile_id', 'rss.opaque_ref'), ('p_identity_contract_version', 'rss.version_label'),
                      ('p_artifact_kind_id', 'rss.opaque_ref'), ('p_kind_contract_version', 'rss.version_label'),
                      ('p_inferential_stage', 'rss.opaque_ref'), ('p_spec_id', 'rss.digest_bytes'), ('p_parents', 'jsonb'),
                      ('p_research_attempt_id', 'uuid')]
    cnorm = re.sub(r'\s+', ' ', re.sub(r'--[^\n]*', '', F1))
    for name, typ in params:
        assert re.search(re.escape(name) + r'\s+' + re.escape(typ) + r'\b', cnorm), name


def test_function_properties_security_definer_and_pinned_configuration():
    head = NORM.split('$reserve_artifact_attempt$')[0]
    assert head.count('SECURITY DEFINER') == 1 and 'LANGUAGE plpgsql' in head
    assert 'SET search_path = pg_catalog, rss' in head
    assert "SET rss.writer_ctx = 'controlled'" in head
    assert 'OWNER' not in NORM


def test_barrier_is_the_first_statement_before_any_read_or_lock():
    first = EXEC[len('BEGIN '):]
    assert first.startswith('IF rss.barrier_open() THEN RETURN ROW(\'REJECTED_RESTORE_BARRIER\', NULL, NULL, NULL, NULL, NULL)::rss.op_result; END IF;')
    assert EXEC.count('barrier_open') == 1
    p0 = _pos('barrier_open')
    for tok in ('sha256(', 'SELECT ', 'INSERT ', 'UPDATE ', 'FOR UPDATE', 'rss.open_conflict'):
        assert _pos(tok) > p0, tok


def test_step_order_follows_the_reference():
    order = ['barrier_open', 'sha256(p_canonical_request) IS DISTINCT FROM p_artifact_key', 'FROM rss.artifact_kind_contract k WHERE k.artifact_kind_id',
             'FROM rss.research_execution_attempt r', 'FROM rss.research_attempt_transition t', "IF v_spec_binding = 'SPEC_BOUND'",
             'P_PARENTS_NULL', 'P_PARENTS_DIGEST_NOT_HEX64', 'jsonb_array_length(p_parents)', 'IF NOT v_slot_exists',
             "'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST'", 'INSERT INTO rss.artifact_publication_slot', 'INSERT INTO rss.artifact_slot_parent',
             'FOR UPDATE', 'rss.open_conflict(', "v_slot.slot_state = 'CONFLICT_HOLD'", "i.idempotency_scope = 'ARTIFACT_RESERVE'",
             "g.generation_state = 'FINALIZED'", 'AND a.is_current', 'UPDATE rss.artifact_publication_slot SET current_fence',
             'INSERT INTO rss.artifact_production_attempt', 'INSERT INTO rss.artifact_attempt_transition']
    last = -1
    for tok in order:
        pos = _pos(tok, start=last + 1)
        assert pos > last, tok
        last = pos
    # the idempotency inserts follow their branch decisions
    assert _pos("'REUSED_FINALIZED_GENERATION', v_generation_id)") > _pos("g.generation_state = 'FINALIZED' ")
    assert _pos("'ATTACHED_ACTIVE_ATTEMPT', v_attempt_id)") > _pos('AND a.is_current')
    assert _pos("'NEW_ATTEMPT', v_attempt_id)") > _pos('INSERT INTO rss.artifact_attempt_transition')


def test_exact_result_code_set_and_contract_names():
    used = set(re.findall(r"ROW\('([A-Z_]+)'", EXEC))
    assert used == set(RESULT_CODES) - {'CONFLICT_HOLD'}  # CONFLICT_HOLD is passed through from F5
    for code in RESULT_CODES:
        assert code in F1 or code == 'REJECTED_RESTORE_BARRIER' or code == 'CONFLICT_HOLD' or code in CONTRACT, code
    assert 'v_conflict.result_code' in EXEC
    assert 'REJECTED_ACTIVE_REPLACEMENT_ATTEMPT' not in CODE  # replacement sub-branch is not implemented (reported as a gap)


def test_raise_only_the_named_22023_cases_and_no_other_error_construct():
    assert EXEC.count('RAISE ') == 8
    assert EXEC.count("USING ERRCODE = '22023'") == 8
    for case in PARENT_CASES:
        assert "RAISE EXCEPTION 'rss: reserve_artifact_attempt %s' USING ERRCODE = '22023';" % case in EXEC, case
    assert 'invalid_parameter_value' not in CODE and 'RAISE WARNING' not in CODE and 'RAISE NOTICE' not in CODE
    assert re.findall(r"ERRCODE = '(\w+)'", CODE) == ['22023'] * 8
    assert 'WHEN OTHERS' not in CODE and 'EXCEPTION WHEN' not in CODE


def test_early_rejections_return_before_any_write():
    first_write = min(_pos('INSERT INTO'), _pos('UPDATE rss'))
    for code in ('REJECTED_KEY_DIGEST_MISMATCH', 'REJECTED_KIND_CONTRACT', 'REJECTED_SPEC_MISMATCH', 'REJECTED_PARENT_NOT_FINALIZED'):
        for m in re.finditer("'" + code + "'", EXEC):
            assert m.start() < first_write, code


def test_kind_contract_and_stage_rule():
    assert '(p_inferential_stage IS NOT NULL) IS DISTINCT FROM v_stage_bearing' in EXEC
    assert 'IF NOT FOUND OR (p_inferential_stage' in EXEC


def test_spec_rule_for_every_requester():
    assert "v_req_state NOT IN ('CREATED', 'RUNNING')" in EXEC
    assert 'ORDER BY t.transition_seq DESC LIMIT 1' in EXEC
    assert 'p_spec_id IS NULL OR NOT EXISTS (SELECT 1 FROM rss.research_spec s WHERE s.spec_id = p_spec_id) OR v_req_spec_id IS DISTINCT FROM p_spec_id' in EXEC
    assert 'ELSIF p_spec_id IS NOT NULL THEN RETURN ROW(\'REJECTED_SPEC_MISMATCH\'' in EXEC
    # the requester read takes no lock
    assert 'FROM rss.research_execution_attempt r WHERE r.research_attempt_id = p_research_attempt_id;' in EXEC


def test_parent_validation_only_for_a_new_slot_and_before_the_slot_insert():
    i = _pos('IF NOT v_slot_exists')
    j = _pos('INSERT INTO rss.artifact_publication_slot')
    assert i < j
    block = EXEC[i:j]
    assert "g.generation_state = 'FINALIZED'" in block
    assert "g.artifact_key = decode(t.e ->> 'parent_artifact_key', 'hex')" in block
    assert "g.content_digest = decode(t.e ->> 'parent_content_digest', 'hex')" in block
    assert 'FOR UPDATE' not in block and 'INSERT' not in block


def test_slot_insert_do_nothing_parents_only_when_inserted_and_single_lock():
    assert 'ON CONFLICT DO NOTHING RETURNING true INTO v_inserted' in EXEC
    assert 'IF v_inserted IS TRUE THEN INSERT INTO rss.artifact_slot_parent' in EXEC
    assert EXEC.count('FOR UPDATE') == 1
    assert 'WHERE s.artifact_key = p_artifact_key FOR UPDATE' in EXEC
    assert "'sha256'" in EXEC
    # identity columns of the slot come from the kind contract row
    assert 'k.stage_bearing, k.supports_incremental, k.spec_binding' in EXEC


def test_r68_slot_insert_has_no_conflict_target_and_every_slot_unique_index_is_led_by_the_artifact_key():
    # R68 (F1 Y09): a conflict target restricted to the primary key lets a concurrent first insert fail with a native 23505 on a secondary unique index.
    # The target is therefore absent; that is only equivalent to the old statement while every unique index of the slot table is led by artifact_key.
    assert 'ON CONFLICT (' not in EXEC and 'ON CONSTRAINT' not in EXEC
    assert EXEC.count('ON CONFLICT') == 1 and EXEC.count('DO NOTHING') == 1 and 'DO UPDATE' not in EXEC
    ddl = _read(os.path.join(HERE, 'r56c2_f4_fixture_b_tables_functions.sql'))
    m = re.search(r'CREATE TABLE rss\.artifact_publication_slot \((.*?)\n\);', ddl, re.S)
    assert m, 'slot table DDL not found'
    block = m.group(1)
    assert re.search(r'^\s*artifact_key\s+rss\.digest_bytes\s+PRIMARY KEY', block, re.M)
    uniques = re.findall(r'UNIQUE \(([^)]*)\)', block)
    assert uniques == ['artifact_key, spec_binding', 'artifact_key, spec_id']
    assert all(u.split(',')[0].strip() == 'artifact_key' for u in uniques)
    assert 'UNIQUE' not in re.sub(r'UNIQUE \([^)]*\)', '', block)
    for name in os.listdir(HERE):
        if name.endswith('.sql') and not name.startswith(('r49_', 'r56_')):
            text = _strip_comments(_read(os.path.join(HERE, name)))
            assert not re.search(r'CREATE\s+UNIQUE\s+INDEX[^;]*artifact_publication_slot', text, re.I | re.S), name
            assert not re.search(r'ALTER\s+TABLE\s+(ONLY\s+)?rss\.artifact_publication_slot[^;]*(UNIQUE|PRIMARY\s+KEY)', text, re.I | re.S), name


def test_identity_comparison_covers_every_stored_value_and_the_parent_list():
    i = _pos('IF v_inserted IS NOT TRUE THEN')
    j = _pos('rss.open_conflict(')
    block = EXEC[i:j]
    for col, arg in (('canonical_request', 'p_canonical_request'), ('canonicalization_profile_id', 'p_canonicalization_profile_id'),
                     ('identity_contract_version', 'p_identity_contract_version'), ('artifact_kind_id', 'p_artifact_kind_id'),
                     ('kind_contract_version', 'p_kind_contract_version'), ('inferential_stage', 'p_inferential_stage'),
                     ('spec_id', 'p_spec_id'), ('parent_count', 'v_parent_count')):
        assert 'v_slot.%s IS DISTINCT FROM %s' % (col, arg) in block, col
    assert 'FULL JOIN' in block and 'OR v_diff > 0' in block
    for col in ('st.role IS DISTINCT FROM su.role', 'st.pkey IS DISTINCT FROM su.pkey', 'st.pdigest IS DISTINCT FROM su.pdigest', 'st.ord IS NULL', 'su.ord IS NULL'):
        assert col in block, col


def test_identity_conflict_uses_f5_without_generation_ids_or_attempt_to_close():
    assert EXEC.count('rss.open_conflict(') == 1
    assert "v_conflict := rss.open_conflict(p_artifact_key, 'IDENTITY_CONFLICT', NULL, NULL, NULL, NULL);" in EXEC
    assert "RETURN ROW(v_conflict.result_code, NULL, NULL, NULL, v_conflict.incident_id, NULL)::rss.op_result;" in EXEC
    assert 'artifact_conflict_incident' not in CODE and 'artifact_slot_event' not in CODE


def test_hold_refusal_is_before_idempotency_and_creates_nothing():
    i = _pos("v_slot.slot_state = 'CONFLICT_HOLD'")
    assert i < _step9_pos()
    assert i > _pos('rss.open_conflict(')
    seg = EXEC[i:_step9_pos()]
    assert "'REJECTED_CONFLICT_HOLD', NULL, NULL, NULL, NULL, NULL" in seg and 'INSERT' not in seg and 'UPDATE' not in seg


def test_idempotency_replay_and_mismatch():
    assert "i.idempotency_scope = 'ARTIFACT_RESERVE' AND i.idempotency_key = p_idempotency_key" in EXEC
    assert 'IF v_idem.canonical_request IS DISTINCT FROM p_canonical_request THEN RETURN ROW(\'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST\', NULL, NULL, NULL, NULL, NULL)' in EXEC
    assert "g.artifact_attempt_id = v_idem.artifact_attempt_id AND g.generation_state = 'FINALIZED'" in EXEC
    for kind, code in (('NEW_ATTEMPT', 'RESERVED'), ('ATTACHED_ACTIVE_ATTEMPT', 'ATTACHED_TO_ACTIVE'), ('REUSED_FINALIZED_GENERATION', 'REUSED_FINALIZED')):
        assert re.search(r"WHEN '%s' THEN RETURN ROW\('%s'" % (kind, code), EXEC), kind
    assert 'ARTIFACT_REPLACE_RESERVE' not in CODE and 'replacement' not in CODE.lower()
    # the replay lookup does not write
    seg = EXEC[_step9_pos():_pos("WHERE g.artifact_key = p_artifact_key AND g.generation_state = 'FINALIZED'", start=_step9_pos())]
    assert 'INSERT' not in seg and 'UPDATE' not in seg


def test_finalized_reuse_attach_and_new_attempt_order_and_rows():
    assert _pos("g.generation_state = 'FINALIZED' ") < _pos('AND a.is_current') < _pos('v_new_fence := v_slot.current_fence + 1')
    for kind in ('REUSED_FINALIZED_GENERATION', 'ATTACHED_ACTIVE_ATTEMPT', 'NEW_ATTEMPT'):
        m = re.search(r"INSERT INTO rss\.idempotency_record \((.*?)\) VALUES \('ARTIFACT_RESERVE', p_idempotency_key, 'sha256', sha256\(p_canonical_request\), "
                      r"p_canonical_request, p_artifact_key, p_research_attempt_id, '%s'" % kind, EXEC)
        assert m, kind
        assert 'requesting_research_attempt_id' in m.group(1)


def test_attach_changes_nothing_and_no_second_attempt_update():
    assert EXEC.count('UPDATE ') == 1
    assert 'UPDATE rss.artifact_production_attempt' not in EXEC
    assert 'UPDATE rss.artifact_publication_slot SET current_fence = v_new_fence WHERE artifact_key = p_artifact_key' in EXEC
    seg = EXEC[_pos('AND a.is_current'):_pos('v_new_fence := v_slot.current_fence + 1')]
    assert seg.count('INSERT INTO') == 1 and 'UPDATE' not in seg


def test_new_attempt_columns_fence_and_created_transition():
    assert 'v_new_fence := v_slot.current_fence + 1;' in EXEC
    assert ('INSERT INTO rss.artifact_production_attempt (artifact_key, research_attempt_id, spec_binding, spec_id, fence_token, is_current) '
            'VALUES (p_artifact_key, p_research_attempt_id, v_slot.spec_binding, v_slot.spec_id, v_new_fence, true)') in EXEC
    assert "VALUES (v_attempt_id, 1, NULL, 'CREATED')" in EXEC
    for col in ('retry_of_artifact_attempt_id', 'replacement_target_generation_id', 'replacement_reason', 'replacement_authority_ref', 'replacement_actor_ref'):
        assert col not in CODE
    assert "RETURN ROW('RESERVED', v_attempt_id, NULL, v_new_fence, NULL, NULL)::rss.op_result;" in EXEC


def test_no_generation_row_is_locked_or_written_and_no_takeover():
    assert 'UPDATE rss.artifact_generation' not in CODE and 'INSERT INTO rss.artifact_generation' not in CODE
    assert not re.search(r'artifact_generation[^;]*FOR UPDATE', EXEC)
    # no lease expiry, takeover or reassignment of a stalled attempt
    for tok in ('lease', 'takeover', 'expire', 'stale', 'reassign'):
        assert tok not in CODE.lower(), tok


def test_parent_count_is_taken_only_after_the_explicit_validation():
    assert 'v_parent_count := jsonb_array_length(p_parents);' in EXEC
    assert _pos('P_PARENTS_DIGEST_NOT_HEX64') < _pos('v_parent_count := jsonb_array_length(p_parents);') < _pos('INSERT INTO')
    assert EXEC.count('jsonb_array_length') == 1


def test_privilege_and_object_boundaries_not_in_the_source():
    for tok in ('rss_writer', 'rss_owner', 'PUBLIC', 'CREATE ROLE', 'ALTER ROLE'):
        assert tok not in CODE, tok


def test_privacy_literals_absent_from_source_and_tests():
    frag = [('/ho', 'me/'), ('/ro', 'ot'), ('/tm', 'p'), ('/mn', 't/'), ('192', '.168'), ('100', '.116'), ('/de', 'v/'), ('nv', 'me')]
    for a, b in frag:
        lit = a + b
        assert lit not in RAW, lit
        with open(os.path.abspath(__file__), encoding='utf8') as f:
            own = f.read()
        assert own.count(lit) == 0, lit


def test_f4_f5_f6_sources_are_unchanged():
    pinned = {'rss_transition_artifact_attempt.sql': '6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c',
              'rss_open_conflict.sql': 'e9504348b5602dccd86d15c4b954a7a1c3a7fbba',
              'rss_release_conflict_hold.sql': 'a1b8447d3af65cd144fc22b50e033841464232f4',
              'test_rss_transition_artifact_attempt.py': '547b5d9d5a60b6e41da056b916ff20c8f2ce03a2',
              'test_rss_release_conflict_hold.py': 'a8e90553ac477fbb414076d70b4f3384827fe235'}
    for name, blob in pinned.items():
        assert _blob(os.path.join(HERE, name)) == blob, name


def test_contract_reference_has_the_twelve_steps_and_the_initial_profile_note():
    nums = re.findall(r'^(\d+)\. ', F1, re.M)
    assert nums == [str(n) for n in range(1, 13)]
    assert 'F1R is unavailable (DL-044)' in F1
    assert 'F1 has no replacement mode, no flag and no parameter' in F1


def test_finalized_reuse_looks_only_for_a_finalized_generation_of_the_slot_and_precedes_attach():
    q = "SELECT g.artifact_generation_id INTO v_generation_id FROM rss.artifact_generation g WHERE g.artifact_key = p_artifact_key AND g.generation_state = 'FINALIZED'; IF FOUND THEN INSERT INTO rss.idempotency_record"
    assert q in EXEC
    assert EXEC.count(q) == 1
    assert _pos(q) < _pos('AND a.is_current') < _pos('v_new_fence := v_slot.current_fence + 1')
    assert _pos(q) > _pos("v_idem.canonical_request IS DISTINCT FROM p_canonical_request")


# ---- R63-C1 additions (DL-070) -------------------------------------------------------------------------------------------------------------

def _validation_block():
    return EXEC[_pos('IF p_parents IS NULL THEN'):_pos('v_parent_count := jsonb_array_length(p_parents);')]


def test_c1_validation_follows_p0_and_precedes_every_write_and_lock():
    v = _pos('IF p_parents IS NULL THEN')
    assert _pos('barrier_open') < _pos("IF v_spec_binding = 'SPEC_BOUND'") < v
    for tok in ('INSERT ', 'UPDATE ', 'FOR UPDATE', 'rss.open_conflict('):
        assert _pos(tok) > v, tok
    blk = _validation_block()
    assert 'INSERT' not in blk and 'UPDATE' not in blk and 'FOR UPDATE' not in blk


def test_c1_each_named_case_is_checked_in_the_documented_order():
    last = -1
    for case in PARENT_CASES:
        pos = _pos("'rss: reserve_artifact_attempt %s'" % case)
        assert pos > last, case
        last = pos
    assert _pos('IF p_parents IS NULL THEN') < _pos("jsonb_typeof(p_parents) IS DISTINCT FROM 'array'")


def test_c1_exact_shape_predicates():
    blk = _validation_block()
    assert "jsonb_typeof(t.e) IS DISTINCT FROM 'object'" in blk
    assert "NOT (t.e ?& ARRAY['role', 'parent_artifact_key', 'parent_content_digest'])" in blk
    assert "(t.e - 'role' - 'parent_artifact_key' - 'parent_content_digest') <> '{}'::jsonb" in blk
    for f in ('role', 'parent_artifact_key', 'parent_content_digest'):
        assert "jsonb_typeof(t.e -> '%s') IS DISTINCT FROM 'string'" % f in blk, f
    assert "(t.e ->> 'role') !~ '^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$'" in blk
    assert "(t.e ->> 'parent_artifact_key') !~ '^[0-9a-f]{64}$'" in blk
    assert "(t.e ->> 'parent_content_digest') !~ '^[0-9a-f]{64}$'" in blk
    # no decode and no cast in the validation: a native error cannot leak from it
    assert 'decode(' not in blk and '::' not in blk.replace("'{}'::jsonb", '')


def test_c1_role_regex_equals_the_opaque_ref_domain_of_the_fixture():
    fx = _read(os.path.join(HERE, 'r56c2_f4_fixture_a_roles_schema.sql'))
    m = re.search(r"CREATE DOMAIN rss\.opaque_ref\s+AS text\s+CHECK \(VALUE ~ '([^']+)'\)", fx)
    assert m and m.group(1) == '^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$'


def test_c1_a_nonexistent_parent_is_a_business_result_not_22023():
    blk = EXEC[_pos('IF NOT v_slot_exists'):_pos('INSERT INTO rss.artifact_publication_slot')]
    assert "RETURN ROW('REJECTED_PARENT_NOT_FINALIZED'" in blk
    assert 'RAISE' not in blk
    assert _pos("RETURN ROW('REJECTED_PARENT_NOT_FINALIZED'") > _pos('P_PARENTS_DIGEST_NOT_HEX64')


def test_c1_new_key_idempotency_lookup_precedes_the_slot_insert_and_creates_nothing():
    i = _pos('IF NOT v_slot_exists')
    j = _pos('INSERT INTO rss.artifact_publication_slot')
    blk = EXEC[i:j]
    assert "i.idempotency_scope = 'ARTIFACT_RESERVE' AND i.idempotency_key = p_idempotency_key" in blk
    assert ("IF FOUND AND v_idem.canonical_request IS DISTINCT FROM p_canonical_request THEN RETURN ROW('IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST', "
            "NULL, NULL, NULL, NULL, NULL)::rss.op_result; END IF;") in blk
    assert 'INSERT' not in blk and 'UPDATE' not in blk and 'FOR UPDATE' not in blk
    # it comes after the parent finalization check and is inside the new-slot branch only
    assert blk.index("'REJECTED_PARENT_NOT_FINALIZED'") < blk.index("'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST'")
    assert EXEC.count("'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST'") == 2


def test_c1_existing_slot_order_is_unchanged_identity_then_hold_then_idempotency():
    assert _pos('rss.open_conflict(') < _pos("v_slot.slot_state = 'CONFLICT_HOLD'") < _step9_pos()
    assert _pos('FOR UPDATE') < _pos('rss.open_conflict(')


def test_c1_result_population_is_exactly_dl070():
    rows = re.findall(r"RETURN ROW\(([^;]*?)\)::rss\.op_result;", EXEC)
    refusals = ('REJECTED_RESTORE_BARRIER', 'REJECTED_KEY_DIGEST_MISMATCH', 'REJECTED_KIND_CONTRACT', 'REJECTED_SPEC_MISMATCH',
                'REJECTED_PARENT_NOT_FINALIZED', 'REJECTED_CONFLICT_HOLD', 'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST')
    for r in rows:
        code = r.split(',')[0].strip()
        if code.strip("'") in refusals:
            assert r.replace(' ', '') == "'%s',NULL,NULL,NULL,NULL,NULL" % code.strip("'"), r
    # the op_result column order is (result_code, attempt, generation, fence, incident, detail); detail is always NULL
    for r in rows:
        assert r.rstrip().endswith('NULL'), r
    assert "RETURN ROW('RESERVED', v_attempt_id, NULL, v_new_fence, NULL, NULL)" in EXEC
    assert "RETURN ROW('ATTACHED_TO_ACTIVE', v_attempt_id, NULL, v_fence, NULL, NULL)" in EXEC
    assert "RETURN ROW('REUSED_FINALIZED', NULL, v_generation_id, NULL, NULL, NULL)" in EXEC
    assert "RETURN ROW('RESERVED', v_idem.artifact_attempt_id, v_generation_id, v_fence, NULL, NULL)" in EXEC
    assert "RETURN ROW('ATTACHED_TO_ACTIVE', v_idem.artifact_attempt_id, v_generation_id, v_fence, NULL, NULL)" in EXEC
    assert "RETURN ROW('REUSED_FINALIZED', NULL, v_idem.artifact_generation_id, NULL, NULL, NULL)" in EXEC
