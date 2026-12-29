"""V3-RESEARCH-ARCH-001-R48 offline SOURCE-LEVEL tests for sql/rss_transition_artifact_attempt.sql.

What this file is: a set of static checks on the text of the SQL source. It reads the SQL file and the approved design
document and nothing else. It executes no SQL, starts no database, opens no connection and imports no database driver.

What this file is NOT: it does not run the function, so it does NOT verify PL/pgSQL syntax, name resolution, types, the
runtime branch behavior, locking behavior, trigger interaction or grants. Those are NOT VERIFIED by this file. Comments in
the SQL source are stripped before every check so that a comment cannot satisfy or violate a property.

The contract tokens (function signature, the nine result names) are read from the design document, not copied here,
so the design stays the single authority.

Run: python3 -m pytest -q -p no:cacheprovider sql/test_rss_transition_artifact_attempt.py"""
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SQL_PATH = os.path.join(HERE, 'rss_transition_artifact_attempt.sql')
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
    m = re.search(r'\$transition_artifact_attempt\$(.*)\$transition_artifact_attempt\$', CODE, re.S)
    assert m, 'dollar-quoted function body not found'
    return m.group(1)


BODY = _body()
BODY_NORM = re.sub(r'\s+', ' ', BODY).strip()

# Ordered (marker, token) list is derived from the SQL comments themselves: "-- D-<n> (..." introduces each step.
STEP_MARKERS = [m for m in re.finditer(r'^\s*-- D-(\d)', RAW, re.M)]


def _contract_signature():
    m = re.search(r'^rss\.transition_artifact_attempt\((.*?)\) RETURNS (rss\.op_result)$', CONTRACT, re.M)
    assert m, 'signature line not found in the design document'
    params = [re.sub(r'\s+', ' ', p.strip()) for p in m.group(1).split(',')]
    return params, m.group(2)


def _contract_result_tokens():
    toks = {}
    for m in re.finditer(r'^\| (R[1-9]) \| `([A-Z_]+)` \|', CONTRACT, re.M):
        toks[m.group(1)] = m.group(2)
    return toks


# ------------------------------------------------------------------ file shape ------------------------------------------------------
def test_source_is_one_create_function_and_nothing_else():
    assert '/*' not in RAW and '*/' not in RAW, 'block comments are not used; the comment stripper handles -- only'
    assert len(re.findall(r'\bCREATE\b', CODE)) == 1
    assert re.match(r'^CREATE OR REPLACE FUNCTION rss\.transition_artifact_attempt\(', NORM)
    assert NORM.endswith('$transition_artifact_attempt$;')
    for word in ('TABLE', 'TYPE', 'INDEX', 'TRIGGER', 'ROLE', 'SCHEMA', 'DOMAIN', 'VIEW', 'SEQUENCE', 'EXTENSION'):
        assert not re.search(r'\bCREATE\s+(?:OR\s+REPLACE\s+)?' + word + r'\b', CODE), word
    for word in ('GRANT', 'REVOKE', 'ALTER', 'DROP', 'TRUNCATE', 'CHECK', 'OWNER'):
        assert not re.search(r'\b' + word + r'\b', CODE), word


def test_dollar_quote_and_block_balance():
    assert CODE.count('$transition_artifact_attempt$') == 2
    assert BODY.count('(') == BODY.count(')')
    stripped = re.sub(r"'[^']*'", "''", BODY)
    assert len(re.findall(r'\bEND IF\b', stripped)) == len(re.findall(r'\bIF\b', stripped)) - len(re.findall(r'\bEND IF\b', stripped))
    assert re.search(r'\bBEGIN\b', stripped) and re.search(r'\bEND\s*$', BODY.strip())


# ------------------------------------------------------------------ signature and attributes -----------------------------------------
def test_signature_matches_the_design_document_exactly():
    params, ret = _contract_signature()
    m = re.search(r'CREATE OR REPLACE FUNCTION rss\.transition_artifact_attempt\((.*?)\) RETURNS (rss\.op_result) LANGUAGE', NORM)
    assert m, 'signature not found in the SQL source'
    got = [re.sub(r'\s+', ' ', p.strip()) for p in m.group(1).split(',')]
    assert got == params
    assert m.group(2) == ret
    assert params == ['p_artifact_attempt_id uuid', 'p_fence_token bigint', 'p_to_state text', 'p_reason rss.reason_code']


def test_function_attributes_follow_the_writer_contract():
    assert ' LANGUAGE plpgsql ' in NORM
    assert ' SECURITY DEFINER ' in NORM
    assert ' SET search_path = pg_catalog, rss ' in NORM
    assert " SET rss.writer_ctx = 'controlled' " in NORM
    head = NORM.split('$transition_artifact_attempt$')[0]
    assert 'VOLATILE' not in head and 'STABLE' not in head and 'IMMUTABLE' not in head   # default volatility only


# ------------------------------------------------------------------ result tokens ----------------------------------------------------
def test_result_tokens_are_exactly_the_nine_of_the_design_in_the_d_order():
    contract = _contract_result_tokens()
    assert sorted(contract) == ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8', 'R9']
    returned = re.findall(r"RETURN ROW\('([A-Z_]+)'", BODY)
    expected = [contract[k] for k in ('R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8')] + [contract['R3'], contract['R9']]
    # D-4 returns R4 then R5, so the two tokens appear in that order inside one step; expected list below is in source order.
    expected = [contract['R1'], contract['R2'], contract['R3'], contract['R4'], contract['R5'], contract['R6'],
                contract['R7'], contract['R8'], contract['R3'], contract['R9']]
    assert returned == expected
    assert set(returned) == set(contract.values())
    # every other string literal in the body is a state or reason value, never an unlisted result token
    assert not re.search(r'ALREADY_TRANSITIONED|REJECTED_NO_SUCH_SLOT', BODY)


def test_every_return_is_a_full_six_field_op_result():
    rets = re.findall(r'RETURN ROW\((.*?)\)::rss\.op_result;', BODY, re.S)
    assert len(rets) == 10
    for r in rets:
        assert len(r.split(',')) == 6, r


# ------------------------------------------------------------------ order of the steps ----------------------------------------------
def test_step_markers_are_in_contract_order():
    nums = [int(m.group(1)) for m in STEP_MARKERS]
    # D-2 is marked in four parts (a) to (d), so the number 2 repeats four times.
    assert nums == [1, 2, 2, 2, 2, 3, 4, 5, 6, 7, 8, 9]


def _section(n, part=None):
    """Return the code text of step D-n (and for D-2 the lettered part) up to the next step marker."""
    pat = r'^\s*-- D-%d%s' % (n, (r' \(%s\)' % part) if part else '')
    ms = list(re.finditer(r'^\s*-- D-\d', RAW, re.M))
    for i, m in enumerate(ms):
        if re.match(pat, RAW[m.start():], re.M):
            end = ms[i + 1].start() if i + 1 < len(ms) else len(RAW)
            return re.sub(r'\s+', ' ', _strip_comments(RAW[m.end():end])).strip()
    raise AssertionError('section not found: D-%d %s' % (n, part))


def test_d1_barrier_is_first_and_before_any_table_access():
    first_table = BODY_NORM.find('rss.artifact_')
    barrier = BODY_NORM.find('rss.barrier_open()')
    assert 0 <= barrier < first_table
    assert "IF rss.barrier_open() THEN RETURN ROW('REJECTED_RESTORE_BARRIER'" in _section(1)


def test_d2_lookup_then_slot_lock_then_attempt_lock_then_revalidation():
    a, b, c, d = _section(2, 'a'), _section(2, 'b'), _section(2, 'c'), _section(2, 'd')
    assert 'FOR UPDATE' not in a and 'FROM rss.artifact_production_attempt a WHERE a.artifact_attempt_id = p_artifact_attempt_id;' in a
    assert "REJECTED_NO_SUCH_ATTEMPT" in a
    assert 'FROM rss.artifact_publication_slot s' in b and 'FOR UPDATE' in b
    assert 'FROM rss.artifact_production_attempt a' in c and 'FOR UPDATE' in c
    assert 'SELECT a.artifact_key, a.fence_token, a.is_current INTO v_att_key, v_att_fence, v_att_is_current' in c
    assert 'v_att_is_current boolean;' in BODY_NORM
    assert 'v_att_key IS DISTINCT FROM v_slot_key' in d and 'RAISE EXCEPTION' in d
    # no attempt-first row lock: the first FOR UPDATE in the body is the slot's
    first_lock = BODY_NORM.find('FOR UPDATE')
    assert BODY_NORM[:first_lock].rfind('FROM rss.artifact_publication_slot') > BODY_NORM[:first_lock].rfind('FROM rss.artifact_production_attempt')
    assert BODY_NORM.count('FOR UPDATE') == 2


def test_d3_fence_compare_is_null_safe_and_uses_the_attempts_own_fence():
    s = _section(3)
    assert 'IF p_fence_token IS DISTINCT FROM v_att_fence THEN' in s and "'STALE_FENCE'" in s


def test_d4_replay_branch_is_null_safe_covers_all_terminals_and_precedes_edge_and_reason_checks():
    s = _section(4)
    assert "v_cur_state IN ('SUCCEEDED', 'FAILED', 'ABORTED') AND v_cur_state = p_to_state" in s
    assert 'p_reason IS NOT DISTINCT FROM v_cur_reason' in s
    assert s.index("'REPLAYED_TERMINAL_STATE'") < s.index("'REJECTED_REASON_MISMATCH'")
    assert 'INSERT' not in s and 'UPDATE' not in s
    assert BODY_NORM.index('REPLAYED_TERMINAL_STATE') < BODY_NORM.index('v_edge_ok :=') < BODY_NORM.index('v_reason_ok :=')
    assert BODY_NORM.index('REJECTED_REASON_MISMATCH') < BODY_NORM.index('v_edge_ok :=')


def test_d5_edge_set_is_exactly_the_five_f4_edges_and_not_succeeded():
    s = _section(5)
    want = ("v_edge_ok := (v_cur_state = 'CREATED' AND p_to_state IN ('RUNNING', 'FAILED', 'ABORTED')) "
            "OR (v_cur_state = 'RUNNING' AND p_to_state IN ('FAILED', 'ABORTED'));")
    assert want in s
    assert 'IF v_edge_ok IS NOT TRUE THEN' in s and "'REJECTED_ILLEGAL_EDGE'" in s
    assert 'edge_allowed' not in BODY            # F4 has its own set; RUNNING->SUCCEEDED lives only in F3/F3R
    edge_expr = s.split('v_edge_ok :=')[1].split(';')[0]
    assert 'SUCCEEDED' not in edge_expr


def test_d6_reason_rules_are_exactly_dl047_and_dl052_and_reject_the_f5_internal_reason():
    s = _section(6)
    want = ("v_reason_ok := CASE p_to_state WHEN 'RUNNING' THEN p_reason IS NULL "
            "WHEN 'FAILED' THEN p_reason IS NOT DISTINCT FROM 'EXECUTION_FAILED' "
            "WHEN 'ABORTED' THEN p_reason IS NOT DISTINCT FROM 'EXECUTION_ABORTED' END;")
    assert want in s
    assert 'IF v_reason_ok IS NOT TRUE THEN' in s and "'REJECTED_REASON_NOT_ALLOWED'" in s
    assert 'CONFLICT_HOLD_OPENED' not in CODE and 'REPLACEMENT_TARGET_LOST' not in CODE
    assert set(re.findall(r"'(EXECUTION_[A-Z]+)'", BODY)) == {'EXECUTION_FAILED', 'EXECUTION_ABORTED'}


def test_d7_hold_rejects_only_the_start_edge_and_d8_is_the_defensive_start_fence():
    s7, s8 = _section(7), _section(8)
    assert "IF p_to_state = 'RUNNING' AND v_slot_state = 'CONFLICT_HOLD' THEN" in s7 and "'REJECTED_CONFLICT_HOLD'" in s7
    assert 'FAILED' not in s7 and 'ABORTED' not in s7
    assert "IF p_to_state = 'RUNNING' AND p_fence_token IS DISTINCT FROM v_slot_fence THEN" in s8 and "'STALE_FENCE'" in s8
    assert BODY_NORM.index("'REJECTED_REASON_NOT_ALLOWED'") < BODY_NORM.index("'REJECTED_CONFLICT_HOLD'")   # D-6 before D-7 (matrix row 18a)


def test_d9_is_the_only_place_that_writes_and_writes_exactly_one_transition():
    s = _section(9)
    assert len(re.findall(r'\bINSERT INTO\b', BODY)) == 1 and len(re.findall(r'(?<!FOR )\bUPDATE\b', BODY)) == 1
    assert not re.search(r'\b(DELETE|MERGE|COPY|TRUNCATE)\b', BODY)
    assert 'INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state, reason_code) ' \
           'VALUES (p_artifact_attempt_id, v_cur_seq + 1, v_cur_state, p_to_state, p_reason);' in s
    assert "IF p_to_state IN ('FAILED', 'ABORTED') THEN UPDATE rss.artifact_production_attempt SET is_current = false " \
           'WHERE artifact_attempt_id = p_artifact_attempt_id; END IF;' in s
    assert "'TRANSITION_APPLIED'" in s
    for n, part in ((1, None), (3, None), (4, None), (5, None), (6, None), (7, None), (8, None)):
        t = _section(n, part)
        assert 'INSERT' not in t and 'UPDATE' not in t.replace('FOR UPDATE', '')
    assert 'SUCCEEDED' not in s


# ------------------------------------------------------------------ boundaries and hygiene --------------------------------------------
def test_no_transaction_control_dynamic_sql_or_side_effects():
    for word in ('COMMIT', 'ROLLBACK', 'SAVEPOINT', 'EXECUTE', 'PERFORM', 'pg_advisory', 'pg_sleep', 'dblink', 'LISTEN',
                 'NOTIFY', 'RAISE NOTICE', 'RAISE WARNING', 'LOOP', 'WHILE', 'FOREACH', 'EXCEPTION WHEN'):
        assert not re.search(r'\b' + re.escape(word) + r'\b', BODY if word != 'EXECUTE' else BODY.replace('FOR UPDATE', '')), word
    assert not re.search(r'\bFOR\s+\w+\s+IN\b', BODY)
    # the only RAISE statements are the three integrity faults plus the revalidation fault (four), none is a result code
    raises = re.findall(r'RAISE EXCEPTION', BODY)
    assert len(raises) == 4
    assert all("ERRCODE = 'integrity_constraint_violation'" in m for m in re.findall(r'RAISE EXCEPTION.*?;', BODY, re.S))


def test_no_null_unsafe_comparison_of_caller_inputs():
    for pat in (r'=\s*p_reason', r'<>\s*p_reason', r'!=\s*p_reason', r'=\s*p_fence_token', r'<>\s*p_fence_token',
                r'p_reason\s*=', r'p_reason\s*<>', r'p_fence_token\s*=', r'p_fence_token\s*<>'):
        assert not re.search(pat, BODY), pat


def test_state_literals_are_the_five_attempt_states_only():
    states = set(re.findall(r"'([A-Z_]+)'", BODY)) - {'EXECUTION_FAILED', 'EXECUTION_ABORTED', 'CONFLICT_HOLD'}
    results = set(_contract_result_tokens().values())
    assert states - results == {'CREATED', 'RUNNING', 'SUCCEEDED', 'FAILED', 'ABORTED'}


def test_public_repository_hygiene():
    forbidden = ['/' + 'home' + '/', '/' + 'root', '/' + 'tmp', '/' + 'mnt' + '/', '192' + '.168', '100' + '.116', '/' + 'dev' + '/', 'nv' + 'me']
    for needle in forbidden:
        assert needle not in RAW
    assert not re.search(r'(?i)password|secret|token\s*=\s*[\'"][^\'"]{8,}', CODE)
