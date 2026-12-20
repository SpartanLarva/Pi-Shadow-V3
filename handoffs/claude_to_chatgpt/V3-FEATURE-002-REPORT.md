# V3-FEATURE-002 — Completion report

**Task ID:** V3-FEATURE-002
**Execution status:** COMPLETE
**Date:** 2026-12-20

## Base and commit

Branch `development/v3-build`. Base ref (verified: current branch, remote head equal to local head, working tree clean, the three target paths absent): `f85855e33426610dfb38ad6751296db8cd1f8166`. Source commit: `e7a09218dc5b6f928b6eed53ccf8f2b22c6e5e24` (adds the helper and its tests). This report is committed separately afterwards; a report cannot contain its own SHA. `main` not touched.

## Changed paths (all added; nothing existing modified)

```
A protocols/exp0001_tr_atr.py
A protocols/test_exp0001_tr_atr.py
A handoffs/claude_to_chatgpt/V3-FEATURE-002-REPORT.md   (this report, committed separately)
```

## Implementation

`protocols/exp0001_tr_atr.py` defines one function, `tr_atr14(h, l, c)`, returning `(tr, atr)`. The three lines are the verbatim reference expression:
```python
pc = np.concatenate([[c[0]], c[:-1]])
tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
atr = np.convolve(tr, np.ones(14) / 14, mode='full')[:len(tr)]
```
The only import is `numpy`; there is no file, loader, territory, network or global-state access, no class, registry or generic API. Preserved exactly: first-row previous close is its own close; ATR is a 14-**row** simple average including the current row; the first 13 outputs are divided by 14 (the deflation is not corrected). No caller is routed through the helper.

`protocols/test_exp0001_tr_atr.py` compares both outputs with a local verbatim copy of the reference using `numpy.array_equal` (plus dtype and shape equality) on 11 deterministic fixtures: length 1, 5, 13, 14, 15; flat zero-range rows; repeated closes with non-zero range; flat then moving; first close outside the high-low range (synthetic, deliberately inconsistent OHLC, needed to separate `pc[0]=c[0]` from other choices); seeded random walks of 10000 and 25000 rows. Further tests: required sizes are covered; first-row previous close; first-13-row deflation (`atr[i]==sum(tr[:i+1])/14` for i<13, `atr[13]`=mean of the first 14, `atr[30]`=mean of rows 17–30, constant-TR case `2*k/14`); inputs are not modified; a static AST check that the module imports only numpy, calls no `open/exec/eval`, has no `global`/`nonlocal` and defines only `tr_atr14`.

## Test command and actual output

Environment: Python 3.13.18, numpy 2.5.3, pytest 9.1.1, Linux. Run from the repository root:
```
PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -v -p no:cacheprovider protocols/test_exp0001_tr_atr.py
```
Result: `16 passed in 0.16s` (11 parity cases, 5 semantic/purity tests). Only this file was run.

Sensitivity check (temporary edits of the helper, restored afterwards, final file verified by re-running the 16 tests): replacing `c[0]` by `h[0]` in the first previous close made 2 tests fail (it was undetected before the outside-range fixture was added, so that fixture was added); changing the slice `[:len(tr)]` to start at 13 made 9 fail; replacing the convolution by a warm-up-corrected rolling mean made 10 fail.

## Acceptance criteria

| AC | Result |
|---|---|
| AC-01 pure function | PASS (single numpy-only function; AST test) |
| AC-02 bit-for-bit parity | PASS (`numpy.array_equal` on both outputs, 11 fixtures) |
| AC-03 first row own close | PASS |
| AC-04 first 13 deflation kept | PASS |
| AC-05 existing scripts/artifacts unchanged | PASS: `git diff HEAD` over `exp0001_events.py`, `exp0001_g_selection.py`, `exp0001_power_table.py` is empty; no other existing path is in the commit |
| AC-06 tests pass, command recorded | PASS |
| AC-07 only three paths added | PASS (two in the source commit, the report in the next) |
| AC-08 no real data, Lab, runtime, host, Production | PASS: confirmed |

## Limitations

- Parity is against a verbatim copy of the inline expression on synthetic arrays only. Parity on real data (for example against the `gate` column of the existing gate CSV) was not measured and was out of scope; it needs a separately authorised read of real data.
- Behaviour on NaN or inf inputs and on unequal-length arrays was not tested and not changed (no validation is added by design).
- The three EXP-0001 scripts still carry their inline copies; whether to re-point them to the helper is an Owner decision and was not done.
