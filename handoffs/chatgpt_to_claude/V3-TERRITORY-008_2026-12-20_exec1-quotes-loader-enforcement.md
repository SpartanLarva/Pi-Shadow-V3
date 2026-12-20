# V3-TERRITORY-008 — Route EXEC-1 quote reads through the central loader

**Task ID:** V3-TERRITORY-008  
**Date issued:** 2026-12-20  
**Priority:** P0  
**Authorization:** DL-016 and DL-017, within DL-018's observation-territory invariant and DL-020's V2 exclusion. Non-production `development/v3-build` only.  
**Independent review basis:** [V3-TERRITORY-007 review](../../reviews/V3-TERRITORY-007-INDEPENDENT-REVIEW.md).

## Objective

Remove the two evidenced EXEC-1 direct quote-data bypasses by routing their quote reads through the existing `data_contract/loader.py::load_quotes` API. Preserve the existing analysis inputs and historical result artefacts. This is a narrowly scoped reader-enforcement change, not a loader, manifest or authority redesign.

## Confirmed source paths

- `protocols/exec1.py`: direct glob and `pd.read_parquet` of `raw/quotes_1m`; currently reads `timestamp, symbol, spr_bps_med, bid_usd_med, ask_usd_med, mid_last`.
- `protocols/exec1_report.py`: direct glob and quote-file `pd.read_parquet` of `raw/quotes_1m`; currently reads `symbol, spr_bps_med, bid_usd_med, ask_usd_med`. It also reads the derived result `protocols/results/EXEC1_placements_20261208.parquet` into `P`; that result read is not a market-data bypass and MUST remain unchanged.

Existing reference: `protocols/exec2.py` already uses `loader.load_quotes`.

## Required implementation

1. Route the raw quote read in both scripts through `loader.load_quotes`.
2. Preserve the exact UTC day interval:
   `days=[str(d.date()) for d in pd.date_range('2026-11-11','2026-12-04')]`.
3. Preserve the per-script quote columns exactly:
   - `exec1.py`: `timestamp, symbol, spr_bps_med, bid_usd_med, ask_usd_med, mid_last`.
   - `exec1_report.py`: `symbol, spr_bps_med, bid_usd_med, ask_usd_med`.
4. Use `symbols=None`. Do not create a protocol-local symbol list or intersect/filter a locally discovered universe. The central loader must resolve this to the global observation territory.
5. Supply a non-empty purpose that accurately describes EXEC-1 execution-friction/markout analysis. Do not describe a directional mid-price analysis merely as generic descriptive work.
6. Retain the existing assertion that no data at or after `2026-12-05` is used.
7. Preserve the existing `exec1_report.py` read of `protocols/results/EXEC1_placements_20261208.parquet`; do not route this derived result through the market-data loader or modify it.
8. Do not add a shared helper or abstraction solely for test convenience. If a small helper is demonstrated to be necessary, keep it narrowly scoped and explain why in the report.

## Synthetic acceptance tests

Add one focused test file under `protocols/`. Use temporary synthetic quote parquet files and monkeypatch `loader.QUOTES` and `loader.REG`; do not access real raw data.

1. **Parity:** on in-territory synthetic rows, the loader-backed quote frame matches the old glob-and-concat reader for the selected columns, row order and dtypes; preserve legacy `BASE_USDT` spelling in returned rows.
2. **Territory filtering:** a non-member symbol present in a quote file is absent from the returned frame and counted in the access log's `rows_outside_territory`.
3. **Holdout and purpose:** a day at or after `2026-12-05` is denied and logged; missing or blank purpose is denied and logged.
4. **Static boundary check:** neither EXEC-1 script retains a raw quote-directory glob, quote-file `pd.read_parquet` call or raw quote data-root constant. The existing derived-result read of `protocols/results/EXEC1_placements_20261208.parquet` in `exec1_report.py` is explicitly allowed and must remain.
5. **Access logging:** the access log contains the quote read with its EXEC-1 purpose and `reserve_overlap` metadata. The selected interval overlaps `QUOTES_RESERVE_FROM='2026-10-01'`; the current loader logs this overlap but does not deny it.
6. **Historical preservation:** no file under `protocols/results/` changes.

Because both scripts execute at import, tests must isolate side effects. Prefer AST assertions plus isolated `runpy` execution with monkeypatched loader/data/result I/O. If a different strategy is used, explain how it verifies the actual script call and prevents result-file writes. Do not weaken the test by validating only a copied helper while leaving the script's call unverified.

## Restrictions

- Work only in GitHub repository `SpartanLarva/Pi-Shadow-V3`, branch `development/v3-build`.
- No Lab, Production, raw/holdout data, external volumes, services or databases.
- Do not modify `data_contract/loader.py`, the territory manifest, `get_observation_territory()`, registry authority, holdout policy, configuration or decision records.
- Do not modify or regenerate historical result artefacts.
- Do not inspect or migrate V2 downstream/runtime components.
- Do not claim complete global-invariant enforcement after this task.
- No deployment or production-affecting action.

## Deliverables

- Minimal source change to the two named EXEC-1 scripts.
- One focused synthetic test file and actual test output.
- Channel B report: `handoffs/claude_to_chatgpt/V3-TERRITORY-008-REPORT.md`.
- Exact changed paths, commit SHA, tests actually run, test results, and remaining limitations.

## Acceptance criteria

1. Both raw quote reads use `loader.load_quotes` with `symbols=None`, a meaningful purpose, the exact date range and existing columns.
2. No direct raw quote discovery/read remains in either script.
3. The derived result parquet read in `exec1_report.py` remains unchanged.
4. Synthetic tests verify parity, territory filtering/logging, holdout/purpose denial, script-level call wiring and result preservation.
5. No manifest, authority, loader, policy, result or production state changes.
6. The report distinguishes verified repository/test evidence from runtime or external-data claims that remain **NOT VERIFIED**.
