# V3-RESEARCH-ARCH-001-R4 — S7 selection-scope consistency

**Task ID:** V3-RESEARCH-ARCH-001-R4  
**Date issued:** 2026-12-22  
**Issued by:** ChatGPT (within the Owner-approved bounded architecture project)  
**Priority:** P0

## Objective

Correct one narrow internal inconsistency found in the independent review of Draft 04: the per-procedure S7 selection table leaves some method scopes NOT VERIFIED, but the summary and §4.6 grant blanket S7-a / P2 permission. Make the permitted confirmatory feedback no broader than the method-specific assumptions actually supported by the existing repository material.

The goal remains a system that autonomously discovers market phenomena and generates falsifiable hypotheses within Owner-approved boundaries. This task does not select an inferential method or make an Owner-reserved decision.

## Source and context

- Draft 04: `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_04.md` on `task/V3-RESEARCH-ARCH-001-R3-online-assumptions-lineage`, commit `313553e30ad01b0bff17309c9d2b340b42db2eb9`.
- R3 completion report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R3-REPORT.md` at the same commit.
- R3 independent review: `reviews/V3-RESEARCH-ARCH-001-R3-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-R3-independent-review`, commit `ee7132f654d8ad7ba412940d3f2dc8a035e2c62c`.
- The R2 review and its already-recorded theorem summaries remain the only literature context. Do not fetch papers or use external sources.

## Required corrections

1. **Procedure-specific S7-a scope (§4.4.4).**
   - The current table marks the exact ADDIS indicator set NOT VERIFIED and harmonic-corrected LOND's selection scope NOT VERIFIED.
   - The current consequence nevertheless grants S7-a to P2a/P2b generally.
   - Remove this over-broad permission. State only the selection inputs supported for each method by the repository's existing material. Where the scope is NOT VERIFIED, do not permit it by implication; retain a bounded NOT VERIFIED / NOT PROVEN status.
   - Keep e-LOND's stated hypothesis-selection limitation distinct from p-value online procedures.

2. **Align §4.6 with §4.4.4.**
   - §4.6 currently says prior terminal outcomes may guide later-cycle allocation under P1/P2 because data are fresh and levels fixed.
   - This must not contradict §4.4.4's method-specific S7-a limits or S7-b NOT PROVEN status.
   - P2 permission must be method-specific and limited to the exact indicators/filtration supported in the recorded material. Do not claim that fresh confirmation data alone establishes theorem applicability.
   - P1 may retain S7-b only under its explicit premise that each true-null p-value is valid conditionally on the full pre-confirmation history; whether that premise holds remains NOT PROVEN.
   - P3 remains no confirmatory feedback.

3. **Preserve all boundaries.**
   - Do not select P1/P2a/P2b/P3, an inferential target, alpha/q, windows, persistence, access control, scheduler, budget or risk limit.
   - Do not resolve the Owner's S7 policy choice; preserve it as OWNER-RESERVED.
   - Preserve all unresolved assumptions as NOT VERIFIED / NOT PROVEN rather than filling gaps from general knowledge.

## Scope and deliverables

Create only two new files:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_05.md` — full append-only revision; preserve Drafts 01–04 unchanged; remain **PROPOSED / NOT APPROVED**.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R4-REPORT.md` — exact changes, source ref, limitations and verification.

No other files changed by Claude.

## Restrictions

- Documentation/evidence only. No code, tests, configuration, data, result, registry, manifest, protocol or runtime changes.
- **No external web fetch, search, network retrieval or external service access.** Do not resolve missing evidence by external retrieval.
- No collectors, protocols, market data, binary artifacts, guarded/holdout months, Lab, databases, services, exchanges, runtime or Production.
- No hypothesis registration, access-log changes or access-control work.
- Do not modify EXP-0001, EXP-0002, ABS-H2 or any existing protocol or historical result.
- Do not use V2 readers, workers, feature stores, downstream readers or other V2 runtime components. No collector migration.
- Preserve `get_observation_territory()` as the sole territory authority; no observation reads are required or authorized.
- Keep scientific validation, economic evaluation and production decisions separate. No PF/ROI selection, production approval or deployment.
- Follow public-repository restrictions in `PISHADOW_V3.md` §6.

## Acceptance criteria

- The S7-a conclusion does not grant permission to a method whose exact selection/indicator scope is marked NOT VERIFIED.
- P2a/P2b are not treated as one uniform selection class; each method's supported and unsupported inputs are explicit.
- §4.6 is consistent with §4.4.4 and does not imply that fresh data alone establishes theorem assumptions.
- P1's S7-b condition remains explicit and conditional; no validity proof is claimed.
- P3 remains no confirmatory feedback.
- Drafts 01–04 and the R3 report are unchanged; only the two expected new files are added.
- The report states exact source ref, actual commands, limitations and confirms no external retrieval, code, tests, data, guarded access, runtime, Lab, DB or Production activity.

## Required verification

- Record the exact source branch/ref before inspection.
- Use only Draft 04, the R3 report, the R3 independent review and existing repository summaries already cited there.
- Recheck only §4.4.4, §4.6 and any directly affected summary text.
- Review the full two-file diff and run the public-repository privacy scan.
- Report actual commands and findings. Do not claim tests were run.
