# PHASE 1C-0 / E2-D04 — Minimum Capability Boundary and Dependency Map

**Draft 0.3 — DOCUMENT-ONLY CORRECTION OF DRAFT 0.2 — PROPOSED / NOT APPROVED**

**Baseline:** Draft 0.2 (`PHASE_1C_0_E2_D04_MINIMUM_CAPABILITY_BOUNDARY_AND_DEPENDENCY_MAP_DRAFT_02.md`, 22,604 bytes, 401 lines, SHA-256 `a262663213adea7481ae9cb8b8b76c43733f64cd06a16face49e852cb27e7778`), verified before editing and not modified.  
**Historical Draft 0.1 baseline — by identity, not a verified retained file:** the previous Claude review reported Draft 0.1 as the noncanonical-name file `PHASE 1C-0  E2-D04 — Minimum Capability Boundary and Dependency Map.md`, 17,031 bytes, 342 lines, SHA-256 `2899d956da84baf459e571997b3540271df0aa4c2b1574fcf2164e5c1f8c31df`. This identity is reported by that review. A copy with this Draft 0.1 hash was not found in the reviewed `/tmp/Project/R10.13/` folder. The noncanonical-name file found there is a Draft 0.2 duplicate (same SHA-256 as Draft 0.2), not Draft 0.1. No claim is made that the original Draft 0.1 bytes are currently retained in that folder. Draft 0.1 is not reconstructed here. The noncanonical-name Draft 0.2 duplicate was not deleted or overwritten.  
**Purpose:** Consolidate C1–C12 into a minimum capability boundary and dependency map as technical input to D-02.A.

**Evidence basis — exact document identities:**

| Input | Version | SHA-256 |
|---|---|---|
| Trusted Launch Intake and Attempt Correlation Technical Proposal | Draft 0.2 | `7ee4b2ad53d74e6c1a8e274eabafa69153cb3fa248843194748475eda83f40e2` |
| Coordinator Lifecycle Feasibility Adjudication | Draft 0.2 | `425c03bd9e85e9eda22e96aebb6a4144dcfea2e9d3f01eb15d7a3e58d117c63d` |
| UID-Pool Authority Technical Feasibility Proposal | Draft 0.3 | `adb7003f05266c1d850c117802b594b73d4e2890d81371eb8ca87dc290779f4a` |
| Access Ledger Launch-Writer Integration Contract | Draft 2.4 | `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3` |
| UID Producer/Broker Invocation-Binding Contract | Draft 0.6 — §§2 and 4 only; §3 NOT ADOPTED | `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18d13066c79272e1733` |
| Master Continuity | R10.13 | `dded0835cc03b1ae3cc53c823ee8b43e8d41d3253db57a153d92c9dfc14cba7c` |

**Classification:** `OWNER-ACCEPTED` · `PROPOSED / NOT APPROVED` · `OPEN` · `NOT PROVEN` · `NOT AUTHORIZED`.

## 1. Executive conclusion

The current evidence does not demonstrate a complete V3 launch lifecycle within the searched source scope. This establishes missing capabilities, not a requirement for a particular number of components, services or processes.

C1–C3 identify three foundational capability gaps:

1. Trusted launch-request intake.
2. Durable pending-attempt identity and correlation before systemd activation.
3. UID allocation and durable lease lifecycle evidence.

The Coordinator Lifecycle Adjudication adds C4–C12: restart discovery, resumption, whole-attempt classification, uncertain-append recovery, systemd identity attestation, worker-exit handling, pre-append serialization, fail-closed behavior and resolution of interrupted-allocation invariants.

A supplemental reconciliation-decision capability (RD, §2.7) is carried alongside C1–C12. It was identified in the first challenge review from UID-Pool Authority Proposal Draft 0.3 §7. RD is a capability, not a new component, and is not part of the Adjudication's C1–C12 list. The durable UID-pool lifecycle transition (DLT) is the function by which the UID-pool authority records its own lifecycle change; it belongs to the C3 authority and is not a separate component.

The design must preserve distinct authorities:

- Coordinator: orchestration and failure reconciliation.
- UID-pool authority: UID allocation and lease lifecycle.
- Access Ledger: scientific launch authorization and durable launch facts.
- systemd/kernel evidence: actual worker execution identity.
- E2: independent read-only observation.

These are responsibility boundaries. They do not require five separate services.

**No Coordinator topology is selected.** Persistent versus on-demand remains D-02.A `OPEN`.

## 2. Capability boundary

Numbers such as 2.1, 2.2 and 2.7 are subsection numbers only; they are not C-number identifiers. Because RD occupies §2.7, C7 is in §2.8, C8 in §2.9, C9 in §2.10, C10 in §2.11, C11 in §2.12 and C12 in §2.13.

### 2.1 C1 — Trusted launch-request intake

**Required capability — proposed requirements, not an approved mechanism.**

A trusted intake capability must be able to:
- identify the submitting principal using an appropriate non-forgeable OS-level property;
- accept only a request referring to a registered and launchable experiment;
- identify duplicate requests against durable evidence;
- reject an invalid request before UID allocation or systemd side effects.

The authentication property and intake mechanism are `PROPOSED / NOT APPROVED`; the process form and ownership remain `OPEN`.

**Authority:** Intake ownership remains `OPEN`. Whether intake belongs inside the Coordinator is not decided.

**Must not:** Treat `loader.load()`, `access_policy.attest()` or Ledger `prepare()` as an existing authenticated launch-intake boundary. Their demonstrated behavior does not establish one.

**Dependency:** A trusted request must exist before the system can establish and correlate a launch attempt.

**Status:** `MINIMAL V3 CAPABILITY REQUIRED`.

### 2.2 C2 — Durable pending-attempt identity

**Required capability — proposed requirements, not an approved mechanism.**

The system must establish a unique attempt identity that:
- is generated by a trusted V3-owned path; the identity generator and its owner remain `OPEN`;
- can be correlated with the UID lease, planned unit, actual systemd identity and Ledger launch identity;
- is durable and discoverable after interruption;
- supports duplicate prevention before the Ledger append.

**Candidate anchor:** A durable UID-pool lease event.

**Restriction:** The lease is only a candidate anchor. It must not become a second scientific journal or copy Ledger lifecycle facts.

The owner of `launch_attempt_ref` generation is `OPEN`. Broker Contract §2 describes a trusted launcher as its source, but no such component is owner-accepted or demonstrated. UID-Pool Draft 0.3 proposes carrying the reference in the lease record; this does not establish who generates it.

The semantic relationship between `launch_attempt_ref` and Ledger `launch_id` remains `OPEN`. Lexical compatibility does not prove semantic identity.

**Status:** `MINIMAL V3 CAPABILITY REQUIRED`; lease anchor `PROPOSED / NOT PROVEN`.

### 2.3 C3 — UID allocation and lease authority

**Required capability — owner-accepted scope, mechanism not approved.**

A V3-owned authority must provide UID allocation and lease lifecycle evidence sufficient to establish, after interruption, the relevant transitions and current lease state.

UID-Pool Draft 0.3 proposes immutable transition events with derived state. That persistence model is `PROPOSED / NOT APPROVED`; it is not a mandatory capability implementation. Its partial-write alternatives remain unselected.

The authority must:
- make allocation and lease lifecycle evidence available for correlation with the attempt and execution identity;
- preserve enough information to establish lease state after interruption;
- fail closed when allocation, persistence or lease state is uncertain.

The ordering of any external allocation/reservation side effect relative to durable allocation evidence is governed by C12. No order is implied here.

**Authority:** UID-pool authority owns UID allocation and lease lifecycle.

**Must not:**
- mutate the Access Ledger;
- authorize scientific launches;
- own scientific claims, experiment state or exposure facts;
- release or quarantine resources based only on expiry or an E2 observation.

**Unresolved:** UID range, namespace, OS principal, allocator, persistence technology, concurrency, crash consistency, process-absence proof and quarantine-release policy.

**Status:** `OWNER-ACCEPTED / SCOPE ONLY`; technical mechanism `PROPOSED / NOT PROVEN`.

### 2.4 C4 — Durable discovery of outstanding attempts

**Required capability — proposed requirement, not an approved mechanism.**

After process or host interruption, a defined actor must be able to discover outstanding attempts from durable evidence.

The discovery source must be authoritative for the facts it exposes. In-memory Coordinator state is not durable evidence.

Candidate evidence sources:
- UID-pool lease lifecycle for allocation and lease state;
- Access Ledger for committed scientific launch facts;
- systemd/kernel evidence for actual execution state.

No single source is assumed to contain all three domains.

**Status:** `OPEN / NOT PROVEN`.

### 2.5 C5 — Coordinator restart and resumption

**Required capability — proposed requirement, not an approved mechanism.**

A defined mechanism must cause Coordinator work to resume after interruption and identify which outstanding attempts require processing.

This is separate from discovery: a durable record does not itself cause a process to run.

**Status:** `OPEN`. No persistent-service supervisor or on-demand invocation mechanism is selected.

### 2.6 C6 — Coordinator-level outcome classification

**Required capability — proposed requirement, not an approved mechanism.**

The Coordinator must distinguish at least:
- `COMMITTED` — required durable launch facts are positively established;
- `PROVEN_ABSENT` — positive evidence establishes that the relevant operation did not commit;
- `UNCERTAIN` — evidence is incomplete, contradictory or degraded.

This classification concerns the whole attempt lifecycle. It is not the Ledger store's append-level `ABSENT`, `LANDED` or `LedgerDegraded` result.

**Status:** `OPEN / NOT PROVEN`.

### 2.7 RD — Reconciliation decision (supplemental capability)

**Required capability — responsibility boundary owner-accepted; operational procedure `OPEN`.**

RD is a supplemental reconciliation-decision capability. It is not a new component, journal, source of truth, execution authority or recovery authority.

**Source of the responsibility boundary.** The Coordinator's responsibility is HD-E2-D04-ABORT-02 (`OWNER-ACCEPTED`, responsibility boundary only). The separation of evidence collection, decision and durable UID-pool transition is described in UID-Pool Authority Proposal Draft 0.3 §7 (`PROPOSED / NOT APPROVED`). That proposal is not an owner acceptance of any operational procedure.

A reconciliation decision determines what action or disposition is justified by the classified evidence for an outstanding attempt. Four separate functions take part in reconciling an outstanding attempt:

1. **Evidence collection:** obtaining evidence from the relevant authorities.
2. **Outcome classification (C6):** determining whether the attempt is committed, proven absent or uncertain.
3. **Reconciliation decision (RD):** the Coordinator's decision about the attempt under its accepted orchestration and failure-reconciliation responsibility.
4. **Durable UID-pool lifecycle transition (DLT):** recording a UID lease lifecycle change under the UID-pool authority.

The Coordinator owns the reconciliation-decision responsibility boundary under ABORT-02. The UID-pool authority records its own DLT (`PROPOSED / NOT PROVEN`). The exact decision procedure, permissible dispositions and operational mechanisms remain `OPEN / NOT PROVEN`.

No Access Ledger mutation authority is granted to the Coordinator, to E2 or to the UID-pool authority. RD does not grant the Coordinator authority to mutate UID-pool state.

**Status:** Responsibility boundary `OWNER-ACCEPTED`; operational procedure `OPEN`.

### 2.8 C7 — Same-writer uncertain-append recovery

**Accepted boundary**

`recover_uncertain()` remains the responsibility of the same trusted writer identity.

**Still open and not authorized:**
- recovery trigger;
- caller;
- operational procedure;
- automatic recovery;
- retry policy.

The Coordinator's responsibility for failure reconciliation does not independently authorize it to mutate the Ledger or execute recovery under another identity.

**Status:** Responsibility `OWNER-ACCEPTED`; trigger and procedure `OPEN / NOT AUTHORIZED`.

### 2.9 C8 — Actual systemd execution identity attestation

**Required capability.**

The launch-time attestation in ORDER-04 step 2 must establish actual execution identity from process/systemd evidence, not caller-supplied identity fields.

The relevant launch-time evidence includes:
- actual PIDFD;
- systemd unit and InvocationID;
- cgroup cross-check.

This launch-time attestation is distinct from Broker per-message peer authentication. Broker Contract §4 describes per-message sender PIDFD evidence and its checks. That per-message authentication is a separate Broker responsibility, not an additional event in ORDER-04 step 2.

The worker UID is an additional consistency attribute, not a replacement for actual process, unit and InvocationID evidence.

The Broker authorization principal remains `(unit, InvocationID)`. UID is an OS isolation identity, not scientific authorization.

**Status:** `OPEN / NOT PROVEN`. No activation mechanism or effective authorization model is selected.

### 2.10 C9 — Worker exit, crash and safe resume

**Required capability — proposed requirement, not an approved mechanism.**

The system must establish worker completion or failure, reconcile the evidence and prevent unsafe reuse.

The accepted identity constraints include:
- a distinct unit identity for each durable launch/resume attempt under UNIT-IDENTITY-03 Option A;
- UNIT-SCOPE-05 Option B;
- Ledger uniqueness constraints for `launch_id`, `invocation_id` and `unit`.

A distinct attempt identity is a proposed requirement whose generator and semantic mapping remain `OPEN`; it is not presented here as an independently accepted owner decision.

Missing liveness evidence is not proof that no process can still run under a UID. Expiry is not process-absence evidence.

**Status:** `OPEN / NOT PROVEN`.

### 2.11 C10 — Pre-append durable serialization

**Required capability — proposed requirement, not an approved mechanism.**

Duplicate requests and concurrent attempts must be serialized before the Access Ledger append, not only when the Ledger finally checks uniqueness.

The serialization point must survive process restart and must not create an independent attempt journal or naming registry.

**Candidate:** A proven UID-pool lease event carrying the attempt reference.

**Status:** `OPEN / NOT PROVEN`.

### 2.12 C11 — Evidence preservation and fail-closed reconciliation

**Required capability — proposed requirement, not an approved mechanism.**

The Coordinator must preserve evidence and stop when it cannot positively reconcile:
- UID-pool state;
- systemd execution identity;
- Access Ledger state;
- outstanding attempt identity.

It must not infer success, absence, release eligibility or safe reuse from missing evidence.

E2 remains read-only and cannot perform reconciliation or cleanup.

**Status:** `OPEN / NOT PROVEN`.

### 2.13 C12 — Interrupted-allocation invariants

UID-Pool Draft 0.3 §9.1 defines two unresolved alternatives:

- **I-1:** no externally effective allocation/reservation side effect occurs before the durable allocation event; that event precedes systemd activation.
- **I-2:** an earlier allocation side effect is possible only if host-verifiable evidence identifies the UID and attempt after interruption, a defined actor can discover that evidence, and missing durable allocation state is never inferred or reconstructed. Such evidence cannot itself be a pre-allocation authority record, second journal, independent marker or naming registry.

Neither invariant is established by current source or host evidence.

**Status:** `OPEN / NOT PROVEN`. No invariant is selected.

## 3. Authority and data ownership map

| Domain | Responsibility / source of truth | Must not become |
|---|---|---|
| Request submission | Authenticated intake capability — owner `OPEN` | Scientific authorization |
| UID allocation and lease | UID-pool authority | Ledger writer or launch approver |
| Attempt correlation | References held by the UID-pool authority if the lease anchor is proven; not a separate source of truth | Second journal or naming registry |
| Scientific launch authorization | Access Ledger | UID allocator or Coordinator-owned duplicate state |
| Actual execution identity | systemd/kernel evidence | Caller-supplied assertion |
| Orchestration and reconciliation | Coordinator | New scientific or UID authority |
| Reconciliation decision | Coordinator under accepted responsibility boundary | UID-pool durable state mutation or Ledger mutation under another identity |
| Durable UID-pool lifecycle transition (DLT) | UID-pool authority | Scientific authorization |
| Uncertain-append recovery | Same trusted Access Ledger writer identity (`OWNER-ACCEPTED`); trigger and procedure `OPEN` | Coordinator acting under another identity, E2 or UID-pool authority |
| Independent observation | E2, read-only | Allocator, cleanup actor, Ledger writer or recovery authority |
| Broker execution authorization | `(unit, InvocationID)` bound to actual sender evidence | UID-only authorization |

The Coordinator may consume and correlate evidence from the authorities above. It does not acquire ownership of their source-of-truth data.

## 4. Dependency map

This is a capability dependency map, not an approved implementation sequence.

| Dependency | Required before | Why |
|---|---|---|
| Authenticated intake (C1) | Accepting a trusted launch request | No trusted request path is demonstrated |
| Attempt identity and durable correlation (C2) | Safe handling of interruption and duplicate requests | Caller-supplied IDs and in-memory state are insufficient |
| UID allocation and lease authority (C3) | Worker execution under a leased UID | No allocator or lease lifecycle is demonstrated |
| Resolution of I-1 or I-2 (C12) | Claiming that allocation interruption is safely recoverable | The pre-durable-allocation failure case remains unresolved |
| Outstanding-attempt discovery (C4) | Coordinator restart/reconciliation | Durable state without a discoverer is insufficient |
| Coordinator restart/resumption (C5) | Liveness after process or host interruption | No restart trigger is demonstrated |
| Coordinator outcome classification (C6) | Reconciliation decision | Evidence must be classified before a disposition can be justified |
| Reconciliation decision (RD) | Deciding what disposition is justified for an attempt | Distinct from classification and from recording a durable UID-pool transition |
| Durable UID-pool lifecycle transition (DLT) | Establishing the lease lifecycle outcome | UID-pool authority records its own state; this capability is proposed, not proven |
| Same-writer recovery procedure (C7) | Recovery of uncertain Ledger append | Responsibility is accepted; trigger/procedure are not authorized |
| Actual identity attestation (C8) | Trusted worker binding and Broker authorization | Planned identity is not actual execution identity |
| Exit/crash handling (C9) | Lease release, quarantine or resume decisions | Process absence and safe reuse are not proven |
| Pre-append serialization (C10) | Duplicate-safe concurrent launch processing | Ledger uniqueness occurs too late to protect earlier side effects |
| Evidence preservation/fail-closed behavior (C11) | Every reconciliation and retry decision | Missing or contradictory evidence must not become inferred success |

### Dependency interpretation

C1–C3 are foundational capabilities for establishing a trustworthy request, attempt and resource identity.

C4–C7 and C9–C11 concern lifecycle, reconciliation and recovery around those foundations.

C8 binds the planned attempt to actual execution evidence.

RD separates the Coordinator's decision from evidence classification and from the UID-pool authority's DLT.

C12 constrains the allocation-to-durability boundary and cannot be bypassed by choosing a Coordinator topology.

No row requires one separate process or service. Component count and process form remain unselected.

## 5. Accepted event ordering — preserved without extension

The owner-accepted ORDER-04 Option A remains an event-ordering decision:

1. systemd unit activation;
2. short-lived pre-start actual PIDFD / `GetUnitByPIDFD()` InvocationID attestation with cgroup cross-check;
3. independent E2 read-only gate;
4. durable Access Ledger append;
5. worker ExecStart.

This document does not add a systemd directive, helper mechanism, credential model or activation mechanism to that order.

The UID-pool lease is a proposed prerequisite for durable attempt correlation. Its exact relationship to external UID reservation and the accepted ORDER-04 sequence remains subject to I-1/I-2 and technical proof. This document does not silently insert a new accepted event into ORDER-04.

## 6. Questions relevant to a Coordinator-topology comparison

The following questions affect the technical comparison of persistent and on-demand Coordinator models:

1. What authenticated request path will provide C1, and who owns it?
2. What durable source will provide C2/C3, and can it establish allocation and lease lifecycle across interruption?
3. Is I-1 or I-2 technically supportable on the actual Lab host?
4. Which actor can discover outstanding attempts after restart, and from which authoritative sources?
5. What starts or resumes Coordinator work after interruption?
6. How are whole-attempt outcomes classified without confusing Ledger append recovery with lifecycle reconciliation?
7. Who makes the reconciliation decision, and how is it separated from the durable UID-pool lifecycle transition (DLT)?
8. How is actual systemd identity attested and bound to the same attempt and UID lease?
9. How are worker exit, process absence, quarantine and safe resume established?
10. Where is the durable serialization point before Ledger append?
11. How are evidence preservation and fail-closed behavior guaranteed?

These are comparison questions, not a new mandatory gate or a predetermined sequence of owner decisions. Whether D-02.A waits for additional technical answers is a sequencing decision for the owner and ChatGPT.

The Coordinator Lifecycle Adjudication Draft 0.2 already compares the two models against the existing capability evidence. This document does not withdraw that comparison or impose a new precondition on D-02.A.

## 7. Explicit non-decisions

This document does not decide:
- persistent versus on-demand Coordinator;
- whether intake is part of the Coordinator;
- process count or service boundaries;
- owner or generator of `launch_attempt_ref`;
- OS principal, UID range or namespace model;
- allocator or persistence technology;
- UID-pool event-store schema or write protocol;
- systemd activation mechanism;
- PIDFD acquisition or credential mechanism;
- recovery trigger or automatic recovery;
- reconciliation procedure or permissible dispositions;
- quarantine release policy;
- `launch_attempt_ref` to `launch_id` semantic mapping;
- I-1 versus I-2.

## 8. Explicit non-authorization

`NOT AUTHORIZED`:
- source, DB or schema changes;
- UID allocation, account or namespace operations;
- systemd or permission changes;
- runtime inspection or tests;
- Ledger append or recovery;
- cleanup, release or quarantine actions;
- new journal, independent marker or naming registry;
- architecture selection;
- commit or push;
- production deployment.

**Gates unchanged:** E2-D04 `OPEN`; G0-VAL-E2 `OPEN`; G0 `OPEN`; D6.6b `NOT APPROVED`; implementation `NOT AUTHORIZED`; production `NOT APPROVED`; pre-start Ledger append `NOT AUTHORIZED`.

## 9. Review status

This is a consolidation draft for confirming documentary review. It is not an external audit, implementation specification or approval.

Changes from Draft 0.1 to Draft 0.2 (carried unchanged):
- removing the unsupported sequencing gate for D-02.A;
- adding reconciliation decision as a distinct capability;
- describing UID-pool persistence as a proposal rather than a required event-store design;
- leaving the `launch_attempt_ref` generator open and removing any implication of a separate attempt-correlation source of truth;
- clarifying accepted versus proposed identity rules and distinguishing launch-time attestation from Broker per-message authentication;
- making the allocation/persistence ordering neutral under I-1/I-2;
- adding the uncertain-append recovery authority to the map;
- recording exact input identities and tagging proposed requirements;
- using the project filename convention.

Changes from Draft 0.2 to Draft 0.3 are limited to:
- N-1: the Broker Contract Draft 0.6 SHA-256 in the evidence table is corrected to `…52e18d13066c…`; attribution and status unchanged (§§2 and 4 only; §3 NOT ADOPTED);
- N-2: the baseline identifies Draft 0.2 exactly and records Draft 0.1 as a historical review baseline by identity, with no claim of physical preservation;
- N-3: §2.7 states four separate reconciliation functions directly instead of a circular "distinct from" list;
- N-4: RD is added to the §1 summary as a supplemental capability and sourced to UID-Pool Draft 0.3 §7; the durable UID-pool lifecycle transition has the stable ID DLT in §2.7, §3, §4 and §6; §2 numbering is declared to be subsection numbering; the "Required capability — proposed requirement" label is applied to C4–C6 and C9–C11. C8 is unchanged because it rests on the accepted ORDER-04 step 2.

No source inspection, implementation, runtime validation or new owner decision is claimed.

**Status:** `PROPOSED / NOT APPROVED`.