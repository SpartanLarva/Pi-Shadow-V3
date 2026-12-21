# V3-FEATURE-004 — Completion report

**Task ID:** V3-FEATURE-004
**Execution status:** COMPLETE
**Date:** 2026-12-21

## Branch and commits

- Task branch `task/V3-FEATURE-004-full-path-synthetic-parity` (the only branch written). Task base `53e63f9bfcfd5bea0061885a1238e953abba37ad`; branch head before my work (verified equal to the remote ref, working tree clean) `8fe5e7bdd62b8ee06962bbf42fd3e3f835b7b3eb`, which adds only the task file and state-document records to the base.
- Source (test) commit: `125be5504a673ea8e682550b2240f74dfdaf5879`. This report is committed separately afterwards (a report cannot contain its own SHA). `development/v3-build` and `main` were not written.

## Changed paths

```
M protocols/test_exp0001_tr_atr_callers.py     (+138 lines; the 11 earlier tests are unchanged and kept)
A handoffs/claude_to_chatgpt/V3-FEATURE-004-REPORT.md   (this report, committed separately)
```
`git diff --name-only 53e63f9..$SRC` lists, besides these, only the three Channel A / state documents added by ChatGPT before I started (`CURRENT_STATE.md`, `NEXT_ACTIONS.md`, the task file). No source implementation, helper, protocol file or artifact changed.

## What was added (tests only)

One long, complete synthetic 5-minute grid generated in memory (seeded, never written anywhere). The three `work()` functions are run on it through the existing technique of replacing the loader wrapper `C.load` with a function returning the synthetic frames (the BTC frame is a separate synthetic series with 120 rows removed so some `btc_ret` are NaN). Each caller is run twice on identical input: once with the shared `tr_atr14` and once with a test-local verbatim copy of the former inline expression (`pc=np.concatenate([[c[0]],c[:-1]])`, `tr=np.maximum(...)`, `atr=np.convolve(tr,np.ones(14)/14,mode='full')[:len(tr)]`). Both runs record how often the helper is called (exactly once, on all 22752 rows).

Comparison: G-selection and power table return lists of tuples, compared with `==`; the event builder returns a DataFrame, compared with `pandas.testing.assert_frame_equal(check_exact=True)` (exact values, dtypes and index; NaN equals NaN).

Tests added (9): fixture structure; one full-path parity test per caller (3); a cross-check that the event builder and power table report the same event count for every (W,q) on the synthetic input; four sensitivity tests (see below). The earlier short-fixture routing tests and the helper's own 16 parity tests are untouched.

## Evidence that the post-gate paths were exercised (from a run of the fixture, shown by a separate evidence snippet; the same facts are asserted in the tests)

- Grid: 22752 rows = 79 days, 2026-01-01 00:00 to 2026-03-20 23:55 UTC, strictly 300000 ms spacing; 248 zero-volume rows; BTC frame 22632 rows. Tick 0.01 (`derive` returns exactly 0.01); gate value 21.7–22.4 (threshold G=10).
- G-selection: 49 symbol-day rows, 2026-01-31 … 2026-03-20, tick {0.01}, all gates ≥10, non-empty. The 2000-bar gate and the per-day loop were executed.
- Event builder: 2944 event rows; per (W,q): W=2016: 375 / 586 / 789 for q 0.05 / 0.10 / 0.20; W=8640: 261 / 397 / 536. So both windows and all three quantiles produced events; event days 20489 … 20532 (2026-01-31 … 2026-03-14); 33 events have NaN `btc_ret`; 6 events on the floor r=1.
- Power table: 18 rows (3 months x 2 W x 3 q). W=2016: eligible symbol-days 132, events 1750, excl_entry_vol0 15, excl_sign0 20, excl_no_exit_row 36, events_on_floor_r1 6, days_insufficient_fit 15; W=8640: 90, 1194, 10, 0, 34, 0, 57 (sums over q). Both W paths and the insufficient-fit branch of W=8640 were reached; every exclusion counter except sign-0 for W=8640 is non-zero.
- Event builder and power table report identical event counts per (W,q) on this input.

## Test commands and actual results (Python 3.13.18, numpy 2.5.3, pytest 9.1.1; repository root; `PYTHONDONTWRITEBYTECODE=1`)

| Command | Result |
|---|---|
| `python3 -m pytest -q -p no:cacheprovider protocols/test_exp0001_tr_atr_callers.py` | 20 passed (about 2.4 s) |
| `python3 -m pytest -q -p no:cacheprovider protocols/test_exp0001_tr_atr.py` | 16 passed (helper parity, unchanged) |
| `python3 -m pytest -q -p no:cacheprovider protocols/test_exp0001_common.py` | 19 passed |

No real-data script was run.

## Sensitivity of the comparison (so the equality is not vacuous)

Run with replacement helpers on the same fixture: ATR scaled by 0.01 (gate fails) changes the output of all three callers; ATR x1.05 changes G-selection (its `gate` column); a warm-up-corrected ATR changes G-selection. Four of these are kept as tests. Limitation shown by the same runs: the event builder and power table use ATR only for the boolean gate `median(atr[past])/tick<G`, so a small ATR change (x1.05, warm-up correction) does not change their outputs on this fixture; value-level ATR parity is established by the helper tests (V3-FEATURE-002), and these caller tests establish that the gate and everything after it run unchanged with the helper.

## Acceptance criteria

| AC | Result |
|---|---|
| 1 all three pass the 2000-bar gate and execute per-day processing | PASS (49 / 2944 / 18-row outputs above) |
| 2 both W exercised in event builder and power table | PASS |
| 3 events ≥1 row; G-selection and power outputs non-empty | PASS (2944; 49; 18) |
| 4 complete output with helper exactly equal to output with the verbatim former expression | PASS (all three callers) |
| 5 helper parity and focused caller tests pass | PASS (16 + 20) |
| 6 no source/protocol/parameter/output/artifact change | PASS (diff touches one test file) |
| 7 only test file(s) and report | PASS |
| 8 no real data, Lab, runtime, host, network, exchange or Production | PASS: confirmed; all data generated in memory, nothing written to result paths |

## Limitations

- Synthetic equality only; no real-data replay and no claim of real-data parity. The synthetic series has a single symbol, a single tick (0.01) and no tick change inside the window, so the `tick_since` re-fit restriction after a tick change is not exercised; there is also no grid hole in the symbol frame (zero-volume bars only), so missing-row exit paths other than the end of the series are not exercised.
- The cross-check between event builder and power table is a synthetic consistency check, not row-level proof for the real artifacts.
- Pushing the task branch is covered by DL-016; whether it is merged into `development/v3-build` is for ChatGPT's review.
