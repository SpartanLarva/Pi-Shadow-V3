# V3-RESEARCH-ARCH-001-R63-C1 — Independent review

**Review status:** PASS WITH LIMITATIONS  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R63-C1-f1-contract-correction`  
**Reviewed tip:** `5b5f87ac2565e4f09dc1c002833e48795452811c`  
**Implementation commit:** `204ec50520891c884c923d0659327e0baa542996`  
**Evidence/report commit:** `5b5f87ac2565e4f09dc1c002833e48795452811c`  
**Base:** `382b10291433b8a9e4d1d373fa67ec52294abded`

## 1. Scope and repository comparison

The task branch was compared directly with its stated start HEAD. It is two commits ahead, zero behind. Exactly seven paths changed:

- Added: `evidence/R63-C1/R63-C1_harness_stdout_transcription.txt`
- Added: `evidence/R63-C1/R63-C1_offline_mutation_results.txt`
- Added: `evidence/R63-C1/R63-C1_run_record.txt`
- Added: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R63-C1-REPORT.md`
- Modified: `sql/r63_f1_pg_lab_harness.py`
- Modified: `sql/rss_reserve_artifact_attempt.sql`
- Modified: `sql/test_rss_reserve_artifact_attempt.py`

No schema, F4/F5/F6 source, unrelated harness, decision, current-state or queue file was changed in the task branch. Current refs observed during review: `main` = `3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281`; `development/v3-build` = `53e63f9bfcfd5bea0061885a1238e953abba37ad`. Both are unchanged from the values supplied in the task report.

## 2. Contract review

### R63-C1-IR-01 — parent argument validation

**PASS.** The function retains `rss.barrier_open()` as the first executable statement. It then preserves the existing early key-digest, kind-contract, requester and SPEC checks. The new validation block follows those checks and precedes every persistent write and row lock.

The block explicitly raises SQLSTATE 22023 for all eight named cases:

1. NULL parent argument;
2. non-array argument;
3. non-object array element;
4. missing or extra object field;
5. non-text field value;
6. invalid role text;
7. invalid parent artifact key encoding;
8. invalid parent content digest encoding.

The predicates guard all subsequent `jsonb_array_elements`, `jsonb_array_length` and `decode` uses. A syntactically valid but nonexistent or non-finalized parent continues to return `REJECTED_PARENT_NOT_FINALIZED`, not 22023. The role expression matches the `rss.opaque_ref` domain expression in the retained R56-C2 fixture. The source adds no generic exception handler and does not relabel unrelated errors.

### R63-C1-IR-02 — validation order

**PASS; no Owner clarification is required.** The task file itself explicitly says to preserve P0 and the existing key/kind/requester/SPEC checks, then validate parent JSON shape, before any write or slot lock. The implemented step 4b follows that sequence. DL-070 requires the malformed-parent checks to occur after P0 and before any persistent write; it does not require them to precede the existing early business rejections.

Consequently, a barrier-open request with malformed parents returns `REJECTED_RESTORE_BARRIER`; a request with an earlier key/kind/requester/SPEC defect and malformed parents returns the earlier business rejection. This preserves existing precedence and is consistent with the accepted task and DL-070. The ordering note in Claude's report is a justified interpretation, not an unresolved blocker.

### R63-C1-IR-03 — sequential idempotency mismatch

**PASS.** For a key with no existing slot, the function validates the parent syntax and persisted parent finalization, then performs a read-only lookup of the `ARTIFACT_RESERVE` idempotency key before inserting the slot or slot-parent rows. A different canonical request returns `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST` with result-code-only fields and no new slot, parent, attempt, transition, idempotency, incident or event row.

The existing-slot path retains identity comparison before active-hold refusal and idempotency replay. The existing unique idempotency constraint remains the concurrent-race authority; the task did not add a lock or persistence object. The reported Y04 case exercises the concurrent same-key/different-request class-23 failure and checks that the losing transaction's slot, parent and attempt writes are not visible.

### R63-C1-IR-04 — result mapping and lifecycle

**PASS.** The return expressions match DL-070's result-code and `rss.op_result` field mapping: ordinary refusals return only `result_code`; conflict hold returns its incident ID; finalized reuse returns its generation ID; reservation/attach return attempt ID and fence; replay preserves the recorded result and adds the finalized generation ID when present; `detail_code` remains NULL.

Existing-slot identity conflict still calls F5, and the active-hold check remains ahead of idempotency handling. Finalized reuse, attach and new-attempt paths preserve the initial-profile constraints. No replacement/takeover behavior was introduced.

## 3. Test and Lab evidence

The published report records the same five-file offline pytest command before and after the correction:

- baseline: 103 passed;
- after correction: 111 passed;
- mutation checks: 29/29 caught.

The published Lab evidence records the existing V3-only PostgreSQL 18.7 database, socket-only, synthetic-data run:

- 179 entries: 175 PASS, 0 FAIL, 1 NOT EXERCISED, 3 OBSERVED;
- IC09 is explicitly unreachable without a SHA-256 collision;
- X04/X05 are observed native errors outside DL-070;
- catalog digest differs in exactly the F1 function entry;
- F1 owner, SECURITY DEFINER, pinned configuration and ACL are reported unchanged;
- the cluster is reported stopped after the run;
- no cleanup or deletion is reported.

**Evidence qualification:** I reviewed the committed source, tests, harness, report, sanitized run record, mutation transcription and harness transcription. I did not independently execute pytest or the Lab harness. Raw host captures, raw result JSON and the runner remain host-only; their hashes and sanitized transcriptions are in the repository. Therefore the numerical test/Lab results and final host state remain Claude-reported evidence, not independently reproduced measurements. This is the principal limitation and is disclosed rather than treated as a blocker to the source/contract review.

## 4. Non-blocking documentation finding

**R63-C1-IR-05 — stale source-header authority wording.** The implementation source's header at lines 4–7 and 22–23 still says that result-code names, result-field population and parent byte encoding come only from the R50-C1 implementation reference. That statement became stale when the Owner accepted DL-070, which now normatively specifies those behaviors. The executable source conforms to DL-070, but the header should be updated to cite DL-070 as the authority and describe R50-C1 §7.5 as an implementation reference only. This is documentation/traceability only; it does not alter runtime behavior or invalidate the reviewed implementation. Track a small comment-only correction and do not rerun Lab solely for that correction.

## 5. Verdict and disposition

**PASS WITH LIMITATIONS.** No blocking F1 source/contract defect was found against DL-070 or the R63-C1 acceptance criteria. The reported offline and Lab measurements are accepted with the evidence limitation above, not claimed as independently reproduced.

- F1 may be treated as accepted at the contract/source level under DL-070, with the stale source-header wording retained as a non-blocking documentation correction.
- The original R63 item 130 and correction item 132 can be closed as **DONE WITH DEVIATIONS — PASS WITH LIMITATIONS**.
- F2/F3 may proceed as separately scoped contract work; they must consume the DL-070 F1 API and must not infer unapproved semantics from R50-C1 alone.
- The synthetic Lab result is mechanics/integration evidence only. Under DL-071, synthetic data is not operational research evidence; the mandatory later milestone using real data collected by Pi Shadow V3 remains separate.
- No Production approval, deployment, guarded-data read, new Lab scope or real-data loader/configuration authorization is implied. Human Approval and `approve.py` remain the only Production gate.

