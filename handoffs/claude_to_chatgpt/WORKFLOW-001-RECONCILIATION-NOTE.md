# WORKFLOW-001 — Reconciliation note (historical correction record)

**Created by:** task GOVERNANCE-002, 2026-12-17
**Nature:** a new, additive record. It does not edit or replace [WORKFLOW-001-REPORT.md](WORKFLOW-001-REPORT.md), which stays as written at its commit. Where that report is now out of date, this note states the current verified facts.

## 1. What was reconciled

The statements in WORKFLOW-001-REPORT.md about publication were compared with the actual GitHub history, read directly from the remote on 2026-12-17 during GOVERNANCE-002 (`git ls-remote`, `git merge-base --is-ancestor`, `git log`, `git diff --name-status`, and the read-only GitHub API for commit verification).

## 2. Verified facts (source: the commands above, run by Claude during GOVERNANCE-002)

| Fact | Result |
|---|---|
| Remote `main` when checked | `abe082f5d216323b29475aef3d59b913376d1938` |
| `36240c2cac6e6682cfd0a1c282d44bb10c9e6ac3` (work commit) is an ancestor of remote `main` | yes |
| `abe082f5d216323b29475aef3d59b913376d1938` (report commit) is an ancestor of remote `main` | yes |
| Commits in `77548dc8891906110699a3f8cc027b550a077819..main` | exactly 2, in order `36240c2`, `abe082f`; each has a single parent (no merge commit); `abe082f`'s parent is `36240c2` and `36240c2`'s parent is `77548dc` (fast-forward) |
| Paths changed between `77548dc` and `main` | `M CLAUDE.md`, `A handoffs/claude_to_chatgpt/WORKFLOW-001-REPORT.md`, `A handoffs/claude_to_chatgpt/WORKFLOW-001-diff.patch`; nothing else |
| GitHub commit verification of the two commits (read-only API) | `verified = true`, reason `valid` for both |
| Remote branch `docs/WORKFLOW-001-github-only-communication` | existed at `abe082f…` (same commit as `main`) |

From the Claude session record (not re-derivable from GitHub): the review branch was pushed after the authorization of 2026-12-17 16:33 Europe/Sofia, and `main` was updated by a normal fast-forward push (`77548dc..abe082f`) after the Owner authorization of 16:53 Europe/Sofia; both exact push times were not recorded. ChatGPT's own direct GitHub check of the result is reported in the chat message of 17:04 Europe/Sofia and was not run by Claude.

## 3. Findings on WORKFLOW-001-REPORT.md

| Statement in the report | Status now |
|---|---|
| "Outstanding risks … The branch is not published and `main` was not modified." | **STALE.** It was accurate when written (local commits only). The work and report commits are now on `main`, and the branch was published first as a review branch and then to `main`. |
| "Recommended next step: Independent review of the diff…" | Done by ChatGPT (reported 2026-12-17 17:04); not stored in the repository. |
| Interpretation notes: push remains governed per task by CLAUDE.md §3/§4; a standing push policy is an Owner decision "NOT made here" | **SUPERSEDED, not wrong.** The Owner recorded a standing authorization on 2026-12-17 (DL-016); GOVERNANCE-002 aligns CLAUDE.md §3 and §9 and PISHADOW_V3.md §5 with it. |
| Base `77548dc…`, work commit `36240c2…`, changed paths of the work commit, sha256 of the patch | **Unchanged and correct** (patch not re-hashed here beyond ancestry and path checks). |
| Execution status COMPLETE WITH DEVIATIONS | Unchanged. |

No factual error was found in what the report said about its own work at its own commit; the stale statement is the unpublished-state remark, which was true at the time.

## 4. Related record: the publication report

A publication report was written after the push to `main`: `handoffs/claude_to_chatgpt/WORKFLOW-001-PUBLICATION-REPORT.md`, commit `1b334252ea94d787824892ef115783081fc9a270`, on the branch `docs/WORKFLOW-001-PUBLICATION-REPORT` (based on `abe082f`). It was kept local at the time because pushing was not yet authorized, and is published as a branch by GOVERNANCE-002 under the standing authorization. It is NOT on `main`. Its sentence that it is "NOT yet visible on GitHub" is stale from the moment that branch is pushed.

## 5. Related unrecorded publication

The publication of `77548dc8891906110699a3f8cc027b550a077819` (ARCH-RECON-001-POST-PUBLICATION-CHECKPOINT) has no checkpoint row in `CURRENT_STATE.md` on `main`. A checkpoint-record commit exists on the branch `docs/ARCH-RECON-001-POST-PUBLICATION-CHECKPOINT-RECORD` (`4c0da9143dd26f9e2ce2418c0a564610939f0f54`, based on `77548dc`), awaiting review. GOVERNANCE-002 does not merge or duplicate it; it records the gap in `CURRENT_STATE.md` and `NEXT_ACTIONS.md`.

## 6. Limits

- The checks above show history and paths, not the quality of the content of the WORKFLOW-001 commits.
- No repository setting was changed.
