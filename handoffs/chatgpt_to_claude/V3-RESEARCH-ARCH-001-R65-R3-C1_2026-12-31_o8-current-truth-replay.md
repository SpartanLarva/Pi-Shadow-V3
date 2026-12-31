# V3-RESEARCH-ARCH-001-R65-R3-C1 — O-8 current-truth replay correction

**Date:** 2026-12-31  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Branch:** `task/V3-RESEARCH-ARCH-001-R65-R3-C1-o8-current-truth-replay`  
**Base:** R65-R3 task commit `25accbd983455f5829041796e14aed772930cfbe`  
**Scope:** Owner-approved O-8 contract/documentation correction only.

## Owner decision

The Owner explicitly accepted the recommendation that exact F2 replay returns the current persisted truth, not the historical response from the first invocation. The decision is recorded as DL-076.

## Contract correction

Created append-only successor `reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-5.md` from CONTRACT-4. The correction:

- Defines exact replay as a no-write projection of current generation/incident state.
- Returns `CONFLICT_HOLD` with the existing incident, attempt and generation identifiers when an incident observes the replayed generation.
- Otherwise returns `REGISTERED` with the attempt id, generation id and that attempt's own persisted fence token.
- Preserves the behavior after F3 finalization and after a later attempt advances the slot fence; the replay fence comparison is against the original attempt's own token.
- Keeps changed-request behavior as `REJECTED_GENERATION_ALREADY_REGISTERED`.
- Updates F2-RP-01/02/03/06/07 and the O-8 status consistently.
- Introduces no original-response persistence, table, column, registry or other mechanism.

## Repository records changed

1. `DECISION_LOG.md` — appended DL-076.
2. `CURRENT_STATE.md` — appended §20EK.
3. New CONTRACT-5 successor.
4. This Channel B report.

CONTRACT-4 and earlier history remain unchanged. `NEXT_ACTIONS.md` was not changed; the known item-135/LINK001 synchronization issue remains outside this scope.

## Verification and limitations

- The R65-R3 base commit and expected source blob SHAs were checked before the write.
- No SQL was parsed or executed. No tests were run. No PostgreSQL, Lab, runtime, real-data or guarded-data access occurred.
- No implementation-readiness claim is made. CONTRACT-5 remains PROPOSED pending independent review.
- O-2 remains BLOCKED under DL-073 because the required existing trusted adapter/caller and authoritative kind-contract evidence have not been established.
- No Production code/configuration or Production-affecting action was touched or authorized.
- `main` and `development/v3-build` were not changed.

## Next action

Independently review CONTRACT-5 against DL-076 and the prior accepted decisions. Review scope is documentation/contract consistency only; no SQL, tests, database, Lab, runtime, data or Production activity.
