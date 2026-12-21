# V3-FEATURE-004 — Independent review

**Review date:** 2026-12-21  
**Reviewed branch:** `task/V3-FEATURE-004-full-path-synthetic-parity`  
**Task base:** `53e63f9bfcfd5bea0061885a1238e953abba37ad`  
**Pre-implementation task-branch head:** `8fe5e7bdd62b8ee06962bbf42fd3e3f835b7b3eb`  
**Source/test commit:** `125be5504a673ea8e682550b2240f74dfdaf5879`  
**Channel B report commit:** `852c96c2f6bfa228874ee636bbb14701e70b01aa`  
**Append-only report correction commit:** `b5707b1d4ea9018a9d4ef0dea2e56bdec5455232`  
**Verdict:** **ACCEPTED — PASS WITH LIMITATIONS**

## Recovery receipt

- Repository/ref: `SpartanLarva/Pi-Shadow-V3`, task branch `task/V3-FEATURE-004-full-path-synthetic-parity`, current reviewed head `b5707b1d4ea9018a9d4ef0dea2e56bdec5455232`.
- Active task: V3-FEATURE-004, full-path synthetic parity for the three EXP-0001 callers.
- Next action: record acceptance, close NEXT_ACTIONS item #34, and retain the explicit synthetic-only limitations.
- Material blocker: none for the bounded test-only task. Real-data parity, tick-regime changes and symbol-grid missing-row paths remain outside the evidence.

## Evidence inspected

- Channel A task and its exact scope/acceptance criteria.
- Complete Channel B report and append-only correction.
- Complete source/test commit diff and GitHub compare metadata.
- Complete updated `protocols/test_exp0001_tr_atr_callers.py`.
- Shared helper `protocols/exp0001_tr_atr.py`.
- Existing three caller implementations as previously reviewed; the source commit diff contains no caller or helper changes.
- Branch comparisons from task base, pre-implementation head, source commit, report commit and correction commit.
- Current `development/v3-build` and `main` refs.

Test commands/results are Claude-reported and inspected in the report; they were **not independently rerun** in this review environment.

## Findings

### F-01 — Test-only scope and commit lineage: PASS

The source commit `125be5504a673ea8e682550b2240f74dfdaf5879` is exactly one commit after the verified pre-implementation task-branch head `8fe5e7bdd62b8ee06962bbf42fd3e3f835b7b3eb`. GitHub compare reports exactly one changed path: `protocols/test_exp0001_tr_atr_callers.py`, with 138 additions and no deletions.

The helper, three caller scripts, protocol parameters, results, registry and historical artifacts are not changed by the implementation commit. The report and its correction are separate, additive commits and do not rewrite the original report.

### F-02 — Full-path synthetic fixture: PASS

The test fixture is deterministic (fixed NumPy seeds) and generated in memory. It contains 22,752 rows on a complete 5-minute symbol grid spanning 79 days, with zero-volume bars retained in the grid. A separate BTC fixture removes 120 rows to create forward-return lookup misses.

The tests assert:
- exact grid length and 300,000 ms spacing;
- the BTC fixture is shorter by the intended 120 rows;
- tick derivation returns 0.01;
- the helper and verbatim reference produce equal ATR values on the fixture;
- the synthetic gate level is above the configured G=10 threshold;
- each caller invokes its supplied helper/reference exactly once over all 22,752 input rows.

The G-selection output is required to contain at least 40 symbol-day rows and to span the first and last eligible dates. The event builder is required to return non-empty rows for both W values and all three q values. The power table is required to return rows for both W values, with events and eligible days in each, and to enter the W=8640 insufficient-fit branch.

### F-03 — Complete caller output parity: PASS

Each of the three callers is run twice against copies of the same deterministic synthetic input:
1. with the shared `tr_atr14` helper;
2. with a test-local copy of the former inline True Range + ATR14 expressions.

G-selection and power-table tuple-list outputs are compared using exact list equality. The event-builder DataFrames are compared with `assert_frame_equal(check_exact=True)`, including values, dtypes and index, with normal NaN equality.

The tests also cross-check event counts by (W,q) between the event builder and power table on this synthetic fixture. Four sensitivity cases demonstrate that a severe ATR scaling which closes the gate changes each caller's output, and a 5% scaling changes the G-selection gate-value output.

Important limitation is accurately stated: event builder and power table consume ATR only in a boolean gate. A small ATR change such as x1.05 does not necessarily change their output on this fixture. Value-level ATR parity is supplied by the unchanged V3-FEATURE-002 helper tests, not by these two downstream outputs.

### F-04 — Report correction: PASS

The original report incorrectly converted event day numbers 20489–20532 to dates. The append-only correction correctly identifies them as 2026-02-05 through 2026-03-20; 2026-01-31 is day number 20484.

The correction also accurately clarifies that for W=8640 both sign-zero exclusions and floor-r=1 events are zero. The tests assert the corresponding counters over the combined windows, not separately per window. No test result or source behavior is changed by the correction.

### F-05 — Test results: PASS WITH LIMITATIONS

Claude reports:
- `protocols/test_exp0001_tr_atr_callers.py`: 20 passed;
- `protocols/test_exp0001_tr_atr.py`: 16 passed;
- `protocols/test_exp0001_common.py`: 19 passed.

The commands and environment are stated in the Channel B report. The test code was inspected, but the commands were not independently rerun in this review. The reported results are therefore accepted as implementer evidence, not independent execution evidence.

### F-06 — Residual synthetic coverage limitations: NOT VERIFIED

The fixture uses one symbol and one constant tick value (0.01). It does not exercise a tick change or the resulting `tick_since` re-fit restriction. The symbol's 5-minute grid has no missing rows; only zero-volume rows and the terminal edge exercise exclusions, while missing-row exit paths within the symbol grid are not covered. The separate BTC series has 120 missing rows, creating NaN BTC-return cases, but this is not equivalent to symbol-grid missing-row coverage.

No real-data replay, row-level historical artifact comparison, multi-symbol behavior or real-time/live-feed parity is established. These were not acceptance requirements for this bounded task and remain explicitly unverified.

## Acceptance criteria

| Criterion | Independent result |
|---|---|
| All three callers pass the 2,000-bar gate and execute per-day processing | PASS — non-empty outputs and both windows are asserted; detailed counts are Claude-reported |
| Event builder and power table exercise W=2016 and W=8640 | PASS |
| Event builder, G-selection and power-table outputs are non-empty | PASS |
| Complete output equals the former inline calculation for all three callers | PASS by inspected exact-comparison assertions; test execution is Claude-reported |
| Existing helper parity and focused caller tests pass | PASS WITH LIMITATIONS — reported 16 + 20 tests; not independently rerun |
| No source implementation, protocol, parameter, output contract or artifact changes | PASS by complete source commit diff |
| Only focused test file(s) and Channel B report are changed by the implementation | PASS; correction is a separate additive report file |
| No real data, Lab, runtime, host, network, exchange or Production access | Consistent with the task and Claude's report; not independently observable from repository source review |

## Repository state

- Task branch is six commits ahead of task base, zero behind; changed paths are the three ChatGPT task/state records, the focused test file, the Channel B report and its append-only correction.
- Source commit changes only `protocols/test_exp0001_tr_atr_callers.py`.
- Report commit adds only `handoffs/claude_to_chatgpt/V3-FEATURE-004-REPORT.md`.
- Correction commit adds only `handoffs/claude_to_chatgpt/V3-FEATURE-004-REPORT-2.md`.
- At review, `development/v3-build` remains identical to `53e63f9bfcfd5bea0061885a1238e953abba37ad`; `main` remains identical to `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`. Neither branch was changed by this task.

## Conclusion

V3-FEATURE-004 meets its bounded acceptance criteria and is **ACCEPTED — PASS WITH LIMITATIONS**. It closes the specific V3-FEATURE-003 gap by asserting post-gate execution, both configured windows and exact full-output parity against the former inline calculation on a deterministic synthetic fixture.

Do not claim real-data parity, tick-regime-change coverage, symbol-grid missing-row coverage or independently reproduced test results. No merge to `development/v3-build` or publication to `main` is authorized by this review. The next implementation task is not designated; identify it only from a concrete V3 dependency, without reopening Owner-reserved access-control decisions or deferred collector migration.
