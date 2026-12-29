# V3-RESEARCH-ARCH-001-R59 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R59
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-29

## Interpretation notes
- The task text says the branch was created at 54edf3d3b99659770d7a065ad180d20be1a26e84. The actual remote tip at execution start was dee8f6c0de0daaedeb3dfb3590a9d971cc1078b9 (a later state-sync commit). Work started from the real tip.
- Deviation: the first Lab run (run 1) had a harness defect (two checks, B09b and B12b, took their pre-snapshot before seeding a second slot). It was fixed in a second source commit and run 2 is the evidence run. Run 1 is kept and described in `evidence/R59/R59_run_record.txt`; nothing was discarded.
- The contract is silent or ambiguous on the points below. Each is an implementation choice, NOT an Owner decision, and is reported for review (see "Outstanding risks"):
  1. Result population: `result_code` = `CONFLICT_HOLD`, `incident_id` = new or existing incident, `artifact_attempt_id` echoes `p_close_artifact_attempt_id`, all other fields NULL. The barrier result carries only the code.
  2. Faults with no defined result code (unsupported reason, generation ids not matching the reason, missing slot, missing attempt, attempt of another slot, hold without an ENTERED latest event) RAISE; the first two with `invalid_parameter_value`, the others with `integrity_constraint_violation`. No result code was invented.
  3. Argument rules are checked after the barrier and before any lock, also when a hold is already active. When a hold is already active, the new reason, generation ids and evidence reference are ignored and the existing incident is returned; the generation ids are not looked up in that branch (B03c).
  4. `observed = reference` is not rejected beyond the schema.
  5. Attempt closure also runs when a hold is already active (B06). A terminal attempt is not changed (B07).

## Changes made
- New `sql/rss_open_conflict.sql`: only the F5 function `rss.open_conflict` (SECURITY DEFINER, search_path pg_catalog, rss, `rss.writer_ctx = 'controlled'`). P0 barrier check first, then argument rules, then slot lock, then optional attempt lock, then idempotent hold handling (incident, ENTERED event with next `event_seq`, slot projection), then optional closure (`ABORTED`, reason `CONFLICT_HOLD_OPENED`, `is_current = false`). It never reads or changes a generation row.
- New `sql/test_rss_open_conflict.py`: 18 offline source-level tests (static; they do not run the function).
- New `sql/r59_f5_fixture_helpers.sql` (test-only helper schema `r59t`) and `sql/r59_f5_pg_lab_harness.py` (68 checks).
- New `evidence/R59/R59_run_record.txt` and `evidence/R59/R59_harness_stdout_transcription.txt`.
- On the Lab cluster (database `pi_shadow_v3_f4_lab`): created `rss.open_conflict` as `rss_owner`. PostgreSQL gave EXECUTE to PUBLIC by default; it was revoked, and EXECUTE was granted to `rss_writer` only (ACL `rss_owner=X/rss_owner,rss_writer=X/rss_owner`). Created helper schema `r59t`. Synthetic rows were added and not removed.
- Not changed: schema DDL, F4 source, F4 offline test, the R56 harness and helpers, earlier evidence, `DECISION_LOG.md`, `CURRENT_STATE.md`, `NEXT_ACTIONS.md`.

## Changed file paths
A sql/rss_open_conflict.sql
A sql/test_rss_open_conflict.py
A sql/r59_f5_fixture_helpers.sql
A sql/r59_f5_pg_lab_harness.py
A evidence/R59/R59_run_record.txt
A evidence/R59/R59_harness_stdout_transcription.txt
A handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R59-REPORT.md

## Commit SHA
Source commits (pushed before the Lab runs): fd9c704c58920c58c80c1c0701b50bf8990ed834 (F5 source, offline tests, harness, helpers; parent dee8f6c0de0daaedeb3dfb3590a9d971cc1078b9) and e5d82e89785908c7799279d84a2055e5dc6b0c7c (harness and helper fix; F5 SQL unchanged). The evidence and this report are committed after them. A report cannot contain the SHA of its own commit; that SHA is given in the Owner message.

## Tests and their actual results
- Offline: `python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict.py sql/test_rss_transition_artifact_attempt.py` → 37 passed (18 new, 19 F4 unchanged). Five mutations of a copy of the SQL (barrier removed, wrong reason, slot reopened in the active-hold branch, public reference supplied, closure without the state condition) each failed at least one new test; the original passes.
- Lab run 1 (source fd9c704c): 68 checks, 66 passed, 2 failed (B09b, B12b; harness snapshot defect described above). Exit 1.
- Lab run 2 (source e5d82e89, evidence run): 68 checks, 68 passed, 0 failed, exit 0. Groups: catalog and privileges P01-P10; barrier B01a-f; first hold, idempotent repeat, closure of CREATED and RUNNING, terminal non-mutation, digest-mismatch with a FINALIZED reference and a DRAFT candidate (register-then-hold shape), FK and argument rules, next `event_seq` after a release, no generation change B02-B14; F4 interplay I01-I02; deferred-constraint path D01-D02, G01-G02; concurrency C1-C8 (same-slot callers with `Lock:transactionid` waits observed, six simultaneous callers giving one incident and one event, one closing append for two closers, F4/F5 in both orders without deadlock, different slots not blocking, negative-control deadlock informational).
- Catalog: F5 owner `rss_owner`, SECURITY DEFINER, proconfig `search_path=pg_catalog, rss` and `rss.writer_ctx=controlled`; PUBLIC, `rss_reader`, `rss_conflict_operator`, `rss_restore_operator` have no EXECUTE; `rss_writer` has no table privilege on any of the 25 rss tables.
- F4 unchanged: body md5 763d21621425918ebba67ad181785314 before and after; F4 catalog-check output byte-identical before and after.
- Offline privacy grep over the new files: no match.

## Evidence
- `evidence/R59/R59_run_record.txt` (run-bound record: both runs, source SHA-256 values, UTC times, counts, ACL, stop) and `evidence/R59/R59_harness_stdout_transcription.txt` (hand-transcribed; not claimed verbatim; raw SHA-256 0127009b260ae823f2b4d01b6afc8e024d146a4d34141de73e22385c57001500).
- Row-count deltas of run 2: attempt_transition 344→404, conflict_incident 32→54, generation 5→10, generation_transition 7→14, production_attempt 156→180, publication_slot 159→190, slot_event 33→56. All are synthetic. Cumulative since the R58-R1 state: 284/10/0/0/132/128/10 → 404/54/10/14/180/190/56.
- The cluster was stopped after each run (postmaster gone, pid file absent, 0 listeners on the port before and after). The raw run directories remain on the host and are not published.

## Discovered defects
- None in F5 shown by the runs. The only failures were the run-1 harness defects, fixed and disclosed.
- Observation: a newly created function in schema `rss` is executable by PUBLIC by default on this cluster (observed; the default-privilege settings were not inspected). Every future writer function needs the same explicit revoke. A one-time `REVOKE ALL ON ALL FUNCTIONS` at schema setup would not cover functions created later.
- The deferred slot-event check and the incident FK are the only guards on the digest-mismatch generation ids; F5 does not itself verify that the observed generation is a DRAFT or that the reference is FINALIZED. The contract text read for this task does not require it.

## Outstanding risks
- Choices 1-5 in the interpretation notes need independent review against the F1/F2/F3 callers once those exist (the callers decide how they use the returned `incident_id` and the ignored-arguments behavior on an active hold).
- Callers must treat a RAISE from F5 as a failed transaction: nothing of the hold is committed.
- The harness exercises F5 directly and with F4; F1, F2 and F3 do not exist, so the register-then-hold flow is only reproduced by seeded DRAFT and FINALIZED generations.
- The hold is NOT PROVEN to behave identically on a restored cluster or under production load. Synthetic rows remain in the Lab database.
- ACCESS-002 is still open: the Owner has not decided whether to cancel it or request an independent re-verification report.

## Recommended next step
Independent review of F5 and of the five implementation choices, then the next staged component under DL-063 (F2 or F3, which call F5 inline), with the active-hold argument behavior decided by the Owner if the review finds it material.
