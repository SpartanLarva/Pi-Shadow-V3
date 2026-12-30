# V3-RESEARCH-ARCH-001-R61 — Completion report

## Task ID
V3-RESEARCH-ARCH-001-R61 (implement F6 `rss.release_conflict_hold` per DL-069; offline, source-level only).

## Execution status
COMPLETE. All acceptance criteria that this task can meet are met; PostgreSQL parse, runtime and concurrency behavior are NOT VERIFIED by design (no Lab or database access was authorized).

## Date
2026-12-30.

## Interpretation notes
- Start HEAD: the remote tip of the task branch, `672f6992e5495772d1676dc630f892dcc9028a1a`, as stated by the branch lookup; the task text names no start SHA.
- Contract read in full: R60 proposal, blob `6c9629560388026060eb483c7f1080778b215572` (matches DL-069). The R50-C1 baseline blob `1f02e3888dd561fd379340296e2847f59d50dd1d` was read for the F6 text, the slot-event DDL and the grant line.
- D-2 names the four required resolution arguments; `p_artifact_key` and `p_incident_id` are not named there. A NULL key or incident therefore falls through to the lock steps and raises 23000 (missing slot or incident). No new 22023 case was added for them. Please confirm this reading in review.
- The F6 source file is new (`sql/rss_release_conflict_hold.sql`), following the F4 and F5 convention of one source file per writer. Ownership and the EXECUTE grant to `rss_conflict_operator` stay in the existing contract declarations and are not repeated in the file.

## Changes made
- `sql/rss_release_conflict_hold.sql`: SECURITY DEFINER function with the pinned search path and writer context. Order: D-1 P0 barrier as first statement; D-2 five invocation-only checks (NULL reason, NULL disposition, disposition outside the three accepted values, NULL authority reference, NULL actor reference) raising 22023; D-3 slot lock (missing slot: 23000); D-4 incident lock (missing, foreign-slot, no ENTERED event: 23000); D-5 latest event against the projection (any contradiction, absent latest event or unknown state: 23000); D-6 OPEN slot or hold owned by another incident returns `REJECTED_CONFLICT_HOLD_NOT_ACTIVE`, and a latest-ENTERED incident that also has a RELEASED event raises 23000; D-7 appends one `CONFLICT_HOLD_RELEASED` event with `event_seq` = latest + 1 and the supplied fields, updates the slot to OPEN, and returns `CONFLICT_HOLD_RELEASED`.
- Results: P0 only `result_code`; both other results set `incident_id = p_incident_id`, every other field NULL; no detail text. No catch-all handler, no COMMIT/ROLLBACK, no generation or incident-row access, no second barrier check, no resolution-reason allow-list.
- `sql/test_rss_release_conflict_hold.py`: 24 static tests (same conventions as the F5 tests).
- No other writer, schema object, role, grant, test, state document, decision log or earlier evidence was changed.

## Changed file paths
sql/rss_release_conflict_hold.sql (blob `a1b8447d3af65cd144fc22b50e033841464232f4`); sql/test_rss_release_conflict_hold.py (blob `a8e90553ac477fbb414076d70b4f3384827fe235`); handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R61-REPORT.md.
Unchanged, same blobs before and after: sql/rss_open_conflict.sql `e9504348b5602dccd86d15c4b954a7a1c3a7fbba`; sql/rss_transition_artifact_attempt.sql `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c`.

## Commit SHA
Source and test commit: `053b3a84624ea53c602a4ea9184b1df9a5b2fdbe`, parent `672f6992e5495772d1676dc630f892dcc9028a1a`. A report cannot contain the SHA of the commit that contains it; the report commit is given in the Owner message.

## Tests and their actual results
- Baseline command, before any change: `python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict.py sql/test_rss_open_conflict_c1.py sql/test_rss_transition_artifact_attempt.py` — 53 passed, exit status 0.
- Same command plus the new file after the change: `... sql/test_rss_release_conflict_hold.py` — 77 passed (53 + 24), exit status 0.
- Focused F6 run alone: 24 passed.
- Mutation checks (temporary edits of the F6 source, then restored; restored file hash equals the committed blob): arguments before the barrier; second barrier check; OPEN slot raising instead of refusing; refusal without the incident id; slot lock removed; catch-all handler; extra disposition value; ENTERED-event check removed; generation table touched; wrong event sequence; slot projected to the wrong state; COMMIT added. Each made at least one F6 test fail (1 to 6 failures).
- Standard repository privacy grep on the two new source files: no match (exit status 1).
- NOT RUN: any PostgreSQL parse or execution, any Lab or database access, any concurrency run.

## Evidence
Reproducible from the branch: the commands above. Mutation results and hashes are reported facts from this session, not committed evidence files. The complete staged diff was displayed before the commit; a few very long test lines were cut at 230 characters in that display.

## Discovered defects
None found in the contract. Observation: the R60 text sets D-2 to NULL checks only; the schema CHECK on the slot-event table would also reject a NULL field later, but F6 checks first, as D-2 requires.

## Outstanding risks
- Static tests prove source text only. PL/pgSQL parse, name resolution, types, trigger interaction (deferred slot-state check, writer-context guard), ACL and the concurrency cases 12, 12a, 13 and 14 are NOT VERIFIED and NOT PROVEN. Runtime verification needs a separate Owner authorization and task; the proposed minimum would be the R59-style harness on the existing V3 cluster, extended with F6 cases (all 14 matrix rows with SQLSTATE capture, plus two-session slot-lock waits).
- The interpretation of NULL key or incident (see notes) is not decided by DL-069.
- Not verified here: that rss_conflict_operator can reach the function through the existing grant (the grant is in the contract only).

## Recommended next step
Independent review by ChatGPT of the diff; if accepted, the Owner decides whether to authorize a separate F6 Lab verification task.
