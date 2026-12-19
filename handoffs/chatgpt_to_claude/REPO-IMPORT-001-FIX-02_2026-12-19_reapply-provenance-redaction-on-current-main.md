# REPO-IMPORT-001-FIX-02 — Reapply accepted provenance redaction on current main

**Task ID:** REPO-IMPORT-001-FIX-02  
**Project:** Pi Shadow V3  
**Priority:** P1 — close current public-repository policy defect  
**Type:** Documentation-only corrective task  
**Assigned to:** Claude  
**Reviewer:** ChatGPT  
**Authority:** Existing Owner-approved DL-015 and repository rules in CLAUDE.md §3; no new policy decision is requested.

## 1. Context and proven finding

The independent review of REPO-IMPORT-001 found that current `main` (`affc7c1268dbfc30466ddf64bbcec0813d775284`) still contains a private source-host directory prefix in all 403 `Changes/notes` cells of `history/PROVENANCE_REGISTER.csv` and in the closing note of `history/PROVENANCE_REGISTER.md`.

These are new provenance documents. DL-015's exception applies only to the 403 original historical records under `history/v3-baseline/`. The current register content therefore conflicts with DL-015 and CLAUDE.md §3 / PISHADOW_V3.md §6.

An earlier correction was completed and independently accepted with documented deviations on branch `docs/REPO-IMPORT-001-PROVENANCE-REGISTER-REDACTION`, current HEAD `df8011f0a5b6ffaffed63e4e78834cb98a44f796`. That branch is 4 commits ahead / 15 behind current `main`, with merge base `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`; its task prohibited merging or changing other refs. Do not merge or cherry-pick that stale branch. Reproduce its already-reviewed two-file correction on a fresh branch based on the current `main`.

Reference review: `reviews/REPO-IMPORT-001-FIX-01-INDEPENDENT-REVIEW.md` on the earlier FIX-01 branch. It accepted the correction with documented deviations and verified preservation of all immutable fields and the 403 original baseline blobs.

## 2. Objective

Remove the private source-host directory prefix from the current public provenance-register contents, using the previously accepted FIX-01 replacement wording, while preserving all required provenance information and all original historical records.

## 3. Exact scope

Modify only:
1. `history/PROVENANCE_REGISTER.csv`
2. `history/PROVENANCE_REGISTER.md`

Use the accepted FIX-01 corrected versions as the reference for intended content:
- CSV Changes/notes replacement for all 403 rows: `none; original source-host path intentionally withheld from public register under CLAUDE.md §3 / DL-015`
- Markdown register: remove the private source-host directory from the closing note and accurately state that the CSV is the complete ten-field machine-readable register while the Markdown table is a concise reader view omitting Import date and Changes/notes.

Preserve:
- all 403 CSV rows and all 403 Markdown provenance rows;
- Source IDs, source filenames, version/date, SHA-256 values, import dates, destination paths, transformation, category and verification status;
- all original baseline files byte-for-byte;
- all manifest cross-check findings, duplicate groups and excluded-source records.

## 4. Branch and publication restrictions

- Create a fresh task branch from exactly `main` SHA `affc7c1268dbfc30466ddf64bbcec0813d775284`, named `docs/REPO-IMPORT-001-PROVENANCE-REGISTER-REDACTION-R2`.
- Re-read remote `main` immediately before branch creation. If it differs from the stated base, stop and report; do not rebase or silently change the task base.
- Commit and push only this new task branch under DL-016.
- Do not merge, cherry-pick, rebase, amend, reset, force-push, rewrite history, or change any other branch ref.
- Do not publish to `main`.
- Do not create a raw diff/patch artifact that reproduces the removed private source-host directory prefix. The Git commit diff will necessarily show deleted parent lines; do not duplicate that content in any new file or report.
- Do not edit any file under `history/v3-baseline/`.

## 5. Required verification

Before commit, report actual results for:
1. Private source-host directory prefix occurs zero times in the current CSV and Markdown register contents and in any newly added file content.
2. CSV has exactly 403 data rows; Markdown has exactly 403 provenance rows.
3. Source IDs remain unique and ordered from `SRC-0001` through `SRC-0403`.
4. All immutable CSV fields other than Changes/notes are identical to the current-main base; only Changes/notes changes, uniformly across all 403 rows.
5. The 403 baseline paths and Git blob IDs are unchanged from base `affc7c1268dbfc30466ddf64bbcec0813d775284`.
6. The Markdown table's 403 rows and hashes remain unchanged; only the schema-description sentence and closing note are corrected.
7. No manifest cross-check result, duplicate grouping or excluded-source record changes.
8. `git diff --check` is clean.
9. Markdown link check passes; report count and exclusions.
10. Full staged diff reviewed; only the two allowed files changed.

Do not claim source-host SHA-256 values were independently recalculated; that is outside this task's access scope. Distinguish Git tree/blob identity from source-host SHA-256 verification. Report that the old prefix remains visible in older public Git history and deletion-side diffs; no history rewrite is authorized.

## 6. Deliverables

- Updated `history/PROVENANCE_REGISTER.csv`.
- Updated `history/PROVENANCE_REGISTER.md`.
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-FIX-02-REPORT.md`.
- Dedicated work commit followed by a separate report commit.
- Task branch pushed; report exact work/report commit SHAs and final remote branch HEAD.

## 7. Acceptance criteria

- Current provenance-register contents contain no private source-host directory prefix.
- All immutable provenance fields and the 403 original historical files remain unchanged.
- Markdown/CSV schema description is accurate.
- All required checks have actual reported results and stated limitations.
- Only the new task branch is pushed; no `main` or other branch ref is changed.

This task closes only the current-content provenance-register defect. It does not erase the prefix from older public Git history, resolve manifest discrepancies, alter DL-015, perform the broader pre-deployment security review, or authorize production actions.