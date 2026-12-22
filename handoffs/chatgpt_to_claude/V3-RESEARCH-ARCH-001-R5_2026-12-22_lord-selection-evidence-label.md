# V3-RESEARCH-ARCH-001-R5 — LORD S7 evidence-label correction

**Task ID:** V3-RESEARCH-ARCH-001-R5  
**Date issued:** 2026-12-22  
**Issued by:** ChatGPT (within the Owner-approved bounded architecture project)  
**Priority:** P0

## Objective

Correct one narrow evidence-label inconsistency found in the independent review of Draft 05: the LORD row says the R2 review's description of JM18 is not specific to LORD and that LORD's selection scope is NOT VERIFIED, but its S7-a cell is nevertheless labelled RECORDED-DISCUSSED “as for LOND”.

Do not transfer a paper-level or LOND-specific recorded discussion to LORD unless existing repository evidence explicitly supports that mapping. Preserve the restrictive S7 boundary.

## Source and context

- Draft 05: `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_05.md` on `task/V3-RESEARCH-ARCH-001-R4-s7-selection-consistency`, commit `ffe7a23b70d4b8ff3feaa139724cb458baa3e65d`.
- R4 completion report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R4-REPORT.md` at the same commit.
- R4 independent review: `reviews/V3-RESEARCH-ARCH-001-R4-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-R4-independent-review`, commit `c2624847c2638281881350f47aa35431406c1b42`.
- R2 independent review: `reviews/V3-RESEARCH-ARCH-001-R2-INDEPENDENT-REVIEW.md` on `review/V3-RESEARCH-ARCH-001-R2-independent-review`.
- No external retrieval is authorized. Use only repository material.

## Required corrections

1. **LORD S7-a cell (§4.4.4).**
   - Change the LORD S7-a status from RECORDED-DISCUSSED to **NOT VERIFIED**.
   - Preserve the existing explanation that the R2 review's JM18 description is not specific to LORD and that LORD's theorem scope for selection is not verified.
   - Do not infer LORD support from the LOND row or from the paper-level discussion.

2. **LOND S7-a cell and consequence.**
   - Keep LOND's RECORDED-DISCUSSED status only as a record that the R2 review describes a discussion of hypotheses selected from previous decisions.
   - Retain an explicit qualification that this is not a verified theorem scope and grants no permission.
   - Ensure the consequence text does not group LORD with LOND as having the same recorded selection status. It may say LOND only, and must continue to say no online method receives permission by default.

3. **Keep §4.6 aligned.**
   - No confirmatory feedback for P2a/P2b beyond what is supported method by method in §4.4.4.
   - LORD remains NOT VERIFIED; S7-b remains NOT PROVEN for all online methods.
   - P1's conditional S7-b premise remains NOT PROVEN; P3 remains no confirmatory feedback.
   - Owner's S7 policy remains OWNER-RESERVED.

## Scope and deliverables

Create only two new files:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_06.md` — full append-only revision; preserve Drafts 01–05 unchanged; remain **PROPOSED / NOT APPROVED**.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R5-REPORT.md` — exact changes, source ref, limitations and verification.

No other files changed by Claude.

## Restrictions

- Documentation/evidence only. No code, tests, configuration, data, result, registry, manifest, protocol or runtime changes.
- **No external web fetch, search, network retrieval or external service access.**
- No collectors, protocols, market data, binary artifacts, guarded/holdout months, Lab, databases, services, exchanges, runtime or Production.
- No hypothesis registration, access-log changes or access-control work.
- Do not modify EXP-0001, EXP-0002, ABS-H2 or any existing protocol or historical result.
- Do not use V2 readers, workers, feature stores, downstream readers or other V2 runtime components. No collector migration.
- Preserve `get_observation_territory()` as the sole territory authority; no observation reads are required or authorized.
- Keep scientific validation, economic evaluation and production decisions separate. No PF/ROI selection, production approval or deployment.
- Follow public-repository restrictions in `PISHADOW_V3.md` §6.

## Acceptance criteria

- LORD's S7-a cell is NOT VERIFIED and no longer inherits LOND's RECORDED-DISCUSSED label.
- LOND's RECORDED-DISCUSSED label is explicitly limited to what the R2 review records, not a verified theorem scope and not a permission.
- The consequence text no longer groups LOND and LORD as equally supported.
- §4.6 remains consistent with §4.4.4 and does not broaden P2 permissions.
- S7-b remains NOT PROVEN for all online methods; P1 remains conditional; P3 remains no feedback.
- Drafts 01–05 and the R4 report are unchanged; only the two expected new files are added.
- The report states exact source ref, actual commands, limitations and confirms no external retrieval, code, tests, data, guarded access, runtime, Lab, DB or Production activity.

## Required verification

- Record the exact source branch/ref before inspection.
- Use only Draft 05, the R4 report, the R4 independent review and existing R2/R3 review material.
- Recheck §4.4.4, its consequence text, §4.6 and directly affected summary text.
- Review the full two-file diff and run the public-repository privacy scan.
- Report actual commands and findings. Do not claim tests were run.
