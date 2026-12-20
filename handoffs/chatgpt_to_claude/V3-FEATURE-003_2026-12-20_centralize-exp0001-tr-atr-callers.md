# V3-FEATURE-003 — Centralize EXP-0001 True Range + ATR14 callers

**Task ID:** V3-FEATURE-003
**Date issued:** 2026-12-20
**Issued by:** ChatGPT (on behalf of the Owner under DL-028)
**Priority:** P1

## Objective
Route the three existing EXP-0001 scripts through the already implemented and independently accepted `protocols/exp0001_tr_atr.py` helper, so the True Range + ATR14 arithmetic has one maintained implementation. Preserve the three scripts as separate entry points and preserve every existing protocol calculation and output contract.

## Context
- Owner-approved direction: [DL-028](../../DECISION_LOG.md) centralizes the shared calculation; it does not authorize merging the three distinct workflows.
- Existing helper and parity tests: `protocols/exp0001_tr_atr.py`, `protocols/test_exp0001_tr_atr.py`; V3-FEATURE-002 was independently accepted in [review](../../reviews/V3-FEATURE-002-INDEPENDENT-REVIEW.md).
- Callers: `protocols/exp0001_g_selection.py`, `protocols/exp0001_events.py`, `protocols/exp0001_power_table.py`.
- Their roles are distinct:
  - G-selection produces the per-symbol/day gate table and the registered G-selection summary; it does not build events or returns.
  - Event builder produces detailed event rows and forward-return labels.
  - Power table independently produces counts and exclusion summaries and deliberately does not calculate/read returns.
- The three scripts repeat only the TR/ATR14 arithmetic; the rest of their algorithms and output artifacts are not interchangeable. The aggregate parity evidence in V3-FEATURE-001 is not row-level event-set identity proof.
- Current verified development branch base: `bdede38b335c3a095a9be8b58b9d644c6d77c482`.

## Scope
- Modify only the three caller scripts to import and call the existing `tr_atr14(h, l, c)` helper.
- Remove their inline duplicate True Range / ATR14 expressions.
- Keep the helper's exact arithmetic and return contract unchanged.
- Add or extend focused synthetic/static tests only as needed to verify that all three callers use the shared helper and no duplicate TR/ATR implementation remains.
- Preserve the existing `atr` values and all gate calculations, temporal masks, tick logic, OLS logic, event admission, counts, output schemas, paths and filenames.

## Restrictions
- Do not merge the three scripts or change their separate command-line/entry-point roles.
- Do not refactor unrelated duplicated logic (tick derivation, OLS, event admission, time masks, etc.).
- Do not alter the helper's arithmetic, warm-up, row window or first-row semantics. In particular, preserve first-13-row division by 14.
- Do not change protocol definitions, registered parameters, G/H/COOL/W/QS, data access, territory authority, loader behavior, results, historical artifacts or registry.
- No real market data, holdout data, Lab, runtime, host, systemd, database, network, exchange or Production access.
- No real-data replay or claims of real-data parity. Do not modify `main`.

## Expected deliverables
- Updated three caller scripts.
- Focused tests proving each caller imports and invokes the shared helper and does not retain an inline TR/ATR14 copy.
- Channel B report `handoffs/claude_to_chatgpt/V3-FEATURE-003-REPORT.md` with exact base/source/report commits, complete changed-path list, test commands/results, diff summary, and limitations.

## Acceptance criteria
1. All three scripts import and call the same `tr_atr14` helper.
2. No caller retains the duplicated inline TR/ATR14 arithmetic.
3. The helper implementation and its existing 16 parity tests remain unchanged and pass.
4. Existing gate computation remains `median(atr[past]) / tick`; no mask, date, slot, tick, protocol parameter or ordering changes.
5. The three scripts remain separate and continue to write their distinct existing artifacts with unchanged schemas and names.
6. No event-building, power-table or G-selection logic outside the shared calculation changes.
7. Only the three caller scripts, narrowly scoped tests if needed, and the Channel B report are changed.
8. No real data, Lab, runtime, host, network, exchange or Production is accessed.

## Required verification
- Run the existing helper parity test file and all focused tests added/changed for caller routing.
- Run relevant existing synthetic protocol/territory regression tests only if the changed imports or test setup make them relevant; report exact commands and actual results.
- Inspect and report the complete diff against the stated base.
- Demonstrate by source-level check that all three callers use the helper and none retains the inline formula.
- Do not run real-data scripts.
