# V3-RESEARCH-ARCH-001-R60 — F6 `release_conflict_hold` result taxonomy and case matrix

**Status: PROPOSED — NOT OWNER-ACCEPTED; NOT IMPLEMENTATION-AUTHORIZING**

**Scope:** F6 `rss.release_conflict_hold` only. This is an append-only clarification proposal to the DL-058-pinned R50-C1 contract, as governed by the later accepted clarifications and decisions. It does not edit or replace the pinned baseline.

## 1. Purpose and source contract

The existing F6 contract defines:

```sql
rss.release_conflict_hold(
  p_artifact_key rss.digest_bytes,
  p_incident_id uuid,
  p_resolution_reason rss.reason_code,
  p_resolution_disposition text,
  p_authority_ref rss.opaque_ref,
  p_actor_ref rss.opaque_ref
) RETURNS rss.op_result
```

It requires caller `rss_conflict_operator`; locks the slot and incident; requires the slot to be in `CONFLICT_HOLD`, the incident's `CONFLICT_HOLD_ENTERED` event to be the slot's latest event, no earlier `CONFLICT_HOLD_RELEASED` for that incident, non-NULL authority and actor references, and an allow-listed disposition; then appends `CONFLICT_HOLD_RELEASED` and projects the slot to `OPEN` in the same transaction. It does not alter generations; any required generation disposition must already have been made through F8.

The existing schema already constrains `resolution_disposition` to exactly:
- `IDENTITY_DEFECT_CORRECTED_NEW_KEY`
- `NONDETERMINISM_RESOLVED`
- `DOCUMENTED_EXCEPTION`

The slot-event shape CHECK requires a release event to carry non-NULL `resolution_reason_code`, `resolution_disposition`, `authority_ref` and `actor_ref`; the append-only event table and unique `(incident_id, event_kind)` constraint prevent a second release event for the same incident.

The gap is limited but material: the F6 prose does not name its `rss.op_result.result_code` values, state which ordinary refusals return versus which persisted-entity failures raise, or define the precedence among “no active hold”, “incident is not the latest ENTERED incident”, and “this incident was already released”.

## 2. Governing decisions and constraints

1. **DL-063:** staged implementation is allowed only where the Owner-approved contract is sufficiently specified; do not invent missing semantics.
2. **DL-064:** P0 barrier precedence remains first; explicitly classified invalid invocation arguments may raise SQLSTATE `22023`; persisted-data integrity violations may raise class-23 SQLSTATEs; ordinary business refusals return `rss.op_result`; no catch-all conversion.
3. **DL-066:** `22023` is limited to invalidity derivable from invocation arguments alone, without depending on persisted state.
4. The F4 result vocabulary R1–R9 is specific to F4. This proposal does **not** reuse or extend it for F6.
5. The common initial-profile P0 rule is `rss.barrier_open()` at function entry before any row lock. No second barrier check is proposed.
6. Existing global lock order remains slot, then incident. No schema object, role, grant, index, trigger, table, column, persistence mechanism or other writer is added or changed.

## 3. Proposed F6 result taxonomy — Owner decision required

The following names are proposals, not accepted result codes.

| Proposed result_code | Exact meaning | Mutation |
|---|---|---|
| `REJECTED_RESTORE_BARRIER` | P0 barrier is open | None |
| `REJECTED_NO_ACTIVE_CONFLICT_HOLD` | The slot is not currently in `CONFLICT_HOLD`; the supplied incident is otherwise a real incident belonging to the slot | None |
| `REJECTED_INCIDENT_NOT_CURRENT` | A hold is active, but the supplied incident's `CONFLICT_HOLD_ENTERED` event is not the latest slot event; a different incident owns the current hold | None |
| `REJECTED_CONFLICT_HOLD_ALREADY_RELEASED` | The slot's latest event is `CONFLICT_HOLD_RELEASED` for the supplied incident; this is a repeated/stale release request | None |
| `CONFLICT_HOLD_RELEASED` | The supplied incident owns the currently active hold and all release arguments are valid; the release event and slot projection are written | Exactly one release event and slot projection update |

**Result-field proposal:** for P0, return only `result_code`, with all other `rss.op_result` fields NULL. For the four non-P0 F6 results, set `incident_id = p_incident_id`; all other fields, including `detail_code`, are NULL. No free-text detail is returned. The successful result is still returned inside the caller's transaction; F6 does not issue COMMIT or ROLLBACK.

### Why keep the three ordinary refusals distinct?

- “No active hold” tells the caller that there is no release operation to perform on this slot.
- “Incident not current” tells the caller that a different incident is the latest ENTERED event and owns the active hold.
- “Already released” identifies an exact repeated release request for the incident whose RELEASED event is already the latest slot event.

These are business-state outcomes, not malformed arguments and not integrity failures. They write nothing.

## 4. Proposed check order

All checks below run only if all earlier checks passed.

| Step | Check | Outcome |
|---|---|---|
| D-1 | P0: call `rss.barrier_open()` before any lock | Open → `REJECTED_RESTORE_BARRIER`; no lock or write |
| D-2 | Invocation-only validation: required `p_resolution_reason`, `p_resolution_disposition`, `p_authority_ref`, `p_actor_ref` are non-NULL; disposition is one of the three exact accepted values | Unsupported disposition or NULL required value → `RAISE invalid_parameter_value` (22023), no write |
| D-3 | Lock the slot row by `p_artifact_key` | Missing slot → persisted-entity integrity violation, SQLSTATE 23000 |
| D-4 | Lock the incident row by `p_incident_id`, then verify its `artifact_key` equals the locked slot key | Missing incident or incident belonging to another slot → persisted-entity integrity violation, SQLSTATE 23000 |
| D-5 | Read slot state and latest slot event under the slot lock; first verify the projection/history shape | `OPEN` with no slot event is a valid never-held slot; `OPEN` with latest `CONFLICT_HOLD_RELEASED` is valid; `CONFLICT_HOLD` with latest `CONFLICT_HOLD_ENTERED` is valid. Any other state/latest-event combination is an integrity violation (23000), not a business refusal |
| D-6 | Classify a valid `OPEN` slot | Latest `CONFLICT_HOLD_RELEASED` belongs to the supplied incident → `REJECTED_CONFLICT_HOLD_ALREADY_RELEASED`; no event or latest release belongs to another incident → `REJECTED_NO_ACTIVE_CONFLICT_HOLD` |
| D-7 | For a valid `CONFLICT_HOLD` slot, compare the latest `CONFLICT_HOLD_ENTERED` incident with `p_incident_id` | Different incident → `REJECTED_INCIDENT_NOT_CURRENT`; same incident → proceed |
| D-8 | Append one `CONFLICT_HOLD_RELEASED` event with the supplied resolution fields and the next `event_seq`; update slot projection to `OPEN` in the same transaction | `CONFLICT_HOLD_RELEASED` |

The slot lock serializes F5/F6 operations for that artifact key. The incident lock follows the slot lock. No lock is held across external work. A failed check writes nothing.

**Reason field boundary:** the existing contract requires a non-NULL `rss.reason_code` for the resolution reason but does not define a finer semantic allow-list. This proposal does not invent one. The domain's own PostgreSQL input/domain checks remain in force. The three-value disposition list is the only explicit semantic allow-list already present in the contract.

**Authorization boundary:** `rss_conflict_operator` remains the only role granted EXECUTE on F6. This is enforced by the existing function ACL; no new role or grant is proposed. The function remains SECURITY DEFINER, owned by `rss_owner`, with the existing pinned search path and writer context.

## 5. Case matrix

| # | Persisted state / invocation | Proposed outcome | Writes |
|---|---|---|---|
| 1 | Restore barrier open; any other arguments/state | `REJECTED_RESTORE_BARRIER` | None |
| 2 | Required resolution argument NULL or disposition outside the three-value list; barrier closed | SQLSTATE 22023 | None |
| 3 | Slot key does not identify a persisted slot | SQLSTATE 23000 | None |
| 4 | Incident ID does not identify a persisted incident | SQLSTATE 23000 | None |
| 5 | Incident exists but belongs to another slot | SQLSTATE 23000 | None |
| 6 | Slot is OPEN; latest event is RELEASED for the supplied incident | `REJECTED_CONFLICT_HOLD_ALREADY_RELEASED` | None |
| 7 | Slot is OPEN; latest event is a RELEASED event for another incident | `REJECTED_NO_ACTIVE_CONFLICT_HOLD` | None |
| 8 | Slot is OPEN; latest event is ENTERED (projection/history contradiction) | SQLSTATE 23000 | None |
| 9 | Slot is OPEN; there is no slot event (never held) | `REJECTED_NO_ACTIVE_CONFLICT_HOLD` | None |
| 10 | Slot is in CONFLICT_HOLD; latest ENTERED event belongs to another incident | `REJECTED_INCIDENT_NOT_CURRENT` | None |
| 11 | Slot is in CONFLICT_HOLD; latest event is not ENTERED (projection/history contradiction) | SQLSTATE 23000 | None |
| 11 | Slot is in CONFLICT_HOLD; supplied incident is the latest ENTERED event; all arguments valid | `CONFLICT_HOLD_RELEASED` | One RELEASED event; slot → OPEN |
| 12 | Concurrent release requests for the same slot/incident; first transaction commits | First serialized valid call succeeds; the later call observes the committed release and returns the already-released outcome | At most one RELEASED event |
| 12a | Concurrent release requests; first transaction rolls back | Its event/projection writes disappear; the waiting call may then perform the release and succeed | At most one committed RELEASED event |
| 13 | F5 opens a newer incident before a stale F6 request obtains the slot lock | `REJECTED_INCIDENT_NOT_CURRENT` for the old incident | None |
| 14 | F6 wins the slot lock before a later F5 call | F6 releases the current hold; later F5 may open a new hold in its own serialized transaction | One release, then a separate new hold if F5 arguments are valid |

## 6. Important non-effects

- F6 does not modify, finalize, invalidate, quarantine, supersede or delete any generation.
- F6 does not decide whether a generation should be disposed. Any such F8 action is separate and must already have occurred where required by the accepted contract.
- F6 does not rewrite or mutate the incident row.
- F6 does not release a hold for a non-current incident.
- F6 does not make `DOCUMENTED_EXCEPTION` an automatic approval or production exception; it is only a recorded disposition token under the existing contract.
- F6 does not create an alternate approval path. Human Approval and `approve.py` remain the sole Production gate.
- No SQL implementation, tests, PostgreSQL parsing/execution, database/Lab access, deployment or Production action is included in this proposal.

## 7. Owner decisions requested

Please accept or revise the following as one bounded F6 clarification:

1. The five proposed result codes in §3, including the distinction between no active hold, a different current incident, and an already-released incident.
2. The result-field population rule in §3.
3. The check order and SQLSTATE classifications in §4.
4. The case matrix in §5, including concurrency outcomes.

If any result name or distinction is not accepted, the contract must be corrected before F6 implementation. No result code in this proposal is normative until the Owner explicitly accepts it and it is recorded as a decision.

## 8. Provenance and scope

This proposal is based on the R50-C1 F4/F5/F6/F8 contract blob `1f02e3888dd561fd379340296e2847f59d50dd1d`, the state-synchronized R59-C2 branch, and Owner-accepted DL-063, DL-064 and DL-066. It is intentionally limited to the F6 function signature and existing schema shape described above.

The Owner's approval to prepare this clarification authorizes preparation and review of this proposal only. It is not approval of the proposed semantics, F6 SQL implementation, Lab execution or any Production activity.
