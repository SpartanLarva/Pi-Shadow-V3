# V3-RESEARCH-ARCH-001-R57 — Align F4 D-2(c) source with the approved is_current re-read

**Task ID:** V3-RESEARCH-ARCH-001-R57  
**Date issued:** 2026-12-29  
**Issued by:** ChatGPT (within the Owner's explicit authorization in the 2026-12-29 conversation)  
**Priority:** P0  
**Execution branch:** task/V3-RESEARCH-ARCH-001-R57-d2c-is-current-reread  
**Task-issuance branch base:** 2d66db3ab819ffc701dd4ef5d7fb0bcbf782bc2a. Claude must verify and record the actual remote task-branch execution-start HEAD immediately before editing.

## Objective

Bring the R48 F4 SQL source into literal conformance with the Owner-approved R50-C1 §7.9a D-2(c) by re-reading `is_current` from the attempt row under the already-existing slot lock. Add a focused offline source-level assertion proving that the field is selected and assigned in D-2(c), without changing any F4 decision or runtime behavior.

## Context and authoritative evidence

- Owner-approved current F4 specification: `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`, approved under DL-058.
- Exact §7.9a D-2 analysis states that after locking the slot, the function must SELECT the attempt FOR UPDATE and re-read `artifact_key`, `fence_token`, `is_current` and the latest transition under the slot lock.
- Current R48 SQL at task issuance: `sql/rss_transition_artifact_attempt.sql`, blob `e23ac080133ea2aa3d36e22dfc4bf2c5a1167a21`.
- Current offline source-level tests at task issuance: `sql/test_rss_transition_artifact_attempt.py`, blob `fa24aab4405594386629ad897567bb2b1815d624`.
- R55 independent review records the missing `is_current` read as a literal source-to-contract conformance gap. It notes that the candidate deferred invariant may make the value behaviorally redundant, but the complete schema/integration is not verified. Do not silently treat the approved D-2(c) read as optional.
- Owner explicitly authorized this bounded source correction in the current conversation. This authorization is for the exact changes and checks below only.

## Scope

Modify exactly these two existing files:
1. `sql/rss_transition_artifact_attempt.sql`
2. `sql/test_rss_transition_artifact_attempt.py`

Required source correction:
- Add one declaration, `v_att_is_current boolean;`, to the existing F4 DECLARE block.
- Extend the existing D-2(c) SELECT list to read `a.is_current` and extend its INTO list to assign that value to `v_att_is_current`.
- Keep the same attempt table, primary-key predicate, existing `FOR UPDATE`, and position under the slot lock.
- The variable is a captured D-2(c) re-read only. Do not use it to add a branch, rejection, result code, mutation, authorization condition or other behavior.

Required offline test correction:
- Extend the existing `test_d2_lookup_then_slot_lock_then_attempt_lock_then_revalidation` test with a focused assertion that D-2(c) selects `a.is_current` and assigns it to the declared `v_att_is_current` while retaining `FOR UPDATE`.
- Keep the existing test structure and total test count; no new test framework or fixture is needed.

## Restrictions

- Do not edit the Owner-approved R50-C1 specification, DL-058, DL-059, DL-060, any report/review, or state documents.
- Do not change F4 signature, attributes, lock order, D-1 barrier precedence, D-2(a)/(b)/(d), transition-history lookup, D-3–D-9, R1–R9 tokens/order, reason allow-list, write behavior, exception behavior, ownership, grants or permissions.
- Do not add a predicate or otherwise consume `v_att_is_current`; the requested change is a re-read only.
- No SQL parse/execute, database connection, PostgreSQL cluster, Lab, runtime service, guarded data, market data, sudo/root, deployment or Production activity.
- Run only the existing offline Python source-level test command specified below. It must not be represented as SQL/runtime verification.
- No new schema, migration, abstraction, fixture, parser, process or additional file beyond the one Channel B report.
- Follow the public-repository hygiene rules in `PISHADOW_V3.md` §6 and `CLAUDE.md`: no private paths, host/account names, internal addresses, secrets or private data. Inspect the complete staged diff before committing. Do not claim a hook passed if it emits no observable result.
- Do not modify `main` or `development/v3-build`; do not open a PR or publish to either branch.

## Required verification

1. Immediately before editing, record the exact remote execution-start HEAD and verify the SQL and test blobs match the task-issuance identities above. If either source blob differs, stop and report the discrepancy; do not overwrite concurrent work.
2. Run the baseline command before editing:
   `python3 -m pytest -q -p no:cacheprovider sql/test_rss_transition_artifact_attempt.py`
   Record the exact result. The current suite is expected to contain 19 tests; do not assume success.
3. Make the smallest source/test edits described above.
4. Run the same command after editing and record the exact result. The same 19 tests should remain; the new assertion belongs inside the existing D-2 test.
5. Inspect the complete diff. Demonstrate that the SQL executable changes are limited to the new DECLARE variable and the D-2(c) SELECT/INTO field addition, and the Python change is limited to the focused D-2(c) assertion.
6. Verify that no other path changed. Record before/after blob IDs for both files and a precise diff summary.
7. Run the applicable public-repository/privacy check on all changed files and record the actual command, result and exit status. Inspect the full staged diff before each commit. Report unobservable hook output honestly.
8. Do not run SQL, PostgreSQL, Lab, DB, runtime, sudo or Production checks.

## Expected deliverables

- One code commit on the dedicated task branch, modifying only the two scoped files.
- One append-only Channel B report at `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R57-REPORT.md`, based on `handoffs/templates/REPORT_TEMPLATE.md`.
- Push the dedicated task branch so ChatGPT can independently review it.
- Do not update `CURRENT_STATE.md`, `NEXT_ACTIONS.md` or `DECISION_LOG.md`; ChatGPT owns independent review and state synchronization.

## Acceptance criteria

1. D-2(c) SELECT FOR UPDATE reads `artifact_key`, `fence_token` and `is_current` into their corresponding variables under the existing slot lock.
2. `v_att_is_current` is not used to alter behavior.
3. The offline source-level test asserts the D-2(c) read and assignment, and the suite passes both before and after the edit with actual outputs recorded.
4. The F4 signature, attributes, D-1–D-9 order, lock order, all R1–R9 behavior and all other executable logic remain unchanged.
5. The task delta from the recorded execution-start HEAD contains exactly the two scoped modified files and no other source/documentation changes from Claude; the Channel B report is the only additional path.
6. The complete diff, privacy check, commits, blob identities and limitations are accurately recorded.
7. No SQL parse/execute, PostgreSQL, DB, Lab, runtime, sudo, deployment or Production activity occurs.

## Authorization boundary

This task is authorized by the Owner for the narrow D-2(c) `is_current` re-read correction and its offline source-level test. It is not authorization for broader F4 implementation, full-schema integration, SQL parsing/execution, database/Lab/runtime access, other writer changes, deployment or Production. The DL-058-pinned specification and DL-059/DL-060 decisions remain unchanged.
