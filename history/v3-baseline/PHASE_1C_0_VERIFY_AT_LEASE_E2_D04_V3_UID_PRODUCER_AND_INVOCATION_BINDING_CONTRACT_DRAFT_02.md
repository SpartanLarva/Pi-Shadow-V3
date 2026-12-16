# Phase 1C-0 — E2-D04 V3 UID Producer and Invocation-Binding Contract (DRAFT 0.2)

**Status:** WORKING ARCHITECTURAL CONTRACT PROPOSAL — NOT APPROVED.
**Active thread:** E2-D04 / target-UID authority and task-credential semantics.
**Owner decision recorded:** 2026-12-13 — future target-UID allocation/identity provisioning and trusted launcher path must be V3-owned; V2 and an unnamed external allocator are not the source of truth.
**Source-trace basis:** owner-provided Claude report for `/home/lab/pishadow_v3`, branch `main`, read-only source/docs scope at approximately 2026-12-13 08:53Z–08:54Z; adjudicated as `LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE`.
**Boundary:** documentary contract only. No implementation, schema migration, source inspection, DB/runtime operation, test, permission change, production action, commit or push is authorized by this document.

## 1. Purpose

Define the minimum future V3-owned contract by which an experiment's target OS UID is established, bound to the correct experiment invocation, handed to VERIFY-AT-LEASE E2, and compared without confusing OS principal identity with experiment identity.

This proposal records the owner's confirmation that the future producer and trusted launcher belong to V3. It does **not** claim that such components currently exist in V3.

## 2. Established inputs and boundaries

### 2.1 Source-trace facts (owner-provided Claude report)

Within the searched V3 source/docs scope:
- no UID allocator was found;
- no UID pool record or journal was found;
- no UID-bearing lease or pool-allocation binding was found;
- no launcher implementation was found;
- no E2 `target_uid` symbol or caller was found;
- the Access Ledger lease is an experiment launch lease keyed by `unit` and `invocation_id`, not a UID lease.

The report's search limitations remain in force. This is not a claim of global absence outside the searched scope and is not evidence that V2 contains the allocator.

### 2.2 Existing owner-accepted identity direction in project history

The project history records the owner's prior acceptance of **one `v3-research` UID plus a trusted system-level launcher** for the broker-facing trusted research process model. The described process is launched in a system unit with `User=v3-research`; experiment invocation identity is the OS-managed system unit/cgroup, resolved through a trusted chain such as `SO_PEERCRED → PID → cgroup`.

The canonical E2 design separately speaks about a target UID lease and a check performed at each UID lease. The available documents do **not** explicitly establish whether the broker-facing `v3-research` UID is the same OS identity as E2's leased `target_uid`, or whether a separate leased principal/process boundary exists. Do not equate these two UID roles without an explicit design decision and evidence. The D6.6b discussion of a persistent static UID pool is also a separate design input; its relation to the broker-facing `v3-research` principal remains OPEN.

### 2.3 Owner decision in the current turn

The owner confirms that the future UID allocation/identity provisioning and launcher capability must be V3-owned, rather than sourced from V2 or an unspecified external allocator. This fixes ownership of the future capability, not its internal allocation mode, lifecycle semantics, or implementation.

## 3. Identity dimensions — must remain separate

| Dimension | Meaning | Authority candidate | Must not be confused with |
|---|---|---|---|
| Broker-facing research principal UID | Stable `v3-research` UID in the previously accepted trusted-launcher/broker model | V3 OS identity provisioning contract | E2 leased `target_uid` unless explicitly decided to be the same identity |
| E2 lease target UID | Numeric RUID/EUID/SUID identity that VERIFY-AT-LEASE checks for a particular UID lease | Future V3-owned UID allocation/identity authority | Broker principal UID, experiment ID or invocation ID |
| UID authority coordinate | User namespace in which the authoritative numeric UID is defined | Owner-accepted conditional rule: initial user namespace of the kernel instance owning the persistent UID pool | Observer's current namespace or observed task namespace |
| Experiment identity | Registered experiment/protocol identity | Existing V3 experiment registry contract, subject to its own unresolved gaps | UID value |
| Invocation identity | One concrete launch attempt | Trusted system-level launcher and OS-managed system unit/cgroup; exact binding contract remains proposed | Reusable experiment ID or UID alone |
| Access authorization / exclusivity | Whether the experiment may access the relevant data/period/role | Access Ledger remains the authority for scientific access/exclusivity | UID pool journal |
| Observation result | What E2 actually observed and could verify | E2 evidence contract | UID lifecycle transition or cleanup authority |

**Invariant:** a numeric UID is not a unique experiment invocation identity. The broker-facing `v3-research` principal UID and E2 lease target UID are distinct logical roles until their relationship is explicitly decided. Any future E2 lease evidence must bind its target UID to the exact lease and OS-managed execution identity, not merely carry a bare UID number.

## 4. Proposed V3 logical responsibilities

These are logical responsibilities, not a decision to create a particular number of daemons, Python modules, tables or systemd services.

1. **V3 Identity Authority / Provisioner** — the only V3-owned authority that provisions or selects the relevant OS principal identities. It must distinguish the broker-facing `v3-research` principal from any E2 lease target UID if they are separate, and expose the authoritative numeric UID and namespace coordinate for each. The exact mode and relationship are OPEN.
2. **Trusted System-Level Launcher** — validates the registered experiment/protocol identity, requests or resolves the approved OS principal, creates the OS-managed system unit, and binds the resulting unit/cgroup identity to one invocation. It must not accept a consumer-chosen unit name or arbitrary target UID as authority.
3. **Invocation Binding Record** — records the exact relationship among experiment ID, invocation ID, target UID reference, UID authority namespace reference, unit identity and launch generation/attempt. Its storage and schema are OPEN. It must be sourced from the trusted launcher/OS manager path, not inferred later from a user-controlled label.
4. **Access Ledger** — remains authoritative for scientific authorization/exclusivity and experiment launch lease semantics. It must not become the UID pool journal or the authority that invents the OS UID.
5. **UID lifecycle authority (conditional)** — if a persistent static pool is selected, its separate journal owns allocation lifecycle states and crash recovery. It must not own scientific authorization. If `DynamicUser` or another OS-managed provisioning mode is selected, the corresponding OS authority and its lifecycle evidence must be explicitly specified instead; no fictional pool journal is introduced.
6. **E2 consumer** — receives a read-only, provenance-bound target UID reference and invocation binding evidence. E2 observes and records; it does not allocate UIDs, create leases, release/quarantine UIDs, clean processes or modify the Access Ledger.

## 5. Required lineage and temporal contract

Before E2 may treat a target UID as authoritative, the future implementation and evidence must establish this chain without starting a task under the target UID before E2 completes:

```text
V3 experiment authorization / launch intent
  → V3-owned OS identity authority
  → authoritative target UID + namespace coordinate + allocation/lease reference
  → trusted launcher creates a planned invocation binding
       (experiment_id, invocation_id, target_uid_ref, planned unit identity)
  → Access Ledger launch authorization/lease reference for the same invocation
  → E2 read-only input snapshot
  → E2 whole-visible-/proc task enumeration and credential comparison
  → separately defined downstream launch gate
  → trusted launcher starts the unit
  → post-start attestation of actual unit/cgroup and task credentials
```

**Pre-execution invariant:** E2's target-UID process observation must complete before the first task carrying that target UID is started for the new invocation. The E2 observer itself must not run under the target UID. Otherwise the new execution process can match its own RUID/EUID/SUID and be reported as a residual.

The planned invocation reference and intended unit identity may be available before E2. An actual active cgroup identity and task credentials are post-start facts and must not be represented as already observed at E2 time. The trusted launcher must later attest that the actual unit/cgroup and process credentials match the same planned invocation binding.

The UID authority and Access Ledger are separate branches that converge at the planned invocation binding; the Access Ledger is not a UID allocator:

```text
OS identity authority ──→ target_uid_ref + authority coordinate ──┐
                                                                  ├─→ planned invocation binding ─→ E2
Access Ledger authorization/lease ────────────────────────────────┘
Trusted launcher ──→ planned unit identity ───────────────────────┘

E2 result ──→ separately defined downstream launch gate ──→ launcher start
Actual unit/cgroup + task credentials ──→ post-start launcher attestation
```

The exact Access Ledger state/order relative to E2 and the owner of the downstream launch gate remain OPEN. E2 does not create or mutate the Access Ledger and does not decide whether launch proceeds.

For each edge, evidence must identify the producer, consumer, exact caller, data field/value, immutable or versioned identity, and time/attempt boundary. `imported` or function-definition evidence alone is insufficient; the actual call path and persisted/consumed value must be shown.

## 6. Relationship between broker identity and E2 lease target — OPEN

The project record contains two relevant contracts, but does not yet prove they refer to the same process identity:

| Contract | Existing statement | What it establishes | What it does not establish |
|---|---|---|---|
| Broker-facing trusted research identity | One stable `v3-research` UID; trusted system-level launcher; system unit uses `User=v3-research`; broker resolves peer through `SO_PEERCRED → PID → cgroup` | A previously owner-accepted direction for trusted research-process identity and invocation attribution | That this UID is necessarily the E2 lease `target_uid` or that it is itself leased/recycled per invocation |
| VERIFY-AT-LEASE E2 | Independent read-only check at every UID lease; target UID is compared with RUID/EUID/SUID across the visible `/proc` scope | E2 expects an authoritative target UID associated with a lease | Whether that UID is the broker-facing `v3-research` UID or a separate execution principal |
| D6.6b UID pool journal | Separate OS-resource allocation authority; static pool was a preferred design direction; durable reservation and crash recovery were required | A possible lifecycle mechanism for lease-owned UIDs | That a pool exists in current V3 source or that this mode was finally selected |

**Required design resolution:** either the broker-facing `v3-research` UID is also the E2 lease target UID, or the execution boundary uses a separate lease-owned UID and the broker-facing identity is a distinct principal. The launcher/unit contract must specify which process runs under which identity and how both are bound to one invocation. No equality or separation is assumed until decided.

### Provisioning modes for the E2 lease target UID

| Mode | UID lifecycle authority | Invocation identity | Consequence for E2 | Current disposition |
|---|---|---|---|---|
| Reuse broker-facing stable `v3-research` UID as E2 target | V3-owned OS account/provisioning contract | Trusted system unit/cgroup + invocation ID | E2 must bind the UID lease to the exact invocation and account for other processes/invocations sharing the same UID; lease/reuse semantics need explicit definition | Candidate only; not established by existing decisions |
| Separate persistent static UID pool | V3-owned allocator + durable pool journal | Pool allocation reference + unit/cgroup + invocation ID | Lease must bind the exact allocated UID and generation to the invocation; pool journal remains separate from Access Ledger | PROPOSED historical direction only; NOT SELECTED |
| Separate systemd `DynamicUser` / other OS-managed ephemeral identity | systemd/OS manager under a V3-owned launcher contract | System unit/cgroup + invocation ID | E2 must obtain the actual effective UID and namespace coordinate from trusted OS evidence for the exact unit generation; reuse/lifecycle semantics must be covered | OPEN; not selected |

No option is selected by this document. The owner decision that the capability is V3-owned does not itself choose the relationship or provisioning mode.

### Adversarial compatibility constraints

- A persistent/shared broker-facing UID cannot also be treated as a clean per-lease target while unrelated visible processes use it: E2 scans the entire visible `/proc` and does not scope process matching to the current invocation cgroup.
- Reusing the same numeric UID is only a candidate if that UID is explicitly exclusive to the lease lifecycle, no persistent broker/launcher process uses it during E2, and allocation, cleanup, recovery and reissue semantics are defined. That is not established by the current stable-principal record.
- A separate lease-owned execution UID is the more coherent candidate under the current E2 surface, but it may require a deliberate refinement of which process runs as `v3-research` and which peer credentials the broker accepts. This is not an owner decision.
- E2 must complete before the first target-UID task starts. Do not solve a self-match or shared-UID collision by filtering the E2 process surface to a cgroup.
- If `DynamicUser` is selected, the design must prove that the actual numeric UID and authority coordinate are available from trusted OS evidence before the first target-UID task starts. If not, the mode does not satisfy the proposed pre-execution invariant without a separately justified mechanism.

## 7. Authority-coordinate rule and its condition

The owner previously accepted the following conditional rule: if a persistent UID pool is the selected mechanism, the target UID is authoritative in the initial user namespace of the Linux kernel instance that owns that pool, and that same namespace is the common comparison coordinate.

The Claude source trace found no current V3 pool-owning component. Therefore:
- the accepted conditional rule is preserved;
- no concrete V3 pool owner or allocator namespace is claimed;
- if the stable `v3-research` principal or `DynamicUser` mode is selected instead, the authoritative namespace coordinate must be explicitly mapped to the actual OS identity authority and accepted before implementation;
- the observer's current namespace and the observed task's namespace do not become authority merely because they are convenient observation contexts.

Proc status UID values remain interpreted in the open-time user namespace associated with the opened status file's credentials, then mapped to the accepted common comparison coordinate. Missing, partial, unreadable, inconsistent or overflow-ambiguous mapping remains unresolved, never a negative match.

## 8. Minimum logical data contract (names illustrative, not schema)

The future handoff must be able to represent, at minimum:
- `experiment_ref` — registered experiment/protocol identity;
- `invocation_ref` — unique launch attempt identity;
- `target_uid_value` — numeric UID observed/authorized for this invocation;
- `target_uid_authority_namespace_ref` — namespace coordinate in which the value is authoritative;
- `identity_authority_ref` — V3-owned provisioner or OS identity authority record;
- `planned_unit_ref` — intended unit identity bound before E2, if the selected launcher can establish it;
- `actual_unit_ref` / `actual_cgroup_ref` — OS-managed invocation identity attested after launch, with exact generation/attempt binding; do not claim these as observed at pre-execution E2 time;
- `launcher_attestation_ref` — evidence that the trusted launcher created/bound this invocation;
- `access_lease_ref` — reference to the Access Ledger experiment launch authorization, not a UID pool record;
- `valid_from` / `valid_until` or equivalent lifecycle boundary, if already supported by the selected authority; do not invent a generation field unless the selected contract requires and owns it;
- `source_evidence_refs` — references to the records establishing each lineage edge.

This is a logical minimum only. It does not mandate JSONL, a database table, a new journal, field names, or a new source of truth. Reuse an existing authoritative record if it can carry the contract without ambiguity.

## 9. Fail-closed requirements

E2 must not produce a target-UID non-match or `COMPLETE_NO_FINDING` support when any of the following applies:
- the target UID is not bound to the exact planned invocation/lease attempt;
- any task under the target UID has already started before E2's process observation completes, or the observer itself runs under the target UID;
- the UID authority or common comparison namespace is unknown;
- the launcher/unit/cgroup identity is consumer-controlled or cannot be authenticated;
- the UID value is missing, transformed without evidence, stale, reused across an unresolved lifecycle boundary, or inconsistent with the OS unit evidence;
- the Access Ledger lease cannot be tied to the same experiment invocation;
- the proc-status opener namespace or mapping chain is incomplete;
- overflow UID ambiguity cannot be excluded;
- task credential enumeration is incomplete or race-affected.

E2 remains read-only. It does not resolve any failure by allocating a new UID, restarting a unit, changing a lease, cleaning a process, or mutating pool/ledger state.

## 10. Decisions and OPEN items

| Item | Status | Notes |
|---|---|---|
| Future UID identity/provisioning and trusted launcher capability is V3-owned | OWNER-CONFIRMED (2026-12-13) | No V2 or unnamed external allocator as V3 source of truth |
| Broker-facing identity: one `v3-research` UID + trusted system-level launcher; invocation identity via system unit/cgroup | OWNER-ACCEPTED IN PROJECT HISTORY | Relationship to E2 lease target UID is not explicit; do not assume they are the same identity |
| Static UID pool vs stable principal UID vs `DynamicUser` | OPEN | This proposal does not select a mode |
| Whether E2 lease target UID is the broker-facing `v3-research` UID or a separate lease-owned principal | OPEN | Canonical E2 says target UID lease; prior broker model says `User=v3-research`; their relationship is not established |
| If separate, which process/unit runs under each principal and how they bind to one invocation | OPEN | Must be explicit in launcher, systemd unit and broker identity contracts |
| UID authority coordinate when no persistent pool is selected | OPEN | Prior initial-user-namespace decision was conditional on pool ownership |
| V3 invocation-binding record/source of truth | OPEN | Avoid duplicate identity authorities |
| Access Ledger link to invocation binding | OPEN | Ledger remains scientific authorization/exclusivity authority, not UID allocator |
| Exact E2 caller/consumer and mapping evidence | OPEN | No current V3 E2 caller found in searched scope |
| Task/thread credential unit and mapping acceptance | OPEN | Analysis Draft 0.4 remains working analysis only |
| Technical reviewer/acceptance authority | OPEN | No technical sign-off inferred |

## 11. Recommended next step

Prepare one focused design adjudication of the identity-role binding:

**Is the broker-facing `v3-research` principal UID also the E2 lease target UID, or does the execution boundary use a separate lease-owned principal?** The project history says the trusted system unit runs as `User=v3-research`; the canonical E2 spec says each UID lease is checked. The current source/design record does not establish whether the leased target UID is that same UID or another principal used by the execution boundary.

Recommendation: keep the roles distinct in the contract until the launcher/unit design explicitly binds them. Require the exact unit/cgroup, invocation ID, broker peer identity and E2 target UID to be connected by evidence. Do not assume a per-invocation UID pool or equate the E2 target UID with `v3-research` from the shared name alone.

This recommendation is not an owner decision and does not close static-pool/`DynamicUser` or the namespace coordinate for a non-pool mode.

## 12. Change log

- Draft 0.1 created after the owner confirmed that future UID allocation/identity provisioning and trusted launcher capability are V3-owned.
- Incorporates the owner-provided Claude source-trace result and the source-trace adjudication without claiming independent Lab verification.
- Preserves the prior project-history direction of one `v3-research` UID plus trusted system-level launcher and distinguishes OS principal UID from experiment invocation identity.
- Explicitly leaves the broker-principal-to-E2-target-UID relationship, static pool versus `DynamicUser`, namespace authority for non-pool modes, invocation-binding source of truth, and E2 technical acceptance OPEN.
- Does not change Per-Class Draft 0.12, E2 canonical specification, any Human Decision Sheet decision field, implementation, tests, permissions, runtime, production, commit or push.


## 12. Draft 0.2 change log — adversarial timing and UID-role findings

- Added the pre-execution invariant: E2 must complete its target-UID process observation before the first task under that UID starts; the observer must not run under the target UID.
- Corrected the lineage sequence to distinguish planned invocation/unit identity before E2 from actual unit/cgroup and task-credential attestation after launch.
- Added the whole-visible-`/proc` collision constraint: a persistent/shared `v3-research` UID cannot be treated as a clean lease target while unrelated visible tasks use it; cgroup-only filtering is not an acceptable workaround under the current E2 scope.
- Preserved separate logical roles for broker-facing identity and E2 lease target; separate lease-owned execution UID is recommended but not owner-decided.
- Added a pre-execution viability condition for `DynamicUser`; static pool versus `DynamicUser` remains OPEN.
- No implementation, schema, lifecycle policy, human decision, technical acceptance, G0 closure, Lab/DB/runtime action, permission, production action, commit or push is authorized.
