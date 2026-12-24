# V3-RESEARCH-ARCH-001-R41 — F1R requester replay validation and canonical UUID encoding

**Task ID:** V3-RESEARCH-ARCH-001-R41  
**Date issued:** 2026-12-25  
**Priority:** P0  
**Issued by:** ChatGPT (architectural integrator)

## Objective

Correct the remaining independent-review finding in R40: same-key replacement idempotency replay returns before validating the current caller's research attempt. Also make the UUID frame encoding in replace-op-v1 byte-exact and deterministic. Produce a complete append-only R41 draft and report.

## Governing context

- R40 draft: reviews/V3-RESEARCH-ARCH-001-R40-POSTGRES-DDL-REPLACEMENT-IDEMPOTENCY-CORRECTED-DRAFT.md
- R40 report: handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R40-REPORT.md
- R40 independent review: reviews/V3-RESEARCH-ARCH-001-R40-INDEPENDENT-REVIEW.md on review/V3-RESEARCH-ARCH-001-R40-independent-review, commit 422d33a564295bd655b41f8105a52971110504ef
- R40 task commit: 7fe5ff76c8ec0c61432a9b82c427047d7387c9ef
- R40 execution-start HEAD: 624c2ec961cea21c00d92ed2795b6aab15a5f564
- Governing sources remain R16, R18, R20, R36 and DL-032–DL-042.

## Scope

Create a complete append-only corrected draft based on R40. Do not edit R37, R38, R39, R40, their reports or reviews.

### A. Validate every requester before same-key replay — R40-R01 (HIGH)

R40 F1R step 6 currently returns a same-key/same-ROR replay before step 7 checks p_research_attempt_id. Because the requester is excluded from ROR identity, a replay can bypass requester existence, CREATED/RUNNING state and SPEC compatibility.

Correct the ordering and contract:
- Every F1R call, including same-key replay and different-key attach, must validate the current p_research_attempt_id exists and is in CREATED/RUNNING, and that its SPEC binding is compatible with the slot. Apply the same rule as F1 §7.5 step 4.
- Perform this validation before any idempotency replay can return a recorded result. Preserve the existing ROR field set: requester identity remains excluded from the operation identity under P-13/DL-040.
- Explicitly define behavior when a previously valid requester becomes terminal and later replays the same key. Unless a governing source requires otherwise, preserve F1's rule: the current requester must still be CREATED/RUNNING, so reject the replay if it is terminal.
- Explicitly define behavior when a different but valid requester replays the same key: the ROR remains identical; the immutable existing idempotency row is returned and is not rewritten. State precisely that requesting_research_attempt_id records the first accepted requester for that idempotency key, not every subsequent replay. Do not create a new audit ledger or persistence mechanism.
- Ensure invalid/nonexistent/terminal/SPEC-mismatched requester calls cannot receive artifact_attempt_id or fence_token through replay.
- Preserve idempotency replay after replacement completion for a currently valid requester; do not move replay behind target-state checks that would make completed replacement replay impossible.
- Review lock ordering and transaction semantics after reordering. The slot lock and requester read must remain consistent with the global order.

### B. Specify exact UUID octet serialization in replace-op-v1 — R40-R02 (LOW)

The ROR currently says frame 3 contains “the 16 raw octets” of p_target_generation_id without naming the exact byte mapping.

Correct the canonical encoding contract:
- Specify exact UUID byte order and representation (for example RFC UUID network-order bytes and the exact PostgreSQL primitive used by the builder, such as uuid_send, if confirmed appropriate).
- Ensure the same UUID value always yields the same 16 bytes, independent of textual formatting, locale or client representation.
- Update the IB-17 builder contract and the field-by-field trace.
- Keep frame count/order, length-prefix encoding, operation version, slot-key frame and all other semantic fields unchanged unless a concrete defect requires otherwise.

## Restrictions

- Design/documentation only.
- No SQL parsing or execution, psql, PostgreSQL server, database, test cluster, migration, Lab, runtime, services, packages, adapter, journal writer, configuration or Production activity.
- No raw/guarded market data, credentials or private runtime records.
- Do not modify R16, R18, R20, R36, DL-032–DL-042, R37, R38, R39, R40, their reports/reviews, main or development/v3-build.
- Do not decide P-19, P-26, P-29, P-33 or P-36. Preserve Owner-reserved matters and the R40 availability/content questions.
- Do not introduce a journal/recoverability projection, audit ledger or new operational infrastructure.
- Preserve all historical evidence and lineage.

## Expected deliverables

1. reviews/V3-RESEARCH-ARCH-001-R41-POSTGRES-DDL-REQUESTER-REPLAY-CORRECTED-DRAFT.md
   - Complete append-only corrected draft based on R40.
   - Explicit change map for R40-R01 and R40-R02.
   - Status PROPOSED — NOT APPROVED; NOT EXECUTED.
   - P-19/P-26/P-29/P-33/P-36 and other Owner-reserved choices remain unresolved.
2. handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R41-REPORT.md
   - Base and commit SHAs, exact paths, source sections, actual checks, NOT RUN checks, unresolved issues and deviations.

## Acceptance criteria

- Current requester existence/state/SPEC validation occurs before same-key F1R replay return.
- A nonexistent, terminal or SPEC-incompatible requester cannot receive an existing attempt/fence by replaying a known key.
- A currently valid requester can replay an identical ROR after replacement completion and receive the recorded result.
- Requester remains excluded from ROR identity; same-key replay does not rewrite the immutable idempotency row. The first-requester audit semantics are explicit.
- Different-key active attach continues to compare all four immutable replacement-intent fields.
- UUID frame 3 has an exact, deterministic 16-byte serialization definition and the IB-17 builder contract/field trace agree.
- R40's other corrections remain intact: replacement operation identity and composite FK; NULL-safe CHECKs; no F1R/F3R grants; F1 ordinary-caller rejection of active replacement attempts; explicit target-loss closure; append-only lineage.
- R20 §4.1 ordinary finalized reuse, DL-040 single-parent lineage, append-only history and the one-FINALIZED index remain intact.
- Exactly two new deliverable files are added relative to R41 execution-start HEAD.
- Complete diff is reviewed; privacy/pre-commit checks accurately reported without bypass.
- No SQL, DB, Lab, runtime or Production checks are run.

## Required verification

Trace at least these F1R cases in order: valid original requester + new key; valid requester + same-key replay while attempt active; valid requester + same-key replay after F3R completion; different valid requester + same-key replay; terminal requester + same-key replay; nonexistent requester + same-key replay; SPEC-mismatched requester + same-key replay; different-key attach with equal and unequal replacement intent. For each, state whether a result/fence is returned and whether the immutable idempotency row changes.

Trace UUID values to the exact 16-byte frame using the chosen canonical database representation. Runtime/database checks remain NOT RUN.