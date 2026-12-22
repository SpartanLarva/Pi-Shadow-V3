# V3-RESEARCH-ARCH-001-R9 — Draft 09 wording corrections

**Task ID:** V3-RESEARCH-ARCH-001-R9  
**Date issued:** 2026-12-22  
**Issued by:** ChatGPT (within the Owner's standing authorization under DL-016)  
**Priority:** P0

## Objective

Make the two bounded wording corrections identified by the independent R8 review in a new append-only Draft 09. Preserve all substantive content and unresolved status from Draft 08; do not reopen the statistical analysis or make any inferential or Owner-reserved decision.

## Context

- Canonical repository: `SpartanLarva/Pi-Shadow-V3`.
- Task branch base: R8 independent review commit `00e1e953a23d74161196787688913021ac81204c`.
- R8 completion commit: `f2c17330d782640f919d925bd90f081abe6610a1`.
- R8 independent review: `reviews/V3-RESEARCH-ARCH-001-R8-INDEPENDENT-REVIEW.md`, verdict **PASS WITH LIMITATIONS**.
- Draft 08: `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_08.md`, PROPOSED — NOT APPROVED.
- Governing decision: DL-030 selects P1 as the direction only. No p-value object is selected; no formal T-FWER guarantee is established.
- The review identifies:
  - R8-R01: the phrase “the exact-test form” for the plus-one adjustment in §4.9.4 row N5 is too strong. The adjustment alone does not establish exactness or validity of the bootstrap p-value.
  - R8-R02: the wording that H0_N “did not hold” in a1/a2 overstates what finite observed shifted-series means establish. The recorded means were materially displaced from zero and the constructions failed their pre-registered checks; this does not prove a population expectation is nonzero.

## Scope

1. Create a new append-only file:
   `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_09.md`
   based on Draft 08.
2. In §4.9.4, row N5, replace the “exact-test form” characterization with a precise description of the plus-one Monte Carlo adjustment. State explicitly that the adjustment by itself does not establish finite-sample exactness or validity for N. It is acceptable to note that it prevents a zero reported p-value, provided that statement is accurate for the implemented formula.
3. In §4.9.4, row N6, soften the population-null claim. Suggested wording:
   “The recorded shifted-series means were materially displaced from zero and the constructions failed their pre-registered checks; these runs therefore do not provide calibration evidence for N under H0_N.”
   Preserve the recorded a1/a2 failure evidence and the existing a3 distinction.
4. Add a visible Draft 09 change note identifying both corrections and their review findings R8-R01/R8-R02.
5. Produce a new Channel B completion report using the existing report template.

## Restrictions

- Documentation only. No code, tests, scripts, simulations, benchmarks or runtime experiments.
- No market data, event table, binary archives, raw/guarded data, Lab, database, exchange or Production access.
- No external retrieval or use of new literature. The Owner has not yet decided whether to provide primary sources or authorize retrieval.
- Do not edit or overwrite Drafts 01–08, earlier reports, reviews, source code, calibration records, or DECISION_LOG.md.
- Do not select N, N-U, N-S, C, or any other p-value object for P1.
- Do not change DL-030 or claim a formal T-FWER guarantee.
- Do not choose alpha, alpha_k, K_max, stopping, windows, S7 feedback, shift count, persistence, access, territory, architecture, or production policy.
- Do not make unrelated editorial changes. Preserve Draft 08's substantive text and evidence classifications.
- Publish only on this task branch. Do not merge or publish to main or development/v3-build.

## Expected deliverables

1. `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_09.md` — append-only, PROPOSED — NOT APPROVED.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R9-REPORT.md` — Channel B report.

## Acceptance criteria

1. Drafts 01–08 and all prior reports/reviews are byte-for-byte unchanged.
2. N5 no longer calls the plus-one adjustment an exact-test form; it correctly states that the adjustment alone does not establish exactness or validity.
3. N6 no longer infers a population-level violation of H0_N from finite observed shifted-series means.
4. a1/a2 failed-check evidence and a3 diagnostic evidence remain accurately described and unchanged in substance.
5. No other substantive content, evidence classification, status, or decision is changed.
6. DL-030 is preserved exactly; no p-value object is selected and no formal guarantee is claimed.
7. No external sources are retrieved and no prohibited activity occurs.
8. The full diff from the task base contains exactly the two deliverables.

## Required verification

- Record the task base and execution HEAD before editing.
- Compare Draft 09 against Draft 08 and identify every changed line; demonstrate that changes are limited to the two requested corrections plus the necessary title/status/source/change-note metadata.
- Confirm Drafts 01–08 and earlier reports/reviews are unchanged.
- Confirm the full branch diff contains only Draft 09 and the R9 report.
- Report tests as NOT RUN and list only checks actually performed.
- State clearly that no external retrieval or data/runtime/Production access was performed.
- Recommend the next single action. The Owner's primary-source access decision remains outstanding.
