# V3-RESEARCH-ARCH-001-R55-C2-R1 — Preserve unresolved non-F4 barrier wording

**Task ID:** V3-RESEARCH-ARCH-001-R55-C2-R1  
**Date issued:** 2026-12-28  
**Issued by:** ChatGPT  
**Priority:** P1  
**Execution branch:** task/V3-RESEARCH-ARCH-001-R55-C2-R1-preserve-non-F4-barrier-text  
**Branch base:** d5da46a923dd6d7dd520d04e566d1e4e83897297 (R55-C2 task branch after independent review and state synchronization).  
**Claude execution-start HEAD:** resolve exact remote tip immediately before work and record it in Channel B.

## Objective

Correct the proposed successor clarification for DL-059 without changing the DL-058-pinned baseline or making any new writer-order decision.

The R55-C2 independent review found that the proposed §6.1 and §6.2 replacement passages omit the original generic under-slot-lock statement for writers other than F4, despite claiming that the existing non-F4 provisions remain unchanged. The new proposal must explicitly preserve that original statement for non-F4 writers and leave its relationship to §7.4 common-prologue P0 unresolved.

## Required reading

Read:
- reviews/V3-RESEARCH-ARCH-001-R55-C2-INDEPENDENT-REVIEW.md in full, especially R55-C2-01 and R55-C2-02.
- The original R55-C2 proposal reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION.md.
- The DL-058-pinned baseline blob 1f02e3888dd561fd379340296e2847f59d50dd1d, specifically §§6.6 (line 1002), 7.4 P0 (1381–1385), 7.9a D-1 (1871), §7.13 step 1 (2080), and §8.1 final row (2133).
- DECISION_LOG.md DL-059 scope paragraph.

## Required correction

Create exactly one new append-only successor proposal:

reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md

Do not edit or overwrite the original R55-C2 proposal. The new file must:
1. Retain the prominent proposed/not-yet-approved status and identify the original proposal, R55-C2 review findings, DL-058-pinned baseline blob and DL-059.
2. Preserve the F4-only rule exactly: start-of-call barrier check in common prologue / D-1 before slot or attempt locks; no second barrier check under slot lock; R1 precedence including unknown attempt ID.
3. Preserve the complete procedural sequence: stop admission of new application-writer operations; drain every already-started application-writer transaction to commit or rollback; only then open the barrier; keep writers stopped until RECONCILIATION_CLOSED; then re-enable.
4. Keep the concrete mechanism, drain proof, observability, timeout/failure handling and enforcement NOT SELECTED / NOT VERIFIED.
5. In the proposed §6.6 replacement, explicitly separate:
   - F4: DL-059 start-of-call check, no second under-slot-lock check;
   - non-F4 writers: explicitly retain the original baseline statement that every writer function checks barrier_open() under the slot lock, as the existing §6.6 text states;
   - non-F4 unresolved point: the relationship between that retained under-slot-lock statement and §7.4's common-prologue P0 pre-lock check remains OPEN and is not decided by this clarification.
6. In the proposed §8.1 final-row replacement, do the same: explicitly retain the original generic under-slot-lock statement for writers other than F4, while stating that its relationship to §7.4 P0 for those writers remains OPEN. For F4, DL-059 supersedes the under-slot-lock wording.
7. Do not select either check ordering for any non-F4 writer. Do not state that the §7.4 check or the under-slot-lock statement wins for F1–F3, F5–F9, record_outcome, or any research-lifecycle writer.
8. Correct traceability row 8 to cite source material, not the addendum itself: at minimum DECISION_LOG.md — DL-059 scope paragraph; pinned baseline §7.9a (F4); R55 §4.4. Do not use “§4 above” as the baseline source.
9. Preserve the prior accurate §7.13 step 1 reference for baseline line 2080. Do not call it §6.8.
10. Preserve all other correct R55-C2 content without broadening the task.

## Suggested wording guardrail

For non-F4 writers, the replacement should retain the original sentence in substance, not merely say “the existing provisions remain unchanged.” For example:

“**Writers other than F4:** the existing §6.6 statement remains: the barrier blocks writers only because every writer function checks barrier_open() under the slot lock. This clarification makes no determination about the relationship of that statement to §7.4 common-prologue P0 for non-F4 writers; that question remains OPEN for separate evidence and decision.”

Use equivalent explicit wording in the §8.1 row. This is a preservation instruction, not a decision that the old wording is technically consistent with §7.4.

## Deliverables and acceptance

Exactly two new paths in Claude's task delta:
1. The R1 successor proposal above.
2. handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R55-C2-R1-REPORT.md.

Acceptance criteria:
- R55-C2-01 is fully resolved in both proposed replacement passages.
- R55-C2-02 is fully resolved with source-based traceability.
- No non-F4 writer ordering is selected or implied.
- F4/DL-059 semantics and the procedural sequence remain exact.
- Mechanism and enforcement remain NOT SELECTED / NOT VERIFIED.
- Pinned baseline blob is independently checked at execution-start and task tip and remains exactly 1f02e3888dd561fd379340296e2847f59d50dd1d.
- Full task compare from execution-start contains exactly the two new files; original R55-C2 proposal/report and all existing files remain untouched.
- Read the full staged diff before commit; record privacy-check results for both new files exactly; do not claim a hook pass without observable evidence.
- Channel B records exact start HEAD, both commit SHAs, paths, checks run/not run, and all deviations.

## Restrictions

- No changes to the pinned R50-C1 baseline, original R55-C2 proposal/report, DECISION_LOG.md, NEXT_ACTIONS.md, CURRENT_STATE.md, SQL, tests, schemas or any existing file.
- No new decision or policy for non-F4 writers.
- No SQL parse/execute, PostgreSQL, DB, Lab, runtime, sudo, deployment or Production activity.
- No operational mechanism, automation, enforcement design or implementation.
- This remains a proposed successor; do not label it Owner-approved or a replacement baseline.
