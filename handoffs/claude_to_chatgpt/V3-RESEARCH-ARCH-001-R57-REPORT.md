# V3-RESEARCH-ARCH-001-R57 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R57
**Execution status:** COMPLETE
**Date:** 2026-12-29

## Interpretation notes

- Execution-start HEAD (remote tip of the task branch, equal to the local checkout, read before editing): `a7a40a90a4a543f40e1cfc6160839c27a0e765e5`; its parent is the task-issuance base `2d66db3ab819ffc701dd4ef5d7fb0bcbf782bc2a` and the delta is the Channel A task file.
- Source blobs at the start HEAD matched the task-issuance identities: `sql/rss_transition_artifact_attempt.sql` `e23ac080133ea2aa3d36e22dfc4bf2c5a1167a21`; `sql/test_rss_transition_artifact_attempt.py` `fa24aab4405594386629ad897567bb2b1815d624`.
- Remote refs observed at the start: `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` (as before); `main` `3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281`, which differs from `44d82124b77f7e29da50e5b936c2f664dfe47c6e` that I recorded in earlier tasks. I did not touch `main` and did not investigate the change.
- The D-2(c) comment line ("…together with its latest transition") was left as written; it is not part of the requested change.

## Changes made

- SQL: one DECLARE line `v_att_is_current boolean;` and the D-2(c) SELECT list extended with `a.is_current` and the INTO list extended with `v_att_is_current`. Same table, same primary-key predicate, same `FOR UPDATE`, same position under the slot lock. The variable is not read anywhere else (the only two non-comment occurrences are the declaration and the INTO target).
- Test: two assertions added inside the existing `test_d2_lookup_then_slot_lock_then_attempt_lock_then_revalidation`: the exact D-2(c) SELECT/INTO text (checked on the D-2(c) section, which also still has `FOR UPDATE` asserted by the existing line) and the declaration. No new test function; the count stays 19.

## Changed file paths

```
M	sql/rss_transition_artifact_attempt.sql
M	sql/test_rss_transition_artifact_attempt.py
A	handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R57-REPORT.md
```

## Commit SHA

Code commit: `19dba9e31e2e059f1770b8113abeb4d28dbe0206`, parent `a7a40a90a4a543f40e1cfc6160839c27a0e765e5`. This report is committed separately after it; its SHA is given in the Owner message that accompanies it.

## Tests and their actual results

Command, run from the repository root: `python3 -m pytest -q -p no:cacheprovider sql/test_rss_transition_artifact_attempt.py`

| Run | Result | Exit |
|---|---|---|
| Before editing | `19 passed in 0.03s` | 0 |
| After editing | `19 passed in 0.07s` | 0 |

Additional local sanity check (not requested; offline only): with the new test lines in place and the original SQL restored temporarily, the suite reported `1 failed, 18 passed`, the failure being the D-2 test. The edited SQL was then restored and the suite passed again (`19 passed in 0.02s`). The tests are offline Python source-level checks; they are not SQL parse, execution or runtime verification. SQL parse, PostgreSQL, DB, Lab, runtime, `sudo`: NOT RUN.

Privacy check (standard forbidden-literal list) on the two changed files: no match, exit 1. On this report: run before its commit; the result is stated in the Owner message. Pre-commit hook: printed no observable result; no hook pass is claimed. The complete staged diff of the code commit (28 lines, range 1 to 28) was displayed untruncated and read.

## Evidence

| File | Blob before | Blob after |
|---|---|---|
| `sql/rss_transition_artifact_attempt.sql` | `e23ac080133ea2aa3d36e22dfc4bf2c5a1167a21` | `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c` |
| `sql/test_rss_transition_artifact_attempt.py` | `fa24aab4405594386629ad897567bb2b1815d624` | `547b5d9d5a60b6e41da056b916ff20c8f2ce03a2` |

Diff summary from the start HEAD to the code commit: 2 files, 4 insertions, 1 deletion (SQL 2 insertions and 1 deletion; test 2 insertions). Full diff of the code commit:

```diff
diff --git a/sql/rss_transition_artifact_attempt.sql b/sql/rss_transition_artifact_attempt.sql
index e23ac08..6de7ef9 100644
--- a/sql/rss_transition_artifact_attempt.sql
+++ b/sql/rss_transition_artifact_attempt.sql
@@ -44,6 +44,7 @@ DECLARE
   v_slot_fence   bigint;
   v_att_key      rss.digest_bytes;
   v_att_fence    bigint;
+  v_att_is_current boolean;
   v_cur_seq      integer;
   v_cur_state    text;
   v_cur_reason   rss.reason_code;
@@ -74,7 +75,7 @@ BEGIN
   END IF;
 
   -- D-2 (c): lock the attempt and re-read it under the slot lock, together with its latest transition.
-  SELECT a.artifact_key, a.fence_token INTO v_att_key, v_att_fence
+  SELECT a.artifact_key, a.fence_token, a.is_current INTO v_att_key, v_att_fence, v_att_is_current
     FROM rss.artifact_production_attempt a
    WHERE a.artifact_attempt_id = p_artifact_attempt_id
      FOR UPDATE;
diff --git a/sql/test_rss_transition_artifact_attempt.py b/sql/test_rss_transition_artifact_attempt.py
index fa24aab..547b5d9 100644
--- a/sql/test_rss_transition_artifact_attempt.py
+++ b/sql/test_rss_transition_artifact_attempt.py
@@ -172,6 +172,8 @@ def test_d2_lookup_then_slot_lock_then_attempt_lock_then_revalidation():
     assert "REJECTED_NO_SUCH_ATTEMPT" in a
     assert 'FROM rss.artifact_publication_slot s' in b and 'FOR UPDATE' in b
     assert 'FROM rss.artifact_production_attempt a' in c and 'FOR UPDATE' in c
+    assert 'SELECT a.artifact_key, a.fence_token, a.is_current INTO v_att_key, v_att_fence, v_att_is_current' in c
+    assert 'v_att_is_current boolean;' in BODY_NORM
     assert 'v_att_key IS DISTINCT FROM v_slot_key' in d and 'RAISE EXCEPTION' in d
     # no attempt-first row lock: the first FOR UPDATE in the body is the slot's
     first_lock = BODY_NORM.find('FOR UPDATE')
```

## Discovered defects

None new. The source gap named in R55 (missing `is_current` read in D-2(c)) is aligned in source; no behavior depends on it.

## Outstanding risks

- The capture is a re-read only. The value is not used, so there is no behavioral effect. The complete schema and integration remain NOT VERIFIED.
- R49 and R51 evidence was produced on the earlier source; this change was not run against PostgreSQL. A re-execution would need a separate authorization.
- `main` differs from the SHA I recorded earlier; it is outside this task.

## Recommended next step

ChatGPT independent review of the two-file diff, then state synchronization. Any SQL parse or runtime re-check is a separate, separately authorized task.
