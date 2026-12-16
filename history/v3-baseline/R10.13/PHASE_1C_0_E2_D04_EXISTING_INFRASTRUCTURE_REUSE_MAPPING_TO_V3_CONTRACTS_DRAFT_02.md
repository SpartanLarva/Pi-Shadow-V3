# PHASE 1C-0 / E2-D04
# Existing Infrastructure Reuse Mapping to V3 Contracts — Draft 0.2

**Document:** Reuse Mapping Draft 0.2 — documentary correction of Draft 0.1 (Draft 0.1 was supplied as pasted text only and is not stored on Lab; no hash of it is available). Revision log §13.  
**Date:** 2026-12-14  
**Status:** ARCHITECTURAL RECOMMENDATION — PROPOSED / NOT APPROVED  
**Scope:** Lab / V2 / OS infrastructure mapped against V3 C1, C2, C3 and Coordinator lifecycle requirements  
**Implementation authorization:** NOT AUTHORIZED  
**Production authorization:** NOT AUTHORIZED

---

## 1. Executive recommendation

**Two layers are kept separate throughout this document:**

- **Evidence classification** — what the inspected evidence establishes (labels from the Existing Infrastructure Reuse Assessment Draft 0.1: `REUSABLE`, `ADAPTABLE`, `MISSING`, `NOT VERIFIED`, `INCOMPATIBLE`).
- **Policy recommendation** — what is recommended for V3 architecture. This is an architectural policy proposal that only the owner can adopt. It is not derived from the evidence alone.

### Recommended architecture policy (PROPOSED / NOT APPROVED)

**V3 should not inherit V2 application infrastructure by default.** The motivation (a cleanly governed architecture that does not carry forward unverified V2 behavior, persistence assumptions, retry semantics, identity handling or operational dependencies) is a rationale offered by this recommendation; no source document establishing it as an owner statement was located in the inputs of this draft.

Recommended reuse boundary:

1. **V2 collectors:** a *proposed* scoped exception, on an owner-stated basis only (see §4.1). Not an accepted decision.
2. **Other V2 application components:** recommended not to be reused in the V3 control plane (queues, queue guards, heartbeat implementation, dashboard API, worker lifecycle patterns, database-backed job management). The Assessment classified several of these `ADAPTABLE` as patterns; the "do not reuse" position is a policy overlay, not a finding that they are defective.
3. **OS platform facilities:** may be considered independently of V2; each requires assessment against the relevant V3 contract and demonstrated failure behavior before adoption.
4. **V3-specific capabilities:** to be designed around the accepted V3 contracts, not copied from a V2 implementation because it looks similar.

This recommendation does not silently change any accepted owner decision.

## 2. Evidence basis and limitations

Mapping basis: `Existing Infrastructure Reuse Assessment Draft 0.1`, dated 2026-12-14, SHA-256 `91dfee3627d50eab1a2cb976efa46f2c6e9cbf5285b9cb2e68d7bf1eff3f6250` (`PROPOSED / NOT APPROVED`). Also relied on: C1 OS Authorization Boundary Audit Draft 0.1 (`72909ab7234382e7079af1052b5f816dd351ad4b946b305f66acc1f781a5c53d`) and C1 Technical Feasibility Proposal Draft 0.2 (`886721672a67086b55b1154f6f3a6b162bbdd7d1fead1002f084b0104717923d`).

The Assessment established:

- V2 repository identity (`/home/lab/research_platform_v2`, HEAD `e56bcb22098434949c0a92e9f97aedfa14408a42`, clean) and source inventory.
- Actual callers for selected V2 components (heartbeat, queue claim, `queue_guard`, dashboard).
- Ten loaded `pishadow-*` service units on Lab: nine V2 services and the V3 `pishadow-v3-exchangeinfo` oneshot; and two timers: `pishadow-feature-builder.timer` (V2) and `pishadow-v3-exchangeinfo.timer` (V3).
- Active systemd supervision (`Restart=` on eight units, `NRestarts=0`, no watchdog) and observed service progress.
- V2 queue claim and attempt patterns in source; **no demonstrated runtime persistence or failure recovery**, because no DB query or fault test was performed.
- No V2 launch intake, UID allocator, or Coordinator-level reconciliation capability in the inspected scope.
- Dashboard API authentication and effective network protection not established.
- Some OS authorization configuration (sudoers, local polkit rules) unread; effective authorization `NOT VERIFIED`.

This document distinguishes source evidence (code/configuration exists), caller evidence (a component is invoked), runtime evidence (a process is observed running), persistence evidence (durable behavior demonstrated), and failure evidence (interruption, restart, duplicate execution and uncertain outcomes demonstrated safely). The first three do not imply the last two. In the Assessment the last two are not demonstrated for any V2 component.

## 3. Classification vocabulary

| Layer | Label | Meaning |
|---|---|---|
| Evidence | `REUSABLE` / `ADAPTABLE` / `MISSING` / `NOT VERIFIED` / `INCOMPATIBLE` | As defined in the Assessment |
| Policy | `RECOMMENDED SCOPED EXCEPTION` | Reuse proposed only within a stated responsibility and boundary |
| Policy | `PLATFORM ONLY` | A generic OS capability may be evaluated independently; no V2 application implementation is inherited |
| Policy | `REFERENCE ONLY` | Source of design observations; not a V3 dependency or implementation |
| Policy | `DO NOT REUSE (policy)` | Recommended not to be a V3 dependency. Where the evidence class is not `INCOMPATIBLE`, this is a policy position, not a finding of a known mismatch |
| Policy | `RETAIN AS V3 MATERIAL` | Existing V3 code kept as material; not production-called |
| Policy | `NO EXISTING CAPABILITY` | Corresponds to evidence class `MISSING` |

A component does not become reusable merely because it is active in V2.

## 4. Explicit V2 reuse boundary

### 4.1 Collectors — PROPOSED SCOPED EXCEPTION (evidence class: `NOT VERIFIED`)

The existing V2 data collectors are the only V2 application-layer component proposed for reuse.

**Basis and its limit.** The proposal rests on an owner statement that the collectors are clean. That statement is not recorded in any input document examined for this draft. The Assessment did not evaluate collector code, data contracts or output quality; it only observed collector services running and journal progress. That runtime observation is not an independent scientific or economic validation of collector output. The collectors' evidence class is therefore `NOT VERIFIED`. The exception is a recommendation, not an accepted decision.

**Scope is not yet defined.** "Collectors" must be enumerated before any reuse. The Assessment's running units include: `pishadow-collector`, `pishadow-collector-5m`, `pishadow-liquidations-ws`, `pishadow-quotes-ws`, and `pishadow-shadow-collector`. `shadow-collector` handles shadow trades and approved-evidence lookups; it is not evidently a market-data collector and would need a separate determination. V3 also already has its own `collectors/exchange_info_snapshot.py` (unit `pishadow-v3-exchangeinfo`, V3 repository). The relationship between V2 and V3 collectors is not established here.

**Internal dependency to resolve.** Collector sources reference the V2 heartbeat helper (grep matches in `collector_runner.py`), and `collector-5m` reads `/etc/pishadow/db.env` (V2 DB credentials file). The collectors thus depend on the V2 DB and helper infrastructure this document recommends not to reuse. Consumption of collector *outputs* (files/data) differs from reuse of collector *processes*; which is intended is `OPEN` and must be decided before the exception is applied.

Proposed permitted responsibility:

- collect external market/exchange data;
- produce their established data outputs;
- preserve existing collection behavior and lineage;
- remain separate from V3 launch authorization and production control.

The exception, if adopted, would not authorize:

- refactoring collector internals as part of E2-D04;
- importing V2 queue or retry behavior into V3;
- importing V2 heartbeat or worker-supervision code into V3;
- treating collector execution identity as launch authorization;
- allowing collectors to append to the Access Ledger;
- allowing collectors to allocate or release worker UIDs;
- changing collector data schemas or source-of-truth ownership without a separate contract review.

If V3 consumes collector-produced data, the existing data contract, producer identity, lineage, freshness and consumer behavior must be established. V3 must not silently create a second source of truth or recalculate upstream facts without a justified reason.

### 4.2 Other V2 application components

| V2 component | Assessment evidence and class | Policy recommendation |
|---|---|---|
| PostgreSQL work queues | Claim/attempt/expiry pattern in source; runtime persistence and failure behavior not demonstrated; evidence class `ADAPTABLE` (pattern) | `DO NOT REUSE (policy)` in V3 control plane |
| `queue_guard.py` | Six worker imports/callers in inspected source; exhaustion handling belongs to V2 work queues; `ADAPTABLE` (pattern) | `DO NOT REUSE (policy)` |
| V2 heartbeat helper | 22 importers, references from running services; DB writes `NOT VERIFIED`; `ADAPTABLE` | `DO NOT REUSE (policy)` as V3 liveness implementation |
| V2 dashboard API | Running HTTP API on `0.0.0.0:8090`; no authentication indicators in inspected source; effective network protection `NOT VERIFIED`; evidence class `INCOMPATIBLE` for C1 | `DO NOT REUSE (policy)` |
| V2 worker lifecycle patterns | V2 research-worker responsibilities and retry assumptions differ from the V3 launch lifecycle | `REFERENCE ONLY` |
| V2 DB schema as V3 pending-attempt store | Would introduce a second durable store beside the Access Ledger unless an explicit owner decision resolves it | `DO NOT REUSE (policy)` unless the owner resolves the second-store constraint |
| V2 retry/claim-expiry behavior | At-least-once re-claim can repeat external side effects (`INFERENCE` from source) | `DO NOT REUSE (policy)` for UID/systemd operations |

This is not a claim that every V2 component is defective. It is a recommendation not to make unverified V2 behavior a dependency of V3.

## 5. OS platform facilities — evaluate independently

OS capabilities are not V2 application infrastructure. Each requires its own evidence and contract review.

| OS facility | Current evidence | V3 mapping | Evidence class / policy |
|---|---|---|---|
| systemd service supervision and `Restart=` | Active on eight inspected units; `NRestarts=0` (behavior not exercised) | Potential support for a persistent Coordinator, if one is selected | `ADAPTABLE` / `PLATFORM ONLY` — not adopted |
| systemd timers | Two active timers (one V2, one V3) | Potential scheduling primitive; does not establish trusted request intake | `ADAPTABLE` / `PLATFORM ONLY` — not adopted |
| systemd watchdog | `WatchdogUSec=0` on inspected units | Potential liveness support | `NOT VERIFIED` for V3 requirements |
| Kernel peer credentials | Platform primitive identified | Potential requester identity input for C1 | `ADAPTABLE` / `PLATFORM ONLY` — no receiver or policy selected |
| D-Bus `EXTERNAL` | Generic authentication mechanism present | Potential transport/authentication primitive | `ADAPTABLE` / `PLATFORM ONLY` — no V3 policy selected |
| `DynamicUser=` | Present on unrelated system units | Possible UID-related mechanism | `NOT VERIFIED` against UID-pool lease requirements |
| subuid/subgid | Mapping exists for `lab` | No demonstrated correspondence to V3 per-invocation UID leases | `NOT VERIFIED` |
| sudoers and local polkit rules | Not readable by `lab`; not fully inspected | Could affect authorization boundary | `NOT VERIFIED` |

No OS mechanism is selected by this mapping. It does not select static, transient or template systemd units, a requester principal, a transport, a credential model or an authorization policy.

## 6. Mapping to V3 capability requirements

### 6.1 C1 — Trusted launch-request intake

**V3 requirement:** a trusted request boundary that identifies and authorizes the requester before launch side effects.

| Existing capability | Evidence class | Policy recommendation | Reason |
|---|---|---|---|
| V2 dashboard HTTP API | `INCOMPATIBLE` for C1 | `DO NOT REUSE (policy)` | Human Review API; not a kernel-authenticated launch-intake boundary; effective network protection unverified |
| V2 worker APIs or queues | `MISSING` as intake | `DO NOT REUSE (policy)` | They do not establish trusted requester identity |
| V3 pure validators (`prepare`, `registry_contract`, `access_policy.decide`) | `ADAPTABLE` | `RETAIN AS V3 MATERIAL` — not production-called | May support syntax/state validation; do not authenticate a requester |
| Kernel peer credentials | `ADAPTABLE` (primitive) | `PLATFORM ONLY` | No V3 receiver, principal or policy selected |
| D-Bus `EXTERNAL` | `ADAPTABLE` (primitive) | `PLATFORM ONLY` | Generic mechanism only |

**Conclusion:** C1 needs a V3-owned trusted intake boundary; the V2 dashboard should not be adapted into it. Requester identity, authorization policy and transport remain OPEN owner/technical decisions.

### 6.2 C2 — Durable attempt identity and correlation

**V3 requirement:** a durable identity for a launch attempt and provable correlation from request through process activation to systemd InvocationID and Ledger record.

| Existing capability | Evidence class | Policy recommendation | Reason |
|---|---|---|---|
| V2 queue row IDs | `ADAPTABLE` (pattern) | `REFERENCE ONLY` | A queue ID is not a V3 launch-attempt identity |
| V2 `claimed_by` token | `ADAPTABLE` (pattern) | `REFERENCE ONLY` | A work-claim token does not establish process or InvocationID identity |
| V2 `attempt_count` and expiry | `ADAPTABLE` (pattern) | `DO NOT REUSE (policy)` for external launch side effects | At-least-once re-claim can repeat side effects |
| V2 PostgreSQL queue as pending-attempt store | pattern only | `DO NOT REUSE (policy)` unless the owner resolves the second-store constraint | Conflicts with the no-second-journal constraint |
| Access Ledger | see below | Not changed by this mapping | Its authority and schema are not extended here |
| UID-pool lease record as pending-attempt anchor | `NOT VERIFIED`; PROPOSED / NOT PROVEN | Named in UID-Pool Draft 0.3 §4 as a possibility only | Permitted only if durability, uniqueness, lifecycle, lineage and crash-recovery properties are demonstrated |

**Access Ledger classification discrepancy (preserved, not resolved).** "The Access Ledger is the single scientific launch-authorization source" is a Proposal constraint `NOT APPROVED` in Brief Draft 0.2 §2, `OWNER-ACCEPTED` in UID-Pool Draft 0.3 §4 and in Coordinator Lifecycle Feasibility Adjudication Draft 0.2 §3, and not recorded as owner-accepted in Master R10.13. This mapping neither chooses a classification nor describes the Ledger as accepted authority.

**Conclusion:** C2 remains a missing V3 capability (`MISSING`). The UID-pool lease record is the candidate named by the accepted UID-pool scope, subject to technical proof; this mapping does not make it the only possible candidate and does not exclude other candidates that satisfy the accepted constraints. It must not become a second Access Ledger or a parallel naming registry. No V2 queue or database store is adopted.

### 6.3 C3 — UID allocation and lease lifecycle

**V3 requirement:** a dedicated authority for UID allocation and lease lifecycle, separate from scientific authorization and Access Ledger mutation.

| Existing capability | Evidence class | Policy recommendation | Reason |
|---|---|---|---|
| V2 account/UID handling | `MISSING` | `NO EXISTING CAPABILITY` | No V2 UID-pool authority or lease lifecycle in the inspected scope |
| Host UID allocation ranges | platform fact | — | Ranges do not constitute a lease authority |
| `DynamicUser=` | `NOT VERIFIED` | `PLATFORM ONLY` | No demonstrated durable lease, quarantine, non-reuse or recovery semantics matching HD-E2-09 |
| subuid/subgid mapping | `NOT VERIFIED` | `PLATFORM ONLY` | No demonstrated mapping to the accepted per-invocation UID-pool scope |
| V2 queue lease | `ADAPTABLE` (pattern) | `REFERENCE ONLY` | A work-claim lease is not a UID lease |

**Conclusion:** C3 requires a V3-specific UID-pool authority or a separately proven existing OS capability that satisfies the accepted contract. Current evidence does not establish such an existing capability.

Accepted scope preserved: UID-pool authority owns UID allocation and lease lifecycle; it does not mutate the Access Ledger; it does not authorize scientific launches; a lease record may anchor pending-attempt correlation only after technical proof; no second journal or naming registry is introduced.

### 6.4 Coordinator lifecycle and reconciliation

**V3 requirement:** one logical Coordinator responsibility for orchestration, failure classification, reconciliation and safe resumption.

| Existing capability | Evidence class | Policy recommendation | Reason |
|---|---|---|---|
| systemd `Restart=` configuration on Lab services | `ADAPTABLE` (platform) | `PLATFORM ONLY` | A platform supervision facility, not a V2 Coordinator implementation |
| Lab timers (`feature-builder` V2; `v3-exchangeinfo` V3) | `ADAPTABLE` (platform) | `PLATFORM ONLY` | Scheduling does not prove trusted triggering or safe recovery |
| V2 heartbeat implementation | `ADAPTABLE` (pattern) | `DO NOT REUSE (policy)` | DB-backed implementation and persistence behavior not established for V3 |
| V2 queue/worker lifecycle | `ADAPTABLE` (pattern) | `DO NOT REUSE (policy)` | Does not establish V3 launch-attempt reconciliation |
| V2 queue expiry/re-claim | `ADAPTABLE` (pattern) | `DO NOT REUSE (policy)` for launch operations | Does not preserve uncertain external outcomes |
| V3 Ledger `recover_uncertain()` | `NOT VERIFIED` (code exists; untracked; no production caller) | Responsibility preserved | Same trusted writer identity; trigger and procedure OPEN and NOT AUTHORIZED |
| Coordinator-level reconciliation | `MISSING` | `NO EXISTING CAPABILITY` | No complete V3 implementation or proven existing V2 capability |

**Conclusion:** a new supervision layer should not be built merely to reproduce systemd. systemd restart is not Coordinator reconciliation; the two are separate responsibilities. The Coordinator retains orchestration and failure reconciliation. E2 remains a read-only observer within its accepted scope. UID-pool authority records UID lease lifecycle. Access Ledger mutation remains with its trusted writer.

## 7. Contract invariants that reuse must not violate

1. No second journal, independent marker or naming registry.
2. The Access Ledger's role is as defined by its accepted contracts; the documentary classification discrepancy in §6.2 is preserved and not resolved here.
3. UID-pool authority does not mutate the Access Ledger.
4. UID alone is not authorization.
5. Broker authorization principal remains `(unit, InvocationID)`.
6. E2 remains read-only within its accepted scope: the independent E2 read-only gate is accepted as part of ORDER-04; the wider E2 design is `PROPOSED / NOT APPROVED` in Brief Draft 0.2 §2, while Adjudication Draft 0.2 §3 labels the ORDER-04 gate `OWNER-ACCEPTED`. The discrepancy is preserved.
7. `recover_uncertain()` remains the responsibility of the same trusted writer identity; trigger and procedure are not authorized by this mapping.
8. ORDER-04 Option A remains event ordering only. It does not approve a systemd mechanism, directive or credential model.
9. UNIT-IDENTITY-03 Option A and UNIT-SCOPE-05 Option B remain unchanged.
10. D-02.A remains OPEN. No Coordinator topology is selected here.
11. Human Approval remains the only production gate.
12. No automated research, validation, Factory, Shadow or monetization result can independently authorize production deployment.

## 8. What this mapping explicitly rejects

- Copying V2 queue code into V3 because it already has claim tokens and expiry.
- Using V2 PostgreSQL as a pending-launch journal without resolving the second-store constraint.
- Treating a running V2 service as proof of crash-safe behavior.
- Treating `Restart=` as proof of Coordinator recovery.
- Treating V2 heartbeat semantics as proof of V3 liveness and persistence.
- Treating `DynamicUser=` as an established UID-pool lease implementation.
- Reusing the V2 dashboard as a trusted launch interface.
- Treating generic kernel or D-Bus facilities as an already implemented V3 authorization boundary.
- Importing V2 worker lifecycle assumptions into the V3 scientific or production-control path.

## 9. Responsibility and dependency relationships (not a sequence)

The following lists responsibilities and the dependencies recorded in accepted or proposed documents. It is not an implementation sequence, process model, component split or approved deployment topology. It does not decide whether C1, C2 or C3 are separate components, nor where they run (D-02.A, D-02.B, D-02.C, D-03 remain OPEN).

- **C1** (trusted intake): OS requester authentication and request admission. Missing.
- **C2** (pending-attempt identity and correlation): if a UID-pool lease record is used as the anchor, C2 depends on C3, and neither is demonstrated.
- **C3** (UID allocation and lease lifecycle): missing; no Ledger mutation or scientific authorization.
- **Coordinator:** owns orchestration and failure reconciliation (HD-E2-D04-ABORT-02, responsibility boundary only) and consults systemd/OS facilities, E2 read-only observation and the Access Ledger trusted-writer boundary.
- **V2 collector outputs** (if the proposal in §4.1 is adopted) are upstream data only; how V3 evidence consumption relates to launch intake is not decided here.

No V2 queue, heartbeat, dashboard or worker manager is proposed for the V3 launch-control path.

## 10. Recommended work order (recommendation only; creates no gate)

This is a suggested order of evidence and contract work. It is not a precondition, gate or approval criterion, and it does not constrain the owner's ability to decide at any time.

1. Define what "V2 collectors" means (§4.1) and decide whether process reuse or output consumption is intended.
2. Keep V2 queue, heartbeat, dashboard and worker lifecycle out of V3, as a policy recommendation pending owner decision.
3. Treat OS primitives as independent candidates, not inherited V2 architecture.
4. Keep C1 requester principal, transport and authorization policy OPEN.
5. Treat the C2 pending-attempt persistence question as unresolved; the UID-pool lease-anchor properties are an open technical question.
6. Treat C3 as a V3-specific authority unless an existing OS capability is demonstrated to satisfy the contract.
7. Keep D-02.A OPEN; do not select a Coordinator topology from this mapping.
8. This document performs no operations of any kind.

Any narrowly scoped implementation proposal would be a separate, separately authorized document.

## 11. Status and non-authorization

This mapping is an architectural recommendation. It is not an owner decision, implementation specification or production approval.

| Item | Status |
|---|---|
| V2 collectors as scoped reuse exception | PROPOSED — owner-stated basis not recorded; evidence class `NOT VERIFIED` |
| Other V2 application infrastructure in V3 control plane | DO NOT REUSE — policy recommendation |
| OS platform facilities | Independent assessment required |
| C1 | OPEN |
| C2 | OPEN |
| C3 | OPEN |
| D-02.A | OPEN |
| E2-D04 | OPEN |
| G0-VAL-E2 | OPEN |
| G0 | OPEN |
| D6.6b | NOT APPROVED |
| Implementation | NOT AUTHORIZED |
| Production | NOT APPROVED |
| Pre-start Ledger append | NOT AUTHORIZED |
| Broker Draft 0.6 §3 | NOT ADOPTED |

No source, configuration, database, service, UID, permission or production state is changed or authorized by this document.

## 12. Source basis

| # | Input | Version | SHA-256 |
|---|---|---|---|
| 1 | Existing Infrastructure Reuse Assessment | Draft 0.1 | `91dfee3627d50eab1a2cb976efa46f2c6e9cbf5285b9cb2e68d7bf1eff3f6250` |
| 2 | C1 OS Authorization Boundary Audit | Draft 0.1 | `72909ab7234382e7079af1052b5f816dd351ad4b946b305f66acc1f781a5c53d` |
| 3 | C1 Trusted Launch Intake Technical Feasibility Proposal | Draft 0.2 | `886721672a67086b55b1154f6f3a6b162bbdd7d1fead1002f084b0104717923d` |
| 4 | UID-Pool Authority Technical Feasibility Proposal | Draft 0.3 (§4) | `adb7003f05266c1d850c117802b594b73d4e2890d81371eb8ca87dc290779f4a` |
| 5 | Coordinator Lifecycle Feasibility Adjudication | Draft 0.2 (§3) | `425c03bd9e85e9eda22e96aebb6a4144dcfea2e9d3f01eb15d7a3e58d117c63d` |
| 6 | Production Deployment-Topology Decision Brief | Draft 0.2 (§2) | `13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d` |
| 7 | Master Continuity | R10.13 | `dded0835cc03b1ae3cc53c823ee8b43e8d41d3253db57a153d92c9dfc14cba7c` |

Inputs 4 and 5 exist only in the Claude working copy, not on Lab. Inputs 1–3, 6 and 7 are on Lab. All are `PROPOSED / NOT APPROVED` technical or documentary inputs except Master R10.13, whose recorded owner decisions are preserved.

## 13. Revision log (Draft 0.1 → Draft 0.2)

| Item | Where applied |
|---|---|
| M-1 collector exception: owner-stated basis not recorded; evidence class `NOT VERIFIED`; "collectors" scope undefined; V3 own collector noted; collector dependence on V2 heartbeat helper and DB credentials file recorded; "accepted candidate" wording removed | §1, §4.1, §11 |
| M-2 evidence classification separated from policy recommendation; `DO NOT REUSE` redefined as a policy label; Assessment classifications (`ADAPTABLE` patterns) shown alongside; motivation marked as unsourced rationale | §1, §3, §4.2, §6 |
| M-3 Access Ledger "accepted authority" wording removed; three-source classification discrepancy recorded; E2 invariant scoped to accepted scope with the Brief/Adjudication discrepancy | §6.2, §7 items 2 and 6 |
| M-4 lease-anchor exclusivity removed ("only permitted candidate"); diagram replaced by a non-sequential responsibility/dependency list | §6.2, §9 |
| M-5 conditional deferral wording replaced by a work order stated not to be a gate | §10 |
| M-6 timers/services ownership corrected (nine V2 services plus the V3 exchangeInfo oneshot; one V2 and one V3 timer) | §2, §5, §6.4 |
| Minor: classification vocabulary completed and used consistently; "V2 account/UID handling" reclassified `MISSING`; Source basis with SHA-256 added; operations wording | §3, §6.3, §10, §12 |
| Unchanged | Reuse boundary in outline; OS-facility treatment; V2 queue/heartbeat/dashboard policy recommendation; all accepted decisions, gates and non-authorization statuses; D-02.A OPEN; no topology, principal, transport or policy selected |

---

**Document status:** PROPOSED / NOT APPROVED — architectural reuse recommendation and contract mapping only.