# V3-ACCESS-005 — Independent review

**Review date:** 2026-12-25  
**Reviewed task commit:** `4ab943ad6996bac919b70eb279b7ee049c184c37`  
**Execution-start HEAD:** `87bd332657e47e7bb141ff0b0d00c77c6e7c05e9`  
**Prior review/base:** `0d900c5ee624894dc14d38f1264bc051bfd18127`  
**Review branch:** `review/V3-ACCESS-005-independent-review`  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and repository verification

Independently fetched the task branch and exact commit from GitHub.

- Task branch HEAD is exactly `4ab943ad6996bac919b70eb279b7ee049c184c37`.
- The execution-start HEAD `87bd332657e47e7bb141ff0b0d00c77c6e7c05e9` is exactly the parent/base used by the task commit.
- GitHub comparison from execution-start HEAD to task commit confirms one commit ahead, zero behind, and exactly two added files:
  - `architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_03.md`
  - `handoffs/claude_to_chatgpt/V3-ACCESS-005-REPORT.md`
- The declared prior review commit `0d900c5ee624894dc14d38f1264bc051bfd18127` is an ancestor of the execution-start HEAD.
- `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`.
- `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.

Independently inspected the complete Draft 03 and Channel B report, the Draft 02 source document at its reviewed commit, and the two underlying scripts at the task execution-start HEAD:

- `protocols/funding_contract.py`
- `protocols/prem_contract.py`

I also compared the complete Draft 02 and Draft 03 texts. The line-level comparison is exactly **9 deleted + 28 added = 37 changed lines**, matching the report. The changed material is limited to the header/task metadata, Draft 03 change note, the one O-5 cross-reference clarification in §6.1, the §9a.1 inventory/observations, and the §13 non-claims. No unrelated design section was changed.

No tests, scripts, simulations, market/guarded data, real registry, host, systemd runtime, filesystem permission inspection, database, Lab, exchange, Production or external retrieval were used. This is a bounded repository source/document review only.

## 2. R4-01 independently verified

The correction is accurate against the actual source at the task execution-start HEAD.

### `protocols/funding_contract.py`

- Root constant: line 4 (`vision_funding`).
- Local month directory and file path: line 16.
- Existing-file check: line 18.
- Network fetch helper: lines 8–11; fetch call: line 19.
- ZIP and checksum writes when absent: lines 21–22.
- Saved ZIP bytes are read locally: line 23.
- The local `.CHECKSUM` file is read conditionally when present: line 24.
- The ZIP is opened and its CSV parsed: line 26.
- The script derives hash/checksum, row count, timestamps, interval and gap statistics: lines 23–30 and subsequent calculation lines.

### `protocols/prem_contract.py`

- Root constant: line 5 (`vision_premium`).
- Local month directory and file path: line 14.
- Existing-file check: line 16.
- Network fetch helper: lines 8–11; fetch call: line 17.
- ZIP and checksum writes when absent: lines 19–20.
- Saved ZIP bytes are read locally: line 21.
- The local `.CHECKSUM` file is read conditionally when present: line 22.
- The ZIP is opened and CSV columns are parsed: line 23.
- The script derives hash/checksum, row count, first timestamp and gap statistics: lines 21–25.

In both scripts, the local file read and statistics pass occurs after the optional download branch. It therefore also occurs when the data file already existed before the invocation. If the required source file is absent and download fails, the function returns before the local data-file read; Draft 03's wording “every processed file” is appropriately narrower than claiming every input row or attempted download succeeds.

The corrected table now accurately classifies each script as both a direct local reader and a network downloader/writer. The earlier “none found” classifications are removed. The other root rows are carried forward.

## 3. Acceptance criteria

1. **Direct-reader classification — PASS.** Both scripts are explicitly listed as direct local readers and network downloaders/writers.
2. **Exact source references — PASS.** The line references in Draft 03 and the report match the source at the execution-start HEAD.
3. **Bounded scope — PASS WITH LIMITATIONS.** The four-root inventory scope and exclusions are preserved. The document explicitly says this is not a repository-wide audit and may omit paths built indirectly.
4. **Source versus runtime distinction — PASS.** The correction is explicitly a source classification; runtime permissions remain NOT VERIFIED.
5. **O-5 preservation — PASS.** No operation mapping to READ, LIST or METADATA is inferred; neither script is migrated; implementation and cutover remain blocked pending Owner disposition.
6. **Other reserved matters — PASS.** O-4, D-A, D-B and O-13 remain open and unchanged; DL-043 and the launch-writer contract are carried forward.
7. **No unrelated design change — PASS.** The Draft 02-to-Draft 03 comparison confirms only the declared correction and necessary metadata/cross-reference/non-claim updates.
8. **Exact deliverables — PASS.** Exactly two new deliverable paths were added relative to the execution-start HEAD; no existing paths were modified.

## 4. Limitations retained

- G-1 to G-5 remain NOT VERIFIED as host/runtime properties. Source inventory does not establish process permissions or prove that the Broker cannot be bypassed in the deployed environment.
- The inventory remains bounded and may miss indirect path construction or paths outside its stated tracked-source scope.
- O-4, O-5, D-A, D-B and O-13 remain open; no Owner decision is inferred.
- The launch-writer design remains a blocking dependency for Broker implementation.
- No implementation, tests, guarded-data reads, host review, migration or cutover was performed or authorized by this task.

The Owner reports that the privacy scan of the report, staged-diff review and pre-commit hook passed. These are recorded as Owner-supplied execution results; this independent review did not rerun them.

## 5. Disposition

**PASS WITH LIMITATIONS.** R4-01 is corrected accurately and narrowly. V3-ACCESS-005 may be recorded DONE with independent review PASS WITH LIMITATIONS.

This review does not approve Draft 03 as an implementation, resolve O-4/O-5/D-A/D-B/O-13, authorize caller migration, or unblock Broker implementation/cutover. Preserve Drafts 01–03 and their reports as append-only historical evidence.

No further correction task is required for ACCESS-005. The next work should follow the existing prioritized task list and Owner-reserved dependencies; do not infer a new architecture decision from this review.
