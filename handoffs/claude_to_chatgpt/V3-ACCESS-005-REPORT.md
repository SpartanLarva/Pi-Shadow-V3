# V3-ACCESS-005 — Completion report

**Task ID:** V3-ACCESS-005 (direct-reader inventory correction)
**Execution status:** COMPLETE
**Date:** 2026-12-25

All eight acceptance criteria are met by the Draft 03 text. This is a documentation correction only. Nothing was implemented, run or accessed outside the repository.

## Interpretation notes

- Execution-start HEAD: `87bd332657e47e7bb141ff0b0d00c77c6e7c05e9` (branch `task/V3-ACCESS-005-direct-reader-inventory-correction`). The task base, the V3-ACCESS-004 independent review commit `0d900c5ee624894dc14d38f1264bc051bfd18127`, was checked to be an ancestor of the start HEAD.
- Draft 02 was reviewed at commit `83cb7ca915917f158dc9a0f88de4562ceb21164f`. Draft 02, its report and the review were not edited.
- Draft 03 is a complete copy of Draft 02 with the R4-01 correction only. The changes outside the §9a.1 rows are the change note, the header, one cross-reference sentence in §6.1 and the §13 non-claims.

## Changes made

- **R4-01 (§9a.1).** `protocols/funding_contract.py` and `protocols/prem_contract.py` are classified as **direct local readers and network downloaders/writers** (combined reader/writer). The "none found" entries for `vision_funding` and `vision_premium` are removed. A per-script table gives the exact lines. The statement that the inventory lists a source-visible direct reader for each of the four roots is added.
- O-5 is unchanged and stays OPEN and Owner-reserved. Download and the local statistics pass are not mapped to READ, LIST or METADATA. Neither script is migrated. Implementation and cutover for both workflows stay blocked pending Owner disposition.
- DL-043, O-4, D-A, D-B, O-13, the launch-writer contract (§9b), the gates (§9a) and the evidence and audit text (§8a, §8b) are unchanged.

## Changed file paths

```
A  architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_03.md
A  handoffs/claude_to_chatgpt/V3-ACCESS-005-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report.

## Corrected source-visible inventory (exact lines at the execution-start commit)

| Script | Root constant | Month directory and file path | Network fetch and write when the file is absent | Local read of the saved file |
|---|---|---|---|---|
| `protocols/funding_contract.py` | line 4 (`vision_funding`) | line 16 | existence test line 18; fetch helper lines 8–11; fetch call line 19; writes lines 21–22 | `open(p,'rb').read()` line 23; `.CHECKSUM` read line 24; ZIP opened and `pd.read_csv` line 26; statistics lines 27–30 |
| `protocols/prem_contract.py` | line 5 (`vision_premium`) | line 14 | existence test line 16; fetch helper lines 8–11; fetch call line 17; writes lines 19–20 | `open(p,'rb').read()` line 21; `.CHECKSUM` read line 22; ZIP opened and `pd.read_csv` (two columns) line 23; statistics lines 24–25 |

- The local read runs for every processed file, whether it existed or was just downloaded.
- Scope is unchanged: the four guarded roots only, tracked `*.py`, `*.sh` and unit files, excluding `history/` and `archive/`. Other rows of the §9a.1 table are carried over unchanged.
- **Limits:** this is a source classification. It does not show that either script ran, on which files, or what runtime permissions its process holds. Runtime permissions are NOT VERIFIED. The inventory is bounded and may omit paths built indirectly.

## Tests and their actual results

No test, script, benchmark, simulation or test-plan execution was run.

| Check | Result |
|---|---|
| Read of the task, the V3-ACCESS-004 independent review, Draft 02 §9a.1, §6.1 and the two scripts | PERFORMED |
| Line references re-read against the two scripts at the start HEAD | PERFORMED |
| Draft 03 differs from Draft 02 only in the change note, header, §9a.1 rows and observations, one §6.1 sentence and §13 (37 differing lines) | PERFORMED |
| Privacy scan of Draft 03 | PERFORMED: clean |
| Privacy scan of this report, staged diff review, exactly two added paths, pre-commit hook | NOT YET RUN when this report was written; results are given in the Owner message |
| SQL, database, Lab, host, systemd, process, filesystem-permission, network, Production activity | NOT RUN |
| Existing test suites and the proposed test plan | NOT RUN |

## Evidence

- The two scripts at the execution-start commit (lines above).
- The V3-ACCESS-004 independent review, finding R4-01.
- Draft 02 §9a.1 (the superseded rows) and Draft 03 §0a and §9a.1.

## Discovered defects

- Draft 02 §9a.1 and the V3-ACCESS-004 report understated the source-visible direct readers of two of the four roots. Corrected in Draft 03. The V3-ACCESS-004 report is left as historical evidence and still carries the earlier statement; Draft 03 supersedes it.

## Outstanding risks

- G-1 to G-5 and all runtime permission questions remain NOT VERIFIED.
- The inventory is bounded and may be incomplete.
- O-4, O-5, D-A, D-B and O-13 are open and Owner-reserved.
- Broker implementation stays BLOCKED pending a separately reviewed launch-writer design.

## Recommended next step

ChatGPT independent review of Draft 03, limited to R4-01. No implementation, guarded-data read, host review or cutover is authorized by this task.
