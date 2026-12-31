# V3-RESEARCH-ARCH-001-R65-R2-C1 — reconcile F3 textual-change traceability

**Task ID:** V3-RESEARCH-ARCH-001-R65-R2-C1  
**Repository:** SpartanLarva/Pi-Shadow-V3  
**Task branch:** task/V3-RESEARCH-ARCH-001-R65-R2-C1-traceability-wording  
**Execution-start HEAD:** 4f0f7a89a173c3d266b8fad698685037ec8b0727  
**Authority:** R65-R2 independent review finding R65-R2-IR-01; DL-059 and DL-063 remain unchanged.

## Objective

Correct only the documentation audit-trail inconsistency identified in R65-R2 independent review. The R65-R2 successor appropriately changed §12.5 wording to classify the nested F5 barrier refusal as faulted/drain-violating state, but its change record and report also claim F3 text is unchanged.

## Scope

1. In CONTRACT-3's R65-R2 change record, explicitly list §12.5 as an additional textual correction made for DL-059/DL-063 consistency.
2. Replace any blanket statement that F3 text/interaction is unchanged with the precise statement: **F3 behavior/decision tree is unchanged; §12.5 wording was corrected to remove the unsupported barrier-interleaving narrative.**
3. Correct the Channel B report's Changes Made item 5, which currently says “F3 ... text” is unchanged, using the same distinction. Keep the existing Interpretation Notes disclosure of the §12.5 change.
4. Do not change any F2/F3 semantics, signatures, result codes, SQLSTATE mapping, Owner decisions, test matrix expectations, or other clauses. Do not modify DL-059/DL-063.
5. Produce a new Channel B report only if needed by the existing handoff convention; do not overwrite the R65-R2 report. If a follow-up report is created, it must state the exact changed paths and commit.
6. No CURRENT_STATE or NEXT_ACTIONS update is required unless verified project state actually changes beyond this editorial correction.

## Restrictions

- Documentation-only, limited to the R65-R2 change record and Channel B report.
- No SQL, DDL, code, tests, SQL parsing, PostgreSQL, Lab, runtime, data access, configuration, loader, registry/broker, rollout, deployment or Production activity.
- Preserve historical evidence. Do not overwrite or delete prior reports or successor contracts.
- No main/development merge or pull request. Push only this task branch under DL-016.
- Review the complete diff and privacy scan before commit.

## Acceptance criteria

- The change record explicitly includes §12.5 among the R65-R2 wording corrections.
- Both change-record “everything else” wording and report item 5 distinguish unchanged F3 behavior from the corrected §12.5 text.
- The report's existing note about the §12.5 change is consistent with the change record.
- No F3 behavior or any other contract semantics changed.
- Exact changed paths, commit SHA, tests/checks actually run and not run are reported truthfully.

## Required verification

- Compare task branch against execution-start HEAD; report exact ahead/behind counts and changed paths.
- Confirm only the intended documentation wording changed.
- Confirm DL-059/DL-063 and the F3 decision tree are unchanged.
- Review full diff and run an in-scope privacy check if available. No tests/SQL/DB/Lab/runtime.
