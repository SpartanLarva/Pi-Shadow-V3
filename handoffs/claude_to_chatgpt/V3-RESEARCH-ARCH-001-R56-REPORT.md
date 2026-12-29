# V3-RESEARCH-ARCH-001-R56 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R56
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-29

Execution-start HEAD was the remote task-branch tip `6bfb46b997883ab7a0588fb7343e4e05db01968b` (parent `36bd623a3afd68b99f0b59c8c578348b756f2335`, the R57 report commit).

## Interpretation notes

- "Exactly one new cluster" was read as one `initdb` and one postmaster. Two failed fixture loads were repaired inside that same cluster by dropping only the database and roles the failed load had created, then loading again. No second cluster was created. The failed attempts are recorded below and in the evidence file.
- The DL-053 sequence was kept: roles are created by the first fixture file, then the bootstrap superuser ran `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` in its own session, then F4 was created in a separate session after `SET ROLE rss_owner`. The first fixture file also creates tables and helper functions as `rss_owner` before the parameter grant; none of them is a function carrying the `SET rss.writer_ctx` clause, so the grant still precedes the only function that needs it.
- Seeding and the harness's own guard probes ran as the cluster's bootstrap superuser (the privileged fixture owner). Calls of F4 itself ran as `SET ROLE rss_writer`. Superuser does not bypass the triggers or deferred constraints, which fired on every seeded row.
- The Lab bridge says state-changing commands need the Owner's yes in chat. I relied on the bounded authorization in the R56 task text (one disposable cluster, its own scratch directory), as in R51.

## Fixture-completeness and traceability review (recorded; performed before any cluster was created)

Pinned specification: `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`.

| Requirement | Source in the spec | How the R56 fixture covers it |
|---|---|---|
| Roles, schema, domains, `rss.op_result` | §6.2, fence lines 387–427 | Extracted verbatim; DL-053 `GRANT` line removed and run separately |
| All table DDL (25 tables), including `artifact_slot_event`, `artifact_conflict_incident`, `restore_barrier(_event)` | §7.1, fences 433–1080 | Extracted verbatim; one fence moved after a later one (see deviations) |
| Guard and check functions (10) | §7.3, fence 1163–1305 | Extracted verbatim except one declared change in `check_slot_state` |
| 23 trigger attachments | §7.3, fence 1324–1377 | Extracted verbatim |
| Writer-context bootstrap | §7.4a, DL-053 | Applied as its own session between role creation and F4 creation |
| F4 behavior R1–R9 and the result matrix, rows 1–20 including 11a, 11b, 15a, 18a | §7.9, §7.9a C–F | Harness matrix `M01a`–`M20`; each row mapped in `sql/r56_f4_pg_lab_harness.py` |
| Transaction and locking order | §7.4, §8 T2 | Concurrency scenarios `C1`–`C4` |
| Privileges | §9.1–9.2, §9.2a | `sql/r56_f4_fixture_2_grants.sql`: both `REVOKE` lines, `GRANT USAGE`, and `EXECUTE` on F4 only |
| DL-059 start-of-call barrier, R1 precedence including unknown attempt id | DL-059, DL-060, §10 | `M01a`–`M01d` |

Deliberate exclusions: the three views (fence 1088–1134); the §9.2 lines that name views and functions this fixture does not create; the §7.3 item 6 completeness checks, which the spec marks as contract only, not implemented; every writer other than F4 (no F1–F3, F5–F9 behavior is tested or claimed).

R49 assets: the R49 fixture was derived from the predecessor R47-C2 draft and omits `artifact_slot_event`, `artifact_conflict_incident`, `check_slot_state` and the slot-event triggers. A slot in `CONFLICT_HOLD` (needed for R8, rows 18, 18a, 19) could only be seeded there by bypassing the contract's own deferred check. Reuse was therefore not exact. R56 successor files were created; no R49 file was edited. The R49 harness was copied as a base, renamed, and one scenario changed (below).

A limit of this review: it established coverage and mapping. It did not detect the two spec defects listed under "Discovered defects", which only showed up when the DDL was executed for the first time.

## Changes made

New test-only files (no change to the R57 SQL, its offline test, any R49 file, the spec, the clarification or `DECISION_LOG.md`):

- `sql/r56_build_fixture.py` extracts the pinned spec fences into the fixture file and applies two declared changes.
- `sql/r56_f4_fixture_1_schema.sql` is the generated output.
- `sql/r56_f4_fixture_2_grants.sql` holds the reduced privileges.
- `sql/r56_f4_fixture_3_helpers.sql` holds the synthetic seeding helpers and the snapshot function.
- `sql/r56_f4_pg_lab_harness.py` is the successor harness. Differences from R49: names; the snapshot adds counts of five tables and one content hash over all their rows; the `C2c` scenario now inserts an incident and a slot event so the slot-state check accepts the `CONFLICT_HOLD` change.
- `evidence/R56/` holds the raw structured output, the harness stdout and the environment and load record.

Declared changes made by the generator:
1. Fence 642–698 (`research_outcome`, `outcome_evidence`, `outcome_review`) is emitted after fence 819–862, because the first fence has foreign keys to tables defined later.
2. In `rss.check_slot_state` the `CASE` expression after `IS DISTINCT FROM` is wrapped in parentheses.

## Changed file paths

A `sql/r56_build_fixture.py`
A `sql/r56_f4_fixture_1_schema.sql`
A `sql/r56_f4_fixture_2_grants.sql`
A `sql/r56_f4_fixture_3_helpers.sql`
A `sql/r56_f4_pg_lab_harness.py`
A `evidence/R56/R56_harness_results.min.json`
A `evidence/R56/R56_harness_stdout.txt`
A `evidence/R56/R56_environment_and_load.txt`
A `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-REPORT.md`

## Commit SHA

Fixture and harness code commits (already on the remote task branch): `707d35f25dfe3e21e5bc3b153d206316de55818d` (initial files), `6793484224938b6d2df4799166b74eff521c39c5` (fence reorder), `ec9c23c4b79f649b219005f63a5351314f27e435` (parenthesis change; this is the version that was run). The SHA of the commit with the evidence and this report is given in the Owner message, because a report cannot contain its own commit's SHA.

## Tests and their actual results

Environment (VERIFIED, from the run): PostgreSQL 18.7 (Ubuntu 18.7-0ubuntu0.26.04.1), `postgres --version` and `SELECT version()` both captured. The cluster was started with `listen_addresses` empty, one Unix socket in a mode-700 directory, port 55431, `--auth-host=reject`; zero TCP listeners on that port were observed. An existing PostgreSQL service on the host was left running and untouched.

Load sequence on the final run: all five steps exit code 0 with empty error output. R57 SQL blob `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c` was verified on the host before installation (`git hash-object`).

Harness result: 88 checks, 88 passed, 0 failed (`evidence/R56/R56_harness_stdout.txt`, structured results in `R56_harness_results.min.json`).

- Privileges (P01–P09): owner `rss_owner`; SECURITY DEFINER; `proconfig` is `search_path=pg_catalog, rss` and `rss.writer_ctx=controlled`; `rss_writer` has EXECUTE; PUBLIC has none; `rss_writer` holds no privilege on any of the 25 tables; direct INSERT, UPDATE and SELECT as `rss_writer` are each denied with a permission error.
- Matrix (M01a–M20, 46 cases): every observed `result_code` equals the expected one, including rows 11a (R5), 11b (R6, both targets), 15a (R7), 18 (R8), 18a (R7) and 19 (R9).
  - R1–R8 cases: each logical snapshot is identical before and after, including row counts of five tables and a content hash over all their rows (zero writes).
  - R9 cases: exactly one history row appended, the expected transition text, `is_current` false after FAILED/ABORTED and true after CREATED→RUNNING, slot state and fence unchanged. Replays (R4) appended nothing.
  - R1 for an unknown attempt id (`M01b`) and with a wrong token (`M01c`) returns R1 first. With the barrier closed (`M01d`), the call proceeds to R9.
- Triggers and deferred constraints (G01–G13, D01–D05, L05): chain-guard gap, wrong `from_state` and illegal edge are rejected; projection guard rejects an update without the writer context, a false→true flip and changes to other columns; append-only guard rejects UPDATE and DELETE on history; the deferred current-flag check fails the commit when history and `is_current` disagree, in both directions, and leaves committed state unchanged; a valid append with `is_current` true→false commits; both deferred triggers are DEFERRABLE INITIALLY DEFERRED; `SET CONSTRAINTS ALL IMMEDIATE` after F4 calls on the `rss_writer` path completes cleanly.
- Concurrency (C1a–C4), separate sessions: the second session was observed waiting on a lock (`Lock:transactionid`, first seen 0.07 s in the two timed cases); duplicate start serialized to one R9 and one R6, and six simultaneous callers gave one R9 and five R6 with one append; a caller blocked behind a held slot lock then returned R9 with one append; a caller waiting while another session moved the slot to `CONFLICT_HOLD` returned R8, so it re-read after the lock; a duplicate closing request gave R9 then R4 with one append; an older terminal replay and a newer start on one shared slot gave R9 and R4 with no deadlock. The negative control (a session locking attempt before slot) did deadlock, as expected, which shows the ordering is real.

Not run, per task restrictions: SERIALIZABLE, crash, performance and any other writer.

Offline suite was not re-run in this task (no SQL or offline-test change).

## Evidence

- Cluster, version, socket-only, load outputs, source hashes and evidence hashes: `evidence/R56/R56_environment_and_load.txt`.
- Source hashes on the host (sha256): fixture 1 `fc6c3fca…fdf8`, grants `991b567e…255a`, helpers `73e410a1…f20c`, harness `98605e35…41af`, F4 SQL `fab2ad6a…fe70`. Full values are in the evidence file.
- `R56_harness_results.min.json` is byte-identical to the host file (sha256 `65c32c61a131cb472421a0a1c4a2191560a8702c6d8bcb2ca187bd1e7c336089`; one trailing newline added when stored). It holds, per case, expected and observed code, commit flag, and the pre and post snapshots.
- `R56_harness_stdout.txt` differs from the host file only by trailing spaces on 42 lines (host sha256 `21e69ba4…9eb8`; stored copy `83697ec1…2d66`). The harness prints notes cut to 62 characters; the full notes are in the JSON.
- Raw tool output for the load steps was a list of psql command tags; the evidence file summarizes it and says so. It is not a character-exact copy.
- Cleanup (VERIFIED): `pg_ctl stop -m fast -w` on my own data directory returned 0; my postmaster PID (3111361) was confirmed gone; no process mentioning the scratch directory remained; the scratch directory and its pointer file were removed; no `r56` entry remained in the home directory; the existing PostgreSQL service was still running afterwards.
- Forbidden-literal grep over the new files and evidence: no match.

## Discovered defects

1. Spec blob `1f02e388…`, DDL fences: `outcome_evidence` (fence 642–698) has foreign keys to `rss.artifact_publication_slot` and `rss.artifact_generation`, defined in later fences. Executing the fences in document order fails with `relation "rss.artifact_generation" does not exist`. The accepted spec text was not edited; the generator reorders whole fences.
2. Same blob, `rss.check_slot_state`: `IF v_proj IS DISTINCT FROM CASE WHEN ... THEN ... END THEN` is a PL/pgSQL syntax error, because the IF condition ends at the first `THEN`. Execution failed with `syntax error at end of input`. The fixture adds parentheses; the spec text was not edited. This function is the one that validates the `CONFLICT_HOLD` seeding R8 depends on.
3. The R49 fixture is not a faithful subset of the current spec (see the review above). R49's 88/88 stays prior evidence on a reduced fixture; R56's 88/88 is on a fixture generated from the current spec.

Both spec defects need an Owner decision on how the spec text is corrected; I have not decided that.

## Outstanding risks

- Two small deviations from the pinned DDL text are needed to load it (above). Any later claim that the "complete current DDL" was executed must mention them.
- The fixture is bounded to F4's dependencies. Other writers, views, the §9.2 grants for views and other functions, and the §7.3 completeness checks are NOT VERIFIED.
- Seeding and guard probes ran as superuser; production role layout is NOT VERIFIED. Privilege checks cover `rss_writer` only.
- The barrier-closed and R1 cases ran inside a rolled-back transaction so that no barrier row was committed. Behavior of an actually committed barrier row seen from another session is NOT VERIFIED.
- Lock-wait evidence is a polled `pg_stat_activity` observation, not a lock trace. Timings (0.07 s) are small because the poll interval is 50 ms.
- Only PostgreSQL 18.7 and the default isolation level were exercised. The procedural drain, stop-admission and re-enable mechanism stays NOT SELECTED / NOT VERIFIED; the database check was not claimed to drain writers.
- The load-step raw outputs are summarized, not retained verbatim.

## Recommended next step

Owner decision on correcting the two spec defects (fence order, the `CASE` in the IF condition) through a new reviewed spec correction, so the fixture generator no longer needs declared changes.
