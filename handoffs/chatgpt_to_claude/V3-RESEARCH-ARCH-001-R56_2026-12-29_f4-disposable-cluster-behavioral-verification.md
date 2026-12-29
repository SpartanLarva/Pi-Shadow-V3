# V3-RESEARCH-ARCH-001-R56 — F4 disposable-cluster behavioral verification

**Task ID:** V3-RESEARCH-ARCH-001-R56
**Date issued:** 2026-12-29
**Issued by:** ChatGPT (within the Owner's explicit authorization in the 2026-12-29 conversation to continue with the proposed R56 verification in the stated bounded scope)
**Priority:** P0

## Objective

Verify the current R57 F4 function on one new, isolated, disposable PostgreSQL 18.7 cluster against the Owner-approved R50-C1 F4 contract as governed by DL-059 and clarified by DL-060. Exercise the complete R1–R9 behavior matrix and the relevant role, locking, trigger and deferred-constraint interactions, retaining reproducible evidence.

## Context

- Current SQL under test: `sql/rss_transition_artifact_attempt.sql`, blob `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c`, from R57 task commit `19dba9e31e2e059f1770b8113abeb4d28dbe0206`. The current function includes the D-2(c) `is_current` re-read under the existing slot lock. Do not substitute the older R48/R49 SQL.
- Current offline source test: `sql/test_rss_transition_artifact_attempt.py`, blob `547b5d9d5a60b6e41da056b916ff20c8f2ce03a2`.
- Normative F4 specification: R50-C1, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`, approved by DL-058.
- Restore-barrier policy: DL-059; accepted successor clarification for R50-C1 §§6.6 and 8.1: `reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md`, blob `aa18e0b0ead23dc5264064fef6c0684be90bf619`, accepted by DL-060.
- R57 report commit: `36bd623a3afd68b99f0b59c8c578348b756f2335`. R57 independent review: `8600a6d334eb2ecfa3732c6e82f4743ec713647b`, PASS WITH LIMITATIONS.
- R54 reference alignment and R55 contract/source reconciliation are complete with their recorded limitations. R53 §7.2 identifies R56 as the next behavioral-verification step and requires fixture completeness review, exact environment definition, pre/post measurements and cleanup evidence.
- R49 is prior reported evidence only: its fixture was derived from the predecessor R47-C2 text, omitted `artifact_slot_event` and `check_slot_state`, and does not establish full-schema or F1–F3/F5 integration. Its source files and evidence are historical and must not be overwritten or described as current-schema proof.

## Scope

1. Before creating the cluster, perform and record a bounded fixture-completeness/traceability review against R50-C1 F4 §§6.2, 7.1, 7.3, 7.4, 7.4a, 7.9, 7.9a, 8 T2, 9.1–9.2, 9.2a and 10, together with DL-053, DL-059 and DL-060.
2. Review the existing R49 fixture and harness as candidate reusable test assets. Do not edit or overwrite any R49 file. Reuse unchanged only where the mapping is exact; otherwise create clearly named R56 successor fixture/harness files. Add no schema object or behavior merely for convenience. If a required F4 dependency is missing, a contract mapping is ambiguous, or the fixture cannot be shown complete for the bounded F4 test, STOP before cluster creation and report the exact gap.
3. On a successful preflight, create and use exactly one new disposable PostgreSQL 18.7 cluster, isolated from every existing cluster/service. Use a private Unix socket, disable TCP listening, and use synthetic/test-only data. Apply the DL-053 bootstrap sequence exactly: create NOLOGIN `rss_owner`; as bootstrap superuser execute `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;`; then create the F4 function as `rss_owner`. Preserve the existing SECURITY DEFINER ownership and caller privilege boundaries.
4. Execute the exact R57 SQL blob identified above and verify function creation, ownership, SECURITY DEFINER attributes, pinned `search_path`, function-local `rss.writer_ctx`, and the intended EXECUTE/table-privilege boundary.
5. Exercise every approved R1–R9 matrix case, including the special rows 11a, 11b, 15a and 18a. For every case capture the returned `result_code`, pre/post logical snapshot, transition-history row count and exact delta, transition sequence/from/to/reason, `is_current`, slot state and fence. R1–R8 must produce zero logical writes; each R9 must produce exactly one expected history append and the expected projection change (if closing). Replay must not append a second event.
6. Exercise the relevant trigger and deferred-constraint paths, including valid and invalid transition-chain writes, projection guard behavior, append-only history guards, and deferred current-flag consistency. Assert the exact expected failure classification where the contract requires it.
7. Exercise separate-session lock ordering and the existing concurrency scenarios needed to demonstrate post-lock state re-reading, duplicate-start serialization, terminal replay serialization, and absence of deadlock in the supported F4 order. Record actual wait evidence. Do not expand to SERIALIZABLE, crash testing, performance testing or other writers.
8. Test the F4 D-1 start-of-call restore-barrier behavior consistent with DL-059: R1 takes precedence even for an unknown attempt ID when the barrier is already open. Do not add a second check under the slot lock. Do not claim that the database check drains or serializes already-started writers. The procedural stop-admission/drain/open/keep-stopped/re-enable mechanism remains NOT SELECTED / NOT VERIFIED and is not to be implemented or represented as tested.
9. Retain exact commands, PostgreSQL version output, untruncated stdout/stderr, structured harness results, fixture/source hashes, and cleanup evidence. Keep evidence synthetic and safe for this public repository.

## Restrictions

- Exactly one newly created disposable PostgreSQL 18.7 cluster. No existing database or service may be connected to, inspected for test use, modified or reused.
- No real registry, guarded data, market data, credentials, production configuration or Production access/action.
- No `sudo`, root, package installation, service configuration, network listener or host-wide change. If any step unexpectedly requires privilege escalation, STOP and give the exact command and intended effect to the Owner; do not execute it or work around it.
- Do not modify the R57 F4 SQL source or its existing offline test. Do not modify R49 fixture/harness files, R50-C1, accepted clarification, DECISION_LOG.md, or any production code/configuration.
- No F1–F3/F5 implementation or integration claims. This is bounded F4 behavioral verification using a test fixture, not complete-schema integration and not Production readiness.
- Do not infer or decide additional `op_result` API semantics beyond the contractually fixed `result_code`; record other returned fields as observed implementation behavior only.
- No restore procedure implementation or enforcement mechanism selection.
- Do not publish raw environment details, internal addresses, host/account names, private paths, secrets or authentication material.
- Do not push to `main` or `development/v3-build`; use only this task branch and the existing Channel B report convention. Preserve all prior evidence.

## Expected deliverables

1. New R56-specific fixture/harness files only if the preflight shows that reuse of the R49 assets is insufficient; otherwise a concise fixture traceability record in the R56 report is enough. Never overwrite R49 files.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-REPORT.md` based on the repository report template, including the fixture review, exact environment, commands, full results, evidence hashes, cleanup, deviations and limitations.
3. Any raw structured synthetic test output needed to substantiate the report, stored under a clearly named R56 evidence path with no private environment details.

## Acceptance criteria

- The fixture-completeness review is completed and explicitly passes before any cluster is created; all included objects are mapped to current approved contract clauses and all exclusions are stated.
- The cluster is demonstrably new, disposable, isolated and PostgreSQL 18.7; no existing service/database was accessed.
- The exact R57 SQL blob is the function source installed in the cluster.
- All R1–R9 matrix cases and special rows pass with exact logical mutation/history-delta assertions.
- Relevant ownership/privilege, trigger/deferred-constraint and concurrency checks pass.
- D-1/R1 behavior matches DL-059; no claim is made that database checking enforces the procedural writer drain.
- Actual commands, untruncated output, structured results and cleanup evidence are retained and internally consistent.
- The complete staged diff is read without truncation before each commit; privacy checks are recorded accurately; no hook success is claimed unless its actual result is observed.
- No R49 evidence is overwritten; no scope restriction is breached.
- Claude provides a Channel B report. ChatGPT independently reviews the complete diff, report and evidence before marking R56 complete. A report alone is not completion.

## Required verification

- Preflight: confirm branch/start HEAD and exact source blobs; compare fixture objects and harness assertions to the current R50-C1/DL-059/DL-060 contract; stop on unresolved gaps.
- Environment: capture `postgres --version` and SQL `SELECT version()`; prove Unix-socket-only operation and TCP disabled; record fresh cluster initialization and unique temporary location without publishing private paths.
- Bootstrap: record role attributes, exact parameter grant, function owner/configuration and caller grants.
- Behavior: run the complete R1–R9 matrix including special rows; capture per-case pre/post snapshots and exact transition-history count deltas.
- Guards: run transition-chain, projection, append-only and deferred-current checks; record exact SQLSTATE/message where required.
- Concurrency: use separate sessions and retain evidence of lock waits, serialization outcomes and final state snapshots.
- Cleanup: stop the disposable cluster, remove only its own temporary files, verify the cluster process is stopped and the disposable workspace is removed; do not touch any other path or service.
- Report every test actually run and its actual result. If any preflight or execution criterion fails, stop at the narrowest safe point, preserve evidence and report PARTIAL or BLOCKED rather than weakening the criterion.
