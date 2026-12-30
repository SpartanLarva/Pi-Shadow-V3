# V3-RESEARCH-ARCH-001-R63 — Implement and integrate F1 reserve_artifact_attempt

**Task ID:** V3-RESEARCH-ARCH-001-R63
**Date issued:** 2026-12-30
**Issued by:** ChatGPT (architectural integrator, within Owner-approved DL-063 scope)
**Priority:** P0

## Objective

Implement the initial-profile F1 PostgreSQL writer `rss.reserve_artifact_attempt`, add focused offline tests, and integrate and behavior-test the function on the existing persistent V3-only PostgreSQL 18.7 Lab cluster/database using synthetic data. This is the first core publication-lifecycle step after the already integrated F4/F5/F6 support writers; it must not expand the accepted architecture or invent contract semantics.

## Context

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Execution base: this task branch was created from the current R62 task branch; the branch comparison at issuance showed the new branch identical to `task/V3-RESEARCH-ARCH-001-R62-f6-postgresql-lab-verification` at commit `93d1fb7ecaaeeb68f7f0856ccb2f5547fc8cc26e`.
- R62 F6 integration is independently reviewed **PASS WITH LIMITATIONS**. F6 is installed in Lab only. Preserve the known R62 case-9 contradictory synthetic history; do not use that fixture slot as clean and do not delete or repair it.
- F1 source and its test file were verified absent at the execution base: `sql/rss_reserve_artifact_attempt.sql` and `sql/test_rss_reserve_artifact_attempt.py`.
- Existing integrated dependencies include F4 `rss.transition_artifact_attempt`, F5 `rss.open_conflict` and F6 `rss.release_conflict_hold`. At the R62 base, the F5 source blob is `e9504348b5602dccd86d15c4b954a7a1c3a7fbba`; F6 source blob is `a1b8447d3af65cd144fc22b50e033841464232f4`. Do not modify these or the F4 source.
- The corrected accepted schema is already installed on the existing Lab database. The F1 task must use that schema; it is not a DDL task.
- Relevant accepted authority:
  - DL-032 / DL-033: separate Research State Store and PostgreSQL direction.
  - DL-034: R18 logical artifact identity, parent lineage, compatibility and reuse contract.
  - DL-036: R20 physical publication, idempotency, verification, restore and conflict-resolution rules.
  - DL-040: distinct research-execution and artifact-production attempt identities and their accepted relationship.
  - DL-044: no replacement/supersession, same-key/different-digest conflict hold, and no automatic lease takeover/reassignment in the initial profile.
  - DL-053: exact `rss.writer_ctx` bootstrap prerequisite; already applied on the existing cluster.
  - DL-063: staged non-production implementation/integration where the Owner-approved contract is sufficiently specified; for F1–F8, `rss.barrier_open()` is the first function-entry check before any row lock, with no second under-lock check.
  - DL-064 and DL-066: bounded SQLSTATE taxonomy; 22023 only for a named invocation-only invalid-argument case; class-23 for applicable persisted-entity integrity violations; no catch-all conversion.
  - DL-065, DL-067 and DL-068 govern F5 behavior when F1 invokes it for `IDENTITY_CONFLICT`.
- The R50-C1 document blob `1f02e3888dd561fd379340296e2847f59d50dd1d`, §7.5, contains the detailed F1 pseudocode and signature. Important authority qualification: DL-058 approves that document as the F4 specification only. Do not represent §7.5 as independently Owner-approved merely because it is in that document. Before coding, trace each F1 behavior to the accepted decisions/contracts above (including R18/R20 where applicable). If a material behavior in §7.5 cannot be supported by an Owner-accepted source, stop only that behavior and report the exact gap; do not infer a new rule or create a new contract document in this task.
- R62 review/state synchronization is complete. NEXT_ACTIONS item 129 is DONE WITH DEVIATIONS — INDEPENDENT REVIEW PASS WITH LIMITATIONS.

## Scope

1. Verify the actual task-branch HEAD and the actual Lab target before any write. Record the execution-start HEAD and compare the task delta from that exact base.
2. Produce a concise F1 contract-traceability check in the Channel B report. Cover every numbered F1 step and the output fields needed by its `rss.op_result` result. Distinguish accepted authority from the R50-C1 implementation reference. Do not turn this into a general architecture audit.
3. If the F1 behavior is fully supported, implement only `rss.reserve_artifact_attempt` using the existing schema and accepted contract:
   - exact signature in R50-C1 §7.5;
   - P0 `rss.barrier_open()` as the first function-body check, before any validation or row lock; no second barrier check;
   - the stated digest, kind-contract, requester/SPEC and parent checks;
   - slot insertion/parent persistence, slot locking and exact identity comparison;
   - existing F5 `IDENTITY_CONFLICT` call path;
   - conflict-hold refusal, idempotency replay/mismatch, finalized-generation reuse, active-attempt attachment and new-attempt reservation;
   - initial-profile exclusion of F1R/replacement and no automatic takeover;
   - SECURITY DEFINER ownership by `rss_owner`, pinned `search_path = pg_catalog, rss`, and `SET rss.writer_ctx = 'controlled'`.
4. Add a new focused offline test file. Preserve all existing tests. Establish the exact baseline command/results before source changes and repeat the same suite after the change, adding the new F1 test file.
5. Add a standalone Lab harness for F1. Install only the F1 function as `rss_owner` on the existing persistent V3-only PostgreSQL 18.7 cluster/database. Apply only the F1-specific function ACL required by the accepted contract: revoke PUBLIC EXECUTE and grant EXECUTE to `rss_writer`. Do not change global/default ACLs or any other role/grant.
6. Exercise all safely constructible F1 contract branches with synthetic data, including no-write assertions, idempotency, parent validation, finalized reuse, active-attempt attachment, identity-conflict/F5 integration, active-hold refusal, and relevant two-session slot-lock serialization. Exercise the P0 barrier path using an existing safe/authorized mechanism if possible; do not bypass guards. If a case cannot be constructed without changing schema, bypassing a trigger/constraint, or inventing semantics, mark it NOT EXERCISED and explain why.
7. Capture direct process stdout, stderr, results JSON, UTC start/end, exit status and SHA-256 values. Publish only safe/sanitized evidence; label any transcription accurately and never call a manual transcription raw/verbatim output.
8. Return a complete Channel B report with changed paths, commits, exact test results, Lab evidence, deviations, defects and residual risks.

## Restrictions

- Only F1 is in scope. Do not implement F2, F3, F7, F8, F1R, F3R, F9, research-lifecycle writers or any other function.
- Do not modify the schema/DDL, tables, types, columns, indexes, constraints, triggers, helper functions, F4/F5/F6 sources, their tests, or existing R56/R59/R62 harnesses. Do not add a role or change role membership.
- Do not change `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ChatGPT will independently review and synchronize state.
- Use only the existing persistent V3-only PostgreSQL 18.7 Lab cluster and existing database `pi_shadow_v3_f4_lab`, socket-only. No new cluster, database or PGDATA.
- Preserve all existing data and evidence. No DELETE, TRUNCATE, cleanup, fixture repair, reset, database recreation or history rewrite. Use fresh unique synthetic artifact keys and idempotency keys; do not reuse the R62 case-9 contradictory fixture slot or assume old fixture rows are clean.
- No sudo/root, privileged workaround, package installation, system/service/host configuration, systemd registration or TCP listener. If any privileged action is unexpectedly required, stop before executing it and report the exact command and intended effect for the Owner.
- No V2 access or changes; no guarded/raw/market data, credentials or private data; no rollout, deployment or Production activity.
- Keep existing triggers and constraints enabled. Do not use `session_replication_role`, disable triggers, bypass constraints or directly mutate historical rows to force a test through.
- Do not add generic `WHEN OTHERS`, swallow/relabel SQL errors, or invent SQLSTATE/result codes. Under DL-066, do not introduce a 22023 case unless the applicable F1 contract explicitly names that invocation-only invalid case.
- Do not infer unresolved semantics. If a material contract gap is found, stop the affected behavior and report the exact text, conflicting/absent authority and smallest required decision. Continue only independent behavior that remains fully specified and safe.
- Do not publish private host paths, host/account names, internal addresses or secrets.

## Expected deliverables

- `sql/rss_reserve_artifact_attempt.sql` — F1 source only.
- `sql/test_rss_reserve_artifact_attempt.py` — new focused offline tests.
- `sql/r63_f1_pg_lab_harness.py` — standalone harness; no cluster lifecycle management.
- `evidence/R63-F1/R63-F1_run_record.txt` — sanitized run record, timestamps, statuses and hashes.
- `evidence/R63-F1/R63-F1_harness_stdout_transcription.txt` and any other safe, necessary sanitized evidence.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R63-REPORT.md` — complete Channel B report.
- No other paths unless ChatGPT issues a new task.

## Acceptance criteria

1. Every implemented F1 behavior is traceable to an Owner-accepted contract/decision; no R50-C1 F4-only approval is misrepresented as F1 approval.
2. The function implements only the initial-profile F1 behavior and preserves all accepted invariants, especially DL-044, DL-053, DL-063 and the DL-064/DL-066 error boundary.
3. The complete executable function is created as `rss_owner`, SECURITY DEFINER, with the exact pinned function configuration.
4. Only `rss_writer` receives EXECUTE on F1; PUBLIC and unrelated roles do not. No direct table DML privilege is added.
5. All specified and safely constructible F1 cases produce the contract-defined results/SQLSTATEs and expected database deltas; no-write paths are proven by before/after snapshots.
6. Relevant concurrency tests observe actual lock waiting/serialization, not just elapsed-time assumptions.
7. Existing F4/F5/F6 source blobs and schema/catalog objects outside the F1 function and its exact ACL remain unchanged.
8. Existing offline suites pass at baseline and after the change; the new F1 tests pass; mutation checks detect representative ordering, idempotency, lock, ACL and write-path regressions.
9. Lab run-bound evidence is captured and accurately labelled; no existing data is deleted or repaired; the same cluster is stopped at task end with no TCP listener.
10. The full task delta is reviewed before each commit and the report accurately states all NOT VERIFIED / NOT EXERCISED limitations.

## Required verification

- Read the complete current F1 contract section and the exact accepted source sections/decisions cited above; inspect only the actual schema tables, constraints, triggers, indexes and F5 caller interface needed by F1.
- Before changes, run the existing F4/F5/F5-C1/F6 offline test suite with the same command that will be used after the change; record exact command, counts and exit status.
- After changes, run that same suite plus the new F1 tests. Run focused mutation checks on copies of the F1 source and show which tests fail for each mutation.
- Parse and create the exact F1 function on the existing Lab database as `rss_owner`; verify function owner, SECURITY DEFINER, `search_path`, `rss.writer_ctx`, and the F1-only EXECUTE ACL with read-only catalog queries.
- Run the F1 behavioral matrix on synthetic data, with exact result fields/SQLSTATEs and before/after no-write snapshots. Include two-session lock serialization where the contract requires it.
- Capture raw outputs directly on Lab with UTC timestamps, process exit statuses and SHA-256. Sanitize repository evidence without mislabelling transcriptions.
- Stop only the same V3 Lab cluster used by this task; verify its postmaster is gone, no pid file remains and no TCP listener exists. Preserve PGDATA and all existing/synthetic data.
- Report any step not run, any failure, any deviation, and any contract gap without claiming completion beyond the evidence.
