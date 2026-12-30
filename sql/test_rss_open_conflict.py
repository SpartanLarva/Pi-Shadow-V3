"""V3-RESEARCH-ARCH-001-R59 offline SOURCE-LEVEL tests for sql/rss_open_conflict.sql.

What this file is: a set of static checks on the text of the SQL source. It reads the SQL file and the approved design
document and nothing else. It executes no SQL, starts no database, opens no connection and imports no database driver.

What this file is NOT: it does not run the function, so it does NOT verify PL/pgSQL syntax, name resolution, types, runtime
branch behavior, locking behavior, trigger interaction or grants. Those are NOT VERIFIED by this file; the Lab harness of the same
task is the place where they are exercised. Comments in the SQL source are stripped before every check so that a comment cannot
satisfy or violate a property.

The function signature is read from the design document, not copied here, so the design stays the single authority.

Run: python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict.py"""
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SQL_PATH = os.path.join(HERE, 'rss_open_conflict.sql')
CONTRACT_PATH = os.path.join(REPO, 'reviews', 'V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md')


def _read(p):
    with open(p, encoding='utf8') as f:
        return f.read()


RAW = _read(SQL_PATH)
CONTRACT = _read(CONTRACT_PATH)


def _strip_comments(text):
    """Remove -- line comments (outside single-quoted strings). The source has no block comments (asserted below)."""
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


def _body():
    m = re.search(r'\$open_conflict\$(.*)\$open_conflict\$', CODE, re.S)
    assert m, 'dollar-quoted function body not found'
    return m.group(1)


BODY = _body()
BODY_NORM = re.sub(r'\s+', ' ', BODY).strip()


def _pos(token, text=BODY_NORM, start=0):
    i = text.find(token, start)
    assert i >= 0, 'token not found: %r' % token
    return i


def _contract_signature():
    m = re.search(r'^rss\.open_conflict\(p_artifact_key (.*?)\) RETURNS (rss\.op_result)$',
                  re.sub(r'\n\s+', ' ', CONTRACT), re.M)
    assert m, 'signature not found in the design document'
    return re.sub(r'\s+', ' ', m.group(1)).strip()


def test_no_block_comments_and_single_function():
    assert '/*' not in RAW and '*/' not in RAW
    assert len(re.findall(r'CREATE (OR REPLACE )?FUNCTION', CODE)) == 1
    assert 'rss.open_conflict(' in CODE


def test_signature_matches_the_design_document():
    contract = _contract_signature()
    m = re.search(r'CREATE OR REPLACE FUNCTION rss\.open_conflict\((.*?)\) RETURNS rss\.op_result', NORM)
    assert m, 'function header not found'
    # Compare parameter names, types and the DEFAULT, ignoring whitespace and the contract's name column.
    src = [re.sub(r'\s+', ' ', p).strip() for p in m.group(1).split(',')]
    doc_full = 'p_artifact_key ' + contract
    doc = [re.sub(r'\s+', ' ', p).strip() for p in doc_full.split(',')]
    assert src == doc, (src, doc)


def test_security_definer_and_pinned_configuration():
    head = NORM.split('$open_conflict$')[0]
    assert 'LANGUAGE plpgsql' in head
    assert 'SECURITY DEFINER' in head
    assert re.search(r"SET search_path = pg_catalog, rss(?!\w)", head)
    assert "SET rss.writer_ctx = 'controlled'" in head
    assert 'SECURITY INVOKER' not in head


def test_scope_no_ddl_no_grants_no_ownership():
    for bad in (r'\bCREATE (TABLE|INDEX|TRIGGER|TYPE|DOMAIN|ROLE|SCHEMA|VIEW|EXTENSION)\b', r'\bALTER (TABLE|ROLE|FUNCTION)\b',
                r'\bGRANT\b', r'\bREVOKE\b', r'\bDROP\b', r'\bOWNER TO\b', r'\bSET ROLE\b', r'\bSET SESSION AUTHORIZATION\b'):
        assert not re.search(bad, CODE, re.I), bad


def test_no_transaction_control_sleep_advisory_or_external_call():
    for bad in (r'\bCOMMIT\b', r'\bROLLBACK\b', r'\bSAVEPOINT\b', r'pg_sleep', r'pg_advisory', r'\bdblink\b', r'\bCOPY\b',
                r'\bEXECUTE\b', r'\bPERFORM\b', r'\bDELETE\b', r'\bTRUNCATE\b'):
        assert not re.search(bad, BODY, re.I), bad


def test_barrier_check_is_the_first_statement_and_only_once():
    assert BODY_NORM.count('rss.barrier_open()') == 1
    first_stmt = BODY_NORM.split('BEGIN', 1)[1].strip()
    assert first_stmt.startswith('IF rss.barrier_open() THEN RETURN ROW(\'REJECTED_RESTORE_BARRIER\''), first_stmt[:120]


def test_barrier_precedes_every_lock_and_every_write():
    b = _pos('rss.barrier_open()')
    assert b < _pos('FOR UPDATE')
    for token in ('INSERT INTO', 'UPDATE rss.'):
        assert b < _pos(token), token
    assert BODY_NORM.count('FOR UPDATE') == 2


def test_lock_order_slot_then_attempt():
    slot = _pos('FROM rss.artifact_publication_slot s WHERE s.artifact_key = p_artifact_key FOR UPDATE')
    att = _pos('FROM rss.artifact_production_attempt a WHERE a.artifact_attempt_id = p_close_artifact_attempt_id FOR UPDATE')
    assert slot < att
    # no write before both locks have been taken
    assert att < _pos('INSERT INTO')
    assert att < _pos('UPDATE rss.')


def test_argument_rules_follow_the_slot_lock_and_the_hold_decision_and_run_only_without_an_active_hold():
    """R59-C2 (DL-067): the incident-only argument rules are checked only on the no-hold path, after the slot lock and the hold decision,
    and before the optional attempt lock. Static source-order check; it does not prove PL/pgSQL runtime behavior."""
    slot = _pos('FOR UPDATE')
    hold_decision = _pos("IF v_slot_state = 'CONFLICT_HOLD' THEN")
    attempt_lock = _pos('FOR UPDATE', start=slot + 1)
    for token in ("p_reason = 'IDENTITY_CONFLICT'", "p_reason = 'CONTENT_DIGEST_MISMATCH'", 'IS DISTINCT FROM \'IDENTITY_CONFLICT\''):
        assert slot < hold_decision < _pos(token) < attempt_lock, token
    assert "invalid_parameter_value" in BODY
    assert 'p_observed_generation_id IS NOT NULL OR p_reference_generation_id IS NOT NULL' in BODY_NORM
    assert 'p_observed_generation_id IS NULL OR p_reference_generation_id IS NULL' in BODY_NORM
    m = re.search(r"IF v_slot_state = 'CONFLICT_HOLD' THEN (.*?) ELSE v_hold_active := false; (.*?) END IF; -?\s*(?:--)?\s*(?:IF p_close|$)", BODY_NORM)
    assert m, 'hold decision block not found'
    active, no_hold = m.group(1), m.group(2)
    for token in ('p_reason', 'p_observed_generation_id', 'p_reference_generation_id', 'p_private_evidence_ref', 'RAISE EXCEPTION \'rss: open_conflict reason'):
        assert token not in active.replace("RAISE EXCEPTION 'rss: slot is in CONFLICT_HOLD without an ENTERED event as its latest event' USING ERRCODE = 'integrity_constraint_violation';", ''), token
    assert no_hold.count('invalid_parameter_value') == 3


def test_incident_insert_never_supplies_the_public_reference():
    m = re.search(r'INSERT INTO rss\.artifact_conflict_incident \((.*?)\) VALUES', BODY_NORM)
    assert m
    cols = [c.strip() for c in m.group(1).split(',')]
    assert cols == ['artifact_key', 'reason_code', 'observed_generation_id', 'reference_generation_id', 'private_evidence_ref']
    assert 'public_incident_ref' not in BODY
    assert 'incident_id' not in cols


def test_event_and_slot_projection_written_together():
    assert re.search(r"INSERT INTO rss\.artifact_slot_event \(artifact_key, event_seq, event_kind, incident_id\) "
                     r"VALUES \(p_artifact_key, COALESCE\(v_last_seq, 0\) \+ 1, 'CONFLICT_HOLD_ENTERED', v_incident_id\)", BODY_NORM)
    assert re.search(r"UPDATE rss\.artifact_publication_slot SET slot_state = 'CONFLICT_HOLD' WHERE artifact_key = p_artifact_key", BODY_NORM)
    assert 'CONFLICT_HOLD_RELEASED' not in BODY


def test_active_hold_returns_the_existing_incident_without_new_rows():
    active = re.search(r"IF v_slot_state = 'CONFLICT_HOLD' THEN (.*?) ELSE v_hold_active := false;", BODY_NORM).group(1)
    assert 'v_incident_id := v_last_inc' in active and 'v_hold_active := true' in active
    assert 'INSERT' not in active and 'UPDATE' not in active
    first = re.search(r"IF NOT v_hold_active THEN (.*?) END IF;", BODY_NORM).group(1)
    assert 'INSERT INTO rss.artifact_conflict_incident' in first
    assert "slot_state = 'CONFLICT_HOLD'" in first
    # nothing but the guarded block writes an incident, a slot event or the slot projection
    assert BODY_NORM.count('INSERT INTO rss.artifact_conflict_incident') == 1
    assert BODY_NORM.count('INSERT INTO rss.artifact_slot_event') == 1
    assert BODY_NORM.count('UPDATE rss.artifact_publication_slot') == 1


def test_active_hold_consistency_check_is_made_under_the_slot_lock():
    slot = _pos('FOR UPDATE')
    last_event = _pos('FROM rss.artifact_slot_event')
    consistency = _pos("v_last_kind IS DISTINCT FROM 'CONFLICT_HOLD_ENTERED'")
    assert slot < last_event < _pos("IF v_slot_state = 'CONFLICT_HOLD' THEN") < consistency
    assert re.search(r"IF NOT FOUND OR v_last_kind IS DISTINCT FROM 'CONFLICT_HOLD_ENTERED' THEN RAISE EXCEPTION [^;]*? USING ERRCODE = 'integrity_constraint_violation';", BODY_NORM)


def test_optional_attempt_validation_runs_in_both_paths_before_any_first_hold_write():
    attempt_block = _pos("IF p_close_artifact_attempt_id IS NOT NULL THEN")
    assert _pos("IF v_slot_state = 'CONFLICT_HOLD' THEN") < attempt_block
    assert attempt_block < _pos('IF NOT v_hold_active THEN') < _pos('INSERT INTO rss.artifact_conflict_incident')
    # the attempt block is not nested in either branch of the hold decision
    decision_end = _pos("IF p_close_artifact_attempt_id IS NOT NULL THEN")
    assert BODY_NORM[:decision_end].count('IF ') - BODY_NORM[:decision_end].count('END IF;') == 0


def test_attempt_closure_is_conditional_fixed_reason_and_clears_is_current():
    assert "p_close_artifact_attempt_id IS NOT NULL AND v_cur_state IN ('CREATED', 'RUNNING')" in BODY_NORM
    assert re.search(r"VALUES \(p_close_artifact_attempt_id, v_cur_seq \+ 1, v_cur_state, 'ABORTED', 'CONFLICT_HOLD_OPENED'\)", BODY_NORM)
    assert re.search(r"UPDATE rss\.artifact_production_attempt SET is_current = false WHERE artifact_attempt_id = p_close_artifact_attempt_id", BODY_NORM)
    # the closure is not inside the first-hold block: it also runs when a hold was already active
    assert _pos("IF p_close_artifact_attempt_id IS NOT NULL AND v_cur_state") > _pos("UPDATE rss.artifact_publication_slot")
    assert 'p_fence_token' not in CODE


def test_attempt_must_belong_to_the_locked_slot_and_exist():
    assert 'v_att_key IS DISTINCT FROM p_artifact_key' in BODY_NORM
    assert 'does not exist' in BODY
    assert 'does not belong to the locked slot' in BODY


def test_generations_are_never_touched():
    assert 'artifact_generation' not in re.sub(r'(observed|reference)_generation_id|p_(observed|reference)_generation_id', '', BODY)
    assert not re.search(r'(UPDATE|INSERT INTO|FROM|JOIN)\s+rss\.artifact_generation', BODY)


def test_results_and_op_result_shape():
    rets = re.findall(r"RETURN ROW\((.*?)\)::rss\.op_result", BODY_NORM)
    assert len(rets) == 2
    assert rets[0] == "'REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL"
    assert rets[1] == "'CONFLICT_HOLD', p_close_artifact_attempt_id, NULL, NULL, v_incident_id, NULL"
    assert 'ALREADY' not in BODY


def test_result_names_exist_in_the_design_document():
    for name in ('CONFLICT_HOLD', 'REJECTED_RESTORE_BARRIER', 'CONFLICT_HOLD_OPENED', 'CONFLICT_HOLD_ENTERED'):
        assert name in CONTRACT, name


def test_raises_only_for_integrity_and_argument_faults():
    raises = re.findall(r"RAISE EXCEPTION '(.*?)'(?:, [^;]*)?\s+USING ERRCODE = '(\w+)'", BODY_NORM)
    assert raises, 'no RAISE found'
    codes = {c for _, c in raises}
    assert codes == {'invalid_parameter_value', 'integrity_constraint_violation'}
    # every RAISE EXCEPTION carries an explicit ERRCODE
    assert len(re.findall(r'RAISE EXCEPTION', BODY)) == len(raises)
