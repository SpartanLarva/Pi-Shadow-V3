# V3-RESEARCH-ARCH-001-R3 — Online theorem assumptions and data-lineage consistency

**Task ID:** V3-RESEARCH-ARCH-001-R3  
**Date issued:** 2026-12-22  
**Issued by:** ChatGPT (within the Owner-approved bounded architecture project)  
**Priority:** P0

## Objective

Make a narrow, append-only correction to Draft 03 so its online multiple-testing assumptions, adaptive hypothesis-selection boundary and discovery/confirmation data-lineage rules are internally consistent. The goal remains a system that autonomously discovers market phenomena and generates falsifiable hypotheses within Owner-approved boundaries.

## Source and context

- R2 Draft 03: `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_03.md`
- R2 completion report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R2-REPORT.md`
- R2 independent review: `reviews/V3-RESEARCH-ARCH-001-R2-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-R2-independent-review`, commit `8a20cd0d08fcfc107d44fa1a68c2327d72cb7ebb`.
- Source ref for this task: `task/V3-RESEARCH-ARCH-001-R2-statistical-validity-lineage`, commit `d7b699b098da5a9bb4fac7b59201f8577dbe4fa6`.
- Relevant published references already listed in Draft 03 §12: Javanmard–Montanari (LOND/LORD), SAFFRON, ADDIS, Fisher (LORD/SAFFRON positive dependence), Xu–Ramdas (e-LOND), and Holm (1979). Use only the exact references and source material already cited/attached in the R2 review/task context. **Do not perform any web fetch, external network retrieval, or other external access in this task.** If the cited material is insufficient to resolve a statement, mark it NOT VERIFIED and leave it bounded rather than guessing.

## Required corrections

1. **Fisher positive/local-dependence description.**
   - Correct Draft 03 §4.4.2: Fisher's general result requires conditional super-uniformity relative to a stated filtration, conditional PRDS, and relaxed monotonicity.
   - Do not define “local” as independence of each p-value from the information used to set its own threshold.
   - Distinguish the paper's separate “planning ahead” construction, where choosing threshold information only from earlier batches known independent of the current statistic is one sufficient way to obtain conditional super-uniformity. Do not conflate this sufficient construction with the theorem's general dependence assumptions.
   - Preserve the fixed-time nature of the stated FDR guarantee and any adaptive-stopping limits.

2. **Reconcile arbitrary-dependence methods.**
   - Draft 03 §4.4.1/P2b correctly describes the harmonic-corrected LOND result under arbitrary p-value dependence, while §4.4.3 says P1 is the only procedure with an arbitrary-dependence result.
   - Correct this contradiction. Distinguish P1's within-cycle Holm/T-FWER argument from the harmonic-corrected LOND/T-FDR route and its sequential assumptions. Do not imply the procedures have the same target or operational assumptions.

3. **Map S7 hypothesis selection to theorem assumptions.**
   - Specify what information may influence selection/order of the next hypothesis under each online procedure family: prior rejection indicators only, prior p-values/statistics, or a more general filtration, as supported by the already cited theorem.
   - Distinguish threshold adaptivity from adaptively selecting the hypothesis itself. Do not assume that a theorem covering thresholds based on prior rejections automatically covers S7 selection based on full terminal outcomes (which may include p-values/effect estimates).
   - If the cited result does not justify the proposed S7 rule, mark applicability NOT PROVEN and bound the permitted proposal accordingly. Fresh confirmation data alone does not replace the theorem's assumptions.
   - Keep all inferential method choices OWNER-RESERVED.

4. **Reconcile C9 and I-5 data-overlap rules.**
   - C9 currently requires discovery and confirmation input manifests to be disjoint at declared window granularity, while I-5 permits trailing-history feature inputs to overlap earlier data.
   - Distinguish at least: (a) outcome-bearing observations used to form discovery/confirmation statistics, (b) declared historical lookback/covariate inputs that may overlap, and (c) data that influenced hypothesis selection.
   - State which overlap is allowed, which is prohibited, and how the manifest/checker detects each. Preserve no-peeking, no-reuse and embargo invariants; do not weaken them to make C9 pass.
   - If the exact rule cannot be justified from the current proposal, leave the unresolved part explicitly OWNER-RESERVED / NOT PROVEN.

5. **Record the literature-retrieval deviation without silently disposing of it.**
   - The R2 task text prohibited network access while also requiring primary-literature verification. R2 report disclosed that Claude retrieved public papers, interpreting the restriction as applying to runtime/exchange/Lab networks.
   - Preserve this as a procedural deviation and state that its acceptance is Owner-reserved. Do not characterize it as already authorized or accepted.
   - Do not make any further external retrieval in R3.

## Scope and deliverables

Create only two new files:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_04.md` — full append-only revision; preserve Drafts 01–03 unchanged; remain **PROPOSED / NOT APPROVED**.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R3-REPORT.md` — changes, exact source locators, limitations, and verification.

No other files changed by Claude.

## Restrictions

- Evidence and documentation only. No code, tests, configuration, data, result, registry, manifest, protocol or runtime changes.
- **No web fetch, external network retrieval, public/private network access or external service access.** Do not resolve missing evidence by external retrieval; mark it NOT VERIFIED.
- Do not execute collectors or protocols; do not access market data, binary artifacts, guarded/holdout months, Lab, databases, services, exchanges, runtime or Production.
- No hypothesis registration, access-log changes or access-control work.
- Do not modify EXP-0001, EXP-0002, ABS-H2 or any existing protocol or historical result.
- Do not use V2 readers, workers, feature stores, downstream readers or other V2 runtime components. No collector migration.
- Do not choose an inferential target, procedure, alpha/q, window plan, persistence/source of truth, access-control policy, scheduler, compute budget, risk limit or production path.
- Preserve `get_observation_territory()` as the sole territory authority; no observation reads are required or authorized.
- Keep scientific validation, economic evaluation and production decisions separate. No PF/ROI selection, production approval or deployment.
- Follow public-repository restrictions in `PISHADOW_V3.md` §6.

## Acceptance criteria

- Fisher's theorem assumptions are described precisely and not conflated with one sufficient planning-ahead construction.
- The P1 vs harmonic-corrected LOND arbitrary-dependence contradiction is removed.
- S7 hypothesis-selection adaptivity is explicitly mapped to each cited theorem's actual scope; unsupported applicability remains NOT PROVEN.
- C9 and I-5 define compatible, testable overlap classes without weakening no-peeking/no-reuse.
- The R2 network deviation remains disclosed and Owner-reserved; no additional external retrieval occurs.
- Drafts 01–03 and the R2 report are unchanged; only the two expected new files are added.
- The report states exact source ref, actual commands, limitations and explicitly confirms no code/tests/data/guarded access/runtime/Lab/DB/network/Production activity.

## Required verification

- Record the exact source branch/ref before inspection.
- Use only the existing Draft 03, R2 report, R2 review and already-cited source material available in the repository/review context.
- Recheck only the affected sections and exact assumptions already quoted there.
- Review the full two-file diff and run the public-repository privacy scan.
- Report actual commands and findings. Do not claim tests were run.