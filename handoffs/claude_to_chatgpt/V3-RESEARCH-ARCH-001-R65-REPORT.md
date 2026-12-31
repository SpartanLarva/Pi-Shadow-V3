# V3-RESEARCH-ARCH-001-R65 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R65 (D3-P-A F2/F3 contract traceability and closure)
**Execution status:** COMPLETE
**Date:** 2026-12-31

The task permits and requires marking unsupported rules NOT DECIDED rather than inferring them, and requires stopping with a precise gap where the replay rule cannot be supported. Eight Owner items are marked in the contract; none is an unmet acceptance criterion of this task. The replay rule was proven implementable from current persisted state, so no stop was needed. The contract is nevertheless not final for the behaviors named in "Outstanding risks" until the Owner decides them.

## Interpretation notes
- Execution-start HEAD (remote task-branch tip, read with `git ls-remote origin` before any work): `efcf016852ab2dd95507cbc45d3a389aeb5a9c5f`. This equals the HEAD named in the task; no divergence.
- The task file was read in full and not edited. The task named no output file name; the contract was placed at `reviews/V3-RESEARCH-ARCH-001-R65-F2-F3-SUCCESSOR-CONTRACT.md` (no earlier file with an R65 name existed in `reviews/` or `handoffs/claude_to_chatgpt/`).
- R43 §7.6/§7.7 were used only as labelled reference text. Where a clause rests only on R43 (for example the mandatory recovery link and the "most recently quarantined" selection) it is marked NOT DECIDED, not adopted.
- Field mapping of `rss.op_result` for F2/F3 is PROPOSED: DL-072/R64 fix the result codes but not the field mapping. The DL-070 pattern (refusals return `result_code` only) was chosen as the conservative reading.
- "Fail closed" for the kind-contract metadata check was not read as "always reject", which would block the slice; see O-2.

## Changes made
Two new documents, no edit to any existing file:
1. The append-only successor contract for F2 `rss.register_generation` and F3 `rss.finalize_generation` (signatures, result codes and field mapping, SQLSTATE matrix, check and lock order, parent ordinal mapping, kind-contract validation analysis, R20 publication boundary, R20 recovery lineage, exact-replay verdict, different-digest path, F3 decision tree, F1/F4/F5/F6 interaction, traceability matrix, case matrix, Owner items).
2. This report.

`DECISION_LOG.md`, `CURRENT_STATE.md` and `NEXT_ACTIONS.md` were not touched.

## Changed file paths
```
A reviews/V3-RESEARCH-ARCH-001-R65-F2-F3-SUCCESSOR-CONTRACT.md
A handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R65-REPORT.md
```

## Commit SHA
Both files are committed together in one commit. A report cannot contain its own commit's SHA, so the commit SHA, its parent and the remote-ref checks are given in the message to the Owner. The parent is the execution-start HEAD above.

## Tests and their actual results
No test, mutation run, SQL parse, SQL execution, database connection or Lab access was performed (the task forbids them). Checks actually run were source reads, repository searches and a privacy scan:

| Check | Command (repository root) | Result |
|---|---|---|
| Remote tip before work | `git ls-remote origin refs/heads/task/V3-RESEARCH-ARCH-001-R65-f2-f3-contract-traceability` | `efcf016852ab2dd95507cbc45d3a389aeb5a9c5f` |
| Callers/producers of F2 and F3 anywhere in tracked files at start HEAD | `git grep -l register_generation efcf016852ab2dd95507cbc45d3a389aeb5a9c5f` and `git grep -l finalize_generation efcf016852ab2dd95507cbc45d3a389aeb5a9c5f` | 19 files each; all are documents under `reviews/`, `handoffs/` or `DECISION_LOG.md` |
| Same, excluding documents | `git grep -l <name> efcf016852ab2dd95507cbc45d3a389aeb5a9c5f -- . ':!reviews' ':!handoffs' ':!DECISION_LOG.md'` | 0 for each name |
| Same, in `sql/` | `git grep -l <name> efcf016852ab2dd95507cbc45d3a389aeb5a9c5f -- sql` | 0 for each name |
| Writers of `artifact_parent` | `git grep -n 'INSERT INTO rss.artifact_parent' efcf016852ab2dd95507cbc45d3a389aeb5a9c5f -- sql` | 0 |
| Writers of `artifact_generation` | `git grep -n 'INSERT INTO rss.artifact_generation' efcf016852ab2dd95507cbc45d3a389aeb5a9c5f -- sql` | 4 lines: 3 in the test fixture helper file `sql/r59_f5_fixture_helpers.sql` (lines 55, 59, 62, generation and transition inserts used to inject state for F5 tests) and 1 negative assertion in `sql/test_rss_reserve_artifact_attempt.py` (line 278). No production writer exists. |
| Payload-owner index references | `git grep -n artifact_generation_payload_owner_ux efcf016852ab2dd95507cbc45d3a389aeb5a9c5f -- sql` | 2 |
| Privacy scan of the two new files | the standard repository privacy grep for internal addresses, host/account names and private paths | no match (exit status 1) |

Blob hashes of the sources read, computed with `git hash-object` on the working tree at start HEAD:

| File | Blob |
|---|---|
| `reviews/V3-RESEARCH-ARCH-001-R64-D2-D3-API-CONTRACT-PROPOSAL.md` | `e7d1b6de67a46313be880a9ad3a74eb1fe8d5985` (equals the blob named by DL-072) |
| `sql/r56c2_f4_fixture_b_tables_functions.sql` | `39d43406e6f38e826327f1badd3184533402f286` |
| `sql/rss_transition_artifact_attempt.sql` (F4) | `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c` |
| `sql/rss_open_conflict.sql` (F5) | `e9504348b5602dccd86d15c4b954a7a1c3a7fbba` |
| `sql/rss_release_conflict_hold.sql` (F6) | `a1b8447d3af65cd144fc22b50e033841464232f4` |
| `sql/rss_reserve_artifact_attempt.sql` (F1) | `364c4c51768a1093b0d4489172a0c6277e64e022` |
| `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md` | `17b2b0043f5a985d119f120da8e4e637021aa598` |
| `reviews/V3-RESEARCH-ARCH-001-R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md` | `00f26c75f9af8e7293d4c6b0f044694e82f059b7` |
| `reviews/V3-RESEARCH-ARCH-001-R43-POSTGRES-DDL-INITIAL-PROFILE-DRAFT.md` | `22ddf434e5bf1cd415fd9f0e373eaac1154ad7c4` |
| `reviews/V3-RESEARCH-ARCH-001-R63-C1-INDEPENDENT-REVIEW.md` | `348edb3c0e28bad778101df55b25d4d0b2c88985` |


Reading coverage, stated honestly: the full R64 proposal, the full task file, DL-072, the DECISION_LOG entries DL-034, DL-036, DL-044 and DL-063–DL-070 (printed in full except that two long cells were cut by the output limit after their key clauses), F4 and F5 in full, F1 from step 4b to the end plus its header, the F6 header, the fixture tables and functions relevant to F2/F3 (kind contract, slot, slot-parent, attempt, attempt transition, generation, incident, slot event, generation transition, parent, restore barrier, idempotency, guard/trigger functions and attachments), R43 §7.4 and §7.6–§7.7, R20 §§2–3, 6.2, 18 and R18 lines on completeness/seams, and the R63-C1 independent review headings and verdict. R63-C1's report and the F1 test files were not re-read in full; their relevant content is the F1 source and the review verdict.

## Evidence
- The contract itself: `reviews/V3-RESEARCH-ARCH-001-R65-F2-F3-SUCCESSOR-CONTRACT.md`, with every clause marked as traced (T), source-derived (S), or NOT DECIDED.
- Key source evidence by file: the schema (`artifact_generation`, `artifact_parent`, `artifact_slot_parent`, `artifact_kind_contract`, projection guard and deferred triggers) in `sql/r56c2_f4_fixture_b_tables_functions.sql`; the F4 lock/fence pattern and the reservation "RUNNING → SUCCEEDED is written only inside F3/F3R" in `sql/rss_transition_artifact_attempt.sql`; F5's own P0 and attempt-closure behavior in `sql/rss_open_conflict.sql`; F1 replay and FINALIZED reuse in `sql/rss_reserve_artifact_attempt.sql` steps 9–10.

## Discovered defects
None in accepted decisions or sources that require a correction by this task. Findings for the Owner and reviewer (details in the contract):
1. **No persisted kind-level format/completeness/scope/seam allow-list.** `artifact_kind_contract` holds only `stage_bearing`, `supports_incremental`, the incremental contract version/digest/alg, `spec_binding`, `may_be_outcome_evidence`. F2's R64 requirement to validate format/completeness/scope/seam/payload "against the kind contract" can be met only for `supports_incremental` (R18 §13.3). Everything else is NOT DECIDED (O-2, O-5, O-6).
2. **Ambiguity of the F2 "different digest" reference** between the narrow R43 reading and the broad R20 §3 / R18 reading (O-1). The two readings differ materially (whether a DRAFT left by an aborted attempt triggers a hold).
3. **F5 inline call after F2 writes.** F5's own P0 can return `REJECTED_RESTORE_BARRIER` after F2 inserted rows; a plain return would commit the DRAFT without the hold. The contract requires F2 to raise a class-23 error in that case (§13.2). F3 is not affected.
4. **Reachability.** Through F1/F2/F3/F4 no state exists where F3 sees an existing FINALIZED generation while finalizing a RUNNING attempt, so F3's `REUSED_FINALIZED`, different-digest and unique-index branches are defensive and need injected state to test. The existing fixture helper `sql/r59_f5_fixture_helpers.sql` already shows a state-injection pattern for generations.
5. **No F2/F3 callers or producers exist** outside documents (counts above).
6. **Replay fidelity.** F2 replay reports current persisted truth, not a recorded first answer (O-8).
7. **No dedicated "no such generation" code** for F3 (O-7).
8. **`recovers_generation_id` is "provisional (P-17)"** in the schema; the recovery clauses use it as-is and state that F8/F9 (which create QUARANTINED rows) are not in RS-0.

## Outstanding risks
- O-1 … O-8 in the contract §16 are undecided; the behaviors named there cannot be implemented as final.
- Nothing in the contract has been parsed or executed; F2/F3 sources do not exist.
- The READ COMMITTED assumption and the payload-owner index race behavior (global index across slots) are NOT VERIFIED by any run.
- The contract was not independently reviewed.
- The adapter-side publication guarantees of R20 (no-replace rename, fsync, read-back) are NOT VERIFIED on any host; F2 only records the caller's assertion.
- F1 remains subject to its own acceptance status (independent review PASS WITH LIMITATIONS).

## Recommended next step
Have the Owner decide O-1 (the reference set for same-key/different-digest) and O-2 (the format-contract source), since they gate the F2 validation and conflict clauses, then issue a scoped F2/F3 implementation task under DL-063 for the clauses that are final.
