# V3-CAPABILITY-002-R5 — Independent review

**Review status:** ACCEPTED — PASS WITH LIMITATIONS  
**Reviewed report commit:** `d2365a5a64ce6e735970e1e66d8aa9ac273b0ef2`  
**Review branch:** `task/V3-CAPABILITY-002-R5-independent-review`  
**Scope:** GitHub report/diff and tracked comparison files only. Lab execution was not independently repeated.

## 1. Scope and method

Independently reviewed:
- R5 Channel B report at `d2365a5a64ce6e735970e1e66d8aa9ac273b0ef2`;
- the GitHub compare from R5 assignment commit `6c380292a766e6dbd3bfa7303b23eadca9c53215` to the report commit;
- tracked comparison files at source ref `1a30afb42492b73903478d6e3bc27190e9ffb636`:
  - `protocols/results/EXP_0002_H1_power_table_v1_1.csv`
  - `protocols/results/EXP_0002_H1_power_table_summary_v1_1.txt`.

No Lab, binary, runtime, project environment or data artifact was accessed by this reviewer. The measured Parquet aggregates and scratch-environment operations are therefore **Claude-reported**, not independently reproduced by ChatGPT.

## 2. Findings

### F-01 — Git scope and lineage: PASS

GitHub compare confirms exactly one commit ahead, zero behind, with exactly one added path:
`handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R5-REPORT.md` (68 additions, zero deletions). The report identifies the R5 assignment commit as the branch-start HEAD and preserves the tracked source ref. No change to `main` or `development/v3-build` is part of this task-branch diff.

### F-02 — Six event-group comparisons: PASS (report values match tracked CSV)

The six expected triples in the report match the tracked CSV exactly:

| kind | q_B | H | rows | days | symbols |
|---|---:|---:|---:|---:|---:|
| event | 0.95 | 3 | 144728 | 173 | 535 |
| event | 0.95 | 12 | 144728 | 173 | 535 |
| event | 0.99 | 3 | 50698 | 132 | 533 |
| event | 0.99 | 12 | 50698 | 132 | 533 |
| placebo | 0.0 | 3 | 492620 | 182 | 535 |
| placebo | 0.0 | 12 | 492567 | 182 | 535 |

The tracked CSV group rows sum to 1,376,039, matching the R5-reported measured total. The report's stated event-day totals (173 and 132) also match the tracked summary.

### F-03 — Eligibility comparisons: PASS (report values match tracked summary)

The reported 105,560 symbol-day rows, 70,283 eligible rows, and 543 symbols with at least one eligible day match the tracked summary exactly. The report additionally states 580 overall symbols, 182 days and uniqueness of all (symbol, day) pairs; these are R5-reported Parquet measurements and are not independently checkable from the tracked summary alone.

### F-04 — Reader isolation and artifact integrity: PASS WITH LIMITATIONS

The report describes a temporary isolated environment, only `pyarrow 27.0.0`, deletion after use, and post-read hashes equal to R2. The described method is consistent with the R5 authorization. These Lab actions and hash results are not independently reproduced by this review. The report also transparently discloses an incidental temporary marker created in the account home and deleted/verified absent. No continuing artifact or project-state change is reported.

### F-05 — Evidence boundary: PASS WITH LIMITATIONS

The aggregates, if accurately measured as reported, reconcile the contents of the two Parquet files with the tracked power-table CSV and summary. They do not prove that these exact files were the historical inputs to the tracked outputs, provenance, deterministic reproduction, per-slot correctness, independence-check coverage, or end-to-end scientific validity. NPZ files were not read. The a1/a2 calibration discrepancy remains separate and unresolved.

## 3. Disposition

**R5 is ACCEPTED — PASS WITH LIMITATIONS.**

The report's arithmetic and comparisons against tracked files are internally consistent and independently match the tracked CSV/summary values. The actual Parquet reads, aggregates, post-read hashes, temporary-environment lifecycle and cleanup remain executor-reported evidence; this review did not independently access Lab or the binary artifacts.

R5 closes the specific Parquet aggregate gap left by R4, subject to that evidence boundary. It does not close the separate a1/a2 calibration mismatch or establish full EXP-0002 scientific validity. No production, architecture, policy or implementation approval is implied.
