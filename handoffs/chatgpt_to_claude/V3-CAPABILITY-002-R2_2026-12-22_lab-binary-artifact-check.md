# V3-CAPABILITY-002-R2 — Lab binary-artifact evidence check

**Task ID:** V3-CAPABILITY-002-R2  
**Base commit:** `161f8996c6693b5ef87567ec7ab1e0990f61a1b3`  
**Task branch:** `task/V3-CAPABILITY-002-R2-lab-binary-artifact-check`  
**Owner:** Claude (read-only Lab inspection); ChatGPT (independent review)

## 1. Authorization and objective

The Owner has explicitly authorized an evidence-only check of the original EXP-0002/H1 binary artifacts. The Owner has clarified that the artifacts should be on Lab and that Claude has access to the machine and may perform the necessary checks.

Use Claude's existing authorized Lab access. This task supersedes only the prior V3-CAPABILITY-002 restriction that prohibited Lab/binary access, and only for the narrowly defined checks below. It does not authorize any other Lab inspection or activity.

Determine whether the specific binary artifacts expected by the tracked EXP-0002/H1 v1.1 source are present on Lab and whether their basic identity/structure is consistent with the tracked evidence.

## 2. Scope

1. Re-read the exact source-defined output paths and filenames in the relevant EXP-0002/H1 v1.1 producer/consumer files already identified in the V3-CAPABILITY-002 report:
   - `protocols/exp0002_events.py`
   - `protocols/exp0002_power_table.py`
   - `protocols/exp0002_primary.py`
   - `protocols/exp0002_a1_run.py`, `exp0002_a3_run.py`
   - `protocols/exp0002_a1_report.py`, `exp0002_a3_report.py`
2. On Lab, locate only those exact source-defined expected artifact filenames, using the existing known project/output locations or a narrowly targeted filename search. Do not perform a general filesystem inventory.
3. For each matching artifact, record:
   - exact filename and its existing Lab-relative location (do not publish private absolute paths or host details);
   - file size in bytes;
   - SHA-256;
   - file format and basic structural metadata;
   - for Parquet: row count, column names/types, and only the minimum aggregate checks needed to compare against tracked runinfo/power-table evidence;
   - for NPZ: archive member names, array shapes/dtypes, and any safely derivable row/count metadata needed to establish whether the expected accumulator artifact is present and structurally readable.
4. Compare the observed metadata with the tracked `.runinfo`, power-table CSV/text, and source-defined expectations. Distinguish exact matches, mismatches and unverified relationships.
5. Do not open or dump raw row contents. Do not expose symbol-level or raw market data in the public report. If an aggregate check can be computed without exposing rows, report only the aggregate.

## 3. Strict restrictions

- Read-only. Do not alter, move, rename, delete, copy, regenerate, normalize, repair or re-save any Lab artifact.
- Do not execute experiment/protocol workflows, collectors, tests, validation jobs, research jobs or production components.
- Do not access databases, exchange/network services, credentials, Production or unrelated Lab directories.
- Do not inspect unrelated files. Search only for exact expected filenames derived from the tracked source.
- Do not modify source, tests, configuration, data, result artifacts, registries, decisions or project state.
- Do not publish raw data, symbol lists, private absolute paths, hostnames, usernames, account identifiers or secrets to GitHub.
- Do not upload binary artifacts to the public repository or attach them to the report.
- Do not infer reproducibility from matching hashes/row counts alone. State exactly what each check proves and does not prove.
- Stop and report a blocker if an expected artifact is missing, unreadable, ambiguous (multiple candidates), or access would require a broader search or privilege escalation. Do not improvise a wider scope.

## 4. Deliverable

Publish one append-only Channel B report:

`handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R2-REPORT.md`

Include:
1. Exact task branch, source commit and report commit.
2. Confirmation that Lab access used was Claude's existing authorized access.
3. Method and exact bounded filename search/inspection commands (redact private paths and host identifiers).
4. Artifact inventory: expected filename, found/not found/ambiguous, size, SHA-256, format and structural metadata.
5. Parquet row counts and minimal aggregate reconciliation with the tracked evidence.
6. NPZ member names/shapes/dtypes and relevant count metadata; do not expose payloads.
7. Any mismatch, unreadable artifact or ambiguity.
8. Explicit evidence limits: hash/structure/aggregate consistency is not by itself proof of provenance, historical identity, deterministic reproduction or end-to-end scientific validity.
9. Confirmation that no files were changed and no experiment/test/workflow was run.

If an artifact cannot be safely inspected within this scope, report the exact blocker and stop that artifact's check.

## 5. Acceptance criteria

- Only exact source-defined EXP-0002/H1 v1.1 artifacts are inspected.
- All Lab operations are read-only and no unrelated Lab content is accessed.
- Every reported hash, size, count and structural field is measured directly.
- No raw data or private infrastructure identifiers are published.
- No code, tests, protocols, configuration, data, evidence or project state are changed.
- The report separates measured facts from inference and explicitly preserves unknowns.
- Commit and push only this Channel B report on the task branch. Do not merge or publish to `development/v3-build` or `main`.

## 6. Handoff response

Return the report commit SHA, exact source HEAD, changed path, artifact-level results, commands/method, evidence limits and any blocker. Do not claim completion for artifacts that were not actually located and inspected.
