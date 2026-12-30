# V3-RESEARCH-ARCH-001-R59-C2 — F5 active-hold precedence and DL-066/DL-067 implementation

**Task ID:** V3-RESEARCH-ARCH-001-R59-C2
**Date issued:** 2026-12-30
**Issued by:** ChatGPT (within Owner-approved scope)
**Priority:** P0

## Objective

Implement the Owner-accepted F5 behavior in DL-066 and DL-067: argument-only invalidity uses SQLSTATE 22023, while an already-active and internally consistent CONFLICT_HOLD takes precedence over validation of new incident-only arguments. Preserve optional attempt validation/closure in both paths. Verify the corrected function with offline tests and against the existing persistent V3-only PostgreSQL Lab database using synthetic data.

## Context

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Execution-start HEAD for this task: `be2d496d9214f954cf38b9dd15794937754dbf46`. This is the parent of this Channel A task commit.
- Prior R59 F5 source: `sql/rss_open_conflict.sql`, blob `91b5a4f3ec0cd9536b3eb296f7d7136cfe05d5f7`.
- Prior offline tests: `sql/test_rss_open_conflict.py` and `sql/test_rss_open_conflict_c1.py`.
- Prior Lab harness/helpers: `sql/r59_f5_pg_lab_harness.py`, `sql/r59_f5_fixture_helpers.sql`; existing R59 Lab evidence is under `evidence/R59/`.
- R59 prior Lab report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R59-REPORT.md`; it reports 68/68 checks on PostgreSQL 18.7 and the existing persistent V3-only database. Preserve the earlier evidence and all synthetic rows.
- DL-064: bounded common writer error taxonomy. DL-065: missing slot, missing attempt and foreign-slot attempt are class-23 integrity violations. Both are Owner-accepted.
- **DL-066 (OWNER-ACCEPTED):** SQLSTATE 22023 is limited to malformed/unsupported caller values or parameter combinations whose invalidity follows from invocation arguments alone, without depending on persisted database state. Each case must be named by the writer contract.
- **DL-067 (OWNER-ACCEPTED):** for F5, a valid existing CONFLICT_HOLD takes precedence over validation of new incident-only arguments (`p_reason`, generation IDs and `p_private_evidence_ref`). The existing incident is reused and no new incident/event is written. Optional attempt closure remains validated and performed in both the active-hold and first-hold paths.
- Exact append-only contract clarification: `reviews/V3-RESEARCH-ARCH-001-R59-C2-DL066-DL067-F5-ARGUMENT-AND-ACTIVE-HOLD-CLARIFICATION.md`.
- Common taxonomy proposal/review and DL-065 incorporation remain preserved. Do not edit or overwrite them.

## Scope

1. Correct only F5 `rss.open_conflict` in `sql/rss_open_conflict.sql` to implement the exact ordering in DL-067 and the linked contract clarification.
2. Update the existing F5 offline source-level tests and add narrowly scoped tests if needed. Keep the tests honest about being static checks; they do not prove PL/pgSQL runtime behavior.
3. Update the existing R59 Lab harness and fixture helpers only as needed to exercise the new active-hold behavior. Keep the harness test-only and use synthetic data.
4. Execute the offline test suites relevant to F5 and F4.
5. Run the updated F5 harness against the **same existing persistent V3-only PostgreSQL 18.7 Lab cluster/database** used by R58/R58-R1/R59. Capture fresh, run-specific evidence and catalog checks.
6. Publish new evidence only under `evidence/R59-C2/` and a new Channel B report `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R59-C2-REPORT.md`.
7. Do not change `DECISION_LOG.md`; DL-066 and DL-067 are already recorded and Owner-accepted. Do not update `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ChatGPT will independently review and synchronize state.

## Required F5 behavior

Implement the following exact order:

1. `rss.barrier_open()` is the first statement. If open, return `REJECTED_RESTORE_BARRIER` before any argument validation, row lock or write.
2. Lock the slot row. Missing slot raises `integrity_constraint_violation` (SQLSTATE 23000), per DL-065.
3. While holding the slot lock, inspect the latest slot event. If the slot projection is `CONFLICT_HOLD`, its latest event must be `CONFLICT_HOLD_ENTERED`; otherwise raise `integrity_constraint_violation` (SQLSTATE 23000). Capture the existing incident ID.
4. If a valid hold is already active:
   - Skip validation and lookup of `p_reason`, `p_observed_generation_id`, `p_reference_generation_id` and `p_private_evidence_ref`.
   - Do not insert an incident, append a slot event, or update the slot projection.
   - Reuse the existing incident ID.
5. If no hold is active:
   - Validate the incident-only arguments under DL-066 before taking the optional attempt lock.
   - The three existing argument-only cases remain SQLSTATE 22023: unsupported reason; IDENTITY_CONFLICT with either generation ID non-NULL; CONTENT_DIGEST_MISMATCH with either generation ID NULL.
   - Do not invent additional argument rules or result codes.
6. In **both** branches, if `p_close_artifact_attempt_id` is non-NULL:
   - Lock the attempt after the slot lock.
   - Require that it exists and belongs to the locked slot; missing or foreign attempt raises SQLSTATE 23000 under DL-065.
   - Require transition history; missing history raises SQLSTATE 23000.
   - If latest state is CREATED or RUNNING, append ABORTED with reason CONFLICT_HOLD_OPENED and set `is_current=false`.
   - Leave terminal attempts unchanged.
7. If no hold was active, create the incident, append CONFLICT_HOLD_ENTERED and update the slot projection after argument and optional-attempt validation. If a hold was active, do not create a new incident/event/projection update.
8. Return CONFLICT_HOLD with the existing or newly created incident ID. Preserve the existing result shape unless the contract explicitly requires otherwise; no new result code.

The global lock order remains slot → attempt. F5 must not read or mutate generation rows. P0 remains first; no second barrier check is added.

## Restrictions

- Do not modify the pinned baseline, accepted earlier clarifications, DL-064/DL-065 records, F4 source/tests, schema DDL, table/type/index/trigger definitions, roles or global privileges.
- Do not add a new result code, table, column, index, trigger, role, grant, registry, persistence mechanism or writer.
- Do not change F1–F4 or F6–F8, or their contracts/callers.
- Do not clean up or delete any prior synthetic Lab rows or evidence. Preserve failed attempts and all prior R59 evidence.
- Reuse the existing persistent V3-only Lab cluster/database. Do not create another cluster, database, PGDATA, service or scratch persistent store. Do not access or modify the host's unrelated PostgreSQL service.
- No sudo/root. If any step unexpectedly requires sudo, stop and report the exact command and intended effect; do not seek a workaround.
- No V2 access, guarded/raw/market data, Production code/configuration, rollout or deployment.
- Keep all new public-repository evidence sanitized: no internal addresses, host/account names, private filesystem paths, credentials or secrets.
- Do not claim tests, SQLSTATEs, catalog states or Lab results that were not actually observed.
- Review the complete staged diff of every changed/new file before each commit. Do not truncate or substitute hashes for a required full diff review.

## Expected deliverables

1. Updated `sql/rss_open_conflict.sql`.
2. Updated F5 offline test file(s), plus any narrowly necessary new test file(s).
3. Updated `sql/r59_f5_pg_lab_harness.py` and fixture helper only if required.
4. New run-bound evidence under `evidence/R59-C2/`, including:
   - source hashes used for the run;
   - UTC start/end, exact command, exit status, stdout/stderr/JSON hashes;
   - per-check results and actual SQLSTATEs for the negative cases;
   - pre/post row-count or snapshot deltas showing active-hold retries add no incident/event and eligible attempt closure still occurs;
   - read-only catalog verification for owner, SECURITY DEFINER, function configuration, and EXECUTE ACL (PUBLIC no EXECUTE, rss_writer EXECUTE);
   - confirmation that the same cluster was stopped and retained, with no cleanup of synthetic rows.
5. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R59-C2-REPORT.md`, using the report template and including all commits, paths, tests, evidence, deviations and risks.

## Acceptance criteria

- P0 barrier remains the first statement and is observed to win over malformed incident-only arguments.
- The slot is locked before the active-hold decision; the active-hold/event consistency check is performed under the slot lock.
- With a valid active hold, unsupported reason and invalid generation-ID combinations are ignored, no generation lookup occurs, the existing incident is returned, and no new incident/event/projection write occurs.
- With no active hold, the same malformed argument cases raise SQLSTATE 22023 and commit no changes.
- In both paths, optional attempt validation remains active: missing/foreign attempt and missing transition history raise SQLSTATE 23000; CREATED/RUNNING attempts are closed; terminal attempts are unchanged.
- An inconsistent active-hold projection/event raises SQLSTATE 23000 and does not create or alter data.
- Same-slot concurrency remains serialized: exactly one incident and one ENTERED event for the first hold; repeated active-hold calls reuse the incident. Attempt closure remains safe under concurrency.
- F4 SQL body and its behavior remain unchanged; F4 offline tests continue to pass.
- All relevant offline tests pass; the Lab harness passes all checks on the same persistent cluster/database with fresh run-bound evidence.
- Function owner/security/configuration/ACL remain correct; no PUBLIC EXECUTE.
- All prior evidence and synthetic rows remain preserved. No prohibited system/resource is accessed.

## Required verification

1. Run:
   - `python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict.py sql/test_rss_open_conflict_c1.py sql/test_rss_transition_artifact_attempt.py`
   - Any new focused F5 offline tests, if added.
2. Run the updated R59 F5 Lab harness against the existing persistent database only. Capture actual SQLSTATE values, not just error-message substrings. Ensure the evidence proves a fresh invocation, not copied/replayed output.
3. Re-run read-only F5/F4 catalog checks and verify F4 source/body unchanged.
4. Stop only the same V3 Lab cluster that this task started; confirm its postmaster is gone and the PGDATA remains. Do not stop or contact another PostgreSQL service.
5. Report the full staged-diff review and all actual outcomes. If any acceptance criterion fails, preserve the failure evidence and report PARTIAL or BLOCKED rather than hiding or cleaning it up.
