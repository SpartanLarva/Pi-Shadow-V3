# PHASE 1C-0 / E2-D04
# Coordinator Lifecycle — Three-Topology Technical Feasibility Comparison

**Draft 0.1 — DOCUMENT-ONLY TECHNICAL COMPARISON — PROPOSED / NOT APPROVED**

**Decision domain:** D-02.A — Coordinator lifecycle/deployment model  
**Date:** 2026-12-14  
**Status:** Technical assessment input — no topology selected  
**Purpose:** Compare Persistent, On-Demand and Hybrid Coordinator lifecycle models against the existing C1–C12 and RD capability boundary.

---

## 1. Executive conclusion

The existing evidence does not demonstrate a complete, safe V3 launch lifecycle for either the Persistent or On-Demand Coordinator model.

A third model is therefore included:

**Hybrid — one persistent logical Coordinator responsibility owner, with bounded on-demand control-task execution delegated to short-lived processes.**

The Hybrid model is not defined as multiple independent Coordinators. The persistent Coordinator remains the sole logical owner of orchestration and failure-reconciliation decisions under HD-E2-D04-ABORT-02. Short-lived processes may execute bounded delegated tasks, but do not acquire independent lifecycle, reconciliation, Ledger or UID-pool authority.

This distinction is essential. If short-lived processes independently accept launch requests, decide recovery, maintain their own durable attempt state or mutate authoritative resources outside the accepted boundaries, the proposed Hybrid model becomes a multi-Coordinator design and is not the model assessed here.

**Current technical conclusion:**

- Persistent: NOT DEMONSTRATED.
- On-Demand: NOT DEMONSTRATED.
- Hybrid: NOT DEMONSTRATED; a candidate architecture requiring additional proof.

The Hybrid model may provide a useful separation between continuous lifecycle ownership and bounded execution. It also introduces a second process-lifecycle boundary and therefore additional supervision, dispatch, completion, timeout and crash-reconciliation requirements.

No topology is selected by this document. D-02.A remains OPEN.

## 2. Scope and terminology

### 2.1 Three models

**A — Persistent Coordinator**

One long-lived process hosts the Coordinator responsibility. It receives or coordinates requests, owns orchestration and reconciliation, and manages outstanding work.

Whether it also performs the trusted Ledger-writer operation is not decided.

**B — On-Demand Coordinator**

A trusted trigger starts a Coordinator process for a bounded launch or reconciliation task. The process performs the relevant work and exits. Durable evidence outside the process must support discovery and resumption.

**C — Hybrid Coordinator**

One persistent process remains the single logical Coordinator responsibility owner. It may delegate bounded control tasks to short-lived execution processes.

The persistent Coordinator retains:
- orchestration ownership;
- outstanding-attempt discovery responsibility;
- whole-attempt classification and reconciliation-decision responsibility;
- control over dispatch, completion and retry eligibility;
- responsibility for progress and stall visibility.

Short-lived control-task processes:
- receive a bounded task from the Coordinator;
- execute only the delegated operation;
- return results and evidence references;
- do not independently decide reconciliation outcomes;
- do not maintain a separate authoritative attempt journal;
- do not acquire independent Ledger or UID-pool mutation authority.

A control-task process is not the experiment worker. The experiment worker remains a separate process with its own leased UID and Broker identity requirements.

The exact process, OS identity, credential and writer mapping remains OPEN.

### 2.2 Logical responsibility versus process count

The accepted ABORT-02 boundary concerns one trusted Coordinator responsibility owner. It does not prescribe that all work must execute in one operating-system process.

For this comparison:
- one logical Coordinator responsibility owner is required;
- process delegation is a possible execution arrangement;
- process delegation does not transfer source-of-truth ownership;
- process count does not determine authority.

Whether a delegated process may perform a particular privileged operation depends on the separately accepted identity and authorization design. No such mapping is selected here.

### 2.3 What this comparison does not cover

This is D-02.A only. It does not decide:
- D-02.B worker-unit creation/activation mechanism;
- D-02.C pre-start execution and process/credential mapping;
- D-01 production Ledger path/configuration;
- D-03 trusted writer OS principal;
- UID allocator, UID range, namespace or persistence implementation;
- `launch_attempt_ref` generator or mapping to `launch_id`;
- I-1 versus I-2;
- recovery trigger or procedure;
- quarantine release policy;
- production permissions or deployment configuration.

## 3. Non-negotiable authority and safety boundaries

All three models must preserve the same boundaries.

| Domain | Required boundary |
|---|---|
| Coordinator | One logical responsibility owner for orchestration and failure reconciliation under HD-E2-D04-ABORT-02 |
| UID-pool authority | Owns UID allocation and lease lifecycle; no Access Ledger mutation or scientific launch authorization |
| Access Ledger | Existing scientific launch authorization and durable launch facts remain within the Ledger authority boundary; the documentary classification discrepancy recorded in Owner Decision Review Draft 0.5 §4 is not resolved here |
| systemd/kernel | Source of actual worker execution identity |
| E2 | Independent read-only observation; no cleanup, termination, lifecycle mutation or recovery authority |
| Broker | Authorization principal remains `(unit, InvocationID)` bound to actual sender evidence |
| Ledger writer | One OS-enforced trusted writer principal; exact identity and effective permissions remain OPEN |
| `recover_uncertain()` | Same trusted writer identity as append/commit; trigger and procedure remain OPEN and NOT AUTHORIZED |
| Attempt correlation | References held by the UID-pool authority only if its lease-anchor capability is proven; no second journal or naming registry |

The accepted ORDER-04 event order remains unchanged:

1. systemd unit activation;
2. actual PIDFD / `GetUnitByPIDFD()` InvocationID attestation with cgroup cross-check;
3. independent E2 read-only gate;
4. durable Access Ledger append;
5. worker ExecStart.

This comparison does not insert a new accepted event, select a systemd mechanism or approve a helper/credential model.

## 4. Shared capability boundary

The topology does not create or remove the foundational requirements.

| Capability | Current evidence/status | Persistent | On-Demand | Hybrid |
|---|---|---|---|---|
| C1 — Trusted launch-request intake | No authenticated V3 intake path demonstrated in searched scope | Required | Required | Required; persistent location is possible, not approved |
| C2 — Durable pending-attempt identity | No producer or proven durable anchor | Required | Required | Required; process delegation does not supply durability |
| C3 — UID allocation and lease lifecycle | Scope accepted; allocator and durable anchor not proven | Required | Required | Required |
| C4 — Durable outstanding-attempt discovery | Source and discovery actor not proven | Required | Required | Required; persistent owner still needs durable evidence |
| C5 — Restart/resumption | Topology-sensitive | Service supervision and restart discovery | Trusted trigger and reinvocation | Parent-service restart plus delegated-task discovery/completion handling |
| C6 — Whole-attempt classification | Coordinator-level classification not proven | Required | Required | Must remain with the single logical Coordinator owner |
| RD — Reconciliation decision | Responsibility boundary accepted; procedure OPEN | Coordinator decides | Coordinator decides within bounded invocation | Persistent Coordinator decides; delegate must not independently decide |
| C7 — Same-writer uncertain-append recovery | Same-writer responsibility accepted; caller/trigger/procedure OPEN and NOT AUTHORIZED | Same restriction | Same restriction | Same restriction; delegation does not grant another writer identity |
| C8 — Actual systemd identity attestation | PIDFD provenance/effective authorization not proven | Required | Required | Required; task delegation cannot replace actual identity evidence |
| C9 — Worker exit/crash and safe resume | Detection and process-absence proof not demonstrated | Required | Required | Required for both parent and delegated tasks, in addition to worker lifecycle |
| C10 — Durable pre-append serialization | No durable serialization point demonstrated | Required | Required across invocations | Required across requests and delegated tasks; parent memory/queue is insufficient |
| C11 — Evidence preservation/fail-closed behavior | Coordinator-level procedure not demonstrated | Required | Required | Required; task results must not become inferred success |
| C12 — Interrupted-allocation invariants | I-1/I-2 OPEN / NOT PROVEN | Required | Required | Required; Hybrid does not resolve allocation ordering |

C1–C3 remain foundational gaps. No topology may treat process availability, a trigger or delegation as a substitute for authenticated intake, durable attempt identity or UID-pool authority.

## 5. Model A — Persistent Coordinator

### 5.1 Operating form

One long-lived process hosts the Coordinator responsibility and manages launch/reconciliation work.

It can provide a continuous place for:
- request handling, if intake is assigned there;
- progress monitoring;
- outstanding-attempt discovery;
- reconciliation scheduling;
- dispatch and serialization coordination.

These are possible design roles, not demonstrated V3 capabilities.

### 5.2 Advantages

- One continuously available logical owner.
- No separate Coordinator invocation for each request.
- Natural location for ongoing monitoring and reconciliation scheduling.
- Potentially simpler visibility of queues and progress.
- Fewer process hand-off boundaries than the Hybrid model.

### 5.3 Costs and failure modes

- Requires a Coordinator-specific service lifecycle, restart/supervisor path and stall detection.
- In-memory queues, locks and deduplication are not durable.
- A restart must rediscover outstanding attempts from authoritative durable evidence.
- A live process may be stalled; service liveness is not proof of progress.
- A persistent process does not itself provide durable pre-append serialization.
- A persistent Coordinator must not become a second source of truth for UID or Ledger lifecycle facts.
- If the process also holds trusted-writer authority, its executable, configuration and lifetime become part of the OS security boundary. The Coordinator/writer relationship remains OPEN.

### 5.4 Current evidence verdict

`NOT DEMONSTRATED` in the searched V3 source scope.

No Coordinator service, Coordinator-specific restart configuration or durable outstanding-attempt discovery path was demonstrated. This is not a host-wide systemd absence claim.

## 6. Model B — On-Demand Coordinator

### 6.1 Operating form

A trusted trigger starts a Coordinator process for a launch or reconciliation task. The process performs the bounded work and exits.

No in-memory state is assumed to survive between invocations.

### 6.2 Advantages

- No permanently running Coordinator process.
- Process lifetime is bounded by the task.
- Smaller always-on process footprint.
- A clear invocation boundary if the trigger and request are authenticated and durable.
- Independent tasks can be isolated operationally, provided concurrency is safely controlled.

### 6.3 Costs and failure modes

- Requires a trusted invocation trigger and a defined trigger owner.
- Requires durable state outside the process.
- Interrupted work must be rediscovered and safely invoked again.
- Concurrent invocations may race before the Ledger append.
- Ledger uniqueness alone does not serialize earlier UID allocation or activation side effects.
- A missing trigger or scheduler event can strand outstanding work.
- Retry must distinguish committed, proven-absent and uncertain outcomes.
- The trigger/start path must not bypass the accepted writer and authority boundaries.

### 6.4 Current evidence verdict

`NOT DEMONSTRATED` in the searched V3 source scope.

No authenticated invocation path or Coordinator resumption mechanism was demonstrated. This is not a host-wide scheduler absence claim.

## 7. Model C — Hybrid Coordinator

### 7.1 Operating form

One persistent Coordinator remains the single logical owner of orchestration and reconciliation.

It dispatches bounded control tasks to short-lived processes when useful. A task may perform a defined operation, gather evidence or execute a permitted step, then return a structured result.

The persistent Coordinator remains responsible for:
- accepting or arranging trusted intake;
- establishing which attempt is being processed;
- deciding whether a task may be dispatched;
- tracking task progress;
- collecting authoritative evidence;
- classifying whole-attempt outcomes;
- making reconciliation decisions under ABORT-02;
- deciding whether another task is justified;
- ensuring that no retry or continuation is inferred from missing evidence.

A delegated task is not a second Coordinator.

### 7.2 Potential advantages

- Continuous lifecycle ownership and progress monitoring.
- Bounded process lifetime for selected control operations.
- A persistent place to detect stalled or abandoned tasks.
- Reduced dependence on long-running in-process operation state.
- Potential containment of task-specific failures.
- One logical reconciliation decision owner despite multiple execution processes.
- Ability to use the same execution framework for launch, observation hand-off or bounded reconciliation evidence collection, without creating a new authority.

These are architectural possibilities, not demonstrated capabilities.

### 7.3 Additional costs and failure modes

Hybrid has all material lifecycle requirements of the Persistent model and adds delegated-process concerns:

- Parent-service supervision and restart remain necessary.
- Dispatch and completion must be correlated to durable attempts.
- A task may complete while the parent is unavailable.
- The parent may crash after dispatch but before receiving the result.
- The parent may receive a result and crash before making the next durable transition.
- A task may be killed, duplicated or overlap with a retry.
- A persistent in-memory task registry is not durable evidence.
- A task result cannot replace evidence from the UID-pool authority, systemd/kernel, Access Ledger or E2.
- Delegated processes must not independently retry, reconcile, release/quarantine UIDs or mutate the Ledger under an unapproved identity.
- A child process may expand the trusted-writer attack surface if it receives writer credentials or executable authority.
- Process delegation can increase operational complexity without improving safety if it merely moves work across process boundaries.

### 7.4 Required design invariant

**One logical Coordinator owner; no independent delegated Coordinator.**

A delegated task must have:
- a bounded purpose and input contract;
- a unique correlation to the existing attempt context;
- explicit permitted operations;
- explicit prohibited operations;
- a terminal result that is evidence, not an authority decision;
- a defined timeout and interruption disposition;
- no independent durable source of truth.

The task must not create a second journal, independent marker, naming registry or competing Ledger/UID-pool lifecycle.

The process/credential mapping remains OPEN. If a delegated process performs Ledger mutation, it must do so under the same accepted trusted writer identity. This statement does not select or authorize a credential mechanism.

### 7.5 Current evidence verdict

`NOT DEMONSTRATED`.

The existing source does not demonstrate the persistent Coordinator, delegated task runner, trusted dispatch, durable task correlation, parent restart discovery or safe task completion protocol. Hybrid is a new candidate design, not an existing V3 capability.

## 8. Three-model comparison

| Criterion | Persistent | On-Demand | Hybrid |
|---|---|---|---|
| Logical Coordinator owners | One | One per bounded invocation, with one responsibility boundary | One persistent logical owner |
| Always-running control process | Yes | No | Yes |
| Short-lived delegated control processes | Optional, not inherent | The Coordinator itself is short-lived | Yes, by definition of this Hybrid candidate |
| Parent/supervisor lifecycle | Required | Trigger lifecycle required | Required |
| Durable attempt evidence | Required | Required | Required |
| Durable task correlation | Not applicable as a separate delegation layer | Invocation/attempt correlation required | Required for every delegated task |
| Discovery after restart | Required | Required | Required for attempts and delegated tasks |
| Pre-append serialization | Durable mechanism required | Durable mechanism required across invocations | Durable mechanism required across parent and task processes |
| Liveness | Service progress and stall detection | Trigger and invocation progress | Parent progress plus delegated-task progress |
| Reconciliation decision owner | Coordinator process | Coordinator invocation | Persistent logical Coordinator only |
| Additional process-boundary complexity | Lower | Invocation boundary | Highest of the three candidates |
| Current V3 feasibility | Not demonstrated | Not demonstrated | Not demonstrated |

This table is qualitative. It does not assign numerical scores or claim that a process boundary is inherently safer.

## 9. Failure-point comparison

| Failure scenario | Persistent | On-Demand | Hybrid |
|---|---|---|---|
| Request arrives while Coordinator unavailable | Service must recover and rediscover it | Trigger must start a valid invocation | Service must recover and rediscover it |
| Coordinator crashes before durable attempt evidence | In-memory state is insufficient | Invocation memory is lost | Parent and task memory are insufficient |
| Crash after UID lease but before systemd activation | Durable UID-pool evidence and discovery required | Same | Same; parent must discover lease and any task state from authoritative sources |
| Crash after systemd activation | Actual identity evidence and reconciliation required | Same | Same; parent must not infer task success |
| Task process exits but parent is alive | Not a separate boundary unless delegated tasks are added | Invocation ends; durable result required | Parent must verify task outcome from evidence |
| Parent crashes while task is running | Not applicable unless delegated tasks are added | Not applicable as separate parent | Task may outlive parent; restart must rediscover its real state |
| Parent crashes after task completion but before consuming result | Not applicable unless delegated tasks are added | Invocation result must be durable/recoverable | Task result must not exist only in parent memory or a second journal |
| Two launch requests overlap | Durable pre-append serialization required | Durable cross-invocation serialization required | Durable serialization across parent dispatch and task execution required |
| Ledger append becomes uncertain | Same-writer boundary; trigger/procedure OPEN | Same | Same; task delegation does not create recovery authority |
| Parent remains alive but stops progressing | Stall detection required | Invocation timeout/progress detection required | Parent stall plus task timeout/progress detection required |
| Worker exits or becomes unreachable | Safe process-absence proof and reconciliation required | Same | Same; control-task exit is not worker-absence proof |

No model may infer `PROVEN_ABSENT`, process absence, lease release eligibility or safe UID reuse from a timeout, missing heartbeat or process exit alone.

## 10. Comparative risk and complexity assessment

### 10.1 Persistent

Primary operational risk: a long-lived Coordinator that is alive but stalled, or that restarts without discovering unfinished attempts.

Primary complexity: service lifecycle, supervision, durable discovery and progress monitoring.

### 10.2 On-Demand

Primary operational risk: work that is never invoked again after interruption, or overlapping invocations that perform duplicate pre-append side effects.

Primary complexity: trusted trigger, durable invocation correlation, retries and cross-invocation serialization.

### 10.3 Hybrid

Primary operational risk: the persistent owner and delegated task processes disagree about whether a task started, completed or may safely be repeated.

Primary complexity: all Persistent requirements plus task dispatch, task identity, task lifecycle, result delivery, parent/task crash handling and privilege containment.

**Inference:** Hybrid is likely to have the highest process-orchestration complexity. It is justified only if bounded execution materially improves isolation, fault containment or operational control enough to offset those additional failure boundaries.

A Hybrid design that adds processes but retains all work in the parent, or that gives child processes independent decision authority, does not demonstrate such a benefit.

## 11. Conditional suitability

These are proposed evaluation criteria, not accepted requirements or owner decisions.

**Persistent is a suitable candidate if:**
- service supervision and restart are proven;
- durable outstanding-attempt discovery is proven;
- stall detection measures actual progress;
- durable pre-append serialization is established;
- one Coordinator remains the reconciliation owner.

**On-Demand is a suitable candidate if:**
- the trusted invocation source is proven;
- unfinished work is durably discoverable;
- missing and interrupted invocations are detected;
- concurrency is serialized before external side effects;
- retries are idempotent and evidence-based.

**Hybrid is a suitable candidate if:**
- the persistent parent is demonstrably the single logical Coordinator owner;
- delegated tasks have bounded contracts and no independent authority;
- parent and task interruption can be reconciled from existing authoritative evidence;
- task dispatch/completion cannot be lost in process memory;
- delegated operations do not create a second journal or source of truth;
- OS identity and writer permissions can be proven without expanding authority;
- the measured operational benefit exceeds the additional process-lifecycle complexity.

None of these condition sets is currently demonstrated.

## 12. Recommended technical evaluation

Do not select a topology yet. Evaluate the Hybrid candidate against the same failure scenarios as Persistent and On-Demand.

The next evidence package should answer:

1. **Logical ownership:** Can the persistent Coordinator remain the sole ABORT-02 responsibility owner while tasks execute in separate processes?
2. **Durable dispatch:** What existing authoritative evidence can correlate a delegated task with an attempt, without creating a second journal?
3. **Parent crash:** How does a restarted parent discover tasks that were dispatched but whose results were not consumed?
4. **Task crash:** How is a task distinguished as completed, failed, still running or uncertain?
5. **Idempotency:** How is duplicate task execution prevented before external side effects?
6. **Writer boundary:** Can all Ledger mutations, including any authorized uncertain-append recovery, remain under the same trusted writer identity?
7. **UID boundary:** Can delegated execution avoid UID-pool mutation and avoid inferring lease release from timeout or missing liveness?
8. **Liveness:** Can the system distinguish a live parent with no progress from a healthy idle parent, and a live task from a stalled task?
9. **Operational benefit:** Which concrete failure or isolation problem is solved by delegation that a Persistent Coordinator alone cannot solve?
10. **Complexity:** Does the Hybrid model reduce a measured risk, or merely add a process boundary?

The evaluation must not choose an implementation mechanism, credential model, UID-pool persistence design, recovery procedure or production path.

## 13. Recommendation

**Recommendation: include Hybrid as a serious D-02.A candidate, but do not select it yet.**

The current evidence does not establish a winner among the three models.

The Hybrid concept is architecturally coherent only in the constrained form described here: one persistent logical Coordinator owner with short-lived delegated control-task executors that have no independent authority.

The most important question is not whether Hybrid is possible. It is whether delegation provides a measurable safety or operational advantage over a single Persistent Coordinator without introducing a second lifecycle authority.

D-02.A remains `OPEN`.

## 14. Explicit non-decisions and non-authorization

This assessment does not decide:
- Persistent, On-Demand or Hybrid topology;
- whether the Coordinator and trusted Ledger writer are the same process;
- delegated process identity, UID, GID, groups, capabilities or credentials;
- intake owner or authentication mechanism;
- `launch_attempt_ref` generator or mapping to `launch_id`;
- UID allocator, range, namespace or persistence technology;
- I-1 versus I-2;
- systemd activation or helper mechanism;
- recovery trigger, caller or procedure;
- quarantine release policy;
- production Ledger path or permissions.

No source, DB, schema, UID, Ledger, systemd, permission, runtime or test changes are authorized.

No cleanup, release, quarantine, commit, push or production deployment is authorized.

**Statuses preserved:**
- D-02.A: `OPEN`
- E2-D04: `OPEN`
- G0-VAL-E2: `OPEN`
- G0: `OPEN`
- D6.6b: `NOT APPROVED`
- Implementation: `NOT AUTHORIZED`
- Production: `NOT APPROVED`
- Pre-start Ledger append: `NOT AUTHORIZED`
- Broker Draft 0.6 §3 `ExecStartPre=!`: `NOT ADOPTED`

## 15. Source basis and provenance

| # | Input | Version | SHA-256 |
|---|---|---|---|
| 1 | Production Deployment-Topology Decision Brief | Draft 0.2 | `13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d` |
| 2 | Coordinator Lifecycle Feasibility Adjudication | Draft 0.2 | `425c03bd9e85e9eda22e96aebb6a4144dcfea2e9d3f01eb15d7a3e58d117c63d` |
| 3 | Minimum Capability Boundary and Dependency Map | Draft 0.3 | `628a51dc83235cf90cc4be346becd3a0cdb74b8bf2ad142747a0064c4b36e3ea` |
| 4 | UID-Pool Authority Technical Feasibility Proposal | Draft 0.3 | `adb7003f05266c1d850c117802b594b73d4e2890d81371eb8ca87dc290779f4a` |
| 5 | Access Ledger Launch-Writer Integration Contract | Draft 2.4 | `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3` |
| 6 | UID Producer/Broker Invocation-Binding Contract — §§2 and 4 only; §3 NOT ADOPTED | Draft 0.6 | `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18e13066c79272e1733` |
| 7 | Master Continuity | R10.13 | `dded0835cc03b1ae3cc53c823ee8b43e8d41d3253db57a153d92c9dfc14cba7c` |
| 8 | Coordinator Topology Comparative Decision Assessment | Draft 0.2 | `ff4483b478c16e2024b8510007bf30cf267f9def831d6b09f4a566d9a7d05ae8` |
| 9 | C1–C3 Existing-Capability Audit | Draft 0.1 | `3fff1f61813f2a62cfe8c3a2cf6c530ee89c519de136e806f99b972a6c318c56` |
| 10 | Owner Decision Review — D-02.A Coordinator Lifecycle | Draft 0.5 | `a51da3b15fa1cead0caa9cbf1371660c16ac02145c2ce47af9d1f0fbcc4e26bd` |

**Provenance limitations:**
- The underlying source-inspection reports are bounded to `/home/lab/pishadow_v3`, HEAD `d0f4d1581f08df5c54cec14849de086327051f23`.
- `data_contract/ledger_v3.py`, `ledger_store.py` and `strict_json.py` were reported as untracked working-tree files; their current hashes were recorded, but no earlier hashes were available for comparison.
- Repository search findings are bounded to the stated patterns and exclusions. They are not host-wide absence claims.
- Host runtime, systemd runtime, DB and permissions were not inspected by the cited Coordinator lifecycle source audit.
- This assessment performs no new repository, runtime, database, permissions or test inspection.
- UID-Pool Draft 0.3 remains a proposal; its persistence design and I-1/I-2 are not approved or proven.
- Broker Contract Draft 0.6 §3 remains NOT ADOPTED.

## 16. Revision log

| Revision | Change |
|---|---|
| Draft 0.1 | Initial three-topology comparison. Hybrid defined as one persistent logical Coordinator owner plus bounded short-lived delegated control-task execution. |
| Unchanged | All accepted decisions, authority boundaries, open items, gates and non-authorization statuses. No topology selected. |

**Document status:** `PROPOSED / NOT APPROVED`. This is technical decision input only, not an owner decision, implementation approval or production authorization.