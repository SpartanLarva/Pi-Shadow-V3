# V3-RESEARCH-ARCH-001-R48 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R48
**Execution status:** COMPLETE WITH DEVIATIONS (see Interpretation notes: one SQL-file location choice, one `op_result` population choice; the function itself is NOT PARSED and NOT EXECUTED)
**Date:** 2026-12-27

## Interpretation notes

- **Start HEAD.** The remote task-branch HEAD read before work was `39e849272b73181e53d46ab62e48d6e96810afb7`; the local checkout equals it. The task file names base `766cee39ce1e6083f5e07d486feab6298b343cb5`. The only differences from that base are the R48 handoff commits (`CURRENT_STATE.md` M, `NEXT_ACTIONS.md` M, the task file A). This is expected handoff material, not a concurrent change.
- **File location.** The repository has no tracked `.sql` file and no `sql/` directory; tests are Python files next to their packages. The task permits one clearly named standalone function file when no convention exists, so the function is `sql/rss_transition_artifact_attempt.sql` and its offline test sits beside it.
- **`op_result` population.** The contract fixes only `result_code` for R1–R9. This implementation returns `result_code` for R1 and R2 only, and `result_code` plus `artifact_attempt_id` (the argument echoed) for R3–R9; `artifact_generation_id`, `fence_token`, `incident_id` and `detail_code` are always NULL. This is an implementation choice recorded in the SQL header; it is not a decision and is OPEN for reviewer confirmation.
- **Integrity faults.** Four conditions are `RAISE EXCEPTION` with `ERRCODE integrity_constraint_violation`, with no write and no result code: absent slot, attempt gone under the slot lock, slot/attempt key mismatch at D-2(d), and attempt with no transition history. The contract names only the D-2(d) mismatch (and the absent slot) as integrity faults; the "attempt gone" and "no history" guards are my defensive additions for states the schema should make impossible, and are OPEN for reviewer confirmation.
- **Column types** used in `DECLARE` (`rss.digest_bytes` for `artifact_key`, `integer` for `transition_seq`, `rss.reason_code`) were checked against the R47-C2 draft text (lines 350, 351, 442, 446, 618).

## Changes made

Added one function source and one offline test file, plus this report. Nothing else is changed.

- `sql/rss_transition_artifact_attempt.sql`: `CREATE OR REPLACE FUNCTION rss.transition_artifact_attempt(p_artifact_attempt_id uuid, p_fence_token bigint, p_to_state text, p_reason rss.reason_code) RETURNS rss.op_result`, `LANGUAGE plpgsql`, `SECURITY DEFINER`, `SET search_path = pg_catalog, rss`, `SET rss.writer_ctx = 'controlled'`. It follows D-1 to D-9: D-1 barrier (R1); D-2 non-locking key read (R2), slot `FOR UPDATE`, attempt `FOR UPDATE` and re-read, relationship revalidation; D-3 fence (R3); D-4 null-safe terminal replay for SUCCEEDED, FAILED and ABORTED (R4, otherwise R5), before D-5 and D-6; D-5 the five F4 edges (R6); D-6 reason rules per DL-047/DL-052 inside the function (R7); D-7 `CREATED→RUNNING` in `CONFLICT_HOLD` (R8), reached after D-6; D-8 defensive current-fence check (R3); D-9 one transition insert, `is_current := false` for closing edges (R9). No COMMIT, no dynamic SQL, no advisory lock. No grants, roles, tables, types, triggers, indexes, reference table or storage CHECK.
- `sql/test_rss_transition_artifact_attempt.py`: 19 source-level tests, Python and pytest only (already present), no database driver.

## Changed file paths

```
A  sql/rss_transition_artifact_attempt.sql
A  sql/test_rss_transition_artifact_attempt.py
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R48-REPORT.md
```

No state document, `DECISION_LOG.md`, design file, earlier handoff or review is touched.

## Commit SHA

A report cannot contain the SHA of the commit that contains it. The SHA, its parent and the push result are given in the Owner message that accompanies this report. The report and both files are intended for one commit.

## Tests and their actual results

| Check | Result |
|---|---|
| `python3 -m pytest -q -p no:cacheprovider sql/test_rss_transition_artifact_attempt.py` (pytest 9.1.1, Python 3.13.18) | `19 passed` (the first run had one test failing because my count of `UPDATE` also matched the two `FOR UPDATE`; the test was corrected, the SQL was not changed; rerun passed) |
| Mutation sanity run in a scratch copy, five single-line mutations of the SQL (add `SUCCEEDED` to an edge; replace the null-safe reason compare with `=`; add `COMMIT`; remove the slot `FOR UPDATE`; narrow the replay states) | each mutation made at least one test fail (1, 2, 1, 1 and 2 failures); the committed SQL was not mutated |
| Offline SQL/PLpgSQL parser | NOT RUN: `pglast`, `sqlparse` and `sqlglot` are not installed, and nothing was installed (task restriction) |
| Privacy grep (the standard forbidden-literal list of the repository procedure; the pattern is not reproduced here so that this file stays clean) on the two sql files | no match (exit 1) before this report was written; the same grep on this report file was run after writing it and its first run matched this very row, which is why the pattern is now omitted; the final scan, the staged diff, the pre-commit hook and the push results are given in the Owner message |

What the tests check: they read the SQL text (comments stripped) and the R47-C2 design text, and check signature equality with the design, the function attributes, the exact nine result tokens in source order, six-field `op_result` rows, the D-1..D-9 order, lock order and count (two `FOR UPDATE`, slot first), null-safe comparisons, replay before edge and reason checks, the five edges and no `SUCCEEDED` edge, the reason rules, R8 after R7, one INSERT and one UPDATE, and absence of transaction control, dynamic SQL, grants and DDL.

What they do not check: PL/pgSQL syntax, name and type resolution, domain-literal coercion (for example `p_reason IS NOT DISTINCT FROM 'EXECUTION_FAILED'` against `rss.reason_code`), behavior of any branch, behavior of the `guard_transition_chain` or `guard_projection` triggers, the deferred `check_attempt_current_flag`, actual locking, grants, or the matrix rows 1–20, 11a, 11b, 15a, 18a. These are all **NOT VERIFIED**. A source-text match is not a behavioral proof, and parsing the outer `CREATE FUNCTION` would not validate the body anyway.

## Evidence

- Blob hashes (`git hash-object`) at report time: SQL `2871feffccf6280d11dfaaa935e536977d56e62b` (147 lines); test `02518470239f2118b9b81a52f16b755a4e7ad146` (270 lines).
- Design authority read: `reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md`, blob `e97b952c315ebde26c43cba6b4a4babfff537ee8` (matches the task).
- Database, `psql`, Lab, runtime, guarded data, Production: NOT RUN / not accessed.

## Discovered defects

- None in the design that blocks this task. Observations for the reviewer:
  1. The design does not say what `op_result` fields besides `result_code` F4 populates (see Interpretation notes).
  2. D-2 does not name the "attempt has no transition history" case; it is handled as an integrity fault.
  3. The function holds the attempt row lock across the replay and rejection paths too; the contract accepts this (all writers run in T2), but a reviewer may confirm it is intended for read-only outcomes.

## Outstanding risks

- The function was never parsed or run. Every runtime property, including column-name and type correctness against the not-yet-created DDL, is NOT VERIFIED.
- The DDL, `rss.op_result`, `rss.barrier_open()`, the triggers and the grants are prerequisites that do not exist in the repository as SQL; nothing here validates them.
- `UPDATE … SET is_current = false` relies on `rss.guard_projection()` accepting a true→false change under `rss.writer_ctx = 'controlled'`; this interaction is NOT VERIFIED.
- The source-level tests could pass on semantically wrong SQL that keeps the checked text patterns.

## Recommended next step

Review the SQL against the D-1..D-9 text and the `op_result` choice. Then, with an Owner decision and a separate task, run the function in a disposable, authorized PostgreSQL environment against the matrix rows; until then it stays NOT PARSED and NOT EXECUTED.
