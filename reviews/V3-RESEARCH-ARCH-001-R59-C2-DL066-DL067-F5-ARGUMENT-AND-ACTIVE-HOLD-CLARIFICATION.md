# V3-RESEARCH-ARCH-001-R59-C2 — DL-066 / DL-067 F5 contract clarification

**Status: OWNER-ACCEPTED CONTRACT CLARIFICATION — 2026-12-30.**

This append-only clarification records and applies Owner decisions DL-066 and DL-067. It supplements the DL-058-pinned baseline and the R59-C1 DL-064 clarification. It does not edit or replace either prior artifact. The executable F5 source change, if any, is assigned separately in Channel A task R59-C2.

## 1. Governing sources

| Source | Identity / scope |
|---|---|
| Pinned baseline (DL-058) | `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d` |
| Common error-taxonomy clarification (DL-064) | `reviews/V3-RESEARCH-ARCH-001-R59-C1-DL064-WRITER-ERROR-TAXONOMY-CLARIFICATION.md`, blob `7d629617d92658e03436d74714ee498842184ea7` |
| Persisted-entity classification (DL-065) | `reviews/V3-RESEARCH-ARCH-001-R59-C1-O01-DL065-OWNER-DECISION-INCORPORATION.md` |
| Owner decisions recorded here | DL-066 and DL-067 in `DECISION_LOG.md` |
| Existing F5 source at task start | `sql/rss_open_conflict.sql`, blob `91b5a4f3ec0cd9536b3eb296f7d7136cfe05d5f7` |

## 2. DL-066 — bounded meaning of invalid invocation argument

For initial-profile writers F1–F8 where applicable, SQLSTATE `22023` (`invalid_parameter_value`) is limited to a malformed or unsupported caller-supplied value or parameter combination whose invalidity follows from the invocation arguments alone, without depending on persisted database state.

Each `22023` case must be named by the applicable writer contract. A refusal whose classification depends on persisted state is not a `22023` invalid-argument error. It must be classified by the applicable contract as either an ordinary business outcome returned through `rss.op_result` or a persisted-data integrity violation raised with the appropriate class-23 SQLSTATE.

This is the Owner-accepted boundary in DL-066. It does not require every writer to have an argument-error path and does not permit arbitrary exceptions, catch-all conversion, or relabelling of unrelated SQL errors.

For F5, the three existing argument-only cases remain `22023`:
1. `p_reason` is not `IDENTITY_CONFLICT` or `CONTENT_DIGEST_MISMATCH`;
2. `IDENTITY_CONFLICT` is combined with a non-NULL generation ID;
3. `CONTENT_DIGEST_MISMATCH` is combined with a NULL generation ID.

The three persisted-entity cases remain class-23 `23000` under DL-065: missing slot, missing requested attempt, and requested attempt belonging to another slot.

## 3. DL-067 — F5 active-hold precedence

### 3.1 Required order

1. **P0 restore barrier.** `rss.barrier_open()` remains the first statement. If open, return `REJECTED_RESTORE_BARRIER` before argument validation, row locks or writes.
2. **Lock the slot.** Acquire the publication-slot row lock. If the slot does not exist, raise `integrity_constraint_violation` (SQLSTATE `23000`) under DL-065.
3. **Determine whether a hold is already active.** While holding the slot lock, read the latest slot event. If the slot projection is `CONFLICT_HOLD`, its latest event must be `CONFLICT_HOLD_ENTERED`; otherwise raise `integrity_constraint_violation` (SQLSTATE `23000`). Capture the existing incident ID.
4. **If a valid hold is already active:** do not validate or look up the new incident-only arguments `p_reason`, `p_observed_generation_id`, `p_reference_generation_id` or `p_private_evidence_ref`. Do not insert another incident, append another slot event or change the slot projection. Reuse the existing incident.
5. **If no hold is active:** validate the incident-only arguments under DL-066 before taking the optional attempt lock. A malformed/unsupported argument combination named by the F5 contract raises `22023`. Only after those checks may F5 proceed to create the incident and open the hold.
6. **Optional attempt closure in both paths.** If `p_close_artifact_attempt_id` is non-NULL, lock the attempt after the slot lock, verify that it exists and belongs to the locked slot, and read its latest transition. Missing attempt, foreign-slot attempt or missing transition history remains an integrity violation under DL-065 / the F5 contract. If latest state is CREATED or RUNNING, append the ABORTED transition with reason `CONFLICT_HOLD_OPENED` and set `is_current=false`. A terminal attempt is unchanged. This check and closure still occur when a hold was already active.
7. **Return.** Return `CONFLICT_HOLD` with the existing incident ID for an active hold or the new incident ID for a first hold. No new result code is introduced.

### 3.2 Active-hold idempotency boundary

“Active hold takes precedence” applies only to the new incident-only arguments and only after the slot has been locked and the active-hold invariant has been verified. It does not suppress P0, slot existence, hold/event consistency, optional attempt existence/ownership/history checks, or an eligible attempt closure.

The active-hold path therefore ignores changed or malformed incident-only values but does not ignore a malformed persisted-entity relationship for the optional attempt closure. Generation IDs are not looked up on the active-hold path, and the evidence reference is not persisted or otherwise validated there.

### 3.3 Locking and concurrency

The global lock order remains **slot → attempt → generations ascending by ID → barrier rows**. F5 itself does not lock or mutate generation rows. The slot lock serializes same-slot first-hold and repeated-hold calls; the active-hold decision is made while that lock is held. P0 remains before every lock. No second barrier check is added.

## 4. Explicit non-changes and boundaries

- No new `rss.op_result` result code or shape.
- No new table, column, index, trigger, role, grant, registry, persistence mechanism or writer.
- No change to F4, the accepted F4 taxonomy, or the F1–F8 P0 rule.
- No change to DL-065 class-23 treatment of missing slot, missing attempt, foreign-slot attempt or inconsistent hold/event state.
- No change to the caller transaction boundary: raised exceptions fail the caller transaction; returned hold outcomes are committed by the caller's transaction.
- No F1/F2/F3 implementation or caller behavior is inferred. Their future callers must treat the F5 return/exception semantics according to their own accepted contracts.
- This clarification authorizes only the scoped F5 source/test correction and non-production verification against the existing V3 Lab cluster/database using synthetic data. It authorizes no new cluster/database, destructive cleanup, sudo/root, V2, guarded/raw/market data or Production activity.

## 5. Acceptance and verification status

- DL-066: **OWNER-ACCEPTED**.
- DL-067: **OWNER-ACCEPTED**.
- Contract text in this document: **OWNER-ACCEPTED** within the exact scope above.
- F5 source implementation of the new order: **NOT YET VERIFIED** at issuance.
- Offline and Lab verification of the new order: **NOT YET RUN** at issuance.
- F5 as a whole: **NOT YET ACCEPTED**; independent review and acceptance criteria remain required.
