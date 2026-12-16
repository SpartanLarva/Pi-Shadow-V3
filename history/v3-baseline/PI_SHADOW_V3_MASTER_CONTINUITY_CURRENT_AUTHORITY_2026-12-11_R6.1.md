# PI SHADOW V3 — MASTER CONTINUITY & CURRENT AUTHORITY
**Snapshot:** 2026-12-11 (document review snapshot)  
**Revision:** R6.1  
**Document status:** WORKING CONTINUITY RECORD — R6.1 continuity update candidate; NOT AN ARCHITECTURAL OR PHASE APPROVAL  
**Replaces for day-to-day continuity after owner acceptance:** R4/R5 and the older `00_PI_SHADOW_V3_START_HERE.md`, `03_PI_SHADOW_V3_CURRENT_STATE.md`, and `04_PI_SHADOW_V3_AUTHORITY_INDEX.md`  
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

**Active thread:** Phase 1C-0 / D6.6b / G0 closure, with the current sub-thread on VERIFY-AT-LEASE E2 design criteria, specifically E2-D10.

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

### 3.5 Current sub-thread — E2-D10

The independent documentary review `E2-D09-INDEPENDENT-REVIEW-01` of D09 Draft 0.5 is complete. Its verdict remains `FAIL — MATERIAL FINDINGS` for Draft 0.5. The material F-01 correction is recorded in D09 Draft 0.6; Register Draft 0.10 records the review and correction without promoting any OPEN status. Draft 0.7 only synchronizes document pointers; the review verdict for Draft 0.5 is not a PASS or independent sign-off for Draft 0.6/0.7.

**Prepared in this documentation update:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_01.md` — a proposed, document-only attribution contract. It separates observation, target-UID relation, and legitimate/system role; it does not invent a universal numeric threshold, subtype-specific implementation method, D6E/R16 mapping, or downstream consequence. It remains PROPOSED / NOT APPROVED and does not close E2-D10 or HD-E2-03.

**Next single task:** owner review of D10 Draft 0.1 against the canonical E2 G0 Design Specification Draft 0.1, Per-Class Contract Draft 0.3, Decision/Disposition Matrix Draft 0.1, Human Decision Sheet Draft 0.3, Register Draft 0.11, and the relevant E2/BL/D6E alignment source. Any independent review is a separate step and requires explicit authorization. Do not populate HD-E2-03 or change OPEN status.

No Lab/DB/runtime execution, inventory, implementation, tests, permissions, production action, commit or push is authorized by this documentary next step.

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
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_03.md` | Supplementary per-class technical proposal for E2-D04…D06 and D08 | Latest terminology-refined proposal; not approved; must not replace the canonical E2 spec |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md` | Supplementary E2-D09 proposal | Carries the F-01 correction from Draft 0.6; Draft 0.7 only synchronizes document pointers and has not been independently re-reviewed; NOT APPROVED |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_01.md` | Supplementary E2-D10 proposal | New document-only proposal; source-aligned draft, not independently reviewed or approved; E2-D10 and HD-E2-03 remain OPEN |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_011.md` | Current identified consolidated G0 decision/criteria register | Working register; records D09 Draft 0.5 independent review and F-01 correction in Draft 0.6, and records D10 Draft 0.1 as a document-only proposal; not approved; all applicable OPEN statuses remain OPEN |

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
- Per-Class Contract Draft 0.1 — superseded by corrected Draft 0.2; Draft 0.2 is in turn superseded by terminology-refined Draft 0.3.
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
- E2-D04…D06 and D08: corrected per-class proposal exists; independent review/acceptance remains separate from implementation.
- E2-D07: whether pending signals/timers are mandatory.
- E2-D09: D09 Draft 0.5 independent review returned FAIL — MATERIAL FINDINGS (F-01 MAJOR); Draft 0.6 corrects F-01 and Draft 0.7 synchronizes current pointers only. Draft 0.7 remains NOT APPROVED. Numeric budget and operational-cost acceptance require evidence and human decision.
- E2-D10: D10 Attribution Proposal Draft 0.1 is prepared as a document-only proposal. Evidence thresholds remain subtype-specific and OPEN; no numeric threshold, D6E/R16 mapping, legitimate-object allowlist, or downstream consequence is accepted. E2-D10 and HD-E2-03 remain OPEN.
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
- Keep one active continuity/current-authority document: the latest owner-accepted Master. R4 is the currently installed Master reported by the owner; this R6.1 is a continuity-update candidate and supersedes R4 for navigation only after owner acceptance. Older snapshots and R1–R3 remain superseded for navigation.
- Keep permanent project rules (`01`) and collaboration protocol (`02`) as separate documents because they have distinct roles.
- Keep phase-specific documents in the local archive unless they are needed for the current review. Attach or reopen only the exact source set needed for the active task; do not restore an entire phase archive.
- Do not merge distinct authority types merely to reduce attachment count. Design specification, human decision, status register, review record and primary execution evidence must remain distinguishable, with their own provenance and status.
- A newer draft is not automatically accepted. Supersession applies only to the specific document role/version lineage established by its change log and review evidence.
- Preserve unique historical evidence, rationale, unresolved decisions and change history. Never delete the only copy because a document is no longer active.
- The full `New Text Document.md` transcript and historical diffs may remain in the local archive. They are useful for lineage but are not required as active Project attachments for routine continuation.

### 7.2 Owner-reported active Project documents relevant to this thread

The owner reports that the R4 Documentation Alignment package is installed in the Project under `claude/…`. The four documents in that package have SHA-256 values matching the package `SHA256SUMS.txt` and the corresponding Lab files, as reported by the owner and checked against the four conversation-side files:

1. `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md`
2. `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_03.md`
3. `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_010.md`
4. `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-11_R4.md`

The owner additionally reports that D09 Draft 0.6 remains attached alongside Draft 0.7; Draft 0.6 is superseded for current navigation by Draft 0.7, but its historical content is retained. Register Draft 0.9 and Master R3 were not installed. The register filename is exactly `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_010.md`; do not rename it to `_10`, because the current documents point to the `_010` filename.

This is an owner-reported subset relevant to the active thread, not an exhaustive fresh inventory of all Project attachments. No claim is made here about other attachment membership. The R4 package installation and matching hashes do not by themselves mean R4 or any phase design is approved. The owner reports that D10 Draft 0.1 and Master R5 are staged in `/tmp/Project/` and have not been uploaded to the Claude Project; R4 therefore remains the installed Master there. R5 is retained as a historical continuity candidate. This R6 and Register Draft 0.11 are new candidates and do not replace R4 until owner acceptance and the agreed two-sided synchronization are complete.
### 7.3 Phase-document retrieval

The phase-specific source documents referenced in §4 are available in the conversation/local archive as identified in this snapshot; they are not all active Project attachments. For a specific task, retrieve the exact canonical source, current supplementary proposal, relevant human decision sheet, current register and necessary review/evidence record. Do not ask the owner to restore all archived files. Do not rely on a filename alone: verify the exact version, status and source content before use.

For the next E2-D10 task, the required source set is listed in §3.5. If any exact source is no longer available in the active conversation or archive, identify only that missing document and request only that item.

### 7.4 Versioning and replacement

- Maintain one active canonical filename per document role.
- For a correction, prepare and review a revised local file first; replace the active Project copy only after the owner accepts the replacement.
- Preserve the prior version in the local archive before replacing the Project attachment.
- Keep a concise change log inside each revised artifact.
- Update this Master at session closeout. Update a phase register only when a proposal review or human decision changes its recorded state.
- Never mark an item closed merely because a draft exists or a consistency review found no contradiction.

## 8. Snapshot provenance and limitations

This snapshot is based on the owner-reported R4 package installation and attachment subset in §7.2, plus the exact conversation/local source files inspected for this documentary update. §7.2 is not an exhaustive fresh Project attachment inventory. Phase-specific source documents referenced in §4 were available as conversation/local files but are not all represented as active Project attachments.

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

**Completed in this R6 alignment update:**
- corrected the active sub-thread pointer to E2-D10 and relabeled the D09 material as review history;
- synchronized the current Register pointer to Draft 0.11 and recorded D10 Draft 0.1 as an existing supplementary proposal;
- preserved the exact R4-installed / R5-staged distinction reported by the owner; R6 remains a candidate pending owner acceptance and two-sided synchronization;
- preserved E2-D10, HD-E2-03, all other HD-E2 decisions, G0 and G0-VAL-E2 as OPEN, and D6.6b as NOT APPROVED.

**Next single task:** owner review of D10 Draft 0.1. Any independent review is a separate step and requires explicit authorization. No Lab/DB/runtime work is authorized.

**Revision R3 change log (historical):** records independent D09 Draft 0.5 review verdict `FAIL — MATERIAL FINDINGS`, F-01 correction in Draft 0.6 and the then-current Register Draft 0.9. Its initial characterization of the read-only `/tmp` file listing as out of scope is superseded by the owner's clarification recorded in R4.

**Revision R4 change log (historical):** synchronizes current pointers to D09 Draft 0.7, Human Decision Sheet Draft 0.3 and Register Draft 0.10; preserves historical source references to the actual D09 Draft 0.5 review set; clarifies that read-only access to exact owner-provided files in the designated Lab `/tmp` staging directory is part of the document handoff workflow, not general Lab diagnostic access. No semantic design, human decision, OPEN status, G0 closure, execution permission or production authority changes.

**Revision R5 change log (historical candidate):** corrects the stale R4 §7.2 attachment snapshot using the owner's report that the four R4 package documents are installed and that D09 Draft 0.6 remains attached alongside Draft 0.7; records the exact `_DRAFT_010.md` register filename; records that Register 0.9 and Master R3 were not installed; adds D10 Draft 0.1 as the current document-only proposal and updates the next action to owner review. No G0 decision, E2-D10/HD-E2-03 status, design approval, execution permission, Lab state, or production authority changes.

**Do not ask the owner to repeat known technical context. Do not start a second workstream.**


**Revision R6 change log (candidate):** corrects the stale active-thread pointer from E2-D09 to E2-D10; relabels §3.4 as D09 review history; synchronizes current Register references to Draft 0.11; records the already-prepared D10 Draft 0.1 and owner-review next step; and clarifies that R4 remains the installed Master in the Claude Project per the owner's report while R5/D10 remain staged in `/tmp/Project/`. R6 and Register Draft 0.11 are candidates pending owner review, acceptance and two-sided synchronization. No technical design, human decision, OPEN status, G0 closure, execution permission, Lab state, or production authority changes.


**Revision R6.1 change log (candidate):** corrects the stale self-reference in §7.1 from R5 to R6.1. No other content, document pointer, technical design, human decision, OPEN status, G0 closure, execution permission, Lab state, or production authority changes.
