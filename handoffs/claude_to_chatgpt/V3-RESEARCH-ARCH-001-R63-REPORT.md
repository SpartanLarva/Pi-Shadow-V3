# V3-RESEARCH-ARCH-001-R63 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R63
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-30

## Interpretation notes
- Execution-start HEAD of the task branch was `18ead25603ffd68cd355d636cca66afd5cb820fd`. The task states base `93d1fb7ecaaeeb68f7f0856ccb2f5547fc8cc26e` (the R62 commit); that commit is an ancestor of the start HEAD (the tip is later because of the task issuance commits). Difference reported, no effect on scope.
- Authority qualification. DL-058 approves the R50-C1 document (`reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`) as the F4 specification only. Its §7.5 was used as the F1 implementation reference, not as Owner-accepted F1 authority. Every item below that rests only on that reference is marked REFERENCE-ONLY.
- No other ambiguity required a conservative reading beyond the items listed under "Discovered defects".

## Changes made
Implemented only F1 `rss.reserve_artifact_attempt` (11 arguments, returns `rss.op_result`, SECURITY DEFINER, `search_path = pg_catalog, rss`, `rss.writer_ctx = 'controlled'`). P0 `rss.barrier_open()` is the first statement. No schema, helper, F4/F5/F6 or existing-harness change; no new role, grant in source, or membership. Added offline tests (26) and a standalone Lab harness. Installed F1 on the existing persistent V3 Lab database as `rss_owner` and applied the F1-only ACL (REVOKE PUBLIC; GRANT EXECUTE to `rss_writer`).

Traceability of the numbered steps (status of the authority behind each):
| Step | Behavior | Authority |
|---|---|---|
| P0 | barrier check first, code only | DL-063 (accepted); the code name REJECTED_RESTORE_BARRIER is as in F4/F5/F6 |
| 2 | key must equal SHA-256 of the canonical bytes | R18 §2.1, §13.1 (DL-034); code name REFERENCE-ONLY |
| 3 | kind contract exists; stage present iff stage-bearing | R18 §13.1; code name and position REFERENCE-ONLY |
| 4 | requester exists and is CREATED/RUNNING; SPEC rule | DL-040 (SPEC binding); requester-state validation and order REFERENCE-ONLY |
| 5 | parents of a NEW slot must be FINALIZED with the exact digest (reads only) | R18 §13.1; hex encoding of the byte values in `p_parents` REFERENCE-ONLY |
| 6 | slot insert ON CONFLICT DO NOTHING, slot-parent rows, slot lock | DL-032/033/034, R18 identity; lock order slot first per the contract |
| 7 | existing slot: compare canonical bytes, profile, version, kind, stage, SPEC, parent count and ordered parent list; difference -> F5 IDENTITY_CONFLICT | R20 §4.1.1, R18 §8, DL-065/067/068 (F5); returning the F5 code and incident is an implementation choice |
| 8 | hold refuses every key | R20 §3, §4.1.6 (DL-036); position before idempotency REFERENCE-ONLY |
| 9 | idempotency replay / key reuse with different bytes | R18 §8; replay result choices REFERENCE-ONLY |
| 10 | finalized generation reuse | R20 §4.1.2; DL-044 |
| 11 | attach to the single current attempt, no row change | R20 §4.1.3 |
| 12 | new attempt, fence +1, CREATED transition, NEW_ATTEMPT record | R20 §4.1.4, R18 §13.2; DL-044 (no takeover) |

Not implemented (gap): the step-11 sub-branch `REJECTED_ACTIVE_REPLACEMENT_ATTEMPT` (refuse an active attempt carrying replacement columns). No initial-profile function can create such an attempt (DL-044: no replacement/F1R/F3R) and the sub-branch rests only on the reference. The smallest Owner decision needed: confirm that this sub-branch is out of the initial profile, or specify it when F1R is designed.

REFERENCE-ONLY choices made and reported: result-code names; order of early rejections 2 to 5; op_result field population (code only for early rejections, the hold refusal and the idempotency mismatch; incident id for CONFLICT_HOLD; attempt id + fence for RESERVED/ATTACHED; generation id for REUSED_FINALIZED); hex text for parent byte values; no private evidence ref passed to F5; hold refusal evaluated before idempotency lookup; no `detail_code` used; replay of an attempt key after finalization returns the recorded code (RESERVED/ATTACHED) with the attempt, fence and the finalized generation id.

## Changed file paths
A  sql/rss_reserve_artifact_attempt.sql
A  sql/test_rss_reserve_artifact_attempt.py
A  sql/r63_f1_pg_lab_harness.py
A  evidence/R63-F1/R63-F1_run_record.txt
A  evidence/R63-F1/R63-F1_harness_stdout_transcription.txt
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R63-REPORT.md

## Commit SHA
Source, tests and harness: `67ba94885cff9ec800ba2163052921a6dc5c879d` (parent `18ead25603ffd68cd355d636cca66afd5cb820fd`). This report and the evidence files are committed separately afterwards; a report cannot contain its own commit SHA, which is given in the Owner message.

## Tests and their actual results
- Baseline before adding any F1 file (F1 source moved aside): `python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict.py sql/test_rss_open_conflict_c1.py sql/test_rss_transition_artifact_attempt.py sql/test_rss_release_conflict_hold.py` -> 77 passed.
- After the change, same command plus `sql/test_rss_reserve_artifact_attempt.py` -> 103 passed (77 + 26).
- Mutation checks on temporary copies of the F1 source (17 mutations: barrier moved, hold refusal after idempotency, finalized reuse after attach, idempotency compares key not bytes, slot lock dropped, fence not from the locked row, parent validation for an existing slot, identity comparison omitting kind version or parent list, F5 call with a generation id, attach updating the attempt row, generic exception handler, explicit 22023, ACL grant in source, replacement scope, weakened requester state, finalized lookup including DRAFT): all caught after one added test (M17 was first not caught).
- Lab harness: 115 entries, 106 PASS, 0 FAIL, 1 NOT EXERCISED, 8 OBSERVED; exit 0; stderr empty. Details in the evidence files. Covered: catalog/ACL, P0 barrier (rolled-back barrier rows), digest/kind/stage/requester/SPEC rejections with no-write assertions, parent validation, new slot and parent rows, idempotency (replay, other requester, terminal/nonexistent requester, key reuse), attach, finalized reuse, new attempt after FAILED/ABORTED/SUCCEEDED (fence 2), identity conflict through F5 for each identity field and the parent list, hold refusal, F4/F5/F6 interaction, and 9 two-session cases with lock waits observed in pg_stat_activity.
- NOT EXERCISED: IC09 (stored canonical bytes differ while the key equals the digest of the supplied bytes) — unreachable without a SHA-256 collision.
- Privacy grep over the three source files: no match.

## Evidence
See `evidence/R63-F1/R63-F1_run_record.txt` (hand-assembled, sanitized, with hashes of the raw host captures) and `R63-F1_harness_stdout_transcription.txt` (sanitized, hand-assembled transcription of the harness stdout; the raw capture, sha256 `ef7715300e1fd9e4f776be4c07e33949ff3a32d689f2a3ca9de86953b5b8bedd`, and the results JSON, sha256 `9adbbd725d8be31fd6800cc106d4ec46762d782031abb3851b5f9a37ab064add`, are kept on the Lab host). Only the F1 function line was added to the catalog digest; ACL `{rss_owner=X/rss_owner,rss_writer=X/rss_owner}`; the cluster was stopped afterwards and the pid file is absent.

## Discovered defects
1. **Native SQLSTATE 22023 is reachable.** Not raised by F1 code (no RAISE, no handler), but PostgreSQL itself raises 22023 for a non-array `p_parents` (X02) and for malformed hexadecimal in a parent (X03). This is in tension with DL-064/DL-066 (22023 only for a named invocation-only case); F1 names none. Other native errors: NULL `p_parents` 22004 (X01), NULL idempotency key 23502 (X04), domain-invalid key text 23514 (X05). All abort the caller's transaction with no write. Owner/ChatGPT decision needed whether a named invocation-only case (and which input checks) F1 should define; nothing was added.
2. **New slot persists when the idempotency lookup then reports a mismatch.** For a NEW artifact key with an already-used idempotency key and different bytes, the slot is inserted at step 6 before step 9 returns IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST (I05b/I05c: one slot row, no attempt, no idempotency row, no hold). This follows the reference order; whether a slot-only side effect is acceptable is an Owner matter.
3. **Concurrent same-key/different-request** (Y04b): the second session fails with unique-violation 23505 on the idempotency key (native), not the op_result code; one idempotency row exists.
4. Result-code names, field population and hex encoding are REFERENCE-ONLY (see Changes made).

## Outstanding risks
- F1 is installed on the Lab only for verification; no production use. F2/F3/F7/F8/F1R/F3R and research writers are not implemented.
- The Lab database now holds additional synthetic rows (counts in the run record); nothing was cleaned, per the task.
- ACCESS-002 remains unanswered by the Owner.

## Recommended next step
Independent review of the F1 source against the accepted authority; Owner decisions on defects 1 and 2 and on the replacement sub-branch gap before any F1 acceptance.
