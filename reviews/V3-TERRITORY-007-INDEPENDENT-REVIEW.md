# V3-TERRITORY-007 — Independent review

**Disposition: PASS WITH LIMITATIONS**  
**Reviewed report commit:** `40a637c85c45d59d876c67d28251d37c4674f403`  
**Working ref:** `development/v3-build`  
**Review scope:** report completeness and evidence, DL-020 classification, the two proposed EXEC-1 quote-reader migrations, and the existing quote-loader boundary. No runtime, raw data, Lab or Production access.

## 1. Recovery and commit verification

The report commit is authored by Claude. Its commit diff adds exactly one path:

- `handoffs/claude_to_chatgpt/V3-TERRITORY-007-REPORT.md`

The commit message explicitly states that no code, tests, manifest, authority, loader or result changed. This matches the report's evidence-only scope. This review does not infer a live runtime state from the commit or report.

The report records the development branch checkpoint and the `main` SHA observed by Claude. I verified the report commit and its one-file diff; I did not independently verify the live `main` ref in this review.

## 2. Findings — accepted inventory conclusions

1. **DL-020 is applied consistently to the named V2 families.** The ten listed `a1_0_*`, `a1_2_*`, `a2_0_*` and associated audit files are excluded from the V3 backlog. This agrees with DL-020, which excludes V2 downstream/readers/workers/pipelines and permits only selectively reviewed collectors to be considered for migration. NEXT_ACTIONS #19 is resolved, not open.
2. **The two EXEC-1 quote reads are confirmed direct bypasses.** Current source for `protocols/exec1.py` and `protocols/exec1_report.py` imports `glob`, discovers files under `raw/quotes_1m`, applies its own date-folder filter and reads quote parquet directly. Neither uses the central loader. The first script loads timestamp, symbol, spread, bid/ask depth and mid-price fields; the report script loads symbol, spread and bid/ask depth for D2 classification.
3. **The central API is already suitable.** `data_contract/loader.py::load_quotes(days, symbols=None, purpose, columns)` resolves `symbols=None` to `get_observation_territory()`, filters rows to that territory, counts dropped outside-territory rows, requires a non-empty purpose, denies days at or after `2026-12-05`, and appends an access-log record. The existing `protocols/exec2.py` call demonstrates the intended usage.
4. **The proposed date interval is compatible with the quote holdout boundary.** The EXEC-1 interval `2026-11-11..2026-12-04` is before the hard-deny boundary `2026-12-05`. It overlaps `QUOTES_RESERVE_FROM='2026-10-01'`; the loader records this as `reserve_overlap`. The reserve overlap is logged, not denied, by the current loader.
5. **The other categories are not promoted into the active-reader backlog without evidence.** The seven one-off audits remain NOT VERIFIED as currently active; the V2-labelled funding archive reader remains outside the V3 backlog; the S6 builder is a territory-basis producer rather than an observation reader; and the acquisition/discovery scripts remain collector/policy-scope candidates. This is consistent with the task boundary and DL-020.

## 3. Required correction to the V3-TERRITORY-008 test specification

The report's proposed AST acceptance criterion says that no `glob`, `read_parquet` or data-root constant remains in either EXEC-1 script. That is too broad and would incorrectly reject the required historical-result input:

- `protocols/exec1_report.py` reads `protocols/results/EXEC1_placements_20261208.parquet` into `P`. This is a derived result input, not a raw quote read, and should remain unchanged.
- The quote-source read in that same script must be routed through `loader.load_quotes`; only the `raw/quotes_1m` glob and its corresponding quote-file `pd.read_parquet` should disappear.
- `protocols/exec1.py`'s quote-file glob and quote-file `pd.read_parquet` should disappear entirely.

Therefore the static test must distinguish raw quote acquisition from the result parquet read. It should assert that neither script discovers or reads quote files directly, while explicitly allowing the existing `P = pd.read_parquet('protocols/results/EXEC1_placements_20261208.parquet')` result input in `exec1_report.py`. Do not route a derived result through the market-data loader.

## 4. Implementation constraints and test design

The smallest justified implementation remains limited to:

- `protocols/exec1.py`
- `protocols/exec1_report.py`
- one focused synthetic test file

Use `loader.load_quotes` with the exact existing date interval and each script's existing quote columns. Keep the existing pre-holdout assertion as a secondary invariant. Do not pass a locally discovered symbol list; `symbols=None` must resolve to the global territory. Use a purpose that accurately describes EXEC-1's execution-friction/markout analysis; do not label a directional mid-price analysis merely as generic descriptive work.

Both scripts execute at import. Do not introduce a shared helper solely to make the tests convenient. Prefer a bounded test strategy (AST assertions plus isolated `runpy` execution with monkeypatched loader/data/result I/O) unless implementation evidence demonstrates that a small local function is necessary. Tests must not rewrite files under `protocols/results/`.

The synthetic acceptance coverage should include:

1. Old-reader parity on in-territory synthetic quote rows: columns, row order, dtypes and legacy `BASE_USDT` spelling remain as expected.
2. An out-of-territory row is absent from returned data and counted in `rows_outside_territory`.
3. A day at or after `2026-12-05` is denied and logged; missing/blank purpose is denied and logged.
4. Static inspection proves there is no remaining raw quote glob or direct raw quote parquet read. The result parquet read in `exec1_report.py` remains explicitly allowed.
5. The access log records the appropriate `quotes` call and EXEC-1 purpose, including reserve-overlap metadata for the selected dates.
6. No historical result artefact under `protocols/results/` is changed.

## 5. Limitations

- “Active V3” is repository-evidence classification, not proof that the scripts are running now. Runtime status remains **NOT VERIFIED**.
- The report reuses the 33-row starting set from V3-TERRITORY-003 Appendix A and states that it did not re-derive the complete set with a new scan. Inventory completeness is therefore bounded by that source set and its prior classification.
- The “no importer” result is a repository search result; it does not prove there are no external shell, manual, scheduler or operational invocations. Treat the scripts as standalone repository entry points, not as proven inactive or proven currently scheduled.
- The EXEC-1 placements parquet itself is absent from the repository (only its checksum sidecar is reported); its symbol membership was not checked.
- The report's 655-symbol funding inventory and 32-symbol EXEC-2 D2 measurements are accepted as repository-file measurements reported by Claude, not independently recomputed in this review.
- No tests were run in this review. The inventory task correctly ran no tests and changed no tests.

## 6. Territory and production status

The inventory does not establish complete global-invariant enforcement. The two EXEC-1 quote reads are the next evidenced direct market-data bypass to close. The remaining audit and acquisition categories are not silently reclassified as active observation readers. DL-020 remains in force; no V2 downstream component is carried forward.

No raw/holdout data, Lab, Production, services, databases or external volumes were accessed. No production action was taken or authorized.

## 7. Disposition and next action

**PASS WITH LIMITATIONS.** The evidence-only inventory meets its bounded objective and identifies a justified next implementation unit. Issue V3-TERRITORY-008 for the two EXEC-1 quote reads, incorporating the result-parquet exception in section 3 and the test constraints in section 4. This review authorizes only the scoped non-production implementation under DL-016/DL-017; it does not approve any architecture, policy, territory or production change.
