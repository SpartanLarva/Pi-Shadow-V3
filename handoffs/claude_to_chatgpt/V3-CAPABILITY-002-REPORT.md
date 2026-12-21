# V3-CAPABILITY-002 — EXP-0002/H1 v1.1 evidence-chain reconciliation (report)

| Field | Value |
|---|---|
| Task ID | V3-CAPABILITY-002 |
| Execution status | COMPLETE (read-only; no code, test, collector, protocol script or real-data job was run; arithmetic was recomputed with a throw-away interpreter session over values copied from tracked files) |
| Branch | `task/V3-CAPABILITY-002-exp0002-evidence-reconciliation` |
| Source ref inspected | `1a30afb42492b73903478d6e3bc27190e9ffb636` (task branch head; task base is the accepted V3-FEATURE-004 line, not `53e63f9`). The only change relative to the base line is the Channel A task file. |
| Changed path | `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-REPORT.md` (the only change) |
| Commit SHA | Not contained here (a report cannot contain its own commit SHA); it is given in the Owner message and by `git log -1 -- handoffs/claude_to_chatgpt/V3-CAPABILITY-002-REPORT.md`. |
| Remote refs at start | `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad`; `main` `33539df3df07e23677f595a26a7f7ab9a1d2b0b7` (neither touched) |

## 1. Method and bounded scope

Files read in full: `protocols/exp0002_events.py`, `exp0002_power_table.py`, `exp0002_primary.py`, `exp0002_a1_run.py`, `exp0002_a3_run.py` (a diff against a1 was used to isolate differences), `exp0002_a1_report.py`, `exp0002_a3_report.py` (diffed against each other), `exp0002_independent_check.py`; and every tracked `protocols/results/EXP_0002_*` file (17). Spec files `protocols/EXP_0002_H1_*.md` exist but were **not** read and are not used as evidence.

Commands used:
- `git ls-files protocols/results | grep -i EXP_0002` and `git ls-files protocols | grep -i exp0002` (tracked-set enumeration)
- `git ls-files | grep -iE "\.(parquet|npz|npy)$"` (result: no output — no tracked parquet/npz/npy file anywhere in the repository)
- `git ls-files | grep -iE "a2_(run|report)|exp0002.*a2"` and a `grep` for `a2_accum` / `_a2_` in `*.py` (result: no a2 source script)
- `git log --format=… -- <files>` (history of the tracked EXP-0002 results)
- `diff` between a1/a3 run and a1/a3 report scripts
- A short interpreter session for arithmetic only (sums, ratios, Holm, Beta quantiles) on values copied from tracked CSV/TXT. No repository script was imported or run.

Not accessed: Lab, databases, network, untracked or binary data, the private registry.

## 2. Producer → artifact → consumer table (EXP-0002/H1 v1.1)

Legend: **Tracked** = present in `git ls-files` at the ref; **NOT TRACKED** = source defines it, no copy in Git; **consumer = exec** a script reads it; **manual** = only a person reads it.

| # | Producer (path : lines) | Artifact (source-defined path) | Status in Git | Consumers (path : lines) |
|---|---|---|---|---|
| E1 | `exp0002_events.py` `__main__` (70–80), `work()` (24–69) | `EXP_0002_H1_events_discovery.parquet` (line 77) | NOT TRACKED | exec: `exp0002_power_table.py` line 7; `exp0002_primary.py` line 23 (`EV`, line 5); `exp0002_independent_check.py` line 5; `exp0002_a1_report.py` / `exp0002_a3_report.py` line 40 (secondary metric) |
| E2 | `exp0002_events.py` lines 78 | `EXP_0002_H1_eligibility_discovery.parquet` | NOT TRACKED | exec: `exp0002_power_table.py` line 7 (only consumer found) |
| E3 | `exp0002_events.py` lines 79–80 | `EXP_0002_H1_events_discovery.runinfo` | Tracked | manual only (no script reads `.runinfo`; grep over tracked `*.py`) |
| P1 | `exp0002_power_table.py` lines 18–22 | `EXP_0002_H1_power_table_v1_1.csv` | Tracked | manual only (no script reads it) |
| P2 | `exp0002_power_table.py` lines 9–17, 23–24 | `EXP_0002_H1_power_table_summary_v1_1.txt` | Tracked | manual only |
| R1 | `exp0002_primary.py` `__main__` (21–26), modes real/plant/null | `EXP_0002_H1_<mode>_variants.csv` (line 22 default prefix) | NOT TRACKED (no `*_real_*`, `*_plant_*`, `*_null_*` file) | manual / not determinable |
| A1r | `exp0002_a1_run.py` `__main__` (109–116) | `EXP_0002_H1_a1_accum.npz`; `EXP_0002_H1_a1_run.runinfo` | npz NOT TRACKED; runinfo Tracked | exec: `exp0002_a1_report.py` line 7 (npz); runinfo manual only |
| A1p | `exp0002_a1_report.py` calib (19–30) | `EXP_0002_H1_a1_calibration.csv` | Tracked | manual |
| A1t | same script (stdout) | `EXP_0002_H1_a1_calibration.txt`, `…_FAILED_spec.txt` | Tracked (both; identical text) | manual |
| A1x | `exp0002_a1_report.py` real mode (31–42) | `EXP_0002_H1_a1_primary_variants.csv`, `…_secondary_unstratified.csv` | NOT TRACKED (also no a1 primary txt) | manual |
| A2 | no tracked source | `EXP_0002_H1_a2_calibration.txt`, `…_FAILED_spec.txt` | Tracked results; **producer source NOT FOUND** | manual |
| A3r | `exp0002_a3_run.py` `__main__` | `EXP_0002_H1_a3_accum.npz`; `EXP_0002_H1_a3_run.runinfo`; `EXP_0002_H1_a3_run.log` | npz NOT TRACKED; runinfo and log Tracked | exec: `exp0002_a3_report.py` line 7 (npz); runinfo/log manual |
| A3c | `exp0002_a3_report.py` calib (19–30) | `EXP_0002_H1_a3_calibration.csv` / `.txt` | Tracked | manual |
| A3p | `exp0002_a3_report.py` real mode (31–42) | `EXP_0002_H1_a3_primary_variants.csv`, `…_a3_primary.txt`, `…_a3_secondary_unstratified.csv` | Tracked (3) | manual |
| I1 | `exp0002_independent_check.py` (27, `print` only) | stdout only; no file written by the script | no output file | manual: the summary line is typed into `EXP_0002_H1_code_checks_20261206.txt` (Tracked) — script→file link is by hand, NOT PROVEN mechanically |

Data-side inputs to E1, A1r, A3r and the power-table BTC step: `loader.load` (e.g. `exp0002_events.py` lines 22, 27) and `data_contract/vision_symbol_month_contract_v1_1_20261206.csv` (line 20). Note `exp0002_power_table.py` imports `exp0002_events as E` (line 5) and calls `E.btc()` (line 8): it **re-reads raw BTC data through the loader**, so it is not a pure parquet consumer. `exp0002_a1_run.py` / `exp0002_a3_run.py` do **not** read the events parquet; they recompute the signals from the loader with their own code path (this is why E1 and A1r/A3r counts can be compared, §5). `exp0002_primary.py` is also imported as `P1` (`holm`, `boot`, `run`, `B`) by both report scripts and by `abs_h2_report.py`.

Tracked EXP-0002 results total: 17 files (`git ls-files -- 'protocols/results/EXP_0002*' | wc -l` = 17); first tracked in commit `a063418` (2026-12-19), with sanitized copies later in `3c38709`. No tracked file records when a given tracked result was produced relative to the others except the timestamps inside `.runinfo`.

## 3. Row-count identity (recomputed)

Source of rows: `EXP_0002_H1_events_discovery.runinfo`: `rows 1376039 symbols 655`, written at `exp0002_events.py` line 79 as `len(df)` and `len(fam)`.

Power-table CSV `events` column (six groups `kind,q_B,H`):

| kind | q_B | H | events |
|---|---|---|---|
| event | 0.95 | 3 | 144728 |
| event | 0.95 | 12 | 144728 |
| event | 0.99 | 3 | 50698 |
| event | 0.99 | 12 | 50698 |
| placebo | 0.0 | 3 | 492620 |
| placebo | 0.0 | 12 | 492567 |

Arithmetic: events subtotal 144728+144728+50698+50698 = 390852; placebo subtotal 492620+492567 = 985187; total 390852 + 985187 = **1376039** = runinfo `rows`. Identity holds exactly.

What it shows (and does not):
- Shows: the power-table groupby covered every row counted in `len(df)` at event-builder time (no NaN key dropped by `groupby`), and a parquet with the same row count was read by the power table as was counted by the builder. This is a consistency of two tracked text outputs.
- Does **not** show: that the parquet bytes are the same, that the parquet was produced by this version of `exp0002_events.py` (the events `.runinfo` has no script hash, no git HEAD and no input hash), that the data version was the intended one, or end-to-end reproducibility. Any parquet whose keys are only the six `(kind,q_B,H)` combinations and whose length is 1376039 would satisfy it; because `groupby` partitions rows by construction, the identity is close to a structural property of the script and is weak evidence of artifact identity.
- Row semantics (source): each row is one emitted `(symbol, kind, q, H)` observation (`exp0002_events.py` lines 56–68). The same signal slot can appear in several rows: an event slot above the 0.99 threshold also exceeds the 0.95 threshold (line 58) and is emitted for both H values, so up to four event rows per slot; a placebo slot can appear for H=3 and H=12 (two rows). Cooldown `COOL=12` is applied per key `(kind,q,H)` independently (line 63). The row count is therefore not a count of unique slots, and the group counts must not be summed as if they were disjoint signals. Event and placebo rows are mutually exclusive per slot by construction (`abs(rb)>=QB[q]` vs `abs(rb)<med`, lines 58–59, thresholds from the same window).
- Different H, same q have equal counts for event keys (144728, 50698) and differ by 53 for placebo (492620 vs 492567). The source explains the possibility (the exit-slot purge `x>=END-S0`, line 65, differs by H) but the 53 cannot be attributed from tracked evidence: NOT VERIFIED.
- `symbols 655` in the runinfo is `len(fam)` = distinct `family_v1` symbols in the contract CSV (line 71), not symbols that produced rows. See §4.

## 4. Power-table summary vs CSV — comparisons that are valid and ones that are not

Recomputed from tracked text:
- Symbol-days: 105560 considered, 70283 eligible (summary line 1). 105560 / 182 days = **580 symbols**. 182 is the number of days 2026-01-31 … 2026-07-31 inclusive (`D0..D1`, lines 11; also recomputed by date arithmetic = 182; the summary's own "of 182 days" agrees). Consistent with one eligibility row per symbol per day from `work()` lines 34–46 (a symbol with no data or no `trading_start` returns `None` and has no rows, lines 28, 31).
- Symbols: runinfo 655 (family) − 580 (symbols with eligibility rows) = 75 symbols that returned `None`; 580 − 543 = 37 symbols with rows but never eligible. The summary's "symbols with ≥1 eligible day 543" equals `symbols_used 543` in both `EXP_0002_H1_a1_run.runinfo` and `EXP_0002_H1_a3_run.runinfo` (those scripts `return None` when no day passes the eligibility test, lines 28–51). Three tracked outputs agree on 543. The 75 and 37 breakdown is derived arithmetic; the reasons per symbol cannot be checked without the contract CSV and data (NOT VERIFIED).
- CSV `symbols` (535 / 533) are symbols with ≥1 emitted row, a subset of the 543 eligible symbols. A comparison of 535/533 with 543 is only an inclusion check (535 ≤ 543); the missing 8/10 symbols cannot be explained from tracked evidence. It is not a discrepancy.
- Event days: CSV `event_days` 173 (q=0.95) and 132 (q=0.99) equal the summary's "unique days with ≥1 event" 173 and 132 for BTC. Definitions differ (summary: BTC slots above the BTC window quantile, with no coin condition; CSV: days with ≥1 emitted row after the coin-gap, activity, cooldown and purge filters). Equality is compatible with the definitions but is not implied by them; it is a corroboration, not an identity. Placebo `event_days` 182 = all days, as expected.
- Not comparable (different denominators): CSV `events` (emitted rows) vs summary "independent BTC event slots" 2684 / 597.
- `variants kept by rule (>=40 unique BTC-event days)`: 173 ≥ 40 and 132 ≥ 40 → both True, as printed.

## 5. Cross-evidence from the a1/a2/a3 outputs (tracked text only)

- The tracked calibration texts for a1, a2 and a3 each print `real: [144728 144728 50698 50698 492620 492567]` (`NEV[0]` from the accumulator, printed at `exp0002_a3_report.py` line 30). These six values equal the power-table `events` column exactly. The a3 path recomputes signals from the loader with separately written code (§2), so this is an agreement of two code paths on all six counts, on the same data source. It does not prove the underlying files are identical and the accumulators are not tracked.
- `EXP_0002_H1_a3_primary.txt` and `…_variants.csv`: `events` 144728/144728/50698/50698 and `days` 173/173/132/132 match the power table `events` and `event_days`. The secondary table: `events`, `placebo_events` (492620/492567) and `days_D` (173/132) match the same.
- Null/real event-count ratios in `EXP_0002_H1_a3_calibration.txt` recomputed from its printed means: 141840/144728 = 0.9800, 141819/144728 = 0.9799, 49713/50698 = 0.9806, 49704/50698 = 0.9804, 481836/492620 = 0.9781, 481724/492567 = 0.9780 → printed `[0.98 0.98 0.981 0.98 0.978 0.978]`. Agrees.
- `FPR_upper95` in the a3 calibration CSV recomputed as `Beta.ppf(0.95, k+1, 200-k)` (formula at `exp0002_a3_report.py` line 25) for k = 11, 8, 11, 10: 0.089396, 0.071014, 0.089396, 0.083335 — match the tracked values to all printed digits. `FPR` = k/200 matches.
- `p_cal` in the a3 primary: 0.0845771, 0.0746269, 0.0597015, 0.0597015 = 17/201, 15/201, 12/201, 12/201 (formula `(1+count)/201`, line 36). Holm over these gives 48/201 = 0.238806 for all four: matches `p_cal_holm`. Holm over `p_nominal` (0.30397, 0.16568, 0.12919, 0.15448) gives 0.516748 for all four: matches `p_nominal_holm`. `p_nominal` values are exact multiples of 1/10001 (3040, 1657, 1292, 1545 over 10001), consistent with B=10000 (line 37 sets `P1.B=10000`). Secondary `p_holm` (0.269373, 0.269373, 0.181982, 0.269373) recomputed from the secondary `p` values (1512, 1149, 455, 898 over 10001) matches.
- These checks show the tracked a3 numbers are internally consistent with the stated formulas. They do not reproduce `D_mean_bps`, the CI or the bootstrap values, since the accumulators and the events parquet are not tracked.

## 6. Inventory of expected EXP-0002 outputs

Method: `git ls-files` enumeration (§1); a binary is "NOT TRACKED" if no path of that name exists in the index (no `.gitignore` rule is needed to explain it — the ignore file lists only secrets and environment patterns; the repository contains no parquet/npz/npy at all).

- **Tracked (17):** a1 ×4 (calibration csv, calibration txt, calibration FAILED_spec txt, run.runinfo); a2 ×2 (calibration txt, calibration FAILED_spec txt); a3 ×7 (calibration csv, calibration txt, primary txt, primary_variants csv, run.log, run.runinfo, secondary_unstratified csv); code_checks_20261206 txt; events_discovery.runinfo; power_table_summary_v1_1 txt; power_table_v1_1 csv. 4+2+7+4 = 17, equal to the `wc -l` count.
- **NOT TRACKED but defined by source:** events parquet, eligibility parquet, `a1_accum.npz`, `a3_accum.npz`, `EXP_0002_H1_<mode>_variants.csv` (real/plant/null), `a1_primary_variants.csv`, `a1_secondary_unstratified.csv`.
- **Tracked, producer source NOT FOUND:** the two a2 calibration files (no a2 script exists in the tracked tree; method: file listing and grep above).
- **Independent check:** no output file; only the typed summary in the code-checks text.

## 7. Defects and evidence gaps

Source-level facts (verified from source):
1. `exp0002_a3_run.py` and `exp0002_a3_report.py` docstrings still say "amendment a1" / "a1 report" (copy of the a1 files); the a1 and a3 report scripts differ only in the four lines that name the a1/a3 accumulator and output files (`diff` result: lines 7, 27, 39, 41). Cosmetic.
2. `exp0002_events.py` runinfo carries no script hash, git HEAD, input hash or data version; a1/a3 runinfo carry a script hash only (lines 114–115). No runinfo carries an input artifact hash.
3. No consumer verifies the identity of the artifact it reads: `exp0002_primary.py` line 5/23, `exp0002_power_table.py` line 7, `exp0002_independent_check.py` line 5, report scripts line 7/40 all read fixed paths.
4. `exp0002_power_table.py` imports the builder module and re-reads BTC through the loader; a reader of the table cannot assume it depends only on the parquet files.
5. `exp0002_independent_check.py` recomputes, for a seeded sample of 500 rows (`sample(500, random_state=11)`, about 0.036% of 1376039 rows, drawn over events and placebo alike), the coin and BTC forward returns, signal-candle returns, gap, the sign and the activity conditions (`volume>0`, `count>=5`), and beta for the first 40 sampled rows. It reads data through the same loader and uses the same log-return formula. It does **not** recompute thresholds (`QB`, `Qg`, `med`), eligibility, kind/q membership, day assignment, cooldown, the purge, or any count. Its verdict is a printed line only.
6. `EXP_0002_H1_code_checks_20261206.txt` lists "500 events 0 mismatches (max abs diff 0.0)" plus plant/null results of `exp0002_primary.py` modes; none of the files those modes would write is tracked, and no tracked file ties the text to a script version.
7. Both a1 and a2 calibration results are marked FAILED_spec by file name; a2 has no tracked source. The a1/a2 failures and the a3 specification are narrative history; this report does not interpret them.

Unverified hypotheses (not claimed as defects):
- The 53-row difference between H=3 and H=12 placebo counts is due to the purge at the end of the window (source allows it; not verifiable here).
- The 8/10 symbols in the 543 eligible set that have no emitted rows may all be symbols with no qualifying signal slots (not verifiable).

## 8. Smallest justified next action

The evidence supports **no implementation task** on EXP-0002 itself: the tracked arithmetic that can be checked is consistent, and the remaining gap (binary artifacts and the events→primary chain are not verifiable from Git) is already the one identified in V3-CAPABILITY-001. The smallest justified next action is an Owner/ChatGPT decision of whether the binary EXP-0002 artifacts (events/eligibility parquet, a1/a3 accumulators) can be made available for an evidence-only hash-and-count reconciliation (e.g. recorded sha256 and row counts placed in a report), without changing any protocol. Without those artifacts no further reconciliation of numerical results is possible from the repository. If the artifacts will stay outside Git, the alternative is to record that EXP-0002 results are NOT VERIFIED beyond the internal consistency in §3–§5.

## 9. Limitations

- No script, test or workflow was executed; nothing about the Parquet/NPZ contents is known.
- Protocol spec files and amendments were not read; the contract CSV and the loader data were not accessed.
- Arithmetic in §3–§5 uses only values printed in tracked files; the formulas for FPR bound and Holm were taken from source and reimplemented in a throw-away session (equivalent, not the repository code executed).
- Line numbers refer to the inspected ref.
- Nothing here changes EXP-0002 parameters, results or semantics, and none of the four Owner-reserved access-control decisions is touched.
