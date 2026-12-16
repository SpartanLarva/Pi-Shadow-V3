# PHASE 1C-0 / E2-D04
# Owner Decision Review — D-02.A Coordinator Lifecycle

**Document:** Owner Decision Review Draft 0.1  
**Decision:** D-02.A — Persistent versus On-Demand Coordinator  
**Date:** 2026-12-14  
**Status:** PROPOSED FOR OWNER DECISION  
**Authority:** Owner decision required

---

## 1. Decision requested

Determine the lifecycle/deployment model for the single trusted Coordinator responsibility:

- **Option A:** Persistent V3 control service.
- **Option B:** On-demand launch Coordinator process.
- **Option C:** Keep D-02.A OPEN; defer topology selection until the evidence supports a defensible decision.

This decision concerns Coordinator lifecycle only.

It does not decide the worker-unit mechanism, pre-start process/credential mapping, trusted writer OS principal, or production Ledger configuration.

## 2. Current technical position

The completed comparative assessment concludes:

**Neither topology is demonstrated as a complete, safe V3 launch lifecycle by the currently available evidence.**

The two models share the same foundational gaps:

- C1 — authenticated trusted launch-request intake is not demonstrated.
- C2 — durable pending-attempt identity and correlation before systemd activation are not demonstrated.
- C3 — UID allocator and durable UID lease lifecycle authority are not demonstrated.

Both models also need:
- C4 — durable discovery of outstanding/interrupted attempts.
- C10 — durable serialization before Ledger append.

C5 is the topology-sensitive capability:
- Persistent: Coordinator-specific supervision/restart and stall detection.
- On-demand: trusted invocation trigger and detection of missing/interrupted invocations.

No evidence currently establishes a reliable technical winner.

**Recommendation:** Option C — keep D-02.A OPEN.

This is a sequencing recommendation, not a new technical gate. The owner retains authority to choose A or B explicitly, even if the selected model is not yet technically demonstrated.

## 3. Decision options

### Option A — Select Persistent V3 Control Service

The owner selects a persistent service as the architectural lifecycle direction.

Consequences:
- Coordinator responsibility is hosted by a long-lived process.
- A Coordinator-specific restart/supervisor and stall-detection design must still be established.
- Durable outstanding-attempt discovery and pre-append serialization remain necessary.
- Persistent process memory is not accepted as durable evidence.
- This selection does not prove the lifecycle safe or authorize implementation.

**Decision status if selected:** ARCHITECTURE DIRECTION SELECTED — TECHNICAL FEASIBILITY NOT PROVEN.

### Option B — Select On-Demand Coordinator

The owner selects an on-demand process as the architectural lifecycle direction.

Consequences:
- Coordinator work is invoked when required.
- A trusted invocation trigger and missing/interrupted-invocation detection must still be established.
- Durable state outside the process and serialization across concurrent invocations remain necessary.
- Process termination must not lose the ability to discover and reconcile unfinished work.
- This selection does not prove the lifecycle safe or authorize implementation.

**Decision status if selected:** ARCHITECTURE DIRECTION SELECTED — TECHNICAL FEASIBILITY NOT PROVEN.

### Option C — Keep D-02.A OPEN (RECOMMENDED)

No topology is selected at this time.

Reasons:
1. Neither model has a demonstrated trusted intake path.
2. Neither model has a proven durable pending-attempt identity and UID lease lifecycle.
3. Neither model has demonstrated the complete discovery and reconciliation lifecycle.
4. Neither model has demonstrated durable pre-append serialization.
5. The evidence does not establish a reliable technical advantage for either model.

Revisit D-02.A when material technical evidence becomes available or when the owner explicitly decides to accept an unproven architecture direction.

This does not prevent work on separately authorized technical proposals. It does not create a mandatory gate for all future work.

**Decision status:** OPEN — NO TOPOLOGY SELECTED.

## 4. Invariants and constraints to preserve

The following are already accepted. This review confirms their continued application; it does not reopen or replace those decisions.

| Accepted item | Required boundary |
|---|---|
| HD-E2-D04-ABORT-02 | One trusted Coordinator responsibility owner carries orchestration and failure-reconciliation responsibility. Responsibility boundary only. |
| HD-E2-09 | Worker uses a per-invocation UID-pool lease, is a direct Broker client, and has no Broker proxy. Broker authorization principal is `(unit, InvocationID)`. |
| HD-E2-D04-UNIT-IDENTITY-03, Option A | Every durable Ledger launch/resume attempt has a distinct, globally non-reused worker unit identity. |
| HD-E2-D04-UNIT-SCOPE-05, Option B | Permanent non-reuse applies to durable Ledger launch/resume attempts; failed pre-append helper activations are outside permanent project-level identity history, subject to systemd release/unload. |
| HD-E2-D04-ORDER-04, Option A | Accepted event order only: systemd activation → actual PIDFD/InvocationID attestation with cgroup cross-check → independent E2 read-only gate → durable Access Ledger append → worker ExecStart. |
| OS-level sole-writer boundary | One OS-enforced trusted writer principal. Workers cannot mutate the Ledger or its parent directory. |
| `recover_uncertain()` | Same trusted writer identity as append/commit. Trigger and recovery procedure remain OPEN and NOT AUTHORIZED. |
| UID-pool authority | Owns UID allocation and lease lifecycle. No Access Ledger mutation authority and no scientific launch authorization. |

Additional constraints:
- Access Ledger remains the single scientific launch-authorization source.
- E2 remains read-only.
- No second journal, independent marker, naming registry or alternative Ledger authority.
- `launch_attempt_ref` generator and its semantic mapping to `launch_id` remain OPEN.
- UID-pool durable lease as pending-attempt anchor remains PROPOSED / NOT PROVEN.
- I-1/I-2 remain OPEN / NOT PROVEN.
- ORDER-04 does not approve a systemd directive or helper mechanism.

## 5. Explicitly outside this decision

The following remain separate decision/design domains:

- D-02.B — worker-unit creation/activation mechanism.
- D-02.C — pre-start execution and process/credential mapping.
- D-01 — production Ledger path/configuration.
- D-03 — trusted writer OS principal.
- UID allocator implementation, UID range and namespace.
- UID-pool persistence mechanism.
- Recovery trigger and procedure.
- Quarantine release policy.
- Production paths and permissions.

No values or mechanisms are selected by this review.

## 6. Status and authorization consequences

Regardless of whether A, B or C is selected:

| Item | Status |
|---|---|
| E2-D04 | OPEN |
| G0-VAL-E2 | OPEN |
| G0 | OPEN |
| D6.6b | NOT APPROVED |
| Implementation | NOT AUTHORIZED |
| Production | NOT APPROVED |
| Pre-start Ledger append | NOT AUTHORIZED |

A topology selection, if made, is an architectural direction only. It does not imply technical feasibility, implementation permission, production approval or closure of any gate.

## 7. Owner decision record

**Decision ID:** D-02.A

**Selected option:**
- Option A — Persistent V3 Control Service
- Option B — On-Demand Coordinator
- Option C — Keep OPEN (recommended)

**Owner decision:** PENDING

**Owner rationale / conditions (if applicable):**

[To be recorded by the owner.]

**Decision scope:** Coordinator lifecycle/deployment model only.

**Explicit confirmation:** No change to the accepted invariants and constraints in §4.

**Implementation authorization:** NOT AUTHORIZED.

**Production approval:** NOT APPROVED.

---

**Document status:** PROPOSED FOR OWNER DECISION. This document does not itself constitute an owner decision.