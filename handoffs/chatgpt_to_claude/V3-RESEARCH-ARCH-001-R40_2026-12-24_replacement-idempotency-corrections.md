# V3-RESEARCH-ARCH-001-R40 — Replacement idempotency and race-contract corrections

**Task ID:** V3-RESEARCH-ARCH-001-R40  
**Date issued:** 2026-12-24  
**Priority:** P0  
**Issued by:** ChatGPT (architectural integrator)

## Objective

Correct the remaining independent-review findings in R39 without changing the unresolved Owner decisions or widening the design scope. Produce a complete append-only R40 draft and report.

## Governing context

- R39 draft: reviews/V3-RESEARCH-ARCH-001-R39-POSTGRES-DDL-REACHABILITY-CORRECTED-DRAFT.md
- R39 report: handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R39-REPORT.md
- R39 independent review: reviews/V3-RESEARCH-ARCH-001-R39-INDEPENDENT-REVIEW.md on review/V3-RESEARCH-ARCH-001-R39-independent-review, commit 1b92ef6a463ff5c144b439c84002dca664bc0f69
- R39 task commit: cc2cc86341fd05b1a2766492aa85a0566d2d1f70
- R39 execution-start HEAD: 3ace190d04db397a1a05a581aefbd6681021d1bf.
- Governing sources remain R16, R18, R20, R36 and DL-032–DL-042.

## Scope

Create a complete append-only corrected draft based on R39. Do not edit R37, R38, R39, their reports or reviews.

### A. Canonical replacement-operation identity — R39-R01 (HIGH)

R39 F1R requires p_canonical_request to equal the slot's canonical artifact request. That byte string does not bind the additional replacement intent fields:
- target generation;
- replacement reason;
- authority reference;
- actor reference.

F1R step 5 compares canonical bytes and target only; step 9 attaches an active attempt when target matches only. This can silently replay or attach a request with a different reason/authority/actor.

Correct the operation contract:
- Define a distinct canonical replacement-operation request or an equally rigorous deterministic identity that covers all semantic replacement inputs.
- Keep artifact slot identity separate and verify it against the stored slot canonical_request.
- Persist the operation canonical bytes/digest in the replacement idempotency record, with explicit schema/column changes if needed.
- Reusing the same key with changed semantic replacement inputs must return IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST.
- For a different key attaching to an active replacement attempt, compare all semantic replacement intent fields. If they differ, reject explicitly; do not silently attach. If any audit field is intentionally excluded from semantic identity, state exactly why and how it is recorded without misrepresenting caller intent.
- Preserve P-13 requester identity separation and DL-040's single research-execution parent.
- Do not claim that opaque authority/actor references prove authorization.

### B. CHECK NULL semantics — R39-R02 (MEDIUM)

The ARTIFACT_REPLACE_RESERVE CHECK must explicitly reject NULL artifact_result_kind. PostgreSQL CHECK expressions evaluating NULL pass, so a plain IN predicate is insufficient.

Re-read all per-scope result-shape CHECKs for three-valued logic, and update the static review record.

### C. F3R catalogue/grant contradiction — R39-R03 (MEDIUM)

The §7.4 catalogue says F3R callable by rss_writer, while §9.2 says F3R is granted to no role pending P-26/P-33.

Make all function catalogue, function heading, and grants statements consistent:
- F1R and F3R remain ungranted until Owner decisions.
- Do not invent a grantee or grant.
- Preserve P-26 and P-33 as Owner-reserved.

### D. Target invalidation/quarantine race — R39-R04 (MEDIUM)

If F8 quarantines/invalidates target O after F2 has registered DRAFT N but before F3R, F3R rejects without mutation. The replacement attempt remains RUNNING/current. An ordinary F1 then attaches to that current attempt; it cannot create a new ordinary attempt as R39's race table suggests.

Specify the cleanup transition and sequence:
- Preserve N as an orphan DRAFT with full append-only lineage.
- Explicitly close/abort the replacement attempt under the current fence after F3R rejects due to target no longer being FINALIZED (or propose a justified equivalent).
- Only after the attempt is terminal and non-current may ordinary F1 reserve a new attempt.
- State who initiates cleanup, idempotency, stale-fence behavior and the resulting state.
- Do not delete, rewrite or silently promote N.

## Restrictions

- Design/documentation only.
- No SQL parsing or execution, psql, PostgreSQL server, database, test cluster, migration, Lab, runtime, services, packages, adapter, journal writer, configuration or Production activity.
- No raw/guarded market data, credentials or private runtime records.
- Do not modify R16, R18, R20, R36, DL-032–DL-042, R37, R38, R39, their reports/reviews, main or development/v3-build.
- Do not decide P-26, P-29 or P-33.
- Do not introduce a journal/recoverability projection or new operational infrastructure.
- Preserve all historical evidence and lineage.

## Expected deliverables

1. reviews/V3-RESEARCH-ARCH-001-R40-POSTGRES-DDL-REPLACEMENT-IDEMPOTENCY-CORRECTED-DRAFT.md
   - Complete append-only corrected draft based on R39.
   - Explicit change map for R39-R01…R39-R04.
   - Status PROPOSED — NOT APPROVED; NOT EXECUTED.
   - P-26/P-29/P-33 remain OWNER DECISION REQUIRED.
2. handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R40-REPORT.md
   - Base and commit SHAs, exact paths, source sections, actual checks, NOT RUN checks, unresolved issues and deviations.

## Acceptance criteria

- F1R operation identity unambiguously covers the artifact slot identity and all semantic replacement inputs.
- Same idempotency key with any changed semantic replacement input is rejected as different request.
- Active-attempt attachment cannot silently attach incompatible replacement intent.
- Idempotency row stores/verifies the correct operation canonical bytes and digest without conflating them with the slot's artifact canonical request.
- Every CHECK enforces its intended non-NULL result shape under PostgreSQL three-valued logic.
- Function catalogue, F1R/F3R headings and grants agree that no role has F1R/F3R until Owner decisions.
- Target invalidation/quarantine race explicitly aborts the current replacement attempt before ordinary F1 can reserve; N remains preserved as orphan DRAFT.
- R20 §4.1 ordinary finalized reuse, DL-040 lineage, append-only history and the one-FINALIZED index remain intact.
- Exactly two new deliverable files are added relative to R40 execution-start HEAD.
- Complete diff is reviewed; privacy/pre-commit checks accurately reported without bypass.
- No SQL, DB, Lab, runtime or Production checks are run.

## Required verification

Perform a field-by-field canonical replacement identity trace from F1R inputs through idempotency storage, replay comparison and active-attempt attachment. Re-evaluate CHECK expressions under TRUE/FALSE/NULL cases. Trace the target invalidation race from F8 through F3R rejection, attempt closure and subsequent ordinary F1 reservation. Reconcile all catalogue/grant statements. Runtime/database checks remain NOT RUN.
