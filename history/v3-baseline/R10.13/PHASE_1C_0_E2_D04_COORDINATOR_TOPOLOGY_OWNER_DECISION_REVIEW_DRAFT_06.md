# PHASE 1C-0 / E2-D04
# Owner Decision Review — D-02.A Coordinator Lifecycle

**Document:** Owner Decision Review Draft 0.6 — update after Coordinator Lifecycle Delegated-Execution Comparison Draft 0.3. Draft 0.5 preserved unchanged, SHA-256 `a51da3b15fa1cead0caa9cbf1371660c16ac02145c2ce47af9d1f0fbcc4e26bd`; Draft 0.4 SHA-256 `f4fbd63199a73adc400cb6990119e7a6337da41d4e12db851284bd5e7027d15f`; Draft 0.3 SHA-256 `c18c454a152bf544e58fbb2dcffa43a229885f4042ad36decf31aa14f6342e14`. Revision logs §§9–13.  
**Decision:** D-02.A — Persistent versus On-Demand Coordinator  
**Date:** 2026-12-14  
**Status:** PROPOSED FOR OWNER DECISION — PROPOSED / NOT APPROVED  
**Authority:** Owner decision required

---

## 1. Decision requested

Determine the lifecycle/deployment model for the single trusted Coordinator responsibility:

- **Option A:** Persistent V3 control service.
- **Option B:** On-demand launch Coordinator process.
- **Option C:** Keep D-02.A OPEN; no topology is selected at this time. The owner may reopen D-02.A at any time.

This decision concerns Coordinator lifecycle only.

**Clarification on Option A (not a new option).** The Persistent Coordinator may be considered with or without delegated execution (the "Persistent Coordinator with delegated execution", A-D, assessed in the Delegated-Execution Comparison Draft 0.3). Delegation does not change the persistent lifecycle. Delegated processes would not receive independent Coordinator authority. Delegation itself is not approved. A-D is an execution arrangement of Option A: it is not a fourth owner option and not a separate lifecycle topology.

It does not decide the worker-unit mechanism, pre-start process/credential mapping, trusted writer OS principal, or production Ledger configuration.

## 2. Current technical position

The Coordinator Topology Comparative Decision Assessment Draft 0.2 (`PROPOSED / NOT APPROVED`) and the subsequent C1–C3 Existing-Capability Audit Draft 0.1 support the following conclusion:

**Neither topology is demonstrated as a complete, safe V3 launch lifecycle by the currently available evidence.**

The three foundational capability findings are now supported by a targeted source audit:

- **C1 — Trusted launch-request intake:** `MINIMAL V3 CAPABILITY REQUIRED`. The 32 identified `loader.load*()` call sites are data-read uses in protocol measurement scripts, not launch intake (classification from grep-identified call sites and visible month ranges; individual scripts were not traced end to end — see Evidence bound). `access_policy.decide`, `registry_contract` and `ledger_v3.prepare` are reusable library pieces, but none has a production launch caller. No authenticated launch entrypoint was found in the searched V3 scope.
- **C2 — Durable pending-attempt identity:** `MINIMAL V3 CAPABILITY REQUIRED`. No durable attempt identity is demonstrated before systemd activation. Existing Ledger launch identifiers become durable only at append. The write-ahead marker covers one in-flight Ledger append, not a pending launch attempt.
- **C3 — UID allocation and lease authority:** `MINIMAL V3 CAPABILITY REQUIRED`. No V3 UID allocator or UID lease lifecycle authority was found. The Ledger's time-bounded experiment launch lease is not a UID lease.

"`MINIMAL V3 CAPABILITY REQUIRED`" is the audit's verdict label: no existing capability is sufficient within the searched scope. It is not an owner decision. It does not assign ownership, a generator, a mechanism or a component, and it does not decide that V3 will build the capability or where.

**Pre-append serialization clarification:** the Ledger serializes append operations with an exclusive lock and rejects a second launch for an experiment already RUNNING. These protections apply at append time. They do not prevent two hypothetical coordinators from performing duplicate resource allocation or activation side effects before either reaches append. This is a source-based inference, not an observed production race; no production launch path was found.

Both Coordinator models also need:

- **C4 — Durable discovery** of outstanding/interrupted attempts.
- **C6/RD — Coordinator-level classification and reconciliation decision**, distinct from Ledger append-level uncertainty and the durable UID-pool transition.
- **C10 — Durable serialization** before Ledger append.
- **C11 — Evidence-preservation and fail-closed rules** for Coordinator-level lifecycle.

C5 remains topology-sensitive:

- Persistent: Coordinator-specific supervision/restart and stall detection.
- On-demand: trusted invocation trigger and detection of missing/interrupted invocations.

The new audit confirms the C1–C3 findings; it does not demonstrate a reliable technical winner between A and B.

**Delegated-execution comparison** (Coordinator Lifecycle — Persistent, On-Demand and Delegated-Execution Comparison Draft 0.3, `PROPOSED / NOT APPROVED` technical evidence input):

- Persistent Coordinator: `NOT DEMONSTRATED`.
- On-Demand Coordinator: `NOT DEMONSTRATED`.
- Persistent Coordinator with delegated execution: `NOT DEMONSTRATED`.

No advantage of delegated execution over a Persistent Coordinator without delegation is demonstrated. Delegated execution is an execution arrangement of the Persistent Coordinator; it does not change the C1–C3 findings or the evidence bound below.

### Evidence bound

The C1–C3 audit inspected 151 text-like files in `/home/lab/pishadow_v3`, at HEAD `d0f4d1581f08df5c54cec14849de086327051f23`. The three Ledger-related files were untracked working-tree files; their current hashes were recorded, but no earlier hashes were available for comparison. The audit excluded `review_archives`, `protocols/results`, `__pycache__`, data files and the large access log from full content search. It did not inspect V2, other repositories, host runtime, systemd runtime, DB, permissions or `/proc`. Each protocol script was not traced end to end; the `loader.load*()` classification uses grep-identified call sites and visible month ranges.

The Coordinator-lifecycle statements below (including C4–C11 and C5) rest on the earlier Coordinator Lifecycle source-inspection report (same repository and HEAD, pattern-based; see Adjudication Draft 0.2 §2) and are bounded in the same way.

The findings are bounded to that repository and search scope. They are not host-wide absence claims (including supervisors, triggers or other capabilities), do not establish impossibility, and were not independently re-verified at runtime.

**Recommendation:** Option C — keep D-02.A OPEN.

This remains a technical recommendation, not an owner decision or a new technical gate. The owner retains authority to choose A or B explicitly, even if the selected model is not yet technically demonstrated.

## 3. Decision options

### Option A — Select Persistent V3 Control Service

The owner selects a persistent service as the architectural lifecycle direction.

Consequences:

- Coordinator responsibility is hosted by a long-lived process.
- A Coordinator-specific restart/supervisor and stall-detection design must still be established.
- Durable outstanding-attempt discovery and pre-append serialization remain necessary.
- Process memory is not treated as durable evidence.
- C1–C3 and the other capabilities listed in §2 remain unresolved under this selection.
- The Coordinator/writer process and credential relationship (D-03) remains OPEN.
- This selection settles D-02.A only. Under Brief Draft 0.2 §6, a path-specific permissions review may be scheduled only after D-01, D-02 and D-03 are each recorded as accepted owner decisions; D-02.B and D-02.C are not settled by this selection.
- Selecting Option A determines the persistent lifecycle direction. It does not by itself select delegated execution.
- If delegated execution is considered later, a separate technical and scope assessment is required, including: task dispatch and durable correlation; parent/task crash handling; task identity and privilege containment; result delivery; and a demonstrable operational or safety benefit.
- Delegated processes would not receive independent Coordinator authority, and this selection does not approve delegation.
- No process identity, credential model or writer mapping is selected.
- This selection does not prove the lifecycle safe or authorize implementation.

**Decision status if selected:** ARCHITECTURE DIRECTION SELECTED — TECHNICAL FEASIBILITY NOT PROVEN.

### Option B — Select On-Demand Coordinator

The owner selects an on-demand process as the architectural lifecycle direction.

Consequences:

- Coordinator work is invoked when required.
- A trusted invocation trigger and missing/interrupted-invocation detection must still be established.
- Durable state outside the process and serialization across concurrent invocations remain necessary.
- Process termination must not lose the ability to discover and reconcile unfinished work.
- C1–C3 and the other capabilities listed in §2 remain unresolved under this selection.
- The Coordinator/writer process and credential relationship (D-03) remains OPEN.
- This selection settles D-02.A only. Under Brief Draft 0.2 §6, a path-specific permissions review may be scheduled only after D-01, D-02 and D-03 are each recorded as accepted owner decisions; D-02.B and D-02.C are not settled by this selection.
- This selection does not prove the lifecycle safe or authorize implementation.

**Decision status if selected:** ARCHITECTURE DIRECTION SELECTED — TECHNICAL FEASIBILITY NOT PROVEN.

### Option C — Keep D-02.A OPEN (RECOMMENDED)

No topology is selected at this time.

Reasons (each bounded as stated in the §2 evidence bound):

1. Neither model has a demonstrated trusted intake path; the targeted audit confirms C1 remains missing in the searched V3 scope.
2. Neither model has a durable pending-attempt identity before activation; the targeted audit confirms C2 remains missing.
3. Neither model has a V3 UID allocator or durable UID lease authority; the targeted audit confirms C3 remains missing.
4. Neither model has demonstrated the complete discovery and reconciliation lifecycle.
5. The Ledger's append serialization does not establish pre-append serialization or prevent earlier duplicate side effects.
6. The evidence does not establish a reliable technical advantage for either model.

The owner may reopen D-02.A for decision at any time, with or without new technical evidence. New material technical evidence is a reason to review, not a condition for reopening.

This does not prevent work on separately authorized technical proposals. It creates no new gate. The existing Brief Draft 0.2 §6 prerequisite is unchanged: D-01, D-02 and D-03 must each be recorded as accepted owner decisions before a path-specific permissions review. Under Option C the D-02 part of that prerequisite remains unmet.

The absence of a demonstrated advantage of delegated execution over a Persistent Coordinator without delegation does not resolve the choice between Persistent and On-Demand. The owner may select Option A or Option B despite incomplete technical demonstration; such a selection is an architectural direction only, not evidence of feasibility and not permission to implement.

**Decision status:** OPEN — NO TOPOLOGY SELECTED.

## 4. Invariants and constraints to preserve

The table lists owner-accepted decisions and requirements with their accepted scope (sources: Brief Draft 0.2 §2; Master R10.13; UID-Pool Draft 0.3 §4 where stated). This review confirms their continued application; it does not reopen or replace them.

| Accepted item | Required boundary |
|---|---|
| HD-E2-D04-ABORT-02 | One trusted Coordinator responsibility owner carries orchestration and failure-reconciliation responsibility. Responsibility boundary only. It does not approve a second Ledger, UID journal, proxy, or independent recovery authority. |
| HD-E2-09 | Worker uses a per-invocation UID-pool lease, is a direct Broker client, and has no Broker proxy. Broker authorization principal is `(unit, InvocationID)`. |
| HD-E2-D04-UNIT-IDENTITY-03, Option A | Every durable Ledger launch/resume attempt has a distinct, globally non-reused worker unit identity. |
| HD-E2-D04-UNIT-SCOPE-05, Option B | Permanent non-reuse applies to durable Ledger launch/resume attempts. A pre-append activation that fails before durable append is an aborted preparation: it must not reach worker `ExecStart`, has no Broker authorization, and must not be reused until systemd has released/unloaded the failed unit. No permanent project-level identity history is required for such helper-only activations after a proven failed preparation and release/unload. Uniqueness for recorded Ledger launch/resume attempts is not weakened. |
| HD-E2-D04-ORDER-04, Option A | Accepted event order only: `systemd unit activation → actual PIDFD / GetUnitByPIDFD() InvocationID attestation + cgroup cross-check → independent E2 read-only gate → durable Access Ledger append → worker ExecStart`. |
| OS-level sole-writer boundary | One OS-enforced writer principal (accepted requirement). The worker must have no Ledger file or directory mutation authority. Effective OS authorization is not proven; the production path and writer principal remain OPEN (D-01/D-03). |
| `recover_uncertain()` | Same trusted writer identity as append/commit. This does not authorize a recovery trigger, automatic recovery or a mutation procedure; trigger and recovery procedure remain OPEN and NOT AUTHORIZED. |
| UID-pool authority | Owns UID allocation and lease lifecycle. No Access Ledger mutation authority and no scientific launch authorization. A lease record may serve as the durable pending-attempt anchor only if technically proven; an existing UID-pool producer is not assumed. Source: owner scope decision of 2026-12-14 as recorded in UID-Pool Draft 0.3 §4; it is not recorded in Master R10.13. |

Constraints carried from other sources (classification as stated by each source; not all are owner-accepted decisions):

- Access Ledger remains the single scientific launch-authorization source. **Documentary classification discrepancy (three sources):**
  - Production Deployment-Topology Decision Brief Draft 0.2 §2: Proposal constraint, `NOT APPROVED`.
  - UID-Pool Authority Technical Feasibility Proposal Draft 0.3 §4: `OWNER-ACCEPTED` (existing authority split).
  - Coordinator Lifecycle Feasibility Adjudication Draft 0.2 §3: `OWNER-ACCEPTED`.
  This document does not choose one classification and does not convert the Proposal constraint into an accepted owner decision. The authoritative owner-record resolution remains to be verified and is not resolved here. Master R10.13 was not found to record this statement as an owner-accepted decision.
- E2 remains read-only. The independent E2 read-only gate is accepted as part of the ORDER-04 event order; this does not by itself settle the classification of the wider E2 observer/design. **Documentary classification discrepancy:**
  - Brief Draft 0.2 §2: the wider E2 design is `PROPOSED / NOT APPROVED` (the ORDER-04 gate itself is accepted).
  - Coordinator Lifecycle Feasibility Adjudication Draft 0.2 §3: "E2 is an independent read-only observer; the E2 gate is part of the accepted order" is labelled `OWNER-ACCEPTED (ORDER-04 gate)`.
  ORDER-04 is not expanded into approval of the wider E2 architecture. The authoritative owner-record resolution remains to be verified and is not resolved here.
- No second journal, independent marker, naming registry or alternative Ledger authority (ABORT-02 scope above; UID-Pool Draft 0.3 §4 `OWNER-ACCEPTED` boundary; compliance of any design `NOT PROVEN`).
- `launch_attempt_ref` generator and its semantic mapping to `launch_id` remain OPEN.
- UID-pool durable lease as pending-attempt anchor remains PROPOSED / NOT PROVEN.
- UID-Pool Draft 0.3 §9.1 invariants I-1 and I-2 remain OPEN / NOT PROVEN.
- ORDER-04 does not approve a systemd directive, `ExecStartPre=` / `ExecStartPre=!`, a helper process model or a credential mechanism.

Delegated execution, as a possible arrangement of Option A, changes none of the boundaries in this section: HD-E2-D04-ABORT-02, HD-E2-09, UNIT-IDENTITY-03 Option A, UNIT-SCOPE-05 Option B, ORDER-04 Option A (event ordering only), the OS-level sole-writer boundary, the same-writer `recover_uncertain()` responsibility and the UID-pool authority scope. The two documentary classification discrepancies (Access Ledger; wider E2 observer/design) remain unresolved.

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
- Coordinator/writer process and credential relationship (D-03; Brief Draft 0.2 §5) — OPEN under both Option A and Option B.
- Delegated process identity and delegated writer permissions.
- Task persistence and any dispatch journal.
- Recovery mechanism for delegated tasks.
- UID release and quarantine.
- Systemd mechanism for delegated tasks (D-02.B/D-02.C).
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
| HD-E2-01…08 | OPEN |
| Per-Class Draft 0.12 | NOT APPROVED |
| Broker Draft 0.6 §3 `ExecStartPre=!` | NOT ADOPTED |
| HD-E2-09, HD-E2-D04-RUNNING-01 and the other accepted decisions in §4 | ACCEPTED, unchanged (scope as recorded in Master R10.13) |

The labels "ARCHITECTURE DIRECTION SELECTED" and "OPEN — NO TOPOLOGY SELECTED" describe the options in this document; how an owner decision is entered in the Human Decision Sheet or Master is not decided here.

A topology selection, if made, is an architectural direction only. It does not imply technical feasibility, implementation permission, production approval or closure of any gate.

## 7. Owner decision record

**Decision ID:** D-02.A

**Selected option (owner marks exactly one):**
- [ ] Option A — Persistent V3 Control Service
- [ ] Option B — On-Demand Coordinator
- [ ] Option C — Keep D-02.A OPEN

**Owner decision:** PENDING (this document selects no option)

**Decision date:** [To be recorded by the owner.]

**Basis documents:** as listed in §8, by version and SHA-256.

**Owner rationale / conditions (if applicable):**

[To be recorded by the owner, including whether and under what circumstances a selected direction may be revisited.]

**Decision scope:** Coordinator lifecycle/deployment model only.

**Explicit confirmation:** No change to the accepted invariants and constraints in §4.

**Implementation authorization:** NOT AUTHORIZED.

**Production approval:** NOT APPROVED.

## 8. Source basis

| # | Input | Version | SHA-256 |
|---|---|---|---|
| 1 | Production Deployment-Topology Decision Brief | Draft 0.2 | `13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d` |
| 2 | Coordinator Lifecycle Feasibility Adjudication | Draft 0.2 | `425c03bd9e85e9eda22e96aebb6a4144dcfea2e9d3f01eb15d7a3e58d117c63d` |
| 3 | Minimum Capability Boundary and Dependency Map | Draft 0.3 | `628a51dc83235cf90cc4be346becd3a0cdb74b8bf2ad142747a0064c4b36e3ea` |
| 4 | UID-Pool Authority Technical Feasibility Proposal | Draft 0.3 | `adb7003f05266c1d850c117802b594b73d4e2890d81371eb8ca87dc290779f4a` |
| 5 | Access Ledger Launch-Writer Integration Contract | Draft 2.4 | `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3` |
| 6 | UID Producer/Broker Invocation-Binding Contract (§§2 and 4 only; §3 NOT ADOPTED) | Draft 0.6 | `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18d13066c79272e1733` |
| 7 | Master Continuity | R10.13 | `dded0835cc03b1ae3cc53c823ee8b43e8d41d3253db57a153d92c9dfc14cba7c` |
| 8 | Coordinator Topology Comparative Decision Assessment | Draft 0.2 | `ff4483b478c16e2024b8510007bf30cf267f9def831d6b09f4a566d9a7d05ae8` |
| 9 | C1–C3 Existing-Capability Audit | Draft 0.1 | `3fff1f61813f2a62cfe8c3a2cf6c530ee89c519de136e806f99b972a6c318c56` |
| 10 | Coordinator Lifecycle — Persistent, On-Demand and Delegated-Execution Comparison | Draft 0.3 | `211ec96e7c5ba6065ea828f914ecb5d42d1162fce312894be90ae1fd1811db57` |

The Assessment (input 8), the C1–C3 Audit (input 9) and the Delegated-Execution Comparison (input 10) are `PROPOSED / NOT APPROVED` technical evidence inputs; none is an owner decision.

## 9. Revision log (Draft 0.1 → Draft 0.2)

| Item | Where applied |
|---|---|
| M-1 classification of carried constraints | §4 intro and "Constraints carried from other sources" |
| M-2 Option C conditional deferral / hidden gate | §1 Option C; §3 Option C closing paragraphs |
| M-3 consequences incomplete (C1–C3, D-03, Brief §6) | §3 Options A, B, C; §5 |
| M-4 UNIT-SCOPE-05 wording | §4 table |
| M-5 evidence bound | §2 "Evidence bound"; §3 Option C reasons |
| m-1 source basis | §2 intro; §8 |
| m-2 ORDER-04 exact sequence | §4 table |
| m-3 sole-writer wording | §4 table |
| m-4 recommendation label | §2 |
| m-5 UID-pool row source and qualifiers; I-1/I-2 reference | §4 table and constraints |
| m-6 status completeness and vocabulary | §6 |
| m-7 D-03 coordinator/writer relationship | §3 Options A, B; §5 |
| m-8 decision record | §7 |
| Unchanged | Option A, B and C definitions; the recommendation (Option C); all accepted decisions and gates; E2-D04, G0-VAL-E2, G0 OPEN; D6.6b NOT APPROVED; implementation NOT AUTHORIZED; production NOT APPROVED; pre-start Ledger append NOT AUTHORIZED |

## 10. Revision log (Draft 0.2 → Draft 0.3)

| Item | Where applied |
|---|---|
| M-1A Access Ledger classification: third source (Coordinator Lifecycle Feasibility Adjudication Draft 0.2 §3, `OWNER-ACCEPTED`) added to the discrepancy record | §4, constraints list, first bullet |
| M-1B E2 read-only classification: ORDER-04 gate accepted; wider E2 design not settled by it; Adjudication §3 and Brief §2 labels recorded as a discrepancy | §4, constraints list, second bullet |
| Header baseline | Document line |
| Unchanged | Option C recommendation; owner's ability to reopen D-02.A at any time; Option A/B consequences and Brief §6 prerequisite; UNIT-IDENTITY-03 Option A; UNIT-SCOPE-05 Option B; ORDER-04 event order; HD-E2-09 and ABORT-02 scope; UID-pool authority scope; D-03, D-02.B, D-02.C OPEN; E2-D04, G0-VAL-E2, G0 OPEN; D6.6b NOT APPROVED; implementation NOT AUTHORIZED; production NOT APPROVED; pre-start Ledger append NOT AUTHORIZED |

## 11. Revision log (Draft 0.3 → Draft 0.4)

| Item | Where applied |
|---|---|
| New targeted C1–C3 source audit added as evidence input with exact SHA-256 | §8, input 9 |
| C1 conclusion strengthened by tracing 32 `loader.load*()` call sites and distinguishing data-read guard from launch intake | §2 |
| C2 pre-append serialization wording narrowed: Ledger append serialization and duplicate launch-authorization protection do not prevent earlier side effects | §2 and Option C reasons |
| C3 conclusion strengthened: no V3 UID allocator/lease authority found; experiment launch lease distinguished from UID lease | §2 |
| Evidence scope updated to include the targeted audit's 151-file search, untracked working-tree caveat and exclusions | §2 |
| Recommendation and owner choices | Unchanged: Option C remains technical recommendation; A/B/C remain available for owner decision |
| Accepted decisions, classification discrepancies, open domains and authorization gates | Unchanged |

The classification discrepancies in §4 (Access Ledger; wider E2 observer/design) are preserved and are not resolved by Draft 0.4.

## 12. Revision log (Draft 0.4 → Draft 0.5)

| Item | Where applied |
|---|---|
| M-1 Broker Draft 0.6 SHA-256 corrected to the Lab-verified value (`…52e18d13066c…`); the value `…52e18e13066c…` in Draft 0.4 does not match the actual file | §8, input 6 |
| M-2 Evidence bound restored for the whole document: pointer "each bounded as stated in the §2 evidence bound" restored to Option C reasons; bound extended to the Coordinator-lifecycle source inspection; not host-wide absence of supervisors/triggers/capabilities, not impossibility, not re-verified at runtime | §2 Evidence bound; §3 Option C reasons |
| m-1 C1 classification limitation (grep and month ranges; scripts not traced end to end) stated at the C1 statement | §2 C1 |
| m-2 Verdict label `MINIMAL V3 CAPABILITY REQUIRED` marked as the audit's label: not an owner decision, no ownership/mechanism/component assigned | §2 |
| m-3 Closing statement on non-resolution of the §4 discrepancies restored (dropped in Draft 0.4); Draft 0.4's own log completed by this log | §11 end; this §12 |
| Unchanged | Option C recommendation; A/B/C owner choices; owner's ability to reopen D-02.A at any time; §4 accepted decisions and discrepancy records; all gates and statuses |

## 13. Revision log (Draft 0.5 → Draft 0.6)

| Item | Where applied |
|---|---|
| Delegated execution classified as a possible execution arrangement of the Persistent Coordinator ("Persistent Coordinator with delegated execution", A-D); not a fourth owner option and not a separate lifecycle topology | §1 clarification on Option A |
| Result of Delegated-Execution Comparison Draft 0.3 included: Persistent, On-Demand and Persistent with delegated execution each `NOT DEMONSTRATED`; no advantage of delegation demonstrated | §2 |
| Option A: selecting it does not by itself select delegated execution; separate technical and scope assessment listed; no process identity, credential model or writer mapping selected | §3 Option A |
| Option C: absence of a demonstrated delegation advantage does not resolve the choice between Persistent and On-Demand; owner may choose A or B as an architectural direction only | §3 Option C |
| Delegated execution changes none of the §4 boundaries; Ledger and wider-E2 discrepancies remain unresolved | §4 closing paragraph |
| Delegated identity, writer permissions, task persistence, dispatch journal, recovery mechanism, UID release/quarantine and systemd mechanism listed as outside this decision | §5 |
| Draft 0.3 added as input 10, `PROPOSED / NOT APPROVED` technical evidence | §8 |
| Unchanged | Option A, B and C owner option set; Option B text; Option C recommendation; owner authority to select A or B; accepted decisions and scope; C1–C3 audit findings; D-02.B/C, D-01, D-03 outside scope; all gates and non-authorization statuses; no new owner option or technical gate |

---

**Document status:** PROPOSED FOR OWNER DECISION. This document does not itself constitute an owner decision.