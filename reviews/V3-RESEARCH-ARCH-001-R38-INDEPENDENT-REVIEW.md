# V3-RESEARCH-ARCH-001-R38 — Independent review

**Review status:** FAIL — REVISION REQUIRED  
**Review date:** 2026-12-24  
**Reviewed commit:** 0f1af855cae497661f7a95c2221ed8168322f83c  
**Execution-start HEAD:** 753f19010c23b379badc91b0c995d6862b41ba07  
**Review branch:** review/V3-RESEARCH-ARCH-001-R38-independent-review

## 1. Executive result

R38 materially improves R37. It explicitly separates declarative constraints, candidate PL/pgSQL and contract-only writer functions; the SPEC binding, slot-level parent identity, canonicalizer trust boundary, idempotency shape and local restore-audit boundary are substantially clearer. The R37 findings R37-R02 through R37-R11 are largely addressed at the design-contract level, with the qualifications below.

However, the critical supersession path is still unreachable through the specified reservation protocol. F3R describes a safe ordered transaction once a replacement DRAFT and current attempt exist, but F1 refuses to create that attempt whenever a FINALIZED generation already exists. Therefore the exact state required by F3R cannot be produced through the defined API. This leaves R37-R01 unresolved at the end-to-end protocol level.

There is also a contradiction in the P-29 different-digest recovery conflict path, and the candidate check_slot_state guard has an apparent deterministic bytea decoding failure not listed among its known weaknesses. The design is not ready to pass independent review.

**Verdict: FAIL — REVISION REQUIRED.** This does not reject the overall PostgreSQL metadata-store direction or the corrected relation model. It requires a bounded R39 correction.

## 2. Independently verified repository facts

- Repository: SpartanLarva/Pi-Shadow-V3.
- R38 task branch HEAD is exactly 0f1af855cae497661f7a95c2221ed8168322f83c.
- Compare from the stated execution-start HEAD 753f19010c23b379badc91b0c995d6862b41ba07 reports one commit ahead, zero behind, and exactly two added files:
  - reviews/V3-RESEARCH-ARCH-001-R38-POSTGRES-DDL-CORRECTED-DRAFT.md
  - handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R38-REPORT.md
- The draft explicitly states PROPOSED — NOT APPROVED; NOT EXECUTED.
- main remains 44d82124b77f7e29da50e5b936c2f664dfe47c6e.
- development/v3-build remains 53e63f9bfcfd5bea0061885a1238e953abba37ad.
- Claude's report states SQL, database, Lab, runtime and Production checks were NOT RUN. This is consistent with the design-only task. Pre-commit/privacy-scan outcomes are implementer-reported, not independently rerun.

## 3. Findings

### R38-R01 — CRITICAL: F3R supersession is unreachable because F1 never reserves a replacement attempt

**Locations:** Draft §7.5 F1, especially step 10 (lines 1103–1106); §7.8 F3R (lines 1151–1180); §8.1.

F3R's ordered transaction is internally coherent with the partial unique index if a new current RUNNING attempt and its DRAFT generation already exist alongside the old FINALIZED generation. The protocol does not provide a way to create that state:

1. F1 step 10 says that if any FINALIZED generation exists, it inserts an idempotency result REUSED_FINALIZED_GENERATION and returns. It does not create a new attempt or advance the fence.
2. F2 requires an artifact attempt that is already current and RUNNING.
3. F3R requires the new generation to belong to that current RUNNING attempt.
4. Therefore, after a FINALIZED generation exists, no defined F1 call can create the new attempt required by F3R. A previous attempt cannot be used because it is terminal/non-current and cannot satisfy F3R's current-fence preconditions.

This is not repaired by the step ordering in F3R. The transaction is safe but its preconditions are unreachable under the same draft's public writer protocol. Consequently, R37-R01 is not resolved end-to-end.

**Required correction:** add an explicit, tightly gated replacement-reservation path that can reserve a new fence and create a replacement attempt/DRAFT despite an existing FINALIZED generation, but only when the caller explicitly requests the permitted P-26 same-content replacement and the slot is OPEN. Normal reuse precedence must remain unchanged for ordinary requests. Define idempotency, concurrent replacement, same/different digest, failure/retry and fencing behavior. Alternatively, if the Owner has not approved any replacement semantics, leave supersession unavailable and mark the path blocked pending an Owner decision; do not claim R37-R01 resolved. Do not silently weaken R20 §4.1 normal finalized-reuse precedence.

### R38-R02 — HIGH: P-29 different-digest recovery conflict cannot satisfy the incident FK/check before the new generation exists

**Locations:** Draft §7.6 F2 step 6 (lines 1126–1133); §6.4 incident constraints (lines 583–596); §7.9 F5 (lines 1182–1197); P-29.

F2 says that when a recovery replacement has a different digest, it is routed to F5 as CONTENT_DIGEST_MISMATCH before inserting the new generation. But artifact_conflict_incident requires both observed_generation_id and reference_generation_id for that reason code, and both are foreign keys to existing artifact_generation rows. The proposed replacement has no generation ID yet, because F2 has not inserted it. The F5 path therefore cannot record the described incident as specified.

**Required correction:** define a transaction order and incident model that can satisfy the existing constraints. Options include inserting a DRAFT generation before opening the conflict (within the same transaction, with a clear committed disposition), or using a distinct recovery-mismatch incident form that does not falsely require two generation IDs. Preserve append-only history and the fail-closed slot hold. Keep the substantive Owner decision on whether a different-digest recovery replacement is permitted unresolved; this finding concerns only the consistency of the conservative conflict path.

### R38-R03 — MEDIUM: candidate check_slot_state decodes a bytea textual form as raw hex before replacing it with NEW.artifact_key

**Location:** Draft §7.1 rss.check_slot_state(), lines 940–948.

The declaration initializes v_key using decode(to_jsonb(NEW) ->> 'artifact_key', 'hex'). PostgreSQL's textual output for a bytea value is normally the \\x... hex format, not a bare hex string accepted by decode(..., 'hex'). The function then assigns NEW.artifact_key to v_key in the next statement, but that cannot help if the declaration's initializer already raises an invalid-hex error. The function is attached to deferred triggers for both artifact_slot_event and artifact_publication_slot.

The document already marks the candidate guard code NOT PARSED / NOT EXECUTED, so this does not imply a runtime test was missed. It is an additional static defect in the proposed candidate body, beyond the two generic NEW-column weaknesses listed in §7.1.

**Required correction:** remove the unnecessary JSON/decode initializer and use the typed NEW.artifact_key directly, or provide a correct per-table trigger argument strategy. Update the known-weakness list and keep the function explicitly NOT PARSED / NOT EXECUTED.

### R38-R04 — MEDIUM: F1 normal finalized-reuse precedence needs an explicit distinction from authorized replacement intent

**Location:** Draft §7.5 F1 steps 9–12 and §7.8 P-26.

The draft correctly preserves R20 §4.1 for ordinary identical requests: an eligible FINALIZED generation wins over an active DRAFT and is reused. But P-26 introduces a distinct replacement intent while the F1 signature has no operation/mode parameter or other trusted indication that a caller is requesting a same-content replacement. Without a defined distinction, the protocol cannot know when to preserve normal reuse and when to enter the replacement path.

This is part of R38-R01 but should be specified separately to avoid accidentally turning every request for an already-finalized key into a new attempt.

**Required correction:** define an explicit replacement-intent contract and idempotency scope/result semantics, including who/what may request it and which exact predicates are checked. Do not add a generic caller-controlled bypass of finalized reuse.

## 4. Positive findings and accepted corrections

- The 25-relation map is coherent as a proposed expansion; adding artifact_slot_parent is a reasonable way to separate identity-level parent inputs from generation-level resolved parent generations.
- R38 correctly states that equality between the structured parent list and opaque canonical request bytes is a trusted-canonicalizer obligation, not a database-enforced fact.
- SPEC-binding is represented consistently across kind contract, slot and artifact attempt; SPEC-bound research execution mismatch is prevented by composite FKs and F1 checks.
- Outcome evidence's declarative digest/SPEC ties and the contract-only checks for current FINALIZED/OPEN/barrier/kind/stage eligibility are clearly separated. The contract-only status is accurately marked as an implementation blocker.
- The P-20 permanent one-adopter index is withdrawn; retry semantics are no longer permanently blocked by that index.
- Cycle freeze is aligned with R16's first-evaluation boundary as represented by first disposition, with same-transaction freezing and the remaining procedural/function constraints disclosed.
- R20 recovery-link provenance is corrected; the exact column shape remains provisional.
- Public incident references are generated by the database and public views expose only allow-listed fields. The draft no longer overclaims what opaque_ref proves.
- P-13 requester identity remains separate from the artifact attempt's single research-execution parent, preserving DL-040.
- The three restore-barrier relations remain local audit/gating only; no external journal or recoverability projection is introduced.
- R38 explicitly marks function bodies and deferred completeness checks as implementation blockers and does not present the design as implementation-ready.

## 5. Owner-reserved matters

The following must remain proposals, not decisions:

- P-26: identical-content-only supersession and the reason allow-list. The logical sources identify SUPERSEDED as a terminal state with a linked successor but do not, in the reviewed passages, settle the full admissibility policy. R38 labels this as a proposal; preserve that status.
- P-26b: spec_binding addition to kind contract.
- P-27: outcome-evidence eligibility flags and stage compatibility rules.
- P-29: whether recovery replacement may have a different digest.
- P-31: identity-level slot-parent relation.
- P-32: cycle-header amendment audit relation.
- Role assignment, tamper-evidence, leases/takeover, journal physical format, migration and deployment remain out of scope.

No Owner approval is inferred from this review.

## 6. Required next step

R39 should be a bounded, append-only design correction:

1. Resolve the F1/F3R reachability contradiction without changing ordinary R20 §4.1 finalized-reuse precedence.
2. Specify explicit replacement intent, authorization boundary, idempotency and retry/concurrency behavior, or leave supersession explicitly blocked pending Owner disposition.
3. Make the P-29 different-digest recovery conflict path satisfiable under the incident schema and transaction order, without deciding whether such recovery is allowed.
4. Correct the check_slot_state candidate function and update the static known-weakness statement.
5. Preserve all accurate NOT RUN / implementation-blocker labels; no SQL parsing/execution, database, Lab, runtime or Production activity.

**Final verdict: FAIL — REVISION REQUIRED.** R38 is a substantial improvement, but the supersession path it claims to resolve still cannot be reached through its own F1 reservation protocol.
