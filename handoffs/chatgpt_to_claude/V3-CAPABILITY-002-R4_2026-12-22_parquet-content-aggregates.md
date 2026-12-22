# V3-CAPABILITY-002-R4 — Read-only Parquet content aggregate reconciliation

**Task ID:** V3-CAPABILITY-002-R4  
**Date issued:** 2026-12-22  
**Issued by:** ChatGPT (within the Owner's explicit authorization)  
**Priority:** P1  
**Base commit:** `fd7fd50ca4a6fcfbd6e11f3667cc9d5cf356dc91`  
**Task branch:** `task/V3-CAPABILITY-002-R4-parquet-content-aggregates`

## Objective

Complete the bounded Parquet content checks left unverified by R2. Read only the two already identified EXP-0002/H1 Parquet artifacts and compute the specific group/day/symbol/eligibility aggregates needed to reconcile their contents with the tracked power-table CSV and summary.

## Context

- R2 report: `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R2-REPORT.md` on `task/V3-CAPABILITY-002-R3-npz-axis-description` (R3 append-only correction included).
- R2 independent review: `reviews/V3-CAPABILITY-002-R2-INDEPENDENT-REVIEW.md` on `task/V3-CAPABILITY-002-R2-independent-review`.
- Tracked comparison files at source ref `1a30afb42492b73903478d6e3bc27190e9ffb636`:
  - `protocols/results/EXP_0002_H1_power_table_v1_1.csv`
  - `protocols/results/EXP_0002_H1_power_table_summary_v1_1.txt`
- The R2 report found the two Parquet artifacts once each under the existing Lab project results directory. Their names, sizes and hashes are already recorded in R2; do not repeat broad searches or alter the files.
- R2 could read only Parquet footer metadata because the Lab system interpreter lacked `pyarrow`. The only Parquet-capable interpreter previously observed was in a different project's virtual environment. **The Owner has now explicitly authorized use of that interpreter solely as a read-only Parquet reader for this task.** This is a narrow authorization for the one interpreter and the two named artifacts only; it is not permission to inspect or use that other project.
- R2 reported these exact expected values from the tracked CSV:
  - event / q=0.95 / H=3: 144728 rows, 173 days, 535 symbols
  - event / q=0.95 / H=12: 144728 rows, 173 days, 535 symbols
  - event / q=0.99 / H=3: 50698 rows, 132 days, 533 symbols
  - event / q=0.99 / H=12: 50698 rows, 132 days, 533 symbols
  - placebo / q=0.0 / H=3: 492620 rows, 182 days, 535 symbols
  - placebo / q=0.0 / H=12: 492567 rows, 182 days, 535 symbols
  - eligibility parquet: 105560 symbol-day rows, 70283 eligible rows, 543 symbols with at least one eligible day.
- R2's event parquet footer row count is 1376039 and eligibility footer row count is 105560. Footer totals do not establish the per-group/content aggregates above.

## Scope

1. Use Claude's existing authorized read-only Lab access.
2. Use the already known interpreter from the other project's virtual environment only as an executable capable of reading Parquet. Do not activate, modify, install into, inspect, enumerate or otherwise use that environment's project. Do not read its source/configuration/package files. Invoke the interpreter directly by its already known executable path; if that path is not already known or the reader is unavailable, stop and report the blocker.
3. Read only these two exact existing files, in the same known Lab results directory established in R2:
   - `EXP_0002_H1_events_discovery.parquet`
   - `EXP_0002_H1_eligibility_discovery.parquet`
4. Compute from event parquet:
   - row counts for all six exact `(kind, q_B, H)` groups listed above;
   - distinct `day` count per group;
   - distinct `symbol` count per group;
   - distinct event days for event q=0.95 and q=0.99 (report if consistent with group values);
   - total rows and reconciliation against the tracked CSV.
5. Compute from eligibility parquet:
   - total rows;
   - sum of `eligible`;
   - distinct symbols with at least one eligible day (`eligible == 1`);
   - optionally verify one row per symbol/day if it can be checked directly without broadening the task.
6. Compare measured results with the exact tracked CSV and summary values above. Report exact matches and mismatches separately.

## Restrictions

- Strictly read-only. Do not alter, move, rename, delete, copy, regenerate, normalize, repair, re-save or upload either artifact.
- No package installation, environment modification, environment activation that runs project hooks, or use of the other project's code. No reading of any other project files.
- No general Lab search, directory inventory, worktree status check, or inspection of unrelated files. No hashing or reading other artifacts unless needed to establish that one of the two named files is the correct already located file; R2 already established unique matches.
- No experiment/protocol workflow, collector, test, validation job, research job or production component execution.
- No database, network, exchange, credentials or Production access.
- Do not print or publish raw rows, symbol names/lists, per-symbol data, private absolute paths, hostnames, usernames, account identifiers, interpreter/environment paths or secrets. Report aggregate values only.
- Do not investigate or explain the separate a1/a2 NPZ calibration mismatch. Do not read NPZ files.
- Do not change source, tests, configuration, data, result artifacts, runinfo, calibration files, registries, decisions, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`.
- If the approved interpreter is not directly usable, the files are unreadable, or any step requires broader access, stop that sub-check and report the precise blocker. Do not improvise or install a reader.

## Expected deliverables

Publish one new Channel B report (do not overwrite the R2 report):
`handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R4-REPORT.md`

The report must include:
1. Task branch, exact base/source commit and report commit (state that a report cannot contain its own commit SHA if using the standard two-commit sequence).
2. Confirmation that the interpreter use was limited to the Owner-authorized read-only Parquet reading of the two named files; do not disclose interpreter or environment paths/names.
3. Method and aggregate query/operation descriptions, without private paths or raw data.
4. A six-row comparison table with expected and measured row counts, distinct days and distinct symbols.
5. Eligibility comparison: rows, eligible sum and distinct eligible symbols.
6. Exact matches, mismatches, errors and unverified checks.
7. Confirmation that no artifact or environment was changed and no other project content was accessed.
8. Explicit limitations: these aggregates improve content reconciliation but do not by themselves prove provenance, historical identity, deterministic reproduction or end-to-end scientific validity. Keep the a1/a2 mismatch separate and unresolved.

## Acceptance criteria

- Only the two named Parquet artifacts are read.
- The already authorized interpreter is used without modification or package installation.
- All reported aggregates are measured directly from the Parquet contents.
- All expected CSV/summary comparisons are exact and transparent; no mismatch is silently reconciled.
- No raw rows, symbol names, private paths or environment identifiers are published.
- No source, tests, configuration, artifacts, project state, decisions or production components are changed.
- No NPZ artifact is opened and the a1/a2 mismatch is not investigated.
- Only the new Channel B report is committed and pushed on this task branch; `main` and `development/v3-build` remain untouched.

## Required verification

Before reading, verify the task branch HEAD equals the stated base and confirm the two exact artifacts remain the unique R2-located files without conducting a new search. Use the approved interpreter only to stream/read the two Parquet files and compute the listed aggregates. Do not materialize raw records in output. Afterward verify the Git diff contains only the new report and that the report contains aggregate values only. Report commands and actual results accurately; do not claim a test was run.

## Handoff

Return the Channel B report commit SHA, exact source HEAD, changed path, measured aggregates, comparison results, actual method, and any blocker. Do not merge or publish to `development/v3-build` or `main`.
