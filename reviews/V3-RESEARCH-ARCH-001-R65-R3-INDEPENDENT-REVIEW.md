# R65-R3 independent review — F2/F3 successor contract revision 4

**Review branch:** `review/V3-RESEARCH-ARCH-001-R65-R3-independent-review`
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R65-R3-owner-decisions`
**Reviewed task HEAD:** `25accbd983455f5829041796e14aed772930cfbe`
**Execution-start HEAD:** `81961b79855ffd8a5bbd18cda881f0a9438e29c2`
**Verdict:** **PASS WITH LIMITATIONS — DOCUMENTATION CONTRACT CORRECTION ACCEPTED FOR THIS REVIEW SCOPE**
**Scope:** independent documentation, Owner-decision traceability and Git change-set review only. No SQL parsing/execution, tests, PostgreSQL, Lab, runtime or data access.

## 1. Recovery receipt

- Repository: `SpartanLarva/Pi-Shadow-V3`
- Active task: independent review of R65-R3 CONTRACT-4.
- Next concrete action: Owner discussion of O-8 exact-replay response semantics; do not begin F2/F3 implementation or SQL work.
- Material limitations: O-2 remains BLOCKED under DL-073; O-8 remains NOT DECIDED; no implementation or runtime verification is authorized by this review.

## 2. Change-set and provenance verification

GitHub compare from R65-R2-C1 base `81961b79855ffd8a5bbd18cda881f0a9438e29c2` to reviewed task HEAD `25accbd983455f5829041796e14aed772930cfbe` confirms **10 commits ahead, 0 behind**, with exactly four changed paths:

- `DECISION_LOG.md`: modified, +2 / -0 lines; one append-only DL-075 row.
- `CURRENT_STATE.md`: modified, +11 / -0 lines; section 20EJ appended.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R65-R3-OWNER-DECISIONS-REPORT.md`: added, 31 lines.
- `reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-4.md`: added, 650 lines.

The prior CONTRACT-3 file is unchanged; CONTRACT-4 is a new append-only successor. No main or development branch update, merge, or Production approval is present in this task change set. The ten commits are the sequential documentation writes required by the available GitHub file-update path; the final compare confirms the complete change set remains confined to the four paths above.

## 3. Owner-decision fidelity

The explicit Owner disposition is faithfully recorded:

- **O-3:** the payload-owner unique-index violation propagates as native 23505; F2 neither pre-checks nor catches it. No business result code is invented.
- **O-4a:** when an unrecovered restore-origin quarantine exists for the slot, the recovery link is mandatory.
- **O-4b:** the caller explicitly supplies the target; no automatic choice by recency or identifier order.
- **O-4c:** at most one successor may reference a target.
- **O-4d:** only restore-origin `FINALIZED → QUARANTINED` targets with a non-NULL restore operation are eligible.
- **O-5:** the exact scope-interval matrix is present: FULL permits NULL and unbounded but not empty; INCREMENTAL_SEGMENT, COMPOSED and PARTIAL forbid NULL, empty and unbounded. The invalid argument-only shape is classified as named 22023 under DL-066.
- **O-6:** COMPOSED requires equality between seam-policy version and the kind's incremental contract version. The contract's mapping of a mismatch to existing `REJECTED_COMPLETENESS` is explicitly identified as a derived classification, not an additional Owner decision.
- **O-7:** NULL/unknown F3 generation id returns `REJECTED_NO_SUCH_ATTEMPT` as an ordinary refusal.
- **F2/F3 result mapping:** ordinary refusals return `result_code` only with all other fields NULL; success/conflict fields follow the result tables; `detail_code` remains NULL.

DL-075 contains one entry and does not edit or supersede earlier decisions. The contract and CURRENT_STATE preserve O-8 as unresolved rather than converting the proposed current-truth replay into an accepted rule.

## 4. O-8 boundary review

The O-8 correction is internally consistent:

- The provisional current-truth response is explicitly labelled as draft-only, not an accepted replay contract.
- F2 result-table rows distinguish no-write exact repeat from the still-undecided response code/fields.
- Case rows F2-RP-01/02/03/06/07 no longer assert a replay response while O-8 is open.
- A non-identical request for an attempt that already has a generation remains `REJECTED_GENERATION_ALREADY_REGISTERED` under DL-072; it is correctly distinguished from the unresolved exact-repeat response.
- No new result code, idempotency column/table, or persistence mechanism is introduced.

No O-8 alternative is selected by this review.

## 5. Contract consistency findings

The summary, §2 mapping, §3.3 argument-only validation, §7 scope/seam rules, §9 recovery lineage, §10 replay section, §15 cases and §16 Owner status are consistent with DL-075 and the user's accepted choices. O-2 remains blocked, and no trusted adapter, authoritative format-contract source, registry, schema object or trust boundary is invented.

The O-4 target and single-successor checks are specified within the existing F2 flow and do not propose new persistence. The O-5 22023 classification follows the existing DL-066 boundary for invalidity determined from invocation arguments alone. The O-6 equality check is state-dependent; the contract makes its existing-code classification explicit as a derived mapping rather than attributing it to the Owner.

No blocking or non-blocking documentation defect was identified in the reviewed scope.

## 6. Verification limits

This review independently inspected the task compare, the four changed paths, DL-075, the CONTRACT-4 decision clauses and the O-8 replay case table. It did not execute SQL or tests and did not access PostgreSQL, Lab, runtime or data.

Accordingly, this review does not verify:
- PL/pgSQL implementation behavior or transaction semantics;
- lock behavior, concurrency or deferred-trigger effects;
- real F2/F3 callers, adapters or payload publication;
- O-2 format validation (still BLOCKED);
- O-8 replay response behavior (still NOT DECIDED);
- any production readiness or deployment property.

## 7. Verdict and next action

**PASS WITH LIMITATIONS** for the R65-R3 documentation/contract correction. The accepted Owner decisions are recorded accurately, the O-8 non-decision is preserved, and the change set is limited to the intended governance/state/contract/report files.

This is not implementation-ready acceptance. No SQL/DDL, implementation, test, database, Lab, runtime, real-data, merge or Production authorization is granted.

**Next:** discuss O-8 with the Owner. The decision must distinguish the observable result of an exact F2 repeat after the persisted state has changed since the first response, and must separately address whether literal first-answer fidelity would require a new persistence mechanism. O-2 remains blocked until its existing strict evidence condition is met.
