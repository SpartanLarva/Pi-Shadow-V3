# V3-RESEARCH-ARCH-001-R65-R3 — Owner decisions recorded

**Task:** R65-R3 Owner decision package — documentation/contract update only.
**Date:** 2026-12-31
**Branch:** `task/V3-RESEARCH-ARCH-001-R65-R3-owner-decisions`
**Base:** `81961b79855ffd8a5bbd18cda881f0a9438e29c2` (R65-R2-C1).

## Owner disposition

Accepted: O-3, O-4a, O-4b, O-4c, O-4d, O-5, O-6, O-7 and F2/F3 `rss.op_result` mapping.

Not accepted / open: O-8. The Owner explicitly requested discussion; no replay semantics or persistence approach is selected.

## Changes

1. Appended DL-075 to `DECISION_LOG.md`; no earlier decision was edited.
2. Added append-only [R65-R3 successor contract revision 4](../../reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-4.md), preserving revision 3 and earlier history.
3. Contract now specifies O-3 native 23505 propagation without F2 pre-check/catch; O-4 mandatory explicit restore-recovery link and single-successor eligibility; O-5 scope interval matrix; O-6 COMPOSED seam-version equality; O-7 no-such-generation refusal; and the DL-070-style F2/F3 result-field mapping.
4. O-8 remains visibly unresolved. The current-truth replay wording is explicitly provisional and not Owner-accepted; no new persistence mechanism is introduced.
5. Appended the verified documentation state to `CURRENT_STATE.md`.

## Verification and boundaries

- Source contract 3, decision log and current-state snapshot were fetched from the new task branch before editing.
- This is a documentation/contract-only update. No SQL was parsed or executed; no tests, PostgreSQL, Lab, runtime, real/guarded data or Production activity was performed.
- O-2 remains BLOCKED. Contract 4 is a proposed successor pending independent review and is not implementation authorization.
- `NEXT_ACTIONS.md` was not changed; this focused Owner-decision update is isolated to the active R65 task branch. No hook bypass or unrelated link repair was attempted.

## Next action

Independently review CONTRACT-4 for exact fidelity to DL-075, traceability, result mapping and preservation of O-8 as unresolved. Do not start implementation or SQL work.
