# Report: V3-RESEARCH-ARCH-001-R62

## Task ID
V3-RESEARCH-ARCH-001-R62 (F6 `rss.release_conflict_hold` PostgreSQL Lab verification)

## Execution status
COMPLETE WITH DEVIATIONS (deviations are listed under Interpretation notes; no acceptance criterion is unmet. Two matrix sub-cases are NOT EXERCISED with evidence, as the task allows.)

## Date
2026-12-30

## Interpretation notes
- Execution-start HEAD of the task branch was `49bc0ef6fbcf2aacfc5e06331d51b41b21d99881`; the task states the issuance base `1ad74806fd01a7066954bdd0390e175895be28f7`. The task asked to verify the actual tip; all pinned blobs matched the task.
- The Owner message named the branch with `ask/`; the real ref starts with `task/`.
- The ACL step was needed: after `CREATE FUNCTION` PUBLIC had EXECUTE (function default). The F6-only revoke and grant were applied as `rss_owner`; no other role, default ACL or membership was touched.
- The first runner start stopped at the baseline digest step, before any install, because of a typing error in my digest SQL (`text || "char"`). The cluster was stopped by the runner trap. The digest query was corrected and the whole run repeated; the single accepted run is the second. The aborted output directory is kept on the host.
- H10d evidence text in the harness and results JSON says the ENTERED event is protected by "a foreign key on incident and key". I did not inspect that constraint during this task; that statement is NOT VERIFIED. The reachability argument that stands on its own: D-4 requires an ENTERED event for the supplied incident on that slot, and events are append-only, so after D-4 passes a latest event exists.
- Case 9 required committed synthetic contradictory history (RELEASED seq 1, ENTERED seq 2 for one incident, slot CONFLICT_HOLD). It was built with ordinary INSERT/UPDATE with every trigger and constraint enabled, which shows that the schema accepts such a history. Those rows remain in the Lab database.
- Concurrency lock waits were observed as `Lock:transactionid` in `pg_stat_activity` (the waiter blocks on the slot row lock held by the first transaction).

## Changes made
- New standalone harness `sql/r62_f6_pg_lab_harness.py` (no cluster lifecycle).
- F6 installed on the existing persistent V3-only Lab cluster from the pinned source blob `a1b8447d3af65cd144fc22b50e033841464232f4`; F6-only ACL applied. F4, F5, helpers, the R59 harness and every other object are unchanged.
- Evidence files under `evidence/R62-F6/`.

## Changed file paths
- `sql/r62_f6_pg_lab_harness.py`
- `evidence/R62-F6/R62-F6_run_record.txt`
- `evidence/R62-F6/R62-F6_harness_stdout_transcription.txt`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R62-REPORT.md`

## Commit SHA
The harness commit is `62651b1a180134e86de400f2510cac78b8f8652c` (parent `49bc0ef6fbcf2aacfc5e06331d51b41b21d99881`). A report cannot contain the SHA of the commit that contains it; the evidence and report commit SHA is given in the Owner message.

## Tests and their actual results
- Lab harness run: 69 entries, 67 PASS, 0 FAIL, 2 NOT EXERCISED, exit status 0.
- Matrix mapping: case 1 B01a-B01d; case 2 V01-V05 (22023); cases 3-5 E01-E03 (23000); cases 6 and 7 R06 and R07 (refusal, no write); case 8 R08; case 9 H09 (23000); case 10 H10a, H10a2, H10b, H10b2 (23000), H10c and H10d NOT EXERCISED; case 11 S11a-S11f plus S12-S17; cases 12, 12a, 13, 14 X12a-X14c with observed lock waits; extra case X15 (six simultaneous callers: one release, five refusals).
- Privilege checks: EXECUTE true only for `rss_conflict_operator`; `rss_writer`, `rss_reader`, `rss_restore_operator` calls fail with 42501; no table DML for `rss_conflict_operator` or `rss_writer` over any rss table.
- Catalog digest before versus after: exactly one added line, the F6 function. F4 and F5 digests, table ACLs, constraints, triggers, indexes, types, roles, memberships (0), default ACLs (0), parameter ACL and restore_barrier rows (0) are identical.
- NOT EXERCISED: H10c (unknown projection value; the slot_state CHECK rejects it with 23514 at UPDATE) and H10d (missing latest event after D-4; unreachable, see Interpretation notes).
- Offline suites were not re-run in this task, because no pinned file other than the new harness changed; the harness was checked only with a Python parse and the privacy grep.

## Evidence
- `evidence/R62-F6/R62-F6_run_record.txt` (source hashes, UTC times, exit statuses, ACL before and after, row counts, digest diff, listener and stop evidence, SHA-256 of raw host-side files).
- `evidence/R62-F6/R62-F6_harness_stdout_transcription.txt` is sanitized and hand-assembled, not the raw file. Raw files stay on the Lab host with the hashes recorded in the run record.
- Row counts: slot events 118 -> 163, incidents 112 -> 141, slots 276 -> 302, attempts 246 -> 247, attempt transitions 570 -> 573, generations 20 -> 21, generation transitions 28 -> 30. All synthetic, none cleaned.
- Cluster stopped after the run: postmaster gone, pid file absent, 0 listeners on the cluster port.

## Discovered defects
None found in the pinned F6 source or contract. The behaviour matched DL-069 in every exercised case.

## Outstanding risks
- Committed synthetic contradictory history (case 9 slot) remains in the Lab database by design; any later run on this database must not treat that slot as clean.
- H10d relies on the reachability argument above; the foreign-key statement in the harness text is NOT VERIFIED.
- F6 is installed on the Lab database only; production is NOT AUTHORIZED and was not touched.

## Recommended next step
Independent review of this report and evidence; if accepted, ChatGPT decides the follow-up (F6 acceptance record, and whether H10d needs a schema-constraint inspection task).
