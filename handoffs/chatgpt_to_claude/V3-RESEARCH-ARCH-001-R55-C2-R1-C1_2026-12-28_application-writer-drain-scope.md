# V3-RESEARCH-ARCH-001-R55-C2-R1-C1 — Bound the drain requirement to application writers

**Task ID:** V3-RESEARCH-ARCH-001-R55-C2-R1-C1
**Date issued:** 2026-12-28
**Issued by:** ChatGPT
**Priority:** P1
**Execution branch:** task/V3-RESEARCH-ARCH-001-R55-C2-R1-C1-application-writer-drain-scope
**Branch base:** 6bd73ee13bc515d009409ef63bf1dd6f222e1d66 (state-synchronized R55-C2 task branch)
**Claude execution-start HEAD:** resolve exact remote tip immediately before work and record it in Channel B.

## Objective

Make one narrow textual correction to the R55-C2-R1 proposed successor document. The independent review found that the actual proposed §6.1 and §8.1 passages broaden DL-059's drain requirement from application-writer transactions to all writer transactions.

## Required reading

Read in full:
- reviews/V3-RESEARCH-ARCH-001-R55-C2-R1-INDEPENDENT-REVIEW.md on review branch review/V3-RESEARCH-ARCH-001-R55-C2-R1-independent-review (commit 7d9590ef7a2d73e4bfb363a9ffaef2b84b690b8a).
- reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md (R55-C2-R1 proposal).
- DECISION_LOG.md DL-059.
- Pinned baseline blob 1f02e3888dd561fd379340296e2847f59d50dd1d, §6.6 and §8.1.

## Required correction

Create one append-only successor proposal:

reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1-C1.md

Do not edit or overwrite the R55-C2-R1 document or report.

Change only these exact scope points in the proposed replacement passages:
1. In proposed §6.1, rename the subheading “All writers (procedural, as in the existing paragraph)” to “Application writers (procedural)”.
2. In proposed §6.1, replace “every already-started writer transaction has committed or rolled back” with “every already-started application-writer transaction has committed or rolled back”.
3. In proposed §8.1 final row, replace “drain every started writer transaction” with “drain every already-started application-writer transaction”.

Preserve the general observation that the database barrier cannot stop a writer already in flight, nor application code bypassing functions with a privileged role. Do not convert that observation into a requirement to drain every category of writer.

The explanatory section 5 already uses “every already-started application-writer transaction”; keep it unchanged. Keep all other text, especially the corrected non-F4 wording in both proposed replacement passages, unchanged.

## Acceptance criteria

- The three exact scope corrections above are present.
- The procedural sequence remains: stop admission of new application-writer operations; drain every already-started application-writer transaction to commit or rollback; only then open the barrier; keep application writers stopped until RECONCILIATION_CLOSED; then re-enable them.
- No policy or drain requirement is introduced for F9 restore functions or other non-application writers.
- F4/DL-059 semantics remain unchanged: start-of-call D-1 before locks, no second check under slot lock, R1 precedence including unknown attempt ID.
- The original non-F4 under-slot-lock statement remains explicitly preserved in proposed §6.1 and §8.1; its relationship to §7.4 P0 remains OPEN; no non-F4 check ordering is selected.
- Traceability rows 8 and 9 remain unchanged and accurate.
- Pinned baseline blob remains 1f02e3888dd561fd379340296e2847f59d50dd1d; original R55-C2 and R55-C2-R1 documents/reports are untouched.
- Exactly two new paths in Claude's task delta: the C1 successor proposal and its Channel B report.
- Full staged diff is read before commit; privacy-check results for both new files are recorded exactly; do not claim a hook pass without observable evidence.
- Channel B records execution-start HEAD, document/report commit SHAs, paths, checks run/not run and deviations.

## Restrictions

- No changes to any existing file, including the pinned baseline, earlier proposals/reports/reviews, DECISION_LOG.md, NEXT_ACTIONS.md or CURRENT_STATE.md.
- No new decision or policy for F4, non-F4 writers or F9 restore functions.
- No SQL parse/execute, tests, PostgreSQL, DB, Lab, runtime, sudo, deployment or Production activity.
- No operational mechanism or enforcement design.
- C1 remains a proposed successor, not an Owner-approved replacement.
