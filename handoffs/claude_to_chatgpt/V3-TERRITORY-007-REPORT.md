# V3-TERRITORY-007 — Completion report

**Task ID:** V3-TERRITORY-007
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-20

## Interpretation notes

- Evidence-only task. No code, test, manifest, authority, loader, result, configuration, decision or historical file was changed. The only new file is this report.
- Head: `development/v3-build` was fast-forwarded to `337b183214f14e1f33e4810b609037bae2fb1374` (the V3-TERRITORY-006 independent review is in it); `main` is `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.
- Deviation: "active V3 path" cannot be established by a runtime observation, because no runtime was inspected. I used the weaker repository evidence defined below (V3 protocol or spec, V3 data-contract source, dated V3 results, V3 timer). Wherever that is not enough the class is **NOT VERIFIED**.
- Starting set: the 33 `DIRECT-READ BYPASS` rows of V3-TERRITORY-003 Appendix A (26 market-data, 7 network/metadata), not re-derived by a new AST scan. I did not assume the Appendix or the TERRITORY-006 list is correct; each retained candidate was re-read at header level (docstring, input paths, callers) at head `337b183`. Import/mention callers were searched with `git grep` over the whole tree outside `history/`.
- DL-020 applied: V2-era feature-store readers and their audits were classified by the names and notes already in Appendix A only. Their source was not opened for this task and no former Lab/runtime state was looked at.

## Result in one view

| Group | Files | Class |
|---|---:|---|
| EXP-0001 (`exp0001_common.py` and four callers) | 5 | Closed by V3-TERRITORY-006 (reviewed PASS WITH LIMITATIONS); not counted below |
| V2-excluded under DL-020 | 10 | Out of the V3 backlog (see section 3) |
| **Active-V3 direct market-data readers, loader bypassed** | **2** | `protocols/exec1.py`, `protocols/exec1_report.py` |
| V3 one-off audits (executed, dated results), direct reads | 7 | Active status **NOT VERIFIED** (section 2.B) |
| `protocols/volpkg_report.py` | 1 | Source self-labelled "V2 archive, NOT V3 lineage": **NOT VERIFIED / EXCLUDED FROM V3 BACKLOG** |
| Symbol-basis producer | 1 | `data_contract/build_symbol_month_contract.py` — see 2.C |
| Acquisition / discovery / metadata scripts | 7 | Not observation loaders; scope of DL-018 for acquisition is **NOT DECIDED here** (section 2.D) |

Check: 5 + 10 + 2 + 7 + 1 + 1 + 7 = 33, the 33 `DIRECT-READ BYPASS` rows of Appendix A. The `funding_contract.py` and `prem_contract.py` downloaders were `GUARDED-LOADER` rows in the Appendix; they are listed in 2.D as month-guard-only callers and are not part of the 33.

## 1. Evidence rules used

A path is treated as an **active V3 path** only if the repository shows at least one of: a V3 spec under `protocols/` whose data section names the script's source; a source named in the V3 data contract (`loader.py`, `registry_contract.py`); dated V3 results in `protocols/results/` or `audits/`; a V3 timer under `collectors/systemd/`. "Runs now" is **NOT VERIFIED** for everything except the one timer, because no runtime was inspected. No script in the list below is imported by any other file in the repository (`git grep` found no importer), so each one is a stand-alone entry point started by hand.

## 2. Candidates

### 2.A Active V3 direct market-data readers that bypass the central loader (2)

| Path | Data type | Direct mechanism | Callers | Evidence it is V3 | Existing boundary |
|---|---|---|---|---|---|
| `protocols/exec1.py` (blob `a0e3d6d6`) | quotes (`raw/quotes_1m`) | `glob` over `YYYY-MM/YYYY-MM-DD/*.parquet`, own folder-name date filter `2026-11-11..2026-12-04`, `pd.read_parquet`; reads every symbol present in the files; no purpose, no registry, no access log | none (stand-alone) | `EXEC_1_spec.md` (2026-12-08) names `raw/quotes_1m` and the `holdout >= 2026-12-05` rule; `quotes_1m` is a source of data-contract v1.4 in `loader.py` and `registry_contract.py`; results `EXEC1_report_20261208.txt`, `EXEC1_supp_20261208.txt`, `EXEC1_placements_20261208.parquet.sha256` | `loader.load_quotes(days, symbols=None, purpose, columns)` |
| `protocols/exec1_report.py` (blob `66197f49`) | quotes | the same glob and filter (D2 set from median spread/top-book), plus `EXEC1_placements_20261208.parquet` from the results folder | none | same spec and results | `loader.load_quotes` |

Both bypass the territory (all symbols in the files) **and** the central holdout and logging controls; they enforce the day window only by code. Their sibling `protocols/exec2.py` already reads the same days through `loader.load_quotes(days, purpose=..., columns=[...])`, so the intended pattern exists. Historical results exist, so these are "re-runnable V3 protocol scripts", not scheduled runtime: ongoing use is **NOT VERIFIED**. The symbols of the EXEC-2 D2 list (32 symbols, `protocols/results/EXEC2_D2_symbols_20261208.txt`, legacy `BASE_USDT` spelling) all canonicalize to territory members (checked with `canonicalize(..., allow_legacy=True)`: 0 outside). The EXEC-1 placements parquet itself is not in the repository (only its `.sha256`), so the EXEC-1 symbol set was not compared.

### 2.B V3 one-off audits with direct reads (7) — active status NOT VERIFIED

All are read-only descriptive scripts with dated result files in `audits/`, no importer, no schedule evidenced:

| Path | Data type | Mechanism | Result evidence |
|---|---|---|---|
| `audits/atr_tick_by_month.py` | 5m klines (`raw` parquet) + exchangeInfo snapshot | glob of raw 5m parquet | `atr_tick_by_*_20261205.*` |
| `audits/tick_heuristic_check.py` | raw 5m parquet + exchangeInfo | glob | `tick_heuristic_check_result_20261205.txt` |
| `audits/quote_data_audit.py` | quotes | glob over all quote files; symbol universe from a data-volume manifest not in the repo | `quote_data_audit_result_20261125.txt` |
| `audits/universe_checks_20261206.py` | Vision 5m archives + exchangeInfo | direct archive reads; symbols from `universe_by_symbol_20261206.csv` | `universe_checks_result_20261206.txt` |
| `audits/universe_coverage_report.py` | raw 5m, manifests, exchangeInfo | direct; manifests are outside the repository | no result file found for it (**NOT VERIFIED** whether one exists elsewhere) |
| `audits/vision_vs_raw_compare.py` | Vision 5m vs raw 5m | directory listing + direct reads | summarized in the data-contract builder inputs |
| `audits/vision_rest_arbiter.py` | Vision 5m vs raw vs REST | direct reads + REST | same |

Classification: V3 historical audits. Several compare the Vision archive with the `raw/` 5m files produced by the earlier collector (the `vision_*_download.py` docstrings describe those files as covering only the 383-symbol manifest). I did not investigate where those `raw/` files came from. Because these scripts measure the data itself (coverage, defects, tick sizes), a territory restriction would change what they are for; whether they should be bound is a policy point, not an inventory fact.

### 2.C Symbol-basis producer (1)

`data_contract/build_symbol_month_contract.py` (blob `745e7624`) builds the S6 symbol-month contract by globbing the Vision archive directory and reading archive CSVs; S6 is one of the two sources of the frozen 910-member manifest. Routing it through `get_observation_territory()` would be circular. It should be treated as the tool that creates a versioned successor basis (DL-019: a successor must be a versioned set with lineage), not as an observation reader to route. No code change is proposed; a written rule is.

### 2.D Acquisition, discovery and metadata scripts (7 bypass rows, plus 2 month-guard-only downloaders)

| Path | What it does | Symbol source |
|---|---|---|
| `collectors/exchange_info_snapshot.py` | daily full `exchangeInfo` archive (V3; timer `pishadow-v3-exchangeinfo.timer` in `collectors/systemd/`) | whole exchange response (by design; it dates delistings) |
| `collectors/vision_inventory.py` | lists all symbols in the remote archive | remote listing |
| `collectors/vision_5m_download.py`, `collectors/vision_1d_download.py` | immutable copy of Vision archives | every symbol in `inventory_20261205.json` on the data volume (not in repo) |
| `protocols/funding_vision_inventory.py` | listing of Vision funding archives | `family_v1` symbols |
| `protocols/funding_vision_completeness.py` | downloads funding zips Jan–Jun | `FUNDING_vision_inventory_20261207.csv` |
| `protocols/funding_extra_checks.py` | REST/metadata checks | same CSV |
| `protocols/funding_contract.py`, `protocols/prem_contract.py` | download funding/premium archives for the inventory CSV; call `loader.check_funding_months` / `check_premium_months` (month-only guards, no symbol parameter) | same CSV |

Measured fact: the symbol set of `FUNDING_vision_inventory_20261207.csv` has 655 symbols, all inside the 910-member territory (0 outside).

These bring data in; they do not load it for observation. Whether DL-018's invariant also binds acquisition is not stated by the evidence I used and is **not decided here**. DL-020 makes the collectors eligible for selective migration after review; any territory behaviour for them belongs to that review, not to this inventory. `exchange_info_snapshot.py` and the V3 timer are the only items with evidence of a scheduled runtime.

### 2.E `protocols/volpkg_report.py` — NOT VERIFIED / EXCLUDED FROM V3 BACKLOG

It reads `raw/funding` for Jan–Jun in one block (section G), and the script itself labels that source "V2 archive, NOT V3 lineage"; `VOLPKG_1_spec.md` says the same. The symbols read come from the episode files produced by `volpkg_run.py` (a guarded-loader script), not from a directory discovery. Treated as a data-lineage question, outside this task's boundary; not assigned as V3 enforcement work.

## 3. V2-excluded (10 files; not unresolved V3 violations)

`protocols/a1_0_freeze_universe.py`, `a1_0_measure.py`, `a1_2_loader_equivalence.py`, `a1_2_measure.py`, `a2_0_data_sufficiency.py`, `a2_0_measure.py`; `audits/a1_2_exec_historical_exploratory.py`, `audits/a1_2_exec_reconcile_selection_exploratory.py`, `audits/rs_bottom_robustness_exploratory.py`, `audits/rs_bottom_tier_net_exploratory.py`. Basis: DL-020, which resolves NEXT_ACTIONS #19, and the notes in Appendix A (feature-store `feather`, `A1_0_universe.txt`, `a1_*/a2_*` families). `a1_2_measure.py` and `a1_2_loader_equivalence.py` are not assigned (task rule), even though they also read raw quotes. Source was not re-opened.

## 4. Guarded callers and central-boundary gaps

- 26 files already call a central loader function (Appendix A `GUARDED-LOADER`); since TERRITORY-005 their symbol arguments are checked there. Their historical results were produced before that check and were not re-run; no territory re-validation of old results is claimed.
- `loader.check_funding_months`, `check_premium_months` and `check_quotes_days` are month/day-only guards with no symbol parameter. They are used by download scripts (2.D). This is a gap in the boundary's coverage of acquisition, not a reader.
- The territory covers only what goes through the loader. **Complete global-invariant enforcement is NOT CLAIMED.**

## 5. Recommended next implementation unit (not started)

**V3-TERRITORY-008 — route `protocols/exec1.py` and `protocols/exec1_report.py` quote reads through `loader.load_quotes`.**

- Why this one: it is the only evidenced active-V3 direct market-data reader left that bypasses the territory and the central holdout/logging controls; the pattern already exists in `exec2.py`; the change is two files.
- Paths: `protocols/exec1.py`, `protocols/exec1_report.py`; a new focused test file; tests of the existing loader unchanged; no result file, loader, manifest or authority change.
- Use: `days=[str(d.date()) for d in pd.date_range('2026-11-11','2026-12-04')]`, `loader.load_quotes(days, purpose=<EXEC-1 string>, columns=[...])` with the same columns as now (`exec1.py`: `timestamp, symbol, spr_bps_med, bid_usd_med, ask_usd_med, mid_last`; `exec1_report.py`: `symbol, spr_bps_med, bid_usd_med, ask_usd_med`). Keep the existing `assert` that nothing at or after 2026-12-05 is used.
- Open design point for the reviewer: both scripts execute at import, so either a tiny shared function (as `exp0001_common.py` did) or static plus `runpy`-based tests are needed; I recommend whichever the reviewer prefers over adding a new abstraction by default.
- Synthetic acceptance tests (temporary parquet quote directories, `loader.QUOTES`/`REG` monkeypatched, no real data):
  1. returned frame equals the old glob-and-concat reader on member symbols (columns, row order, dtypes, legacy `BASE_USDT` spelling preserved);
  2. a non-member symbol present in a file is not returned and is counted in the loader log (`rows_outside_territory`);
  3. a day at or after 2026-12-05 is denied by the loader and logged; a missing `purpose` is denied;
  4. no `glob`/`read_parquet`/data-root constant remains in the two scripts (AST check);
  5. the loader access log records one `quotes` record with the EXEC-1 purpose;
  6. no file under `protocols/results/` changes.
- Risks to state in that task: the scripts' published copies carry placeholder paths; the symbol set may shrink if the real files hold non-members (unmeasurable without raw data, **NOT VERIFIED**); result lineage — no EXEC-1 result in the repository records the script hash, but external records are **NOT VERIFIED**.

Later candidates, in no committed order: a written rule for successor territory builds (2.C); Owner/ChatGPT scope decision for acquisition scripts (2.D) with the DL-020 collector review; the audits only if re-use is planned (2.B).

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-TERRITORY-007-REPORT.md
```

## Commit SHA

No source commit: the report is the only change. It is committed in one commit; a report cannot hold its own SHA, so read it from the branch.

## Tests and their actual results

None run and none changed (evidence-only task). Measured with the repository files and the authority only: the symbol set of `FUNDING_vision_inventory_20261207.csv` is 655, 0 outside the territory; the 32 EXEC-2 D2 symbols are 0 outside the territory.

## Evidence

- Appendix A counts reused: 96 files; 26 + 7 = 33 `DIRECT-READ BYPASS` rows.
- `git grep` for importers/mentions of each candidate returned no import in the repository outside reports; the only dependency chain found is `vision_inventory.py` → `vision_*_download.py` (inventory JSON) and the funding scripts reading `FUNDING_vision_inventory_20261207.csv`.

## Discovered defects

- Appendix A labelled `data_contract/loader.py` a "derived-result reader"; that is an older classification artefact, not a defect in the loader.

## Outstanding risks

- "Active" is evidence-based, not runtime-verified (**NOT VERIFIED**).
- 2.B and 2.D conclusions depend on a policy not decided here.
- Acquisition scripts can still pull symbols beyond the territory; this is outside the loader boundary.

## Recommended next step

ChatGPT's independent review, then issue V3-TERRITORY-008 as above if accepted.
