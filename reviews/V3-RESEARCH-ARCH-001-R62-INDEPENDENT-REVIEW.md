# V3-RESEARCH-ARCH-001-R62 — Independent review

**Review date:** 2026-12-30  
**Reviewer:** ChatGPT (independent architectural reviewer)  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R62-f6-postgresql-lab-verification`  
**Claude task tip reviewed:** `2975030bbc02aded039e01851ed9954c200ce1d1`  
**Execution-start HEAD:** `49bc0ef6fbcf2aacfc5e06331d51b41b21d99881`  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and repository comparison

The review covers the complete R62 task delta, the pinned F6 SQL and static test blobs, the complete 474-line standalone Lab harness, the Channel B report, the sanitized run record and the stdout transcription, against Owner-accepted DL-069 and the exact R60 proposal blob `6c9629560388026060eb483c7f1080778b215572`.

GitHub compare from the actual execution-start HEAD `49bc0ef6fbcf2aacfc5e06331d51b41b21d99881` to Claude's task tip `2975030bbc02aded039e01851ed9954c200ce1d1` reports **2 commits ahead, 0 behind**, exactly four added paths and no modifications/deletions:
- `sql/r62_f6_pg_lab_harness.py`
- `evidence/R62-F6/R62-F6_run_record.txt`
- `evidence/R62-F6/R62-F6_harness_stdout_transcription.txt`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R62-REPORT.md`

The first commit `62651b1a180134e86de400f2510cac78b8f8652c` adds only the harness; the second `2975030bbc02aded039e01851ed9954c200ce1d1` adds only the evidence and report. The execution-start HEAD differs from the issuance base in Channel A; Claude recorded the actual remote tip before work, and the task delta is correctly compared from that actual tip.

No R61 F6 source/test, F4/F5 source, fixture helper, schema file, state file or decision-log file is changed by Claude's task delta. The F6 SQL remains the pinned R61 blob `a1b8447d3af65cd144fc22b50e033841464232f4`; its static test remains `a8e90553ac477fbb414076d70b4f3384827fe235`.

## 2. Contract and implementation review

The F6 source was previously reviewed under R61. R62's Lab harness invokes the exact pinned function signature and exercises the Owner-accepted DL-069 outcomes:
- P0 barrier: `REJECTED_RESTORE_BARRIER`, only `result_code` populated.
- Ordinary stale/no-active refusal: `REJECTED_CONFLICT_HOLD_NOT_ACTIVE`, `incident_id = p_incident_id`, other result fields NULL.
- Successful release: `CONFLICT_HOLD_RELEASED`, `incident_id = p_incident_id`, other result fields NULL.
- Invocation-only invalid resolution arguments: SQLSTATE `22023`.
- Missing slot/incident, foreign-slot incident, missing ENTERED history and history/projection contradictions: SQLSTATE `23000`.

Inspection of the complete harness confirms:
- It does not create, start, stop or clean up a cluster/database; it drives the already-prepared database through `psql`.
- It uses the existing `r59t` fixture helpers and F5 to create synthetic holds.
- It does not disable triggers or constraints and does not use `session_replication_role`.
- Negative cases compare the SQLSTATE parsed from PostgreSQL verbose error output with the expected value.
- Result checks validate all six `rss.op_result` fields, not just the result code.
- Snapshot checks cover the slot, incident/event rows, generation content and relevant global row counts for no-write assertions.
- Concurrency cases observe actual `Lock:transactionid` waits in `pg_stat_activity`; they do not rely solely on elapsed time.

No blocking source/contract mismatch was found.

## 3. Reported Lab results and evidence boundary

Claude's report and sanitized run record state that the accepted run used the existing persistent V3-only PostgreSQL 18.7 cluster and database `pi_shadow_v3_f4_lab`, over a Unix socket with no TCP listener. F6 was absent before installation, installed from the pinned source as `rss_owner`, and configured as SECURITY DEFINER with `search_path=pg_catalog, rss` and `rss.writer_ctx=controlled`.

The initial function ACL inherited PUBLIC EXECUTE. Claude reports that it then applied only the exact F6-scoped ACL correction: revoke PUBLIC and grant EXECUTE to `rss_conflict_operator`. The resulting ACL is `{rss_owner=X/rss_owner,rss_conflict_operator=X/rss_owner}`; the harness checks that PUBLIC, `rss_writer`, `rss_reader` and `rss_restore_operator` cannot execute F6, and that `rss_conflict_operator` cannot directly INSERT into the slot-event table. It also checks no table privileges for `rss_conflict_operator` and `rss_writer` across the RSS tables.

The accepted harness run is reported as **67 PASS, 0 FAIL, 2 NOT EXERCISED**. The report maps the exercised matrix and concurrency cases. The four measured two-session lock waits cover:
- F6/F6, first transaction commits; waiter refuses.
- F6/F6, first transaction rolls back; waiter then succeeds.
- F5 opens a newer incident before stale F6 proceeds; stale F6 refuses.
- F6 commits before waiting F5 opens a new hold.

An additional six-caller test reports one release and five refusals. The run record reports one added F6 function in the catalog digest; F4/F5 definitions, existing table ACLs/owners, columns, constraints, triggers, indexes, types, roles, memberships, default ACLs, parameter ACL and restore-barrier rows are unchanged. Reported row-count deltas are limited to synthetic test fixtures and their expected events/transitions. The cluster was stopped, its postmaster and pid file were absent, and no TCP listener remained.

**Evidence limitation:** raw host-side stdout, stderr and results JSON were not committed. The repository contains a sanitized, hand-assembled stdout transcription and a sanitized run record with SHA-256 values for the raw host files. The raw bytes and the host-side runner are not available in the repository evidence reviewed here. Therefore the exact 67/0/2 results, SQLSTATE observations, catalog digest and cleanup facts are accepted as Claude-reported Lab evidence, not independently reproduced from raw captures or by rerunning the Lab. The transcription is correctly labelled as not raw. No claim of independent Lab reproduction is made.

The first runner attempt stopped at a digest-query typing error before F6 installation; the run record says the runner trap stopped the cluster. The accepted second run followed a corrected digest query. This is a retained execution deviation, not an F6 source defect.

## 4. NOT EXERCISED cases and retained synthetic state

- **H10c — unknown projection state:** correctly marked NOT EXERCISED because the existing `slot_state` CHECK rejects the unknown value with SQLSTATE `23514` before F6 can observe it. The harness does not bypass that guard. This is acceptable under the task's explicit safe-construction rule.
- **H10d — missing latest event after D-4:** correctly marked NOT EXERCISED, but the harness's evidence sentence contains an unnecessary, unverified claim about a foreign key. That foreign-key claim is not needed and must not be treated as verified. The direct logical argument is sufficient: D-4 can pass only if an ENTERED event exists for the supplied incident and the supplied slot key; D-5 then searches all slot events for that same slot key. Under the append-only event model, the D-4 witness means the D-5 query has at least one row. Thus the D-5 `NOT FOUND` branch is unreachable after D-4 succeeds; no separate FK inspection task is required for this conclusion.

**Case 9 retained state:** the harness deliberately committed synthetic history with RELEASED(seq 1) followed by ENTERED(seq 2) for the same incident and a CONFLICT_HOLD projection. It used ordinary DML with guards/constraints enabled. F6 then correctly raised SQLSTATE `23000` for the self-contradicting incident history. These synthetic rows remain in the persistent Lab database; no cleanup was authorized or performed. This is disclosed in the report and run record. Any future Lab harness must treat that specific slot as a deliberately contradictory fixture, not as a clean active hold. The retained fixture does not justify deleting or repairing historical rows.

## 5. Deviations and residual limitations

1. The execution-start HEAD is `49bc0ef6…`, not the Channel A issuance base `1ad74806…`; the actual tip was recorded and the comparison uses the correct execution-start HEAD.
2. The first runner start stopped before installation due to a digest SQL typing error; the corrected second run is the accepted run.
3. PUBLIC EXECUTE existed by PostgreSQL's function default after creation; the exact F6-only revoke/grant was necessary and is within the task's explicit ACL correction allowance.
4. H10d's foreign-key wording is unverified and unnecessary; the D-4/D-5 predicate relationship is the sound reachability argument.
5. The case-9 contradictory synthetic history remains in the Lab database, as required by the no-cleanup boundary.
6. Raw Lab outputs/results and the host-side runner remain host-only; hashes and a sanitized transcription are repository-held, not the underlying raw evidence.
7. R62 did not rerun the R61 offline pytest suite. The F6 source and static test blobs are unchanged; R62's new harness was syntax-checked and executed in Lab according to the report. This does not invalidate the runtime result but is retained as a verification boundary.

No blocking defect was found in the pinned F6 source or in the exercised behavior. The two NOT EXERCISED cases are appropriately disclosed; H10c is blocked by the accepted CHECK, and H10d is logically unreachable after D-4 succeeds.

## 6. ACCESS-002 status correction

The R62 Channel B report says “ACCESS-002 still awaits” a choice between cancellation and an independent re-verification report. That statement is stale relative to the repository records reviewed:
- NEXT_ACTIONS item 29 records V3-ACCESS-002 as DONE — ACCEPTED, PASS WITH LIMITATIONS, with the F-01 correction completed in R1.
- NEXT_ACTIONS item 30 records V3-ACCESS-002-R1 as DONE — ACCEPTED, F-01 RESOLVED, PASS WITH LIMITATIONS.
- NEXT_ACTIONS item 105 records the later duplicate issuance as DONE — SUPERSEDED BEFORE EXECUTION.
- The remaining limitation is real registry compatibility UNKNOWN / NOT VERIFIED. It is not evidence that the accepted synthetic implementation task remains open.

Accordingly, R62 does not require an ACCESS-002 cancellation decision. Do not issue a re-verification task or access the real registry unless the Owner separately requests and authorizes that new scope. The R62 report's final recommendation must not be read as reopening the completed ACCESS-002 tasks.

## 7. Verdict and boundary

**PASS WITH LIMITATIONS.** R62 meets its bounded Lab verification objective on the evidence reported: the exact pinned F6 function was installed with the intended F6-only caller ACL, the exercised DL-069 behavior and concurrency cases passed, and the reported catalog/isolation checks show no unrelated changes. No blocking F6 defect was found.

This verdict is not a claim that the reviewer independently reran PostgreSQL/Lab or verified the host-only raw evidence. It is not a global production acceptance, rollout approval, merge authorization, or authorization to change `main`, `development/v3-build`, another writer, schema, Lab resources, V2, guarded data or Production. F6 is installed only in the Lab database. Human Approval and `approve.py` remain the only Production approval gate.

**Next state action:** mark NEXT_ACTIONS item 129 DONE WITH DEVIATIONS — INDEPENDENT REVIEW PASS WITH LIMITATIONS, and record this review in CURRENT_STATE.md. Preserve the case-9 synthetic fixture warning for future Lab work. Do not create an H10d follow-up task; its D-4/D-5 reachability is already established. ACCESS-002 remains in its existing accepted/superseded state, with live registry compatibility still unknown.
