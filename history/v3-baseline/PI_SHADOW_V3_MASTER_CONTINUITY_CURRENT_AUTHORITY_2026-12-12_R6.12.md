# PI SHADOW V3 — MASTER CONTINUITY & CURRENT AUTHORITY
**Snapshot:** 2026-12-12 (document review snapshot)  
**Revision:** R6.12
**Document status:** WORKING CONTINUITY RECORD — R6.12 Per-Class Draft 0.8 review update; NOT AN ARCHITECTURAL OR PHASE APPROVAL
**Replaces for day-to-day continuity after owner acceptance:** R4/R5/R6/R6.1/R6.2/R6.3/R6.4/R6.5/R6.6/R6.7/R6.8/R6.9/R6.10/R6.11 and the older `00_PI_SHADOW_V3_START_HERE.md`, `03_PI_SHADOW_V3_CURRENT_STATE.md`, and `04_PI_SHADOW_V3_AUTHORITY_INDEX.md`  
**Does not replace:** `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md`, `02_PI_SHADOW_COLLABORATION_PROTOCOL.md`, or phase-specific source documents.

---

## 0. How a new chat must use this file

This is the single entry point for continuity. A new chat must:

1. Read this Master Continuity file first.
2. Read `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md` for permanent architecture and safety invariants.
3. Read `02_PI_SHADOW_COLLABORATION_PROTOCOL.md` for the collaboration and review method.
4. Recover the single active thread and next action from §3.
5. Retrieve/open only the exact phase-specific source documents needed for that action; archived phase documents are not required to remain attached to the active Project.
6. Treat this snapshot as document-derived state only. It is not proof of current Lab, DB, service, repository, or runtime state.

**Authority rule:** this file is the current navigation/status index, not a substitute for the underlying decision/specification/evidence documents. A newer file is not automatically accepted. `ACCEPTED`, `PROPOSED`, `OPEN`, `NOT VERIFIED`, and `NOT APPROVED` must remain distinct.

## 1. Permanent project identity and collaboration model

Pi Shadow V3 is a new research laboratory. V2 is a legacy/shared runtime and source of lessons, not an architecture to copy automatically.

Roles:
- **Project owner:** makes human/policy decisions, accepts residual risk, authorizes scope changes and risky operations.
- **ChatGPT:** architectural integrator/reviewer; maintains continuity, chooses the next technical step, prepares Claude handoffs, and checks returned evidence. ChatGPT does not have direct Lab/repository/DB access. Within the owner's delegated project scope and the active thread, ChatGPT proceeds with ordinary analysis, document review, verification, minimal document corrections and preparation of the next Claude handoff without asking for separate approval at every step. ChatGPT asks the owner only for human/policy/risk decisions, scope changes, destructive actions, or operational/production actions not already explicitly authorized.
- **Claude:** technical executor/challenger with direct access to the user's Lab/repository/DB/runtime. A task/handoff is not itself permission beyond the explicitly authorized scope.

Working sequence:
`DOCUMENTATION → REVIEW → HUMAN APPROVAL → CLAUDE EXECUTION → EVIDENCE → VERIFICATION`

Current phase restriction overrides generic workflow: **the active work is documentation-first. The current supplementary Per-Class proposal is Draft 0.8 (NOT APPROVED); its exact diff from Draft 0.7 passed, and its full adversarial challenge review against canonical E2 Design Spec Draft 0.1, Register Draft 0.20 and Human Decision Sheet Draft 0.3 returned PASS WITH MINOR FINDINGS. The reviewer was the same executor who prepared Drafts 0.5–0.8, so the review is not fully independent. The next task is a document-only dependency audit of the remaining E2-D04 OPEN items against E2-D03, E2-D11 and HD-E2-02. This does not authorize Lab inventory, DB/runtime, code execution, production operations, Project/Lab uploads, commit or push.**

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

**Active thread:** Phase 1C-0 / D6.6b / G0 closure, with the current sub-thread on VERIFY-AT-LEASE E2 design criteria, specifically E2-D04 / Per-Class Contract Draft 0.8 (current local pointer; Draft 0.8 remains NOT APPROVED; exact diff from Draft 0.7 passed; full adversarial challenge review returned PASS WITH MINOR FINDINGS (reviewer independence limitation recorded in §7.3.6)). E2-D10 remains OPEN and pending but is not the active task.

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

### 3.4 E2-D09 status and review history (not the active sub-thread)

The current local working proposal is `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md`. Draft 0.5 was independently reviewed under `E2-D09-INDEPENDENT-REVIEW-01` against E2 Design Spec Draft 0.1, Per-Class Draft 0.3, Human Decision Sheet Draft 0.2 and Register Draft 0.8. The reviewer returned `FAIL — MATERIAL FINDINGS`, identifying F-01 (MAJOR): Draft 0.5 incorrectly excluded timeout as a cause of `INCOMPLETE`. Draft 0.6 makes the minimal correction: `INCOMPLETE` applies whenever mandatory scope is not fully checked, including timeout; `TIMEOUT` and `INCOMPLETE` facts may coexist; no overall mapping or precedence is selected. F-02…F-06 were reported as non-material and were not included in this minimal correction; F-07 remains optional. Register Draft 0.10 records the review disposition and current pointers; D09 Draft 0.7 is a pointer-only revision of the corrected Draft 0.6. D09 Draft 0.7 remains PROPOSED / NOT APPROVED; E2-D09 and HD-E2-04/05/07 remain OPEN.

The owner clarified that Lab `/tmp` is the designated staging directory where the owner places exact review documents for Claude to read, specifically to avoid repeated transfer of long-chat context. Read-only listing and reading of those exact owner-provided files in that staging directory are within the intended document-handoff workflow; this is not general Lab diagnosis or permission to inspect unrelated Lab state. No file changes were reported.

Draft 0.6 retains the substantive proposal from Draft 0.5:
- separate run execution completion, per-class terminal accounting, evidence completion, and successful E2 observation completion;
- no silent omission of mandatory declared-scope classes;
- successful observation completion requires accepted scope coverage, accepted per-class completeness/race/visibility facts, and evidence finalization;
- `ATTRIBUTION_UNCERTAIN` is an attribution classification and does not by itself prove incomplete enumeration; it is still not CLEAN;
- end-to-end wall-clock budget includes evidence finalization; exact start boundary and persistence/durability remain OPEN;
- any accepted retry must be bounded, auditable, within the same end-to-end budget, and preserve original failure/race evidence;
- benchmark reporting preserves co-occurring result conditions and does not force a single overall label while aggregation/precedence is OPEN;
- no numeric timeout/retry value, implementation method, Lab capability, overall precedence, persistence location, downstream owner, or operational policy is selected.

### 3.5 Current sub-thread — E2-D04 / Per-Class Draft 0.8 (E2-D10 pending)

**Active sub-thread (owner decision 2026-12-12; pointer-sync to Draft 0.8 authorized by “добре нека продължим”):** E2-D04 / `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_08.md`. Draft 0.8 is the current local supplementary proposal and remains WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED. Its exact diff against Draft 0.7 was checked and PASS; it adds only two OPEN dependencies in §4.7 (UID namespace/mapping and process-versus-thread/task enumeration/credential semantics). Neither is technically resolved. The full Draft 0.8 adversarial documentary/technical challenge review against canonical E2 Design Spec Draft 0.1, Register Draft 0.20 and Human Decision Sheet Draft 0.3 returned `PASS WITH MINOR FINDINGS`. R-1…R-5 are non-blocking; no canonical contradiction or mandatory correction was found. R-1 is a stale self-reference with no approval impact; R-2 is stylistic; R-3 confirms the existing COMPLETE/CLEAN guard; R-4 leaves aggregation to HD-E2-05; R-5 does not require a Sheet revision. Reviewer independence is limited: the same executor prepared Drafts 0.5–0.8, so this is an adversarial challenge review, not a fully independent review. No Draft 0.9 is justified. F-1/F-2 remain OPEN; F-3 needs no correction; F-4 remains for HD-E2-05. The earlier Draft 0.7 review's Register 0.19 access limitation remains historical; the Draft 0.8 review used Register 0.20 and did not substitute 0.17/0.19. The E2-D04 §4 confirmation applies only to the base Process contract integrated in Draft 0.4; §4.3 item 1 remains the owner-specified F-01 correction, not separately user-confirmed. E2-D03, E2-D04 and E2-D11 remain OPEN; no G0/G0-VAL-E2 closure, D6.6b change or operational authority is created. The E2-D10 material below remains pending, not active.

The independent documentary review `E2-D09-INDEPENDENT-REVIEW-01` of D09 Draft 0.5 is complete. Its verdict remains `FAIL — MATERIAL FINDINGS` for Draft 0.5. The material F-01 correction is recorded in D09 Draft 0.6; Register Draft 0.10 records the review and correction without promoting any OPEN status. Draft 0.7 only synchronizes document pointers; the review verdict for Draft 0.5 is not a PASS or independent sign-off for Draft 0.6/0.7.

**Current synchronized proposal:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_05.md` — supplementary document-only technical proposal, PROPOSED / NOT APPROVED. Draft 0.5 retains the prior D10 evidence/classification design and makes the reviewed lineage rule explicit: `parent_per_class_record_ref` is the canonical child→parent edge; Per-Class `finding_refs` is a derived reverse index, rebuildable from child records; mismatches are preserved as integrity/consistency errors without silent repair. The independent documentary review by ChatGPT and the separate colleague review both returned PASS. These are documentary review results, not human policy approval or E2-D10 closure. Draft 0.5 SHA-256 is `89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c` (47,017 bytes; 331 lines; final newline). Its synchronization across Claude Project, Lab `/tmp/Project/`, and ChatGPT Project is reported by the owner/colleague; provenance is recorded in §7.3. Draft 0.4 remains a historical FAIL review version and was not uploaded; Draft 0.1 and Draft 0.3 remain preserved.

**Next single task:** document-only dependency audit of the remaining E2-D04 OPEN items against E2-D03, E2-D11 and HD-E2-02. Separate (a) dependencies that can be clarified from canonical/Register/Sheet sources, (b) decisions requiring explicit human acceptance, and (c) questions requiring separately authorized read-only Lab inventory or real measurements. Do not choose UID namespace/mapping, process/thread observation unit, privilege, concrete method or visibility baseline; do not reduce declared scope or introduce a new abstraction. The Draft 0.8 review is complete with `PASS WITH MINOR FINDINGS`; R-1…R-5 are non-blocking, and no Draft 0.9 is justified. The reviewer was the same executor who prepared Drafts 0.5–0.8, so record the independence limitation. **Pending, not active — E2-D10:** human consideration of D10 Draft 0.5 under HD-E2-03. Do not populate the Human Decision Sheet or change OPEN/NOT APPROVED statuses on the owner's behalf. This dependency audit is within the standing delegated documentary scope and does not authorize Lab/DB/runtime execution, inventory, implementation, operational tests, permission changes, production action, Project/Lab upload, commit or push.

Any read-only Lab inventory or operational measurement requires separate explicit authorization.

## 4. Canonical phase sources and local archive inventory

The following table identifies source roles and versions, not a requirement that every listed document remain attached to the active Project. Phase files are retrieved from the conversation/local archive as needed. Before relying on any source, verify the exact file, version, status and contents.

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
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_03.md` | Human decision worksheet | HD-E2-01…08 remain OPEN |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_08.md` | Current local supplementary per-class working proposal for E2-D04…D06 and D08 | Draft 0.8 adds two OPEN dependencies in §4.7 (UID namespace/mapping; process-versus-thread/task enumeration/credential semantics); exact diff against Draft 0.7 PASS; full adversarial challenge review against canonical Draft 0.1, Register 0.20 and Sheet 0.3 returned PASS WITH MINOR FINDINGS (R-1…R-5 non-blocking, no canonical contradiction or mandatory correction); reviewer independence is limited because the same executor prepared Drafts 0.5–0.8; NOT APPROVED; E2-D03/D04/D11 remain OPEN; §4 confirmation applies only to the base Process contract in Draft 0.4; must not replace canonical E2 spec. Drafts 0.3–0.7 are preserved historical lineage
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md` | Supplementary E2-D09 proposal | Carries the F-01 correction from Draft 0.6; Draft 0.7 only synchronizes document pointers and has not been independently re-reviewed; NOT APPROVED |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_05.md` | Current synchronized supplementary E2-D10 proposal | Draft 0.5 has PASS documentary reviews (ChatGPT and colleague) and the canonical lineage edge/reverse-index rule; PROPOSED / NOT APPROVED; no human policy acceptance; E2-D10 and HD-E2-03 remain OPEN |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_011.md` | Prior consolidated G0 decision/criteria register baseline | Working register baseline; records D10 Draft 0.1 and is not modified by the current pointer-sync proposal |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_012.md` | Prior pointer-synchronized G0 decision/criteria register candidate | Prior candidate only; updates current D10 references to Draft 0.3; not approved or accepted; superseded as the current register candidate by Draft 0.13 and then Draft 0.14 |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_013.md` | Prior pointer-aligned G0 decision/criteria register candidate | Prior candidate only; §5 points to Master R6.4; retained unchanged as historical candidate; not approved or accepted |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_014.md` | Prior pointer-aligned G0 decision/criteria register candidate | Prior candidate paired with Master R6.5; superseded as a navigation candidate by Draft 0.15 and then Draft 0.16; preserved unchanged |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_015.md` | Prior pointer-aligned G0 decision/criteria register candidate | Prior candidate paired with Master R6.6; superseded as the current navigation candidate by Draft 0.16; preserved unchanged |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_016.md` | Prior pointer-aligned G0 decision/criteria register candidate | Prior candidate paired with Master R6.7; superseded as current navigation set by Register Draft 0.17 + Master R6.8, then Register Draft 0.18 + Master R6.9; preserved unchanged |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_017.md` | Historical pointer-aligned G0 decision/criteria register candidate | Prior candidate paired with Master R6.8; superseded by Register Draft 0.18 + Master R6.9 and then Draft 0.19 + Master R6.10; preserved unchanged |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_018.md` | Prior pointer-aligned G0 decision/criteria register candidate | Prior candidate paired with Master R6.9; superseded as current navigation set by Register Draft 0.19 + Master R6.10; preserved unchanged |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_019.md` | Prior pointer-aligned G0 decision/criteria register candidate | Prior candidate paired with Master R6.10; records standing collaboration rule and Draft 0.7 review authorization; superseded as current local candidate by Draft 0.20 + Master R6.11; preserved unchanged |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_020.md` | Prior pointer-aligned G0 decision/criteria register candidate | Prior candidate paired with Master R6.11; current Per-Class pointer is Draft 0.8; records Draft 0.7 review limitations and Draft 0.8 exact-diff verification; superseded as current local candidate by Register Draft 0.21 + Master R6.12; preserved unchanged |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_021.md` | Current proposed pointer-aligned G0 decision/criteria register | Candidate paired with Master R6.12; records Per-Class Draft 0.8 `PASS WITH MINOR FINDINGS` challenge review, R-1…R-5 non-blocking, reviewer independence limitation, and the next E2-D04 dependency audit; all applicable OPEN/NOT APPROVED statuses remain unchanged |

### 4.3 Other Phase 1C-0 design records in the local archive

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
- Per-Class Contract Draft 0.1 — superseded by corrected Draft 0.2; Draft 0.2 is in turn superseded by terminology-refined Draft 0.3; Draft 0.3 is followed by Draft 0.4 (E2-D04 §4 integration), Draft 0.5 (confirmation-wording correction), Draft 0.6 (F-01 enumeration wording correction), Draft 0.7 (two documentary review clarifications) and Draft 0.8 (two additional OPEN dependencies from F-1/F-2); Draft 0.8 is the current local working proposal. Drafts 0.1–0.7 are preserved historical lineage.
- D09 Drafts 0.1–0.6 — superseded by pointer-synchronized Draft 0.7.
- G0 Register Drafts 0.2–0.10 — superseded by Draft 0.11.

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
- E2-D04…D06 and D08: Per-Class Draft 0.7 is the current proposal; Draft 0.6 documentary review returned PASS WITH MINOR FINDINGS, the two documentary findings were addressed in Draft 0.7, and the exact Draft 0.7 diff review is PASS. Full independent technical review of Draft 0.7 and human acceptance remain pending. F-01 focused review remains PASS (PARTIALLY CONFIRMED — MODERATE); E2-D03/D04/D11 remain OPEN.
- E2-D07: whether pending signals/timers are mandatory.
- E2-D09: D09 Draft 0.5 independent review returned FAIL — MATERIAL FINDINGS (F-01 MAJOR); Draft 0.6 corrects F-01 and Draft 0.7 synchronizes current pointers only. Draft 0.7 remains NOT APPROVED. Numeric budget and operational-cost acceptance require evidence and human decision.
- E2-D10: D10 Attribution Proposal Draft 0.5 is the current synchronized document-only proposal. It preserves the separate observation/relation/role axes, subtype-specific evidence and positive-evidence requirement for `EXCLUDED`; its lineage rule makes `parent_per_class_record_ref` canonical and Per-Class `finding_refs` a derived reverse index. ChatGPT independent documentary review and the separate colleague review both returned PASS. Draft 0.5 remains PROPOSED / NOT APPROVED; these reviews do not constitute human policy acceptance. Evidence thresholds remain subtype-specific and OPEN; no numeric threshold, D6E/R16 mapping, legitimate-object allowlist or downstream consequence is accepted. E2-D10 and HD-E2-03 remain OPEN.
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
- run Lab/DB/runtime inventory or commands, except read-only listing/reading of the exact owner-provided review files in the designated Lab `/tmp` document-staging directory;
- run E2, E3(b), AW-4, benchmarks, tests or fault injection;
- perform sandbox implementation or code changes;
- change permissions, ACLs, mounts, users, systemd, root settings or services;
- modify Access Ledger, UID lifecycle, cleanup/recovery behavior or production state;
- perform Production actions;
- commit or push;
- start Phase 1C-1.

Allowed current work: inspect Project documents, perform documentary comparison/review, prepare local draft documents, and update the continuity record. Do not claim live runtime facts.

## 7. Project document consolidation and archive policy

The objective is a small, coherent active Project set while preserving every source, decision, review, diff and evidence item in the user's durable local archive. Active attachment membership is a convenience for current work; it does not determine whether a document is historically important or authoritative.

### 7.1 Rules
- Keep one active continuity/current-authority document: the latest owner-accepted Master. R6.1 is the prior continuity candidate; R6.2 is the prior pointer-sync candidate; R6.3 is the prior provenance-correction candidate; R6.4 is the prior candidate with an incomplete §4.2 register index; this R6.5 is the register-index correction candidate. R6.5 supersedes earlier Master versions for navigation only after owner acceptance. No Master candidate becomes authority merely by being generated or synchronized.
- Keep permanent project rules (`01`) and collaboration protocol (`02`) as separate documents because they have distinct roles.
- Keep phase-specific documents in the local archive unless they are needed for the current review. Attach or reopen only the exact source set needed for the active task; do not restore an entire phase archive.
- Do not merge distinct authority types merely to reduce attachment count. Design specification, human decision, status register, review record and primary execution evidence must remain distinguishable, with their own provenance and status.
- A newer draft is not automatically accepted. Supersession applies only to the specific document role/version lineage established by its change log and review evidence.
- Preserve unique historical evidence, rationale, unresolved decisions and change history. Never delete the only copy because a document is no longer active.
- The full `New Text Document.md` transcript and historical diffs may remain in the local archive. They are useful for lineage but are not required as active Project attachments for routine continuation.

### 7.2 Historical D10 Draft 0.3 synchronization provenance

At the prior synchronization point, D10 Draft 0.3 was reported present in all three working locations with the same SHA-256 `52db125000b0756dca3ad98ccf454d2cfdc9547c6f42ed9d3f8d907a91c3e8bf` (39,082 bytes; 311 lines; final newline). The verification provenance is:

1. **Claude Project:** Claude-reported as saved and hash-verified by Claude.
2. **Lab `/tmp/Project/`:** Claude-reported as verified by Claude, 39,082 bytes and 311 lines.
3. **ChatGPT Project:** colleague-reported as verified, 39,082 bytes, 311 lines and final newline. Claude has not independently inspected this copy. Separately, in the preceding assistant session, the Project-backed copy was materialized on the ChatGPT side and its SHA-256 was directly checked against the same value.

Claude reports that Register Draft 0.11, Master R6.1, D10 Draft 0.1 and D10 Draft 0.2 were not changed during this synchronization. This is Claude's execution report for the owner-authorized synchronization, not a separate direct inspection by ChatGPT. D10 Draft 0.1 remains preserved; Draft 0.2 was not promoted; Draft 0.3 is retained as historical synchronized lineage and is superseded as the current proposal by Draft 0.5.

This is not an exhaustive inventory of all Project attachments and does not assert live Lab/runtime state. Matching hashes establish byte identity only for the copies actually checked by the respective reporting party; they do not imply approval, acceptance, independent review or authority. At the R6.5 snapshot, Register Draft 0.14 and Master R6.5 were local candidates only. This statement is historical and is superseded by the R6.6 pointer-sync candidate described below.
### 7.3 D10 Draft 0.5 synchronization provenance and current document state

The owner reports that D10 Draft 0.5 was added as a new file (without replacement) to Claude Project and Lab `/tmp/Project/`; the colleague had already confirmed the ChatGPT Project copy. All three are reported to match the original working file:

- SHA-256: `89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c`.
- Size: 47,017 bytes; 331 lines; final newline.
- Claude Project: new file, `replaced:false`.
- Lab `/tmp/Project/`: hash/size/line-ending check reported successful.
- ChatGPT Project: colleague-confirmed hash match.

The owner reports that D10 Draft 0.1 and Draft 0.3 remain unchanged; Register Draft 0.11 and Master R6.1 remain unchanged. Draft 0.4 was not uploaded and remains only in the chat review history. On Lab, the two transformations from Draft 0.3 through Draft 0.4 to Draft 0.5 were reproduced in a temporary directory; both intermediate and final hashes matched before the final file was copied, and the temporary directory was removed. The first Project write attempt from `/tmp` was rejected; the successful retry from the working directory wrote the same file/hash. No pending operation was reported.

These are owner/colleague-reported synchronization checks, not a fresh direct inspection of the Claude Project or Lab by ChatGPT. The exact conversation-side Draft 0.5 file was separately hash-checked in this session. Matching hashes establish byte identity for the copies reported/checked; they do not imply approval, policy acceptance, G0 closure or runtime evidence.

### 7.3.1 Per-Class Draft 0.5 provenance and current document state

`PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_05.md` is the current supplementary working proposal for E2-D04…D06 and D08. It is WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.

- SHA-256: `cb3a57df6fd0a8ad0adabcacf400cd7f42e242c13eeee2bfe7a44e88b4aee8a4`; 47,001 bytes; 503 lines; final newline.
- Content lineage: Draft 0.4 integrated the E2-D04 Process Enumeration and UID Attribution Contract into §4; Draft 0.5 only corrects the wording of the confirmation ("user-confirmed for documentary integration" instead of "accepted"), advances the title and adds §17. §§1–3 and §5–15 are unchanged from Draft 0.4.
- Confirmation: the E2-D04 §4 text was explicitly confirmed by the owner for documentary integration, as reported by the owner/colleague; Claude did not inspect the underlying confirmation. This is not technical approval of E2-D04, not operational policy and not G0 progress. E2-D04 remains OPEN.
- Review: Draft 0.5 has no independent technical review. Claude's check was a structural comparison against Draft 0.3/0.4 and a status check, not a sign-off.
- Claude Project: new file, `replaced:false`; written version equals the SHA-256 above (Claude-executed). Lab `/tmp/Project/` and `/tmp/v5work/`: both copies hash-verified and byte-identical by Claude. ChatGPT Project: not reported and not inspected.
- Draft 0.4 (SHA-256 `dd4fbc13e3ca3d54295a5046a734bae0c11630c1168d8b6a7af6c5cf7760e92d`; 46,021 bytes; 497 lines) is preserved unchanged on Lab only and was not uploaded to Claude Project. Draft 0.3 (`42337818a2caba3c…`) is preserved as historical lineage.

These are owner/colleague/Claude-reported checks of byte identity only; they imply no approval, policy acceptance, G0 closure or runtime evidence.

### 7.3.2 Per-Class Draft 0.6 provenance — preserved prior version

`PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_06.md` is the preserved prior local supplementary working proposal, superseded as the current pointer by Draft 0.7 (§7.3.3).

- SHA-256: `546a7105da4dcb5b875c3578014b28590cebee24c84f96dd0841c169cd5d9b5a`; 49,330 bytes; 511 lines; final newline.
- Lineage: built from Draft 0.5 (SHA-256 `cb3a57df6fd0a8ad0adabcacf400cd7f42e242c13eeee2bfe7a44e88b4aee8a4`) and preserves it unchanged. The documented diff consists of the title advance, one semantic change in §4.3 item 1 implementing the owner-specified F-01 correction, and the added §18 change log.
- F-01: the focused review verdict is PASS — PARTIALLY CONFIRMED — MODERATE. The correction carries the canonical whole-visible-`/proc` requirement into the enumeration item, while keeping the approved observation context, mandatory PID namespace/procfs views and visibility baseline OPEN; a restricted/unavailable view cannot reduce declared scope or support COMPLETE/CLEAN where a required view/entry is not checked.
- Review boundary: this PASS applies only to the F-01 correction. Draft 0.6 has not received an independent technical review as a whole. E2-D03, E2-D04 and E2-D11 remain OPEN; E2-D04 §4 remains user-confirmed for documentary integration only, not technically approved. G0/G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED.
- Location/synchronization: the exact Draft 0.6 file was supplied in this conversation and hash-checked locally. It has not been uploaded to Claude Project or Lab. No Register/Master upload, Lab/DB/runtime operation, commit or push is represented by this provenance.

### 7.3.3 Per-Class Draft 0.7 provenance — preserved prior version

`PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_07.md` is the preserved prior local supplementary working proposal for E2-D04…D06 and D08, superseded as the current local pointer by Draft 0.8 (§7.3.5). It remains WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.

- SHA-256: `d3e72811af9e13645ce829f3a1a24683f6d3013081bfca2e3c743227c5f86166`; 52,588 bytes; 529 lines; final newline.
- Lineage: built from Draft 0.6 (SHA-256 `546a7105da4dcb5b875c3578014b28590cebee24c84f96dd0841c169cd5d9b5a`). The documented changes are the title advance, the §4 confirmation-boundary clarification, the three OPEN dependencies and non-selection statement in §4.7, the corresponding §4.9 clarification, and the added §19 change log. Draft 0.6 is preserved unchanged.
- Review provenance: the documentary review of Draft 0.6 returned PASS WITH MINOR FINDINGS. Draft 0.7 addresses findings 1 and 2 only; the exact Draft 0.7 diff was checked and returned PASS. This is a documentary correction review, not full independent technical approval of Draft 0.7. The earlier focused F-01 review remains PASS (PARTIALLY CONFIRMED — MODERATE).
- Status boundary: E2-D03, E2-D04 and E2-D11 remain OPEN; all other E2-Dxx and HD-E2-01…08 remain OPEN; G0 and G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED. The §4 user confirmation applies only to the base Process contract integrated in Draft 0.4; §4.3 item 1 is an owner-specified F-01 correction and was not separately user-confirmed.
- Location/synchronization: the exact Draft 0.7 file was supplied in this conversation and hash-checked locally. It has not been uploaded to Claude Project or Lab. Register Draft 0.18/Master R6.9 and Register Draft 0.19/Master R6.10 are preserved prior local candidates. No upload to Claude Project, Lab or ChatGPT Project is represented. No Lab/DB/runtime operation, commit or push was performed.

### 7.3.4 Owner delegation and completed Draft 0.7 review authorization

- Standing collaboration decision: within the active Pi Shadow thread and already delegated scope, ChatGPT is responsible for selecting and advancing the next technical/documentary step, preparing Claude handoffs, reviewing returned evidence and making ordinary minimal document corrections. It must not ask the owner for approval at every routine step.
- Approval boundary: ask the owner for human/policy/residual-risk decisions, scope changes, destructive actions, and operational/production actions not already explicitly authorized. Do not interpret standing delegation as blanket permission for Lab/DB/runtime/production work.
- Completed limited review authorization: the owner authorized the documentary/technical review of Per-Class Draft 0.7 against canonical E2 Design Spec Draft 0.1, Register Draft 0.19 and Human Decision Sheet Draft 0.3. Claude returned PASS WITH MINOR FINDINGS but reported Register Draft 0.19 unavailable; its cross-document check against that exact register was therefore not completed. This authorization is now historical and is not represented as a complete review of the full source set.
- Scope exclusions: this review authorization does not permit Lab inventory, DB/runtime inspection or mutation, code execution, permission changes, Project/Lab uploads, commit, push or production action. Any finding requiring such work must be reported and separately authorized before execution.
- Status boundary: Draft 0.7 and Draft 0.8 remain NOT APPROVED; E2-D03/D04/D11, all other E2-Dxx, HD-E2-01…08, G0 and G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED. Review authorization is not technical acceptance or phase closure.


### 7.3.5 Per-Class Draft 0.8 provenance and current document state

`PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_08.md` is the current local supplementary working proposal for E2-D04…D06 and D08. It remains WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED.

- SHA-256: `7e0dba7a45f8f7434979d6d2d8a2f167bc7497ecfbf750f2b457a40fae5652bf`; 54,741 bytes; 544 lines; final newline.
- Lineage: built from Draft 0.7 (SHA-256 `d3e72811af9e13645ce829f3a1a24683f6d3013081bfca2e3c743227c5f86166`). The exact diff contains the title advance, two OPEN dependency additions in §4.7 (UID namespace/mapping and process-versus-thread/task enumeration/credential semantics), and §20 change log. Draft 0.7 is preserved unchanged.
- Review of Draft 0.7: Claude returned `PASS WITH MINOR FINDINGS`. F-1 (UID namespace/mapping) and F-2 (process versus thread/task) were accepted as OPEN documentary gaps and added to Draft 0.8; F-3 required no correction; F-4 remains a future HD-E2-05 aggregation matter. The reviewer found no canonical contradiction.
- Review limitation: Claude reported that Register Draft 0.19 was unavailable in its Project and staging locations. Its check 12 was performed only against Register Draft 0.17 and does not establish consistency with Register Draft 0.19. Therefore, the Draft 0.7 review is not represented as a complete Draft–Register–Sheet review against the authorized source set.
- ChatGPT verification: Draft 0.8 SHA-256, byte size, line count and final newline were checked locally. Exact diff against the supplied Draft 0.7 was verified: only title/version metadata, the two §4.7 additions and §20 change log differ. The subsequent full adversarial challenge review is recorded in §7.3.6 as PASS WITH MINOR FINDINGS; because the same executor prepared Drafts 0.5–0.8, this is not a fully independent review or technical/human approval of Draft 0.8.
- Status boundary: E2-D03, E2-D04, E2-D11, all other E2-Dxx, HD-E2-01…08, G0 and G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED. F-1/F-2 remain OPEN dependencies; no namespace, mapping, enumeration unit, OS method or policy decision was selected.
- Location/synchronization: Draft 0.8 was supplied in this conversation and hash-checked locally. It has not been uploaded to Claude Project, Lab or ChatGPT Project. Register Draft 0.20 and Master R6.11 are preserved prior local candidates; Register Draft 0.19 and Master R6.10 remain unchanged. No Lab/DB/runtime operation, Project/Lab upload, code change, test, commit or push was performed.

### 7.3.6 Per-Class Draft 0.8 full review — completed

- Exact review set: Per-Class Draft 0.8 (SHA-256 `7e0dba7a45f8f7434979d6d2d8a2f167bc7497ecfbf750f2b457a40fae5652bf`); canonical E2 Design Spec Draft 0.1 (SHA-256 `34d1667445630e242adb80333bff1d96718706a82c2ed8afd288f18ff16dab33`); Register Draft 0.20 (SHA-256 `5ab0ed7827147d1544d30b97abb1e4d5987f557c76667cae0de41f2b2e6b9d58`); Human Decision Sheet Draft 0.3 (Claude Project copy SHA-256 `db3a3b01…43c3`, 187 lines). Claude reported all four sources available; Sheet copies were not byte-compared.
- Verdict: `PASS WITH MINOR FINDINGS`. R-1…R-5 are non-blocking; no canonical contradiction and no mandatory correction before the next human decision. R-1 is stale self-reference to Draft 0.7 without approval impact; R-2 is stylistic and leaves the namespace/mapping OPEN; R-3 confirms F-3 requires no correction; R-4 confirms evidence preservation is distinct from HD-E2-05 aggregation; R-5 does not require a Sheet revision. No Draft 0.9 is justified.
- Independence: same executor prepared Drafts 0.5–0.8. The review is an adversarial challenge review, not a fully independent review. This limitation is explicit and must not be hidden.
- Status: Draft 0.8 remains WORKING TECHNICAL DESIGN PROPOSAL — NOT APPROVED. F-1/F-2 remain OPEN. E2-D01…D12, HD-E2-01…08, G0 and G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED. No technical approval, human acceptance, G0 closure, implementation or operational authority is created.
- No files were modified by the reviewer; no Lab/DB/runtime operation, upload, commit or push was performed as part of the review. The review result is now recorded in Register Draft 0.21 / Master R6.12 local candidates; neither candidate is represented as uploaded or owner-accepted.

### 7.4 Phase-document retrieval

The phase-specific source documents referenced in §4 are available in the conversation/local archive as identified in this snapshot; they are not all active Project attachments. For a specific task, retrieve the exact canonical source, current supplementary proposal, relevant human decision sheet, current register and necessary review/evidence record. Do not ask the owner to restore all archived files. Do not rely on a filename alone: verify the exact version, status and source content before use.

For the next E2-D04 task, the current local proposal is Per-Class Draft 0.8 (SHA-256 and provenance in §7.3.5; NOT APPROVED; full adversarial challenge review is recorded in §7.3.6); the current local pointer-aligned candidate set is Register Draft 0.21 + this Master R6.12. The Human Decision Sheet Draft 0.3 header still names Register Draft 0.10; this stale worksheet pointer is explicitly not fixed by the present two-document pointer-sync. If that pointer is later aligned, update the worksheet in a separate reviewed document revision.

### 7.5 Versioning and replacement

- Maintain one active canonical filename per document role.
- For a correction, prepare and review a revised local file first; replace the active Project copy only after the owner accepts the replacement.
- Preserve the prior version in the local archive before replacing the Project attachment.
- Keep a concise change log inside each revised artifact.
- Update this Master at session closeout. Update a phase register only when a proposal review or human decision changes its recorded state.
- **Standing delegation rule:** within the active thread and already delegated scope, ChatGPT owns the next technical/documentary step and proceeds without asking the owner to approve each routine action. It must still ask for human/policy/risk decisions, scope changes, destructive cleanup, and operational/production actions not already explicitly authorized. A specific authorization is bounded to its stated scope; it does not imply blanket Lab/DB/runtime or production permission.
- Never mark an item closed merely because a draft exists or a consistency review found no contradiction.

## 8. Snapshot provenance and limitations

This snapshot is based on the exact conversation-side source files inspected for this update; the owner/colleague-reported three-location synchronization of D10 Draft 0.5; and the local hash/diff check of Per-Class Draft 0.8. §7.3 records the provenance and limits of reported Claude Project, Lab and ChatGPT Project checks. Per-Class Drafts 0.5–0.7 are preserved as historical lineage (§7.3.1–§7.3.3); Draft 0.8 was hash- and diff-checked locally only (§7.3.5) and has not been uploaded to Claude Project or Lab. Register Draft 0.20/Master R6.11 are preserved prior local candidates; Register Draft 0.21/Master R6.12 are the new local review-record candidates. No claim is made that the new candidates have been uploaded to Claude Project, Lab or ChatGPT Project, or that they are accepted.

The snapshot is document-derived only. File presence in the conversation or local archive does not imply active Project attachment, approval, or runtime verification.

It is not a live Lab snapshot. No current state of `192.168.0.63`, Production `192.168.0.213`, PostgreSQL `pishadow_v2`, systemd, repository, or runtime is asserted here.

No code, DB, service, permission, mount, ledger or production change was made in preparing this continuity record.

---

## 9. Session closeout — current snapshot

**Completed in this documentation session:**
- confirmed the five-file Continuity Pack content and identified its current-state/authority-index duplication;
- inspected G0 Closure Assessment A2 and the current D6.6b.e / E2 design material;
- inspected D09 Completion & Budget Proposal Draft 0.4 locally;
- reviewed the active Project attachment list and identified two simultaneously attached Master versions;
- identified the stale continuity entry point in `01` and the generic Current State references in `02`;
- clarified that archived phase documents are retrieved one exact source set at a time and are not required to remain attached to the Project;
- removed the unsupported numeric 25-file cap from the working continuity policy; no user-approved capacity limit was present in the inspected source set.

**Completed in this documentation update:**
- received independent documentary review `E2-D09-INDEPENDENT-REVIEW-01` of D09 Draft 0.5 against the four specified sources;
- verified the five exact source files and expected SHA-256 values from the conversation-side copies;
- confirmed F-01 as a material semantic contradiction with the canonical E2 Spec and Per-Class Contract;
- created D09 Draft 0.6 with the minimal F-01 correction only;
- created Register Draft 0.9 recording the review disposition and corrected proposal reference while preserving all OPEN statuses;
- initially classified the reviewer's read-only Lab `/tmp` listing as out of scope; the owner subsequently clarified that `/tmp` is the designated document-transfer staging directory, so access to the exact owner-provided review files is within the intended workflow.

**Completed in the R5 documentation update (historical):**
- reviewed the exact canonical E2 Design Spec Draft 0.1, Per-Class Contract Draft 0.3, Decision/Disposition Matrix Draft 0.1, Human Decision Sheet Draft 0.3, Register Draft 0.10, E2/BL/D6E Alignment Note Draft 0.1, G0-3 source, D6E Trigger / Authority Matrix Draft 0.3 and relevant historical transcript passages;
- confirmed that the sources do not establish a universal numeric attribution threshold or accepted legitimate/system allowlist;
- prepared E2-D10 Attribution Proposal Draft 0.1 with separate target-relation and object-role axes, subtype-specific evidence requirements, positive-evidence requirement for exclusion, and explicit separation from D6E/R16 vocabularies;
- preserved E2-D10 and HD-E2-03 as OPEN and avoided any D6E mapping, pool escalation rule or downstream authority assignment;
- prepared Master R5 as a continuity-update candidate, correcting the stale R4 §7.2 attachment note and recording the exact `_DRAFT_010.md` register filename.

**Not completed:**
- owner acceptance of D10 Draft 0.1 or Master R5;
- independent review of D10 Draft 0.1;
- any human decisions or G0 approval;
- any Lab/DB/runtime inventory or execution by ChatGPT;
- any implementation, test, permissions, production action, commit or push.

**Completed in the R6 alignment update (historical):**
- corrected the active sub-thread pointer to E2-D10 and synchronized the then-current Register pointer to Draft 0.11 / D10 Draft 0.1;
- preserved the owner-reported R4/R5/R6 candidate distinctions at that time;
- preserved all OPEN statuses and D6.6b NOT APPROVED.

**Completed in the R6.2 pointer-sync candidate (retained historical record):**
- verified the conversation-side baseline hashes for Register Draft 0.11 and Master R6.1 and the exact D10 Draft 0.3 hash;
- updated current Register/Master navigation references from D10 Draft 0.1 to Draft 0.3;
- recorded the four Draft 0.3 documentary corrections and the fact that colleague review is not independent sign-off;
- recorded the three-location D10 Draft 0.3 synchronization with provenance distinctions;
- preserved Register Draft 0.11 and Master R6.1 unchanged as prior baseline files;
- explicitly surfaced the still-stale Human Decision Sheet Draft 0.3 pointer to Register Draft 0.10 without silently modifying that separate document.

**Next single task at the R6.5 snapshot:** owner review of Register Draft 0.14 and Master R6.5 as one candidate set. No Lab/DB/runtime work or Claude execution was authorized by that snapshot.

**Completed in the R6.6 pointer-sync candidate:**
- inspected the exact local source copies of Register Draft 0.14, Master R6.5 and D10 Draft 0.5;
- checked the attached D10 Draft 0.5 SHA-256 against `89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c`;
- created Register Draft 0.15 and Master R6.6 as new local files, preserving Draft 0.14 and Master R6.5 unchanged;
- aligned active D10 references to Draft 0.5 and the paired Register/Master references to Draft 0.15 + R6.6;
- recorded both documentary PASS reviews and the owner-reported three-location synchronization without changing any approval or OPEN status.

**Next single task at the R6.6 snapshot:** human consideration of D10 Draft 0.5 under HD-E2-03. A plain-language decision brief should precede any policy/risk decision. No Lab/DB/runtime work, Claude execution, Project/Lab upload of Register 0.15 or Master R6.6, code change, test, commit or push was authorized by that candidate.

**Completed in the R6.8 pointer-sync candidate:**
- inspected the exact local Register Draft 0.16, Master R6.7 and supplied Per-Class Draft 0.6; verified the source hashes for all three files;
- created Register Draft 0.17 and Master R6.8 as new local files, preserving Register 0.16 and Master R6.7 unchanged;
- updated current Per-Class pointers in Register §2.2, G0-VAL-E2 and §5, and paired Master navigation/status pointers to Draft 0.6;
- recorded the focused F-01 correction review as PASS (PARTIALLY CONFIRMED — MODERATE), explicitly not as independent technical review of the full Draft 0.6;
- recorded Draft 0.6 provenance (§7.3.2), hash and local-only status; preserved E2-D03/D04/D11, all other OPEN statuses, G0/G0-VAL-E2 OPEN and D6.6b NOT APPROVED;
- did not upload Draft 0.6, Register 0.17 or Master R6.8 to Claude Project or Lab; no Lab/DB/runtime operation, commit or push was performed.

**Next single task:** independent technical review of the full Per-Class Draft 0.6 against the canonical E2 G0 Design Specification Draft 0.1, current Register and Human Decision Sheet. This review remains pending and requires separate explicit authorization. E2-D10 human consideration under HD-E2-03 remains OPEN and pending, not active. No Lab/DB/runtime work, Claude execution, Project/Lab upload, code change, test, commit or push is authorized by this candidate.

**Completed in the R6.9 pointer-sync candidate:**
- inspected the exact local Register Draft 0.17, Master R6.8 and supplied Per-Class Draft 0.7; verified their source hashes and Draft 0.7 byte size/line count/final newline;
- created Register Draft 0.18 and Master R6.9 as new local files, preserving Register 0.17 and Master R6.8 unchanged;
- updated current Per-Class pointers in Register G0-VAL-E2, §2.2 and §5, and paired Master active-thread/navigation/status pointers to Draft 0.7;
- recorded the Draft 0.6 documentary review (PASS WITH MINOR FINDINGS), the two addressed documentary findings, and the PASS exact-diff review of Draft 0.7 without claiming full independent technical approval;
- recorded Draft 0.7 SHA-256/provenance in Master §7.3.3; preserved E2-D03/D04/D11, all other OPEN statuses, G0/G0-VAL-E2 OPEN and D6.6b NOT APPROVED;
- did not upload Draft 0.7, Register 0.18 or Master R6.9 to Claude Project or Lab; no Lab/DB/runtime operation, commit or push was performed.

**Next single task:** independent technical review of the full Per-Class Draft 0.7 against canonical E2 G0 Design Specification Draft 0.1, current Register Draft 0.18 and Human Decision Sheet Draft 0.3. This remains pending and requires separate explicit authorization. E2-D10 human consideration under HD-E2-03 remains OPEN and pending, not active. No Lab/DB/runtime work, Claude execution, Project/Lab upload, code change, test, commit or push is authorized by this candidate.

**Revision R3 change log (historical):** records independent D09 Draft 0.5 review verdict `FAIL — MATERIAL FINDINGS`, F-01 correction in Draft 0.6 and the then-current Register Draft 0.9. Its initial characterization of the read-only `/tmp` file listing as out of scope is superseded by the owner's clarification recorded in R4.

**Revision R4 change log (historical):** synchronizes current pointers to D09 Draft 0.7, Human Decision Sheet Draft 0.3 and Register Draft 0.10; preserves historical source references to the actual D09 Draft 0.5 review set; clarifies that read-only access to exact owner-provided files in the designated Lab `/tmp` staging directory is part of the document handoff workflow, not general Lab diagnostic access. No semantic design, human decision, OPEN status, G0 closure, execution permission or production authority changes.

**Revision R5 change log (historical candidate):** corrects the stale R4 §7.2 attachment snapshot using the owner's report that the four R4 package documents are installed and that D09 Draft 0.6 remains attached alongside Draft 0.7; records the exact `_DRAFT_010.md` register filename; records that Register 0.9 and Master R3 were not installed; adds D10 Draft 0.1 as the current document-only proposal and updates the next action to owner review. No G0 decision, E2-D10/HD-E2-03 status, design approval, execution permission, Lab state, or production authority changes.

**Do not ask the owner to repeat known technical context. Do not start a second workstream.**


**Revision R6 change log (candidate):** corrects the stale active-thread pointer from E2-D09 to E2-D10; relabels §3.4 as D09 review history; synchronizes current Register references to Draft 0.11; records the already-prepared D10 Draft 0.1 and owner-review next step; and clarifies that R4 remains the installed Master in the Claude Project per the owner's report while R5/D10 remain staged in `/tmp/Project/`. R6 and Register Draft 0.11 are candidates pending owner review, acceptance and two-sided synchronization. No technical design, human decision, OPEN status, G0 closure, execution permission, Lab state, or production authority changes.


**Revision R6.1 change log (historical candidate):** corrects the stale self-reference in §7.1 from R5 to R6.1. No other content, document pointer, technical design, human decision, OPEN status, G0 closure, execution permission, Lab state, or production authority changes.

**Revision R6.2 change log (historical candidate):** synchronizes current navigation and register references to D10 Draft 0.3; records its four incorporated documentary corrections and three-location hash verification; identifies Register Draft 0.12 as a candidate and Register Draft 0.11/Master R6.1 as unchanged baselines; and flags the still-stale Human Decision Sheet Draft 0.3 pointer to Register Draft 0.10. R6.2 is retained unchanged as the prior pointer-sync candidate. No D10 approval, independent review, human decision, OPEN-status transition, G0 closure, execution permission, Lab/runtime change or production authority is created.

**Revision R6.3 change log (historical candidate):** corrects provenance attribution in §7.2 and §8: Claude-reported checks are attributed to Claude; the ChatGPT Project check is attributed to the colleague and explicitly marked as not independently inspected by Claude; the separate prior ChatGPT-side materialization/hash check is retained as a distinct verification channel; and the unchanged-baseline statement is attributed to Claude's execution report under owner authorization. No technical content, document pointer, status, human decision, approval, execution permission, Lab/runtime state or production authority changes.

**Revision R6.4 change log (candidate):** aligns the paired Register pointer to Draft 0.13 and identifies this Master as R6.4; retains Register Draft 0.12 and Master R6.3 as prior local candidates. No technical content, human decision, OPEN status, approval, execution permission, Lab/runtime state or production authority changes.

**Revision R6.5 change log (candidate):** corrects §4.2 register navigation by identifying Register Draft 0.12 as a prior candidate, adding Register Draft 0.13 as a prior candidate, and adding Register Draft 0.14 as the current proposed pointer-aligned register; updates paired next-action references to Register Draft 0.14 + Master R6.5. No technical content, criterion, human decision, OPEN status, approval, execution permission, Lab/runtime state or production authority changes.


**Revision R6.6 change log (pointer-sync candidate):** advances the paired navigation set to Register Draft 0.15 + Master R6.6; identifies D10 Draft 0.5 as the current synchronized supplementary proposal; records the two documentary PASS reviews and the reported three-location hash synchronization; retains Draft 0.1/0.3 and Register 0.11/Master R6.1 as historical preserved files, with Draft 0.4 not uploaded. No E2-D10/HD-E2-03/G0/G0-VAL-E2/D6.6b status, technical criterion, policy, human decision, execution permission, Lab/DB/runtime state or production authority changes.


**Revision R6.7 change log (pointer-sync candidate):** advances the paired navigation set to Register Draft 0.16 + Master R6.7; identifies Per-Class Contract Draft 0.5 as the current supplementary proposal for E2-D04…D06/D08 (E2-D04 §4 user-confirmed for documentary integration only; not technically approved; E2-D04 OPEN; no independent technical review); extends the Per-Class lineage in §4.4; adds §7.3.1 provenance; retains Register 0.15/Master R6.6 as prior candidates; corrects the snapshot date to 2026-12-12; records the owner's decision (2026-12-12) that E2-D04 / Per-Class Draft 0.5 is the active sub-thread and next task, with E2-D10 OPEN and pending. No E2-D04/E2-D10/HD-E2-03/G0/G0-VAL-E2/D6.6b status, technical criterion, policy, human decision, execution permission, Lab/DB/runtime state or production authority changes.

**Revision R6.8 change log (pointer-sync candidate):** advances the paired navigation set to Register Draft 0.17 + Master R6.8; identifies Per-Class Contract Draft 0.6 as the current local supplementary proposal for E2-D04…D06/D08; records focused F-01 correction review PASS (PARTIALLY CONFIRMED — MODERATE) without claiming independent technical review of the full Draft 0.6; records its local SHA-256/provenance in §7.3.2; preserves Draft 0.5 and Register 0.16/Master R6.7 as historical prior versions; keeps E2-D03/D04/D11, all other E2-Dxx, HD-E2-01…08, G0/G0-VAL-E2 OPEN and D6.6b NOT APPROVED. No upload to Claude Project or Lab, Lab/DB/runtime action, human policy decision, execution permission, commit or push is implied.

**Revision R6.9 change log (historical pointer-sync candidate):** advances the paired navigation set to Register Draft 0.18 + Master R6.9; identifies Per-Class Contract Draft 0.7 as the current local supplementary proposal for E2-D04…D06/D08; records Draft 0.6 documentary review PASS WITH MINOR FINDINGS, the two documentary clarifications in Draft 0.7, and PASS of the exact Draft 0.7 diff review without claiming full independent technical approval of Draft 0.7; records its local SHA-256/provenance in §7.3.3; preserves Draft 0.6 and Register 0.17/Master R6.8 as prior versions; keeps E2-D03/D04/D11, all other E2-Dxx, HD-E2-01…08, G0/G0-VAL-E2 OPEN and D6.6b NOT APPROVED. No upload to Claude Project or Lab, Lab/DB/runtime action, human policy decision, execution permission, commit or push is implied.

**Revision R6.10 change log (collaboration-authority and review-authorization update):** records the owner's standing delegation that ChatGPT advances routine work within the active thread and delegated scope without requesting approval for every step; defines the narrow approval boundary for human/policy/risk decisions, scope changes, destructive actions and operational/production actions not already authorized; records the owner's explicit authorization for the limited independent documentary/technical review of Per-Class Draft 0.7 against canonical E2 Design Spec Draft 0.1, Register Draft 0.19 and Human Decision Sheet Draft 0.3; updates the paired Register pointer to Draft 0.19; preserves all OPEN/NOT APPROVED statuses and explicitly excludes Lab inventory, DB/runtime, code execution, Project/Lab uploads, commit, push and production action. No technical acceptance or G0 closure is implied.

**Revision R6.11 change log (Per-Class Draft 0.8 pointer-sync candidate):** advances the local paired navigation set to Register Draft 0.20 + Master R6.11 and current Per-Class pointer to Draft 0.8; records Draft 0.7 review `PASS WITH MINOR FINDINGS`, F-1/F-2 as OPEN dependencies, F-3 as requiring no correction and F-4 as future HD-E2-05 work; explicitly records that Register Draft 0.19 was unavailable to Claude and the cross-document check against it was not completed; records local SHA-256/provenance and exact-diff PASS for Draft 0.8 without claiming full independent technical approval. Preserves Register Draft 0.19/Master R6.10 and Per-Class Draft 0.7 unchanged as prior versions. E2-D03/D04/D11, all other E2-Dxx, HD-E2-01…08, G0/G0-VAL-E2 remain OPEN; D6.6b remains NOT APPROVED. No Project/Lab upload, Lab/DB/runtime action, human policy decision, execution permission, commit or push is implied.


**Revision R6.12 change log (Per-Class Draft 0.8 review completion):** records the full adversarial documentary/technical challenge review of Per-Class Draft 0.8 against canonical E2 Design Spec Draft 0.1, Register Draft 0.20 and Human Decision Sheet Draft 0.3 (`PASS WITH MINOR FINDINGS`). Records R-1…R-5 as non-blocking, with no canonical contradiction or mandatory correction; explicitly discloses that the same executor prepared Drafts 0.5–0.8, so the review is not fully independent. No Draft 0.9 is justified. Keeps F-1/F-2 OPEN, F-3 without correction and F-4 within HD-E2-05. Updates the next single task to a document-only E2-D04 dependency audit against E2-D03/E2-D11/HD-E2-02. Preserves all OPEN/NOT APPROVED statuses and authority boundaries; no Lab/DB/runtime, implementation, Project/Lab upload, commit or push is implied. Pairs with Register Draft 0.21.
