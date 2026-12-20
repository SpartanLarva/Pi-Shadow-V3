# V3-TERRITORY-008 — Completion report

**Task ID:** V3-TERRITORY-008
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-20

## Interpretation notes

- Starting head: `0f95861101e1730125b939d0b009a7bc0bd3dbe7` (live remote head, checked again immediately before the source commit). `main` is `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`. Source blobs before the change: `protocols/exec1.py` `a0e3d6d6f554c68dee81a18ef9f00c7fbe5575c8`, `protocols/exec1_report.py` `66197f492b62df417f01b6b5a7c1b61506b25b29`.
- Deviation 1: global-territory enforcement is **NOT CLAIMED**; other direct readers remain (section "Remaining limitations").
- Deviation 2 (output text): both scripts printed the number of quote files (`files N`). The loader does not expose a file count, so the print now shows the number of requested days (`days 24`). This changes console output only, not any analysis input.
- Deviation 3 (no shared helper): none was added, as instructed. Tests run the real script files with `runpy`.
- Purpose strings: `exec1.py` uses a purpose that names execution friction, placement fill **and post-fill mid-price markout** (the script uses `mid_last` for markout, which is price direction), with "descriptive, no signal". `exec1_report.py` only reads spread and depth, so its purpose says "spread and depth columns only, no price direction".

## Changes made

- `protocols/exec1.py`: the raw quote data-root constant, the glob over day folders and the per-file `pd.read_parquet` are replaced by `loader.load_quotes(days, purpose=..., columns=[timestamp, symbol, spr_bps_med, bid_usd_med, ask_usd_med, mid_last])` with `days=[str(d.date()) for d in pd.date_range('2026-11-11','2026-12-04')]` and no `symbols` argument (the loader resolves that to the territory). The `assert` that no day is at or after 2026-12-05 is kept (now on the requested days). `glob` and `os` imports removed.
- `protocols/exec1_report.py`: the same replacement, with columns `symbol, spr_bps_med, bid_usd_med, ask_usd_med`. The read of `protocols/results/EXEC1_placements_20261208.parquet` into `P` is unchanged and still comes before the quote read. The explanatory comment on the D2 set is kept.
- `protocols/test_exec1_quotes.py` (new): 17 synthetic tests.
- Loader, manifest, authority, policy, configuration, decisions and every file under `protocols/results/` are unchanged.

## Changed file paths

```
M  protocols/exec1.py
M  protocols/exec1_report.py
A  protocols/test_exec1_quotes.py
A  handoffs/claude_to_chatgpt/V3-TERRITORY-008-REPORT.md   (this report; separate commit)
```

## Commit SHA

Source commit: `ffff106a6cfc54f58ed80326501f930904b0a08b` (parent `0f95861101e1730125b939d0b009a7bc0bd3dbe7`). This report is committed separately and cannot contain its own SHA. New SHA-256 values: `exec1.py` `38870960997036d5df1bd9f371dbc4031677df1d2ef4b7cf7b53603e1c97603f`, `exec1_report.py` `123af8c167c8006827485be63a245e3c638f24277eca8b5e0a00a4a265170f0b`.

## Tests and their actual results

| Command | Result |
|---|---|
| `python3 -m pytest -q -p no:cacheprovider protocols/test_exec1_quotes.py protocols/test_exp0001_common.py data_contract/test_observation_territory.py` | `74 passed` (17 new, 19 EXP-0001 wrapper, 38 territory) |
| Mutation: the original (HEAD) `exec1.py` and `exec1_report.py` in a temporary copy, same new tests | `12 failed, 5 passed` — the tests detect the direct readers |

Test strategy (the task asked to explain it): each script file is executed with `runpy.run_path` in a temporary working directory that holds a synthetic result parquet at the same relative path, with `loader.QUOTES` and `loader.REG` pointed at temporary directories and `DataFrame.to_parquet` patched to raise. A spy replaces `loader.load_quotes`, records the script's actual arguments, calls the real function on the synthetic files, and stops the script right after that call (so no analysis runs, and `exec1.py`'s result write is never reached). This verifies the real call in the real script and the real loader behaviour, but not the analysis code after the read.

Coverage:
1. **Wiring:** each script calls `load_quotes` once with the exact 24 days (2026-11-11..2026-12-04), only `purpose` and `columns` keyword arguments (no `symbols`), its exact column list and an EXEC-1 purpose; AST checks agree.
2. **Parity:** on synthetic member rows the loader-backed frame equals the old glob-and-concat reader (same selected columns and order, values, row order, dtypes; legacy `BASE_USDT` and canonical `BTCUSDT` spellings preserved as stored). The only intended difference, a non-member row, is removed from the reference before comparison.
3. **Territory filtering and logging:** the non-member row (`NOSUCH_USDT`) is absent; the access-log record has `kind='quotes'`, the script's purpose, `symbols='territory'`, `rows_outside_territory=1`, `rows` equal to the returned length and `reserve_overlap=True` (the interval overlaps 2026-10-01; logged, not denied).
4. **Holdout and purpose:** day files for 2026-12-05 and 2026-12-06 present on disk are not returned; direct calls with those days are denied and logged; missing, empty or whitespace purpose is denied and logged.
5. **Static boundary:** neither script imports `glob`, retains the data-root constant or a raw quote path; `exec1.py` has no `read_parquet`; `exec1_report.py` has exactly one, with the literal `protocols/results/EXEC1_placements_20261208.parquet`, before the quote read.
6. **Preservation:** a hash of the repository `protocols/results/` tree is identical before and after running both scripts through the harness.

## Evidence

- Complete diff: three paths in the source commit (listed above); scan of `git diff --cached` for local paths, addresses and secret-like strings found no match; no path under `protocols/results/`, `data_contract/` or `history/` is in the commit.
- Published copies keep the placeholder convention already used by `exec2.py` (`sys.path.insert(0,'<V3_REPO>/data_contract')`), so the scripts are not runnable as published without local path substitution, as before.

## Discovered defects

- `loader.load_quotes` returns `None` when no day folder holds files; the scripts would then fail on `Q['timestamp']`/`Q['top']` with a `TypeError`, where the old code failed in `pd.concat` with a `ValueError`. Both fail, with different messages. The loader was not changed.
- The old `exec1_report.py` concatenated the per-file frames keeping each file's own index; `load_quotes` resets the index. The script only groups and aggregates, so no result depends on the index (checked by reading the script's remaining statements, not by running it).

## Remaining limitations

- **NOT VERIFIED:** behaviour on real quote data. No raw data was read and neither script was run end to end, so real parity of EXEC-1 results was not tested, and whether real files contain non-member symbols (which the new read would drop) is unknown. The historical result files remain as published and were not regenerated.
- **NOT VERIFIED:** whether any external record references the script hashes.
- The loader sorts and concatenates per file in day order, as the old glob did, but real parquet dtypes and timezone handling were only exercised with synthetic UTC timestamps.
- Remaining direct readers (not changed here and not reclassified): the V3 audits (`audits/atr_tick_by_month.py`, `tick_heuristic_check.py`, `quote_data_audit.py`, `universe_checks_20261206.py`, `universe_coverage_report.py`, `vision_vs_raw_compare.py`, `vision_rest_arbiter.py`), `protocols/volpkg_report.py`, `data_contract/build_symbol_month_contract.py` and the acquisition/discovery scripts. Their status is as recorded in the V3-TERRITORY-007 report and its review. Complete global-invariant enforcement is **NOT CLAIMED**.

## Recommended next step

ChatGPT's independent review. After it, the next enforcement choice is a policy decision (acquisition scripts and one-off audits), not an implementation unit of the same kind.
