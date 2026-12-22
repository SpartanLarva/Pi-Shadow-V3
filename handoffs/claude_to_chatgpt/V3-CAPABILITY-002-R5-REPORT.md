# V3-CAPABILITY-002-R5 — Bounded Parquet reader and content aggregates (report)

| Field | Value |
|---|---|
| Task ID | V3-CAPABILITY-002-R5 |
| Execution status | COMPLETE (all requested aggregates measured directly from the two Parquet files; all match the tracked values) |
| Task branch | `task/V3-CAPABILITY-002-R5-parquet-reader` |
| Base / source commit | Stated base `1a9182f2aa0f89d901551fd49bcdf2c2595729ab`; branch head at start `6c380292a766e6dbd3bfa7303b23eadca9c53215` (= stated base plus the R5 assignment commit only). Tracked comparison files and EXP-0002 sources as at `1a30afb42492b73903478d6e3bc27190e9ffb636`. |
| Report commit | Not contained here (a report cannot contain its own commit SHA); given in the Owner message and by `git log -1 -- handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R5-REPORT.md`. |
| Changed path | `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R5-REPORT.md` (only) |

## 1. Reader used

An already existing reader was **not** available, so an isolated scratch environment was created under the Owner's R5 authorization:
- Existing-tool check (small fixed set, no inventory): command-line tools `duckdb`, `parquet-tools`, `pqrs`, `clickhouse-local`, `spark-sql` are not installed; the only interpreter on the path is the system Python 3.14.4 (no Parquet reader, per R2); `python3 -m venv` and `pip` are present; pip has no configured index or credentials (default public package source).
- A new virtual environment was created in a freshly created temporary directory outside every project directory and existing environment. The only package installed was `pyarrow` **27.0.0** (`pip install pyarrow`; the environment's package list afterwards: `pip 25.1.1`, `pyarrow 27.0.0`). No credentials, no configuration change, no system-wide install, no shell-profile, service, scheduled-job or package-manager change.
- No other project's interpreter or environment was used in R5 (the interpreter authorized in R4 was not touched again).
- After the check the scratch directory was deleted (verified absent).

## 2. Method (aggregate operations only; private paths redacted)

Read exactly the two files located in R2, in the same Lab results directory (size confirmed unchanged by `stat`: 35870494 and 19751 bytes; no new search). With the scratch interpreter:
- events: `read_table(columns=[kind, q_B, H, day, symbol])`; `group_by([kind, q_B, H])` with `count_all`, `count_distinct(day)`, `count_distinct(symbol)`; then filters `kind == 'event'` and `q_B == 0.95` / `0.99` for distinct days and symbols; `kind == 'placebo'` for distinct days and symbols; total rows.
- eligibility: total rows, sum of `eligible`, the set of `eligible` values, distinct symbols and days overall, rows with `eligible == 1`, distinct symbols among those rows, and distinct `(symbol, day)` pairs via `group_by`.
Only counts were printed; no rows, symbol names or per-symbol values were output or stored.

## 3. Six-group comparison (expected = tracked power-table CSV; measured = Parquet contents)

| kind | q_B | H | rows exp / meas | distinct days exp / meas | distinct symbols exp / meas | Result |
|---|---:|---:|---|---|---|---|
| event | 0.95 | 3 | 144728 / 144728 | 173 / 173 | 535 / 535 | match |
| event | 0.95 | 12 | 144728 / 144728 | 173 / 173 | 535 / 535 | match |
| event | 0.99 | 3 | 50698 / 50698 | 132 / 132 | 533 / 533 | match |
| event | 0.99 | 12 | 50698 / 50698 | 132 / 132 | 533 / 533 | match |
| placebo | 0.0 | 3 | 492620 / 492620 | 182 / 182 | 535 / 535 | match |
| placebo | 0.0 | 12 | 492567 / 492567 | 182 / 182 | 535 / 535 | match |

Further event measurements: all rows of event kind at q = 0.95 (both H): 289456 rows, 173 distinct days, 535 distinct symbols; at q = 0.99: 101396 rows, 132 distinct days, 533 distinct symbols (the distinct event days equal the per-group values, consistent). Placebo (both H): 985187 rows, 182 days, 535 symbols. Total rows measured: **1376039** = sum of the six groups = footer count (R2) = tracked `rows` in the events runinfo. Exactly six groups exist; no other `(kind, q_B, H)` combination is present. The placebo `q_B` is stored as negative zero (R2) and grouped with the exact `0.0` label in the table above.

## 4. Eligibility comparison

| Quantity | Expected | Measured | Result |
|---|---:|---:|---|
| rows (symbol-day) | 105560 | 105560 | match |
| sum of `eligible` / rows with `eligible == 1` | 70283 | 70283 / 70283 | match |
| distinct symbols with at least one eligible day | 543 | 543 | match |
| `eligible` values present | {0, 1} | {0, 1} | consistent |
| distinct (symbol, day) pairs | = rows (one row per symbol-day) | 105560 | match (unique) |
| distinct symbols overall / distinct days | 580 (derived in V3-CAPABILITY-002 §4) / 182 | 580 / 182 | match |

The values 580 symbols and 37 symbols with rows but no eligible day (580 − 543) are now measured, not only derived.

## 5. Exact matches, mismatches, errors, unverified

- Matches: all 18 six-group values (rows, days, symbols), event and placebo subtotals, total rows, all eligibility values above.
- Mismatches: none.
- Errors: none during R5. (The R4 import failure on the other interpreter was not repeated; that interpreter was not used.)
- Still not verified by this task: that the two files are the ones used for any tracked statistic (provenance), the per-slot content, the independence-check coverage, and anything about the NPZ files, which were not read.

## 6. What changed on Lab and what did not

- Created and then deleted: one scratch directory (virtual environment with `pyarrow`) in a temporary location. In addition, one stray temporary marker file in the account's home directory was created by mistake while recording the scratch directory name; it was deleted in the same cleanup and verified absent. Nothing else was written.
- Both artifacts unchanged: SHA-256 re-computed after the read equal the R2 values (`de54a2f4…c2a5` for the events file, `f4c1f0c8…58c` for the eligibility file); sizes and modification times (2026-12-06 14:42:44.78 and 14:42:44.89 UTC) unchanged.
- No existing or project environment, interpreter, configuration, other project content, database, network service other than the package retrieval, exchange, credential or Production access was used. No experiment, protocol, test, collector, job or NPZ was run or opened. No worktree status or directory inventory was taken. No raw rows, symbol names, private paths, host names, user names or environment identifiers are in this report.

## 7. Limitations

These aggregates strengthen **content** reconciliation between the two files and the tracked power-table CSV and summary. They do not by themselves prove provenance, historical identity (that these are the files behind any tracked result), deterministic reproduction, or end-to-end scientific validity. The separate a1/a2 NPZ calibration mismatch reported in R2 remains unresolved and was not investigated. Source, tests, configuration, data, results, runinfo, calibration files, registries, decisions, `CURRENT_STATE.md` and `NEXT_ACTIONS.md` are unchanged.
