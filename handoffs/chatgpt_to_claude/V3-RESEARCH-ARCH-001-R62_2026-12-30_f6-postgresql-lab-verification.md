# V3-RESEARCH-ARCH-001-R62 — PostgreSQL Lab verification of F6

**Task ID:** V3-RESEARCH-ARCH-001-R62  
**Date issued:** 2026-12-30  
**Issued by:** ChatGPT (within the Owner's explicit authorization in the current conversation)  
**Priority:** P0  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R62-f6-postgresql-lab-verification`  
**Execution base:** review/state-synchronized R61 branch tip `1ad74806fd01a7066954bdd0390e175895be28f7`. Verify the actual remote task-branch HEAD immediately before execution; do not assume the issuance base is still the tip.

## 1. Objective

Install and verify the exact R61 F6 `rss.release_conflict_hold` implementation against the existing persistent V3-only PostgreSQL 18.7 Lab cluster/database. Exercise the accepted DL-069 behavior, SQLSTATE/result-field boundaries, no-write guarantees, catalog/ACL boundary and two-session serialization cases using synthetic data only.

This is a separate task and authorization from R61. The Owner explicitly authorized this bounded F6 Lab verification on 2026-12-30 (“да разрешавам”).

## 2. Governing contract and exact inputs

- DL-069: Owner-approved F6 clarification; exact proposal blob `6c9629560388026060eb483c7f1080778b215572`.
- DL-058-pinned R50-C1 contract: `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`.
- DL-053: cluster-level `SET rss.writer_ctx` prerequisite, already verified on this persistent Lab cluster by R51/R59 evidence. Do not repeat or alter the parameter ACL.
- DL-063, DL-064 and DL-066 govern staged integration, SQLSTATE classification and invocation-only validation.
- F6 source: `sql/rss_release_conflict_hold.sql`, blob `a1b8447d3af65cd144fc22b50e033841464232f4`.
- F6 offline tests: `sql/test_rss_release_conflict_hold.py`, blob `a8e90553ac477fbb414076d70b4f3384827fe235`.
- F5 dependency: `sql/rss_open_conflict.sql`, blob `e9504348b5602dccd86d15c4b954a7a1c3a7fbba`.
- Existing Lab fixture helpers: `sql/r59_f5_fixture_helpers.sql`, blob `a96ba91da927bda7ff033022d6e54379fd136dae`.
- Existing F5 Lab harness (reference only; do not modify): `sql/r59_f5_pg_lab_harness.py`, blob `df46c2bf2817e4f9f733b9097b6ddef0887cc216`.
- Existing R59-C2 run record: `evidence/R59-C2/R59-C2_run_record.txt`, blob `11d7e13db6ae0ebfc4ca5d76844a13db0ba37000`. It identifies the same persistent V3-only PostgreSQL 18.7 cluster/database, socket-only, stopped with PGDATA retained; synthetic rows were preserved. R59 run 2 was 99/99 and is prior evidence, not R62 evidence.

Read these exact inputs before execution. Do not silently substitute another branch's F6 source or a different contract.

## 3. Owner-authorized scope

### Included

1. Inspect and identify the existing persistent V3-only PostgreSQL 18.7 Lab cluster/database already used by R58/R58-R1/R59/R59-C2. Confirm identity from the established host-side runner/environment and read-only database facts before any write.
2. Start and stop only that existing cluster using the established non-privileged procedure, if it is stopped and the operation succeeds without sudo/root or host/service configuration.
3. Before installation, capture read-only baseline facts: server version, database identity, socket-only/no-TCP status, relevant schema/function/role/ACL catalog facts, existing F4/F5 function definitions or stable digests, relevant table row counts and the existing synthetic fixture-helper availability.
4. Parse and install the exact R61 F6 function as `rss_owner` if and only if the exact signature is absent. If the signature already exists and its body/configuration is byte-for-byte or semantically identical to the pinned R61 source, do not replace it. If an existing same-signature function differs, stop and report; do not overwrite it.
5. Apply only the exact existing contract ACL for F6: `rss_conflict_operator` is the intended caller; PUBLIC and unrelated roles must not gain EXECUTE. Inspect current ACL/default-privilege behavior first. If a per-function ACL correction is required, limit it to the exact F6 signature and the already accepted §9.2 contract (revoke PUBLIC EXECUTE for this function only, grant EXECUTE to `rss_conflict_operator`); do not change any other role, function, table or default privileges. No role membership changes.
6. Reuse existing `r59t` / `r56t` synthetic fixture helpers where possible. Add a new standalone F6 harness under `sql/`; do not modify the R59 harness or existing helper/schema files.
7. Run F6 behavior and concurrency tests as detailed below, with exact SQLSTATE capture, structured result-field checks, per-slot snapshots, and no-write assertions.
8. Capture read-only post-run catalog/ACL checks, F4/F5 definition digests, table row counts and listener/cluster-stop evidence. Preserve all synthetic rows; do not clean up.
9. Publish sanitized run record, sanitized stdout transcription, SHA-256 hashes for raw host-side output/results, and a complete Channel B report. Do not publish private host paths, internal addresses, host/account names or raw environment values.

### Explicit Owner authorization boundary

The authorization is for this exact F6 Lab verification on the existing persistent V3-only cluster/database. It does not authorize any other writer or schema migration. The only permitted persistent function change is installation of the pinned F6 function and its exact contract ACL if absent. Do not change the F4/F5 source or installed definitions, schema/tables/types/domains/indexes/triggers/constraints, roles, role memberships, parameter ACLs, default privileges or any other function.

## 4. Restrictions — hard stop conditions

- **No new cluster, database, PGDATA, data volume or service.** Do not initialize, clone, restore, reset, recreate, move or replace the existing cluster/database.
- **No cleanup or deletion.** Preserve all existing and newly created synthetic rows, prior evidence and PGDATA. Do not truncate, delete, vacuum-full, reset sequences, remove helper schemas or remove any file.
- **No sudo/root or privileged workaround.** If starting the existing cluster, installing the function as `rss_owner`, or any exact ACL operation unexpectedly requires sudo/root, stop and give the Owner the exact command and intended effect. Do not run it and do not seek a workaround.
- No package installation, systemd/service/host configuration, port/listener configuration or TCP listener. Keep Unix-socket-only behavior.
- No V2, guarded/raw/market data, real artifacts, account data, Production code/configuration, rollout, deployment or Production operations.
- No F4/F5 changes, no other writer, no schema changes, no broad grant/revoke, no changes to `rss.writer_ctx` ACL, no disabling triggers/constraints, no `session_replication_role`, no superuser bypass of guards to manufacture impossible states.
- Do not modify `main` or `development/v3-build`; do not merge or open a PR.
- Do not overwrite any existing task, report or evidence file. Do not modify `CURRENT_STATE.md`, `NEXT_ACTIONS.md` or `DECISION_LOG.md`; ChatGPT synchronizes state after independent review.
- If the established persistent cluster cannot be positively identified, if it is not PostgreSQL 18.7, if the expected V3 roles/helpers/schema are missing, or if any existing F6 definition conflicts with the pinned source, stop before writes and report the exact blocker.
- If any test would require disabling a guard/constraint or mutating/deleting pre-existing rows, mark that case NOT EXERCISED with the reason; never weaken the database to force a pass.

## 5. Required behavior matrix

Use the exact pinned R61 source and accepted DL-069 semantics. For each case record input fixture identity (synthetic only), exact SQLSTATE or result, all six `rss.op_result` fields, relevant before/after state and event counts, and whether any mutation occurred.

### P0 and invocation errors

1. Restore barrier open, valid invocation: `REJECTED_RESTORE_BARRIER`; only `result_code` populated; no lock-dependent or persisted mutation. Also verify barrier precedence over at least one invalid resolution argument.
2. With barrier closed, each of the five named invocation-only invalid cases raises exact SQLSTATE `22023`: NULL resolution reason; NULL disposition; unsupported disposition; NULL authority reference; NULL actor reference. No writes in every case.

### Persisted-entity and history checks

3. Missing slot → exact `23000`, no writes.
4. Missing incident for an existing slot → exact `23000`, no writes.
5. Incident belonging to a different slot → exact `23000`, no writes.
6. OPEN slot with the supplied incident already released → `REJECTED_CONFLICT_HOLD_NOT_ACTIVE`, exact result fields, no writes.
7. OPEN slot with no currently releasable hold for the supplied valid incident → same business-refusal code, exact result fields, no writes. Preserve the matrix distinction from case 6 where the valid synthetic history permits it.
8. CONFLICT_HOLD whose latest ENTERED event belongs to a different valid incident → `REJECTED_CONFLICT_HOLD_NOT_ACTIVE`, exact result fields, no writes.
9. CONFLICT_HOLD whose latest ENTERED event belongs to the supplied incident but that incident also has a RELEASED event → class-23 integrity violation, no writes. First determine whether the existing UNIQUE/append-only constraints make this state structurally unreachable. Do not disable or bypass them. If unreachable under the accepted schema, report NOT EXERCISED with the exact constraint/evidence.
10. Projection/history contradictions: OPEN without latest RELEASED; CONFLICT_HOLD without latest ENTERED; missing latest event; unknown projection state. Exercise only states that can be safely constructed using synthetic rows and normal guards. Do not disable constraints/triggers or corrupt pre-existing data. Mark structurally unreachable cases NOT EXERCISED with evidence.

### Successful release

11. Valid active hold owned by supplied incident: `CONFLICT_HOLD_RELEASED`; `incident_id = p_incident_id`; all other fields NULL; exactly one RELEASED event with supplied resolution fields and next event sequence; slot projection becomes OPEN in the same transaction. Verify no incident-row or generation mutation and no unrelated row changes.

### Two-session serialization/concurrency

12. Two concurrent F6 releases for the same active hold; first commits: one succeeds, waiter returns `REJECTED_CONFLICT_HOLD_NOT_ACTIVE`; exactly one committed RELEASED event.
12a. Two concurrent F6 releases; first transaction performs the release but rolls back: waiter blocks on the slot, then succeeds after rollback; exactly one committed RELEASED event.
13. F5 opens a newer incident before a stale F6 request obtains the slot lock: stale F6 returns `REJECTED_CONFLICT_HOLD_NOT_ACTIVE`; no stale release append.
14. F6 obtains the slot lock first and commits; a later F5 call waits, then opens a new hold in its own serialized transaction. Verify one release followed by one separate ENTERED event and final slot state CONFLICT_HOLD.

For every concurrency case, capture both session outcomes, observed lock wait (not merely elapsed time), transaction commit/rollback result, final event history, and exact event counts. No test may rely solely on timing without observing PostgreSQL lock state.

## 6. Catalog and isolation checks

Before and after:
- PostgreSQL version is 18.7 and the target remains the already-established persistent V3-only database.
- Socket-only connection; zero TCP listeners; cluster stopped at task end if it was started by this task.
- F6 exact signature, owner `rss_owner`, SECURITY DEFINER, pinned `search_path = pg_catalog, rss`, `rss.writer_ctx=controlled`.
- EXECUTE is available to `rss_conflict_operator`; PUBLIC, `rss_writer`, `rss_reader` and `rss_restore_operator` do not gain F6 EXECUTE (unless the accepted contract explicitly states otherwise; it does not).
- No direct table DML for `rss_conflict_operator` or `rss_writer`; no role membership or default-privilege change.
- F4 and F5 installed function definitions/digests unchanged from the pre-run baseline.
- Existing schema objects and relevant catalog checks unchanged except the single F6 function and its exact per-function ACL.
- Record pre/post row counts for the tables reached by F6 and prove that only expected synthetic rows/events were appended. Preserve all rows; no cleanup.

## 7. Expected deliverables

1. `sql/r62_f6_pg_lab_harness.py` — standalone harness using the existing database/environment pattern; no cluster/database lifecycle management inside the harness.
2. `evidence/R62-F6/R62-F6_run_record.txt` — sanitized run record with exact source hashes, UTC times, command/exit statuses, per-check results, SQLSTATEs, before/after catalog and row-count facts, listener and stop evidence, and SHA-256 of raw host-side output/results.
3. `evidence/R62-F6/R62-F6_harness_stdout_transcription.txt` — clearly labelled sanitized transcription, not represented as raw capture.
4. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R62-REPORT.md` — full Channel B report based on REPORT_TEMPLATE.md.
5. Source/test or helper changes are not expected. If a defect in the pinned F6 source or contract is discovered, stop before changing the F6 source; report the exact failing evidence and request a separately scoped correction task. The harness/evidence/report are the intended task delta.

## 8. Acceptance criteria

- The target is positively verified as the same persistent V3-only PostgreSQL 18.7 cluster/database used by R58/R59; no new cluster/database/PGDATA is created.
- The exact pinned F6 source parses and is installed as `rss_owner` with the exact accepted caller ACL and no unintended EXECUTE grants.
- Every safely constructible DL-069 matrix row is exercised with exact result/SQLSTATE, field and no-write assertions. Structurally unreachable cases are explicitly evidenced as NOT EXERCISED; no safety guard is bypassed.
- All exercised positive and negative checks pass; all concurrency cases 12, 12a, 13 and 14 are measured with actual lock-wait evidence.
- F4/F5 and all unrelated schema/roles/grants remain unchanged.
- Only expected synthetic rows/events are added; no pre-existing rows or evidence are changed or deleted.
- Cluster is stopped and postmaster is gone at task end if this task started it; PGDATA remains intact.
- Complete sanitized evidence and Channel B report are published; every reported command/result actually ran.

## 9. Required verification and reporting

- Record the actual task-branch execution-start HEAD and verify the branch is clean/current before work.
- Capture pre-run baseline before installation; capture post-run measurements with the same queries and comparison method.
- Use the exact F6 source blob above. Record the SQL source digest and function catalog definition/digest.
- Run the new harness against the existing database, capturing exact SQLSTATE values and structured result fields.
- Capture full stdout/stderr/results JSON on the host; calculate SHA-256; publish only sanitized output and hashes. Do not claim a transcription is raw output.
- Inspect the complete staged diff, not truncated output, before every commit. Keep commits logically scoped and report every changed path.
- State clearly which matrix cases were executed, passed, failed or not exercised, and why. If any check fails, preserve the failure evidence and do not label the run successful.
- No sudo/root was used. If it would be required, stop and report the exact Owner action instead.
- No Production, V2, guarded/raw/market data or unrelated service/resource was accessed.
