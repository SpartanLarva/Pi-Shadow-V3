# V3-RESEARCH-ARCH-001-R65-R1 — Owner decisions and F2/F5 atomicity correction

**Priority:** P0  
**Branch:** `task/V3-RESEARCH-ARCH-001-R65-R1-owner-decisions-and-atomicity-correction`  
**Base HEAD:** `1aa79cf7602cd0718e37fdb68481caf758951033`  
**Authority:** DL-016, DL-063–DL-072, R18/R20, R64, R65 and the R65 independent review.  
**Task type:** documentation/contract correction only.

## 1. Owner decisions received

On 2026-12-31 the Owner explicitly confirmed both recommendations:

- **O-1 = Option B.** For a candidate generation, compare its content digest against every other persisted generation of the same `artifact_key`, regardless of generation state. If any digest differs, enter the F5 conflict-hold path. Select the deterministic reference generation by the smallest `artifact_generation_id` as proposed. If historical generations contain multiple distinct digest groups, do not suppress the conflict. Do not restrict the comparison to FINALIZED or recovery-target generations.
- **O-2 = Option C, subject to the strict evidence condition.** The already-authorized trusted publication adapter/caller must validate the format contract ID/version against the actual artifact-kind contract before invoking F2; F2 records that validated assertion. This decision does not authorize a new schema allow-list, registry, persistence mechanism or trust boundary. The condition is substantive: identify the existing trusted adapter/caller and the actual authoritative kind-contract source from repository evidence. If no such existing trusted path/source can be verified, keep format validation blocked and explicitly report the missing evidence. Do not downgrade to an unvalidated caller assertion and do not invent a new registry.

These are Owner decisions and must be recorded append-only as **DL-073** in `DECISION_LOG.md`. Preserve DL-072 and all earlier entries unchanged. The decision must explicitly state that O-2's condition is not evidence that an adapter currently exists and that no implementation/DDL/DB/Lab/real-data/Production authorization is granted.

## 2. Blocking correction R65-IR-01

Correct R65 successor contract §§3.2, 13.2 and case F2-D-03. Current wording raises SQLSTATE 23000 when nested F5 returns `REJECTED_RESTORE_BARRIER`. That is incorrect under DL-064–DL-066: a concurrent restore-barrier refusal is state-dependent, not a persisted-data integrity violation, and must preserve P0 public result semantics.

The corrected contract must define an atomic rollback boundary for the complete F2 write + nested F5 operation:
- If nested F5 returns `REJECTED_RESTORE_BARRIER`, all writes made by the F2/F5 sub-operation are rolled back; no DRAFT generation or parent rows may commit.
- F2 returns `REJECTED_RESTORE_BARRIER` through the public result contract.
- Do not raise or relabel this condition as SQLSTATE 23000 or 22023.
- Do not use a generic exception conversion or catch-all handler.
- A narrowly scoped PL/pgSQL exception sub-block with a private sentinel and exact handler is one possible specification technique, not an implementation mandate. If the contract specifies a different mechanism, support it with precise PostgreSQL transaction/subtransaction semantics. Keep unrelated errors unchanged and propagating according to their existing taxonomy.
- Explain the exact rollback scope and why no F2 writes survive the barrier result. Mark any implementation-specific detail not established by source as NOT VERIFIED rather than asserting it.

## 3. Contract successor updates

Create an append-only R65 successor contract (do not overwrite the original R65 file) that:
1. incorporates DL-073 O-1 and conditional O-2 precisely;
2. corrects R65-IR-01 in every affected section/case;
3. retains O-3–O-8 and F2/F3 result-field mapping as unresolved Owner-pending items, unless a direct existing accepted decision conclusively settles an item; do not silently adopt the review recommendations as decisions;
4. makes clear that O-2 format validation remains blocked unless the existing trusted adapter/caller and authoritative kind-contract source are positively identified;
5. preserves all DL-072 signatures and semantics and all existing safety/authorization boundaries;
6. does not treat R43 as accepted DDL or implementation authority.

Do not change F2/F3 signatures, result-code sets or unrelated clauses except where strictly necessary to repair the identified contradiction. Keep traceability to exact R64/DL-072 and R65 sections.

## 4. State and governance records

- Append DL-073 to `DECISION_LOG.md` with the exact two Owner decisions above.
- Update the R65 status in `NEXT_ACTIONS.md`: O-1/O-2 are decided; R65-IR-01 correction is being completed; O-3–O-8 and result-field mapping remain pending; no implementation-ready acceptance yet.
- Append a concise factual update to `CURRENT_STATE.md` referencing the task, branch, Owner decision and remaining gates.
- Do not mark the R65 contract accepted or implementation-ready until the corrected successor has been independently reviewed.
- Preserve all existing state and decision entries; no broad state cleanup.

## 5. Scope restrictions

Documentation and contract correction only. No SQL, DDL, code, tests, SQL parsing, PostgreSQL, Lab, runtime, real-data, loader/configuration/registry/broker changes, deployment or Production activity. Do not create a new persistence mechanism, registry, schema field or architecture layer. Do not modify the original R65 contract or review. No main/development merge.

## 6. Required Channel B report

Report:
- start HEAD and final commit;
- exact changed paths and diff summary;
- DL-073 exact entry and evidence of append-only preservation;
- successor contract sections changed and how R65-IR-01 now preserves P0 result + atomic no-write behavior;
- exact repository evidence (paths/lines) for the O-2 trusted adapter and kind-contract source, or explicit statement that this condition remains unverified/blocked;
- remaining O-3–O-8 and result mapping decisions;
- checks actually run (no claims of tests/runtime/SQL validation);
- remaining risks and next concrete action.

**Acceptance criteria:** independent reviewer can trace both Owner decisions, verify DL-073 and state synchronization, and find no remaining path that maps the nested F5 restore-barrier result to class-23 or commits F2 writes while returning the barrier refusal.
