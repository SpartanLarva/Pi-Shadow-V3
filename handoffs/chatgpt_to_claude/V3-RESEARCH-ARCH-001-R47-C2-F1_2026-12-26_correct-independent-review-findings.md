# V3-RESEARCH-ARCH-001-R47-C2-F1 — Correct R47-C2 independent-review findings

**Task ID:** V3-RESEARCH-ARCH-001-R47-C2-F1
**Date issued:** 2026-12-26
**Issued by:** ChatGPT (within the Owner-approved project scope and DL-016)
**Priority:** P0

## Objective

Create an append-only successor to the R47-C2 F4 policy draft that resolves independent-review findings R47-C2-R01 through R47-C2-R04, and issue a follow-up Channel B report that accurately records the R47-C2 execution deviation R47-C2-R05. Preserve the accepted policy decisions DL-047–DL-052 and the overall PROPOSED — NOT APPROVED status.

## Context

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Task branch: `task/V3-RESEARCH-ARCH-001-R47-C2-F1-review-corrections`.
- Base / reviewed R47-C2 commit: `c77f1dc166986b32cf9914cbcb1f94f9f68ce398`.
- Actual base commit's parent / R47-C2 execution-start HEAD: `a5de3039d97d9fcead7fb06eb57156c3c99a5d88`.
- R47-C2 draft: `reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md`.
- R47-C2 Channel B report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C2-REPORT.md`.
- Independent review: `reviews/V3-RESEARCH-ARCH-001-R47-C2-INDEPENDENT-REVIEW.md` on `review/V3-RESEARCH-ARCH-001-R47-C2-independent-review`, commit `04a2b6e989a71f51cf497f601cfce28b8391aec3`, verdict **FAIL — CORRECTION REQUIRED**.
- Governing decisions: DL-044–DL-052. In particular, DL-047–DL-052 are settled; this task makes no new policy decision.
- R47-C2's two-file scope, branch isolation, exact parent and grant-line equality were independently verified. `main` and `development/v3-build` remain unchanged at their verified refs.
- R47-C2 independent-review findings:
  - R01 MAJOR: read-first paragraph wrongly says all proposed result names and reason values remain PROPOSED / Owner-reserved.
  - R02 MAJOR: §7.9a A's DECISION evidence class lists only DL-044–DL-046.
  - R03 MINOR: §7.9a B says every reason-set enlargement needs a named producer, narrower than DL-047's identified producer/consumer need.
  - R04 MINOR: matrix row 18 omits the NULL reason precondition, despite row 18a and D-6-before-D-7 ordering.
  - R05 MAJOR: full staged diff was not reviewed before the R47-C2 commit; the report says this was NOT YET RUN, and the Owner confirms long diff lines were displayed truncated. The prior report's COMPLETE status overstates the task acceptance state.

## Scope

Documentation and evidence only.

1. Read the independent review and the exact R47-C2 draft/report and governing decision entries.
2. Create a complete, self-contained, append-only successor draft based on R47-C2, applying only R01–R04:
   - **R01:** Replace the stale read-first sentence. Clearly state that the F4 result names and ordinary caller reason rules decided by DL-047, DL-048 and DL-052 are OWNER-ACCEPTED, while the overall design draft remains PROPOSED — NOT APPROVED and NOT EXECUTED.
   - **R02:** Update §7.9a A's DECISION evidence class to include DL-047–DL-052, or define the class generically and list all governing decisions relevant to this policy section.
   - **R03:** Replace “named producer” with the exact DL-047 criterion: an identified producer or consumer need, together with a separate Owner decision. Do not narrow or expand the accepted wording.
   - **R04:** Make matrix row 18 explicitly state `p_reason NULL`, so it is distinct from row 18a (non-NULL reason → R7 before the hold check).
3. Reconcile the R47-C2 Channel B execution status in a new follow-up report. The complete staged diff was not reviewed before the R47-C2 commit; this cannot be retroactively claimed. Mark the R47-C2 execution **COMPLETE WITH DEVIATIONS**, identify R47-C2-R05, and distinguish post-commit independent review from pre-commit verification. The original R47-C2 report is historical and must not be overwritten.
4. Preserve all prior R47-C1 and R47-C2 history with explicit supersession notes where needed.
5. Produce exactly two new deliverable files relative to the actual execution-start HEAD.

## Restrictions

- No SQL/DDL edits, parsing, execution, linting or tests.
- No database, Lab, runtime, guarded-data, exchange, host or Production access.
- No implementation or changes to code/configuration, grants, schema, functions, state machines, locks or transaction behavior.
- Do not change `main` or `development/v3-build`; do not merge or publish to them.
- Do not edit or overwrite the R47, R47-C1, R47-C2, R47-C2 report, R47-C2 independent review or R46 historical files. Use uniquely named successor files and a new follow-up report.
- Do not change `DECISION_LOG.md`; DL-047–DL-052 already govern.
- Do not change any accepted policy semantics or add new Owner-reserved choices.
- Do not state that the pre-commit full staged diff review occurred for R47-C2. A complete review of the new F1 staged diff is required before the new commit.
- Do not claim tests, scans, hook output, or other checks unless actually run and evidenced. If a hook's output is not visible, say so and distinguish inference from observation.
- Follow public-repository restrictions in `PISHADOW_V3.md` §6 and all `CLAUDE.md` rules.

## Expected deliverables

Exactly two new files relative to the execution-start HEAD:

1. `reviews/V3-RESEARCH-ARCH-001-R47-C2-F1-FINAL-CORRECTED-DRAFT.md` — complete successor draft incorporating R01–R04.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C2-F1-REPORT.md` — follow-up Channel B report, explicitly superseding the R47-C2 report's execution-status classification without overwriting it.

The Channel A task file is already present before execution-start HEAD and is not one of the two deliverables.

## Acceptance criteria

- R01–R04 are corrected exactly as specified and independently cross-checked against DL-047–DL-052.
- The read-first paragraph no longer calls accepted F4 names/reasons proposed or Owner-reserved; it still says the overall draft is not approved.
- §7.9a A correctly identifies DL-047–DL-052 as accepted decisions relevant to this policy.
- Future reason extensions require an identified producer/consumer need and a separate Owner decision, matching DL-047.
- Matrix row 18 explicitly has `p_reason NULL`; row 18a retains the non-NULL/R7 result due to D-6 preceding D-7.
- R1–R9, F4 edges, check order, F5 internal reason separation, stored/caller-set distinction, P-36 exclusion, grants, locks and transaction boundaries remain unchanged.
- The new follow-up report classifies the original R47-C2 execution as **COMPLETE WITH DEVIATIONS**, states that the pre-commit complete staged diff review did not occur, and does not claim otherwise. It accurately reports the current F1 execution and checks.
- Historical files are untouched; exactly two new deliverable paths exist relative to execution-start HEAD.
- The complete new staged diff is reviewed before the F1 commit; actual commands and outcomes are reported.
- Overall successor status remains **PROPOSED — NOT APPROVED; NOT EXECUTED**. No implementation is authorized.

## Required verification

1. Read the actual remote F1 task-branch HEAD immediately before work and use it as execution-start HEAD.
2. Recheck DL-047–DL-052 from `DECISION_LOG.md`; no new decision is required.
3. Verify R01–R04 line by line in the new draft; repeat a targeted search for stale wording and report exact results.
4. Verify the decision taxonomy, reason mapping, check order, matrix rows 15a/18/18a, F5 separation, P-36 exclusion, F4 edge set and all GRANT/REVOKE lines against R47-C2.
5. Review the complete staged diff (`git diff --cached`) before committing the new files; record that it was actually reviewed.
6. Run applicable documentation/privacy checks and the pre-commit hook if available; record exact commands and observed output. Do not infer a hook pass from commit success if output is unavailable.
7. Verify exactly two added deliverable paths relative to execution-start HEAD and no modifications to historical files; verify remote task-branch HEAD after push.
8. SQL parsing/execution, database, Lab, runtime, tests, guarded-data and Production operations remain NOT RUN / NOT ACCESSED.
