# PI SHADOW V3 — MASTER CONTINUITY & CURRENT AUTHORITY
**Snapshot:** 2026-12-11 (document review snapshot)  
**Revision:** R6.5  
**Document status:** WORKING CONTINUITY RECORD — R6.5 register-index correction candidate; NOT AN ARCHITECTURAL OR PHASE APPROVAL  
**Replaces for day-to-day continuity after owner acceptance:** R4/R5/R6/R6.1/R6.2/R6.3/R6.4 and the older `00_PI_SHADOW_V3_START_HERE.md`, `03_PI_SHADOW_V3_CURRENT_STATE.md`, and `04_PI_SHADOW_V3_AUTHORITY_INDEX.md`  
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

**Current synchronized proposal:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_03.md` — a document-only technical proposal, PROPOSED / NOT APPROVED. Draft 0.3 incorporates four documentary corrections raised during colleague review of Draft 0.1: (F-01) adds filesystem and mount object rows aligned to canonical E2 Spec §§4.2–4.3 while leaving traversal/visibility/completeness details OPEN; (F-02) makes `EXPECTED_TARGET_ROLE_ESTABLISHED` annotation-only, with no effect on `target_relation` or classification; (F-03) adds `evidence_adequacy` to the evidence record using the six existing labels without scoring or precedence; and (F-04) corrects the Register reference to Draft 0.11. This was a colleague review of the author's own proposal, not independent sign-off. Draft 0.3 is synchronized across Claude Project, Lab `/tmp/Project/`, and ChatGPT Project with SHA-256 `52db125000b0756dca3ad98ccf454d2cfdc9547c6f42ed9d3f8d907a91c3e8bf` (39,082 bytes; 311 lines; final newline); provenance of the three checks is recorded in §7.2. It remains PROPOSED / NOT APPROVED and does not close E2-D10 or HD-E2-03.

**Next single task:** owner review of the Register Draft 0.14 + Master R6.5 candidate set. After that review, independent documentary review of D10 Draft 0.3 is a separate step and requires explicit authorization. Do not populate HD-E2-03 or change OPEN status.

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
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_03.md` | Current synchronized supplementary E2-D10 proposal | Draft 0.3 incorporates four documentary corrections from colleague review of Draft 0.1; PROPOSED / NOT APPROVED; not an independent review or human acceptance; E2-D10 and HD-E2-03 remain OPEN |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_011.md` | Prior consolidated G0 decision/criteria register baseline | Working register baseline; records D10 Draft 0.1 and is not modified by the current pointer-sync proposal |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_012.md` | Prior pointer-synchronized G0 decision/criteria register candidate | Prior candidate only; updates current D10 references to Draft 0.3; not approved or accepted; superseded as the current register candidate by Draft 0.13 and then Draft 0.14 |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_013.md` | Prior pointer-aligned G0 decision/criteria register candidate | Prior candidate only; §5 points to Master R6.4; retained unchanged as historical candidate; not approved or accepted |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_014.md` | Current proposed pointer-aligned G0 decision/criteria register | Candidate only; updates current D10 references to Draft 0.3 and §5 next-step pointer to Master R6.5; not approved or accepted; all applicable OPEN statuses remain OPEN |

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
- E2-D10: D10 Attribution Proposal Draft 0.3 is the current synchronized document-only proposal. Its four documentary corrections address filesystem/mount object rows, annotation-only target-role marker semantics, explicit `evidence_adequacy` recording, and the Register 0.11 source reference. Evidence thresholds remain subtype-specific and OPEN; no numeric threshold, D6E/R16 mapping, legitimate-object allowlist, or downstream consequence is accepted. The colleague review is not independent sign-off. E2-D10 and HD-E2-03 remain OPEN.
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

### 7.2 D10 Draft 0.3 synchronization provenance and relevant document state

D10 Draft 0.3 is reported present in all three working locations with the same SHA-256 `52db125000b0756dca3ad98ccf454d2cfdc9547c6f42ed9d3f8d907a91c3e8bf` (39,082 bytes; 311 lines; final newline). The verification provenance is:

1. **Claude Project:** Claude-reported as saved and hash-verified by Claude.
2. **Lab `/tmp/Project/`:** Claude-reported as verified by Claude, 39,082 bytes and 311 lines.
3. **ChatGPT Project:** colleague-reported as verified, 39,082 bytes, 311 lines and final newline. Claude has not independently inspected this copy. Separately, in the preceding assistant session, the Project-backed copy was materialized on the ChatGPT side and its SHA-256 was directly checked against the same value.

Claude reports that Register Draft 0.11, Master R6.1, D10 Draft 0.1 and D10 Draft 0.2 were not changed during this synchronization. This is Claude's execution report for the owner-authorized synchronization, not a separate direct inspection by ChatGPT. D10 Draft 0.1 remains preserved; Draft 0.2 was not promoted; Draft 0.3 is the current synchronized proposal, not an accepted specification.

This is not an exhaustive inventory of all Project attachments and does not assert live Lab/runtime state. Matching hashes establish byte identity only for the copies actually checked by the respective reporting party; they do not imply approval, acceptance, independent review or authority. Register Draft 0.14 and Master R6.5 prepared in this documentation sequence are local candidates only and have not been uploaded to Claude Project, Lab or ChatGPT Project; Register Draft 0.13 and Master R6.4 remain preserved as prior local candidates, with Register Draft 0.12 and Master R6.3 retained as earlier candidates. The prior baseline files remain unchanged pending owner review and explicit acceptance.
### 7.3 Phase-document retrieval

The phase-specific source documents referenced in §4 are available in the conversation/local archive as identified in this snapshot; they are not all active Project attachments. For a specific task, retrieve the exact canonical source, current supplementary proposal, relevant human decision sheet, current register and necessary review/evidence record. Do not ask the owner to restore all archived files. Do not rely on a filename alone: verify the exact version, status and source content before use.

For the next E2-D10 task, the current proposal is Draft 0.3 and the pointer-alignment candidate set is Register Draft 0.14 + this Master R6.5. The Human Decision Sheet Draft 0.3 header still names Register Draft 0.10; this stale worksheet pointer is explicitly not represented as fixed by the present two-document update. If that pointer is later aligned, update the worksheet in a separate reviewed document revision.

### 7.4 Versioning and replacement

- Maintain one active canonical filename per document role.
- For a correction, prepare and review a revised local file first; replace the active Project copy only after the owner accepts the replacement.
- Preserve the prior version in the local archive before replacing the Project attachment.
- Keep a concise change log inside each revised artifact.
- Update this Master at session closeout. Update a phase register only when a proposal review or human decision changes its recorded state.
- Never mark an item closed merely because a draft exists or a consistency review found no contradiction.

## 8. Snapshot provenance and limitations

This snapshot is based on Claude-reported verification of D10 Draft 0.3 in the Claude Project and Lab `/tmp/Project/`, the colleague-reported ChatGPT Project check (not independently inspected by Claude), the prior ChatGPT-side materialization and direct hash verification of the Project-backed copy, and the exact conversation-side files inspected for this update. §7.2 is not an exhaustive fresh Project attachment inventory. Register Draft 0.14 and Master R6.5 are local candidates only; Register Draft 0.13 and Master R6.4 remain prior local candidates, with Register Draft 0.12 and Master R6.3 retained as earlier candidates. No claim is made that any of these candidates are installed or accepted.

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

**Next single task:** owner review of Register Draft 0.14 and Master R6.5 as one candidate set. No Lab/DB/runtime work or Claude execution is authorized.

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
