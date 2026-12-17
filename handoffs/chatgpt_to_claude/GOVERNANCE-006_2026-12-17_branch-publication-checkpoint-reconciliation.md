# GOVERNANCE-006 — Branch-publication checkpoint reconciliation

**Date:** 2026-12-17  
**Type:** Documentation-only, repository-state reconciliation  
**Publication target:** This task branch only: `docs/GOVERNANCE-006-branch-publication-checkpoint-reconciliation`.  
**Explicit restriction:** DO NOT merge, fast-forward, cherry-pick, or otherwise publish this task branch, GOVERNANCE-004, or GOVERNANCE-005 to `main`. Do not change any existing branch ref.

## 1. Purpose

Record the remote branch-publication checkpoints for GOVERNANCE-004 and GOVERNANCE-005 and reconcile the repository state documents without violating either task's publication boundary.

This task is a narrow follow-up to the independently accepted GOVERNANCE-004 and GOVERNANCE-005 task branches. It does not reopen either task's accepted content.

## 2. Fixed facts supplied for this task

The following refs were read directly from GitHub immediately before creating this task branch:

- `main`: `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`.
- GOVERNANCE-004 branch `docs/GOVERNANCE-004-governance003-publication-checkpoint`: `ca896d0e6120702b1734eeeb6b3629c72297daff`.
- GOVERNANCE-005 branch `docs/GOVERNANCE-005-bootstrap-and-review-status-reconciliation`: `60d958ac7818a00425c42ed819edce36997aa518`.
- GOVERNANCE-004 independent review status: ACCEPTED — TASK BRANCH COMPLETE; DO NOT PUBLISH TO `main`.
- GOVERNANCE-005 independent review status: ACCEPTED WITH DOCUMENTED DEVIATIONS — TASK BRANCH ONLY.
- GitHub compare reports both branches are based on `2b7ac156...`, with zero commits behind `main`; GOVERNANCE-004 is 4 commits ahead and GOVERNANCE-005 is 5 commits ahead (the latter includes the BOOTSTRAP-001 review ancestor).
- The branches remain separate remote refs. The observed branch heads above are current observations at task creation, not push timestamps.

**Push times:** NOT RECORDED. Do not infer a push time from commit author/committer timestamps or from the time of this task.

## 3. Required work

1. Inspect the current task branch and the two named remote refs. Confirm the fixed SHAs still match; if any ref has moved, stop and report the mismatch without guessing or overwriting.
2. Read the current `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, GOVERNANCE-004 report/review and GOVERNANCE-005 report/review from their authoritative branches.
3. Make the smallest additive documentation changes on this task branch:
   - Record the observed remote branch-publication checkpoint for GOVERNANCE-004 at `ca896d0...`, clearly marked **branch only / NOT main**.
   - Record the observed remote branch-publication checkpoint for GOVERNANCE-005 at `60d958a...`, clearly marked **branch only / NOT main**.
   - State that exact push times are NOT RECORDED.
   - Keep the existing GOVERNANCE-004 prohibition on publication to `main` intact.
   - Keep GOVERNANCE-005's accepted task-branch-only disposition intact.
   - Reconcile `NEXT_ACTIONS.md` so the GOVERNANCE-004 and GOVERNANCE-005 task/review/checkpoint work is not represented as pending where it is already accepted, while preserving all unrelated OPEN and WAITING FOR OWNER items.
   - Do not claim that the missing `77548dc...` main-publication checkpoint is resolved unless you independently verify and record that separate event from the appropriate source. This task does not authorize changing or publishing its candidate branch.
4. Preserve historical checkpoint rows and append new rows/notes; do not rewrite historical facts or invent push timestamps.
5. Produce a completion report and a work patch. The patch must represent the state-document work diff, not include its own report commit.
6. Run the repository's existing documentation checks if available and report exact commands/results. Clearly distinguish checks actually run from checks merely inherited from prior reports.
7. Do not inspect or change runtime, database, Ledger, systemd, host, production, implementation, secrets, or imported history content. No code changes.
8. Commit and push only this task branch under the standing routine authorization. Do not update `main` or any other branch.

## 4. Acceptance criteria

- Both fixed remote refs are confirmed unchanged or the task stops with a clear mismatch report.
- The two branch-only publication checkpoints are recorded with exact SHAs and no inferred push times.
- No statement implies GOVERNANCE-004 or GOVERNANCE-005 is on `main`.
- GOVERNANCE-004's explicit no-main-publication boundary is preserved.
- Unrelated open items, including the `77548dc...` checkpoint and Owner-reserved items, remain open unless separately proven by existing authoritative evidence.
- `CURRENT_STATE.md` and `NEXT_ACTIONS.md` remain internally consistent.
- Report, patch, checks, changed paths, commit SHAs, and remaining uncertainties are documented.
- Task branch is pushed; `main` remains unchanged.

## 5. Stop conditions

Stop without making changes if:
- either fixed ref differs from the SHA above;
- source documents contradict the accepted reviews in a way that cannot be resolved additively;
- completing the task would require changing `main`, an existing branch ref, Owner decisions, publication policy, or any production/runtime state;
- any destructive or irreversible operation appears necessary.

## 6. Required completion report

Report:
- observed refs before and after;
- exact changed paths;
- work and report/patch commit SHAs;
- branch push result (exact push time NOT RECORDED unless the push output provides it);
- checks actually executed and their results;
- deviations and unresolved items;
- explicit confirmation that `main` and other existing refs were not changed.
