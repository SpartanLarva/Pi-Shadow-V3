# PHASE 1C-0 / E2-D04 — Coordinator Topology Comparative Decision Assessment

**Draft 0.1 — DOCUMENT-ONLY TECHNICAL COMPARISON — PROPOSED / NOT APPROVED**

**Decision domain:** D-02.A — Persistent versus on-demand Coordinator  
**Purpose:** Provide a capability-based comparison and technical recommendation for the owner's D-02.A decision.

## 1. Executive conclusion

**Neither topology is demonstrated as a complete, safe V3 launch lifecycle by the currently available evidence.**

Both models have the same earliest unsupported point:

- C1 — no demonstrated authenticated trusted launch-request intake.
- C2 — no demonstrated durable pending-attempt identity and correlation before systemd activation.
- C3 — no demonstrated UID allocator and durable UID lease lifecycle authority.

The models differ in their additional lifecycle dependencies:

- **Persistent Coordinator:** requires durable outstanding-attempt discovery and a demonstrated Coordinator-specific restart/supervisor path.
- **On-demand Coordinator:** requires a trusted invocation trigger, safe handling of interrupted invocations, and durable serialization against concurrent instances.

The existing evidence does not establish that either set of additional dependencies is satisfied.

**Technical recommendation:** Do not select either topology on the basis of the current evidence. Keep D-02.A `OPEN`.

This is not a new mandatory gate for D-02.A. It is the technical recommendation resulting from the comparison. The owner retains the decision.

## 2. Decision boundary

D-02.A concerns the lifecycle/deployment model of the Coordinator responsibility:

- persistent V3 control service; or
- on-demand launch Coordinator process.

It does not decide:

- whether the Coordinator and trusted Ledger writer are the same process;
- the OS principal or credential model;
- worker unit creation or activation mechanism;
- the UID allocator or lease persistence implementation;
- the systemd pre-start helper mechanism;
- recovery trigger or procedure;
- production Ledger path or permissions.

D-02.B and D-02.C remain outside this decision and require their own technical proposals before owner selection.

The accepted responsibility boundary remains HD-E2-D04-ABORT-02: one trusted Coordinator responsibility owner carries orchestration and failure-reconciliation responsibility. This does not authorize a second Ledger, UID journal, proxy, or independent recovery authority.

## 3. Shared capability requirements

The following capabilities are common to both topologies. A topology choice does not create or replace them.

| Capability | Current evidence | Consequence for both models |
|---|---|---|
| C1 — Trusted launch-request intake | No existing V3 intake path demonstrated | Neither model has a demonstrated trusted request entry point |
| C2 — Durable pending-attempt identity | No producer or proven durable anchor | Neither model can demonstrate safe recovery of an attempt interrupted before Ledger append |
| C3 — UID allocation and lease lifecycle | UID-pool scope accepted; implementation and durable lease anchor not proven | Neither model can demonstrate resource allocation and lease recovery |
| C4 — Outstanding-attempt discovery | Durable source and discovery actor not proven | Neither model can establish what remains unfinished after interruption |
| C6 — Whole-attempt classification | Ledger append-level classification exists, but Coordinator-level classification does not | Neither model can safely infer whole-attempt outcome from append-level results |
| RD — Reconciliation decision | Responsibility boundary accepted; procedure open | The Coordinator decision must remain separate from UID-pool state mutation |
| C7 — Uncertain Ledger append recovery | Same-writer responsibility accepted; caller, trigger and procedure open | Neither model may acquire independent Ledger recovery authority |
| C8 — Actual systemd identity attestation | Actual PIDFD provenance and effective authorization not proven | Neither model can claim a verified worker identity binding |
| C9 — Worker exit and safe resume | Detection and process-absence proof not demonstrated | Neither model can establish safe resource reuse |
| C10 — Pre-append serialization | Durable serialization point not demonstrated | Neither model can rely only on Ledger uniqueness to prevent earlier duplicate side effects |
| C11 — Evidence preservation and fail-closed behavior | Coordinator-level procedure not demonstrated | Both models must stop on incomplete or contradictory evidence |
| C12 — Interrupted-allocation invariants | I-1 and I-2 remain open | Neither model can claim safe recovery of interrupted allocation |

C5 is the topology-sensitive capability: it concerns how Coordinator work starts or resumes after interruption.

## 4. Model A — Persistent Coordinator/control service

### 4.1 Operating model

A persistent Coordinator runs as a long-lived V3 control service.

It receives trusted launch requests, coordinates launch attempts, observes lifecycle progress, and reconciles outstanding attempts.

The service's process lifetime is persistent; its in-memory state is not treated as durable evidence.

### 4.2 Advantages

- One continuously available orchestration responsibility owner.
- A natural place to serialize incoming work while the process is alive.
- No need to create a new Coordinator process for every request.
- A natural location for ongoing lifecycle supervision and reconciliation scheduling.
- Potentially simpler operational visibility for a continuously running control process.

These are architectural advantages, not demonstrated V3 capabilities.

### 4.3 Costs and failure modes

- Requires a defined service lifecycle and a Coordinator-specific restart/supervisor mechanism.
- Requires durable discovery of unfinished attempts after service or host interruption.
- In-memory queues, locks and deduplication do not survive restart.
- A running service can become stalled; liveness must be distinguished from actual progress.
- A single persistent process does not by itself establish durable serialization across restart.
- Service restart must not create duplicate launch attempts or infer that an interrupted operation did not commit.
- The service must not become an implicit second source of truth for UID or Ledger lifecycle facts.

### 4.4 Evidence status

The searched V3 source did not demonstrate a Coordinator service, its restart configuration, or its durable outstanding-attempt discovery path.

This is a bounded source finding. It does not assert that the host has no systemd supervisor or other general-purpose service-management capability.

**Model A verdict:** `NOT DEMONSTRATED`.

## 5. Model B — On-demand Coordinator

### 5.1 Operating model

A trusted trigger starts a Coordinator process when launch or reconciliation work is required.

The process handles the relevant work and exits when its responsibility is complete.

No in-memory state is assumed to survive between invocations.

### 5.2 Advantages

- No permanently running Coordinator process.
- Process lifetime can be limited to actual work.
- A smaller always-on operational footprint.
- A clear invocation boundary, provided the request and trigger are authenticated and durable.

These are architectural advantages, not demonstrated V3 capabilities.

### 5.3 Costs and failure modes

- Requires a trusted invocation path and a defined trigger owner.
- Requires durable state outside the process for every fact needed after termination.
- A process killed during launch or reconciliation must be rediscovered and safely invoked again.
- Multiple invocations may overlap or race before the Ledger append.
- Ledger uniqueness alone does not serialize earlier UID allocation, activation or other side effects.
- A durable pre-append serialization point is required.
- The trigger must distinguish unfinished work from work already committed or in an uncertain state.
- A missing invocation or scheduler event can leave outstanding work undiscovered indefinitely.

### 5.4 Evidence status

The searched V3 source did not demonstrate an on-demand Coordinator, an authenticated invocation path, or a mechanism that restarts an interrupted invocation.

This is bounded to the searched V3 scope. It does not assert that the host has no general-purpose scheduler or supervisor.

**Model B verdict:** `NOT DEMONSTRATED`.

## 6. Direct comparison

| Criterion | Persistent service | On-demand process |
|---|---|---|
| Trusted request intake | Missing | Missing |
| Durable attempt identity | Missing | Missing |
| UID-pool authority | Not proven | Not proven |
| Durable lifecycle state | Required externally | Required externally |
| Discovery after interruption | Required | Required |
| Restart/resumption | Service restart path required | New invocation trigger required |
| Concurrent work | Must serialize requests and recover after restart | Must serialize concurrent invocations and recover after termination |
| In-memory state | Useful during execution, not durable | Exists only during invocation, not durable |
| Liveness | Must detect stalled service | Must detect missing or stalled invocations |
| Reconciliation | Same Coordinator responsibility | Same Coordinator responsibility |
| Ledger recovery | Same trusted writer identity | Same trusted writer identity |
| Additional operational footprint | Persistent service and its supervision | Trigger/invocation mechanism |
| Current V3 evidence | Not demonstrated | Not demonstrated |

Neither model removes the need for C1–C4, C6–C12.

## 7. Failure-point comparison

### 7.1 Before trusted request intake

Both models fail at the same earliest point: no authenticated request path is demonstrated.

A persistent process waiting for requests does not solve authentication or request durability.

An on-demand process cannot safely start without a trusted invocation source.

### 7.2 After attempt creation but before durable evidence

Both models require a durable pending-attempt identity and proven UID-pool lease lifecycle.

A persistent process cannot recover an attempt that left no durable evidence merely because the process remains available.

An on-demand process cannot reconstruct an attempt from its previous in-memory state after termination.

Draft 0.3 I-1 and I-2 remain `OPEN / NOT PROVEN`. No allocation ordering or pre-allocation marker is selected here.

### 7.3 After systemd activation

Both models require actual process/systemd identity attestation, UID binding, E2 read-only verification and the accepted Access Ledger ordering.

Neither model may substitute planned identity for actual InvocationID evidence.

ORDER-04 remains event ordering only:

1. systemd unit activation;
2. short-lived pre-start actual PIDFD / `GetUnitByPIDFD()` InvocationID attestation with cgroup cross-check;
3. independent E2 read-only gate;
4. durable Access Ledger append;
5. worker ExecStart.

No systemd directive or helper mechanism is approved by this assessment.

### 7.4 During uncertain Ledger append

Both models must preserve the same trusted writer identity for `recover_uncertain()`.

The Coordinator's failure-reconciliation responsibility does not authorize Ledger mutation under a different identity.

The recovery trigger, caller and procedure remain `OPEN / NOT AUTHORIZED`.

### 7.5 After worker exit or Coordinator interruption

Both models need durable evidence to distinguish:

- committed launch;
- proven absence;
- uncertain outcome;
- worker still active;
- worker completion or failure;
- lease state and safe reuse eligibility.

Neither a service restart nor a new process invocation is proof of process absence or safe UID reuse.

## 8. Conditional suitability

The following conditions describe what would make each model technically suitable. They are not additional owner decisions or mandatory gates.

**Persistent service is suitable if:**

- a real service supervisor/restart path is established;
- outstanding attempts are discoverable from durable authoritative evidence;
- restart is idempotent and cannot create duplicate side effects;
- the service can detect stalled progress;
- all lifecycle mutations remain within the accepted authority boundaries.

**On-demand process is suitable if:**

- a trusted durable invocation trigger exists;
- unfinished work is discoverable after process and host interruption;
- concurrent invocations are serialized before earlier side effects;
- retries are idempotent and distinguish committed, proven-absent and uncertain outcomes;
- missing triggers cannot silently strand outstanding attempts.

Neither condition set is currently demonstrated.

## 9. Technical recommendation

**Recommendation: keep D-02.A OPEN; do not select either topology on the current evidence.**

Reasoning:

1. Both models have the same foundational gaps C1–C3.
2. Neither model has a demonstrated durable attempt-discovery and reconciliation lifecycle.
3. Persistent service availability does not replace durable state or restart reconciliation.
4. On-demand process simplicity does not replace a trusted trigger or pre-append serialization.
5. The evidence does not establish a reliable technical advantage for one model over the other.
6. Choosing either now would turn an unproven operational assumption into an architectural commitment.

This recommendation is not a refusal to make a decision later. It is a conclusion that the present evidence does not justify a defensible topology selection.

The owner may choose a topology as an explicit architectural decision, but such a choice must not be represented as technically proven or as implementation authorization.

## 10. Decision record

| Item | Disposition |
|---|---|
| D-02.A | `OPEN` |
| Persistent Coordinator | Compared; `NOT DEMONSTRATED` |
| On-demand Coordinator | Compared; `NOT DEMONSTRATED` |
| Preferred topology | None established by current evidence |
| C1–C3 | Capability gaps remain |
| C4–C12 | Open / not proven as recorded in Draft 0.3 |
| UID-pool authority | `OWNER-ACCEPTED / SCOPE ONLY` |
| Durable lease anchor | `PROPOSED / NOT PROVEN` |
| ORDER-04 | Accepted event order only |
| D6.6b | `NOT APPROVED` |
| E2-D04 | `OPEN` |
| G0-VAL-E2 | `OPEN` |
| G0 | `OPEN` |
| Implementation | `NOT AUTHORIZED` |
| Production | `NOT APPROVED` |
| Pre-start Ledger append | `NOT AUTHORIZED` |

## 11. Explicit non-decisions and non-authorization

This assessment does not decide:

- persistent versus on-demand Coordinator;
- Coordinator/writer process identity;
- intake owner or authentication mechanism;
- UID allocator, UID range, namespace or persistence mechanism;
- `launch_attempt_ref` generator or mapping to `launch_id`;
- I-1 versus I-2;
- systemd activation or helper mechanism;
- recovery trigger, caller or procedure;
- quarantine release policy;
- production Ledger path or permissions.

No source, DB, schema, UID, Ledger, systemd, permissions, runtime or test changes are authorized.

No cleanup, release, quarantine, commit, push or production deployment is authorized.

## 12. Source basis and limitations

This comparison is based on:

1. Production Deployment-Topology Decision Brief Draft 0.2.
2. Coordinator Lifecycle Feasibility Adjudication Draft 0.2.
3. Minimum Capability Boundary and Dependency Map Draft 0.3.
4. Their referenced owner decisions and technical proposals, within the scope and provenance limitations recorded by those documents.

The Coordinator source-inspection report is bounded to the searched V3 repository scope and its stated patterns. It is not a host-wide runtime or systemd audit.

This assessment performs no new source inspection, runtime verification, database inspection, permissions review or test execution.

**Status:** `PROPOSED / NOT APPROVED`. This document is technical decision input, not an owner decision or implementation approval.