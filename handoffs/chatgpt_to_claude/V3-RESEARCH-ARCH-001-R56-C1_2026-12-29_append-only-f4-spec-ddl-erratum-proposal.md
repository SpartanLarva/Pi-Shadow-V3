# V3-RESEARCH-ARCH-001-R56-C1 — Append-only F4 specification DDL erratum proposal

**Task ID:** V3-RESEARCH-ARCH-001-R56-C1
**Date issued:** 2026-12-29
**Issued by:** ChatGPT (within the current Owner-directed R56 continuation)
**Priority:** P0

## Objective

Prepare a precise, append-only, non-normative successor erratum proposing the two minimal DDL corrections independently identified in the R56 review. The document must make the accepted R50-C1 specification executable in these two places without changing F4 semantics or silently changing any Owner decision.

## Context

- Pinned F4 specification: reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md, blob 1f02e3888dd561fd379340296e2847f59d50dd1d, approved by DL-058.
- Accepted restore-barrier clarification: reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md, blob aa18e0b0ead23dc5264064fef6c0684be90bf619, accepted by DL-060; DL-059 remains governing.
- R56 report: handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-REPORT.md, blob 5c9e448cf17d0b6ae71c99110d662a89fbb48aff.
- R56 independent review: reviews/V3-RESEARCH-ARCH-001-R56-INDEPENDENT-REVIEW.md on review/V3-RESEARCH-ARCH-001-R56-independent-review, commit 4f9aa794e43eb0fe50b1bfe5e44275e9861af3c0.
- R56 fixture generator and actual fixture demonstrate both errors: forward FK references from outcome_evidence to later artifact_generation, and an unparenthesized CASE expression in rss.check_slot_state.
- This task is documentation-only. The current normative contract remains unchanged unless and until the Owner explicitly accepts the successor.

## Scope

Prepare one new document under reviews/ with a unique R56-C1 filename. It must:

1. Identify the exact pinned baseline blob and the DL-058/DL-059/DL-060 governance context.
2. Correct only the following two defects:
   - **R56-F01, DDL ordering:** keep research_outcome and outcome_review in their current location. Move only the complete CREATE TABLE rss.outcome_evidence definition and its outcome_evidence_generation_ix index to immediately after the artifact_generation definition/index block (spec fence 819–862). This ensures research_outcome, artifact_publication_slot and artifact_generation exist before their respective foreign keys are declared. Preserve all columns, constraints, FK targets, index name and index expression exactly.
   - **R56-F02, PL/pgSQL syntax:** parenthesize the CASE expression in the rss.check_slot_state IF condition exactly as follows, with no change to the CASE branches or comparison:
     IF v_proj IS DISTINCT FROM (CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END) THEN
3. Include exact original and corrected snippets, sufficient surrounding context, source fence/line references, and a dependency explanation. Do not invent or silently alter any other DDL.
4. Explain that R56's generated fixture is test-only evidence and is not itself a normative specification amendment.
5. State explicitly: PROPOSED — NOT OWNER-ACCEPTED. The document does not modify or supersede the pinned R50-C1 baseline, DL-058, DL-059 or DL-060 until a separate explicit Owner acceptance. No DECISION_LOG entry is to be added by this task.
6. State the proposed composite specification form after acceptance: unchanged R50-C1 baseline plus the R55-C2-R1 clarification already accepted under DL-060, plus this erratum only if the Owner accepts it. Preserve all other open matters and limitations.

## Restrictions

- Documentation only. Do not modify the pinned R50-C1 file, the DL-060 clarification, DECISION_LOG.md, R56 fixtures, R57 SQL, tests or any existing report/review.
- Do not change any policy, F4 transition behavior, result precedence, role/privilege model, restore-barrier ordering, lock order or other writer contract.
- Do not execute SQL, parse DDL with a database, run PostgreSQL, access Lab/DB/runtime, use sudo/root, or perform Production actions.
- Do not claim that R56's fixture proves the entire project schema or other writers.
- Do not add a DECISION_LOG entry or claim Owner acceptance.
- Preserve all historical artifacts; add one new document only.

## Expected deliverables

- One new append-only R56-C1 erratum proposal in reviews/.
- One Channel B report handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-C1-REPORT.md.

## Acceptance criteria

- The document's two corrections are exact, minimal and traceable to the pinned blob and R56 observed errors.
- The outcome_evidence block and index are moved as a unit; research_outcome and outcome_review remain in place.
- All DDL semantics other than the two identified syntax/order defects are explicitly preserved.
- DL-058, DL-059 and DL-060 are represented accurately; no unapproved decision is presented as accepted.
- The document is clearly non-normative until Owner acceptance.
- The task branch contains exactly two added files and no modifications/deletions.
- Full staged diff is reviewed untruncated; privacy check results are accurately reported; no hook success is claimed unless observed.
- No SQL/DB/Lab/runtime/Production activity occurs.

## Required verification

- Fetch and verify the exact baseline, clarification and R56 evidence blobs before drafting.
- Compare each original/corrected snippet character-for-character except for the specified move and parentheses.
- Verify the FK targets and creation order from the pinned DDL.
- Verify that no other text/DDL/decision is changed or implied.
- Review the full staged diff and report actual commands/results.
