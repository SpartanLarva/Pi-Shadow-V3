"""V3-RESEARCH-ARCH-001-R61 offline SOURCE-LEVEL tests for sql/rss_release_conflict_hold.sql (F6).

What this file is: static checks on the text of the SQL source, the approved design document and the accepted R60 clarification (DL-069).
It executes no SQL, starts no database, opens no connection and imports no database driver.

What this file is NOT: it does not run the function. It does NOT verify PL/pgSQL syntax, name resolution, types, runtime branch behavior,
locking or concurrency behavior, trigger interaction or grants. All of that is NOT VERIFIED by this file; no Lab or PostgreSQL run was
authorized for R61. The concurrency cases of the contract (12, 12a, 13, 14) are covered here only as SOURCE properties (slot lock first,
every decision after the lock, one append); runtime concurrency evidence is NOT PROVEN. Comments in the SQL are stripped before every check.

Run: python3 -m pytest -q -p no:cacheprovider sql/test_rss_release_conflict_hold.py"""
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SQL_PATH = os.path.join(HERE, 'rss_release_conflict_hold.sql')
CONTRACT_PATH = os.path.join(REPO, 'reviews', 'V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md')
R60_PATH = os.path.join(REPO, 'reviews', 'V3-RESEARCH-ARCH-001-R60-F6-RELEASE-CONFLICT-HOLD-CONTRACT-CLARIFICATION-PROPOSAL.md')


def _read(p):
    with open(p, encoding='utf8') as f:
        return f.read()


RAW = _read(SQL_PATH)
CONTRACT = _read(CONTRACT_PATH)
R60 = _read(R60_PATH)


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


def _body():
    m = re.search(r'\$release_conflict_hold\$(.*)\$release_conflict_hold\$', CODE, re.S)
    assert m, 'dollar-quoted function body not found'
    return m.group(1)


BODY = _body()
BODY_NORM = re.sub(r'\s+', ' ', BODY).strip()


def _pos(token, text=BODY_NORM, start=0):
    i = text.find(token, start)
    assert i >= 0, 'token not found: %r' % token
    return i


def _raises():
    """(message-start, errcode, position) of every RAISE EXCEPTION."""
    return [(m.group(1), m.group(2), m.start()) for m in re.finditer(r"RAISE EXCEPTION '(.*?)'(?:, [^;]*?)?\s+USING ERRCODE = '(\w+)'", BODY_NORM)]


def _raise_pos(fragment):
    for msg, code, pos in _raises():
        if fragment in msg:
            return pos
    raise AssertionError('raise not found: ' + fragment)


ARG_RAISES = ('requires a resolution reason', 'requires a resolution disposition', 'is not an accepted disposition',
              'requires an authority reference', 'requires an actor reference')
INTEGRITY_RAISES = ('slot of the conflict hold does not exist', 'does not exist', 'does not belong to the locked slot', 'has no ENTERED event',
                    'has no slot event', 'OPEN but its latest event is not RELEASED', 'CONFLICT_HOLD but its latest event is not ENTERED',
                    'is not a state of the slot event history', 'already has a RELEASED event')


def test_no_block_comments_and_single_function():
    assert '/*' not in RAW and '*/' not in RAW
    assert len(re.findall(r'CREATE OR REPLACE FUNCTION', CODE)) == 1
    assert len(re.findall(r'CREATE\b', CODE)) == 1
    assert 'rss.release_conflict_hold(' in CODE


def test_signature_matches_the_design_document_and_the_r60_text():
    m = re.search(r'^rss\.release_conflict_hold\(p_artifact_key (.*?)\) RETURNS (rss\.op_result)$', re.sub(r'\n\s+', ' ', CONTRACT), re.M)
    assert m, 'signature not found in the design document'
    contract_params = 'p_artifact_key ' + re.sub(r'\s+', ' ', m.group(1)).strip()
    sql = re.search(r'FUNCTION rss\.release_conflict_hold\((.*?)\) RETURNS rss\.op_result', CODE, re.S).group(1)
    sql_params = re.sub(r'\s+', ' ', re.sub(r'\s{2,}', ' ', sql)).strip()
    norm = lambda s: re.sub(r'\s*,\s*', ',', re.sub(r'\s+', ' ', s)).strip()
    assert norm(sql_params) == norm(contract_params)
    assert 'p_authority_ref rss.opaque_ref' in sql_params and 'p_actor_ref rss.opaque_ref' in sql_params
    assert 'p_resolution_disposition text' in sql_params and 'p_resolution_reason rss.reason_code' in sql_params
    assert 'RETURNS rss.op_result' in CODE
    assert 'p_resolution_disposition text' in R60 or 'p_resolution_disposition text' in CONTRACT


def test_security_definer_owner_neutral_and_pinned_configuration():
    assert 'SECURITY DEFINER' in CODE
    assert 'SET search_path = pg_catalog, rss' in CODE
    assert "SET rss.writer_ctx = 'controlled'" in CODE
    assert 'LANGUAGE plpgsql' in CODE


def test_scope_no_ddl_no_grants_no_ownership_no_other_object():
    for bad in ('CREATE TABLE', 'CREATE TYPE', 'CREATE INDEX', 'CREATE TRIGGER', 'CREATE ROLE', 'ALTER ', 'DROP ', 'GRANT ', 'REVOKE ',
                'CREATE SCHEMA', 'CREATE EXTENSION', 'OWNER TO'):
        assert bad not in CODE.upper(), bad


def test_no_transaction_control_sleep_advisory_external_call_or_catch_all():
    for bad in ('COMMIT', 'ROLLBACK', 'pg_sleep', 'advisory', 'dblink', 'COPY ', 'EXECUTE ', 'PERFORM pg_notify', 'NOTIFY'):
        assert bad not in BODY, bad
    assert 'EXCEPTION WHEN' not in BODY_NORM.upper().replace('RAISE EXCEPTION', '')
    assert 'WHEN OTHERS' not in BODY_NORM.upper()
    assert 'SQLSTATE' not in BODY


def test_p0_barrier_is_the_first_statement_and_only_once():
    assert BODY_NORM.count('rss.barrier_open()') == 1
    first = BODY_NORM[BODY_NORM.index('BEGIN') + len('BEGIN'):].strip()
    assert first.startswith("IF rss.barrier_open() THEN RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result; END IF;")


def test_barrier_precedes_every_validation_raise_lock_and_write():
    b = _pos('rss.barrier_open()')
    for token in ('FOR UPDATE', 'INSERT INTO', 'UPDATE rss.', 'RAISE EXCEPTION', 'SELECT '):
        assert b < _pos(token), token
    for frag in ARG_RAISES + INTEGRITY_RAISES:
        assert b < _raise_pos(frag), frag


def test_invocation_only_validation_precedes_every_lock_and_read_of_persisted_state():
    first_lock = _pos('FOR UPDATE')
    first_read = _pos('FROM rss.')
    for frag in ARG_RAISES:
        assert _raise_pos(frag) < first_lock and _raise_pos(frag) < first_read, frag
    assert BODY_NORM[:first_read].count('IF p_') >= 5


def test_argument_rules_are_exactly_the_accepted_ones_and_raise_22023():
    arg = [r for r in _raises() if any(f in r[0] for f in ARG_RAISES)]
    assert len(arg) == 5 and {c for _, c, _ in arg} == {'invalid_parameter_value'}
    for name in ('p_resolution_reason', 'p_resolution_disposition', 'p_authority_ref', 'p_actor_ref'):
        assert re.search(r'IF %s IS NULL THEN' % name, BODY_NORM), name
    m = re.search(r"p_resolution_disposition NOT IN \((.*?)\)", BODY_NORM)
    assert m
    assert sorted(v.strip() for v in m.group(1).split(',')) == sorted(["'IDENTITY_DEFECT_CORRECTED_NEW_KEY'", "'NONDETERMINISM_RESOLVED'", "'DOCUMENTED_EXCEPTION'"])
    # the three values equal the schema CHECK in the design document; no allow-list on the resolution reason is invented
    for v in ('IDENTITY_DEFECT_CORRECTED_NEW_KEY', 'NONDETERMINISM_RESOLVED', 'DOCUMENTED_EXCEPTION'):
        assert "'%s'" % v in CONTRACT
    assert not re.search(r'p_resolution_reason\s*(NOT )?(IN|=|<>|IS DISTINCT FROM)', BODY_NORM)


def test_lock_order_slot_then_incident_and_nothing_else_locked():
    locks = [m.start() for m in re.finditer(r'FOR UPDATE', BODY_NORM)]
    assert len(locks) == 2
    slot = _pos('FROM rss.artifact_publication_slot s')
    inc = _pos('FROM rss.artifact_conflict_incident i')
    assert slot < locks[0] < inc < locks[1]
    assert re.search(r'FROM rss\.artifact_publication_slot s WHERE s\.artifact_key = p_artifact_key FOR UPDATE', BODY_NORM)
    assert re.search(r'FROM rss\.artifact_conflict_incident i WHERE i\.incident_id = p_incident_id FOR UPDATE', BODY_NORM)


def test_integrity_raises_are_class_23_and_follow_the_slot_lock():
    slot_lock = _pos('FOR UPDATE')
    for frag in INTEGRITY_RAISES:
        assert _raise_pos(frag) > slot_lock, frag
    integ = [r for r in _raises() if r[1] == 'integrity_constraint_violation']
    assert len(integ) == 9
    # each integrity message belongs to exactly the persisted-state classification of D-3 to D-6
    assert {c for _, c, _ in _raises()} == {'invalid_parameter_value', 'integrity_constraint_violation'}
    assert len(re.findall(r'RAISE EXCEPTION', BODY)) == len(_raises())


def test_each_named_23000_case_has_its_own_check():
    assert re.search(r"IF NOT FOUND THEN RAISE EXCEPTION 'rss: slot of the conflict hold does not exist'", BODY_NORM)                       # missing slot
    assert re.search(r"i\.incident_id = p_incident_id FOR UPDATE; IF NOT FOUND THEN RAISE EXCEPTION 'rss: incident % does not exist'", BODY_NORM)  # missing incident
    assert "IF v_inc_key IS DISTINCT FROM p_artifact_key THEN" in BODY_NORM                                                               # foreign-slot incident
    assert re.search(r"IF NOT EXISTS \(SELECT 1 FROM rss\.artifact_slot_event e WHERE e\.artifact_key = p_artifact_key AND e\.incident_id = p_incident_id AND e\.event_kind = 'CONFLICT_HOLD_ENTERED'\) THEN", BODY_NORM)  # no ENTERED
    assert "IF v_slot_state = 'OPEN' THEN IF v_last_kind IS DISTINCT FROM 'CONFLICT_HOLD_RELEASED' THEN" in BODY_NORM                           # OPEN projection contradiction
    assert "ELSIF v_slot_state = 'CONFLICT_HOLD' THEN IF v_last_kind IS DISTINCT FROM 'CONFLICT_HOLD_ENTERED' THEN" in BODY_NORM             # HOLD projection contradiction
    assert re.search(r"ELSE RAISE EXCEPTION 'rss: slot state % is not a state of the slot event history'", BODY_NORM)                        # unknown projection
    assert re.search(r"SELECT 1 FROM rss\.artifact_slot_event e WHERE e\.artifact_key = p_artifact_key AND e\.incident_id = p_incident_id AND e\.event_kind = 'CONFLICT_HOLD_RELEASED'\) THEN RAISE EXCEPTION", BODY_NORM)  # case 9


def test_check_order_d3_to_d7():
    order = ['FROM rss.artifact_publication_slot s', 'FROM rss.artifact_conflict_incident i', 'IF v_inc_key IS DISTINCT FROM p_artifact_key',
             "e.event_kind = 'CONFLICT_HOLD_ENTERED') THEN", 'ORDER BY e.event_seq DESC', "IF v_slot_state = 'OPEN' THEN IF v_last_kind",
             "IF v_slot_state = 'OPEN' OR v_last_inc IS DISTINCT FROM p_incident_id THEN RETURN ROW('REJECTED_CONFLICT_HOLD_NOT_ACTIVE'",
             "e.event_kind = 'CONFLICT_HOLD_RELEASED') THEN RAISE EXCEPTION", 'INSERT INTO rss.artifact_slot_event', 'UPDATE rss.artifact_publication_slot']
    last = -1
    for token in order:
        p = _pos(token, start=last + 1)
        assert p > last, token
        last = p


def test_ordinary_refusal_exact_fields_and_no_write_before_it():
    m = re.search(r"IF v_slot_state = 'OPEN' OR v_last_inc IS DISTINCT FROM p_incident_id THEN RETURN ROW\('REJECTED_CONFLICT_HOLD_NOT_ACTIVE', NULL, NULL, NULL, p_incident_id, NULL\)::rss\.op_result; END IF;", BODY_NORM)
    assert m
    refusal = m.start()
    assert _pos('INSERT INTO') > refusal and _pos('UPDATE rss.') > refusal
    # OPEN is refused before the history self-contradiction check, so an already released incident on an OPEN slot is a refusal (cases 6 and 7)
    assert refusal < _pos("e.event_kind = 'CONFLICT_HOLD_RELEASED') THEN RAISE EXCEPTION")


def test_success_appends_exactly_one_released_event_with_the_supplied_fields_and_projects_open():
    assert BODY_NORM.count('INSERT INTO rss.artifact_slot_event') == 1
    assert BODY_NORM.count('UPDATE rss.artifact_publication_slot') == 1
    assert BODY_NORM.count('INSERT INTO') == 1 and BODY_NORM.count('UPDATE ') == 1
    m = re.search(r"INSERT INTO rss\.artifact_slot_event \((.*?)\) VALUES \((.*?)\);", BODY_NORM)
    assert m
    cols = [c.strip() for c in m.group(1).split(',')]
    vals = [v.strip() for v in re.split(r",\s*(?![^()]*\))", m.group(2))]
    assert cols == ['artifact_key', 'event_seq', 'event_kind', 'incident_id', 'resolution_reason_code', 'resolution_disposition', 'authority_ref', 'actor_ref']
    assert vals == ['p_artifact_key', 'v_last_seq + 1', "'CONFLICT_HOLD_RELEASED'", 'p_incident_id', 'p_resolution_reason', 'p_resolution_disposition', 'p_authority_ref', 'p_actor_ref']
    assert re.search(r"UPDATE rss\.artifact_publication_slot SET slot_state = 'OPEN' WHERE artifact_key = p_artifact_key;", BODY_NORM)
    assert _pos('INSERT INTO rss.artifact_slot_event') < _pos('UPDATE rss.artifact_publication_slot')
    assert BODY_NORM.rstrip().endswith("RETURN ROW('CONFLICT_HOLD_RELEASED', NULL, NULL, NULL, p_incident_id, NULL)::rss.op_result; END")
    # the release write is the last data change; nothing follows it except the return
    assert BODY_NORM.index("RETURN ROW('CONFLICT_HOLD_RELEASED'") > _pos('UPDATE rss.artifact_publication_slot')


def test_writes_only_after_all_checks_and_only_in_the_success_path():
    last_check = max(pos for _, _, pos in _raises())
    refusal = _pos("RETURN ROW('REJECTED_CONFLICT_HOLD_NOT_ACTIVE'")
    for token in ('INSERT INTO', 'UPDATE rss.'):
        assert _pos(token) > last_check and _pos(token) > refusal
    # no IF/ELSE branch encloses the write: it is at function top level after the last END IF
    tail = BODY_NORM[BODY_NORM.index('INSERT INTO'):]
    assert 'IF ' not in tail and ' ELSE ' not in tail


def test_incident_row_and_generations_are_never_touched():
    for bad in ('artifact_generation', 'artifact_generation_transition', 'artifact_parent', 'artifact_production_attempt', 'artifact_attempt_transition'):
        assert 'rss.' + bad not in BODY, bad
    assert not re.search(r'(UPDATE|INSERT INTO|DELETE FROM)\s+rss\.artifact_conflict_incident', BODY_NORM)
    assert 'DELETE' not in BODY.upper().replace('RAISE EXCEPTION', '')
    assert 'TRUNCATE' not in BODY.upper()


def test_results_and_op_result_shape():
    rows = re.findall(r"RETURN ROW\(('[A-Z_]+'), (.*?)\)::rss\.op_result", BODY_NORM)
    assert [r[0] for r in rows] == ["'REJECTED_RESTORE_BARRIER'", "'REJECTED_CONFLICT_HOLD_NOT_ACTIVE'", "'CONFLICT_HOLD_RELEASED'"]
    assert rows[0][1] == 'NULL, NULL, NULL, NULL, NULL'
    assert rows[1][1] == 'NULL, NULL, NULL, p_incident_id, NULL'
    assert rows[2][1] == 'NULL, NULL, NULL, p_incident_id, NULL'
    assert len(re.findall(r'\bRETURN\b', BODY_NORM)) == 3
    # shape of rss.op_result in the design document: (result_code, artifact_attempt_id, artifact_generation_id, fence_token, incident_id, detail_code)
    assert re.search(r'incident_id\s+uuid', CONTRACT)


def test_result_names_match_dl_069_and_no_new_result_code_or_detail_text():
    for name in ('REJECTED_RESTORE_BARRIER', 'REJECTED_CONFLICT_HOLD_NOT_ACTIVE', 'CONFLICT_HOLD_RELEASED'):
        assert name in R60
    codes = set(re.findall(r"'((?:REJECTED|CONFLICT)_[A-Z_]+)'", BODY))
    # the three result names, plus the three slot-event/state tokens the function reads or writes (no other result-like literal)
    assert codes == {'REJECTED_RESTORE_BARRIER', 'REJECTED_CONFLICT_HOLD_NOT_ACTIVE', 'CONFLICT_HOLD_RELEASED', 'CONFLICT_HOLD_ENTERED', 'CONFLICT_HOLD'}
    assert not any(re.match(r'(R[1-9]|STALE|REPLAYED)', c) for c in codes)
    assert 'detail_code' not in BODY


def test_no_domain_validation_bypass_and_no_reason_semantics():
    # ordinary type/domain input checks happen before function entry; the body neither casts the arguments to widen them nor re-checks the domains
    assert '::rss.reason_code' not in BODY and '::rss.opaque_ref' not in BODY and '::rss.digest_bytes' not in BODY
    assert not re.search(r'CAST\(', BODY.upper())


def test_raises_only_for_integrity_and_argument_faults_each_with_errcode():
    raises = re.findall(r"RAISE EXCEPTION '(.*?)'(?:, [^;]*)?\s+USING ERRCODE = '(\w+)'", BODY_NORM)
    assert len(raises) == 14   # 5 argument faults (22023) + 9 persisted-state integrity faults (23000)
    assert {c for _, c in raises} == {'invalid_parameter_value', 'integrity_constraint_violation'}
    assert len(re.findall(r'RAISE EXCEPTION', BODY)) == len(raises)


def test_slot_lock_precedes_every_decision_on_persisted_state_source_level_concurrency_property():
    """Cases 12, 12a, 13, 14 at SOURCE level only: every read that decides the outcome happens after the slot lock, so a second caller that
    waits on the slot lock re-reads the committed state. Runtime concurrency is NOT PROVEN by this test."""
    slot_lock = _pos('FOR UPDATE')
    first_decision_read = min(_pos('FROM rss.artifact_conflict_incident'), _pos('FROM rss.artifact_slot_event'))
    assert first_decision_read > slot_lock
    assert BODY_NORM.count('FROM rss.artifact_slot_event') == 3   # ENTERED existence, latest event, RELEASED existence: all after the lock
    assert BODY_NORM.count('FOR UPDATE') == 2


def test_header_states_static_only_status_and_has_no_forbidden_literals():
    assert 'NOT VERIFIED' in RAW
    # literals are assembled from fragments so that this test file itself carries none of them
    for lit in ('/' + 'home/', '/' + 'root', '/' + 'tmp', '/' + 'mnt/', '192' + '.168', '100' + '.116', '/' + 'dev/', 'nv' + 'me'):
        assert lit not in RAW, lit


def test_grant_and_owner_are_not_part_of_the_source_but_the_contract_names_the_role():
    assert 'rss_conflict_operator' not in CODE
    assert re.search(r'GRANT EXECUTE ON FUNCTION rss\.release_conflict_hold TO rss_conflict_operator;', CONTRACT)
