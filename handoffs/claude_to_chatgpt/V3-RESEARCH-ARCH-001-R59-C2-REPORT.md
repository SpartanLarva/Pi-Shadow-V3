# V3-RESEARCH-ARCH-001-R59-C2 — Completion report

## Task ID
V3-RESEARCH-ARCH-001-R59-C2 (F5 active-hold precedence; DL-065, DL-066, DL-067).

## Execution status
COMPLETE WITH DEVIATIONS (deviations: start HEAD differs from the task text; a first Lab run failed on a harness defect and was kept; see below).

## Date
2026-12-30.

## Interpretation notes
- The task states the start HEAD `be2d496d9214f954cf38b9dd15794937754dbf46`. The actual remote tip of the task branch at execution start was `1f0a78e7bc02663656d44e31f814676e1fbfa5c9`, the Channel A task commit whose parent is the stated HEAD. Work started from the actual tip.
- The R59-C1 blob pins of F5 and its test file in `sql/test_rss_open_conflict_c1.py` were removed because those two files are intentionally changed; the other pins remain.
- The contract file `reviews/V3-RESEARCH-ARCH-001-R59-C2-DL066-DL067-F5-ARGUMENT-AND-ACTIVE-HOLD-CLARIFICATION.md` was read, not edited.

## Changes made
- `sql/rss_open_conflict.sql`: order is now barrier; slot lock (missing slot raises 23000); hold decision under the slot lock (CONFLICT_HOLD slot whose latest event is not ENTERED raises 23000); with an active hold the incident-only arguments are not validated, looked up or stored and the existing incident is reused; without a hold the three argument rules raise 22023 before the attempt lock; optional attempt validation in both paths; first-hold writes (incident, ENTERED event, slot projection) only after validation; attempt closure in both paths; same result shape.
- `sql/test_rss_open_conflict.py`, `sql/test_rss_open_conflict_c1.py`: static order assertions updated and extended. These are source-text checks and do not prove runtime behavior.
- `sql/r59_f5_pg_lab_harness.py`: SQLSTATE is now captured from psql verbose error output and compared as a value; B03d changed to the new semantics; new groups A01-A08 and X1-X4 (ordering, active-hold ignore, 22023 without a hold, attempt validation and closure in both paths, inconsistent hold, concurrency under the slot lock).
- `sql/r59_f5_fixture_helpers.sql`, F4 source and F4 tests: unchanged.
- `evidence/R59-C2/` added; nothing earlier was edited. `DECISION_LOG.md`, `CURRENT_STATE.md`, `NEXT_ACTIONS.md` not touched.

## Changed file paths
sql/rss_open_conflict.sql; sql/test_rss_open_conflict.py; sql/test_rss_open_conflict_c1.py; sql/r59_f5_pg_lab_harness.py; evidence/R59-C2/R59-C2_run_record.txt; evidence/R59-C2/R59-C2_harness_stdout_transcription.txt; handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R59-C2-REPORT.md.

## Commit SHA
Source commit `c56ac129bf363333f2e38a35dbd089b628234cda`; harness fix commit `6e045a9dd629017667a5376401ef8a660db65712`. The evidence and report commit cannot contain its own SHA; it is given in the Owner message.

## Tests and their actual results
- Offline, F5 + C1 + F4: `python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict.py sql/test_rss_open_conflict_c1.py sql/test_rss_transition_artifact_attempt.py` — 53 passed (run on the source commit; the harness fix does not touch these files).
- Mutation checks on the F5 source (argument check before the slot lock; active branch validates the reason; write in the active branch; attempt validation skipped under an active hold): each made the offline suite fail (9, 5, 2 and 1 failures); the restored source passed.
- Lab run 1 (source `c56ac129…`): 99 checks, 97 passed, 2 failed (A08a, A08b). Cause: harness snapshot taken before seeding; SQLSTATE 23000 was observed and matched. Kept as evidence, not accepted.
- Lab run 2 (source `6e045a9d…`, same cluster and database): 99 checks, 99 passed, 0 failed, exit status 0.
- Standard repository privacy grep on the changed and new files: no match.
- Not run: no independent review; no production or V2 resource touched.

## Evidence
`evidence/R59-C2/R59-C2_run_record.txt` (source hashes, UTC times, exit statuses, stdout/stderr/JSON hashes, catalog and ACL, row-count deltas, cleanup) and `evidence/R59-C2/R59-C2_harness_stdout_transcription.txt` (hand-assembled transcription of the printed lines, not a raw capture; the raw file stays on the host, hash recorded). Per-check SQLSTATE values are in the raw results JSON on the host (hash recorded); the transcription shows the SQLSTATE where the harness printed it.
Key results (run 2): F4 body md5 unchanged `763d2162…`; F5 owner rss_owner, SECURITY DEFINER, configuration as required, no PUBLIC EXECUTE, rss_writer EXECUTE; read-only catalog check output identical before and after; no TCP listener; cluster stopped, postmaster gone, PGDATA retained; earlier synthetic rows kept.

## Discovered defects
- Run 1 harness defect (A08a/A08b snapshot timing), fixed in `6e045a9d…`. No defect found in the F5 source by the Lab run.

## Outstanding risks
- The evidence transcription is hand-assembled; verification against the raw file requires host access.
- Static offline tests check source text only; runtime behavior is evidenced by the Lab harness.
- Synthetic rows keep growing in the Lab database (counts in the run record).
- The ACCESS-002 question to the Owner is still open.

## Recommended next step
Independent review of this report and evidence by ChatGPT; then the Owner decides on the next F5/F-series step.
