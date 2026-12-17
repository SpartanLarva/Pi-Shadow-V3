# REPO-IMPORT-001-FIX-01 — Public provenance-register path redaction

**Task ID:** REPO-IMPORT-001-FIX-01  
**Project:** Pi Shadow V3  
**Priority:** P0 — public-repository policy conformance  
**Type:** Documentation-only corrective task  
**Assigned to:** Claude  
**Reviewer:** ChatGPT  
**Authority:** Existing Owner-approved policy DL-015 and repository rules in CLAUDE.md §3; no new policy decision is requested.

## 1. Context and proven finding

During independent review of REPO-IMPORT-001, ChatGPT verified on GitHub `main`:
- `history/v3-baseline/` contains exactly 403 tracked files.
- `history/PROVENANCE_REGISTER.md` and `.csv` each contain 403 unique source IDs.
- The CSV records include the private source-host path `/tmp/Project/` in the Changes/notes field for all 403 rows.
- The Markdown register repeats that private path in its global closing note.
- The path occurs 403 times in the CSV and once in the Markdown register.
- These two provenance files are new repository documentation, not members of the 403 original historical files.

This conflicts with:
- DL-015, whose narrow exception applies only to the 403 original records under `history/v3-baseline/`;
- CLAUDE.md §3, which prohibits internal/private filesystem paths in new documents and future commits.

This task corrects only the derived provenance metadata. It does not challenge or widen DL-015.

## 2. Objective

Remove the private source-host filesystem path from the public provenance register while preserving the provenance information required by REPO-IMPORT-001.

Also make the Markdown register's relationship to the CSV explicit: the CSV is the complete field-level register; the Markdown table is a concise reader view. Do not claim that the two tables have identical columns/rows when the Markdown view omits Import date and Changes/notes.

## 3. Exact scope

Modify only:
1. `history/PROVENANCE_REGISTER.csv`
2. `history/PROVENANCE_REGISTER.md`

For each of the 403 CSV records:
- Remove the `/tmp/Project/<source path>` value from Changes/notes.
- Replace it with a neutral statement such as: `none; original source-host path intentionally withheld from public register under CLAUDE.md §3 / DL-015`.
- Preserve Source ID, Source filename, Source version/date, SHA-256, Import date, Destination path, Transformation, Category and Verification status exactly.
- Preserve the fact that the source records were copied byte-for-byte; do not imply that source paths are part of the imported source document.

In the Markdown register:
- Remove the `/tmp/Project/` path from the global closing note.
- Replace the phrase claiming the CSV has “identical rows” with wording that accurately describes the CSV as the full machine-readable field set and the Markdown table as a concise reader view.
- Preserve all 403 rows, hashes, destinations, IDs, categories and verification labels.
- Keep the existing statement that the original records were copied byte-for-byte, as a reported import fact; do not upgrade it to a new independently verified source-host claim.

## 4. Strict restrictions

- **DO NOT edit, rename, reformat, delete or rewrite any file under `history/v3-baseline/`.**
- Do not change any SHA-256 value, Source ID, source filename, import date, destination path, category, verification status, manifest cross-check result, duplicate grouping or excluded-source record.
- Do not alter DL-015, CLAUDE.md, PISHADOW_V3.md, CURRENT_STATE.md, NEXT_ACTIONS.md, reports or any other file.
- Do not investigate or resolve the five manifest conflicts or two missing manifest references.
- Do not import any of the six excluded sources.
- No code, configuration, database, runtime, service, host or production operations.
- No publication to `main`, no merge, fast-forward, cherry-pick or other branch-ref change outside this task branch.

## 5. Required verification

Before commit, record actual outputs for:
1. `/tmp/Project/` occurs zero times in both provenance files and in the two-file diff.
2. Exactly 403 CSV data rows and 403 Markdown provenance rows remain.
3. Source IDs remain unique and unchanged (`SRC-0001` through `SRC-0403`).
4. All immutable CSV fields listed in §3 remain identical to the pre-task version. Only Changes/notes may change.
5. The 403 baseline paths and their Git blob IDs are unchanged from task base `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`.
6. The five manifest conflicts, ten differing entries, two missing references, 17 duplicate-content groups and six excluded sources remain unchanged.
7. `git diff --check` is clean.
8. Markdown link check passes; report count and exclusions.
9. Full staged diff reviewed; only the two allowed files changed.

Do not claim source-host SHA-256 values were independently recalculated in this task. The source host is not part of this task's access scope. Distinguish Git tree/blob identity from the historical source-host SHA-256 claim.

## 6. Deliverables

- Updated `history/PROVENANCE_REGISTER.csv`.
- Updated `history/PROVENANCE_REGISTER.md`.
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-FIX-01-REPORT.md`.
- A patch file `handoffs/claude_to_chatgpt/REPO-IMPORT-001-FIX-01-diff.patch`.
- A dedicated work commit followed by a separate report/patch commit.

## 7. Git publication target

Task branch: `docs/REPO-IMPORT-001-PROVENANCE-REGISTER-REDACTION`  
Base `main` SHA: `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`  
**Publication target: this task branch only.** Push this task branch under the standing routine authorization in DL-016. Do not publish any commit to `main`. Do not modify any other branch ref.

Before pushing, re-read `main` and confirm it is still `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`. If it differs, stop and report; do not rebase or change the task base.

## 8. Acceptance criteria

Task is complete only when:
- the public source-host path has been removed from both provenance documents;
- all immutable provenance fields and the 403 original historical files remain unchanged;
- the Markdown/CSV schema description is accurate;
- all checks in §5 have actual reported results;
- task branch is pushed and its final remote SHA is reported.

No change to the original historical evidence, no resolution of manifest conflicts, and no production or architecture authorization is implied.
