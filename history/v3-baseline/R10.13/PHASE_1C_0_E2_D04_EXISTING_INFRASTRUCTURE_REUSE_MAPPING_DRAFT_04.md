# PHASE 1C-0 / E2-D04
# Existing Infrastructure Reuse Mapping — Draft 0.4

**Document:** Reuse Mapping Draft 0.4 — documentary correction of Draft 0.3 (`PHASE_1C_0_E2_D04_EXISTING_INFRASTRUCTURE_REUSE_MAPPING_DRAFT_03.md`, 37,010 bytes, SHA-256 `3de03ce0b88dc84aed3dd2dd480c89db509fa19f9efc175cee0a88ad567a43cd`, preserved unchanged). Draft 0.3 was itself a correction of Draft 0.2 (`PHASE_1C_0_E2_D04_EXISTING_INFRASTRUCTURE_REUSE_MAPPING_TO_V3_CONTRACTS_DRAFT_02.md`, SHA-256 `0e52e671864faf3e1ff1015cf52a5fc819b5e4d2b2183a22a333c24693bf5aff`, preserved unchanged). Revision log §14.  
**Date:** 2026-12-14  
**Status:** ARCHITECTURAL RECOMMENDATION — PROPOSED / NOT APPROVED  
**Scope:** Existing Lab / V2 / OS assets evaluated against V3 C1, C2, C3 and Coordinator lifecycle requirements  
**Execution mode:** DOCUMENT-ONLY. No inspection, command or operation beyond reading the input documents and writing this file.  
**Implementation authorization:** NOT AUTHORIZED  
**Production authorization:** NOT AUTHORIZED

---

## 1. Principle and recommendation

### 1.1 Owner clarification (OWNER-REPORTED)

The following was supplied as the owner's explicit clarification in the 2026-12-14 task text for this revision. It is **not recorded** in Master Continuity R10.13 or in any other source document supplied to this draft (see §2).

1. `[OWNER-REPORTED]` The existing V2 collectors were left running to preserve market information.
2. `[OWNER-REPORTED]` The owner believes they have probably been cleaned of known problems; the owner does not claim they are error-free or permanently suitable for V3.
3. `[OWNER-REPORTED]` Collectors may be retained, improved, refactored, replaced or redesigned according to V3 requirements.
4. `[OWNER-REPORTED]` The same applies to the existing PostgreSQL database and its tables. They are currently an operational data foundation, but their schema is not an architectural constraint for V3; V3 may reuse, extend, normalize, redesign or replace structures when justified.
5. `[OWNER-REPORTED]` The owner does not grant blanket approval to preserve V2 collectors, database structures or other components unchanged.

### 1.2 Architectural principle

**V2 is an existing operational asset and an evidence source, not an architectural constraint for V3.** V3 requirements and V3 data contracts determine the target design. Existing components are candidates for reuse, adaptation, improvement, replacement or non-adoption.

Consequences stated in this document:

- No V2 asset is approved for preservation as it is. No V2 asset is excluded merely because it is V2.
- Collectors are **not** a mandatory or sole exception. They are existing operational data producers, evaluated by the same model as every other asset (§4).
- The current database and schema are **not** a predetermined V3 foundation and **not** a constraint on V3.
- V2 queue, claim, retry, heartbeat and control-plane mechanisms are **not inferred to be imported** into V3, and are **not inferred to be defective** because their V3 suitability has not been demonstrated.
- OS facilities are assessed independently of V2 application architecture (§6).

### 1.3 Two layers kept separate

- **Evidence classification** — what inspected evidence establishes (labels from Existing Infrastructure Reuse Assessment Draft 0.1: `REUSABLE`, `ADAPTABLE`, `MISSING`, `NOT VERIFIED`, `INCOMPATIBLE`).
- **Architecture policy recommendation** — what is recommended for V3. It is a proposal only the owner can adopt and is not derived from evidence alone.

This recommendation does not silently change any accepted owner decision, authorization boundary or gate status.

---

## 2. Evidence basis and limitations

Mapping basis: `Existing Infrastructure Reuse Assessment Draft 0.1` (2026-12-14, SHA-256 `91dfee3627d50eab1a2cb976efa46f2c6e9cbf5285b9cb2e68d7bf1eff3f6250`, `PROPOSED / NOT APPROVED`). Also relied on: C1 OS Authorization Boundary Audit Draft 0.1 and C1 Technical Feasibility Proposal Draft 0.2 (hashes in §13).

`[SOURCE-VERIFIED]` by the Assessment (read-only source, configuration and runtime inspection):

- V2 repository identity (`/home/lab/research_platform_v2`, HEAD `e56bcb22098434949c0a92e9f97aedfa14408a42`, clean) and source inventory.
- Callers for selected V2 components (heartbeat helper, queue claim, `queue_guard`, dashboard).
- Ten loaded `pishadow-*` service units on Lab (nine V2 services and the V3 `pishadow-v3-exchangeinfo` oneshot) and two timers (`pishadow-feature-builder.timer`, V2; `pishadow-v3-exchangeinfo.timer`, V3).
- systemd supervision (`Restart=` on eight units, `NRestarts=0`, no watchdog) and journal progress for the units that were sampled.
- V2 queue claim/attempt patterns in source.
- No V2 launch intake, UID allocator or Coordinator-level reconciliation capability in the inspected scope.
- Dashboard API on `0.0.0.0:8090` with no authentication indicators in inspected source.

`[NOT VERIFIED]` / not established by any input of this draft:

- **No database query was performed.** Schema, table contents, constraints, volumes, data quality and persistence behavior of the existing PostgreSQL database were not inspected. Statements about the database in this document are limited to what source code shows and to the owner-reported statement in §1.1.
- **No data-quality evidence** for collectors or any table was gathered: no completeness, accuracy, freshness or lineage check.
- Runtime journal progress was sampled only for `pishadow-collector.service` among the collector units; `collector-5m`, `liquidations-ws` and `quotes-ws` were loaded but not journal-sampled.
- No fault, restart, duplicate-execution or uncertain-outcome test was run on any V2 component.
- Effective dashboard network protection; sudoers and local polkit rules (unreadable); effective OS authorization.

Authority notes:

- Master R10.13 §1 (line 42): V2 is "a legacy/shared runtime and source of lessons, not an architecture to copy automatically". Master lines 1378–1379 state that V2 findings are not to be treated as V3 implementation evidence, and the owner's R7.7 confirmation (line 1386) is that UID identity/provisioning and the trusted launcher "must be V3-owned, not sourced from V2 or an unnamed external allocator". These are preserved. They are compatible with §1.2: V2 findings here are evidence about the existing V2 assets themselves, not proof that any V3 design works.
- The V2 inspection behind the Assessment was performed under an explicit task, not as an unrequested search (Master lines 1376–1379 restrict unrequested V2 searches).
- `[UNRESOLVED]` Whether and how the owner clarification in §1.1 is to be recorded in an authority document is for the owner and the team. This draft does not modify Master R10.13.

Evidence kinds are kept distinct: source evidence (code exists), caller evidence (a component is invoked), runtime evidence (a process is observed running), persistence evidence (durable behavior demonstrated) and failure evidence (interruption, restart, duplicate execution and uncertain outcomes demonstrated safely). The first three do not imply the last two; neither of the last two is demonstrated for any V2 component.

---

## 3. Classification vocabulary and status tags

### 3.1 Statement status tags

| Tag | Meaning |
|---|---|
| `[OWNER-REPORTED]` | Attributed to the owner in the task text for this revision; not recorded in an authority document supplied here |
| `[SOURCE-VERIFIED]` | Established by the Assessment's read-only source/configuration/runtime inspection |
| `[PROPOSED]` | Recommendation of this document; not an owner decision |
| `[UNRESOLVED]` | Open question, owner decision or documentary discrepancy preserved, not resolved here |
| `[NOT VERIFIED]` | No evidence in the inputs of this draft |
| `OWNER-ACCEPTED` | An owner decision explicitly accepted by the owner and recorded as such in a source document. The source document's own approval status remains unchanged; this tag does not elevate a proposed document to an approved authority document. |

### 3.2 Evidence classes (Assessment labels)

`REUSABLE` / `ADAPTABLE` / `MISSING` / `NOT VERIFIED` / `INCOMPATIBLE`, as defined in the Assessment.

### 3.3 Policy labels

| Label | Meaning |
|---|---|
| `EVALUATE` | Candidate for reuse, adaptation, improvement, refactoring, replacement, redesign or non-adoption; no outcome selected |
| `PLATFORM ONLY` | A generic OS capability assessable independently; no V2 application implementation inherited |
| `REFERENCE ONLY` | Source of design observations; not a V3 dependency |
| `NOT ADOPTED (no import inferred)` | Not recommended as a V3 control-plane dependency on current evidence. This is not a finding of a defect or known mismatch unless the evidence class is `INCOMPATIBLE` |
| `RETAIN AS V3 MATERIAL` | Existing V3 code kept as material; not production-called |
| `NO EXISTING CAPABILITY` | Corresponds to evidence class `MISSING` |

A component does not become reusable merely because it is active in V2, and does not become unsuitable merely because it is unvalidated.

---

## 4. Evaluation model

### 4.1 Questions asked of every existing asset

For each asset the following are assessed. This document records what the inputs allow; where evidence is absent the answer is `[NOT VERIFIED]`, not a negative finding.

1. What V3 actually requires of it (from V3 contracts and data contracts).
2. What the asset demonstrably does.
3. Its real callers, producers and consumers.
4. Data quality, completeness, accuracy and lineage, where applicable.
5. Reliability, persistence and failure behavior.
6. Security and authorization boundaries.
7. Whether it should be reused, adapted, improved, replaced or left unadopted.

No component-level solution is prescribed before the relevant evidence and V3 requirements have been evaluated.

### 4.2 Five distinctions kept apart

| Dimension | What it establishes | What it does not establish |
|---|---|---|
| Existing operational use | The asset is currently running or used | Quality, correctness or V3 suitability |
| Source-verified technical behavior | What source/config shows and what was observed read-only | Data quality, failure behavior or suitability |
| Data-quality evidence | Completeness, accuracy, freshness, lineage of produced data | Technical design suitability |
| V3 suitability | Fit with V3 requirements and contracts | Authorization to adopt |
| Owner authorization to adopt or change | A decision recorded by the owner | Anything inferred from the other four |

### 4.3 Asset register

| Asset | Existing operational use | Source-verified behavior | Data-quality evidence | V3 suitability | Owner authorization |
|---|---|---|---|---|---|
| V2 collectors (§5.1) | Left running to preserve market information `[OWNER-REPORTED]` | Services observed running; journal progress sampled for `pishadow-collector` only; `collector_runner.py` references the V2 heartbeat helper `[SOURCE-VERIFIED]` | None established `[NOT VERIFIED]`; owner believes probably cleaned of known problems, not claimed error-free `[OWNER-REPORTED]` | `[NOT VERIFIED]` against V3 data contracts | None for preservation as is; improve / refactor / replace / redesign permitted as options `[OWNER-REPORTED]`; none selected |
| PostgreSQL database, tables, schemas (§5.2) | Operational data foundation `[OWNER-REPORTED]` | Source shows DB-backed queues and heartbeat writes `[SOURCE-VERIFIED]`; schema and contents not inspected | None `[NOT VERIFIED]` | `[NOT VERIFIED]`; schema is not a V3 constraint `[OWNER-REPORTED]` | None for preservation as is; reuse / extend / normalize / redesign / replace permitted as options `[OWNER-REPORTED]` |
| Queue claim / attempt / expiry; `queue_guard` (§5.3) | Used by V2 workers `[SOURCE-VERIFIED]` | `FOR UPDATE SKIP LOCKED` claim, `claimed_by`, `claim_expires`, `attempt_count`, exhaustion after five attempts `[SOURCE-VERIFIED]`; runtime persistence and failure behavior not demonstrated | n/a | `[NOT VERIFIED]` for V3 launch control | None |
| V2 heartbeat helper (§5.3) | Used by V2 services (22 importers) `[SOURCE-VERIFIED]` | DB write behavior not exercised | n/a | `[NOT VERIFIED]` as V3 liveness | None |
| V2 dashboard API (§5.4) | Running on `0.0.0.0:8090` with POST approve/reject endpoints `[SOURCE-VERIFIED]` | No authentication indicators in inspected source; effective protection `[NOT VERIFIED]` | n/a | `INCOMPATIBLE` for the C1 role | None |
| Existing V3 validators and Ledger code | Callers are tests and measurement only `[SOURCE-VERIFIED]` | Pure validation logic; do not authenticate a requester | n/a | `ADAPTABLE` | None for production use |
| OS facilities (§6) | Platform facilities on Lab | Per §6 | n/a | Per §6 | None |

---

## 5. Treatment of V2 assets

### 5.1 Collectors — existing operational data producers (`EVALUATE`)

**Characterization.** The V2 collectors are existing operational data producers retained to avoid information loss `[OWNER-REPORTED]`. The owner's confidence is reported, not a quality guarantee: no blanket quality guarantee and no reuse approval is made or implied by this document. Their evidence class is `NOT VERIFIED` for V3 suitability: the Assessment did not evaluate collector code, data contracts or output quality; it only observed services running and journal progress for part of them. Runtime observation is not scientific, economic or data-quality validation.

**Options available to evaluation.** `[OWNER-REPORTED]` Collectors may be retained, improved, refactored, replaced or redesigned when V3 requirements justify it. None of these outcomes is selected here. Any change is separate work that this document does not authorize.

**Scope is not yet defined `[UNRESOLVED]`.** "Collectors" must be enumerated before any outcome is evaluated. Units named in the Assessment include `pishadow-collector`, `pishadow-collector-5m`, `pishadow-liquidations-ws`, `pishadow-quotes-ws` and `pishadow-shadow-collector`. `shadow-collector` handles shadow trades and approved-evidence lookups; whether it is a market-data collector needs a separate determination. V3 already has `collectors/exchange_info_snapshot.py` (unit `pishadow-v3-exchangeinfo`); how V2 and V3 collectors relate is not established.

**Dependencies to evaluate `[SOURCE-VERIFIED]` / `[UNRESOLVED]`.** `collector_runner.py` references the V2 heartbeat helper (grep matches). Collector processes may therefore depend on V2 helper and database infrastructure. Whether an evaluation concerns collector *processes*, collector *code* or collector *outputs* is `[UNRESOLVED]`; the distinction matters for each dependency. The Assessment records `/etc/pishadow/db.env` as the V2 database credentials file; this draft makes no statement about which units use it.

**Responsibility boundaries that follow from V3 contracts and are preserved.** Whatever happens to the collectors, collector execution identity is not launch authorization, collectors do not append to the Access Ledger, and collectors do not allocate or release worker UIDs. Collectors remain separate from V3 launch authorization and production control. These restate accepted V3 boundaries; they are not restrictions on improving or replacing collectors.

**Data consumption criteria.** If V3 consumes collector-produced data, the evaluation covers the existing data contract, producer identity, lineage, freshness and consumer behavior, so that V3 does not silently create a second source of truth or recompute upstream facts without justification. Data-contract changes follow the existing contract authority rules; this document creates no new gate.

### 5.2 PostgreSQL, tables, schemas and persistence structures (`EVALUATE`)

The same evaluation model (§4) applies. `[OWNER-REPORTED]` The database is an operational data foundation; its schema is not an architectural constraint; V3 may reuse, extend, normalize, redesign or replace structures when justified; there is no blanket approval to preserve structures unchanged.

- No database evidence exists in the inputs (§2): no schema, constraint, volume, lineage or data-quality inspection. Suitability is `[NOT VERIFIED]`, neither confirmed nor refuted.
- Existing tables are neither a predetermined V3 foundation nor excluded from V3. Evaluation needs V3 data contracts as the target and inspection of the real producers and consumers of each structure.
- **Separate accepted constraint `[UNRESOLVED]` as to resolution.** UID-Pool Draft 0.3 §4 records no second journal, per-attempt marker or naming registry beside the Access Ledger. Using existing V2 queue tables as a V3 pending-attempt store would introduce a second durable store unless the owner resolves that constraint. This is a constraint on *that role*, not a finding about PostgreSQL or the existing schema in general.

### 5.3 Queue, claim, retry, heartbeat and control-plane mechanisms

- `[SOURCE-VERIFIED]` Source shows the claim/expiry/attempt pattern, `queue_guard` exhaustion handling and the heartbeat helper, and shows who calls them.
- `[NOT VERIFIED]` Runtime persistence and failure behavior were not demonstrated (no DB query, no fault test). This is lack of evidence, not a defect finding.
- `[PROPOSED]` Policy: `NOT ADOPTED (no import inferred)` for the V3 launch-control path. Nothing in this document infers that these mechanisms should be imported into V3. Nothing in it infers that they are defective: the Assessment classified them `ADAPTABLE` (patterns).
- `INFERENCE` from source: at-least-once re-claim can repeat external side effects; this is a V3-suitability concern for UID/systemd operations, to be tested against V3 requirements if the owner wishes to evaluate adaptation.
- The same mechanisms in their existing V2 role are outside this document's scope.

### 5.4 V2 dashboard API

`[SOURCE-VERIFIED]` Human Review API on `0.0.0.0:8090`; no authentication indicators in inspected source; effective protection `[NOT VERIFIED]`. Evidence class `INCOMPATIBLE` for C1 (not a kernel-authenticated launch-intake boundary). Policy: `NOT ADOPTED (no import inferred)` as C1 intake. This does not assess its other roles.

---

## 6. OS platform facilities — assessed independently

OS capabilities are not V2 application infrastructure and are not conflated with it. Each needs its own evidence and contract review. `DynamicUser=` versus a static pool remains OPEN (Master R10.13 lines 1376–1377).

| OS facility | Current evidence | V3 mapping | Evidence class / policy |
|---|---|---|---|
| systemd supervision and `Restart=` | Active on eight inspected units; `NRestarts=0` (not exercised) | Potential support if a persistent lifecycle is ever selected (D-02.A OPEN) | `ADAPTABLE` / `PLATFORM ONLY` — not adopted |
| systemd timers | Two active timers (one V2, one V3) | Potential scheduling primitive; does not establish trusted intake | `ADAPTABLE` / `PLATFORM ONLY` — not adopted |
| systemd watchdog | `WatchdogUSec=0` on inspected units | Potential liveness support | `NOT VERIFIED` |
| Kernel peer credentials | Platform primitive identified | Potential requester identity input for C1 | `ADAPTABLE` / `PLATFORM ONLY` — no receiver or policy selected |
| D-Bus `EXTERNAL` | Generic authentication mechanism present | Potential transport/authentication primitive | `ADAPTABLE` / `PLATFORM ONLY` — no V3 policy selected |
| `DynamicUser=` | Present on unrelated system units | Possible UID-related mechanism | `NOT VERIFIED` against UID-pool lease requirements |
| subuid/subgid | Mapping exists for `lab` | No demonstrated correspondence to per-invocation UID leases | `NOT VERIFIED` |
| sudoers and local polkit rules | Not readable by `lab`; not fully inspected | Could affect the authorization boundary | `NOT VERIFIED` |

No OS mechanism is selected. This mapping does not select static, transient or template units, a requester principal, a transport, a credential model or an authorization policy, and does not claim a generic facility satisfies a V3 requirement.

---

## 7. Mapping to V3 capability requirements

### 7.1 C1 — Trusted launch-request intake

**V3 requirement:** a trusted request boundary that identifies and authorizes the requester before launch side effects.

| Existing capability | Evidence class | Policy | Reason |
|---|---|---|---|
| V2 dashboard HTTP API | `INCOMPATIBLE` for C1 | `NOT ADOPTED (no import inferred)` | Human Review API, no kernel-authenticated boundary; protection unverified |
| V2 queues as intake | `MISSING` as intake | `NOT ADOPTED (no import inferred)` | Do not establish trusted requester identity; the Assessment found no V2 worker request interface |
| V3 pure validators (`prepare`, `registry_contract`, `access_policy.decide`) | `ADAPTABLE` | `RETAIN AS V3 MATERIAL` — not production-called | Syntax/state validation; do not authenticate a requester |
| Kernel peer credentials | `ADAPTABLE` (primitive) | `PLATFORM ONLY` | No V3 receiver, principal or policy selected |
| D-Bus `EXTERNAL` | `ADAPTABLE` (primitive) | `PLATFORM ONLY` | Generic mechanism only |

**Conclusion:** C1 needs a V3-owned trusted intake boundary. Requester identity, authorization policy and transport remain OPEN.

### 7.2 C2 — Durable attempt identity and correlation

**V3 requirement:** a durable identity for a launch attempt and provable correlation from request through process activation to systemd InvocationID and Ledger record.

| Existing capability | Evidence class | Policy | Reason |
|---|---|---|---|
| V2 queue row IDs | `ADAPTABLE` (pattern) | `REFERENCE ONLY` | A queue ID is not a launch-attempt identity |
| V2 `claimed_by` token | `ADAPTABLE` (pattern) | `REFERENCE ONLY` | A work-claim token does not establish process or InvocationID identity |
| V2 `attempt_count` and expiry | `ADAPTABLE` (pattern) | `NOT ADOPTED (no import inferred)` for external launch side effects | At-least-once re-claim can repeat side effects (`INFERENCE`) |
| V2 PostgreSQL queue tables as pending-attempt store | pattern only | `NOT ADOPTED (no import inferred)` unless the owner resolves the second-store constraint | See §5.2 |
| Access Ledger | see below | Not changed by this mapping | Authority and schema not extended here |
| UID-pool lease record as pending-attempt anchor | `NOT VERIFIED`; mechanism `PROPOSED / NOT PROVEN` | Conditional permission only | UID-Pool Draft 0.3 §4 records that a lease record may serve as the anchor only if technically proven (`OWNER-ACCEPTED` as a conditional permission); existing producer not assumed |

**Access Ledger classification discrepancy (preserved, not resolved) `[UNRESOLVED]`.** "The Access Ledger is the single scientific launch-authorization source" is a Proposal constraint `NOT APPROVED` in Brief Draft 0.2 §2, `OWNER-ACCEPTED` in UID-Pool Draft 0.3 §4 and in Adjudication Draft 0.2 §3, and not recorded as owner-accepted in Master R10.13. This mapping neither chooses a classification nor describes the Ledger as accepted authority.

**Conclusion:** C2 remains `MISSING` as a V3 capability. The lease record is a candidate named by the accepted UID-pool scope, subject to technical proof; this mapping does not make it the only candidate and does not exclude others satisfying the accepted constraints. It must not become a second Access Ledger or parallel naming registry. No V2 queue or database store is adopted for this role, and none is excluded for other roles.

### 7.3 C3 — UID allocation and lease lifecycle

**V3 requirement:** an authority for UID allocation and lease lifecycle, separate from scientific authorization and Access Ledger mutation.

| Existing capability | Evidence class | Policy | Reason |
|---|---|---|---|
| V2 account/UID handling | `MISSING` | `NO EXISTING CAPABILITY` | No V2 UID-pool authority or lease lifecycle in the inspected scope |
| Host UID allocation ranges | platform fact | — | Ranges are not a lease authority |
| `DynamicUser=` | `NOT VERIFIED` | `PLATFORM ONLY` | No demonstrated durable lease, quarantine, non-reuse or recovery semantics matching HD-E2-09 |
| subuid/subgid mapping | `NOT VERIFIED` | `PLATFORM ONLY` | No demonstrated mapping to the accepted per-invocation scope |
| V2 queue lease | `ADAPTABLE` (pattern) | `REFERENCE ONLY` | A work-claim lease is not a UID lease |

**Conclusion:** C3 requires a V3-owned UID-pool authority or a separately proven existing OS capability satisfying the accepted contract (static pool versus `DynamicUser` remains OPEN). Current evidence does not establish such a capability. Accepted scope preserved: UID-pool authority owns UID allocation and lease lifecycle; does not mutate the Access Ledger; does not authorize scientific launches; no second journal or naming registry.

### 7.4 Coordinator lifecycle and reconciliation

**V3 requirement:** one logical Coordinator responsibility for orchestration, failure classification, reconciliation and safe resumption.

| Existing capability | Evidence class | Policy | Reason |
|---|---|---|---|
| systemd `Restart=` on Lab services | `ADAPTABLE` (platform) | `PLATFORM ONLY` | Platform supervision facility, not a Coordinator implementation |
| Lab timers | `ADAPTABLE` (platform) | `PLATFORM ONLY` | Scheduling does not prove trusted triggering or safe recovery |
| V2 heartbeat helper | `ADAPTABLE` (pattern) | `NOT ADOPTED (no import inferred)` | DB-backed behavior and persistence not established for V3; not a defect finding |
| V2 queue/worker lifecycle | `ADAPTABLE` (pattern) | `NOT ADOPTED (no import inferred)` | Does not establish V3 launch-attempt reconciliation |
| V2 queue expiry/re-claim | `ADAPTABLE` (pattern) | `NOT ADOPTED (no import inferred)` for launch operations | Does not preserve uncertain external outcomes |
| V3 Ledger `recover_uncertain()` | `NOT VERIFIED` (code exists, untracked, no production caller) | Responsibility preserved | Same trusted writer identity; trigger and procedure OPEN and NOT AUTHORIZED |
| Coordinator-level reconciliation | `MISSING` | `NO EXISTING CAPABILITY` | No complete V3 implementation or proven existing capability |

**Conclusion:** systemd supervision, liveness detection, Coordinator orchestration, reconciliation, UID-pool transitions and Ledger mutation are separate responsibilities. `Restart=` is not Coordinator reconciliation. E2 remains a read-only observer within its accepted scope.

---

## 8. Preserved decisions, discrepancies and invariants

Accepted decisions (unchanged, not mine to alter): HD-E2-09; HD-E2-D04-RUNNING-01; HD-E2-D04-ABORT-02 (responsibility boundary only); HD-E2-D04-UNIT-IDENTITY-03 Option A; HD-E2-D04-ORDER-04 Option A (event ordering only); HD-E2-D04-UNIT-SCOPE-05 Option B; OS-level Access Ledger sole-writer requirement; same-writer `recover_uncertain()` responsibility (trigger and procedure OPEN, NOT AUTHORIZED); UID-pool authority scope (UID-Pool Draft 0.3 §4).

Invariants reuse must not violate:

1. No second journal, independent marker or naming registry.
2. The Access Ledger's role is as defined by its accepted contracts; the classification discrepancy in §7.2 is preserved and not resolved.
3. UID-pool authority does not mutate the Access Ledger.
4. UID alone is not authorization.
5. Broker authorization principal remains `(unit, InvocationID)`.
6. E2 remains read-only within its accepted scope: the independent E2 read-only gate is accepted as part of ORDER-04; the wider E2 design is `PROPOSED / NOT APPROVED` in Brief Draft 0.2 §2 while Adjudication Draft 0.2 §3 labels the ORDER-04 gate `OWNER-ACCEPTED`. The discrepancy is preserved `[UNRESOLVED]`.
7. The OS-level Access Ledger sole-writer requirement remains `OWNER-ACCEPTED`; `recover_uncertain()` remains the responsibility of the same trusted writer identity.
8. ORDER-04 Option A remains event ordering only; it approves no systemd mechanism, directive or credential model.
9. UNIT-IDENTITY-03 Option A and UNIT-SCOPE-05 Option B remain unchanged.
10. HD-E2-01…08 remain OPEN; Per-Class Draft 0.12 remains NOT APPROVED.
11. D-02.A remains OPEN; no Coordinator topology is selected here.
12. Human Approval remains the only production gate; no automated result can independently authorize production deployment.

---

## 9. What this mapping does not conclude

- It does not conclude that any V2 collector, table, queue or helper must be preserved unchanged, nor that any must be replaced.
- It does not treat a running V2 service as proof of correct data, crash safety or V3 suitability.
- It does not treat the existing database or schema as a V3 foundation or as a constraint.
- It does not infer that V2 queue, claim, retry, heartbeat or control-plane mechanisms should be imported into V3, or that they are defective.
- It does not treat `Restart=` as Coordinator recovery, or `DynamicUser=` as a UID-pool lease implementation.
- It does not treat the V2 dashboard as a trusted launch interface.
- It does not treat generic kernel or D-Bus facilities as an implemented V3 authorization boundary.
- It does not resolve any documentary discrepancy or owner decision.

---

## 10. Responsibility and dependency relationships (not a sequence)

This lists responsibilities and recorded dependencies. It is not an implementation sequence, process model, component split or deployment topology. It does not decide whether C1, C2 or C3 are separate components or where they run (D-02.A, D-02.B, D-02.C, D-03 remain OPEN).

- **C1:** requester authentication and request admission. Missing.
- **C2:** if a UID-pool lease record is used as the anchor, C2 depends on C3; neither is demonstrated.
- **C3:** missing; no Ledger mutation or scientific authorization.
- **Coordinator:** orchestration and failure reconciliation (ABORT-02, responsibility boundary only); consults OS facilities, E2 read-only observation and the Access Ledger trusted-writer boundary.
- **Collector outputs and existing database structures:** existing operational data producers and stores, evaluated per §4. How V3 data consumption relates to launch intake is not decided here.

---

## 11. Recommended work order (recommendation only; creates no gate)

A suggested order of evidence and contract work. It is not a precondition, gate or approval criterion and does not constrain the owner's ability to decide at any time.

1. Enumerate the collectors and the structures each produces or consumes, and state what V3 data contracts require of them.
2. Apply the §4 evaluation model to each existing asset, including collectors and database structures, using the evidence kinds in §2; select no outcome before the evidence exists.
3. Treat OS facilities as independent candidates, not inherited V2 architecture.
4. Keep C1 requester principal, transport and authorization policy OPEN.
5. Treat C2 pending-attempt persistence, including the second-store question, as unresolved and for the owner.
6. Treat C3 as a V3-owned authority unless an existing OS capability is demonstrated to satisfy the contract.
7. Keep D-02.A OPEN; select no topology.

Any evidence gathering (for example database or collector data-quality inspection) and any implementation proposal would be separate, separately authorized work.

---

## 12. Status and non-authorization

This mapping is an architectural recommendation. It is not an owner decision, implementation specification or production approval.

| Item | Status |
|---|---|
| V2 collectors | EVALUATE; no preservation approval; evidence class `NOT VERIFIED`; options per §1.1 `[OWNER-REPORTED]` |
| PostgreSQL / schema | EVALUATE; not a V3 constraint `[OWNER-REPORTED]`; no database evidence |
| V2 queue / heartbeat / retry / control plane | NOT ADOPTED (no import inferred); no defect finding |
| OS platform facilities | Independent assessment required |
| C1 | OPEN |
| C2 | OPEN |
| C3 | OPEN |
| D-02.A | OPEN |
| E2-D04 | OPEN |
| G0-VAL-E2 | OPEN |
| G0 | OPEN |
| D-02.B / D-02.C / D-01 / D-03 | OPEN |
| HD-E2-01…08 | OPEN |
| Per-Class Draft 0.12 | NOT APPROVED |
| D6.6b | NOT APPROVED |
| Implementation | NOT AUTHORIZED |
| Production | NOT APPROVED |
| Pre-start Ledger append | NOT AUTHORIZED |
| Broker Draft 0.6 §3 (`ExecStartPre=!`) | NOT ADOPTED |

No source, configuration, database, schema, collector, service, UID, permission or production state is changed or authorized by this document.

---

## 13. Source basis

| # | Input | Version | SHA-256 |
|---|---|---|---|
| 1 | Existing Infrastructure Reuse Assessment | Draft 0.1 | `91dfee3627d50eab1a2cb976efa46f2c6e9cbf5285b9cb2e68d7bf1eff3f6250` |
| 2 | C1 OS Authorization Boundary Audit | Draft 0.1 | `72909ab7234382e7079af1052b5f816dd351ad4b946b305f66acc1f781a5c53d` |
| 3 | C1 Trusted Launch Intake Technical Feasibility Proposal | Draft 0.2 | `886721672a67086b55b1154f6f3a6b162bbdd7d1fead1002f084b0104717923d` |
| 4 | UID-Pool Authority Technical Feasibility Proposal | Draft 0.3 (§4) | `adb7003f05266c1d850c117802b594b73d4e2890d81371eb8ca87dc290779f4a` |
| 5 | Coordinator Lifecycle Feasibility Adjudication | Draft 0.2 (§3) | `425c03bd9e85e9eda22e96aebb6a4144dcfea2e9d3f01eb15d7a3e58d117c63d` |
| 6 | Production Deployment-Topology Decision Brief | Draft 0.2 (§2) | `13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d` |
| 7 | Master Continuity | R10.13 | `dded0835cc03b1ae3cc53c823ee8b43e8d41d3253db57a153d92c9dfc14cba7c` |
| 8 | Existing Infrastructure Reuse Mapping to V3 Contracts | Draft 0.2 (revised input) | `0e52e671864faf3e1ff1015cf52a5fc819b5e4d2b2183a22a333c24693bf5aff` |
| 9 | Existing Infrastructure Reuse Mapping Challenge | Draft 0.1 (Claude internal review; used for preserved-decision coverage and wording) | `ac10d1dc815f91c75b35bbe628b04386711dcabe3c52c77bd81a133d7bdd32d4` |

Input 8 was read in full on Lab for this revision. Inputs 4 and 5 exist only in the Claude working copy, not on Lab. The owner clarification in §1.1 comes from the task text for this revision and has no document identity. Independence: Claude authored inputs 1–3, 8 and 9 and this draft; this is internal team work, not an external audit.

---

## 14. Revision log (Draft 0.2 → Draft 0.3)

| Change | Where |
|---|---|
| Owner clarification recorded as `[OWNER-REPORTED]`; stated as not recorded in Master R10.13; documentary recording left `[UNRESOLVED]` | §1.1, §2 |
| Principle "V2 is an operational asset and evidence source, not an architectural constraint" replaces the default-non-inheritance framing and the collectors-as-sole-exception framing | §1.2 |
| Collectors: "scoped exception" and "only V2 application-layer component proposed for reuse" removed; now existing operational producers under `EVALUATE`; improve / refactor / replace / redesign allowed as options; no blanket quality guarantee or reuse approval | §5.1, §12 |
| "Exception would not authorize refactoring" removed; replaced by statement that no outcome or change is authorized by this document; V3 boundaries (no Ledger append, no UID allocation, identity ≠ authorization) kept as accepted boundaries, not restrictions on improvement | §5.1 |
| Statement that `collector-5m` reads `/etc/pishadow/db.env` removed (not backed by a recorded document); only the Assessment's recording of `db.env` as the credentials file is kept | §5.1 |
| PostgreSQL, tables and schemas: same evaluation principle added; no-database-evidence limitation stated; second-store constraint kept as a constraint on the pending-attempt role only | §2, §5.2, §4.3 |
| Five distinctions (operational use, source-verified behavior, data-quality evidence, V3 suitability, owner authorization) and seven-question evaluation model added; asset register added | §4 |
| `DO NOT REUSE (policy)` replaced by `NOT ADOPTED (no import inferred)`; text states no import is inferred and no defect is inferred; `EVALUATE` label added; evidence vs policy layers kept | §3, §5.3, §7 |
| Status tags (`OWNER-REPORTED`, `SOURCE-VERIFIED`, `PROPOSED`, `UNRESOLVED`, `NOT VERIFIED`) defined and applied | §3.1 and throughout |
| OS facilities: kept independent; `Restart=` persistent-lifecycle lean qualified by D-02.A OPEN; Master lines 1376–1377 (static pool vs `DynamicUser` OPEN) cited | §6, §7.3 |
| "V2 worker APIs" wording replaced (Assessment found no V2 worker request interface) | §7.1 |
| Preserved-decision coverage extended: OS-level sole-writer, HD-E2-09, ABORT-02, UID-pool scope, HD-E2-01…08 OPEN, Per-Class 0.12 NOT APPROVED, D-02.B/D-02.C/D-01/D-03 OPEN | §8, §12 |
| "What this mapping explicitly rejects" reframed as "does not conclude" | §9 |
| Work order (non-gate) updated to evaluation steps; source basis extended with inputs 8 and 9 | §11, §13 |
| Unchanged | Ledger and E2 discrepancy preservation; C1/C2/C3/Coordinator mapping content; accepted decisions; all gate and authorization statuses; no topology, principal, transport or policy selected |

### Addendum — Draft 0.3 → Draft 0.4

| Change | Where |
|---|---|
| Definition of `OWNER-ACCEPTED` replaced: it now states that the tag does not elevate a proposed source document to an approved authority document. This is the only substantive change. | §3.1 |
| Document identity updated (title and Document line) and this addendum added, so the file identifies itself and its lineage correctly. No other text changed. | Title, header, §14 |
| Unchanged | All other content, evidence classes, policy labels, unresolved discrepancies, accepted decisions, source basis (§13) and gate statuses; UID-Pool Draft 0.3 remains `PROPOSED / NOT APPROVED`; this Draft 0.4 is `PROPOSED / NOT APPROVED` and is not promoted |

---

**Document status:** PROPOSED / NOT APPROVED — architectural reuse recommendation and contract mapping only.