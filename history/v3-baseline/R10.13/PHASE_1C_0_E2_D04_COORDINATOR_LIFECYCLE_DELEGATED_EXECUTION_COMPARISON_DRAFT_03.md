# PHASE 1C-0 / E2-D04
# Coordinator Lifecycle — Persistent, On-Demand and Delegated-Execution Comparison

**Draft 0.3 — DOCUMENT-ONLY TECHNICAL COMPARISON — PROPOSED / NOT APPROVED**

**Baseline:** Draft 0.2 (`PHASE_1C_0_E2_D04_COORDINATOR_THREE_TOPOLOGY_FEASIBILITY_COMPARISON_DRAFT_02.md`, SHA-256 `7b68b4ba0e2fda469e6308f887eb7e940def30dd7caf237eb8c72b4f18632687`, 39,389 B), preserved unchanged. Draft 0.1 SHA-256 `1282fd60b8254ad4ac364d7ac234eee1a46328bfc68ae1ef97528e486dd013a5`. Revision log §16. This draft is a terminological and classification correction only. The arrangement labelled "Hybrid" in Draft 0.1 and "H" in Draft 0.2 is renamed "Persistent Coordinator with delegated execution" (label A-D) and is not a separate lifecycle topology or a D-02.A owner option. The classification is documentary and does not approve the delegated-execution architecture.

**Decision domain:** D-02.A — Coordinator lifecycle/deployment model  
**Date:** 2026-12-14  
**Status:** Technical assessment input — no topology selected  
**Purpose:** Compare the Persistent Coordinator, the On-Demand Coordinator and the Persistent Coordinator with delegated execution against the existing C1–C12 and RD capability boundary.

---

## 1. Executive conclusion

The existing evidence does not demonstrate a complete, safe V3 launch lifecycle for either the Persistent or On-Demand Coordinator model.

Delegated execution is assessed as an execution arrangement of the Persistent Coordinator, not as a separate Coordinator lifecycle topology or a new D-02.A owner option.

**Persistent Coordinator with delegated execution (A-D)** — one persistent logical Coordinator responsibility owner and a continuously running Coordinator, with bounded control-task execution delegated to short-lived processes.

The delegated-execution arrangement is not defined as multiple independent Coordinators. The persistent Coordinator remains the sole logical owner of orchestration and failure-reconciliation decisions under HD-E2-D04-ABORT-02. Short-lived processes may execute bounded delegated tasks, but do not acquire independent lifecycle, reconciliation, Ledger or UID-pool authority.

This distinction is essential. If short-lived processes independently accept launch requests, decide recovery, maintain their own durable attempt state or mutate authoritative resources outside the accepted boundaries, the arrangement becomes a multi-Coordinator design and is not the arrangement assessed here.

**Current technical conclusion:**

- Persistent Coordinator: NOT DEMONSTRATED.
- On-Demand Coordinator: NOT DEMONSTRATED.
- Persistent Coordinator with delegated execution: NOT DEMONSTRATED; an execution arrangement requiring additional proof. No advantage of delegation is demonstrated.

Delegated execution may provide a useful separation between continuous lifecycle ownership and bounded execution. It also introduces a second process-lifecycle boundary and therefore additional supervision, dispatch, completion, timeout and crash-reconciliation requirements.

No topology is selected by this document. D-02.A remains OPEN.

## 2. Scope and terminology

### 2.1 Three execution arrangements

**A — Persistent Coordinator**

One long-lived process hosts the Coordinator responsibility. It receives or coordinates requests, owns orchestration and reconciliation, and manages outstanding work.

Whether it also performs the trusted Ledger-writer operation is not decided.

**B — On-Demand Coordinator**

A trusted trigger starts a Coordinator process for a bounded launch or reconciliation task. The process performs the relevant work and exits. Durable evidence outside the process must support discovery and resumption.

**A-D — Persistent Coordinator with delegated execution**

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

The accepted ABORT-02 boundary concerns one trusted Coordinator responsibility owner and is a responsibility boundary only. `Inference`: it does not by itself prescribe that all work must execute in one operating-system process; this is an interpretation, not an accepted decision.

For this comparison:
- one logical Coordinator responsibility owner is required in every model, including On-Demand, where the single responsibility is carried across invocations by durable evidence and no invocation is a separate authority;
- process delegation is a possible execution arrangement;
- process delegation does not transfer source-of-truth ownership;
- responsibility ownership is not determined by process count; OS-level privilege attaches to process identity, which remains OPEN.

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

### 2.4 Relationship to the D-02.A owner options

Brief Draft 0.2 §4 defines D-02.A as a choice between a persistent V3 control service and an on-demand launch coordinator process. These remain the existing owner choices. Owner Decision Review Draft 0.5 offers Options A, B and C (keep OPEN); Option C — Keep OPEN is unchanged. This document adds no owner option.

Persistent Coordinator with delegated execution is a possible variant of the Persistent Coordinator (Persistent already allows delegation as "optional, not inherent", §8). It does not change the Coordinator lifecycle, which is persistent; it concerns an execution arrangement for bounded tasks. It requires a separate technical and scope assessment. Delegating pre-start or launch steps overlaps the D-02.B, D-02.C and D-03 domains, which this document does not decide.

## 3. Authority and safety boundaries to be preserved

All three execution arrangements must preserve these boundaries, each as classified by its source. Rows whose source classification differs between documents are marked and are not resolved here.

| Domain | Required boundary |
|---|---|
| Coordinator | One logical responsibility owner for orchestration and failure reconciliation under HD-E2-D04-ABORT-02 |
| UID-pool authority | Owns UID allocation and lease lifecycle; no Access Ledger mutation or scientific launch authorization |
| Access Ledger | Existing scientific launch authorization and durable launch facts remain within the Ledger authority boundary. Classification differs by source: Brief Draft 0.2 §2 `Proposal constraint / NOT APPROVED`; UID-Pool Draft 0.3 §4 and Adjudication Draft 0.2 §3 `OWNER-ACCEPTED`. Not resolved here (Owner Decision Review Draft 0.5 §4) |
| systemd/kernel | Source of actual worker execution identity |
| E2 | The independent read-only E2 gate is accepted as part of the ORDER-04 event order. The wider E2 observer/design (including "no cleanup, termination, lifecycle mutation or recovery authority") is `PROPOSED / NOT APPROVED` per Brief Draft 0.2 §2, while Adjudication Draft 0.2 §3 labels the read-only observer `OWNER-ACCEPTED (ORDER-04 gate)`. Not resolved here (Owner Decision Review Draft 0.5 §4); ORDER-04 is not expanded into approval of the wider E2 design |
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

| Capability | Current evidence/status | Persistent | On-Demand | Persistent with delegated execution |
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
| C9 — Worker exit/crash and safe resume | Detection and process-absence proof not demonstrated | Required | Required | Required for the worker. Parent and delegated-task crash handling are C4/C5 requirements plus the delegated-execution-specific requirements below, not C9 |
| C10 — Durable pre-append serialization | No durable serialization point demonstrated | Required | Required across invocations | Required across requests and delegated tasks; parent memory/queue is insufficient |
| C11 — Evidence preservation/fail-closed behavior | Coordinator-level procedure not demonstrated | Required | Required | Required; task results must not become inferred success |
| C12 — Interrupted-allocation invariants | I-1/I-2 OPEN / NOT PROVEN | Required | Required | Required; delegated execution does not resolve allocation ordering |

**Delegated-execution-specific requirements outside C1–C12** (`Inference`; not accepted requirements): task dispatch contract; task identity and correlation; result delivery; task timeout and supervision; privilege containment of delegated processes. None is demonstrated. See §7.4 for the durable-correlation question.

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
- Fewer process hand-off boundaries than the Persistent Coordinator with delegated execution.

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

## 7. Model A-D — Persistent Coordinator with delegated execution

### 7.1 Operating form

One persistent Coordinator remains the single logical owner of orchestration and reconciliation.

It dispatches bounded control tasks to short-lived processes when useful. A task may perform a Coordinator-specified bounded operation drawn from an enumerated permitted set, then return a structured result. The permitted set is not defined in this document. Any state-changing operation in it requires its own identity and authority mapping (D-02.B, D-02.C, D-03), which is OPEN. A task does not choose its own operations.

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
- Ability to use the same execution framework for observation hand-off or bounded evidence collection, without creating a new authority. Delegation of launch or pre-start steps overlaps D-02.B/D-02.C and is not assessed here.

These are architectural possibilities, not demonstrated capabilities. Some listed benefits (for example detecting stalled tasks, or containing task-specific failures) exist only because delegated tasks are introduced; none is shown to be specific to delegation or to exceed what a single Persistent Coordinator provides.

### 7.3 Additional costs and failure modes

The Persistent Coordinator with delegated execution has all material lifecycle requirements of the Persistent model and adds delegated-process concerns:

- Parent-service supervision and restart remain necessary.
- Dispatch and completion must be correlated to durable attempts.
- A task may complete while the parent is unavailable.
- The parent may crash after dispatch but before receiving the result.
- The parent may receive a result and crash before making the next durable transition.
- A task may be killed, duplicated or overlap with a retry.
- A persistent in-memory task registry is not durable evidence.
- A task result cannot replace evidence from the UID-pool authority, systemd/kernel, Access Ledger or E2.
- A delegated process must not, on its own initiative, retry, resume, reconcile, classify whole-attempt outcomes, release or quarantine a UID, invoke `recover_uncertain()` or mutate the Ledger. Whether the Coordinator may delegate the execution of any such operation is OPEN: the recovery trigger and procedure are NOT AUTHORIZED, and the writer and credential mapping is OPEN.
- A child process may expand the trusted-writer attack surface if it receives writer credentials or executable authority.
- Process delegation can increase operational complexity without improving safety if it merely moves work across process boundaries.

### 7.4 Required design invariant

**One logical Coordinator owner; no independent delegated Coordinator.**

A delegated task must have:
- a bounded purpose and input contract;
- a unique correlation to the existing attempt context;
- explicit permitted operations;
- explicit prohibited operations;
- a terminal result that is evidence, not an authority decision (where an operation creates authoritative state in an owning authority, the authoritative record is the one created there, not the task result, and the Coordinator must not infer success from the task result alone);
- a defined timeout and interruption disposition;
- no independent durable source of truth.

The task must not create a second journal, independent marker, naming registry or competing Ledger/UID-pool lifecycle.

The process/credential mapping remains OPEN (D-02.C, D-03). Whether the Coordinator and the trusted writer are one process or separate contexts under the same principal, and whether any delegated process may execute a Ledger mutation, are not decided here. A Ledger mutation, wherever executed, is an act of the one trusted writer principal and creates authoritative Ledger state; it is not "evidence only", and a delegated process must not hold the decision whether to append. This statement does not select or authorize a credential mechanism.

**Durable task-correlation question (OPEN).** Restart discovery of dispatched tasks (§12 items 2–3) requires some durable evidence of dispatch, while §7.4 forbids a separate task journal, independent marker or registry. The C1–C3 Existing-Capability Audit Draft 0.1 found no existing V3 store that records attempts or dispatches before systemd activation. Therefore either (a) dispatch correlation can be carried by an existing authority (UID-pool lease anchor, Ledger, systemd) — `NOT PROVEN`; or (b) a new durable structure would be needed — a new design and owner decision, not proposed or authorized here; or (c) correlation is not durable, in which case parent-crash scenarios cannot be resolved from evidence. This comparison assumes none of (a)–(c).

### 7.5 Current evidence verdict

`NOT DEMONSTRATED`.

In the searched V3 source scope, the existing source does not demonstrate the persistent Coordinator, delegated task runner, trusted dispatch, durable task correlation, parent restart discovery or safe task completion protocol. Delegated execution is a new candidate arrangement, not an existing V3 capability.

## 8. Three-arrangement comparison

| Criterion | Persistent | On-Demand | Persistent with delegated execution |
|---|---|---|---|
| Logical Coordinator responsibility owners | One | One responsibility across invocations; no invocation is a separate authority (same requirement as for the Persistent Coordinator with delegated execution) | One persistent logical owner |
| Always-running control process | Yes | No | Yes |
| Short-lived delegated control processes | Optional, not inherent | The Coordinator itself is short-lived | Yes, by definition of this arrangement |
| Parent/supervisor lifecycle | Required | Trigger lifecycle required | Required |
| Durable attempt evidence | Required | Required | Required |
| Durable task correlation | Not applicable as a separate delegation layer | Invocation/attempt correlation required | Required for every delegated task |
| Discovery after restart | Required | Required | Required for attempts and delegated tasks |
| Pre-append serialization | Durable mechanism required | Durable mechanism required across invocations | Durable mechanism required across parent and task processes |
| Liveness | Service progress and stall detection | Trigger and invocation progress | Parent progress plus delegated-task progress |
| Reconciliation decision owner | Coordinator process | Coordinator invocation | Persistent logical Coordinator only |
| Additional process-boundary complexity | Lower | Invocation boundary | Highest of the three arrangements |
| Current V3 feasibility | Not demonstrated | Not demonstrated | Not demonstrated |

This table is qualitative. It does not assign numerical scores or claim that a process boundary is inherently safer.

## 9. Failure-point comparison

| Failure scenario | Persistent | On-Demand | Persistent with delegated execution |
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

### 9.1 Scenario dispositions for the Persistent Coordinator with delegated execution

For each scenario: the evidence needed to classify it, what may not be inferred, and the disposition within this assessment. These are evidence and fail-closed statements, not recovery procedures; every mechanism and procedure is OPEN or NOT PROVEN. Common fact from the accepted ORDER-04 order: worker `ExecStart` follows the durable Ledger append, so a failure before that append does not by itself mean a worker executed; pre-append UID and unit side effects may still exist.

| # | Scenario | Evidence needed | May not be inferred | Disposition |
|---|---|---|---|---|
| 1 | Parent crashes before dispatch | Durable attempt evidence in an owning authority (C2/C4 `NOT PROVEN`) | That no side effect occurred, or that the attempt may be retried | Unresolved until discovered from durable evidence; Coordinator decides after restart |
| 2 | Parent crashes immediately after dispatch | Effects of the task in owning authorities (UID-pool, systemd, Ledger) | That the task did not start or did not complete | Unresolved; no re-dispatch on absence of a record |
| 3 | Task runs while the parent is unavailable | The task's effects in owning authorities | That its result is accepted or reconciled | Result is evidence only; classification waits for the Coordinator. The task's timeout and interruption disposition (§7.4) must not itself be a decision |
| 4 | Task completes, parent does not receive the result | Evidence in the owning authority | Success or failure from a missing result | Uncertain unless the owning authority proves the outcome |
| 5 | Parent receives the result and crashes before reconciliation | A result that survives the parent only if durable (§7.4 question) | That the result was consumed or accepted | Result is evidence, not a decision; if it was not durable it is lost and the attempt is unresolved |
| 6 | Task is killed and a duplicate task is requested | The killed task's partial effects; pre-effect duplicate prevention (C10 `NOT PROVEN`) | That the kill left no effects, or that a duplicate is safe | No duplicate dispatch on a kill or timeout alone; unresolved |
| 7 | Parent restarts while the original task may still be active | Process-absence proof (C9 `NOT DEMONSTRATED`) | That the task is gone | No second task for the same attempt until the first task's state is established from evidence |
| 8 | Two launch requests dispatch overlapping tasks | Durable pre-append serialization (C10 `NOT PROVEN`) | That Ledger uniqueness serializes earlier UID or activation effects (it applies at append) | Not safe on the evidence available; requirement stays open |
| 9 | Ledger append becomes uncertain | Append-level state (`LedgerDegraded`; `load_state` fails closed while the marker exists; `ledger_store.py` 156–157 per Adjudication Draft 0.2) | Outcome from a task report | Fail closed; same trusted writer; recovery trigger and procedure NOT AUTHORIZED; a task does not retry or recover |
| 10 | Parent alive but stalled while a task is active | Evidence of progress, not liveness | Failure or health from a missing heartbeat | Unresolved; no release or retry from absence of progress; stall-detection mechanism NOT PROVEN |

For Persistent and On-Demand, scenarios 8–10 apply as written (without delegated tasks); scenarios 2–7 apply only if delegation is added.

## 10. Comparative risk and complexity assessment

### 10.1 Persistent

Primary operational risk: a long-lived Coordinator that is alive but stalled, or that restarts without discovering unfinished attempts.

Primary complexity: service lifecycle, supervision, durable discovery and progress monitoring.

### 10.2 On-Demand

Primary operational risk: work that is never invoked again after interruption, or overlapping invocations that perform duplicate pre-append side effects.

Primary complexity: trusted trigger, durable invocation correlation, retries and cross-invocation serialization.

### 10.3 Persistent Coordinator with delegated execution

Primary operational risk: the persistent owner and delegated task processes disagree about whether a task started, completed or may safely be repeated.

Primary complexity: all Persistent requirements plus task dispatch, task identity, task lifecycle, result delivery, parent/task crash handling and privilege containment.

**Inference:** The Persistent Coordinator with delegated execution is likely to have the highest process-orchestration complexity. It is justified only if bounded execution materially improves isolation, fault containment or operational control enough to offset those additional failure boundaries.

A delegated-execution design that adds processes but retains all work in the parent, or that gives child processes independent decision authority, does not demonstrate such a benefit.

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

**Persistent Coordinator with delegated execution is a suitable arrangement if:**
- the persistent parent is demonstrably the single logical Coordinator owner;
- delegated tasks have bounded contracts and no independent authority;
- parent and task interruption can be reconciled from authoritative evidence whose existence is demonstrated (§7.4 durable-correlation question);
- task dispatch/completion cannot be lost in process memory;
- delegated operations do not create a second journal or source of truth;
- OS identity and writer permissions can be proven without expanding authority;
- the measured operational benefit exceeds the additional process-lifecycle complexity.

None of these condition sets is currently demonstrated.

## 12. Recommended technical evaluation

Do not select a topology yet. Evaluate the delegated-execution arrangement against the same failure scenarios as Persistent and On-Demand.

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
10. **Complexity:** Does delegated execution reduce a measured risk, or merely add a process boundary?

The evaluation must not choose an implementation mechanism, credential model, UID-pool persistence design, recovery procedure or production path.

## 13. Recommendation

**Recommendation: no topology is selected. Delegated execution is assessed as an execution arrangement of the Persistent Coordinator, not as a new D-02.A owner option, and is not an approved architecture. It requires a separate technical and scope assessment.**

The current evidence does not establish a winner among the three arrangements, and no advantage of delegation is demonstrated.

Whether delegated execution is coherent with the single-owner boundary of ABORT-02 is the open question in §12 item 1. It could be coherent only if the constraints in §7.4 hold: one persistent logical Coordinator owner with short-lived delegated control-task executors that have no independent authority. That is not demonstrated.

The most important question is not whether delegation is possible. It is whether delegation provides a measurable safety or operational advantage over a single Persistent Coordinator without introducing a second lifecycle authority.

All technical and operational unknowns remain `OPEN` or `NOT PROVEN`.

D-02.A remains `OPEN`.

## 14. Explicit non-decisions and non-authorization

This assessment does not decide:
- Persistent or On-Demand Coordinator lifecycle, or the use of delegated execution;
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
| 6 | UID Producer/Broker Invocation-Binding Contract — §§2 and 4 only; §3 NOT ADOPTED | Draft 0.6 | `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18d13066c79272e1733` |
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
- The Broker Contract hash `…52e18e13066c…` given in the review request and in Draft 0.1 does not match the file; the Lab-verified `…52e18d13066c…` is used.
- Statement classes: owner-accepted boundaries are limited to those marked as such in §3; "Inference", "candidate" and "proposed" mark architectural inference; "NOT DEMONSTRATED" and "NOT PROVEN" mark unproven candidate behaviour. Source-verified facts are limited to those cited from the C1–C3 Audit and the Adjudication. No host or runtime fact is verified here, and none of the findings was independently re-verified at runtime.

## 16. Revision log

| Revision | Change |
|---|---|
| Draft 0.1 | Initial three-topology comparison. Hybrid defined as one persistent logical Coordinator owner plus bounded short-lived delegated control-task execution. |
| Draft 0.2 | Corrective revision after adversarial review. Hybrid relabelled H; §2.4 added (relationship to D-02.A options, Hybrid versus Persistent, overlap with D-02.B/C and D-03); §3 reclassified "to be preserved, as classified by each source" with Ledger and wider-E2 discrepancies marked; §7.1, §7.3, §7.4 delegated-authority wording tightened (no independent retry, resume, classification, UID release, `recover_uncertain()` or Ledger mutation; Ledger mutation not "evidence only"); durable task-correlation question added; §8 On-Demand owner cell aligned; §9.1 ten-scenario dispositions added; §4 C9 corrected and Hybrid-specific requirements listed; §7.2 benefits qualified; §7.5 scope qualifier; §13 wording; §15 Broker hash corrected to `…52e18d13066c…` and statement classes added. |
| Draft 0.3 | Terminological and classification correction only. Title changed to "Coordinator Lifecycle — Persistent, On-Demand and Delegated-Execution Comparison". The arrangement formerly called Hybrid (Draft 0.1) and "H" (Draft 0.2) is now "Persistent Coordinator with delegated execution" (label A-D); the "third model" wording is replaced by the statement that delegated execution is an execution arrangement of the Persistent Coordinator, not a separate lifecycle topology or a new D-02.A owner option. §2.4 restates the existing owner choices (Persistent and On-Demand from Brief Draft 0.2; Option C — Keep OPEN from Owner Decision Review Draft 0.5) and that delegated execution needs a separate technical and scope assessment. §13 recommendation restated without topology selection or advantage claim. Table headers and wording of the third column updated. No change to C1–C12, RD, §9.1 dispositions, the durable task-correlation question, source hashes or any authority boundary. |
| Unchanged | All accepted decisions, authority boundaries, open items, gates and non-authorization statuses. No topology selected. D-02.A `OPEN`. |

**Document status:** `PROPOSED / NOT APPROVED`. This is technical decision input only, not an owner decision, implementation approval or production authorization.