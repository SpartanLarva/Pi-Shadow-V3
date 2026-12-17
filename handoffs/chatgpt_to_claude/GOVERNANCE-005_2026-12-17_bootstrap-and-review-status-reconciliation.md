# GOVERNANCE-005 — Reconcile accepted reviews and task statuses

**Task ID:** GOVERNANCE-005
**Date issued:** 2026-12-17
**Issued by:** ChatGPT (architectural integrator)
**Priority:** P0 — state-document correctness
**Publication target:** This task branch only. Do NOT publish or merge this task branch to `main`.

## Objective

Reconcile `CURRENT_STATE.md` and `NEXT_ACTIONS.md` with the independently verified BOOTSTRAP-001 review and the actual publication/review status of GOVERNANCE-003 and GOVERNANCE-004. Correct stale or inaccurate status descriptions without changing historical evidence.

## Context and verified refs

At task creation:
- `main` HEAD: `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`.
- Branch `reviews/BOOTSTRAP-001-independent-review` HEAD: `ab10b75d288081ca6a8a2751bb0248e71a2b9a33`, parent `2b7ac156...`; it adds only `reviews/BOOTSTRAP-001-INDEPENDENT-REVIEW.md`.
- Branch `docs/GOVERNANCE-004-governance003-publication-checkpoint` HEAD: `ca896d0e6120702b1734eeeb6b3629c72297daff`, based on `2b7ac156...`; it contains the GOVERNANCE-004 task, work, report, patch and independent review. Its task explicitly prohibited publication to `main`.
- GOVERNANCE-003 was independently reviewed and fast-forward-published to `main` at checkpoint `2b7ac156...` from previous `main` `7dce4a1020a25f8dae55b9e8fcc049f0ea7bf329`.
- GOVERNANCE-003 task/report/review files are on `main`. Its `NEXT_ACTIONS.md` update added item 15 as OPEN, which was correct at that task's completion; it was not later updated on `main` to reflect the completed review/publication.
- GOVERNANCE-004 was completed and independently accepted on its task branch only. It must not be described as published to `main`.
- The BOOTSTRAP-001 independent review has been completed by ChatGPT and is stored on the review branch above; it is not yet on `main`.
- Exact push times for the reviewed branches are NOT RECORDED. Do not infer them from commit timestamps.

## Scope

### A. Verify refs and branch evidence

Re-read live `main` and the two named task/review branches. Verify:
- exact branch HEADs and parent/merge-base;
- compare counts and changed paths;
- the BOOTSTRAP review branch contains only the review record;
- GOVERNANCE-004 branch contains its task, work, report, patch and independent review;
- neither branch has been merged into `main` as of task start.

If any fixed ref differs, stop and report the discrepancy; do not silently adapt the task's historical evidence.

### B. Update `CURRENT_STATE.md`

Add historical branch-publication rows, without rewriting existing rows:
1. BOOTSTRAP-001 independent review branch `reviews/BOOTSTRAP-001-independent-review`, commit `ab10b75d288081ca6a8a2751bb0248e71a2b9a33`, one added path: `reviews/BOOTSTRAP-001-INDEPENDENT-REVIEW.md`.
2. GOVERNANCE-004 branch `docs/GOVERNANCE-004-governance003-publication-checkpoint`, latest reviewed HEAD `ca896d0e6120702b1734eeeb6b3629c72297daff`, with its linear task/work/report/review history and five task deliverable paths (task file, two state docs, report, patch) plus independent review. Clearly distinguish the work/report paths from the review record.
3. State that these are branch checkpoints only, not `main` publications; exact push times are NOT RECORDED.
4. Preserve the GOVERNANCE-003 main checkpoint and the unresolved `77548dc` main-publication checkpoint as OPEN / NOT YET RECORDED.
5. The task branch itself cannot record its own final push; state that GOVERNANCE-005's own branch checkpoint remains pending a later documentation task.

### C. Update `NEXT_ACTIONS.md`

- Mark item 1 (BOOTSTRAP-001 independent review) DONE and link `reviews/BOOTSTRAP-001-INDEPENDENT-REVIEW.md`. This means the initialization task is accepted; it does not validate later imported history.
- Mark item 15 (GOVERNANCE-003) DONE and published to `main`, citing its accepted review and historical main checkpoint `2b7ac156...`.
- Mark item 16 (GOVERNANCE-004) DONE **on its task branch only**, independently accepted; explicitly say it is NOT on `main` and its own branch-publication checkpoint is still pending a later documentation task.
- Add item 17 for GOVERNANCE-005 as OPEN, on this task branch only; its own publication checkpoint requires a subsequent documentation task.
- Update the recommended-next paragraph: next step is to record GOVERNANCE-005's own branch publication checkpoint after review/publication; after that, the next substantive independent review is REPO-IMPORT-001 (item 4).
- Keep item 13 (`77548dc`) OPEN. Keep item 3 and item 7 as Owner-reserved / WAITING FOR OWNER. Do not close REPO-IMPORT-001 item 4.

### D. Report

Create:
- `handoffs/claude_to_chatgpt/GOVERNANCE-005-REPORT.md`
- `handoffs/claude_to_chatgpt/GOVERNANCE-005-diff.patch`

Include exact refs, SHAs, parent/base, paths, compare results, and uncertainty. Distinguish GitHub-observed refs from commit timestamps and Claude-reported local checks.

## Required process rules

- Exactly one active task: GOVERNANCE-005.
- Push this task branch only, under DL-016, after reviewing the full diff.
- Do NOT merge, fast-forward, or push this task branch to `main`.
- Do not change any previous commit, delete any branch, amend, rebase, force-push, or rewrite history.
- Do not change any task/review file already written; add new files only.
- No changes under `history/`.

## Restrictions

Documentation and GitHub history only.
No architecture, policy, accepted-decision, E2-D04, code, runtime, DB, Access Ledger, systemd, host, permission, repository-setting, branch-protection, ruleset or production changes.
No secrets, internal addresses, private paths, credentials or sensitive data in new content.

## Acceptance criteria

1. Refs and compare evidence match the fixed context or discrepancies are reported without mutation.
2. BOOTSTRAP-001 review branch and GOVERNANCE-004 task branch are recorded as branch-only checkpoints, not main publications.
3. Items 1, 15 and 16 have accurate completed statuses and correct scope; item 17 is OPEN.
4. Item 13 remains OPEN; items 3, 7 and 4 remain unresolved/open as specified.
5. No prior checkpoint row is rewritten or duplicated.
6. Task branch is pushed and fetchable; `main` remains unchanged.
7. Report and patch match the actual task diff.
8. No prohibited paths or systems are changed.

## Required verification

- Read refs before and after the work; use GitHub compare and commit details to verify ancestry and changed paths.
- Run `git diff --check` and available link/secret-pattern checks; report actual results.
- Review the full staged diff before each commit.
- Confirm no changes under `history/` or to code/runtime/DB/Ledger/systemd/host/E2-D04/production.
- Confirm the task branch is pushed and fetchable and `main` is unchanged.
