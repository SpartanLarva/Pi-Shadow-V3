# V3-RESEARCH-ARCH-001-R42 — Align F5 and T1R summaries with the R41 F1R order

**Task ID:** V3-RESEARCH-ARCH-001-R42  
**Date issued:** 2026-12-25  
**Priority:** P0  
**Issued by:** ChatGPT (architectural integrator)

## Objective

Apply the small documentary correction identified by the independent R41 review. The normative F1R algorithm in R41 correctly validates the requester at step 6, conditionally invokes F5 at step 6b, and performs ROR/idempotency lookup at step 7. Two current summaries still describe the pre-R41 order. Align those summaries without changing the algorithm or schema.

## Governing context

- R41 task commit: `8a2dfd352202452d8a8dd9b068372a8f3e5b6c42`.
- R41 draft: `reviews/V3-RESEARCH-ARCH-001-R41-POSTGRES-DDL-REQUESTER-REPLAY-CORRECTED-DRAFT.md`.
- R41 report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R41-REPORT.md`.
- R41 independent review: `reviews/V3-RESEARCH-ARCH-001-R41-INDEPENDENT-REVIEW.md` on `review/V3-RESEARCH-ARCH-001-R41-independent-review`, commit `cdca42cdd746615bd5ab112c61c6fb0ef96dacad`.
- R41 execution-start HEAD: `d7682c7f294227fb0d1722f3d462b03d3ae0599a`.
- Governing sources remain R16, R18, R20, R36 and DL-032–DL-042.

## Scope

Create a complete append-only corrected draft based on R41. Do not edit R37–R41 or their reports/reviews.

### A. Correct the F5 caller reference

In §7.0 F5 description, the current R41 text says F5 is called inline by F1R at step 3. That is stale and unsafe as an implementation pointer.

Change only the F1R call-site reference to **step 6b**. Keep the other caller references unchanged: F1 step 7, F2 step 8, F3 step 3. The actual F1R order remains:
- step 3: lock slot and compare canonical bytes; record mismatch only;
- step 6: validate requester;
- step 6b: only for a recorded byte mismatch and only after requester validation, invoke F5 `IDENTITY_CONFLICT`;
- step 7: build ROR and perform idempotency lookup.

### B. Correct the T1R transaction-boundary summary

In §8, update the `Reserve replacement | F1R | T1R` row so that it accurately summarizes the order and includes the new requester check. It must not imply ROR/idempotency runs immediately after the slot lock.

Use a concise sequence equivalent to:
slot lock and canonical-byte comparison → requester validation (step 6) → conditional F5 identity-conflict hold (step 6b) → ROR build and idempotency lookup (step 7) → allow-list / target / current-attempt checks → attach or reserve.

Keep the transaction short and committed before file I/O. Do not alter any transaction boundary or behavior beyond correcting the summary.

### C. Consistency search

Search the complete current R42 draft for F1R step references and stale descriptions of the F1R order. Distinguish current normative references from historical R40 records carried forward in §14c/other explicitly historical text; do not rewrite historical evidence. Ensure the current §7.0 F5 summary and §8 T1R summary agree with §7.5R and §14d.

## Restrictions

- Documentation only; append-only corrected draft.
- No SQL parsing or execution, psql, PostgreSQL server, database, test cluster, migration, Lab, runtime, services, packages, adapter, journal writer, configuration or Production activity.
- Do not modify R16, R18, R20, R36, DL-032–DL-042, R37, R38, R39, R40, R41, their reports/reviews, main or development/v3-build.
- Do not decide P-19, P-26, P-29, P-33, P-36 or P-37. Keep all Owner-reserved matters unresolved; P-37 remains a proposal only.
- Do not add a new mechanism, schema object, audit ledger or process.
- Preserve historical evidence and lineage.

## Expected deliverables

1. `reviews/V3-RESEARCH-ARCH-001-R42-POSTGRES-DDL-SUMMARY-ORDER-CORRECTED-DRAFT.md`
   - Complete R41-based corrected draft.
   - Visible R42 change map with exactly the two summary corrections and the consistency-search result.
   - Status PROPOSED — NOT APPROVED; NOT EXECUTED.
   - Preserve R41's disclosure that `uuid_send` is NOT VERIFIED and all SQL/database/Lab/runtime/Production checks are NOT RUN.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R42-REPORT.md`
   - Base and commit SHAs, exact paths, changed sections, actual checks, NOT RUN checks and deviations.

## Acceptance criteria

- §7.0 F5 caller list says F1R step 6b, not step 3.
- §8 T1R summary explicitly places requester validation before ROR/idempotency and conditional F5 after requester validation.
- §7.5R normative algorithm remains unchanged: requester validation at step 6, F5 at 6b, idempotency at 7.
- §14d and other current R41 explanatory text remain consistent.
- Historical R40 records are not rewritten; their historical status remains clear.
- No other semantic, schema, policy or architecture changes.
- Exactly two new deliverable files are added relative to R42 execution-start HEAD.
- Complete diff reviewed; privacy and pre-commit checks accurately reported, without hook bypass.
- No SQL, database, Lab, runtime or Production checks are run.

## Required verification

Provide the exact updated §7.0 F5 caller sentence and §8 T1R row in the report. List every remaining F1R step reference found by the consistency search and classify it as current/correct or historical. Explicitly confirm that the R41 algorithm and all Owner-reserved matters remain unchanged.