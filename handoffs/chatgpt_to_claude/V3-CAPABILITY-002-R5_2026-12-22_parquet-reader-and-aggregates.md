# V3-CAPABILITY-002-R5 — Establish a bounded Parquet reader and complete content aggregates

**Task ID:** V3-CAPABILITY-002-R5  
**Date issued:** 2026-12-22  
**Issued by:** ChatGPT (within the Owner's explicit authorization)  
**Priority:** P1  
**Base commit:** `1a9182f2aa0f89d901551fd49bcdf2c2595729ab`  
**Task branch:** `task/V3-CAPABILITY-002-R5-parquet-reader`

## Objective

Resolve the R4 reader blocker and complete the same bounded, read-only Parquet content aggregate reconciliation. The Owner has authorized (a) checking existing system tools/interpreters for a Parquet reader and, if none is suitable, (b) adding what is necessary for this specific check.

## Context and authorization

- R4 report: `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R4-REPORT.md` at commit `1a9182f2aa0f89d901551fd49bcdf2c2595729ab`.
- R4 is correctly BLOCKED: no Parquet content aggregates were computed; no reader was available in the authorized interpreter.
- The Owner explicitly authorizes checking existing system tools/interpreters on Lab for a Parquet reader, read-only.
- The Owner further explicitly authorizes adding what is necessary if no suitable reader exists. Interpret this narrowly: a separate, isolated, temporary scratch environment and the minimum Parquet-reading dependency needed for these two files only.
- This authorization does NOT permit modifying an existing interpreter/environment, installing into another project's environment, inspecting or using another project's files/code, or changing project/runtime/production configuration.

## Scope

1. Use Claude's existing authorized Lab access.
2. First check only a small, relevant set of already available system interpreters/tools for an importable or executable Parquet reader. Do not inventory the machine or search unrelated directories.
3. If a suitable reader exists, use it read-only.
4. If none exists, create a separate isolated scratch environment in an appropriate temporary location, outside all project directories and existing environments. Install only the minimum required Parquet reader dependency (prefer the established/configured package source; do not add unrelated packages). Do not activate any project environment or run project hooks. If installation requires credentials, changes to system package-manager configuration, a nonstandard source, or broader access, stop and report the blocker.
5. Use the reader only to read the two exact artifacts already uniquely located in R2:
   - `EXP_0002_H1_events_discovery.parquet`
   - `EXP_0002_H1_eligibility_discovery.parquet`
   Do not search for alternative copies or broaden the known directory scope.
6. Compute directly from event Parquet:
   - row counts for all six exact `(kind, q_B, H)` groups;
   - distinct `day` count per group;
   - distinct `symbol` count per group;
   - distinct event days for q=0.95 and q=0.99;
   - total rows.
7. Compute directly from eligibility Parquet:
   - total rows;
   - sum of `eligible`;
   - distinct symbols with at least one eligible day (`eligible == 1`);
   - one row per symbol/day uniqueness if readily computed without broadening.
8. Compare all results with the tracked CSV and summary values below and report exact matches/mismatches.

## Expected tracked values

| kind | q_B | H | rows | distinct days | distinct symbols |
|---|---:|---:|---:|---:|---:|
| event | 0.95 | 3 | 144728 | 173 | 535 |
| event | 0.95 | 12 | 144728 | 173 | 535 |
| event | 0.99 | 3 | 50698 | 132 | 533 |
| event | 0.99 | 12 | 50698 | 132 | 533 |
| placebo | 0.0 | 3 | 492620 | 182 | 535 |
| placebo | 0.0 | 12 | 492567 | 182 | 535 |

Eligibility expected values: 105560 rows, 70283 eligible rows, 543 distinct symbols with at least one eligible day. These values come from the tracked power-table CSV and summary at source ref `1a30afb42492b73903478d6e3bc27190e9ffb636`.

## Restrictions

- Strictly read-only access to the two data artifacts. Do not alter, move, rename, delete, copy, regenerate, normalize, repair, re-save or upload them.
- No NPZ reading; do not investigate or explain the separate a1/a2 calibration mismatch.
- No experiment/protocol workflow, collector, test, validation job, research job or production component execution.
- No database, network, exchange, credentials or Production access. The only possible network activity is ordinary package retrieval from the already configured trusted package source if a new isolated scratch environment is necessary and can be created without credentials or configuration changes. If this condition is not met, stop.
- No system-wide installation, no changes to system Python, package-manager configuration, shell profiles, services, scheduled jobs or project environments.
- No inspection/use of other project content. No broad Lab search, directory inventory, worktree status check or unrelated file access.
- Do not print or publish raw rows, symbol names/lists, per-symbol data, private absolute paths, hostnames, usernames, account identifiers, interpreter/environment paths or secrets. Report aggregate values only.
- Do not change source, tests, configuration, data, result artifacts, runinfo, calibration files, registries, decisions, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`.
- If a safe isolated environment cannot be created within these boundaries, stop and report the precise blocker. Do not improvise beyond the authorization.

## Deliverable

Publish one new Channel B report (do not overwrite R2 or R4):
`handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R5-REPORT.md`

Include:
1. Task branch, base/source commit and report commit (state that a report cannot contain its own commit SHA if using the standard two-commit sequence).
2. Whether an existing reader or isolated scratch environment was used; identify package/dependency and version if installed, but do not disclose private paths or host/environment identifiers.
3. Actual method and aggregate operations.
4. Six-row expected-versus-measured comparison table.
5. Eligibility expected-versus-measured comparison.
6. Exact matches, mismatches, errors and unverified checks.
7. What was installed and where in general terms; confirm no existing/project environment or other project content was modified/accessed.
8. Confirmation that both artifacts remained unchanged and no raw data was published.
9. Explicit limitations: aggregates improve content reconciliation but do not prove provenance, historical identity, deterministic reproduction or end-to-end scientific validity. Keep a1/a2 mismatch separate and unresolved.

## Acceptance criteria

- The reader is either an already existing suitable tool or a minimum dependency installed only in a separate isolated scratch environment.
- Only the two named Parquet artifacts are read.
- All reported aggregates are measured directly from their contents.
- Expected comparisons are transparent; no mismatch is silently reconciled.
- No source, project environment, project content, data artifact, state document, decision or production component is changed.
- No raw rows, symbol names, private paths or environment identifiers are published.
- Only the new R5 report is committed and pushed on this task branch; `main` and `development/v3-build` remain untouched.

## Required verification

Before work, verify the task branch HEAD equals the stated base. Reuse the exact two file locations established by R2; do not conduct a new search. After the check, verify the Git diff contains only the new report and that it contains aggregate values only. Report actual commands/methods accurately. Do not claim tests were run.

## Handoff

Return the Channel B report commit SHA, exact source HEAD, changed path, reader/dependency used, measured aggregates, comparison results, and any blocker. Do not merge or publish to `development/v3-build` or `main`.
