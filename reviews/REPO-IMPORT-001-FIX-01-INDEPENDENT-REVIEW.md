# REPO-IMPORT-001-FIX-01 — Independent review

**Status:** ACCEPTED WITH DOCUMENTED DEVIATIONS  
**Task branch:** `docs/REPO-IMPORT-001-PROVENANCE-REGISTER-REDACTION`  
**Reviewed HEAD:** `00b847e7781576a3ba95c4eada225254ac142fde`  
**Base/main:** `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`  
**Publication target:** task branch only. No publication to `main` is authorized.

## Independent checks

- GitHub live refs: `main` remained `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`; task branch was `00b847e7781576a3ba95c4eada225254ac142fde`.
- Compare: 3 commits ahead, 0 behind; expected base is the merge base.
- Commit sequence: task `f7ecfd84f71510fe1e5466cc83923ba2883747dc`; work `faca7b8c475e339de430f1bc4eb3329e9d6b79bc`; report/patch `00b847e7781576a3ba95c4eada225254ac142fde`.
- Exactly five changed paths: task, report, redacted patch, and the two permitted provenance registers. No baseline-history path changed.
- CSV parsed from GitHub at base and work commit: 403 rows at each revision; unchanged ten-field header; 403 unique ordered IDs SRC-0001..SRC-0403.
- Compared every CSV field except Changes/notes row-by-row: zero differences. Changes/notes changed on exactly 403 rows, all to one uniform replacement.
- Private source-host path occurs zero times in current CSV, current Markdown register, and committed redacted patch.
- Markdown register has 403 provenance rows; all 403 table rows are byte-for-byte identical to base. Only the schema-description sentence and closing note changed.
- Recursive Git trees independently compared: 403 blobs under history/v3-baseline at base and work commit; zero path/blob-SHA differences.
- Schema wording now accurately describes CSV as the full ten-field machine-readable register and Markdown as the concise view omitting Import date and Changes/notes.

## Patch deviation and residual visibility

The committed patch is deliberately redacted: the source-host directory is replaced with `<WITHHELD-SOURCE-HOST-DIR>`. It is a review aid and is not directly applicable with `git apply` for the CSV hunks. The report identifies the exact base and work SHAs from which the original Git diff can be reproduced.

This deviation is accepted. A verbatim patch would place the private path in a newly added public patch file. The actual GitHub work-commit diff nevertheless displays the deleted old values because they existed in the parent revision. The path therefore remains visible in older history and in the deletion side of the new commit diff; the new register contents no longer contain it. No history rewrite was authorized.

## Verification limits

Claude reports `git diff --cached --check` clean and 534 Markdown links / 0 broken (excluding history/v3-baseline); ChatGPT did not run those local checks. GitHub did not return a full CSV patch for the large file, so this review used direct base/current CSV parsing and commit metadata. Source-host SHA-256 values were not recalculated; Git blob/tree identity is not proof of source-host SHA-256 equality. Manifest conflicts, missing manifest references, duplicate grouping and excluded-source details were not re-examined or resolved here.

## Decision

**ACCEPTED WITH DOCUMENTED DEVIATIONS — FIX-01 TASK BRANCH COMPLETE.**

The public provenance register content is corrected, immutable CSV fields are preserved, all 403 Markdown rows remain unchanged, and the 403 original baseline blobs are unchanged. The patch deviation is disclosed and justified. Residual visibility in Git history and deletion diffs is explicitly recorded.

No merge, fast-forward, cherry-pick, or publication to `main` is authorized. `main` must remain at `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`.

## Next boundary

FIX-01 closes only the public provenance-register redaction defect. The broader REPO-IMPORT-001 independent review remains open for its other findings, including manifest discrepancies and provenance claims requiring separate evidence. No runtime, DB, service, production, or economic validation was performed.
