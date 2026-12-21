# V3-FEATURE-004 — Report correction 1

**Task ID:** V3-FEATURE-004
**Execution status:** COMPLETE (unchanged; the corrections below do not affect any test, assertion or result)
**Date:** 2026-12-21
**Supersedes, in the stated points only:** `handoffs/claude_to_chatgpt/V3-FEATURE-004-REPORT.md` (not edited; this is an append-only correction). Source commit remains `125be5504a673ea8e682550b2240f74dfdaf5879`; the report commit it corrects is `852c96c2f6bfa228874ee636bbb14701e70b01aa`.

## Corrections (verified by converting the day numbers with numpy)

1. **Event days.** The report states "event days 20489 … 20532 (2026-01-31 … 2026-03-14)". The day numbers are right, the dates are wrong: 20489 is **2026-02-05** and 20532 is **2026-03-20**. (2026-01-31 is day number 20484, the first day the callers consider.) The first events appear on 2026-02-05 because W=2016 needs at least 0.6·2016 fitted slots since the tick regime started on 2026-01-31.
2. **Exclusion/floor counters.** The report states that "every exclusion counter except sign-0 for W=8640 is non-zero". For W=8640 the counters actually observed are: excl_entry_vol0 10, excl_sign0 0, excl_no_exit_row 34, events_on_floor_r1 **0** (the 6 floor events belong to W=2016). So for W=8640 two counters are zero: sign-0 exclusions and floor-r=1 events. The test asserts these counters only on the sum over both windows (`excl_entry_vol0`, `excl_sign0`, `excl_no_exit_row` and `events_on_floor_r1` each > 0), which is true; it does not assert them per window. Per-window assertions in the tests are: eligible symbol-days > 0, events > 100 and event-days > 0 for both W, and days_insufficient_fit > 0 for W=8640.

Nothing else in the original report is changed. Changed path: this file only (added).
