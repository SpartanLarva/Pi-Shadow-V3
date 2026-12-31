# V3-RESEARCH-ARCH-001-R65 — Independent review of F2/F3 successor contract

**Review status:** BLOCKED — REVISION REQUIRED; Owner decisions pending  
**Reviewed task commit:** `7b2a75dfa7d8d5dca47dc4b2439f3183a2be396a`  
**Task start HEAD:** `efcf016852ab2dd95507cbc45d3a389aeb5a9c5f`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R65-independent-review`  
**Authority:** DL-072; DL-034; DL-036; DL-044; DL-063–DL-071; accepted R18/R20; R64 proposal.  
**Scope:** source/contract/documentation review only. No SQL parse/execute, database/Lab access, tests or mutations were run.

## 1. Change-set verification

GitHub compare from the exact task start HEAD to the reported task commit returns:

- 1 commit ahead, 0 behind;
- exactly two added files and no modifications/deletions:
  - `reviews/V3-RESEARCH-ARCH-001-R65-F2-F3-SUCCESSOR-CONTRACT.md` (545 lines);
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R65-REPORT.md` (88 lines).
- Both files are on the R65 task branch. The reviewed contract blob is `daac59d49493b1210ddf1f744f31e59c2dde41f1`; report blob is `d962f34fd926a081d2a6c955b5195862f311911a`.

This matches the bounded documentation-only task. Claude's report accurately says no tests, SQL parse/execute, database or Lab action occurred. Its source-search counts and privacy scan are reported by Claude; they were not independently rerun in this review.

## 2. Positive findings

1. **D3-P-A signatures:** the F2/F3 signatures are carried forward from R64/DL-072 without an identified source/domain conflict in the cited fixture.
2. **P0 and argument taxonomy:** F2/F3 place `rss.barrier_open()` first; named argument-only invalid values are distinguished from state-dependent business refusals and persisted-data integrity faults in line with DL-063–DL-066.
3. **Parent lineage:** ordinal mapping from the F1 immutable `artifact_slot_parent` rows to F2 `artifact_parent` rows is coherent with the composite foreign keys. Rechecking FINALIZED parent state at F2/F3 is justified.
4. **F2 replay:** the proposed compared request fields are present in `artifact_generation`, `artifact_parent` or the referenced attempt, so the no-schema-change feasibility claim is plausible. The report correctly discloses that current-state replay is not literal first-response replay.
5. **F3 transition ownership:** assigning RUNNING→SUCCEEDED and DRAFT→FINALIZED to F3 matches the F4 source reservation. The reachability warning for defensive FINALIZED-existing branches is useful and should remain explicit in future tests.
6. **R20 payload boundary:** PostgreSQL does not read payload bytes; the caller/adapter publication and read-back responsibility is correctly distinguished from what F2 can attest.
7. **R43 treatment:** the contract generally labels R43 as reference-only and does not claim it is accepted DDL.
8. **Scope discipline:** no implementation, DDL, database, Lab, real-data or Production activity is claimed or authorized.

## 3. Blocking finding R65-IR-01 — F2 nested F5 barrier result is misclassified

**Location:** successor contract §§3.2, 13.2 and case F2-D-03.

The contract observes that F2 may insert its DRAFT generation/parent rows before calling F5, and F5 performs its own P0 barrier check. If F5 returns `REJECTED_RESTORE_BARRIER`, simply returning that result from F2 would commit the earlier F2 writes. This atomicity concern is valid.

However, the proposed remedy — raise SQLSTATE `23000` and expose an integrity-constraint exception — is not supported by DL-064–DL-066. The condition is a concurrent restore-barrier state, not a malformed argument or persisted-entity/history integrity violation. It is also inconsistent with the P0 public result contract: an open barrier is required to yield `REJECTED_RESTORE_BARRIER`, not a class-23 error.

**Required correction:** specify an atomic rollback boundary for the F2 write + F5 call that, if F5 returns `REJECTED_RESTORE_BARRIER`, rolls back the complete F2/F5 sub-operation and returns `REJECTED_RESTORE_BARRIER` to the caller. A narrowly scoped PL/pgSQL exception sub-block with a private sentinel and exact handler is one possible implementation technique; it must not become a generic exception conversion and must be independently reviewed. Do not label the barrier race as a data-integrity violation. If the implementer believes another mechanism is required, provide direct PostgreSQL semantics/evidence before changing the classification.

This is a blocking contract defect. No F2 implementation task should be issued against §13.2 as currently written.

## 4. Owner-reserved contract decisions

R65 correctly surfaced gaps rather than inventing schema policy. The following items remain Owner-pending. Recommendations below are review proposals, not decisions.

### O-1 — reference generation for same-key/different-digest

**Recommendation: Option B**, compare the candidate against every other persisted generation of the same `artifact_key`, regardless of generation state, and enter F5 conflict hold if any has a different content digest. Use a deterministic existing generation as the F5 reference (smallest `artifact_generation_id` is the proposed stable selection); if historical data contains multiple distinct digests, the conflict still must not be suppressed.

R20 §3 describes the conflict at the artifact-key identity boundary and requires preservation of both attempt/payload generations. R18 §2.2 says the same semantic request producing different bytes is a conflict/anomaly. A DRAFT generation registered by F2 is not a consumer-reusable artifact, but F2 is called only after the caller's payload publication/read-back; its recorded digest is still evidence of the bytes produced by that attempt. Excluding a prior DRAFT would allow nondeterministic retries to proceed without surfacing the exact anomaly R18/R20 intend to preserve. Option A rests on R43 reference-only wording and makes ordinary first-attempt differences invisible.

### O-2 — format-contract validation source

**Recommendation: Option C, with a strict evidence condition:** the already-authorized trusted publication adapter/caller must validate the format contract id/version against the actual artifact-kind contract before invoking F2; F2 records the validated assertion. Do not add a schema allow-list under this decision. If no existing trusted adapter or verifiable contract source can be identified, the format-validation part remains blocked; do not silently downgrade it to unvalidated caller input or invent a new registry.

The current `artifact_kind_contract` source has no format allow-list. The repository search in the R65 report also found no F2/F3 callers. Therefore Option C is a contract direction, not evidence that the required adapter already exists.

### O-3 — payload-owner unique index

**Recommendation: retain the native SQLSTATE 23505 unique violation** from `artifact_generation_payload_owner_ux`; do not add a business result code. This is a genuine persisted uniqueness constraint and fits DL-064's class-23 integrity category. The index is global across keys, so its semantics must be called out in tests and error documentation.

### O-4 — recovery-link rules

**Recommendation:** follow R20 §6.2: a generation created to recover a restore-quarantined generation must carry an explicit `recovers_generation_id` link. The target must be same-slot and restore-quarantined with the corresponding restore operation lineage. Do not select a target using timestamps or “most recent” heuristics. If multiple unresolved restore-quarantined targets exist and the single link field cannot express the intended lineage unambiguously, fail closed and surface the exact ambiguity for Owner resolution. Keep non-restore quarantine outside this recovery path unless separately decided. A single target should not be recovered by multiple successor generations unless the Owner explicitly allows it.

This is the recommended interpretation of R20 §6.2 and DL-044; the multiplicity details are not fully settled by those sources.

### O-5 — scope interval

**Recommendation:** do not invent universal NULL/empty/unbounded rules. Keep the per-kind scope predicate NOT DECIDED until an accepted kind contract/source defines it. Recording the supplied range is not equivalent to validating it. This remains a blocker for claiming complete kind-level validation, even if a bounded mechanics-only writer can record it.

### O-6 — seam policy version

**Recommendation:** do not assume `seam_policy_version = incremental_contract_version`; they are distinct fields and R18 requires a versioned incremental contract without explicitly equating the identifiers. Validate compatibility against the actual per-kind incremental contract when such a trusted source exists. Until then, record both values and mark semantic compatibility NOT VERIFIED; do not claim a complete validation.

### O-7 — unknown generation id in F3

**Recommendation:** map missing/NULL generation id to the already accepted `REJECTED_NO_SUCH_ATTEMPT` code for the initial profile. DL-072 accepts the proposed result-code set; adding a dedicated code would require a new Owner decision and successor to DL-072. Document the slightly awkward code name.

### O-8 — F2 replay fidelity

**Recommendation:** accept current-persisted-truth replay as proposed in R65, not a stored first-response replay. DL-072 requires same immutable request to replay without writes; it does not explicitly require preservation of the first response as DL-070 does for F1. Do not add a column/table or idempotency record for F2. The response may therefore reflect later state (for example CONFLICT_HOLD) and that limitation must remain explicit.

### F2/F3 result-field mapping

R65 proposes the conservative DL-070 pattern for ordinary refusals and returns IDs on success/conflict. This is reasonable, but R64/DL-072 did not fix the exact `rss.op_result` field mapping for F2/F3. Owner acceptance is required before implementation. Recommendation: refusals return only `result_code`; `REGISTERED`/`FINALIZED` return attempt id, generation id and the attempt fence; `REUSED_FINALIZED` returns attempt id and existing finalized generation id; `CONFLICT_HOLD` returns attempt id, candidate generation id and incident id; `detail_code` remains NULL.

## 5. Overall verdict and next gate

**Verdict: BLOCKED — REVISION REQUIRED; OWNER DECISIONS PENDING.**

R65 is a strong and useful traceability package, and the task's documentation/evidence deliverables are complete. It is not yet an implementation-ready accepted contract. The blocking items are:

1. Correct R65-IR-01 so the nested F5 barrier race rolls back F2's writes and returns the P0 barrier result without misusing SQLSTATE 23000.
2. Obtain Owner decisions on O-1 and O-2 before implementing reference selection or format validation.
3. Record Owner dispositions for O-3–O-8 and the F2/F3 result-field mapping; keep O-5/O-6 explicitly blocked if no accepted per-kind source exists.

No F2/F3 code, SQL, DDL, test, database or Lab task is authorized by this review. Once the Owner decisions are recorded, issue a narrow documentation correction for R65-IR-01 and then independently review the final contract before implementation.

