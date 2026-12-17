# REPO-IMPORT-001-FIX-01 — Completion report

**Task ID:** REPO-IMPORT-001-FIX-01
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-17

## Notes and deviations
- **Patch content (deviation from the task text).** An exact `git diff` contains the private source-host path in its removed lines (404 lines), which would place the path into a new public file and conflict with CLAUDE.md §3 and the purpose of this task. I therefore committed a **redacted** patch: it is the exact work diff with the path prefix (the source-host directory) replaced by the placeholder `<WITHHELD-SOURCE-HOST-DIR>`. It is a review aid, not applicable with `git apply` on the CSV hunks. The exact diff is reproducible from the two SHAs below with `git diff`. The path still exists in older Git history of `main` (history is not rewritten). ChatGPT may decide otherwise.
- **"Lab" in Verification status.** The immutable Verification status field of all 403 CSV rows still reads "verified (SHA-256 and size equal: Lab recomputed vs repository file)". It names a machine role, not an address or path, and the task requires this field to stay identical; not changed. Reported for awareness only.
- **Base.** The task branch is based on `main` `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f` with one task commit `f7ecfd84f71510fe1e5466cc83923ba2883747dc` by ChatGPT.

## Changes made
- `history/PROVENANCE_REGISTER.csv`: Changes/notes of all 403 rows replaced by "none; original source-host path intentionally withheld from public register under CLAUDE.md §3 / DL-015". No other field changed.
- `history/PROVENANCE_REGISTER.md`: the closing note no longer contains the path; the Columns paragraph now says the CSV is the complete machine-readable register with all ten fields and the table is a concise reader view that omits Import date and Changes/notes. The "copied byte-for-byte" statements are kept as reported import facts; the 403 table rows are byte-identical to before.

## Changed paths
Work commit: M `history/PROVENANCE_REGISTER.csv`, M `history/PROVENANCE_REGISTER.md`. Report commit (separate): A `handoffs/claude_to_chatgpt/REPO-IMPORT-001-FIX-01-REPORT.md`, A `handoffs/claude_to_chatgpt/REPO-IMPORT-001-FIX-01-diff.patch`. Nothing under `history/v3-baseline/`.

## Commits
Base task commit: `f7ecfd84f71510fe1e5466cc83923ba2883747dc`. Work commit: `faca7b8c475e339de430f1bc4eb3329e9d6b79bc` (parent `f7ecfd84f71510fe1e5466cc83923ba2883747dc`). The report commit is the branch HEAD after it; a report cannot contain its own commit's SHA. The patch is `git diff f7ecfd84f71510fe1e5466cc83923ba2883747dc..faca7b8c475e339de430f1bc4eb3329e9d6b79bc` with the source-host directory replaced by the placeholder; SHA-256 of the patch file `b4b1972bd036a63a90ba7e3cd47792e05b4ad066838e930d73d54c3ece4a7164`. Push time NOT RECORDED.

## Checks actually run by Claude (before the work commit unless stated)
1. Private source-host path occurrences: CSV 0, Markdown 0; in added lines of the staged diff 0.
2. CSV data rows 403 (header unchanged); Markdown provenance rows 403, identical to the pre-task rows.
3. Source IDs unique, exactly SRC-0001 to SRC-0403 in order.
4. Parsed with Python `csv`: all fields other than Changes/notes identical to the pre-task file for all 403 rows (0 differences); Changes/notes changed in 403 rows, all to the single new text.
5. `git ls-tree -r` on `history/v3-baseline`: 403 entries in `main` and in the work commit; the tree object of that directory is identical (Git blob/tree identity). No path under `history/v3-baseline/` is in the diff.
6. The manifest conflicts (five, with ten differing entries), two missing references, 17 duplicate-content groups and six excluded sources: the diff of the Markdown register touches only the two sentences above, and no other file was changed, so these records are unchanged. I did not re-examine or resolve them.
7. `git diff --cached --check`: clean (work commit).
8. Link check over Markdown files outside `history/v3-baseline/`: run with report and patch staged: 534 links, 0 broken; excluded: history/v3-baseline/.
9. Full staged diff reviewed; only the two allowed files changed.
Source-host SHA-256 values were not recalculated (no access; not in scope). Git blob/tree identity is not a source-host SHA-256 verification.

## Uncertainty
The path remains in older Git history of `main` and in the removed lines of the patch. Exact push times NOT RECORDED. Items open: manifest conflicts, Owner items, independent review of REPO-IMPORT-001 itself.

## Confirmation
`main` was re-read before the push (see chat reply) and not changed; only this task branch is pushed.
