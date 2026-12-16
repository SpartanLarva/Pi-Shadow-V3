# PI SHADOW V3 — MASTER CONTINUITY & CURRENT AUTHORITY
**Snapshot:** 2026-12-11  
**Document status:** WORKING CONTINUITY RECORD — NOT AN ARCHITECTURAL OR PHASE APPROVAL  
**Replaces for day-to-day continuity:** `00_PI_SHADOW_V3_START_HERE.md`, `03_PI_SHADOW_V3_CURRENT_STATE.md`, and `04_PI_SHADOW_V3_AUTHORITY_INDEX.md`  
**Does not replace:** `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md`, `02_PI_SHADOW_COLLABORATION_PROTOCOL.md`, or phase-specific source documents.

---

## 0. How a new chat must use this file

This is the single entry point for continuity. A new chat must:

1. Read this file first.
2. Read `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md` for permanent architecture/safety rules.
3. Read `02_PI_SHADOW_COLLABORATION_PROTOCOL.md` for the working method.
4. Open only the phase-specific canonical documents named in §4 that are needed for the active task.
5. Continue from the exact next action in §3. Do not restart completed documentary work.
6. Treat this snapshot as document-derived state only. It is not proof of current Lab, DB, service, repository, or runtime state.

**Authority rule:** this file is the current navigation/status index, not a substitute for the underlying decision/specification/evidence documents. A newer file is not automatically accepted. `ACCEPTED`, `PROPOSED`, `OPEN`, `NOT VERIFIED`, and `NOT APPROVED` must remain distinct.

## 1. Permanent project identity and collaboration model

Pi Shadow V3 is a new research laboratory. V2 is a legacy/shared runtime and source of lessons, not an architecture to copy automatically.

Roles:
- **Project owner:** makes human/policy decisions, accepts residual risk, authorizes scope changes and risky operations.
- **ChatGPT:** architectural integrator/reviewer; maintains continuity, chooses the next technical step, prepares Claude handoffs, and checks returned evidence. ChatGPT does not have direct Lab/repository/DB access.
- **Claude:** technical executor/challenger with direct access to the user's Lab/repository/DB/runtime. A task/handoff is not itself permission beyond the explicitly authorized scope.

Working sequence:
`DOCUMENTATION → REVIEW → HUMAN APPROVAL → CLAUDE EXECUTION → EVIDENCE → VERIFICATION`

Current phase restriction overrides generic workflow: **the active work is documentation-first. No Claude task or technical execution is authorized by this snapshot.**

## 2. Non-negotiable V3 architecture and safety boundaries

- Pipeline: market data → discovery → hypothesis → scientific validation → strategy research → economic evaluation → Factory compile/package → Conformance → Final Confirmation → Candidate Review → Human Approval → Dry Run.
- No automatic process approves Production. Human Approval is the only production gate.
- Discovery identifies phenomena; Hypothesis Lab formalizes testable hypotheses; Scientific Validation tests claims.
- Calibration & Null Models must be calibrated before a method is eligible for Scientific Validation.
- Strategy Research creates immutable/versioned `StrategySpec vN`; Economic Evaluator evaluates that exact frozen spec; Factory packages the same spec without modifying it.
- Factory is not an economic selection engine. Economic selection is downstream.
- Conformance verifies the exact `StrategySpec` hash + artifact hash and execution semantics. Economic evaluation is not accepted before Conformance PASS.
- Final Confirmation verifies the same pair on independent data.
- Observation-aware code must preserve `loaded_symbols ⊆ observation_territory`; `get_observation_territory()` is the only observation-scope source of truth.
- No look-ahead; preserve `event_time`, `exchange_time`, `received_time`, `availability_time`.
- Market Research Data and Execution & Cost data are separate contracts. Historical costs without quote/execution evidence are `ASSUMED`, not `MEASURED`.
- Preserve evidence and lineage. Do not delete historical evidence merely to simplify the current working set.
- Diagnose before fixing; distinguish imported/called/producer/consumer; prove input → processing → output.
- Progress must be measurable; no infinite retries or silent stalls.
- Unknown DSL operators must produce explicit `UNKNOWN_OPERATOR`, never silent semantic substitution.

## 3. Current state and the one active thread

### 3.1 Current phase

**Active thread:** Phase 1C-0 / D6.6b / G0 closure, with the current sub-thread on VERIFY-AT-LEASE E2 design criteria, specifically E2-D09.

**Work mode:** documentation and cross-document review only.

**Document-derived status:**
- G0: `OPEN`.
- G0-VAL-E2: `OPEN`.
- D6.6b: `NOT APPROVED`.
- E2-D01…D12: `OPEN` unless a future explicitly accepted register entry changes a status.
- HD-E2-01…HD-E2-08: `OPEN`.
- Three E2 cross-cutting items (overall-result aggregation, evidence contract/persistence, downstream authority): `OPEN`.
- No G0 closure approval exists in the documents reviewed for this snapshot.
- No live Lab/DB/runtime verification has been performed by ChatGPT.

### 3.2 Accepted classification decision — G0 variant A

The owner selected variant A on 2026-12-10:

> G0 = decisions plus defined and approved acceptance criteria. Actual system/implementation evidence is obtained in G1–G2.

This is a classification decision only. It is **not** G0 closure approval. A defined criterion is not evidence that runtime meets it.

### 3.3 Critical G0 distinctions

- **AW-4 = TD1-E3(a):** inherited writable-FD tests; separate G1/G2 evidence, not a G0 prerequisite.
- **VERIFY-AT-LEASE E3(b):** residual objects + negative controls; separate G1/G2 evidence, OPEN / NOT EXECUTED, not a G0 prerequisite.
- **VERIFY-AT-LEASE E2:** exact surface to inspect; remains a G0 design/acceptance criterion.
- **TD1-E4 / TD-2:** outside G0; no prevention guarantee may be claimed.
- **T34–T36:** downstream G2 prerequisites, not G0 closure criteria.
- Root/M2 exclusion and residual-risk acceptance remain a human decision (G0-JA / HD-E2-08).

### 3.4 Current active sub-thread — E2-D09

A local working proposal exists:
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_04.md`

Its status is `WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED`. A ChatGPT cross-document consistency check against the canonical E2 Design Spec, Per-Class Contract 0.2, Human Decision Sheet and Register 0.7 found no material contradiction in the reviewed scope. This is **not an independent reviewer sign-off**. D09 has not been incorporated into the current Project register.

Draft 0.4 proposes:
- separate run execution completion, per-class terminal accounting, evidence completion, and successful E2 observation completion;
- no silent omission of mandatory declared-scope classes;
- successful observation completion requires accepted scope coverage, accepted per-class completeness/race/visibility facts, and evidence finalization;
- `ATTRIBUTION_UNCERTAIN` is an attribution classification and does not by itself prove incomplete enumeration; it is still not CLEAN;
- end-to-end wall-clock budget includes evidence finalization; exact start boundary and persistence/durability remain OPEN;
- any accepted retry must be bounded, auditable, within the same end-to-end budget, and preserve original failure/race evidence;
- benchmark reporting preserves co-occurring result conditions and does not force a single overall label while aggregation/precedence is OPEN;
- no numeric timeout/retry value, implementation method, Lab capability, overall precedence, persistence location, downstream owner, or operational policy is selected.

### 3.5 The exact next action — do this before D10

**Task E2-D09-REVIEW-01: obtain an independent documentary review of D09 Draft 0.4.**

The ChatGPT cross-document consistency pass is complete and found no material contradiction in the reviewed scope. The remaining review must be independent; do not describe the ChatGPT self-review as independent sign-off.

Review against:
1. canonical E2 G0 Design Specification Draft 0.1;
2. Per-Class Enumeration & Failure Contract Draft 0.2;
3. E2 Human Decision Sheet Draft 0.1;
4. G0 Decision & Criteria Register Draft 0.7.

Check specifically:
- run execution completion vs per-class terminal accounting vs successful coverage;
- `ATTRIBUTION_UNCERTAIN` vs enumeration completeness;
- evidence finalization inside end-to-end budget;
- six overall result classes and aggregation-safe reporting while HD-E2-05 is OPEN;
- bounded retry/no infinite retry;
- no E2 lifecycle, ledger, cleanup, termination or recovery authority;
- no implicit numeric timeout or operational-cost assumptions;
- D09 does not decide HD-E2-04, HD-E2-05 or HD-E2-07.

If the independent review passes:
- record D09 as `DOCUMENTED FOR REVIEW`, not approved;
- create the next consolidated G0 register revision (Draft 0.8) with D09 linked and all relevant OPEN statuses preserved;
- then proceed to the E2-D10 attribution proposal.

If the independent review finds a material issue:
- correct only the affected D09 text;
- repeat the same focused review;
- do not create another E2 specification or unrelated register structure.

**Do not jump to D10 before the D09 review and register synchronization.**

## 4. Canonical and active phase documents

The following roles are intended to prevent parallel sources of truth. The exact files must be checked in Project before relying on them.

### 4.1 Core G0 source documents

| Document | Role | Status / use |
|---|---|---|
| `PHASE_1C_0_D6_6b_ISOLATION_DESIGN_R30_ERRATUM1.md` | Detailed D6.6b isolation design and unresolved design constraints | Working design draft; not approved |
| `PHASE_1C_0_D6_6b_G0_3_CN3_TD1(5).md` | Synchronized CN-3 / TD-1 / G0-3 source | Latest identified synchronized source in the 2026-12-10 snapshot; not G0 approval |
| `PHASE_1C_0_D6_6b_G0_CLOSURE_REVIEW_MATRIX_M2(2).md` | G0 closure matrix and G0 vs G1/G2 classification | Latest identified M2 source in the snapshot |
| `PHASE_1C_0_D6_6b_G0_DECISION_BRIEF_DB1.md` | Historical decision brief for variants A/B/C | Variant A was subsequently selected; brief is not the decision by itself |
| `PHASE_1C_0_D6_6b_G0_CLOSURE_ASSESSMENT_A2.md` | G0 closure assessment | Document-only assessment; concludes G0 cannot close on the recorded documents; not approval |

### 4.2 E2 canonical design and decision documents

| Document | Role | Status / use |
|---|---|---|
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md` | **Single canonical E2 G0 design source** | Working design spec; not approved |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_01.md` | Human decision worksheet | HD-E2-01…08 remain OPEN |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_02.md` | Supplementary per-class technical proposal for E2-D04…D06 and D08 | Corrected proposal; not approved; must not replace the canonical E2 spec |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_04.md` | Supplementary E2-D09 proposal | Local working copy; pending focused review |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_07.md` | Current identified consolidated G0 decision/criteria register | Working register; not approved; all applicable OPEN statuses remain OPEN |

### 4.3 Other active Phase 1C-0 design records

| Document | Role | Status / use |
|---|---|---|
| `PHASE_1C_0_E2_BL_RECOVERY_D6E_ALIGNMENT_DRAFT_01.md` | Cross-layer alignment between E2, BL recovery and D6.6b.e | Working alignment; not approved |
| `PHASE_1C_0_BL1_BL2_RECOVERY_DECISION_TREE_DRAFT_01.md` | BL-1/BL-2 recovery decision design | Working recovery design; not approved |
| `PHASE_1C_0_D6_6b_E_STOP_QUARANTINE_POOL_UNSAFE_EVIDENCE_LIFECYCLE_DRAFT_04.md` | D6.6b.e stop/quarantine/pool_unsafe/evidence lifecycle | Working design; not approved |
| `PHASE_1C_0_D6_6b_E_TRIGGER_AUTHORITY_MATRIX_DRAFT_03.md` | D6.6b trigger/authority matrix | Working matrix; not approved |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_DECISION_DISPOSITION_MATRIX_DRAFT_01.md` | Earlier E2 decision/disposition lineage | Historical/supporting input; defer to canonical E2 spec, current register and Human Decision Sheet where superseded |

### 4.4 Historical / superseded E2 design lineage

These are not parallel current specifications:
- E2 Surface Specification Draft 0.2/0.3 — consolidated into the canonical E2 G0 Design Specification Draft 0.1.
- E2 G0 Design Contract Draft 0.1 — consolidated into the canonical E2 G0 Design Specification Draft 0.1.
- E2 Independent Review Draft 0.1 — findings F-01…F-05 were incorporated into the canonical E2 specification; retain as review lineage, not current spec.
- E2 Consistency Review Draft 0.2 — earlier cross-document consistency checkpoint; does not supersede later per-class/D09 reviews.
- Per-Class Contract Draft 0.1 — superseded by corrected Draft 0.2.
- D09 Drafts 0.1–0.3 — superseded by Draft 0.4.
- G0 Register Drafts 0.2–0.6 — superseded by Draft 0.7 where Draft 0.7 is available and confirmed.

Do not delete the only copy of historical evidence. Keep superseded drafts in a local archive or other durable archive; they need not all remain attached to the active Project context.

## 5. E2 design invariants and unresolved decisions

### 5.1 Canonical E2 invariants

- E2 is read-only observation and result production.
- E2 does not terminate holders, clean objects, perform `recover_uncertain`, close the Access Ledger, or perform UID/pool lifecycle transitions.
- Access Ledger remains the single exclusivity source of truth.
- E2 observation/result evidence is separate from downstream disposition/action evidence.
- Declared scope and actual coverage are recorded separately.
- Mandatory classes come only from an explicitly approved declared scope.
- No `CLEAN_WITHIN_DECLARED_SCOPE` when mandatory scope coverage/completeness/visibility/race criteria are not satisfied.
- Namespace visibility alone is not proof of target-UID ownership/attribution.
- A process that appears and exits entirely between observations and is never visible to the accepted method is outside any atomic/continuous-time guarantee; do not claim detection of every transient process.
- E2 `ATTRIBUTION_UNCERTAIN` is not automatically mapped to D6E/R16 attribution classes.
- E2 `CLEAN_WITHIN_DECLARED_SCOPE` is not proof of BL-1/BL-2 holder termination or recovery.
- E3(b) and AW-4 remain separate G1/G2 evidence, not G0 prerequisites.

### 5.2 E2 unresolved items

- E2-D01…D03 and D11: exact paths, mount/PID/procfs/IPC/socket/memory namespace inventory, observer visibility and privileges; require separate authorization for any Lab inventory.
- E2-D04…D06 and D08: corrected per-class proposal exists; independent review/acceptance remains separate from implementation.
- E2-D07: whether pending signals/timers are mandatory.
- E2-D09: completion/budget/measurement proposal Draft 0.4 pending focused review; numeric budget and operational-cost acceptance require evidence and human decision.
- E2-D10: attribution evidence thresholds and legitimate/system object treatment; next proposal after D09.
- E2-D12 / G0-JA: root/M2 exclusion and residual-risk acceptance.
- Cross-cutting aggregation: no overall-result precedence/tie-break accepted.
- Cross-cutting evidence: schema, persistence, retention/integrity, owner and reviewer OPEN.
- Cross-cutting authority: exact existing downstream lifecycle owner OPEN.

### 5.3 Human decisions

HD-E2-01…08 remain OPEN:
1. pending signals/timers;
2. acceptance of exact declared scope after inventory;
3. residual object/attribution risk;
4. timeout/operational-cost envelope;
5. overall-result aggregation/precedence;
6. downstream lifecycle authority for non-clean results;
7. evidence ownership/persistence/reviewer;
8. root/M2 exclusion and residual-risk acceptance.

A proposal or blank decision sheet is not acceptance. Conditional G0 decisions must follow M2 §2б requirements; no conditional decision is created by this continuity record.

## 6. Permission boundary for the current phase

Until a separate explicit authorization changes the phase boundary, do not:
- send Claude an execution task;
- run Lab/DB/runtime inventory or commands;
- run E2, E3(b), AW-4, benchmarks, tests or fault injection;
- perform sandbox implementation or code changes;
- change permissions, ACLs, mounts, users, systemd, root settings or services;
- modify Access Ledger, UID lifecycle, cleanup/recovery behavior or production state;
- perform Production actions;
- commit or push;
- start Phase 1C-1.

Allowed current work: inspect Project documents, perform documentary comparison/review, prepare local draft documents, and update the continuity record. Do not claim live runtime facts.

## 7. Project document consolidation and cleanup policy

The objective is to keep the Project context small and unambiguous without destroying lineage.

### Keep as active Project context
- this Master Continuity & Current Authority file (single replacement for old `00`, `03`, `04`);
- `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md`;
- `02_PI_SHADOW_COLLABORATION_PROTOCOL.md`;
- current core G0 source documents (R30 Erratum 1, synchronized G0-3, M2, DB1, G0 Assessment A2);
- canonical E2 Design Spec Draft 0.1;
- E2 Human Decision Sheet Draft 0.1;
- latest corrected Per-Class Contract Draft 0.2;
- latest G0 Register Draft 0.7 (until superseded);
- D09 Draft 0.4 after review/when added;
- current BL recovery, D6E lifecycle and trigger-authority working documents.

### Candidates to remove from active Project attachments after verifying the canonical replacements are retained
These are safe to remove from the active Project surface only after the user has an archive copy:
- old continuity files `00_PI_SHADOW_V3_START_HERE.md`, `03_PI_SHADOW_V3_CURRENT_STATE.md`, `04_PI_SHADOW_V3_AUTHORITY_INDEX.md` after replacing them with this master;
- E2 Surface Specification Draft 0.2/0.3;
- E2 G0 Design Contract Draft 0.1;
- E2 Independent Review Draft 0.1;
- older E2 Consistency Review Draft 0.2 after its findings are retained in the master/relevant canonical docs;
- Per-Class Contract Draft 0.1 after corrected Draft 0.2 is retained;
- older G0 Register drafts 0.2–0.6 after Draft 0.7 is retained;
- D09 Drafts 0.1–0.3 after Draft 0.4 is retained;
- older duplicate upload copies with `(1)`, `(2)` suffixes only after hashes/content confirm they are exact duplicates or superseded copies.

**Do not remove** the full `New Text Document.md` historical transcript, source design R30 Erratum 1, synchronized G0-3, M2, DB1, or unique diffs/evidence merely because they are old. They preserve provenance and decision lineage. If Project capacity is limited, keep the full archive outside the active Project context rather than deleting the only copy.

### Versioning rule going forward

Do not create a new Project attachment for every draft iteration.

- Keep one active canonical filename per document role.
- For a correction, create the revised local file, review it, then replace the Project copy of that same canonical artifact after archiving the prior version.
- Keep a concise change log inside the artifact; preserve old versions outside the active Project set.
- Update this Master Continuity file at each session closeout.
- Update the G0 Register only when a proposal/review or human decision changes the recorded state.
- Never mark an item closed merely because a draft exists or a review found no contradiction.

## 8. Snapshot provenance and limitations

This snapshot is based on the Project files and local working document identified on 2026-12-11, including:
- Continuity Pack files dated 2026-12-10;
- G0 Closure Assessment A2;
- canonical E2 design source and associated E2 proposal/review lineage;
- G0 Register Draft 0.7;
- local D09 Completion & Budget Proposal Draft 0.4.

It is not a live Lab snapshot. No current state of `192.168.0.63`, Production `192.168.0.213`, PostgreSQL `pishadow_v2`, systemd, repository, or runtime is asserted here.

No code, DB, service, permission, mount, ledger or production change was made in preparing this continuity record.

---

## 9. Session closeout — current snapshot

**Completed in this documentation session:**
- confirmed the five-file Continuity Pack content and identified its current-state/authority-index duplication;
- inspected G0 Closure Assessment A2 and the current D6.6b.e / E2 design material;
- inspected D09 Completion & Budget Proposal Draft 0.4 locally;
- completed a ChatGPT cross-document consistency pass of D09 Draft 0.4 against the canonical E2 Design Spec, Per-Class Contract 0.2, Human Decision Sheet and Register 0.7; no material contradiction was found in the reviewed scope;
- defined a consolidation approach that preserves historical lineage while reducing active Project attachments.

**Not completed:**
- independent reviewer sign-off of D09 Draft 0.4;
- Register Draft 0.8;
- E2-D10 attribution proposal;
- any human decisions or G0 approval;
- any Lab/DB/runtime inventory or execution.

**Next single task:** `E2-D09-REVIEW-01` — perform the focused documentary review in §3.5.  
**Do not ask the owner to repeat known technical context. Do not start a second workstream.**
