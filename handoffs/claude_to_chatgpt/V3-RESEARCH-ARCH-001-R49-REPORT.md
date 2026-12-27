# V3-RESEARCH-ARCH-001-R49 — Completion report (PostgreSQL Lab verification of F4)

**Task ID:** V3-RESEARCH-ARCH-001-R49
**Execution status:** COMPLETE WITH DEVIATIONS (all acceptance criteria were exercised; the deviations are the fixture departures in section 3 and one contract-gap finding, R49-D01, in section 10)
**Date:** 2026-12-27

This report states what was run and what was observed. The R48 function source was **not** modified: the blob executed in the cluster equals the committed blob `2871feffccf6280d11dfaaa935e536977d56e62b` (sha256 `fd92b0da706716bd8c42ae996c6aaaab27942b7a92ea2d0a57f03fd1075683fa`, hash read on Lab at three points: at the initial clone, after the fixture 2b checkout, and before the final run; the file was never edited on Lab). No existing database, service or cluster was used; no state document, decision log, `main` or `development/v3-build` was touched.

## 1. Interpretation notes

- **Execution-start HEAD:** `2664c469b29e54527edc5e821665b87b713e179f` (remote task-branch ref; equal to the local checkout; the branch contains the R48 commits and the R49 handoff commits, no concurrent change found).
- **Interim commits before execution.** The harness and fixtures were committed and pushed before the Lab run so that Lab executed exactly the committed files. Four task-branch commits precede the report commit (section 2). Each was made with a staged-file list, a forbidden-literal grep and a message stating that nothing had yet been executed or only what changed; **the complete staged diff of those four interim commits was not printed in full**, and the pre-commit hook printed nothing visible, so no hook pass is claimed. The final report commit's complete staged diff was reviewed (section 9).
- **Fixture is derived programmatically from the contract text.** Table, domain, type, index, function and trigger statements were extracted from the R47-C2 file by line-anchored patterns and copied without retyping; each statement in the fixture carries a marker with its source line number. Only the seeding helpers (fixture 4), the grants subset (fixture 3) and the one grant in fixture 2b are written for this task.
- **Caller role.** Every F4 call was made after `SET ROLE rss_writer` by the cluster bootstrap superuser's session (`session_user` is the bootstrap superuser, `current_user` is `rss_writer`). No login role was created. Concurrency sessions use the same method.
- **Isolation level.** All tests ran at the PostgreSQL default (READ COMMITTED); no other level was tested.

## 2. Changes made and commits

R49 added only test material under `sql/` plus this report.

| Commit | Content |
|---|---|
| `14c5d1f00c730e14fd47fb7a0ef8fc8018d87791` | fixtures 1, 2, 3, 4 and the harness (not yet executed) |
| `8eaf306a4bfc44c7c1d80fcfb83d385394850663` | fixture 2b: one declared grant (finding R49-D01) |
| `c7d30febebb9e692a70fb74897e2369f054d5dd8` | harness fix: explicit `::text` cast in a metadata query |
| `5018063f8232485b49d4ee036efa5ed64f65e1f4` | harness checks D01 to D05 (deferred-trigger path) |
| this report | committed separately; its SHA is given in the Owner message that accompanies it (a report cannot contain its own commit SHA) |

## 3. Fixture derivation and deviations

Mapping of fixture to contract (line numbers refer to the R47-C2 draft; blob `e97b952c315ebde26c43cba6b4a4babfff537ee8`, checked equal to the task):

| Fixture file | Contract source | Content |
|---|---|---|
| `r49_f4_fixture_1_schema.sql` | section 4 (lines 348 to 352 domains, 362 `op_result`), 4.1 (377), 5.1 (405), 5.2 (460, 474), 5.3 (499, 539, ALTERs 568 to 573), 6.1 (654), 6.2 (703, 738) and their indexes | roles `rss_owner`, `rss_writer`; schema `rss`; domains `opaque_ref`, `version_label`, `reason_code`, `digest_bytes`, `digest_alg_id`; type `op_result`; tables `artifact_kind_contract`, `research_cycle`, `candidate_cell`, `cell_disposition`, `research_execution_attempt`, `research_spec`, `artifact_publication_slot`, `artifact_production_attempt`, `artifact_attempt_transition`; the three ALTERs; six indexes |
| `r49_f4_fixture_2_guards.sql` | section 6.6 (restore tables), 7.1 (functions), 7.3 (attachments) | `restore_barrier`, `restore_barrier_event`; functions `deny_mutation`, `edge_allowed`, `guard_transition_chain`, `guard_projection`, `check_attempt_current_flag`, `barrier_open`; triggers: immutability (reduced list), `artifact_attempt_chain`, `slot_projection_guard`, `attempt_projection_guard`, slot and attempt no-delete and no-truncate, `cycle_no_delete`, `cycle_no_trunc`, `attempt_hist_eq_current`, `attempt_current_eq_hist` |
| `r49_f4_fixture_2b_parameter_grant.sql` | **not contract text** | `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner` (finding R49-D01) |
| `r49_f4_fixture_3_grants.sql` | section 9.2 | `REVOKE ALL` on tables and functions from PUBLIC; `GRANT USAGE` on the schema and `GRANT EXECUTE` on F4, to `rss_writer` only |
| `r49_f4_fixture_4_helpers.sql` | **not contract text** | schema `r49t`: seeding and snapshot helpers (privileged test setup; plain INSERTs through the contract's own guards) |

**Omitted because F4 neither reads nor writes them** (listed so a reviewer can disagree): `artifact_generation` and everything that references it (`artifact_generation_transition`, `artifact_parent`, `artifact_conflict_incident`, `outcome_evidence`, and the replacement-target FK ALTER of 6.2), `artifact_slot_event` and `check_slot_state` with its two triggers, `artifact_slot_parent`, `cycle_transition`, `cycle_header_amendment`, `research_attempt_transition`, `idempotency_record`, restore reconciliation, research-outcome tables, all views, the cycle-header and first-disposition guards, `new_public_incident_ref`, roles `rss_reader`, `rss_conflict_operator`, `rss_restore_operator`, and every other writer function. Declared reductions: the immutability loop of 7.3 lists only relations present; the grants of 9.2 are limited to what exists.

**Consequences of those omissions** (limitations, section 10): `CONFLICT_HOLD` and the F5-closed attempt were **seeded directly** as privileged test setup; no `artifact_slot_event` history and no `check_slot_state` guard backs the seeded `CONFLICT_HOLD`. The F1 to F3 and F5 writers were not implemented.

## 4. Environment (sanitized)

| Item | Value |
|---|---|
| OS | Ubuntu 26.04 LTS, x86_64 |
| PostgreSQL | 18.7 (Ubuntu 18.7-0ubuntu0.26.04.1), installed server binaries under the distribution's versioned directory; `initdb`, `pg_ctl`, `postgres` were not on `PATH` and were called by their full installed path; nothing was installed or downloaded |
| Python on Lab | 3.14.4 (harness used the standard library and the `psql` client only) |
| Privilege | non-root, non-sudo use throughout (the account is a member of an administrative group; `sudo` was not used) |
| Scratch | a new, uniquely named directory in the Lab user's home (`<SCRATCH>`), on a local ext4 filesystem with about 100 GB free; created with `mkdir` without `-p` (would have failed if it existed); contained only files created by this task (checked) |
| Existing PostgreSQL | one existing cluster listening on the loopback TCP port; **not connected to, not inspected beyond the read-only process and listener inventory, not modified**; it was still listening unchanged after cleanup |

Exact cluster commands (paths shown with the `<SCRATCH>` placeholder; `<PGBIN>` is the installed versioned binary directory):

```
mkdir <SCRATCH>; mkdir <SCRATCH>/sock <SCRATCH>/logs
<PGBIN>/initdb -D <SCRATCH>/data --auth=trust --encoding=UTF8 --locale=C.UTF-8
# appended to postgresql.conf: listen_addresses = '' ; unix_socket_directories = '<SCRATCH>/sock' ; port = 54329 ;
#   max_connections = 40 ; deadlock_timeout = 1s ; log_lock_waits = on ; logging_collector = off
<PGBIN>/pg_ctl -D <SCRATCH>/data -l <SCRATCH>/logs/server.log -w -t 60 start
<PGBIN>/pg_ctl -D <SCRATCH>/data -m fast -w stop
```

The three later clusters (`c_final`, `c_mut1`, `c_mut2`) used the same `initdb` options, the same configuration (without `log_lock_waits`), ports 54331, 54332 and 54333, and `pg_ctl ... start` and `pg_ctl ... -m fast -w stop`. All clusters had `listen_addresses = ''` (no TCP).

Load order per fresh cluster, each by `psql -v ON_ERROR_STOP=1` as the bootstrap superuser: create database `r49_test`; fixture 1; fixture 2; fixture 2b; F4 source loaded with `SET ROLE rss_owner` (`-c "SET ROLE rss_owner" -f <F4 file>`); fixture 3; fixture 4.

## 5. Tests and their actual results (every run, including failures)

| # | Run | Result |
|---|---|---|
| 1 | Fixture 1 and 2 loaded; **F4 loaded as `rss_owner`** | fixtures exit 0; **F4 failed**: `ERROR: permission denied to set parameter "rss.writer_ctx"`; the grants fixture then failed with `could not find a function named "rss.transition_artifact_attempt"` (consequence). Finding R49-D01. |
| 2 | After fixture 2b: F4 loaded as `rss_owner`; grants; helpers | all exit 0; `pg_proc`: owner `rss_owner`, `prosecdef` true, `proconfig` = `search_path=pg_catalog, rss` and `rss.writer_ctx=controlled` |
| 3 | Harness, first execution | **aborted before any scenario**: `ERROR: operator is not unique: text || "char"` (harness bug in my metadata query, not F4). Fixed in commit `c7d30fe`. |
| 4 | Harness on the first cluster (commit `c7d30fe`) | 83 checks, 83 passed, 0 failed (D01 to D05 did not yet exist) |
| 5 | **Final: harness on a fresh cluster (commit `5018063`), unmodified F4** | **88 checks, 88 passed, 0 failed**; harness exit 0 |
| 6 | Negative control MUT1 (scratch copy, replay branch disabled: `AND v_cur_state = p_to_state` replaced by `AND false`) | 88 checks, 78 passed, **10 failed**: M06, M06b, M07, M08, M09, M11, M11a, D04, C2d, C3 |
| 7 | Negative control MUT2 (scratch copy, D-7 check replaced by `IF false`) | 88 checks, 86 passed, **2 failed**: M18, C2c |
| 8 | R48 offline tests, unchanged (`python3 -m pytest -q -p no:cacheprovider sql/test_rss_transition_artifact_attempt.py`) | 19 passed locally on the task checkout before the Lab run, and 19 passed on the Lab checkout after the runs |

The mutated copies were scratch-only and are not committed. Raw terminal output of runs 5 to 7 was observed in the session and not retained in the repository; the harness JSON was in the removed scratch directory. The matrix below is transcribed from the run 5 output.

## 6. Behavioral matrix (run 5, final)

Each scenario: seed (committed) → snapshot → `BEGIN; SET ROLE rss_writer; call; COMMIT` → snapshot. The snapshot covers the attempt's full history (sequence, from, to, reason), `is_current`, the slot's state and fence, and the global row counts of the transition, attempt and slot tables. "Mutation" means the snapshot changed. Every row also checked: the call completed without error (for the four M01 rows, whose transaction is deliberately rolled back, this means the script ran to its final ROLLBACK without error; for all other rows it means COMMIT succeeded, deferred checks included), and the payload had `artifact_attempt_id` equal to the argument (NULL for R1 and R2) with the other four fields NULL.

| ID | Contract row | Scenario | Expected | Observed | Mutation (expected / observed) |
|---|---|---|---|---|---|
| M01a | 1 | barrier open (inside a rolled-back transaction), valid call | R1 | R1 | none / none |
| M01b | 1 | barrier open, unknown attempt id | R1 (D-1 before D-2) | R1 | none / none |
| M01c | 1 | barrier open, wrong token | R1 (D-1 before D-3) | R1 | none / none |
| M01d | 1 | barrier opened then closed by `RECONCILIATION_CLOSED` | R9 | R9 | appended (in rolled-back transaction) |
| M02 | 2 | unknown attempt id | R2 | R2 | none / none |
| M03a, M03b | 3 | wrong token; NULL token | R3 | R3, R3 | none / none |
| M03c | 3 (D-8) | `CREATED→RUNNING`, attempt fence 1, slot fence 2 | R3 | R3 | none / none |
| M03d | extra | `RUNNING→FAILED` with the same fence mismatch | R9 (D-8 only for `→RUNNING`) | R9 | appended / appended |
| M04 | 4 | terminal, wrong token, same target and reason | R3 | R3 | none / none |
| M05, M05b | 5, 19 | `RUNNING→FAILED`/`EXECUTION_FAILED`; `RUNNING→ABORTED`/`EXECUTION_ABORTED` | R9 | R9, R9 | one row, `is_current` false |
| M05c, M05d | extra | `CREATED→FAILED`, `CREATED→ABORTED` | R9 | R9, R9 | one row, `is_current` false |
| M06, M06b | 6 | `FAILED` and `ABORTED` exact replay (M06 with a newer attempt in the slot) | R4 | R4, R4 | none / none |
| M07 | 7 | `FAILED` replayed with `EXECUTION_ABORTED` | R5 | R5 | none / none |
| M08 | 8 | F5-style `ABORTED` (recorded `CONFLICT_HOLD_OPENED`) replayed with `EXECUTION_ABORTED` | R5 | R5 | none / none |
| M09 | 9 | same attempt replayed with `CONFLICT_HOLD_OPENED` | R4 | R4 | none / none |
| M10 | 10 | `FAILED→ABORTED` | R6 | R6 | none / none |
| M11 | 11 | `SUCCEEDED` (reason NULL) replayed with NULL | R4 | R4 | none / none |
| M11a | 11a | `SUCCEEDED` replayed with a non-NULL reason | R5 | R5 | none / none |
| M11b1, M11b2 | 11b | `SUCCEEDED→FAILED`, `SUCCEEDED→ABORTED` | R6 | R6, R6 | none / none |
| M12a, M12b | 12 | `RUNNING→SUCCEEDED` with NULL and with a reason | R6 | R6, R6 | none / none |
| M13a to M13g | 13 and extras | `RUNNING→RUNNING`; unknown text; NULL target; `RUNNING→CREATED`; `CREATED→CREATED`; `CREATED→SUCCEEDED`; `ABORTED→RUNNING` | R6 | R6 in all seven | none / none |
| M14, M14b | 14 | `RUNNING→FAILED` and `RUNNING→ABORTED` with NULL reason | R7 | R7, R7 | none / none |
| M15a, M15b | 15 | `→FAILED` with `REPLACEMENT_TARGET_LOST`; with `CONFLICT_HOLD_OPENED` | R7 | R7, R7 | none / none |
| M15c | 15a | `RUNNING→ABORTED` with `CONFLICT_HOLD_OPENED` | R7 | R7 | none / none |
| M16, M16b | 16 | `→ABORTED` with `EXECUTION_FAILED`; `→FAILED` with `EXECUTION_ABORTED` | R7 | R7, R7 | none / none |
| M17 | 17 | `CREATED→RUNNING` with `EXECUTION_FAILED` | R7 | R7 | none / none |
| M18 | 18 | `CREATED→RUNNING`, slot in `CONFLICT_HOLD` | R8 | R8 | none / none |
| M18a | 18a | same with a non-NULL reason | R7 (D-6 before D-7) | R7 | none / none |
| M19, M19b | 19 | `RUNNING→ABORTED`; `CREATED→FAILED`, slot in `CONFLICT_HOLD` | R9 | R9, R9 | one row, `is_current` false |
| M20 | 20 | `CREATED→RUNNING`, slot `OPEN`, NULL reason | R9 | R9 | one row (seq 2, `CREATED→RUNNING`, reason NULL), `is_current` true |

Rows 1 to 20 and 11a, 11b, 15a, 18a are all covered. Each R9 row was checked for exactly one appended history row with the expected sequence, from state, to state and reason, and the expected `is_current`, and for an unchanged slot. For R4 the snapshot (history, projection, slot, global counts) was identical before and after. **Not examined:** physical tuple-level effects of the row locks that every path past D-2 takes (for example row lock markers); R4 "read-only" means no logical state change, no appended row and no projection change.

Payload (R48-L02): R1 and R2 return only `result_code`; R3 to R9 return `result_code` and `artifact_attempt_id`; `artifact_generation_id`, `fence_token`, `incident_id` and `detail_code` were NULL in every observed row. This remains the provisional R48 implementation choice and is not an Owner-approved API contract.

## 7. Ownership, privilege, guard and constraint results

| ID | Check | Result |
|---|---|---|
| P01 to P03 | `proowner` is `rss_owner` (R48-L01); `prosecdef` true; `proconfig` holds `search_path=pg_catalog, rss` and `rss.writer_ctx=controlled` | PASS |
| P04, P05 | `rss_writer` holds EXECUTE; PUBLIC does not | PASS |
| P06 | `rss_writer` holds none of SELECT, INSERT, UPDATE, DELETE, TRUNCATE on any of the 11 tables of the fixture | PASS |
| P07 to P09 | as `rss_writer`: direct INSERT, UPDATE and SELECT on the tables all fail with `permission denied` (while F4 writes succeed through the definer) | PASS |
| G01 to G03, G05 | transition-chain guard rejects a sequence gap, a wrong `from_state`, `CREATED→SUCCEEDED` and a wrong sequence after `RUNNING` | PASS |
| G06, G06b | history append without `is_current` change fails at COMMIT (deferred check); committed state unchanged afterwards | PASS |
| G07 | `is_current` true→false without a history row fails at COMMIT | PASS |
| G08 | projection guard rejects an UPDATE without the writer context | PASS |
| G09, G10 | projection guard rejects false→true and any other column change, even in the controlled context | PASS |
| G11, G12 | DELETE and UPDATE on the history table are rejected (`deny_mutation`) | PASS |
| G13 | valid history append plus `is_current` true→false commits | PASS |
| D01 | both deferred constraint triggers exist and are DEFERRABLE INITIALLY DEFERRED | PASS |
| D02 to D05 | after F4 (R9, R9, R4, R6) called as `rss_writer`, `SET CONSTRAINTS ALL IMMEDIATE` and COMMIT raise no error | PASS |
| L05 (R48-L05) | a committed state with latest state in `{CREATED, RUNNING}` and `is_current` false cannot be created (deferred check rejects it), so the missing explicit `is_current` reread in D-2 has no observable consequence under the tested contract; this holds only while the deferred checks are installed | PASS (observation) |

The fixture triggers `check_attempt_current_flag`, `guard_projection` and `guard_transition_chain` are the contract's CANDIDATE functions, executed unmodified: this is their first execution. They behaved as described for every path tested.

Observation not investigated: the deferred check function is not `SECURITY DEFINER` in the contract and `rss_writer` has no table privilege, yet the check ran without a permission error on the F4 path (D02 to D05, and every R9 commit). The mechanism was not examined; only the observed behavior is recorded.

## 8. Concurrency (separate sessions; overlap and lock waits observed)

Wait events were read from `pg_stat_activity` by a third session while the calls were in flight (`wait_event_type = Lock`, the observed event was a lock on the holder's transaction identifier, that is, a row-lock wait).

| ID | Test | Observed |
|---|---|---|
| C1a to C1e | two `CREATED→RUNNING` calls, same attempt and fence; the first holds its locks 1.5 s after the call; the second starts 0.5 s later | second session observed waiting on a lock (0.11 s after the monitor started); sessions overlapped and the waiter finished after the holder; **winner R9, loser R6 (`RUNNING→RUNNING`, the post-lock state)**; exactly one `RUNNING` append; both transactions committed without error |
| C1f, C1g | six simultaneous callers, same attempt | one R9 and five R6; one `RUNNING` append |
| C2a, C2b | a caller blocked behind a held slot row lock (holder sleeps 2 s) | caller observed waiting; after release R9 and one append |
| C2c | the lock holder changes the slot to `CONFLICT_HOLD` while the caller waits | caller observed waiting and returned **R8**, reading the post-lock slot state; no history appended |
| C2d | two identical `RUNNING→ABORTED` requests | waiter observed; first R9, second **R4** (replay after the lock); exactly one `ABORTED` append |
| C3 | two attempts sharing one slot: a newer attempt starts while the older terminal attempt is replayed | the second session waited; R9 and R4; **no deadlock**, no error |
| C4 | informational negative control: a session that locks attempt then slot (the opposite of F4's order) against F4 | PostgreSQL reported a deadlock between them (True). This shows only that the order matters and that the slot-then-attempt order of F4 is the one that was used; it is not a claim about F4 |

Not tested: more than two attempts racing in one slot with opposite operations, concurrent calls under SERIALIZABLE, behavior when a client disconnects mid-transaction, and failure of the server during a call.

## 9. Evidence

- Pre-execution checks: this branch's remote HEAD equalled the expected base before work; the F4 blob was read on Lab at the initial clone (sha256 also), after the fixture 2b checkout, and at the final checkout; each equalled the committed blob.
- Phase 0 (read-only) results: the existing cluster, the installed binaries and their versions, scratch characteristics, the absence of `psycopg2` (not used) and no pre-existing scratch directory; recorded in section 4.
- Cleanup (verified by command): checks made after the removal showed no task-created PostgreSQL process, no task socket file, the scratch directory and the pointer file I created in the Lab user's home removed, no leftover `pishadow_r49_*` entry, and the existing cluster's listener still present. The scratch directory held only files created by this task (checked by age and by listing before removal).
- Privacy: the report and the new files were scanned with the repository's standard forbidden-literal list; see the Owner message for the final scan and the complete staged-diff review of the report commit.

## 10. Discovered defects, limitations and outstanding risks

**Findings (preserved, not fixed):**

1. **R49-D01 (contract gap, blocks creation as written).** On PostgreSQL 18.7 the contract's DDL cannot create F4 as `rss_owner`: the function's `SET rss.writer_ctx` requires the SET privilege on that custom parameter, which the contract (sections 4, 7.4, 9.2) never grants. Evidence: run 1. The test used `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner` (fixture 2b) as a declared deviation. Whether that grant, creation by a superuser followed by an ownership change, or a different mechanism is the right resolution is an architecture or policy matter for the Owner; no choice was made here.
2. R48-L02 remains an implementation choice (section 6); no new defect in F4's observed behavior was found: 88 of 88 checks passed on the final run and 12 of 12 discriminating failures were produced by the two mutated copies.

**Limitations (NOT VERIFIED unless stated):**

- Fixture is a subset of the contract (section 3). The behavior of F4 against the **complete** schema, the generation tables, `artifact_slot_event` and `check_slot_state` is NOT VERIFIED.
- `CONFLICT_HOLD` and the F5-closed attempt were seeded directly; the interaction of F4 with the real F5 and F1 to F3 writers is NOT VERIFIED.
- Only the PostgreSQL 18.7 build installed on Lab was used; other versions NOT VERIFIED.
- Only READ COMMITTED; crash recovery, restart, replication, backup and restore, performance and large data volumes were not tested.
- The restore barrier was exercised only inside rolled-back transactions.
- The interim commits' complete staged diffs were not printed in full (section 1).
- Raw run output and the harness JSON are not retained in the repository (section 5).

## 11. Recommended next step

Ask the Owner to decide how the contract should resolve R49-D01 (the parameter privilege needed to create the writer functions as the non-superuser owner), because it affects every writer function that carries `SET rss.writer_ctx`; after that decision, F4 can be re-verified in the same disposable-cluster pattern together with the next writer. The independent reviewer may also confirm the omitted-object list in section 3.
