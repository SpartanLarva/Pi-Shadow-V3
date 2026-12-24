# V3-RESEARCH-ARCH-001-R40 — Independent review

**Review status:** FAIL — REVISION REQUIRED  
**Review date:** 2026-12-25  
**Reviewed task commit:** 7fe5ff76c8ec0c61432a9b82c427047d7387c9ef  
**Execution-start HEAD:** 624c2ec961cea21c00d92ed2795b6aab15a5f564  
**Review branch:** review/V3-RESEARCH-ARCH-001-R40-independent-review

## 1. Executive result

R40 makes substantial, well-targeted corrections. The replacement-operation request (ROR) is separated from the artifact slot request; its five semantic fields are represented in a versioned, length-prefixed encoding; replacement idempotency rows persist the operation bytes and typed intent; the composite FK ties those typed fields to the attempt; active-attempt attachment compares all four immutable intent fields. The replacement-scope CHECK now explicitly rejects NULL result kinds, the additional generation CHECK is NULL-safe, F1R/F3R grants are consistently withheld, and the target-loss path now has an explicit, append-only F4 abort before ordinary F1 can reserve again.

However, the R40 F1R algorithm checks the idempotency key and returns a replayed result **before validating the current caller's research attempt**. The requester ID is deliberately excluded from the ROR, but requester eligibility/SPEC validation is then placed after the replay return. A caller can therefore replay an existing replacement key using a nonexistent, terminal, or SPEC-incompatible research attempt and receive the prior artifact attempt/fence without passing the requester rule. This contradicts the F1 rule that applies the requester check to every requester, including attachers, and the stated F1R requester rule. It is a material correctness/access-boundary defect, not merely an audit nuance.

The ROR encoding also needs one small deterministic clarification: “the 16 raw octets” of a UUID must specify the canonical byte order/serialization used by the builder (for example, PostgreSQL's UUID send representation / RFC UUID network byte order), rather than leave the exact byte mapping implicit.

**Verdict: FAIL — REVISION REQUIRED.** R40 resolves the four R39 findings at the design-contract level, but requester validation must be moved ahead of same-key replay (or otherwise explicitly enforced for every call) before the replacement idempotency contract is accepted.

## 2. Independently verified repository facts

- Repository: SpartanLarva/Pi-Shadow-V3.
- R40 task branch HEAD is exactly 7fe5ff76c8ec0c61432a9b82c427047d7387c9ef.
- Compare from execution-start HEAD 624c2ec961cea21c00d92ed2795b6aab15a5f564 reports one commit ahead, zero behind, and exactly two added files:
  - handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R40-REPORT.md
  - reviews/V3-RESEARCH-ARCH-001-R40-POSTGRES-DDL-REPLACEMENT-IDEMPOTENCY-CORRECTED-DRAFT.md
- Draft status is PROPOSED — NOT APPROVED; NOT EXECUTED.
- main remains 44d82124b77f7e29da50e5b936c2f664dfe47c6e.
- development/v3-build remains 53e63f9bfcfd5bea0061885a1238e953abba37ad.
- SQL, PostgreSQL, Lab, runtime and Production checks are NOT RUN, consistent with the design-only task. Privacy scan, pre-commit and local diff review are implementer-reported, not independently rerun.

## 3. Findings

### R40-R01 — HIGH: same-key replay bypasses requester eligibility and SPEC binding

**Location:** §7.5R F1R algorithm, steps 6–7; compare F1 §7.5 step 4.

F1R step 6 looks up the replacement idempotency key and, when ROR bytes match, returns the recorded result. Only step 7 then checks that p_research_attempt_id exists, is in CREATED/RUNNING, and has the required SPEC binding.

Because p_research_attempt_id is deliberately excluded from the ROR, it is not compared by step 6. Because the replay returns immediately, step 7 is never reached. A concrete counterexample is an existing replacement key replayed with:
- a nonexistent research-attempt UUID;
- a research attempt whose latest state is terminal;
- a research attempt bound to a different SPEC from the slot.

All three can receive the recorded artifact attempt/fence without passing the requester rule. The same issue exists if a different requester replays the key; R40 explicitly says that replay requester is not recorded, but does not say it is still validated.

This contradicts F1 §7.5 step 4, which states that the requester rule applies to every requester, including one that only attaches. F1R §7.5R step 7 calls itself the same requester rule as F1. The fact that the ROR excludes requester identity does not require skipping eligibility validation.

**Required correction:** validate the current call's requester existence, CREATED/RUNNING state and SPEC compatibility before returning any idempotency replay. Keep p_research_attempt_id excluded from the ROR if P-13 requires that; identity exclusion and eligibility validation are separate concerns. State explicitly whether a replay by the original requester after that requester becomes terminal is rejected (consistent with F1) or whether an independently justified replay exception exists. Do not silently allow arbitrary requesters to retrieve a replacement attempt/fence. If audit recording of later same-key replay requesters is intentionally impossible under the immutable one-row key model, keep that limitation explicit; it does not remove the validation requirement.

### R40-R02 — LOW: UUID byte serialization in ROR needs an exact canonical definition

**Location:** §7.5R, “Replacement-operation request (ROR)” encoding, frame 3; IB-17.

Frame 3 is defined as “the 16 raw octets” of p_target_generation_id, but the exact mapping from the PostgreSQL UUID value to those 16 octets is not named. For a canonical, reproducible encoding, specify the UUID byte order/representation explicitly (for example, the standard RFC UUID network-order bytes, and the exact PostgreSQL primitive/operation used by the builder). This is a narrow specification clarification; it does not undermine the overall length-prefixed framing design.

## 4. Positive findings and accepted corrections

- **R39-R01:** The ROR is a separate replacement-operation identity; artifact slot bytes are verified separately and the slot key is bound into the ROR. Target, reason, authority reference and actor reference are all encoded. Same-key changed-intent replay is rejected; different-key attach requires equality of all four immutable intent fields.
- The six-column UNIQUE and composite FK provide a declarative backstop tying replacement idempotency typed intent columns to the exact attempt. Ordinary-scope rows skip this FK under MATCH SIMPLE while replacement rows require all intent fields non-NULL.
- The ROR excludes only the requester field and explains the P-13/DL-040 provenance distinction. The exclusion is acceptable; the bypass caused by check ordering is not.
- **R39-R02:** replacement-scope CHECK explicitly rejects NULL artifact_result_kind; other result-kind constraints are reviewed for three-valued logic. R40-N01 makes the finalized COMPOSED seam predicate NULL-safe; the draft explains that a sibling CHECK already masked the behavior.
- **R39-R03:** F1R/F3R catalogue, headings, §7.0 and grants agree that neither function is granted pending P-26/P-33.
- **R39-R04:** target loss now leads to explicit F4 ABORTED / REPLACEMENT_TARGET_LOST, then ordinary F1 reservation; N remains an orphan DRAFT with lineage preserved. The vanished-holder availability gap is accurately retained under P-19.
- F1's new REJECTED_ACTIVE_REPLACEMENT_ATTEMPT behavior is justified: ordinary callers must not be handed a replacement attempt that F3 cannot finalize.
- F4's own-fence → terminal replay → edge-check ordering is coherent with allowing idempotent terminal replay after a newer attempt is reserved; closing attempts during conflict hold prevents a hold from stranding a current attempt.
- P-26, P-29 and P-33 remain Owner-reserved. No role, authority policy or production permission was invented.
- R20 §4.1 ordinary finalized reuse, DL-040 single-parent lineage, append-only history and the one-FINALIZED index remain intact.
- All function bodies and the ROR builder remain explicitly unimplemented blockers. No claim of SQL/runtime validation is made.

## 5. Owner-reserved matters

No Owner decision is inferred.
- **P-26:** whether identical-content replacement/supersession is permitted and the allowed scope/reasons.
- **P-29:** whether a different-digest recovery replacement may ever be accepted.
- **P-33:** who may request replacement and what authority evidence must mean.
- **P-19:** lease/takeover for a vanished fence holder.
- R40's open question on re-finalizing identical content after the old generation is quarantined/invalidated remains unresolved.

## 6. Required next step

R41 should be a bounded append-only correction:
1. Move requester existence/state/SPEC validation ahead of F1R same-key replay, or define and justify a replay rule that still validates every requester.
2. Keep requester identity excluded from the ROR if P-13 requires it; do not conflate this with eligibility validation.
3. Specify exact UUID-to-16-octet serialization in replace-op-v1 and update the IB-17 builder contract/field trace.
4. Preserve all R40 corrections and keep P-19/P-26/P-29/P-33 Owner-reserved.
5. No SQL parsing/execution, database, Lab, runtime or Production activity.

**Final verdict: FAIL — REVISION REQUIRED.** R40 resolves the four R39 findings at the intended design level, but same-key replay currently bypasses the requester rule and must be corrected.