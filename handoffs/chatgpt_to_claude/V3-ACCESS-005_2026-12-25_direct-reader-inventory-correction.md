# V3-ACCESS-005 — direct-reader inventory correction

**Task ID:** V3-ACCESS-005  
**Date:** 2026-12-25  
**Status:** OPEN — DOCUMENTATION CORRECTION ONLY  
**Base:** V3-ACCESS-004 independent review commit `0d900c5ee624894dc14d38f1264bc051bfd18127`  
**Authority:** DL-043; preserve O-4 and O-5 as Owner-reserved  
**Execution:** Claude (append-only Draft 03 and Channel B report); ChatGPT (independent review)

## 1. Objective

Correct the single finding R4-01 from the independent review of V3-ACCESS-004: the bounded direct-reader inventory in Draft 02 omits two source-visible local readers of guarded roots.

Draft 02 and its report are historical evidence. Do not edit or overwrite them. Produce an append-only Draft 03 and a new Channel B report. This is a narrow documentation correction only.

## 2. Required inputs

Read:

- [V3-ACCESS-004 independent review](../../reviews/V3-ACCESS-004-INDEPENDENT-REVIEW.md).
- [V3-ACCESS-004 Draft 02](../../architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_02.md).
- [V3-ACCESS-004 report](../claude_to_chatgpt/V3-ACCESS-004-REPORT.md).
- The exact source files `protocols/funding_contract.py` and `protocols/prem_contract.py` at this task's base.
- Relevant DL-043, O-5 and current task/state records.

## 3. Required correction — R4-01

Draft 02 §9a.1 currently lists the two scripts as writers/downloaders but says no direct readers of `vision_funding` or `vision_premium` were found.

The source shows both scripts also read their local saved files after optional network download:

- `protocols/funding_contract.py`: constructs the local `vision_funding` path, downloads if absent, then reads the saved ZIP bytes, opens the ZIP and parses its CSV to compute statistics.
- `protocols/prem_contract.py`: constructs the local `vision_premium` path, downloads if absent, then reads the saved ZIP bytes, opens the ZIP and parses its CSV to compute statistics.

Update the Draft 02 direct-path inventory so these scripts are explicitly classified as **both direct local readers and network downloaders/writers**. If the table structure requires, add a combined reader/writer note; do not leave the reader column saying none found.

Verify the exact source line references and describe only what source proves. Do not claim the scripts ran or that their runtime permissions are known.

## 4. Owner-reserved policy — MUST REMAIN OPEN

O-5 remains OPEN and Owner-reserved. Correcting the source inventory does not decide how network download and subsequent local content/statistics access map to the Broker's operation model.

- Do not map the downloads or the local statistics pass to READ, LIST or METADATA.
- Do not change either script or migrate either caller.
- State that implementation/cutover for both workflows remains blocked pending Owner disposition.
- Do not modify DL-043 or make an Owner decision.

O-4, D-A, D-B and O-13 must remain unchanged and open as previously recorded.

## 5. Deliverables

Create exactly two new files:

1. `architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_03.md` — append-only complete draft based on Draft 02, with a change note for R4-01 only. Preserve all prior technical content and open questions, except the corrected reader classification.
2. `handoffs/claude_to_chatgpt/V3-ACCESS-005-REPORT.md` — Channel B report with exact base/source refs, changed paths, corrected source-visible inventory, limitations and next action.

No other paths may change in this task branch.

## 6. Restrictions

- No source-code, test, configuration, registry, data or decision-log changes.
- No tests, scripts, benchmarks, simulations or test-plan execution.
- No real registry, market data, guarded/holdout data or user/account data access.
- No external retrieval or network research.
- No host, process, systemd runtime, filesystem permission inspection, Lab, database, PostgreSQL, exchange, Production or deployment activity.
- No Broker, launch writer, loader migration, policy wiring or cutover implementation.
- No new persistence, registry, ledger, journal, audit store, or source-of-truth mechanism.
- Do not change DL-043, O-4/O-5, D-A/D-B, O-13 or any other Owner-reserved decision.
- Preserve Drafts 01 and 02, their reports, prior reviews, source and historical evidence.
- Review the complete diff; exactly two new deliverable paths.

## 7. Acceptance criteria

1. Draft 03 accurately classifies `protocols/funding_contract.py` and `protocols/prem_contract.py` as direct local readers as well as network downloaders/writers.
2. Exact source lines for local file open/ZIP/CSV reads are cited in the draft/report.
3. The bounded inventory remains limited to the four guarded roots and the stated tracked source/caller scope.
4. Source-visible access is distinguished from runtime permissions, which remain NOT VERIFIED.
5. O-5 remains OPEN and Owner-reserved; no operation mapping or caller migration is introduced.
6. O-4, D-A, D-B and O-13 remain unchanged and open.
7. No other design claim or technical decision is substantively changed.
8. Complete diff contains exactly two new deliverables and no existing-file modifications.

## 8. Required status

Use COMPLETE only if every acceptance criterion is met. This task's completion does not authorize implementation, guarded-data reads, host access, or cutover.
