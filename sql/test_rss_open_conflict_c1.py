"""V3-RESEARCH-ARCH-001-R59-C1 offline SOURCE-LEVEL tests: exact error classification of sql/rss_open_conflict.sql under DL-064.

What this file is: static checks on the text of the F5 SQL source, on the text of the R59-C1 clarification and on the git blob
identities of files that must stay unchanged. It executes no SQL, starts no database and opens no connection.

What this file is NOT: it does not run F5, so it does not verify runtime SQLSTATE values (R59 harness checks B10a-B10f observed
them on the Lab database; they were NOT re-run for R59-C1 because no source change was made). It does not decide R59-R02
(active-hold precedence) and pins no order for it beyond what test_rss_open_conflict.py already checks.

It is a new file; the R59 test file is unchanged.

R59-C2 update: the argument-rule order assertion follows DL-067 (after the slot lock); the F5 blobs changed by R59-C2 are no longer pinned.

Run: python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict_c1.py"""
import hashlib
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
SQL_PATH = os.path.join(HERE, 'rss_open_conflict.sql')
CLARIFICATION = os.path.join(REPO, 'reviews', 'V3-RESEARCH-ARCH-001-R59-C1-DL064-WRITER-ERROR-TAXONOMY-CLARIFICATION.md')

# SQLSTATE values of the PostgreSQL condition names this contract uses (PostgreSQL manual, appendix "Error Codes").
SQLSTATE = {'invalid_parameter_value': '22023', 'integrity_constraint_violation': '23000'}

# Blob identities (git hash-object) that must not change in this task.
UNCHANGED_BLOBS = {
    os.path.join('reviews', 'V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md'): '1f02e3888dd561fd379340296e2847f59d50dd1d',
    os.path.join('reviews', 'V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md'): 'aa18e0b0ead23dc5264064fef6c0684be90bf619',
    os.path.join('reviews', 'V3-RESEARCH-ARCH-001-R56-C1-F4-SPEC-DDL-ERRATUM-PROPOSAL.md'): '7c601dc4570cbf35a7ed01d72b0acbc0cbee8d70',
    os.path.join('sql', 'rss_transition_artifact_attempt.sql'): '6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c',
    os.path.join('sql', 'test_rss_transition_artifact_attempt.py'): '547b5d9d5a60b6e41da056b916ff20c8f2ce03a2',
    # R59-C2 intentionally changed sql/rss_open_conflict.sql and sql/test_rss_open_conflict.py; their R59 blobs
    # (91b5a4f3ec0cd9536b3eb296f7d7136cfe05d5f7 and df0f31014f1b9398b70b47ffb3b6307e3f6d1ad0) are no longer pinned.
}


def _read(p):
    with open(p, encoding='utf8') as f:
        return f.read()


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


CODE = _strip_comments(_read(SQL_PATH))
BODY = re.search(r'\$open_conflict\$(.*)\$open_conflict\$', CODE, re.S).group(1)
BODY_NORM = re.sub(r'\s+', ' ', BODY).strip()
RAISES = re.findall(r"RAISE EXCEPTION '([^']*)'(?:, [^;]*?)?\s+USING ERRCODE = '(\w+)';", BODY_NORM)


def _blob(path):
    with open(os.path.join(REPO, path), 'rb') as f:
        data = f.read()
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


def _raise_pos(fragment):
    m = re.search(r"RAISE EXCEPTION '[^']*" + re.escape(fragment), BODY_NORM)
    assert m, fragment
    return m.start()


ARG_RAISES = ('is not an incident reason', 'IDENTITY_CONFLICT requires both generation ids to be NULL', 'CONTENT_DIGEST_MISMATCH requires both generation ids')
INTEGRITY_RAISES = ('slot of the conflict does not exist', 'to close does not exist', 'does not belong to the locked slot',
                    'has no transition history', 'CONFLICT_HOLD without an ENTERED event')


def test_exactly_the_expected_raise_statements_exist():
    assert len(RAISES) == len(re.findall(r'RAISE EXCEPTION', BODY)) == len(ARG_RAISES) + len(INTEGRITY_RAISES) == 8


def test_invalid_argument_raises_use_invalid_parameter_value_22023():
    assert SQLSTATE['invalid_parameter_value'] == '22023'
    for frag in ARG_RAISES:
        hits = [c for m, c in RAISES if frag in m]
        assert hits == ['invalid_parameter_value'], (frag, hits)


def test_integrity_raises_use_integrity_constraint_violation_class_23():
    assert SQLSTATE['integrity_constraint_violation'].startswith('23')
    for frag in INTEGRITY_RAISES:
        hits = [c for m, c in RAISES if frag in m]
        assert hits == ['integrity_constraint_violation'], (frag, hits)


def test_22023_is_never_used_for_a_persisted_state_or_business_condition():
    state_words = ('does not exist', 'does not belong', 'no transition history', 'without an ENTERED event')
    for message, code in RAISES:
        if any(w in message for w in state_words):
            assert code != 'invalid_parameter_value', message
    assert {c for _, c in RAISES} == {'invalid_parameter_value', 'integrity_constraint_violation'}


def test_no_numeric_sqlstate_literal_and_no_other_condition_name():
    assert not re.search(r"SQLSTATE\s*'", CODE, re.I)
    assert not re.search(r"ERRCODE\s*=\s*'[0-9A-Z]{5}'", CODE)
    assert not re.search(r"\bUSING\s+(?!ERRCODE\b)\w+\s*=", BODY_NORM)   # no other USING option such as MESSAGE, DETAIL, HINT


def test_no_exception_handler_and_no_catch_all():
    for bad in (r'\bEXCEPTION\s+WHEN\b', r'\bWHEN\s+OTHERS\b', r'\bWHEN\s+SQLSTATE\b', r'\bGET\s+(STACKED\s+)?DIAGNOSTICS\b',
                r'\bSQLERRM\b', r'\bSQLSTATE\b'):
        assert not re.search(bad, CODE, re.I), bad
    # the only EXCEPTION tokens are the eight RAISE EXCEPTION statements
    assert len(re.findall(r'\bEXCEPTION\b', BODY)) == 8
    assert 'BEGIN' in BODY_NORM and BODY_NORM.count('BEGIN') == 1     # no nested block that could carry a handler


def test_every_raise_carries_an_explicit_errcode():
    assert len(re.findall(r'RAISE\b', BODY)) == len(RAISES)


def test_p0_barrier_precedes_every_raise_every_lock_and_every_write():
    barrier = BODY_NORM.index('rss.barrier_open()')
    assert barrier < BODY_NORM.index('RAISE')
    assert barrier < BODY_NORM.index('FOR UPDATE')
    assert barrier < BODY_NORM.index('INSERT INTO')
    assert barrier < BODY_NORM.index('UPDATE rss.')
    first = BODY_NORM.split('BEGIN', 1)[1].strip()
    assert first.startswith("IF rss.barrier_open() THEN RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;")


def test_argument_raises_follow_the_slot_lock_and_precede_the_attempt_lock_and_every_write():
    """Order changed by R59-C2 (DL-067): the three argument-only rules run on the no-hold path only, after the slot lock."""
    slot_lock = BODY_NORM.index('FOR UPDATE')
    attempt_lock = BODY_NORM.index('FOR UPDATE', slot_lock + 1)
    write = BODY_NORM.index('INSERT INTO')
    for frag in ARG_RAISES:
        assert slot_lock < _raise_pos(frag) < attempt_lock and _raise_pos(frag) < write, frag


def test_integrity_raises_follow_the_slot_lock_and_are_reads_of_persisted_state():
    slot_lock = BODY_NORM.index('FOR UPDATE')
    for frag in INTEGRITY_RAISES:
        assert _raise_pos(frag) > slot_lock, frag


def test_business_outcomes_are_returned_not_raised():
    rets = re.findall(r"RETURN ROW\('(\w+)'", BODY_NORM)
    assert rets == ['REJECTED_RESTORE_BARRIER', 'CONFLICT_HOLD']
    for message, _ in RAISES:
        assert 'CONFLICT_HOLD opened' not in message and 'REJECTED_' not in message


def test_argument_rule_conditions_are_unchanged_from_r59():
    assert "p_reason IS DISTINCT FROM 'IDENTITY_CONFLICT' AND p_reason IS DISTINCT FROM 'CONTENT_DIGEST_MISMATCH'" in BODY_NORM
    assert "p_reason = 'IDENTITY_CONFLICT' AND (p_observed_generation_id IS NOT NULL OR p_reference_generation_id IS NOT NULL)" in BODY_NORM
    assert "p_reason = 'CONTENT_DIGEST_MISMATCH' AND (p_observed_generation_id IS NULL OR p_reference_generation_id IS NULL)" in BODY_NORM


def test_files_that_must_stay_unchanged_keep_their_blob_identity():
    for path, expected in UNCHANGED_BLOBS.items():
        assert _blob(path) == expected, path


def test_clarification_records_dl064_and_leaves_r59_r02_open():
    text = _read(CLARIFICATION)
    for needle in ('DL-064', '22023', 'invalid_parameter_value', 'REJECTED_RESTORE_BARRIER', '1f02e3888dd561fd379340296e2847f59d50dd1d',
                   'R59-R02', 'PROPOSED SUCCESSOR CLARIFICATION', 'R59-C1-O01', 'WHEN OTHERS'):
        assert needle in text, needle
    assert 'does not decide R59-R02' in text or 'does not answer it' in text
    assert 'R59-R02: OPEN' in text
    assert 'NOT ACCEPTED' in text
