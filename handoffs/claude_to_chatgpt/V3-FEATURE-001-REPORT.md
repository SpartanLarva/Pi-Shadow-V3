# V3-FEATURE-001 — Evidence inventory of existing EXP-0001 feature calculations

**Task ID:** V3-FEATURE-001
**Execution status:** COMPLETE
**Date:** 2026-12-20
**Branch / source ref inspected:** `development/v3-build` at `cd6662b2851959911b77e704fecf9877047b0ade` (working tree clean before writing; `main` not touched).
**Nature:** evidence-only. No source, test, protocol, data, registry, result or configuration file was changed. No Feature Engine layer, API or registry is named, designed or approved here.

Facts are marked **[SOURCE]** (read in the named files), **[ARTIFACT]** (read in tracked result files, no script run) or **[CHECK]** (small synthetic or arithmetic check run for this report). Recommendations are only in section 9.

## 1. Inspected files and functions

| File | Lines | Functions / top-level code |
|---|---|---|
| `protocols/exp0001_common.py` | 27 | `symbols()`, `load()`, `MONTHS`, `COLS` |
| `protocols/exp0001_g_selection.py` | 55 | `derive(p)`, `work(sym)`, main block (G selection) |
| `protocols/exp0001_events.py` | 73 | `btc()`, `work(sym)`, main block |
| `protocols/exp0001_power_table.py` | 80 | `work(sym)`, main block |
| `protocols/exp0001_primary.py` | 52 | `boot_p`, `holm`, `daily`, `shrink`, `run`, main block |
| `protocols/exp0001_independent_check.py` | 20 | module-level script (not named in the task; read because it consumes the event output) |
| `protocols/test_exp0001_common.py` | 208 | wrapper tests |
| `protocols/EXP_0001_protocol.md` | — | §2–§6 read as the stated intent for comparison |
| `data_contract/loader.py`, `observation_territory.py` | — | consulted only for the data-access boundary; not re-reviewed |

All five EXP-0001 scripts exist in the repository as one sanitized import (commit `3c38709`, 2026-12-19); there is no earlier per-file history here. Output and input paths in the scripts are the placeholder `<V3_REPO>/...`, so the published scripts are not runnable as they stand (**[SOURCE]**).

## 2. Caller / consumer map

```
observation territory (get_observation_territory) --> exp0001_common.symbols() --> main blocks of g_selection, events, power_table
loader.load (central guard) --> exp0001_common.load(sym, MONTHS[:6]) --> work() in g_selection, events (also btc()), power_table; px() in independent_check
g_selection.derive --> imported by events.py and power_table.py (also used inside g_selection.work)
g_selection.work  --> EXP_0001_gate_by_symbol_day.csv, EXP_0001_G_selection_result.txt
events.work       --> EXP_0001_events_discovery.parquet --> primary.py (EV), independent_check.py, abs_h2_checks.py, abs_h2_decomp_run.py, abs_h2_overlap_count.py, abs_h2_run.py
gate_by_symbol_day.csv --> abs_h2_checks.py, abs_h2_overlap_count.py, abs_h2_placebo_count.py (ABS-H2 eligibility)
power_table.work  --> EXP_0001_power_table_20261205.csv + summary (no script in the repo reads them; ABS_H2 / FUNDING docs reference results only in prose)
```
**[SOURCE]** (`grep` for the artifact names and for `derive`/`import exp0001_*`). The ABS-H2 scripts were found as consumers by search only; they were not analysed. `exp0001_primary.py` does not import any other EXP-0001 module; it consumes the parquet columns `symbol, W, q, day, slot, sign, ret, btc_ret, pct, floor_r1`.

## 3. Calculation classification and semantics

Common input (all calculation scripts): `exp0001_common.load(sym, 2026-01..2026-06)` returns 5m rows `open_time + open, high, low, close, volume, quote_volume, count, taker_buy_volume, taker_buy_quote_volume`, de-duplicated and sorted; symbols come only from the territory authority. These months are below the `2026-08` guard, so no `hypothesis_id` is passed. Discovery days are 2026-01-31 … 2026-06-30 (hard-coded).

| # | Calculation | Source (file: lines) | Class | Inputs | Window / lookback / boundary | Output and consumers |
|---|---|---|---|---|---|---|
| C1 | True range `tr=max(h-l,|h-pc|,|l-pc|)`, `pc` = previous **row** close (first row uses its own close) | g_selection:23, events:24, power_table:16 | **feature candidate** | h,l,c | row-wise, no window | ndarray, input of C2 |
| C2 | "ATR14" = `np.convolve(tr, ones(14)/14, 'full')[:n]`, a simple moving average of 14 **rows** including the current row | g_selection:24, events:25, power_table:17 | **feature candidate** | tr | 14 rows back from each row. For the first 13 rows of a series the sum is divided by 14 anyway (**[CHECK]**: `atr[0]==tr[0]/14`, `atr[13]==mean(tr[0:14])`), so warm-up values are deflated. Computed once over the whole 6-month series; a value at row i depends only on rows ≤ i | ndarray; used only through C4 |
| C3 | Tick estimate `derive(p)`: largest candidate `{5,2,1}×10^k` (k=3…-9) for which all prices are multiples (|q-round(q)|<1e-6, round(q)≥1); needs ≥50 distinct positive finite prices | g_selection:10–17 (single definition) | feature candidate (a data-derived property) | O,H,L,C of the preceding 30 UTC days, volume>0, ≥2000 bars | strictly past: days `[dd-30, dd)`; `None` if unresolved | float or `None`; imported by events, power_table |
| C4 | Gate = `median(atr[past rows]) / tick` against G | g_selection:33, events:34, power_table:27–28 | **protocol-specific eligibility** (G=10 frozen; selection rule §6) | C2, C3 | median over the same past window; PIT-safe by day | boolean per symbol-day; `gate` column in `gate_by_symbol_day.csv` |
| C5 | Calendar regressors: `hour=(ot//3600000)%24`, `weekend=((ot//86400000)+3)%7>=5` (UTC; 1970-01-01 is Thursday) | events:26, power_table:18 | **feature candidate** | `open_time` ms | none | int / float arrays. **[CHECK]**: flag is 0 for Fri 2026-01-30, 1 for Sat 01-31 and Sun 02-01, 0 for Mon 02-02 |
| C6 | Range in ticks `r=max((h-l)/tick,1)`, `y=log r` | events:41,45; power_table:40,42,47; g_selection:37 uses `(h-l)/tick<=2.5` | feature candidate (representation) | h,l,tick | none | y; `floor_r1` flag (`(h-l)/tick<=1`) |
| C7 | Rolling OLS and residual: `y ~ log(volume) + 24 hour dummies + weekend` (no intercept column; the 24 dummies span it), fit on rows with `slot∈[ds-W,ds)`, `volume>0`, `day>=tick_since`; require `n_fit>=0.6·W`; residual of each current-day bar against the fit; threshold `Q_q` = q-quantile of the fit residuals | events:38–48, power_table:33–50 | **protocol-version-specific feature** ("absorption_residual v1": per-day 00:00 UTC refit, W∈{2016,8640}) | C5, C6, volume | window measured in 5m slots (not rows); strictly before the refit; fit restarted at a tick change (`tick_since` = first day the new tick was derived) | residual `rc`, percentile `pct=searchsorted(sorted res, rc)/len(res)` (events only) |
| C8 | Event selection: `rc<Q_q`, cooldown 12 slots counted from the last **accepted** event per (W,q), entry row t+1 must exist and have volume>0, exit row t+1+H (H=12) must exist, `sign=sign(2·taker_buy−volume)≠0` | events:46–61, power_table:49–61 | **protocol-specific event logic** | C7, slots | per symbol-day | one record per event (events) or counters (power_table) |
| C9 | Returns `ret=log(open[t+1+H]/open[t+1])`, `btc_ret` (same slots on BTCUSDT, NaN if either slot is missing), sign | events:57–61 | protocol-specific label construction | open prices | forward H=12 slots after the event | `ret, btc_ret, sign` columns |
| C10 | Shares of bars with range ≤ 2.5 ticks; G selection p90 rule | g_selection:37, 47–54 | protocol-specific selection logic / statistical summary | C4, C6 | per symbol-day / symbol-month | `gate_by_symbol_day.csv`, chosen G |
| C11 | Block bootstrap (L=5, B=10000), Holm, shrinkage (K=30), profiles, fee | primary.py | **statistical validation / result calculation** | events parquet | none (operates on event output) | variants / profiles / by-symbol CSVs |
| C12 | Independent recomputation of `sign`, `ret`, `btc_ret` for 500 random events through a pandas path | independent_check.py | verification of C8/C9 outputs only | events parquet, `C.load` | — | one printed line |
| C13 | Territory enumeration and guarded loading | exp0001_common.py | **data-access / territory control (not a feature)** | — | — | — |

## 4. Duplicated calculations and semantic differences (AC-02)

**Textually identical copies (Source-verified):**
- C1+C2 in three files (g_selection:23–24, events:24–25, power_table:16–17).
- C5 in two files (events:26, power_table:18).
- The design matrix `[log v, one-hot(hour), weekend]` and the fit/candidate residual in events:42–45 and power_table:41–47 (differ only in variable names), and the `for W in WS` window mask `(slot>=ds-W)&(slot<ds)&(v>0)&(day>=tick_since)`.
- Tick-regime handling (`prev_tick` / `tick_since`) in events:32–33 and power_table:25–26.
- Event-admission conditions and their order: cooldown → t+1 exists with volume>0 → exit row exists → sign≠0 → accept and set `lek` (events:50–61, power_table:54–61). `last_ev` is updated only for accepted events in both.
- Constants `G=10; H=12; COOL=12; WS; QS; SL=300000` are repeated in both files.

**Semantic differences between event builder and power table (no assumption of equivalence):**
1. Output: events keep rows with returns; power_table keeps only counters (by design, protocol §9).
2. Residual sorting: events sort `res`; power_table does not. The quantile value is not affected; only events need the sorted array for `pct`.
3. Exclusion labels: power_table counts "t+1 row missing" and "entry volume 0" in one counter (`excl_entry_vol0`); events do not count exclusions.
4. Sign test: events use `np.sign(2*tb-v)==0`, power_table `tb*2-v==0`. These agree for finite values; NaN handling was not examined.
5. Gate comparison: power_table computes `gate` then tests `gate<G`; events test the same expression inline.
6. power_table also tracks insufficient-fit days and eligible days per (W,q); events do not.
7. `events.py` additionally computes `pct`, `btc_ret` and a process-global BTC cache (`btc()`).

**g_selection vs the other two:** the same ATR/tick/gate expressions, but days are `datetime64[D]` from `pd.to_datetime(...).dt.floor('D')` instead of integer `ot//86400000` (equivalent for UTC milliseconds). g_selection skips a day when `cur.sum()==0` over all bars and again when no volume>0 bar exists, which is equivalent to the other two scripts' check on `volume>0` bars. It has no `tick_since` (not needed, no fit).

**Artifact-level parity evidence between the two paths [ARTIFACT]/[CHECK]:**
- Sum of `events` in `EXP_0001_power_table_20261205.csv` over all 14364 rows = **3398188**; the `rows` value in `EXP_0001_events_discovery.parquet.runinfo` is **3398188**.
- For each of the six (W,q) variants, power_table `events` and `event_days` equal `events` and `symbol_days` in `EXP_0001_real_variants.csv` (six of six equal, e.g. W=2016,q=0.05: 438454 and 49668).
- G=10 symbol-days in `gate_by_symbol_day.csv` = 54524; power_table `eligible_symbol_days` (W=2016: 51514, W=8640: 44156) plus `days_insufficient_fit` (3010, 10368) = 54524 in both cases.
Limits: these are aggregate counts, not row-level comparisons. That the artifacts (2026-12-05) were produced by exactly the code in the repository is **NOT VERIFIED** (the repository copy is a sanitized import of 2026-12-19, and `exp0001_common.py` was later changed by V3-TERRITORY-006).

## 5. Time windows, lookbacks, PIT assumptions (AC-04, from source)

- Gate and tick use only days `[dd-30, dd)`; fit uses slots strictly before `dd·288`; both PIT-safe by construction. The ATR value of any past row depends only on rows up to that row.
- Event day `dd` bars are all candidates with `volume>0`; the entry and exit rows are after the event bar, i.e. forward labels, not features.
- **Windows are in slots for the fit but in rows for ATR.** Missing 5m rows (grid holes) are not filled, so ATR windows and `pc` span holes. The protocol §2 says the grid is all 5m slots and volume=0 candles stay in the ATR; whether upstream data are gap-free is **UNKNOWN** here.
- **Protocol §2 trading-period exclusion** (flat candles of stopped symbols) is not implemented in any of the named scripts; whether it is handled upstream is **UNKNOWN / NOT VERIFIED**.
- Warm-up: ATR deflation (C2) affects only the first 13 rows of a symbol series; for a symbol whose data start inside the 30-day look-back, those rows can enter the median. Magnitude not measured.
- `tick_since` is the day on which a *new* tick was first derived (from the previous 30 days), not the true change date (protocol §3 notes tick is an estimate).
- Tick tolerance 1e-6 is absolute in tick units on float prices.

## 6. Existing tests and what they establish (AC-06)

- `protocols/test_exp0001_common.py` (synthetic temporary fixtures): checks only the data wrapper — no direct file reader, symbols come from the authority, out-of-territory rejection before any file access, holdout/registration pass-through, duplicate handling, and that the four callers use only `MONTHS`, `load`, `symbols` of `C`. **No test exercises any of C1–C12.**
- `protocols/results/EXP_0001_smoke_tests_20261205.txt` (**[ARTIFACT]**, text output of 2026-12-05): independent check "500 events, 0 mismatches, max abs diff 0.0", planted-effect and null runs for the statistics. These cover `sign/ret/btc_ret` of 500 events and `primary.py`; they do not independently recompute ATR, tick, gate, residual threshold or event admission.
- `exp0001_independent_check.py` cannot validate C1–C8 because it reads `slot`, `sign`, `ret`, `btc_ret` from the event output.
- Not run in this task: any script reading real data, `registry/test_loader_guard.py`, and the test files (not needed for an evidence-only inventory).

## 7. Live-stream parity (AC-05, item 6)

No streaming, live-feed or incremental-update code exists in the repository (`grep` for websocket/stream-like names over `*.py` returned no file). The three draft documents describe a single function for history and live stream only as a proposal. Live-stream inputs, buffering and warm-up behaviour are **NOT VERIFIED**. Historical determinism of the calculations is supported only by the aggregate-count evidence in section 4.

## 8. Smallest candidate for extraction without changing EXP-0001 semantics (AC-05)

**Candidate: C1+C2** (true range and 14-row simple moving average), a pure function of three float arrays that is repeated verbatim in three scripts and has no protocol parameters (G, W, q, H, COOL) and no dependence on dates or the loader.

**Parity criterion (measurable, synthetic):** for the same `h, l, c` arrays the extracted function and the verbatim inline expression return arrays that are equal with `numpy.array_equal` (bit-identical float64), on fixtures including length 1, length <14, length exactly 14, a series with zero-range bars and volume-0-like flat rows, and random walks of at least 10 000 rows (seeded). The first-13-row deflation of C2 must be preserved, not corrected.
**Real-data parity (not part of this task and not authorised):** a read-only replay of the existing `gate` column (`median(atr)/tick`) against `EXP_0001_gate_by_symbol_day.csv` would need guarded reads of real market data; it must be a separately authorised task.

Not safe to extract now: C7 (protocol-specific: refit schedule, W, tick regime, 0.6·W rule), C8/C9 (protocol logic), C4 and C10 (G-dependent), C11–C12 (statistics/verification). C3 (`derive`) already has a single definition, but its call sites repeat the 30-day/2000-bar/volume>0 selection three times with different day representations; it is a possible later candidate once C1+C2 is shown to be extractable. C5 and C6 are trivial one-liners; their value as separate units is low.

## 9. Recommendation (separate from facts)

Evidence supports a very small, behaviour-preserving step, not a feature layer. Suggested next bounded task, **only if the Owner/ChatGPT wish to proceed**: add one pure function for C1+C2 together with synthetic parity tests that compare it with a verbatim copy of the inline expression, without modifying `exp0001_events.py`, `exp0001_g_selection.py`, `exp0001_power_table.py` or any protocol result. Whether the frozen EXP-0001 scripts are ever re-pointed to the new function is an Owner decision (it touches frozen, registered protocol code) and is not proposed here. Before any further feature work, the open questions of section 5 (trading-period exclusion, grid holes, warm-up) and the artifact-versus-source identity of section 4 should be answered by source/artifact comparison, not assumed.

## 10. Commands and searches actually performed

All read-only, in the repository clone: `git fetch`, fast-forward to the remote head, `git status`, `git rev-parse HEAD`; `cat -n` of the five protocol scripts and `exp0001_common.py`; `grep`/`ls` for callers, duplicate expressions (`np.convolve(tr`, `def derive`, `lstsq`, `np.eye(24)`, weekend expression), consumers of the artifact names, stream-like words, draft-document mentions; reading `EXP_0001_protocol.md` §2–§6, `test_exp0001_common.py` (header and test names), tracked text/CSV artifacts `EXP_0001_smoke_tests_20261205.txt`, `...parquet.runinfo`, `..._power_table_summary_20261205.txt`, `..._G_selection_result.txt`; a stdlib Python (`python3 -I`) comparison of `EXP_0001_power_table_20261205.csv`, `EXP_0001_real_variants.csv` and `EXP_0001_gate_by_symbol_day.csv`; a synthetic numpy check of the ATR expression and of the weekend flag on four calendar dates. No parquet was opened. No result artifact was written.

## 11. Confirmations

- Changed paths: `handoffs/claude_to_chatgpt/V3-FEATURE-001-REPORT.md` only (added).
- No code, test, protocol, data, registry, manifest, result or configuration file was changed; no Lab, runtime, host, systemd, database, external service or Production was accessed; no real market or holdout data was read; no V2 reader or worker was inspected.
- Commit: this report is committed on `development/v3-build` after the work; a report cannot contain its own SHA (see the branch history for the commit named `V3-FEATURE-001: ...`).

## 12. Remaining limitations

- Artifact-to-source identity is NOT VERIFIED; parity evidence is aggregate.
- Behaviour on NaN inputs and on grid holes was not tested.
- ABS-H2 scripts were identified as consumers by search only.
- Draft documents were not used as authority.
