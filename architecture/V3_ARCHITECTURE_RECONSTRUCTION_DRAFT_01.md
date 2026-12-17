# Pi Shadow V3 — Architecture Reconstruction, Draft 0.1

**`DOCUMENTARY RECONSTRUCTION / DRAFT / NOT APPROVED`**

| Field | Value |
|---|---|
| Task | ARCH-RECON-001 (documentation only; push NOT AUTHORIZED) |
| Date | 2026-12-17 |
| Author | Claude (technical implementer) |
| Reviewer | ChatGPT (independent review PENDING) |
| Authority | None. This document approves no architecture, no decision, no gate and no implementation. It records what the imported historical baseline says, and what it does not say. |
| Repository state used | `main` at `69961452828cae9f6873c10ada69b20867279e1f` (verified with `git ls-remote origin refs/heads/main` at the start of the task; that SHA is the HEAD observed at that moment, not a claim about any later HEAD) |
| Latest imported continuity snapshot | R10.25 (2026-12-16) |

Status words follow [CLAUDE.md](../CLAUDE.md) §6. Where the task asked for the component statuses `ACCEPTED / PROPOSED / OPEN / NOT VERIFIED / HISTORICAL`, `ACCEPTED` is written as `OWNER-ACCEPTED` and is limited to the exact scope of the recorded decision in [DECISION_LOG.md](../DECISION_LOG.md).

---

## 1. Executive summary

1. **What V3 is meant to be.** A research laboratory that carries a market observation through scientific validation, economic evaluation, technical conformance and human review to a proposal for a Dry Run. Economically validated strategies are the goal, not documents. No automatic process approves Production; Human Approval is the only production gate ([PISHADOW_V3.md](../PISHADOW_V3.md) §1; Master R10.25 §2; Project Instructions §1, §4).
2. **The documented end-to-end lifecycle is one line.** The stage sequence, the stage boundaries and the hash-pairing rule between `StrategySpec`, generated artifact, Conformance and Final Confirmation exist only as short statements in the Master series (R10.25 §2) and in `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md` §4. A full-tree scan of the baseline found the stage vocabulary (Hypothesis Lab, StrategySpec, Economic Evaluator, Conformance, Final Confirmation, Dry Run) **only** in those two document families. None of the 255 `PHASE_1C_0_*` documents defines any of these stages.
3. **The only deeply documented subsystem is one narrow slice.** The Phase 1C-0 / D6.6b / G0 / E2-D04 material specifies, in great depth, how an experiment launch is authorized and isolated (Access Ledger, UID-pool lease, independent read-only observation, systemd identity, broker). It is a safety and isolation mechanism. It is **not** the V3 research architecture, and the baseline does not say which lifecycle stage uses it.
4. **No V3 implementation beyond documentation is reported, and runtime was not verified here.** The Owner stated on 2026-12-14 that V3 has no implementation code beyond documentation (Master R10.25 §3.1, `OWNER-REPORTED`); that statement was not re-checked. Earlier bounded searches, reported in Master R10.25 closeouts R10.3 and R10.4, found no production path, coordinator or worker in their search scope. No Lab, database, service, runtime or Production state was inspected in this task, so this document makes no independent statement about runtime. Every statement about runtime in it is a design statement, an owner- or executor-reported finding at a past date, or a bounded negative finding, never a measurement made here.
5. **Open governance question.** The pipeline stage list is carried by documents whose own status is working/proposed (Master: `WORKING CONTINUITY RECORD`; Project Instructions: `proposed replacement`). No `DECISION_LOG.md` entry records Owner acceptance of the stage list. See gap G-18.
6. **Result.** This draft contains a component matrix, a flow, an evidence/lineage model, decision boundaries, and a register of 30 gaps (section 10), each with the smallest evidence that would resolve it. Section 8 and the gap register are the most important parts for a reviewer.

## 2. Scope and evidence methodology

**In scope.** Reconstruction of the documented intent and design of V3 from the imported historical baseline ([history/](../history/README.md)) and the current repository governance documents. Reading repository documents only.

**Out of scope.** No inspection of Lab, DB, services, runtime or Production. No code, configuration, schema or deployment change. No target architecture. No resolution of any `OPEN` item, including E2-D04.

**Method.**

1. Verified the live branch HEAD, then worked through the 13 documents named in the task, to these depths: README and PISHADOW_V3 read in full; DECISION_LOG read with long table cells truncated in the listing (DL-014 and DL-015 read in full); CLAUDE.md taken from the session's loaded instructions, not re-read from disk; CURRENT_STATE and NEXT_ACTIONS read in part during this task (they were written by earlier tasks of this session); baseline 00, 01, 03, 04 and the R10.25 Current State read in full; baseline 02 (Collaboration Protocol) read in lines 1–60 and by headings only; the R10.25 Master (253 KB) read in the sections listed in section 11.1, the remainder searched by heading and keyword, not read line by line.
2. Full-tree keyword scan of `history/v3-baseline/` for the stage vocabulary and the topics listed in the task. Result in section 11.2.
3. Read, for the deployment/runtime boundary, the Production V3 Integration Design Proposal Draft 0.8, the Existing Infrastructure Reuse Mapping Draft 0.4 (selected sections), and the Production Deployment-Topology Decision Brief Draft 0.3 (headings and §3 only).
4. Hashes in section 11 are the SHA-256 values recomputed from the imported bytes and listed in the [provenance register](../history/PROVENANCE_REGISTER.md); they were not copied from any historical manifest. The five historical manifest conflicts are not resolved here (see G-20).
5. Every claim in sections 3 to 9 carries a source tag `[S#]` that resolves in section 11.1, with a section or line locator where useful. Line numbers refer to the byte-identical imported files.

**Evidence classes used.** `STATED` (a source states it), `DERIVED` (reasoning from stated facts; marked as such), `NOT STATED` (the sources are silent). Nothing in this document is `VERIFIED` against a running system.

**Treatment of status inside historical sources.** A later draft is not an accepted decision. Words such as `OWNER-ACCEPTED`, `PROPOSED`, `NOT APPROVED` are reported exactly as the source gives them and are not re-asserted.

## 3. System purpose and lifecycle

### 3.1 Purpose

- V3 is "a new research laboratory". V2 is a legacy/shared runtime and a source of lessons, "not an architecture to copy automatically" `[S2 §1; S12 §1]`.
- The end goal is "a traceable path from market data to a scientifically validated, economically evaluated, technically executable and human-reviewed proposal for a Dry Run" (paraphrased from the Bulgarian original) `[S2 §1]`.
- Three separations are stated and carried by this repository's own governance: scientific evidence ≠ economic evaluation ≠ production decision; Human Approval is the only production gate `[S-GOV PISHADOW_V3.md §1]`.

### 3.2 Documented lifecycle (as stated, in order)

`[S12 §2 lines 78–98]`, same text in `[S2 §4]`:

```
market data → discovery → hypothesis → scientific validation → strategy research →
economic evaluation → Factory compile/package → Conformance → Final Confirmation →
Candidate Review → Human Approval → Dry Run
```

Production is outside this sequence: "Production is outside the automatic pipeline and requires a separate explicit human decision" (paraphrased) `[S2 §4]`.

### 3.3 Stage boundaries as stated

| Stage | What the sources say it does | What the sources say it must not do | Source |
|---|---|---|---|
| Discovery | Identifies phenomena | Decide whether they are profitable | S2 §4; S12 §2 |
| Hypothesis Lab | Formalizes testable hypotheses and protocols | — | S2 §4 |
| Calibration & Null Models | Must be calibrated before a method is eligible for Scientific Validation | — | S2 §4; S12 §2 |
| Scientific Validation | Verifies scientific claims | Take economic or production decisions | S2 §4 |
| Strategy Research | Creates immutable, versioned `StrategySpec vN` | — | S2 §4; S12 §2 |
| Economic Evaluator | Evaluates the same frozen `StrategySpec` | Change it | S2 §4; S12 §2 |
| Bot Factory ("Factory") | Compiles/packages the same `StrategySpec` | Perform economic selection; modify the spec | S2 §4; S12 §2 |
| Conformance | Verifies the exact pair `StrategySpec` hash + artifact hash and the execution semantics; economic evaluation is not accepted before Conformance PASS | — | S2 §4; S12 §2 |
| Final Confirmation | Verifies the same pair on independent data | — | S2 §4; S12 §2 |
| Candidate Review | Prepares the dossier | Approve (`DERIVED`: Human Approval is stated to be the only gate) | S2 §4 |
| Human Approval | The only gate for a Dry Run | — | S2 §4 |
| Production | Separate explicit human decision, outside the automatic pipeline | — | S2 §4 |

`NOT STATED` for every row above: inputs, outputs, schemas, failure outcomes, owners, and the location of any implementation. See section 10.

## 4. High-level architecture diagram

Two diagrams are given, because the sources describe two unrelated levels and do not connect them. Edge support is classified; the full edge register is in section 10.3.

### 4.1 Research lifecycle (as stated)

Legend. Solid arrow: relationship stated in words in a source (a named input or a hash-pairing rule). Dashed arrow: ordering only (the stage appears next in the one-line sequence; no interface, artifact or contract is stated). Dotted arrow: a stated precondition that is not part of the linear sequence. Boxes with a thick outline are artifacts named in the sources; no schema is stated for any of them.

```mermaid
flowchart LR
    MD["Market data<br/>(Market Research Data contract)"]
    DISC["Discovery"]
    HYP["Hypothesis Lab"]
    CAL["Calibration & Null Models"]
    SV["Scientific Validation"]
    SR["Strategy Research"]
    SPEC[["StrategySpec vN<br/>(immutable, versioned)"]]
    EE["Economic Evaluator"]
    FAC["Bot Factory<br/>compile / package"]
    ART[["Generated artifact<br/>(artifact hash)"]]
    CONF["Conformance"]
    FC["Final Confirmation<br/>(independent data)"]
    CR["Candidate Review"]
    HA["Human Approval<br/>(only gate)"]
    DR["Dry Run"]
    PROD["Production<br/>(separate explicit human decision,<br/>outside the automatic pipeline)"]
    EXEC["Execution & Cost data<br/>(separate contract)"]

    MD -.-> DISC -.-> HYP -.-> SV -.-> SR
    CAL -. "precondition: method must be calibrated" .-> SV
    SR --> SPEC
    SPEC -- "evaluates the exact frozen spec" --> EE
    SPEC -- "packages the same spec, unmodified" --> FAC
    FAC --> ART
    SPEC -- "hash pair" --> CONF
    ART -- "hash pair" --> CONF
    CONF -- "PASS required before economic evaluation is accepted" --> EE
    SPEC -- "same pair" --> FC
    ART -- "same pair" --> FC
    EE -.-> CR
    FC -.-> CR
    CR -.-> HA -.-> DR
    HA -. "separate decision, not automatic" .-> PROD
    EXEC -. "kept separate from research data; ASSUMED vs MEASURED labels" .- MD
```

Reading notes (each is a limit of the sources, not a design choice):

- Solid arrows into `EE`, `FAC`, `CONF`, `FC` come from stated rules, not from a defined interface.
- The edges `EE → CR`, `FC → CR` and `CR → HA` are drawn dashed because the sources give only the sequence order. Whether Candidate Review consumes Economic Evaluator output, Final Confirmation output, or both is `NOT STATED`.
- The position of `CAL` is `NOT STATED`; it is drawn as a precondition because that is the only wording used.
- The stage `Strategy Research → StrategySpec` and the input of `Strategy Research` are stated only as "creates"; what it consumes from `Scientific Validation` is `NOT STATED`.

### 4.2 Experiment-launch authority chain (E2-D04 design, PROPOSED / NOT APPROVED)

Source: Production V3 Integration Design Proposal Draft 0.8 `[S10 §3, §4, §8]`, with the owner-accepted event order of DL-006 `[S-DL]`. All boxes are logical roles, not processes.

```mermaid
flowchart TB
    COORD["V3 launch coordinator<br/>(orchestration, correlation,<br/>failure reconciliation)"]
    UIDP["UID-pool authority<br/>(UID allocation and lease lifecycle)"]
    SYSD["systemd manager<br/>(actual unit / InvocationID)"]
    PRE["Pre-start attestation<br/>(PIDFD → unit/InvocationID,<br/>cgroup cross-check)"]
    E2["Independent E2 observer<br/>(read-only observation;<br/>evidence)"]
    LW["Trusted Ledger writer<br/>(Access Ledger append / recovery)"]
    LEDGER[("Access Ledger<br/>(single exclusivity source of truth)")]
    WORK["Experiment worker<br/>(per-invocation leased UID;<br/>not a Ledger writer)"]
    BRK["Broker<br/>(per-message PIDFD; checks Ledger + UID lease)"]

    COORD -- "1 prepare attempt, reserve lease" --> UIDP
    COORD -- "2 request activation of a fresh unit" --> SYSD
    SYSD -- "3 actual identity" --> PRE
    PRE -- "4 attested identity" --> E2
    E2 -- "5 durable terminal evidence" --> LW
    LW -- "6 durable append" --> LEDGER
    LEDGER -- "7 worker start permitted" --> WORK
    WORK -- "direct client; no proxy" --> BRK
    LEDGER -. "authorization record" .-> BRK
    UIDP -. "lease record" .-> BRK
```

The numbered edges 2–7 (activation through worker start) correspond to the Owner-accepted event order `HD-E2-D04-ORDER-04` (DL-006): unit activation → PIDFD/InvocationID attestation with cgroup cross-check → independent E2 read-only gate → durable Ledger append → worker start. The reservation of the UID lease before activation (edge 1) and the exact process mapping of the coordinator, the writer and the pre-start helper are **not** part of that decision (DL-006 scope: "event ordering only"; DL-004: responsibility boundary only).

The two diagrams are **not connected** on purpose. The sources do not say which research stage launches an experiment worker. See G-25.

## 5. Component responsibility matrix

Field meanings follow the task. `NOT STATED` means the imported sources are silent; it is never filled in by inference.

### 5.1 Research lifecycle components

| Component | Purpose | Inputs | Processing (documented only) | Outputs | Consumers | Contract / invariants | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| Market data / observation scope | Supply research data inside the observation territory | NOT STATED | NOT STATED | Market Research Data (a contract separate from Execution & Cost) | NOT STATED | `loaded_symbols ⊆ observation_territory`; `get_observation_territory()` is the single source of truth for observation scope; four times kept distinct: `event_time`, `exchange_time`, `received_time`, `availability_time`; no look-ahead | S2 §5; S12 §2 | Invariants documented, owner acceptance NOT VERIFIED (G-18). Whether the named function exists in V3: NOT VERIFIED (G-08) |
| Execution & Cost data | Cost and execution evidence | NOT STATED | NOT STATED | NOT STATED | NOT STATED | Separate contract from Market Research Data; historical costs without real quote/execution evidence are labelled `ASSUMED`, not `MEASURED` | S2 §5; S12 §2 | Invariant documented; contract OPEN (G-09) |
| Discovery | Identify phenomena | NOT STATED | Identifies phenomena | NOT STATED | Hypothesis Lab (sequence only) | Does not decide profitability | S2 §4 | Documented as one line; no design source (G-01) |
| Hypothesis Lab | Formalize testable hypotheses and protocols | NOT STATED | Formalization | NOT STATED | NOT STATED | — | S2 §4 | One line only (G-01) |
| Calibration & Null Models | Calibrate methods before validation | NOT STATED | NOT STATED | NOT STATED | Scientific Validation (eligibility) | A method must be calibrated before it is eligible for Scientific Validation | S2 §4 | One line only (G-01, G-07) |
| Scientific Validation | Test scientific claims | NOT STATED | Tests claims | NOT STATED | Strategy Research (sequence only) | No economic or production decision | S2 §4 | One line only (G-01, G-16) |
| Strategy Research | Create versioned strategy specifications | NOT STATED | Creates `StrategySpec vN` | `StrategySpec vN`, immutable and versioned | Economic Evaluator, Bot Factory, Conformance, Final Confirmation | `StrategySpec` immutable once created | S2 §4; S12 §2 | One line only; spec schema NOT STATED (G-02) |
| Economic Evaluator | Economic evaluation | The exact frozen `StrategySpec` | Evaluates it; does not change it | NOT STATED | NOT STATED (Candidate Review by sequence) | Not accepted before Conformance PASS | S2 §4; S12 §2 | One line only; ordering unclear (G-15) |
| Bot Factory | Compile/package the spec into an artifact | The same `StrategySpec` | Compiles/packages; no economic selection; no modification | Generated artifact | Conformance, Final Confirmation | Not an economic selection engine | S2 §4; S12 §2 | One line only; artifact undefined (G-03) |
| Conformance | Technical conformance | Exact pair: `StrategySpec` hash + artifact hash | Verifies the pair and execution semantics | PASS/FAIL (inferred from "PASS"; format NOT STATED) | Gate on acceptance of economic evaluation | Economic performance is not conformance; PASS precedes acceptance of economic evaluation | S2 §4; S12 §2 | One line only (G-04) |
| Final Confirmation | Confirm the same pair on independent data | Same pair; "independent data" | Verification | NOT STATED | NOT STATED | Independent data (definition NOT STATED) | S2 §4; S12 §2 | One line only (G-05) |
| Candidate Review | Prepare the dossier for the human decision | NOT STATED | Prepares dossier | Dossier | Human Approval | Human Approval is the only gate, so review does not approve (`DERIVED`) | S2 §4 | One line only (G-06) |
| Human Approval | The only gate for a Dry Run | The dossier (inferred; NOT STATED) | Human decision | Approval record (format NOT STATED) | Dry Run | Only gate; no automatic process approves | S2 §4; S12 §2; PISHADOW_V3.md §1 | The principle is documented; the record format is NOT STATED (G-06) |
| Dry Run | Pre-production run after Human Approval | NOT STATED | NOT STATED | NOT STATED | NOT STATED | Distinct from Production | S2 §4 | Term only (G-06) |
| Production | Real trading | Separate explicit human decision | Outside the pipeline | — | — | Never automatic | S2 §4; DECISION_LOG §C | NOT APPROVED; NOT AUTHORIZED (reserved to the Owner) |

Status of every row in 5.1: the stage text is `DOCUMENTED` in working documents. Owner acceptance of the stage text as an architecture decision is `NOT VERIFIED` (G-18). No row is `OWNER-ACCEPTED` in the sense of [DECISION_LOG.md](../DECISION_LOG.md).

### 5.2 Experiment-launch components (E2-D04 slice)

Logical roles from Production V3 Integration Design Proposal Draft 0.8 §3 `[S10]`. "Status" combines the proposal status (`PROPOSED / NOT APPROVED`) with the narrow owner decisions in the decision log.

| Component | Purpose | Inputs | Processing | Outputs | Consumers | Contract / invariants | Evidence | Status |
|---|---|---|---|---|---|---|---|---|
| V3 launch coordinator | Own one launch/resume attempt: orchestration, correlation, failure reconciliation | Experiment registration and launch request | Orchestration only | `launch_attempt_ref` (correlation key) | UID pool, E2, Ledger join, reconciliation | Must not become UID allocator, E2 observer, broker or alternate Ledger authority; `launch_attempt_ref = launch_id` (correlation, no independent durability) | S10 §3, §8; DL-004; DL-011 | Responsibility boundary OWNER-ACCEPTED (DL-004); process/unit mapping OPEN (D-02.A KEEP OPEN, DL-014) |
| Trusted Ledger writer | Perform Access Ledger append/close/recovery mutations | Validated lease, E2 evidence, attested identity | Append via the existing Ledger | Access Ledger authorization record | Broker, reconciliation | One OS-enforced writer principal; workers have no Ledger mutation authority; `recover_uncertain()` belongs to the same writer identity; no second Ledger | S10 §3, §6; DL-008; DL-009 | Requirement OWNER-ACCEPTED; effective OS authorization NOT PROVEN; writer principal OPEN (D-03) |
| UID-pool authority | Allocate/reserve UIDs; manage per-invocation lease lifecycle | Reservation request | Allocation, lease lifecycle | `uid_lease_ref`, target UID, namespace and lifecycle state | Coordinator, E2 correlation, broker | No Ledger mutation authority; no scientific launch authorization; UID possession is not authorization | S10 §3, §8; DL-010 | Scope OWNER-ACCEPTED; durable lease anchor conditional and NOT PROVEN |
| Independent E2 observer | Read-only observation and evidence | Declared scope, lease, attempt reference | Whole-visible `/proc` observation per the approved scope | E2 observation ID and per-class results | Coordinator gate, audit/review | Read-only; does not terminate, clean or recover; separate from downstream disposition evidence | S10 §4 Stage C; S12 §5.1 | Evidence schema, persistence, retention, owner, reviewer: OPEN (HD-E2-07). Per-Class acceptance: NOT APPROVED |
| systemd manager | Provide actual unit/InvocationID after activation | Activation request | Activation | Actual unit and InvocationID | Ledger record, broker binding | Caller-supplied names, env values, PIDs or UIDs are not identity proof | S10 §4 Stage B | Mechanism OPEN (D-02.B, D-02.C) |
| Experiment worker | Run the experiment | Lease-owned UID; broker | Execution | Experiment results (NOT STATED) | Broker | Direct broker client, no proxy; never a Ledger writer | S10 §3; DL-002 | HD-E2-09 OWNER-ACCEPTED; worker UID selection and broker implementation OPEN |
| Broker | Authenticate and authorize each request | Per-message PIDFD; Ledger record; UID lease | Authorization | Accepted/denied request | Worker | Authorization principal `(unit, InvocationID)`; does not trust client-supplied identity; does not rerun E2 | S10 §3; DL-002 | Broker support Contract Draft 0.6 §3: NOT ADOPTED (S12b §4) |
| Access Ledger | Exclusivity source of truth | Writer mutations | — | Launch authorization state; state `RUNNING` means durable authorization/lease recorded, not that a worker started | Broker, reconciliation | Single source of truth; a new unit name once materialized is never reused (Variant A) | S12 §5.1; DL-003; DL-013 | Concept OWNER-ACCEPTED; production path and caller: NOT FOUND in inspected scope (S12 closeout R10.3) |

## 6. Data/artifact flow and contracts

### 6.1 Research lifecycle

| Artifact / data | Producer | Consumers | Stated contract | Not stated |
|---|---|---|---|---|
| Market Research Data | NOT STATED (V2 collectors are only "candidates to evaluate"; S13 §5.1) | NOT STATED | Observation territory subset rule; time semantics; separate from Execution & Cost | Schema, producer, lineage, freshness criteria |
| Execution & Cost data | NOT STATED | NOT STATED | `ASSUMED` vs `MEASURED` labels | Schema, producer, consumer |
| `StrategySpec vN` | Strategy Research | Economic Evaluator, Bot Factory, Conformance, Final Confirmation | Immutable, versioned; the same frozen spec is used downstream; hashed | Fields, hash algorithm, version scheme, storage |
| Generated artifact | Bot Factory | Conformance, Final Confirmation | Has a hash; paired with the spec hash | Format, contents, hash algorithm, storage |
| Conformance result | Conformance | Gate on economic evaluation | PASS precedes acceptance of economic evaluation | Result format, criteria, storage |
| Economic evaluation result | Economic Evaluator | NOT STATED | Evaluates the exact frozen spec; not accepted before Conformance PASS | Metrics, thresholds, format |
| Final Confirmation result | Final Confirmation | NOT STATED | Same pair, independent data | Definition of independence |
| Candidate dossier | Candidate Review | Human Approval | Prepared, not approved | Contents |
| Human Approval record | Owner | Dry Run | Only gate | Format, storage |

### 6.2 Experiment-launch slice

Producer and consumer relations stated in Proposal Draft 0.8 §8 `[S10]`:

| Data | Producer / authority | Consumers | Must not become |
|---|---|---|---|
| `launch_attempt_ref` | Coordinator | UID pool, E2, Ledger join, reconciliation | A credential or authorization |
| `uid_lease_ref`, target UID, namespace/lifecycle | UID-pool authority | Coordinator, E2 correlation, broker | Scientific authorization |
| E2 observation ID and results | Independent E2 observer / evidence store | Coordinator gate, audit/review | UID lifecycle or Ledger state |
| Actual unit/InvocationID | systemd manager, attested from the PIDFD | Ledger record, broker binding | A caller-supplied claim |
| Access Ledger launch authorization | Existing Ledger writer/store | Broker and reconciliation | UID allocator or E2 evidence store |
| Per-message sender identity | Kernel/systemd PIDFD path | Broker | A durable launch correlation alone |

"No derived status label replaces the underlying authority record" `[S10 §8]`.

### 6.3 Required distinctions (as asked by the task)

| Distinction | What the sources give | What they do not give |
|---|---|---|
| Research data vs execution and cost data | Two separate contracts; `ASSUMED`/`MEASURED` label | Either contract's content |
| Scientific validation vs economic evaluation | Different stages; validation does not take economic decisions | The handoff between them |
| `StrategySpec` vs generated artifacts | Spec is frozen and hashed; the Factory packages it; the artifact has its own hash | How the artifact hash is derived from the spec |
| Conformance vs economic performance | Conformance checks the hash pair and execution semantics; economic evaluation is not accepted before PASS | What conformance tests are |
| Candidate review vs human approval | Review prepares the dossier; Human Approval is the only gate | Dossier contents; approval record |
| Dry Run vs Production | Production is outside the pipeline and needs a separate explicit human decision | Anything about Dry Run beyond its position in the sequence |

## 7. Evidence, versioning and lineage model

### 7.1 Explicit requirements (stated)

- **Preserve evidence and lineage.** Nothing is deleted merely because it is no longer needed `[S2 §3 item 8; S12 §2]`. Superseded material is kept and marked, not rewritten `[S5 §5; PISHADOW_V3.md §1]`.
- **Compute once → persist once → reuse downstream; single source of truth; derived knowledge is never presented as primary evidence** `[S2 §3 items 4, 6]`.
- **V2 derived features are not V3 evidence** without explicit validation and acceptance `[S2 §5]`.
- **Source tracking.** For every data source: coverage, freshness, completeness, time semantics, version, lineage and a real consumer `[S2 §5]`.
- **Reporting discipline.** Distinguish `EXISTS`, `RUNNING`, `PRODUCING`, `CONSUMED`, `VERIFIED`; import ≠ call ≠ producer ≠ consumer `[S2 §3, §7]`.

### 7.2 Immutable or versioned artifacts and required hash relations

| Item | Immutability / versioning requirement | Hash relation required | Source |
|---|---|---|---|
| `StrategySpec vN` | Immutable, versioned | Spec hash is half of the pair checked by Conformance and Final Confirmation | S2 §4; S12 §2 |
| Generated artifact | Not stated as immutable | Artifact hash is the other half of the pair | S2 §4; S12 §2 |
| Access Ledger launch/resume attempt unit identity | A materialized unit name is never reused; each attempt has a fresh `launch_id` and a mapped unit name | Mapping `launch_id` ↔ unit name must be deterministic and reversible (naming policy only) | DL-005, DL-007, DL-012, DL-013 |
| Historical continuity files | Never edited; successors preserve predecessors | Per-revision SHA-256 manifests (five manifest conflicts exist in this import, G-20) | S5 §5; MANIFEST_CROSSCHECK |

### 7.3 Lineage keys that are explicitly defined

Only the E2-D04 slice defines lineage keys: `launch_attempt_ref` (= `launch_id`), `uid_lease_ref`, E2 observation ID, actual unit and InvocationID `[S10 §8]`. For E2, `parent_per_class_record_ref` is canonical and Per-Class `finding_refs` is a derived reverse index `[S12 §5.2, E2-D10]` (the D10 proposal is `PROPOSED / NOT APPROVED`).

**No end-to-end lineage key chain** from market data to a candidate is defined in the baseline (G-12).

### 7.4 Evidence lifecycle for E2

Evidence schema, persistence, retention/integrity, owner and reviewer are `OPEN` (`HD-E2-07`; cross-cutting items, S12 §5.2–§5.3). E2 observation/result evidence is kept separate from downstream disposition evidence `[S12 §5.1]`. Declared scope and actual coverage are recorded separately `[S12 §5.1]`.

## 8. Decision and approval boundaries

### 8.1 Who decides what

| Decision kind | Authority | Source |
|---|---|---|
| Architecture, policy, scope, risk acceptance | Owner, recorded in DECISION_LOG | PISHADOW_V3.md §3 |
| Production deployment or any production-affecting action | Owner (Human Approval) | PISHADOW_V3.md §3; DECISION_LOG §C |
| Task priorities, technical task definitions | ChatGPT within Owner-approved scope | PISHADOW_V3.md §3 |
| Implementation inside an approved task | Claude within stated scope; deviations reported | PISHADOW_V3.md §3 |
| Candidate Review | Prepares the dossier; Human Approval is the only gate for a Dry Run | S2 §4 |
| Human Approval | The only gate for a Dry Run | S2 §4 |
| Production | Separate explicit human decision; never automatic | S2 §4 |

### 8.2 Permission categories (stated)

Read-only inspection, documentary/design edit, sandbox implementation, Lab code/config/DB/runtime change, state-changing test and Production operation are distinct; permission for one does not grant another `[S2 §6]`. Silence is not approval `[S2 §6]`.

### 8.3 Current gate statuses (unchanged by this document)

From Current State R10.25 §4 `[S12b]` and the decision log:

| Item | Status |
|---|---|
| G0, G0-VAL-E2, E2-D04 | `OPEN` |
| D6.6b design | `NOT APPROVED` |
| D-02.A (coordinator lifecycle), D-01 (configuration-source principle) | `OPEN` (Owner: Option C, KEEP OPEN, DL-014) |
| D-02.B, D-02.C, D-03 | `OPEN` |
| HD-E2-01…08 | `OPEN` |
| Pre-start Ledger append | `NOT AUTHORIZED` |
| Implementation | `NOT AUTHORIZED` |
| Production | `NOT APPROVED / NOT AUTHORIZED` |
| Collaboration Protocol 2.1 | `DRAFT / NOT ACTIVE` |

The G0 definition (variant A, 2026-12-10): G0 = decisions plus defined and approved acceptance criteria; actual system evidence is obtained in G1–G2. This is a classification decision, not G0 approval `[S12 §3.2]`. The `Collaboration Protocol 2.1` row is from `[S12b §4]`.

## 9. Deployment/runtime boundary — only what is evidenced

| Statement | Evidence class | Source |
|---|---|---|
| V3 has no implementation code beyond documentation | `OWNER-REPORTED` (2026-12-14); not re-checked | S12 §3.1 |
| No production Access Ledger path, Ledger caller, coordinator unit or worker unit was found in the inspected scope; one V3 collector service and its timer were the only V3 units found by the filters | Bounded negative result from an owner-provided executor report, scoped to the search; not a host-wide absence claim | S12 closeout R10.3 |
| The Phase 1A registry is not the V3 Access Ledger path; the collector's directory variable belongs to an unrelated collector | Bounded source result | S12 closeout R10.3 |
| No production coordinator, worker, UID-pool producer, E2 evidence store or broker consumer is inferred from tests, the Phase 1A registry, collectors or V2 services | Statement of method | S12 closeout R10.4; S10 §2 |
| V2 collectors "were left running" and are believed cleaned of known problems; no blanket reuse is approved; V2 database/schema is a candidate to evaluate, not a V3 constraint | `OWNER-REPORTED` | S13 §1.1, §5.1–§5.2 |
| Unit mechanism, coordinator lifecycle, Ledger path/configuration source and writer OS principal are undecided | Open decisions | S12 §4; S14 §5; DL-014 |

Two things are kept apart here:

1. **No accepted or implemented production topology is evidenced.** The baseline contains no Owner-accepted production topology, and no source shows a deployed one (service layout, scheduler, queue, database design for V3, orchestration for research stages, Dry Run environment). The bounded negative findings above are limited to their search scope.
2. **Topology proposals and documentary designs do exist, and all remain proposed.** Examples in the baseline: the logical component model and flow of Production V3 Integration Design Proposal Draft 0.8 (`DOCUMENTARY PROPOSAL / NOT APPROVED`, S10), the Existing Infrastructure Reuse Mapping Draft 0.4 (`PROPOSED / NOT APPROVED`, S13), and the Production Deployment-Topology Decision Brief Draft 0.3 with its decision domains D-01, D-02.A, D-02.B, D-02.C and D-03 (`PROPOSED / NOT APPROVED`, S14; the Owner recorded KEEP OPEN for D-02.A and D-01, DL-014). They describe candidate roles and decision options, not a selected or accepted topology, and they select no concrete unit, path, account or mechanism. Section 4.2 draws one of them and labels it as such.

Everything about the "Lab" environment in the sources is an owner-supplied or executor-supplied report at a date, not a guarantee of current state.

**Proposed, not accepted:** Draft 0.8 explicitly proposes no second Ledger, no parallel UID journal, no broker proxy and no general orchestration layer `[S10 §1]`.

## 10. Gaps, contradictions and unresolved decisions

### 10.1 Gap register

Smallest evidence = the smallest piece of evidence or decision that would resolve the gap. No solution is proposed here.

| ID | Category | Gap | Smallest evidence to resolve |
|---|---|---|---|
| G-01 | Missing component definition | Discovery, Hypothesis Lab, Calibration & Null Models, Scientific Validation, Strategy Research, Economic Evaluator, Bot Factory, Conformance, Final Confirmation, Candidate Review and Dry Run have a one-line description each. A full-tree scan found the stage vocabulary only in the Master series and in Project Instructions (63 files, all in those two families); none of the `PHASE_1C_0_*` documents defines any of them | Either a located design source for each stage, or an explicit statement by the Owner/ChatGPT that none exists |
| G-02 | Missing component definition | `StrategySpec` fields, schema, version scheme, hash algorithm, immutability enforcement | A StrategySpec definition document or an explicit decision to define one |
| G-03 | Missing component definition | The Factory "compile/package" output: what the artifact is, its hash, how it relates to the spec hash | An artifact definition |
| G-04 | Missing component definition | Conformance: criteria, execution-semantics oracle, result format | A Conformance definition |
| G-05 | Ambiguous data contract | "Independent data" for Final Confirmation: independent of what, and how independence is enforced | A definition that names the datasets it must be independent of |
| G-06 | Missing component definition | Candidate dossier contents; Human Approval record format and storage; Dry Run definition and difference from Production | Definitions of the dossier, the approval record and Dry Run |
| G-07 | Missing component definition | Calibration & Null Models: position in the lifecycle and the meaning of "calibrated" | A definition of the eligibility criterion |
| G-08 | Runtime claim without primary evidence | `get_observation_territory()` is named as the single source of truth for observation scope, but the Owner states V3 has no implementation | Either the V3 definition of observation territory, or a statement that the name is a requirement on future code |
| G-09 | Ambiguous data contract | Market Research Data and Execution & Cost contracts: only their separation and the `ASSUMED`/`MEASURED` rule are stated | The two data contracts |
| G-10 | Ambiguous data contract | Four time fields are named; their derivation per source, and what makes data "available", is not defined | A time-semantics contract |
| G-11 | Missing evidence lifecycle | General evidence lifecycle (storage, retention, immutability, versioning of hypotheses and validation results). E2 evidence has an OPEN schema/persistence decision (HD-E2-07) | An evidence lifecycle definition; HD-E2-07 decision |
| G-12 | Undocumented lineage | No end-to-end lineage key chain from market data to candidate | A lineage specification |
| G-13 | Undocumented interface | Orchestration and workers for research stages: the proposal covers launch authorization only and states no general orchestration layer is proposed | An orchestration design for stages, or a statement that none is intended |
| G-14 | Unclear ownership | Owners of stage outputs; downstream lifecycle authority for non-clean E2 results (HD-E2-06 OPEN); evidence owner/reviewer (HD-E2-07 OPEN) | Owner decisions HD-E2-06 and HD-E2-07 |
| G-15 | Ambiguous ordering | Economic evaluation is listed before Factory and Conformance, yet its acceptance requires Conformance PASS. Whether evaluation runs on the spec only, or on the artifact, is not stated | A statement of what is evaluated and when acceptance occurs |
| G-16 | Undocumented interface | What Strategy Research consumes from Scientific Validation, and what Scientific Validation consumes from Hypothesis Lab and Calibration | Interface definitions |
| G-17 | Naming ambiguity (minor) | "hypothesis" (sequence) vs "Hypothesis Lab" (boundaries); "Factory" vs "Bot Factory"; "decision brief" vs "decision" in the E2 series | A naming convention |
| G-18 | Authority / status | The pipeline text is carried by working documents. Master R10.25 is a `WORKING CONTINUITY RECORD`; Project Instructions `01` says `proposed replacement`; the later candidate `01…DRAFT_03` is `PROPOSED / NOT INSTALLED`; the installed Project copy is `NOT VERIFIED`. DECISION_LOG records no acceptance of the stage list | An Owner decision, or a statement that no acceptance is intended |
| G-19 | Conflicting historical versions | Baseline files 00, 03, 04 are a 2026-12-10 snapshot declared replaced for day-to-day use by Master R10.25. Their file-hash table refers to documents (R30 design, G0-3, M2, DB1, A1(2)) not present in this import | The missing documents, or a note that they are not recoverable |
| G-20 | Conflicting historical versions | Five historical manifests list hashes that differ from the imported bytes (ten entries, including Proposal Draft 07, Contract Draft 23, UID Producer/Broker Binding Contract Draft 05, Human Decision Sheet Draft 44, Register Drafts 018–021 and 059, Master R6.9); two manifests list absent files (a Master R8.9 and a pasted-markdown source). Preserved unresolved | Evidence from the source host, or an Owner decision |
| G-21 | Source absent from the baseline | Documents referenced as authoritative in R10.25 but not found in the import: D6.6b R30 Erratum 1 isolation design, G0-3, M2, DB1, A1(2), Project Instructions Draft 0.3 (filename searches, section 11.3) | Publication review and import of those files, or confirmation of their absence |
| G-22 | Source excluded from the repository | The full conversation archive (`New Text Document.md`) is not imported. The Master quotes "project-history passages" for D6.5/D6.6 (broker identity, PIDFD resolution), Phase 1A and Phase 1B from it; those passages are therefore second-hand here | Owner decision on a publication review, then import |
| G-23 | Runtime claim without primary evidence | All "Lab" findings in the baseline are reported snapshots (bounded, dated, executor- or owner-reported) | A separately authorized read-only inspection (not part of this task) |
| G-24 | Dependency not proven | Production path, coordinator, worker, UID-pool producer, E2 evidence store, broker consumer: none found; D-02.A, D-02.B, D-02.C, D-03, D-01 are OPEN | Technical evidence listed in Topology Brief Draft 0.3 §9; an implementation source |
| G-25 | Undocumented interface | Which research stage launches an experiment worker, and which stage owns E2 results. The experiment-launch chain is unconnected to the lifecycle | A statement of which stages use the launch chain |
| G-26 | Dependency not proven | V2 collectors and PostgreSQL: scope of "collectors" is not enumerated; quality is `OWNER-REPORTED` only | Enumeration, data-contract and lineage evidence per collector (Reuse Mapping Draft 0.4 §5.1) |
| G-27 | Undocumented interface | No failure/rejection/return paths between stages (what happens on a failed validation, a Conformance FAIL, a Final Confirmation FAIL, a rejected dossier) | A lifecycle outcome definition |
| G-28 | Proposed choice still open | Process mapping of coordinator, trusted writer and pre-start helper; helper vs coordinator; unit mechanism; durable pre-append anchor; global non-reuse enforcement without permanent project-level history (audit closed at `NOT PROVEN`) | Items listed in Topology Brief Draft 0.3 §9 and proof obligation in R10.25 Current State §3 |
| G-29 | Proposed choice still open | E2 aggregation precedence, thresholds, D6E/R16 mapping, allowlist, timeout/cost envelope, root/M2 exclusion; Per-Class and D6.6b `NOT APPROVED` | HD-E2-01…08 decisions |
| G-30 | Continuity claim outside the repository | Claims that continuity packages are installed in a private ChatGPT Project (R10.20…R10.25) are about a system outside this repository | Out-of-repository verification; not needed for this reconstruction |

### 10.2 Contradictions and tensions found

1. **Ordering vs acceptance gate (G-15).** Sequence: `economic evaluation → Factory → Conformance`. Rule: economic evaluation "is not accepted before Conformance PASS". Both statements are in the same source; they are reconcilable only if evaluation may run before conformance and be accepted later. The sources do not say so.
2. **Authority of the stage text (G-18).** The Master calls §2 "non-negotiable" while calling itself a working record; the instructions that carry the same text call themselves proposed.
3. **Replaced snapshot vs current rule.** Master R10.25 states it replaces the older 00/03/04 for day-to-day continuity and "does not replace" `01` and `02`. The `01` copy in the baseline and the `Instruction/…DRAFT_02` copy differ only in the closing continuity paragraph; the two continuity entry points they name differ (`00_START_HERE` vs a dated current-state file). The installed version is not evidenced (G-18).
4. **Stale G0 pointers.** The 2026-12-10 Authority Index lists `A1(2)` as an earlier assessment needing update; it also states that A1(2) is outdated on variant A. This is internal to a historical snapshot and consistent with it being historical.
5. **No contradiction was found between the stage text in Master R10.25 §2 and in `01` §4**; the stage list and the invariants match (the `Bot Factory` / `Factory` naming aside).

### 10.3 Edge register for the diagrams (self-check)

Section 4.1:

| Edge | Support | Producer → consumer clear? |
|---|---|---|
| market data → discovery → hypothesis → scientific validation → strategy research | Sequence only | No (G-01, G-16) |
| calibration → scientific validation | Stated precondition | Not a data flow |
| strategy research → `StrategySpec` | Stated ("creates") | Producer clear; consumers clear |
| `StrategySpec` → economic evaluator | Stated | Yes |
| `StrategySpec` → Factory; Factory → artifact | Stated | Producer/consumer clear; artifact undefined |
| `StrategySpec` + artifact → Conformance | Stated (hash pair) | Yes |
| Conformance PASS → acceptance of economic evaluation | Stated | A gate, not a data flow (G-15) |
| `StrategySpec` + artifact → Final Confirmation | Stated | Yes |
| economic evaluator / Final Confirmation → Candidate Review | Sequence only; which output Candidate Review consumes is not stated | No |
| Candidate Review → Human Approval → Dry Run | Sequence only | No |
| Human Approval → Production | Stated as a separate, non-automatic decision | Not a flow |
| Execution & Cost vs Market data | Stated separation | Not a flow |

Section 4.2: edge 1 and the two dotted "authorization record" and "lease record" edges to the broker are taken from Proposal Draft 0.8 (`PROPOSED`), not from an accepted decision. Edges 2 to 7 follow DL-006's order (event ordering only); the labels are paraphrases. Edge 7 ("worker start permitted") paraphrases the accepted order `durable Ledger append → worker start`. No edge represents implemented software.

### 10.4 Items checked for incorrectly treating a proposal as accepted

| Item | Where it could be read as accepted | Actual status in the source |
|---|---|---|
| Logical component model (coordinator, writer, UID pool, E2, broker) | Section 4.2 and 5.2 of this document | Proposal Draft 0.8 `DOCUMENTED — NOT APPROVED`; only the narrow owner decisions DL-002…DL-014 apply |
| Reuse of V2 collectors/PostgreSQL | Section 9 | `PROPOSED / NOT APPROVED` mapping; owner-reported context; no blanket approval |
| Topology options persistent vs on-demand | Section 8.3 | Brief Draft 0.3 `PROPOSED / NOT APPROVED`; Owner chose KEEP OPEN |
| D10 attribution proposal | Section 7.3 | `PROPOSED / NOT APPROVED`; reviews are not policy acceptance |
| Collaboration Protocol 2.1; Project Instructions Draft 0.3 | Section 8 | `DRAFT / NOT ACTIVE`; `PROPOSED / NOT INSTALLED` |

## 11. Source register

### 11.1 Sources relied on

Hashes are the SHA-256 values recomputed from the imported bytes (provenance register). "Source ID" is the import identifier, not a project identifier. Paths are repository-relative.

| Tag | Path | Source ID | SHA-256 | Title / version / date | Stated status | Sections used | Establishes | Does NOT establish | Currency |
|---|---|---|---|---|---|---|---|---|---|
| S1 | `history/v3-baseline/00_PI_SHADOW_V3_START_HERE.md` | SRC-0001 | `2ecb0a2c404d64ca9493273a0bd7bc4c326945e7a4321fda0688f6562e71ae19` | Start Here, no version in name | Entry point; does not approve architecture or phases | §1–§5 | Reading order, status vocabulary, "do not turn PROPOSED into ACCEPTED" | Any design content | HISTORICAL (replaced for day-to-day use by R10.25) |
| S2 | `history/v3-baseline/01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md` | SRC-0002 | `031703ba7c50d63aff4ef49706bf2bf4cb970364db8f3cc9f082399485ede1e4` | Project Instructions | "proposed replacement for the legacy V2-oriented project instructions" | §1, §3, §4, §5, §6, §7 | Stage boundaries, invariants, permission categories, status words | Stage interfaces, owner acceptance | Cited by R10.25 as not replaced; its own status is `proposed` (G-18) |
| S3 | `history/v3-baseline/02_PI_SHADOW_COLLABORATION_PROTOCOL.md` | SRC-0003 | `c1f5ca168ea9c11ed71c898e367e30d727657efb068c65dc85f88218ee2457a2` | Collaboration & Execution Protocol, "2.0 draft" | Draft | §1–§2 and structure | Working model, source-of-truth order | Architecture | Draft; Project copy NOT VERIFIED |
| S4 | `history/v3-baseline/03_PI_SHADOW_V3_CURRENT_STATE.md` | SRC-0004 | `bfc76b44c0e432df71fce10081573b8b3951b029d6100e132407fd1916036bb3` | Current State snapshot 2026-12-10 | Documentary, not a live measurement | §1–§5 | State at 2026-12-10 | Current state | HISTORICAL |
| S5 | `history/v3-baseline/04_PI_SHADOW_V3_AUTHORITY_INDEX.md` | SRC-0005 | `df3eea22f573453af24115e37f086311bc01d779111b14d279473c7720b19a33` | Authority & Evidence Index 2026-12-10 | Snapshot | §1–§5 | Source priority order, supersession rule | Current authority | HISTORICAL |
| S6 | `history/v3-baseline/Instruction/01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_02.md` | SRC-0008 | `092c8551c0c968b6154a8ccb3dc77b608f5993aed46bb4364e5cad0be28a16a3` | Project Instructions Draft 02 | Draft | Whole (compared with S2) | Same stage text as S2; differs only in the closing continuity paragraph | Acceptance | Draft; later than S2 by its continuity pointer (R10.14-era current state); which of S2/S6 is the installed version: `NOT VERIFIED` (G-18) |
| S12 | `history/v3-baseline/R10.25/PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.25.md` | SRC-0372 | `4f730ace03839cbb15ecce0875c310088852e186f926ddd2cee7ba9f8fce9d35` | Master Continuity & Current Authority, R10.25, 2026-12-16 | `WORKING CONTINUITY RECORD`; "document-derived, not live-state verification" | Header; §0, §1, §2, §3.1–§3.3, §4 (inventory), §5, §6; closeouts R8.0, R10.3, R10.4 | Latest continuity snapshot; pipeline text; gate statuses; owner decisions as transcribed; bounded negative findings | Live state; runtime facts; stage interfaces | CURRENT (latest imported snapshot); not an authority above phase documents |
| S12b | `history/v3-baseline/R10.25/PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.25.md` | SRC-0371 | `de6358783a555fb41626f34fc9f0c7aa696e8624824bea0dd0082497f6c58c3b` | Current State, R10.25 | "DERIVED OPERATIONAL SNAPSHOT — NOT AN AUTHORITY DOCUMENT" | §1–§8 | Active thread; accepted vs open list; installation status of continuity files | Authority | CURRENT as a projection of S12 |
| S12c | `history/v3-baseline/R10.25/PHASE_1C_0_E2_D04_OWNER_DECISION_RECORD_D02A_D01_KEEP_OPEN_2026-12-16_R10.25.md` | SRC-0370 | `4b6271937178b2dae6c0f2d81f5eb28c102cfa1e0442806302c492416e182476` | Owner direction record | Owner direction | Cited through S12/S12b only (not read in full) | KEEP OPEN for D-02.A and D-01 | Technical acceptance | CURRENT |
| S10 | `history/v3-baseline/R10.12/PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_08.md` | SRC-0245 | `afd3024c44c37eb5f389aa7c7802d39b822a6983cd1a4c0c13ba42986950d4cc` | Production V3 Integration Design Proposal, Draft 0.8 | `DOCUMENTARY PROPOSAL / NOT APPROVED` | §1, §3, §4, §8, §12 and the revision records | Logical roles, stage flow, data contracts for the launch slice | Implementation, production path, concrete values | Latest numbered draft of this series in the import; currency relative to R10.25 pointers NOT VERIFIED |
| S13 | `history/v3-baseline/R10.13/PHASE_1C_0_E2_D04_EXISTING_INFRASTRUCTURE_REUSE_MAPPING_DRAFT_04.md` | SRC-0277 | `c2562d8d82676a53f5ca191093c4ab35a233674a1fab3841ccadd866c9c04787` | Existing Infrastructure Reuse Mapping, Draft 0.4, 2026-12-14 | `ARCHITECTURAL RECOMMENDATION — PROPOSED / NOT APPROVED` | §1, §5.1–§5.2 (headings checked for the rest) | V2 as asset, not constraint; collectors and database "to evaluate" | Reuse approval | Latest numbered draft in the import |
| S14 | `history/v3-baseline/R10.24/PI_SHADOW_V3___Production_Deployment-Topology_Decision_Brief_DRAFT_03.md` | SRC-0363 | `d24526adc661a056f1beb1c3aceb6f8b13e847662277111219d7cd4da7ed4aed` | Deployment-Topology Decision Brief, Draft 0.3 | `PROPOSED / NOT APPROVED` | Headings and §3, §5 titles | Decision domains D-01, D-02.A/B/C, D-03 | Any decision | CURRENT as the topology brief; D-02.A and D-01 recorded KEEP OPEN afterwards |
| S-GOV | `PISHADOW_V3.md`, `README.md`, `DECISION_LOG.md`, `CLAUDE.md`, `CURRENT_STATE.md`, `NEXT_ACTIONS.md` | not applicable (repository documents) | not applicable | Repository governance, 2026-12-16/17 | As stated in each | Whole documents | Roles, decision authority, three separations, DL-001…DL-015 | Runtime state; acceptance of the stage list | CURRENT (not imported) |
| S-DL | `DECISION_LOG.md` DL-002…DL-014 | not applicable | not applicable | Transcribed 2026-12-16 from R10.25 Master (SHA-256 `4f730ace…9d35`) | `OWNER-ACCEPTED` with stated scope | Whole entries | Narrow E2-D04 decisions | Technical acceptance of any architecture | CURRENT |

Hashes not listed for S-GOV rows because those are repository documents under normal version control, not imported originals.

### 11.2 Topic inventory (Workstream A)

For each topic: what was found, and whether any dedicated source exists. "Only S2/S12" means only the one-line statements.

| Topic | Sources found | What they establish | What they do not establish | Dedicated design source? |
|---|---|---|---|---|
| Market data and observation scope | S2 §5; S12 §2; S13 §5.1–§5.2; S12 closeout R10.3 | Invariants; separation of data contracts; V2 collectors/DB as evaluation candidates; Phase 1A registry is not the Ledger | Data contract, schema, producer | None |
| Discovery and research | S2 §4; S12 §2 | Discovery identifies phenomena | Mechanism | None |
| Hypothesis Lab | S2 §4; S12 §2 | Formalizes testable hypotheses | Formalism, storage | None |
| Calibration and null models | S2 §4; S12 §2 | Calibration precedes eligibility | Method, criteria | None |
| Scientific Validation | S2 §4; S12 §2 | Tests scientific claims | Method | None |
| Strategy Research and StrategySpec | S2 §4; S12 §2 | Immutable versioned `StrategySpec vN` | Schema | None |
| Economic evaluation | S2 §4; S12 §2 | Evaluates the frozen spec; not accepted before Conformance PASS | Method | None |
| Factory and artifact generation | S2 §4; S12 §2 | Compiles/packages the same spec; not an economic selection engine | Artifact | None |
| Conformance | S2 §4; S12 §2 | Verifies the hash pair and execution semantics | Criteria | None |
| Final Confirmation | S2 §4; S12 §2 | Same pair on independent data | Independence | None |
| Candidate review and human approval | S2 §4; S12 §2; PISHADOW_V3.md | Dossier, only gate | Dossier, record | None |
| Dry Run and Production boundaries | S2 §4; S12 §2; DECISION_LOG §C | Production outside pipeline; separate human decision | Dry Run content | None |
| Data contracts, time semantics, lineage, evidence lifecycle | S2 §5, §7; S10 §8; S12 §5 | Principles; launch-slice lineage keys; E2 evidence OPEN | General contracts | Partial (E2-D04 slice only) |
| Orchestration, workers, deployment boundaries | S10; S12 closeouts R8.0, R10.3, R10.4; S13; S14 | Logical roles for launch authorization; nothing deployed | Stage orchestration; topology | Deep but for the E2-D04 slice only; all `PROPOSED / OPEN` |

Method record of the full-tree scan: for each of 11 stage terms, all `.md` and `.txt` files under `history/v3-baseline/` were searched. For each term, the files that contain it, apart from Master revisions, are exactly `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md` and `Instruction/01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_02.md`. The stage terms occur in 63 files in total (61 Master revisions plus those two) with `Candidate Review` in 25 and `Bot Factory` in only the two instruction files. This is a count of the term, not a statement of semantic equivalence between revisions.

### 11.3 Referenced but not found in the import

Searched by filename across the import and found **absent**: the D6.6b isolation design R30 Erratum 1, the G0-3 (CN-3/TD-1) synchronization document, the closure review matrix M2, the G0 decision brief DB1, the closure assessment A1(2) (only A2 is present) and the Project Instructions Draft 0.3 candidate. The first five are listed with hashes in the 2026-12-10 Authority Index (S5 §2); the Draft 0.3 candidate is named in R10.25 Current State §1. They are treated as `NOT VERIFIED` here.

Checked and **present** (so not claimed absent): Per-Class Enumeration and Failure Contract Draft 12 (`PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_12.md`) and the UID Producer and Broker Invocation-Binding Contract Draft 06 (`R10.12/…BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_06.md`). Proposal Draft 0.8 calls the latter's role "Broker support Contract Draft 0.6"; that the two names denote the same file is `NOT VERIFIED`. Neither file was read for this draft.

### 11.4 Volume of the baseline for orientation

403 imported records; 255 are `PHASE_1C_0_*` documents; the rest are Master revisions, current-state snapshots, manifests, instructions, packages and helper files `[provenance register]`. Six files were not imported (conversation archive, a diff file, four continuity ZIP packages).

## 12. Explicit non-decisions and limitations

This document does **not**:

1. approve any architecture, stage definition or design;
2. record, change or imply any Owner decision, and does not touch `DECISION_LOG.md`;
3. change the status of G0, G0-VAL-E2, E2-D04, D6.6b, HD-E2-01…08, D-01, D-02.A/B/C, D-03 or any implementation/production authorization;
4. close or resolve E2-D04; the `OPEN` statuses stay as the sources give them;
5. select any deployment value, unit mechanism, path, account, port, schema or tool;
6. claim anything about live runtime, Lab, database, services or Production;
7. fill any `NOT STATED` entry by inference;
8. replace the source documents, which remain authoritative within their scope and in their own status.

Limitations:

- Reading depth is stated in section 2, item 1. In particular the Master R10.25 was read in the sections listed in section 11.1 and the Collaboration Protocol only in part; the remainder was searched by headings and keywords only.
- The 255 phase documents were not read in full. They were searched for stage vocabulary and read where they were the deployment source (S10, S13, S14).
- The historical files contain Lab addresses and private paths approved to remain unchanged (DL-015). None are repeated in this document.
- Hashes confirm the byte identity of the imported copies; they do not confirm the content of any historical statement.
- The statuses of the stage list depend on G-18; if the Owner records acceptance, section 5.1 statuses change, and nothing else in this document would.

### Proposed (separately labelled; NOT a recommendation of acceptance)

No target-architecture proposal is made in this draft. The only action implied by the gap register that does not decide anything is to ask the Owner/ChatGPT, in a later task, which of the stage definitions (G-01…G-07) already exist outside this repository, since the baseline suggests they may be held in sources not imported (G-21, G-22). That question is a candidate for a task, not a decision.
