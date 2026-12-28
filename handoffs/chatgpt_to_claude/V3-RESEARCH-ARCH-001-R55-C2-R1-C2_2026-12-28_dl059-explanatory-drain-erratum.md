# V3-RESEARCH-ARCH-001-R55-C2-R1-C2 — Correct the explanatory drain-sequence wording

**Task ID:** V3-RESEARCH-ARCH-001-R55-C2-R1-C2
**Date issued:** 2026-12-28
**Issued by:** ChatGPT (within the Owner-approved DL-059/DL-060 contract scope)
**Priority:** P1
**Execution branch:** task/V3-RESEARCH-ARCH-001-R55-C2-R1-C2-dl059-explanatory-drain-erratum
**Branch base:** 5cc5527789c14d9739a399cd73df8ebdd0c2118d

## Objective

Publish a narrow append-only erratum clarifying one inconsistent explanatory sentence in §5 of the Owner-accepted R55-C2-R1 successor document. Align the explanatory sequence with the exact drain scope in DL-059 without changing the accepted document, decision log entry or normative replacement text.

## Context

- Owner-accepted decision DL-059 in `DECISION_LOG.md`: stop admission of new application-writer operations; wait for **every already-started writer transaction** to complete (commit or rollback); only then open the barrier; keep application writers stopped until `RECONCILIATION_CLOSED`, then re-enable them.
- Owner-accepted DL-060 identifies R55-C2-R1 as the successor clarification for §§6.6 and 8.1.
- Accepted R55-C2-R1 document: `reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md`, blob `aa18e0b0ead23dc5264064fef6c0684be90bf619`.
- Its explanatory §5 step (b) currently says: “wait until every already-started application-writer transaction has committed or rolled back.”
- The proposed replacement text in §§6.1 and 6.2 already uses the broader all-started-writer-transaction wording consistent with DL-059. The §5 step (b) is therefore an internal explanatory inconsistency, not a new policy question.

## Scope

Create exactly one append-only erratum document that states §5 step (b) is clarified to read:

“wait until every already-started writer transaction has committed or rolled back.”

Explain that:
- admission stop and re-enable remain scoped to application writers;
- the drain requirement remains exactly as written in DL-059 and covers every already-started writer transaction;
- steps (a), (c), (d) and (e), the accepted §§6.6/8.1 replacement text, and all other R55-C2-R1 content remain unchanged;
- the erratum is an explanatory-text correction only and adds no mechanism, enforcement claim or new decision.

The erratum must cite DL-059 and DL-060 and identify the accepted R55-C2-R1 document by exact path and blob.

## Restrictions

- Do not edit, replace, re-commit or otherwise modify the accepted R55-C2-R1 document.
- Do not modify DL-059, DL-060, the pinned R50-C1 baseline, prior reports/reviews or any state document.
- Do not narrow DL-059's drain requirement to application-writer transactions.
- Do not define policy for F9 or any individual non-F4 writer; do not select a barrier/drain mechanism.
- No SQL, tests, PostgreSQL, DB/Lab/runtime, sudo, deployment, rollout or Production activity.
- No new architecture, policy, source of truth or operational mechanism.
- Preserve all historical evidence; do not overwrite any file.

## Expected deliverables

1. `reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1-ERRATUM-01.md`
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R55-C2-R1-C2-REPORT.md`

## Acceptance criteria

- The erratum identifies the exact §5(b) wording discrepancy.
- It provides the exact corrected sentence above.
- It clearly preserves the distinct scopes: application-writer admission/re-enable versus all-started-writer-transaction drain.
- It explicitly says the correction does not change DL-059, DL-060, §§6.6/8.1 replacement text, or the accepted R50-C1 baseline.
- It adds no mechanism or enforcement claim.
- The accepted R1 document blob remains `aa18e0b0ead23dc5264064fef6c0684be90bf619`; the pinned baseline blob remains `1f02e3888dd561fd379340296e2847f59d50dd1d`.
- Exactly two new paths are added in the task delta; no existing paths modified/deleted.
- Full staged diff is read before commit; privacy-check results are recorded exactly; no hook pass is claimed without observable evidence.
- Channel B records execution-start HEAD, document/report commit SHAs, paths, checks run/not run and deviations.

## Required verification

- Immediately before work, record the actual remote task-branch HEAD and confirm it is the Channel A-only branch based on `5cc5527789c14d9739a399cd73df8ebdd0c2118d`.
- Fetch/verify the exact DL-059 and DL-060 rows and the accepted R1 document blob.
- After writing, verify the erratum text against the exact DL-059 sentence.
- Compare execution-start HEAD to task tip and confirm exactly two added files and no modifications/deletions.
- Verify accepted R1 document and pinned baseline blobs are unchanged.
- No runtime or database tests are applicable or authorized.
