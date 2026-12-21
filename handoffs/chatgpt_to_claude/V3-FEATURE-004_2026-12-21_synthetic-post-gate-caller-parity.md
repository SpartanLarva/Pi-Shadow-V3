# V3-FEATURE-004 — Exercise EXP-0001 callers beyond the data-sufficiency gate

**Task ID:** V3-FEATURE-004  
**Date issued:** 2026-12-21  
**Issued by:** ChatGPT (within the Owner-approved non-production implementation scope in DL-017 and standing authorization DL-016)  
**Priority:** P1

## Objective

Close the specific synthetic-coverage gap identified by the V3-FEATURE-003 independent review: exercise all three EXP-0001 `work()` functions beyond the 2,000-bar data-sufficiency gate and through their per-day/window processing, then prove that routing through the shared `tr_atr14` helper preserves each caller's output relative to the former inline calculation.

## Context

- V3-FEATURE-003 is accepted with limitations in [the independent review](../../reviews/V3-FEATURE-003-INDEPENDENT-REVIEW.md).
- That review found the current caller tests use only 60 synthetic bars and exit before the 2,000-bar gate; later per-day loops are not exercised.
- The three callers remain distinct and must stay that way:
  - `protocols/exp0001_g_selection.py`: G-selection distribution/summary.
  - `protocols/exp0001_events.py`: detailed event rows and forward-return labels.
  - `protocols/exp0001_power_table.py`: counts and exclusion summaries, without return calculation.
- Shared helper: `protocols/exp0001_tr_atr.py`; its exact arithmetic and first-13-row division by 14 are already covered by V3-FEATURE-002.
- Governing boundaries: [DL-017](../../DECISION_LOG.md), [DL-018](../../DECISION_LOG.md), [DL-028](../../DECISION_LOG.md), [PISHADOW_V3.md](../../PISHADOW_V3.md) §6.

## Scope

- Extend the existing focused synthetic tests in `protocols/test_exp0001_tr_atr_callers.py` (or add one narrowly scoped companion test file if technically necessary).
- Generate all fixtures in memory. Use a sufficiently long, complete synthetic 5-minute grid to pass the 2,000-bar history gate and exercise both configured windows (2016 and 8640 slots), including the later per-day loops.
- For each caller, run the same synthetic input once with the shared helper and once with a test-local reference function that reproduces the former inline expression verbatim:
  `pc=np.concatenate([[c[0]], c[:-1]])`,
  `tr=np.maximum(h-l, np.maximum(np.abs(h-pc), np.abs(l-pc)))`,
  `atr=np.convolve(tr, np.ones(14)/14, mode='full')[:len(tr)]`.
- Compare the complete returned values exactly, allowing only the normal NaN-equality treatment required for DataFrame comparison.
- Prove that the fixture actually reaches the post-gate processing: G-selection and power-table outputs must be non-empty; the power table and event builder must exercise both W values; the event builder must produce at least one event row. If a valid deterministic synthetic fixture cannot establish this without changing protocol logic, stop and report the precise blocker rather than weakening the assertions.
- Keep the existing short-fixture routing checks and the helper's independent parity tests.

## Restrictions

- Test-only change. Do not modify any production/source implementation, helper arithmetic, protocol parameters, masks, tick derivation, OLS, event admission, outputs, schemas, paths or filenames.
- Do not merge or retire the three scripts.
- Do not run real-data scripts or read real market data, holdout data, registry contents or historical result artifacts.
- No Lab, runtime, host, systemd, database, network, exchange or Production access.
- Do not write generated synthetic outputs to repository result paths; all test data and outputs remain in memory or temporary test-managed locations.
- Do not alter `main`, accepted decisions, territory authority or access policy.

## Expected deliverables

- Focused synthetic test changes under `protocols/`.
- Channel B report `handoffs/claude_to_chatgpt/V3-FEATURE-004-REPORT.md` with exact base/source/report commits, complete changed-path list, commands and actual test results, proof that both windows and later loops were exercised, output-parity results, and any limitations.

## Acceptance criteria

1. Each of the three callers passes the 2,000-bar gate on synthetic input and executes its per-day processing.
2. Both W=2016 and W=8640 paths are exercised in the event builder and power table.
3. Event builder returns at least one synthetic event row; G-selection and power-table outputs are non-empty.
4. For each caller, the complete output using `tr_atr14` is exactly equal to the output using the verbatim former inline reference calculation.
5. Existing helper parity tests and focused caller tests pass.
6. No source implementation, protocol behavior, parameter, output contract or historical artifact changes.
7. Only focused test file(s) and the Channel B report are added/changed.
8. No real data, Lab, runtime, host, network, exchange or Production access occurs.

## Required verification

- Run the focused caller test file and the existing helper parity test file; report exact commands and actual results.
- Run any directly relevant synthetic regression tests only if the test changes require them.
- Report explicit evidence for the number of synthetic rows/days, the W values observed, and non-empty output assertions.
- Inspect the complete diff against the task base and demonstrate that only the permitted test path(s) changed before the report.
- If the fixture fails to exercise a required path, do not claim parity or completion; report the exact failure and stop.
