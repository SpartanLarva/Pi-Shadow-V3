# V3-FEATURE-002 — Isolated True Range and ATR14 helper with synthetic parity tests

**Task ID:** V3-FEATURE-002  
**Date issued:** 2026-12-20  
**Issued by:** ChatGPT (within the non-production V3 implementation scope approved by DL-017)  
**Priority:** P1

## Objective

Extract only the duplicated True Range + ATR14 expression into one small pure helper and prove bit-for-bit parity against the existing inline expression on deterministic synthetic fixtures. This is a local code-reuse step only; it does not create or approve a Feature Engine or change any frozen EXP-0001 behavior.

## Context

V3-FEATURE-001 is complete and independently accepted with limitations:
- Report: `handoffs/claude_to_chatgpt/V3-FEATURE-001-REPORT.md`
- Independent review: `reviews/V3-FEATURE-001-INDEPENDENT-REVIEW.md`
- Report source ref: `cd6662b2851959911b77e704fecf9877047b0ade`
- Current branch before this task: `development/v3-build`; verify its exact HEAD before writing.

The same True Range and ATR14 expressions occur in:
- `protocols/exp0001_g_selection.py`
- `protocols/exp0001_events.py`
- `protocols/exp0001_power_table.py`

The existing expression is:
```python
pc = np.concatenate([[c[0]], c[:-1]])
tr = np.maximum(h-l, np.maximum(np.abs(h-pc), np.abs(l-pc)))
atr = np.convolve(tr, np.ones(14)/14, mode='full')[:len(tr)]
```

Important semantics to preserve exactly:
- Previous close for the first row is the first row's own close.
- ATR is a 14-row simple average, not a 14-slot average.
- The first 13 outputs are divided by 14 even though fewer than 14 observations are present. This deflation is existing behavior and MUST NOT be corrected in this task.
- The current row is included in its ATR value.
- Inputs in the existing callers are NumPy float arrays.

## Scope

1. Add one small module `protocols/exp0001_tr_atr.py` containing a pure function that accepts high, low and close arrays and returns both True Range and ATR14 arrays.
2. Keep the arithmetic expression equivalent to the verbatim reference above; do not introduce a different ATR convention, padding, warm-up handling, resampling, slot filling or data cleaning.
3. Add `protocols/test_exp0001_tr_atr.py` with synthetic-only tests comparing both outputs to a local verbatim reference implementation using `numpy.array_equal`.
4. Cover deterministic fixtures:
   - length 1;
   - a length below 14;
   - exactly 14 rows;
   - flat/zero-range rows, including repeated closes;
   - seeded random-walk OHLC arrays with at least 10,000 rows.
5. Test the first-row previous-close behavior and first-13-row deflation explicitly.
6. Report the exact test command, environment/version information available, and actual test output.

## Restrictions

- Do NOT modify `exp0001_g_selection.py`, `exp0001_events.py`, or `exp0001_power_table.py`.
- Do NOT change any callers or route any existing EXP-0001 calculation through the new helper.
- Do NOT change protocol text, parameters, frozen results, trial ledger, data, registry, manifest or configuration.
- Do NOT introduce a Feature Engine, feature registry, framework, class hierarchy, generic feature API or other architecture.
- Do NOT use real market data, holdout data, network, Lab, runtime, host, systemd, database or Production.
- Do not inspect or migrate V2 readers, workers or downstream runtime.
- Preserve the territory invariant; this helper is pure arithmetic and must not load or enumerate symbols or data.
- No performance optimization or alternative numerical formulation; parity is the priority.
- If the branch has advanced or the target files exist unexpectedly, stop and report rather than overwrite.

## Expected deliverables

Add only:
- `protocols/exp0001_tr_atr.py`
- `protocols/test_exp0001_tr_atr.py`
- `handoffs/claude_to_chatgpt/V3-FEATURE-002-REPORT.md`

The report must include the base ref, changed paths, complete implementation summary, exact test command/output, and explicit confirmation that no existing EXP-0001 caller or protocol artifact was changed.

## Acceptance criteria

- AC-01: The helper is a pure function over supplied arrays; it performs no file, network, loader, territory or global-state access.
- AC-02: Both returned arrays are bit-for-bit equal to the verbatim inline reference for every required synthetic fixture (`numpy.array_equal`).
- AC-03: The first row uses its own close as previous close.
- AC-04: The first 13 ATR outputs retain the existing division-by-14 behavior; no warm-up correction is introduced.
- AC-05: All three existing EXP-0001 scripts and all existing protocol/result artifacts remain unchanged.
- AC-06: The new synthetic test file passes; exact command and actual result are recorded.
- AC-07: Only the three expected paths are added; no other path changes.
- AC-08: No real data, Lab, runtime, host or Production is accessed.

## Required verification

Before writing:
1. Verify current branch is `development/v3-build` and record its exact HEAD.
2. Confirm the three target paths do not already exist.
3. Confirm working tree is clean.

After writing:
1. Run only the new synthetic test file; do not run the real-data protocol scripts.
2. Review the complete diff and verify only the three expected files were added.
3. Confirm all existing EXP-0001 scripts and result artifacts are unchanged.
4. Commit on `development/v3-build` only. Do not touch `main`.
