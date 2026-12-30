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

The following F6-specific names are proposals, not accepted result codes. The recommendation is deliberately minimal: a single business-refusal code covers the three overlapping stale-state descriptions in the current prose (“no active hold”, “incident is not the latest ENTERED incident”, and “incident was already released”). Those conditions all mean that this invocation does not own the currently releasable hold; separate codes would duplicate one business outcome and make precedence depend on which description is checked first.

| Proposed result_code | Exact meaning | Mutation |
|---|---|---|
| `REJECTED_RESTORE_BARRIER` | P0 barrier is open | None |
| `REJECTED_CONFLICT_HOLD_NOT_ACTIVE` | The slot/incident pair does not identify the currently active hold eligible for release. This includes a slot with no active hold, a different incident owning the current hold, and a previously released incident. | None |
| `CONFLICT_HOLD_RELEASED` | The supplied incident owns the currently active hold and all release arguments are valid; the release event and slot projection are written | Exactly one release event and slot projection update |

**Result-field proposal:** for P0, return only `result_code`, with all other `rss.op_result` fields NULL. For the two non-P0 F6 results, set `incident_id = p_incident_id`; all other fields, including `detail_code`, are NULL. No free-text detail is returned. The successful result is still returned inside the caller's transaction; F6 does not issue COMMIT or ROLLBACK.

**Why one refusal code:** “already released” and “not latest” are not independent business outcomes for F6. They are both instances of “the supplied incident does not own the current releasable hold”. The case matrix retains the factual distinctions for diagnosis without requiring distinct public result codes or a fragile check precedence between overlapping predicates.

## 4. Proposed check order

All checks below run only if all earlier checks passed.

| Step | Check | Outcome |
|---|---|---|
| D-1 | P0: call `rss.barrier_open()` before any lock | Open → `REJECTED_RESTORE_BARRIER`; no lock or write |
| D-2 | Invocation-only validation: required `p_resolution_reason`, `p_resolution_disposition`, `p_authority_ref`, `p_actor_ref` are non-NULL; disposition is one of the three exact accepted values | Unsupported disposition or NULL required value → `RAISE invalid_parameter_value` (22023), no write |
| D-3 | Lock the slot row by `p_artifact_key` | Missing slot → persisted-entity integrity violation, SQLSTATE 23000 |
| D-4 | Lock the incident row by `p_incident_id`, verify its `artifact_key` equals the locked slot key, and verify that its `CONFLICT_HOLD_ENTERED` event exists | Missing incident, foreign-slot incident, or incident row without its required ENTERED event → persisted-entity integrity violation, SQLSTATE 23000 |
| D-5 | Read slot state and latest slot event under the slot lock; first verify the projection/history shape | Given the existing incident and its verified ENTERED event, `OPEN` must have a latest `CONFLICT_HOLD_RELEASED`; `CONFLICT_HOLD` must have a latest `CONFLICT_HOLD_ENTERED`. Any other state/latest-event combination is an integrity violation (23000), not a business refusal |
| D-6 | Determine whether the supplied incident owns the currently active hold: slot must be `CONFLICT_HOLD`; its latest event must be `CONFLICT_HOLD_ENTERED` for `p_incident_id`; and that incident must have no `CONFLICT_HOLD_RELEASED` event | If the slot is currently held by a different incident, or the slot is OPEN → `REJECTED_CONFLICT_HOLD_NOT_ACTIVE`. If the supplied incident is both the latest ENTERED incident and has an earlier RELEASED event, raise integrity violation (23000) because the event history contradicts itself. All predicates true → proceed |
| D-7 | Append one `CONFLICT_HOLD_RELEASED` event with the supplied resolution fields and the next `event_seq`; update slot projection to `OPEN` in the same transaction | `CONFLICT_HOLD_RELEASED` |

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
| 6 | Slot is OPEN; supplied incident has already been released | `REJECTED_CONFLICT_HOLD_NOT_ACTIVE` | None |
| 7 | Slot is OPEN; no active hold exists for the supplied incident | `REJECTED_CONFLICT_HOLD_NOT_ACTIVE` | None |
| 8 | Slot is in CONFLICT_HOLD; latest ENTERED event belongs to a different incident | `REJECTED_CONFLICT_HOLD_NOT_ACTIVE` | None |
| 9 | Slot is in CONFLICT_HOLD; latest ENTERED event belongs to supplied incident; that incident has an earlier RELEASED event (history contradiction) | SQLSTATE 23000 | None |
| 10 | Slot projection contradicts the latest slot event (OPEN with latest ENTERED/absent event, or CONFLICT_HOLD with latest RELEASED/absent event) | SQLSTATE 23000 | None |
| 11 | Slot is in CONFLICT_HOLD; latest ENTERED event belongs to supplied incident; no RELEASED event exists for that incident; all arguments valid | `CONFLICT_HOLD_RELEASED` | One RELEASED event; slot → OPEN |
| 12 | Concurrent release requests for the same slot/incident; first transaction commits | First serialized valid call succeeds; later call returns `REJECTED_CONFLICT_HOLD_NOT_ACTIVE` | At most one committed RELEASED event |
| 12a | Concurrent release requests; first transaction rolls back | Its event/projection writes disappear; waiting call may then perform the release and succeed | At most one committed RELEASED event |
| 13 | F5 opens a newer incident before a stale F6 request obtains the slot lock | Stale request returns `REJECTED_CONFLICT_HOLD_NOT_ACTIVE` | None |
| 14 | F6 obtains the slot lock first and commits; a later F5 call then executes | F6 releases the current hold; later F5 may open a new hold in its own serialized transaction | One release, then a separate new hold if F5 arguments are valid |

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

1. The three proposed F6 result codes in §3, including the recommendation to use one business-refusal code for all valid stale/no-active/already-released cases rather than separate overlapping codes.
2. The result-field population rule in §3.
3. The check order and SQLSTATE classifications in §4.
4. The case matrix in §5, including concurrency outcomes.

If any result name or distinction is not accepted, the contract must be corrected before F6 implementation. No result code in this proposal is normative until the Owner explicitly accepts it and it is recorded as a decision.

## 8. Provenance and scope

This proposal is based on the R50-C1 F4/F5/F6/F8 contract blob `1f02e3888dd561fd379340296e2847f59d50dd1d`, the state-synchronized R59-C2 branch, and Owner-accepted DL-063, DL-064 and DL-066. It is intentionally limited to the F6 function signature and existing schema shape described above.

The Owner's approval to prepare this clarification authorizes preparation and review of this proposal only. It is not approval of the proposed semantics, F6 SQL implementation, Lab execution or any Production activity.
