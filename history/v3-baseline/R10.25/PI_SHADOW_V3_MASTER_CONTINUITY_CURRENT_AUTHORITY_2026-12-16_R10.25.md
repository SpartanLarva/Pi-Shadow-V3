# PI SHADOW V3 --- MASTER CONTINUITY & CURRENT AUTHORITY

**Snapshot:** 2026-12-16 (continuity snapshot; document-derived, not live-state verification)\
**Revision:** R10.25\
**Document status:** WORKING CONTINUITY RECORD --- R10.25 is a documentary successor of R10.24. It records the
owner KEEP OPEN directions for D-02.A and D-01 (§50). R10.24 (§49) and all earlier revisions
remain preserved unchanged. It does not change accepted technical decisions, gates or
authorizations.\
**Replaces for day-to-day continuity after owner acceptance:**
R4/R5/R6/R6.1/R6.2/R6.3/R6.4/R6.9 and the older
`00_PI_SHADOW_V3_START_HERE.md`, `03_PI_SHADOW_V3_CURRENT_STATE.md`, and
`04_PI_SHADOW_V3_AUTHORITY_INDEX.md`\
**Does not replace:** `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md`,
`02_PI_SHADOW_COLLABORATION_PROTOCOL.md`, or phase-specific source
documents.

------------------------------------------------------------------------

## 0. Continuity entrypoint and new-chat startup

`PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.25.md` is the compact operational
starting card. It is a derived snapshot, not an authority document and
not a second Master.

For every new chat:

1. Read `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.25.md` first. Use it to
   identify the active thread, immediate next action, exact source
   documents and items that must not be repeated.
2. Read this Master R10.25 for the current navigation/status record,
   accepted decisions, gates and historical continuity.
3. Read `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md` for permanent
   architecture and safety invariants.
4. Read the current Project copy of
   `02_PI_SHADOW_COLLABORATION_PROTOCOL.md` for execution/review rules.
   The 2.1 draft is not active unless the owner explicitly installs it.
5. Open only the phase-specific documents and primary evidence required
   by the active task. Do not load the full historical archive by default.
6. If a Current State pointer is stale, a source is missing, two copies
   conflict, or a status cannot be established, mark it `NOT VERIFIED`
   and resolve the exact source before proceeding. Do not reconstruct
   missing facts from chat history or memory.

**Authority rule:** phase-specific accepted decisions and primary
evidence remain authoritative within their scope. This Master is the
navigation/status index. Current State is only a compact projection of
the Master and active task evidence. Neither a newer file nor a
chat-history statement automatically changes an accepted decision.
`ACCEPTED`, `PROPOSED`, `OPEN`, `NOT VERIFIED`, `NOT APPROVED` and
`NOT AUTHORIZED` remain distinct.

## 1. Permanent project identity and collaboration model

Pi Shadow V3 is a new research laboratory. V2 is a legacy/shared runtime
and source of lessons, not an architecture to copy automatically.

Roles: - **Project owner:** makes human/policy decisions, accepts
residual risk, authorizes scope changes and risky operations. -
**ChatGPT:** architectural integrator/reviewer; maintains continuity,
chooses the next technical step, prepares Claude handoffs, and checks
returned evidence. ChatGPT does not have direct Lab/repository/DB
access. - **Claude:** technical executor/challenger with direct access
to the user's Lab/repository/DB/runtime. A task/handoff is not itself
permission beyond the explicitly authorized scope.

Working sequence:
`DOCUMENTATION → REVIEW → HUMAN APPROVAL → CLAUDE EXECUTION → EVIDENCE → VERIFICATION`

Current phase restriction overrides generic workflow: **the active work
remains documentation-first. The historical owner-authorized bounded Claude
read-only source inspection described in
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_SOURCE_INSPECTION_TASK_DRAFT_01.md`
was reported complete by Claude and adjudicated as
`LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE`. This does not
authorize DB/runtime/host inventory, code/test execution, writes,
permissions, production, commit or push.**

## 2. Non-negotiable V3 architecture and safety boundaries

-   Pipeline: market data → discovery → hypothesis → scientific
    validation → strategy research → economic evaluation → Factory
    compile/package → Conformance → Final Confirmation → Candidate
    Review → Human Approval → Dry Run.
-   No automatic process approves Production. Human Approval is the only
    production gate.
-   Discovery identifies phenomena; Hypothesis Lab formalizes testable
    hypotheses; Scientific Validation tests claims.
-   Calibration & Null Models must be calibrated before a method is
    eligible for Scientific Validation.
-   Strategy Research creates immutable/versioned `StrategySpec vN`;
    Economic Evaluator evaluates that exact frozen spec; Factory
    packages the same spec without modifying it.
-   Factory is not an economic selection engine. Economic selection is
    downstream.
-   Conformance verifies the exact `StrategySpec` hash + artifact hash
    and execution semantics. Economic evaluation is not accepted before
    Conformance PASS.
-   Final Confirmation verifies the same pair on independent data.
-   Observation-aware code must preserve
    `loaded_symbols ⊆ observation_territory`;
    `get_observation_territory()` is the only observation-scope source
    of truth.
-   No look-ahead; preserve `event_time`, `exchange_time`,
    `received_time`, `availability_time`.
-   Market Research Data and Execution & Cost data are separate
    contracts. Historical costs without quote/execution evidence are
    `ASSUMED`, not `MEASURED`.
-   Preserve evidence and lineage. Do not delete historical evidence
    merely to simplify the current working set.
-   Diagnose before fixing; distinguish
    imported/called/producer/consumer; prove input → processing →
    output.
-   Progress must be measurable; no infinite retries or silent stalls.
-   Unknown DSL operators must produce explicit `UNKNOWN_OPERATOR`,
    never silent semantic substitution.

## 3. Current state and the one active thread

### 3.1 Current phase and active work

**Active phase and gates:** Phase 1C-0 / D6.6b / G0 closure,
sub-thread E2-D04. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED. No implementation or production work is
authorized.

**One active technical thread:** Existing Infrastructure Reuse
Assessment → Reuse Mapping against V3 C1/C2/C3 and Coordinator
lifecycle requirements. This is a documentary architecture-assessment
thread, not an implementation thread.

**Latest mapping artifact:**  
`PHASE_1C_0_E2_D04_EXISTING_INFRASTRUCTURE_REUSE_MAPPING_DRAFT_03.md`
— Draft 0.3, SHA-256
`3de03ce0b88dc84aed3dd2dd480c89db509fa19f9efc175cee0a88ad567a43cd`,
37,010 bytes. Status: ARCHITECTURAL RECOMMENDATION —
PROPOSED / NOT APPROVED. Its documentary review found no material
defect and one minor precision correction in §3.1: define
`OWNER-ACCEPTED` as an owner decision explicitly accepted and recorded
in a source document without elevating that source document's own
approval status. The correction has not yet been applied.

**Next single task:** produce Mapping Draft 0.4 with only that §3.1
definition correction; preserve all other content, evidence classes,
policy labels, unresolved discrepancies and gate statuses. Then perform
one bounded verification of the exact change. Do not treat the mapping
as owner-approved or implementation-authorized.

**Architectural direction already established for this thread:**
V2 is an operational asset and evidence source, not a V3 architecture
constraint. No V2 application/control-plane component is presumed
reusable. The owner's statement that collectors are clean is
OWNER-REPORTED context, not blanket reuse approval or proof of data
quality. Collectors, their dependencies and their produced data must be
evaluated separately. PostgreSQL/schema is also a candidate to evaluate,
not a predetermined V3 foundation. OS facilities are assessed
independently of V2 application code.

**Owner clarification about V3 implementation:** the owner stated on
2026-12-14 that V3 has no implementation code beyond documentation.
Earlier bounded source reports described untracked Ledger-related
research files and tests. These are not treated as an accepted,
deployed or production V3 implementation. Their current repository
state was not rechecked for this continuity update; do not reopen broad
V3 searches merely to repeat that no V3 implementation has been built.

**Work mode:** document-only for the current continuity/mapping work.
The Existing Infrastructure Reuse Assessment is a reported read-only
Lab/V2/OS snapshot dated 2026-12-14, not a live-state guarantee.
No database query or fault test was performed in that assessment.
No Lab/Production state was independently checked during this
continuity update.

**R10.15 pointer update (2026-12-15):** Mapping Draft 0.4 was produced
(only the §3.1 `OWNER-ACCEPTED` definition changed); the owner accepted
the review result PASS WITH FINDINGS; the Mapping remains PROPOSED /
NOT APPROVED. The one active technical thread is now E2-D04 launch
attempt identity: the owner accepted Option A semantics (§40), and the
next artifact is the read-only Existing Discovery/Reconciliation Audit
Draft 0.1 (`PHASE_1C_0_E2_D04_EXISTING_DISCOVERY_RECONCILIATION_AUDIT_DRAFT_01.md`),
which awaits review. The "Next single task" and "Latest mapping
artifact" text above is retained as historical R10.14 pointer and is
superseded by this paragraph.

**R10.16 pointer update (2026-12-15; references updated in R10.17, §42):** the owner accepted Alternative 1
(reversible / embedded unit-name mapping) with Reading X (existing
host-managed representation) as a naming policy (§41). The one active
technical thread remains E2-D04 launch attempt identity / unit-name
identity discovery. The decision record is
`PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15_R10.17.md`; the proposed next task is the bounded documentary brief
`PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_02.md` (proposal only). The R10.15 pointer paragraph above (Audit Draft
0.1 awaiting review) is retained as historical and is superseded by
this paragraph.

**R10.20 pointer update (2026-12-16):** the one active technical thread remains
E2-D04 launch attempt identity / unit-name identity discovery. The bounded
global non-reuse feasibility audit is documentarily closed at `NOT PROVEN`
(§45); compact operational pointers are in
`PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.22.md`. The R10.15 and R10.16
pointer paragraphs above and the R10.17 Current State reference below are
retained as historical and are superseded by this paragraph and §45. No
accepted decision or gate changes.

**R10.23 pointer update (2026-12-16):** the one active technical thread remains
E2-D04. Compact operational pointers are in
`PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.23.md`; the R10.22 Lab verification,
Mapping Feasibility Draft 0.4 status and the next-phase readiness assessment are
recorded in §48. The Current State pointer in the R10.20 paragraph above is
retained as historical and is superseded by this paragraph. No accepted decision
or gate changes.

**R10.24 pointer update (2026-12-16):** the one active technical thread remains
E2-D04. The active document is now the Production Deployment-Topology Decision Brief
Draft 0.3 (§49): a document-only brief for owner review, in which only D-02.A and the
D-01 configuration-source principle are ready for an owner decision; D-02.B, D-02.C,
D-03 and all D-01 values wait for technical evidence. Compact operational pointers are
in `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.24.md`. The pointers in the R10.23
paragraph above and the "no task scheduled" statement recorded in §48.4 are retained
as historical and are superseded for the active-document pointer by this paragraph.
No accepted decision or gate changes.

**R10.25 pointer update (2026-12-16):** the one active technical thread remains
E2-D04. The owner has recorded Option C --- KEEP OPEN --- for D-02.A and for the D-01
configuration-source principle (§50; record `PHASE_1C_0_E2_D04_OWNER_DECISION_RECORD_D02A_D01_KEEP_OPEN_2026-12-16_R10.25.md`). Both items remain
OPEN and are no longer awaiting an owner response; no owner decision is pending. Compact
operational pointers are in `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.25.md`. The R10.24
paragraph above (Brief Draft 0.3 as active document, owner review) is retained as
historical and is superseded for the next-step pointer by this paragraph. No accepted
decision or gate changes.

**Accepted decisions and gates remain unchanged** (R10.15 added the
Option A semantic decision and R10.16 adds the unit-name mapping policy
below; nothing else changes):
- HD-E2-09: ACCEPTED; HD-E2-01...08: OPEN.
- HD-E2-D04-RUNNING-01: ACCEPTED.
- HD-E2-D04-ABORT-02: ACCEPTED (responsibility boundary only).
- HD-E2-D04-UNIT-IDENTITY-03: ACCEPTED.
- HD-E2-D04-UNIT-SCOPE-05: ACCEPTED (Option B).
- HD-E2-D04-ORDER-04: ACCEPTED (Option A, event ordering only).
- OS-level Access Ledger sole-writer requirement: ACCEPTED.
- Same trusted Ledger writer identity owns `recover_uncertain()`
  responsibility; this does not authorize invocation or mutation.
- UID-pool authority scope: OWNER-ACCEPTED / SCOPE ONLY; no existing
  producer or durable lease anchor is assumed.
- Launch attempt identity semantics, Option A (2026-12-15):
  OWNER-ACCEPTED, semantics only; `launch_attempt_ref = launch_id`, a
  correlation identifier with no independent durability; the durable
  pre-append anchor question remains OPEN / NOT PROVEN (see §40).
- Unit-name mapping policy, Alternative 1 + Reading X (2026-12-15):
  OWNER-ACCEPTED, naming policy only; an enumerated, already-materialized
  unit name must identify/recover its `launch_id`; the unit name is an
  existing host-managed representation, not a new identity abstraction;
  no recovery or durability guarantee (see §41).
- D-02.A, E2-D04, G0-VAL-E2 and G0: OPEN.
- D6.6b and Per-Class Draft 0.12: NOT APPROVED.
- Pre-start Ledger append: NOT AUTHORIZED.
- Broker support Contract Draft 0.6 §3: NOT ADOPTED.
- Collaboration Protocol 2.1: DRAFT / NOT ACTIVE until owner installs.
- Implementation and Production: NOT AUTHORIZED / NOT APPROVED.

The compact operational details and exact task pointers are maintained
in `PI_SHADOW_V3_CURRENT_STATE_2026-12-15_R10.17.md`. This section records
the durable phase/thread pointer and must not silently elevate draft
documents or owner-reported context into accepted authority.

### 3.2 Accepted classification decision --- G0 variant A

The owner selected variant A on 2026-12-10:

> G0 = decisions plus defined and approved acceptance criteria. Actual
> system/implementation evidence is obtained in G1--G2.

This is a classification decision only. It is **not** G0 closure
approval. A defined criterion is not evidence that runtime meets it.

### 3.3 Critical G0 distinctions

-   **AW-4 = TD1-E3(a):** inherited writable-FD tests; separate G1/G2
    evidence, not a G0 prerequisite.
-   **VERIFY-AT-LEASE E3(b):** residual objects + negative controls;
    separate G1/G2 evidence, OPEN / NOT EXECUTED, not a G0 prerequisite.
-   **VERIFY-AT-LEASE E2:** exact surface to inspect; remains a G0
    design/acceptance criterion.
-   **TD1-E4 / TD-2:** outside G0; no prevention guarantee may be
    claimed.
-   **T34--T36:** downstream G2 prerequisites, not G0 closure criteria.
-   Root/M2 exclusion and residual-risk acceptance remain a human
    decision (G0-JA / HD-E2-08).

## 4. Canonical phase sources and local archive inventory

The following table identifies source roles and versions, not a
requirement that every listed document remain attached to the active
Project. Phase files are retrieved from the conversation/local archive
as needed. Before relying on any source, verify the exact file, version,
status and contents.

### 4.1 Core G0 source documents

  -------------------------------------------------------------------------------------------
  Document                                               Role               Status / use
  ------------------------------------------------------ ------------------ -----------------
  `PHASE_1C_0_D6_6b_ISOLATION_DESIGN_R30_ERRATUM1.md`    Detailed D6.6b     Working design
                                                         isolation design   draft; not
                                                         and unresolved     approved
                                                         design             
                                                         constraints        

  `PHASE_1C_0_D6_6b_G0_3_CN3_TD1(5).md`                  Synchronized       Latest
                                                         CN-3 / TD-1 /      identified
                                                         G0-3 source        synchronized
                                                                            source in the
                                                                            2026-12-10
                                                                            snapshot; not
                                                                            G0 approval

  `PHASE_1C_0_D6_6b_G0_CLOSURE_REVIEW_MATRIX_M2(2).md`   G0 closure         Latest
                                                         matrix and G0 vs   identified M2
                                                         G1/G2              source in the
                                                         classification     snapshot

  `PHASE_1C_0_D6_6b_G0_DECISION_BRIEF_DB1.md`            Historical         Variant A was
                                                         decision brief     subsequently
                                                         for variants       selected; brief
                                                         A/B/C              is not the
                                                                            decision by
                                                                            itself

  `PHASE_1C_0_D6_6b_G0_CLOSURE_ASSESSMENT_A2.md`         G0 closure         Document-only
                                                         assessment         assessment;
                                                                            concludes G0
                                                                            cannot close on
                                                                            the recorded
                                                                            documents; not
                                                                            approval
  -------------------------------------------------------------------------------------------

### 4.2 E2 canonical design and decision documents

  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Document                                                                                                              Role                      Status / use
  --------------------------------------------------------------------------------------------------------------------- ------------------------- -----------------------------------------------------------------------
  `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`                                                            **Single canonical E2     Working design spec; not approved
                                                                                                                        G0 design source**        

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_20.md` --- historical worksheet snapshot; superseded by current Draft 0.44 (suffix 45).

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_12.md`                                Current supplementary     Draft 0.12 preserves Process-only `SEMANTICS_UNRESOLVED`, independent
                                                                                                                        per-class working         `completeness_result = COMPLETE`, fail-closed gate and no overall
                                                                                                                        proposal for              mapping/precedence; Gemini targeted follow-up review PASS on four
                                                                                                                        E2-D04...D06 and D08      questions (not full technical approval or human acceptance); ADV-01
                                                                                                                                                  remains OPEN for E2-D05 subtype contract; WORKING TECHNICAL DESIGN
                                                                                                                                                  PROPOSAL --- NOT APPROVED; E2-D04 remains OPEN; must not replace
                                                                                                                                                  canonical E2 spec. SHA-256
                                                                                                                                                  `b8096747fc8a61abdd301cc7ceb49d18a839d3c95ccb5012b1555f15bf57a79b`;
                                                                                                                                                  77,692 bytes; 627 lines

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D09_COMPLETION_AND_BUDGET_PROPOSAL_DRAFT_07.md`                                        Supplementary E2-D09      Carries the F-01 correction from Draft 0.6; Draft 0.7 only
                                                                                                                        proposal                  synchronizes document pointers and has not been independently
                                                                                                                                                  re-reviewed; NOT APPROVED

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_NAMESPACE_AND_TASK_CREDENTIAL_SEMANTICS_ANALYSIS_DRAFT_04.md`                  Current supporting        Working technical analysis --- NOT APPROVED; Draft 0.4 incorporates
                                                                                                                        technical analysis for    Claude-reported source trace (no allocator, pool journal, UID-bearing
                                                                                                                        E2-D04 UID                lease, launcher or E2 `target_uid` caller found in searched V3
                                                                                                                        coordinate-frame and      scope); owner-accepted coordinate remains conditional; future
                                                                                                                        task credential           producer contract, mapping evidence and task credential semantics
                                                                                                                        semantics                 remain OPEN

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_SOURCE_TRACE_ADJUDICATION_DRAFT_01.md`                                         Adjudication of Claude    `LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE`; based on
                                                                                                                        source-trace report       owner-provided report, not independently verified by ChatGPT

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_06.md`                Future V3-owned           Owner-confirmed V3 ownership; HD-E2-09 accepted: per-invocation
                                                                                                                        target-UID producer       UID-pool worker, direct broker client, `(unit, InvocationID)`
                                                                                                                        and invocation-binding    principal; no proxy; FD recipient isolation and technical details
                                                                                                                        contract proposal         remain OPEN; NOT APPROVED. SHA-256
                                                                                                                                                  `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18d13066c79272e1733`
                                                                                                                                                  (13,975 bytes; 130 lines; exact supplied file identity)

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_RESEARCH_AND_UID_POOL_PROCESS_ROLE_ADJUDICATION_DRAFT_01.md`                    Historical                Superseded as an OPEN recommendation by owner acceptance HD-E2-09;
                                                                                                                        process-role              retained for decision lineage
                                                                                                                        recommendation            

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_TARGET_UID_AUTHORITY_COORDINATE_DECISION_PROPOSAL_DRAFT_02.md`                     Target UID                Records owner acceptance of the initial user namespace of the
                                                                                                                        authority-coordinate      UID-pool-owning kernel as target UID authority coordinate,
                                                                                                                        decision proposal         conditional on allocator→pool→lease lineage proof; DOCUMENTARY
                                                                                                                                                  DECISION RECORD --- technical contract not approved

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_SOURCE_INSPECTION_TASK_DRAFT_01.md`                               Claude read-only          Owner-authorized bounded source-only tracing; reported complete by
                                                                                                                        source-inspection         Claude; adjudication records LINEAGE NOT ESTABLISHED IN SEARCHED V3
                                                                                                                        handoff                   SCOPE; no DB/runtime/host inventory, code/test execution, writes,
                                                                                                                                                  permissions, production, commit or push

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_NAMESPACE_AND_TASK_CREDENTIAL_SEMANTICS_ADVERSARIAL_REVIEW_DRAFT_01.md`        ChatGPT adversarial       `PASS WITH MATERIAL FINDINGS`; not independent external sign-off;
                                                                                                                        review of Analysis        findings F-01...F-03 addressed in Analysis Draft 0.2; review note
                                                                                                                        Draft 0.1                 remains documentary only

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D10_ATTRIBUTION_PROPOSAL_DRAFT_05.md`                                                  Current synchronized      Draft 0.5 has PASS documentary reviews (ChatGPT and colleague) and
                                                                                                                        supplementary E2-D10      the canonical lineage edge/reverse-index rule; PROPOSED / NOT
                                                                                                                        proposal                  APPROVED; no human policy acceptance; E2-D10 and HD-E2-03 remain OPEN

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_011.md`                                                     Prior consolidated G0     Working register baseline; records D10 Draft 0.1 and is not modified
                                                                                                                        decision/criteria         by the current pointer-sync proposal
                                                                                                                        register baseline         

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_012.md`                                                     Prior                     Prior candidate only; updates current D10 references to Draft 0.3;
                                                                                                                        pointer-synchronized      not approved or accepted; superseded as the current register
                                                                                                                        G0 decision/criteria      candidate by Draft 0.13 and then Draft 0.14
                                                                                                                        register candidate        

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_013.md`                                                     Prior pointer-aligned     Prior candidate only; §5 points to Master R6.4; retained unchanged as
                                                                                                                        G0 decision/criteria      historical candidate; not approved or accepted
                                                                                                                        register candidate        

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_014.md`                                                     Prior pointer-aligned     Prior candidate paired with Master R6.5; superseded as a navigation
                                                                                                                        G0 decision/criteria      candidate by Draft 0.15 and then Draft 0.16; preserved unchanged
                                                                                                                        register candidate        

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_015.md`                                                     Prior pointer-aligned     Prior candidate paired with Master R6.6; superseded as the current
                                                                                                                        G0 decision/criteria      navigation candidate by Draft 0.16; preserved unchanged
                                                                                                                        register candidate        

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_016.md`                                                     Prior G0                  Preserved unchanged as prior candidate; superseded by Draft 0.17 and
                                                                                                                        decision/criteria         then Draft 0.18
                                                                                                                        register candidate        

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_017.md`                                                     Prior pointer-aligned     Local candidate paired with Master R6.8; superseded as current
                                                                                                                        G0 decision/criteria      navigation candidate by Draft 0.18; preserved unchanged
                                                                                                                        register candidate        

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_018.md`                                                     Prior pointer-aligned     Preserved unchanged as prior candidate; superseded as the current
                                                                                                                        G0 decision/criteria      navigation candidate by Draft 0.19; NOT APPROVED
                                                                                                                        register candidate        

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_024.md`                                                     Prior                     Superseded as current pointer candidate by Draft 0.25; retained as
                                                                                                                        source-inspection         historical local candidate
                                                                                                                        authorization register    
                                                                                                                        candidate                 

  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_035.md`                                                     Historical/superseded     Preserved historical pointer candidate; superseded by later Register
                                                                                                                        register snapshot v       ersions, including current local Register Draft 0.60; NOT APPROVED
  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

### 4.2.1 Current E2-D04 documentary authority package --- local candidates

The phase-specific package remains the R10.12 candidate set for Contract, Proposal, Register, Sheet and Broker files; this R10.17 record replaces Master R10.16 as the current continuity file (R10.16, R10.15, R10.14 and R10.13 are retained unchanged as historical lineage). The R10.12 Lab file-identity verification remains as recorded in §38 and is not refreshed by R10.14. Semantic versions in document headers are authoritative; the Sheet filename suffix `45` is an artifact sequence identifier for semantic Draft 0.44.

-   `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_24.md` --- current normative Access Ledger launch-writer integration contract (Draft 2.4); NOT APPROVED. SHA-256 `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3`, 100,649 bytes, 1905 lines.
-   `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_08.md` --- deployment-neutral logical integration proposal (Draft 0.8); NOT APPROVED. SHA-256 `afd3024c44c37eb5f389aa7c7802d39b822a6983cd1a4c0c13ba42986950d4cc`, 38,445 bytes, 731 lines.
-   `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_060.md` --- current local decision/criteria register (Draft 0.60); G0 OPEN. SHA-256 `d0541ac1e7d1075878dcbac57dda537eca8878271e35c3ce96f05f1c719d8051`, 176,697 bytes, 2131 lines.
-   `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_45.md` --- current local human decision worksheet (Draft 0.44); accepted decisions preserved, HD-E2-01...08 OPEN. SHA-256 `fe3b75a139f6183328c58f67d844d6fe18402b505ab602fea58b2ba192f1a005`, 71,105 bytes, 1339 lines.
-   `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_06.md` --- supporting documentary proposal (Draft 0.6); only §§2 and 4 are cited; §3 candidate sequence is NOT ADOPTED. SHA-256 `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18d13066c79272e1733`, 13,975 bytes, 130 lines.
-   `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-15_R10.17.md` --- this continuity record (replaces Master R10.16 as current navigation/status record; R10.16, R10.15, R10.14 and R10.13 are retained unchanged as historical lineage).
-   `PI_SHADOW_V3_CURRENT_STATE_2026-12-15_R10.17.md` --- compact operational snapshot derived from this Master and the active task documents; not an authority document or parallel source of truth.
-   `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15_R10.17.md` --- owner decision record (R10.17 successor): unit-name mapping policy (Alternative 1 + Reading X), OWNER-ACCEPTED, naming policy only; SHA-256 `2e5b19e64fd83f1e36d391059edd9dc3852920e77cf9ad92957ceeb9344f2427`. Predecessor `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15.md` (SHA-256 `3e5f093b397b21de100a484743a1aea209ea961d7cad7c455794fb73d2cf5ebe`) is retained unchanged.
-   `02_PI_SHADOW_COLLABORATION_PROTOCOL_2.1_DRAFT.md` --- prepared successor of the Collaboration Protocol (working-model change); not active until the owner installs it.
-   `SHA256SUMS_R10.12_CANDIDATE.txt` (the six R10.12 documents) and `SHA256SUMS_R10.13_CONTINUITY.txt` (this record and the Protocol draft).

Historical review task (not part of the package): `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_INDEPENDENT_DOCUMENTARY_REVIEW_TASK_DRAFT_06.md` was the bounded review task for the R10.11 package. No successor review task is prepared; none is required by default under the two-agent agreement.

### 4.3 Other Phase 1C-0 design records in the local archive

  -------------------------------------------------------------------------------------------------------------------------------------------------
  Document                                                                          Role                                   Status / use
  --------------------------------------------------------------------------------- -------------------------------------- ------------------------
  `PHASE_1C_0_E2_BL_RECOVERY_D6E_ALIGNMENT_DRAFT_01.md`                             Cross-layer alignment between E2, BL   Working alignment; not
                                                                                    recovery and D6.6b.e                   approved

  `PHASE_1C_0_BL1_BL2_RECOVERY_DECISION_TREE_DRAFT_01.md`                           BL-1/BL-2 recovery decision design     Working recovery
                                                                                                                           design; not approved

  `PHASE_1C_0_D6_6b_E_STOP_QUARANTINE_POOL_UNSAFE_EVIDENCE_LIFECYCLE_DRAFT_04.md`   D6.6b.e                                Working design; not
                                                                                    stop/quarantine/pool_unsafe/evidence   approved
                                                                                    lifecycle                              

  `PHASE_1C_0_D6_6b_E_TRIGGER_AUTHORITY_MATRIX_DRAFT_03.md`                         D6.6b trigger/authority matrix         Working matrix; not
                                                                                                                           approved

  `PHASE_1C_0_VERIFY_AT_LEASE_E2_DECISION_DISPOSITION_MATRIX_DRAFT_01.md`           Earlier E2 decision/disposition        Historical/supporting
                                                                                    lineage                                input; defer to
                                                                                                                           canonical E2 spec,
                                                                                                                           current register and
                                                                                                                           Human Decision Sheet
                                                                                                                           where superseded
  -------------------------------------------------------------------------------------------------------------------------------------------------

### 4.4 Historical / superseded E2 design lineage

These are not parallel current specifications: - E2 Surface
Specification Draft 0.2/0.3 --- consolidated into the canonical E2 G0
Design Specification Draft 0.1. - E2 G0 Design Contract Draft 0.1 ---
consolidated into the canonical E2 G0 Design Specification Draft 0.1. -
E2 Independent Review Draft 0.1 --- findings F-01...F-05 were
incorporated into the canonical E2 specification; retain as review
lineage, not current spec. - E2 Consistency Review Draft 0.2 --- earlier
cross-document consistency checkpoint; does not supersede later
per-class/D09 reviews. - Per-Class Contract Draft 0.1 --- superseded by
corrected Draft 0.2; Draft 0.2 is in turn superseded by
terminology-refined Draft 0.3; Draft 0.3 is followed by Draft 0.4
(E2-D04 §4 integration), Draft 0.5 (confirmation-wording correction),
Drafts 0.6--0.8, Draft 0.9, Draft 0.10 and Draft 0.11. Drafts 0.1--0.10
are historical lineage; Draft 0.12 is the current supplementary working
proposal and remains WORKING TECHNICAL DESIGN PROPOSAL --- NOT
APPROVED. - D09 Drafts 0.1--0.6 --- superseded by pointer-synchronized
Draft 0.7. - G0 Register Drafts 0.2--0.25 --- historical/superseded
candidates; the current local register candidate is Draft 0.60 and
remains NOT APPROVED.

Do not delete the only copy of historical evidence. Keep superseded
drafts in a local archive or other durable archive; they need not all
remain attached to the active Project context.

## 5. E2 design invariants and unresolved decisions

### 5.1 Canonical E2 invariants

-   E2 is read-only observation and result production.
-   E2 does not terminate holders, clean objects, perform
    `recover_uncertain`, close the Access Ledger, or perform UID/pool
    lifecycle transitions.
-   Access Ledger remains the single exclusivity source of truth.
-   E2 observation/result evidence is separate from downstream
    disposition/action evidence.
-   Declared scope and actual coverage are recorded separately.
-   Mandatory classes come only from an explicitly approved declared
    scope.
-   No `CLEAN_WITHIN_DECLARED_SCOPE` when mandatory scope
    coverage/completeness/visibility/race criteria are not satisfied.
-   Namespace visibility alone is not proof of target-UID
    ownership/attribution.
-   A process that appears and exits entirely between observations and
    is never visible to the accepted method is outside any
    atomic/continuous-time guarantee; do not claim detection of every
    transient process.
-   E2 `ATTRIBUTION_UNCERTAIN` is not automatically mapped to D6E/R16
    attribution classes.
-   E2 `CLEAN_WITHIN_DECLARED_SCOPE` is not proof of BL-1/BL-2 holder
    termination or recovery.
-   E3(b) and AW-4 remain separate G1/G2 evidence, not G0 prerequisites.

### 5.2 E2 unresolved items

-   E2-D01...D03 and D11: exact paths,
    mount/PID/procfs/IPC/socket/memory namespace inventory, observer
    visibility and privileges; require separate authorization for any
    Lab inventory.
-   **Historical snapshot (pre-HD-E2-09; superseded):** the earlier
    stable `v3-research` worker-UID direction and unresolved question
    whether that UID was also the E2 lease target were superseded by
    HD-E2-09. **Current accepted decision:** the experiment worker uses a
    per-invocation UID-pool lease; `v3-research` is not the worker identity
    and may serve only a separately justified launcher/control role. UID
    namespace mapping, allocator→pool→lease lineage, task credential
    semantics and technical acceptance remain OPEN. The Access Ledger
    lease remains a launch lease keyed by unit/invocation, not the UID
    lease. No Per-Class semantic acceptance is inferred.
-   E2-D04...D06 and D08: corrected per-class proposal exists;
    independent review/acceptance remains separate from implementation.
-   E2-D07: whether pending signals/timers are mandatory.
-   E2-D09: D09 Draft 0.5 independent review returned FAIL --- MATERIAL
    FINDINGS (F-01 MAJOR); Draft 0.6 corrects F-01 and Draft 0.7
    synchronizes current pointers only. Draft 0.7 remains NOT APPROVED.
    Numeric budget and operational-cost acceptance require evidence and
    human decision.
-   E2-D10: D10 Attribution Proposal Draft 0.5 is the current
    synchronized document-only proposal. It preserves the separate
    observation/relation/role axes, subtype-specific evidence and
    positive-evidence requirement for `EXCLUDED`; its lineage rule makes
    `parent_per_class_record_ref` canonical and Per-Class `finding_refs`
    a derived reverse index. ChatGPT independent documentary review and
    the separate colleague review both returned PASS. Draft 0.5 remains
    PROPOSED / NOT APPROVED; these reviews do not constitute human
    policy acceptance. Evidence thresholds remain subtype-specific and
    OPEN; no numeric threshold, D6E/R16 mapping, legitimate-object
    allowlist or downstream consequence is accepted. E2-D10 and HD-E2-03
    remain OPEN.
-   E2-D12 / G0-JA: root/M2 exclusion and residual-risk acceptance.
-   Cross-cutting aggregation: no overall-result precedence/tie-break
    accepted.
-   Cross-cutting evidence: schema, persistence, retention/integrity,
    owner and reviewer OPEN.
-   Cross-cutting authority: exact existing downstream lifecycle owner
    OPEN.

### 5.3 Human decisions

HD-E2-01...08 remain OPEN: 1. pending signals/timers; 2. acceptance of
exact declared scope after inventory; 3. residual object/attribution
risk; 4. timeout/operational-cost envelope; 5. overall-result
aggregation/precedence; 6. downstream lifecycle authority for non-clean
results; 7. evidence ownership/persistence/reviewer; 8. root/M2
exclusion and residual-risk acceptance.

A proposal or blank decision sheet is not acceptance. Conditional G0
decisions must follow M2 §2б requirements; no conditional decision is
created by this continuity record.

## 6. Permission boundary for the current phase

Until a separate explicit authorization changes the phase boundary, do
not: - send Claude an execution task; - run Lab/DB/runtime inventory or
commands, except read-only listing/reading of the exact owner-provided
review files in the designated Lab `/tmp` document-staging directory; -
run E2, E3(b), AW-4, benchmarks, tests or fault injection; - perform
sandbox implementation or code changes; - change permissions, ACLs,
mounts, users, systemd, root settings or services; - modify Access
Ledger, UID lifecycle, cleanup/recovery behavior or production state; -
perform Production actions; - commit or push; - start Phase 1C-1.

Allowed current work: inspect Project documents, perform documentary
comparison/review, prepare local draft documents, and update the
continuity record. Do not claim live runtime facts.

## 7. Project document consolidation and archive policy

The objective is a small, coherent active Project set while preserving
every source, decision, review, diff and evidence item in the user's
durable local archive. Active attachment membership is a convenience for
current work; it does not determine whether a document is historically
important or authoritative.

### 7.1 Rules

-   Keep one active continuity/current-authority document: the latest
    owner-accepted Master. **Historical R6.5 snapshot note (not a current
    pointer):** R6.1 was the prior continuity candidate; R6.2 the prior
    pointer-sync candidate; R6.3 the prior provenance-correction
    candidate; R6.4 the prior candidate with an incomplete §4.2 register
    index; R6.5 was the register-index correction candidate. Those
    snapshot references are superseded by later Master revisions. No
    Master candidate becomes authority merely by being generated or
    synchronized.
-   Keep permanent project rules (`01`) and collaboration protocol
    (`02`) as separate documents because they have distinct roles.
-   Keep phase-specific documents in the local archive unless they are
    needed for the current review. Attach or reopen only the exact
    source set needed for the active task; do not restore an entire
    phase archive.
-   Do not merge distinct authority types merely to reduce attachment
    count. Design specification, human decision, status register, review
    record and primary execution evidence must remain distinguishable,
    with their own provenance and status.
-   A newer draft is not automatically accepted. Supersession applies
    only to the specific document role/version lineage established by
    its change log and review evidence.
-   Preserve unique historical evidence, rationale, unresolved decisions
    and change history. Never delete the only copy because a document is
    no longer active.
-   The full `New Text Document.md` transcript and historical diffs may
    remain in the local archive. They are useful for lineage but are not
    required as active Project attachments for routine continuation.

### 7.2 Historical D10 Draft 0.3 synchronization provenance

At the prior synchronization point, D10 Draft 0.3 was reported present
in all three working locations with the same SHA-256
`52db125000b0756dca3ad98ccf454d2cfdc9547c6f42ed9d3f8d907a91c3e8bf`
(39,082 bytes; 311 lines; final newline). The verification provenance
is:

1.  **Claude Project:** Claude-reported as saved and hash-verified by
    Claude.
2.  **Lab `/tmp/Project/`:** Claude-reported as verified by Claude,
    39,082 bytes and 311 lines.
3.  **ChatGPT Project:** colleague-reported as verified, 39,082 bytes,
    311 lines and final newline. Claude has not independently inspected
    this copy. Separately, in the preceding assistant session, the
    Project-backed copy was materialized on the ChatGPT side and its
    SHA-256 was directly checked against the same value.

Claude reports that Register Draft 0.11, Master R6.1, D10 Draft 0.1 and
D10 Draft 0.2 were not changed during this synchronization. This is
Claude's execution report for the owner-authorized synchronization, not
a separate direct inspection by ChatGPT. D10 Draft 0.1 remains
preserved; Draft 0.2 was not promoted; Draft 0.3 is retained as
historical synchronized lineage and is superseded as the current
proposal by Draft 0.5.

This is not an exhaustive inventory of all Project attachments and does
not assert live Lab/runtime state. Matching hashes establish byte
identity only for the copies actually checked by the respective
reporting party; they do not imply approval, acceptance, independent
review or authority. At the R6.5 snapshot, Register Draft 0.14 and
Master R6.5 were local candidates only. This statement is historical and
is superseded by the R6.6 pointer-sync candidate described below.

### 7.3 D10 Draft 0.5 synchronization provenance and historical document state

The owner reports that D10 Draft 0.5 was added as a new file (without
replacement) to Claude Project and Lab `/tmp/Project/`; the colleague
had already confirmed the ChatGPT Project copy. All three are reported
to match the original working file:

-   SHA-256:
    `89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c`.
-   Size: 47,017 bytes; 331 lines; final newline.
-   Claude Project: new file, `replaced:false`.
-   Lab `/tmp/Project/`: hash/size/line-ending check reported
    successful.
-   ChatGPT Project: colleague-confirmed hash match.

The owner reports that D10 Draft 0.1 and Draft 0.3 remain unchanged;
Register Draft 0.11 and Master R6.1 remain unchanged. Draft 0.4 was not
uploaded and remains only in the chat review history. On Lab, the two
transformations from Draft 0.3 through Draft 0.4 to Draft 0.5 were
reproduced in a temporary directory; both intermediate and final hashes
matched before the final file was copied, and the temporary directory
was removed. The first Project write attempt from `/tmp` was rejected;
the successful retry from the working directory wrote the same
file/hash. No pending operation was reported.

These are owner/colleague-reported synchronization checks, not a fresh
direct inspection of the Claude Project or Lab by ChatGPT. The exact
conversation-side Draft 0.5 file was separately hash-checked in this
session. Matching hashes establish byte identity for the copies
reported/checked; they do not imply approval, policy acceptance, G0
closure or runtime evidence.

### Historical record --- Per-Class Draft 0.5 provenance (R6.5 snapshot; superseded)

`PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_05.md`
was the supplementary working proposal at that historical snapshot; it is superseded by later Per-Class drafts.
It is WORKING TECHNICAL DESIGN PROPOSAL --- NOT APPROVED.

-   SHA-256:
    `cb3a57df6fd0a8ad0adabcacf400cd7f42e242c13eeee2bfe7a44e88b4aee8a4`;
    47,001 bytes; 503 lines; final newline.
-   Content lineage: Draft 0.4 integrated the E2-D04 Process Enumeration
    and UID Attribution Contract into §4; Draft 0.5 only corrects the
    wording of the confirmation ("user-confirmed for documentary
    integration" instead of "accepted"), advances the title and adds
    §17. §§1--3 and §5--15 are unchanged from Draft 0.4.
-   Confirmation: the E2-D04 §4 text was explicitly confirmed by the
    owner for documentary integration, as reported by the
    owner/colleague; Claude did not inspect the underlying confirmation.
    This is not technical approval of E2-D04, not operational policy and
    not G0 progress. E2-D04 remains OPEN.
-   Review: Draft 0.5 has no independent technical review. Claude's
    check was a structural comparison against Draft 0.3/0.4 and a status
    check, not a sign-off.
-   Claude Project: new file, `replaced:false`; written version equals
    the SHA-256 above (Claude-executed). Lab `/tmp/Project/` and
    `/tmp/v5work/`: both copies hash-verified and byte-identical by
    Claude. ChatGPT Project: not reported and not inspected.
-   Draft 0.4 (SHA-256
    `dd4fbc13e3ca3d54295a5046a734bae0c11630c1168d8b6a7af6c5cf7760e92d`;
    46,021 bytes; 497 lines) is preserved unchanged on Lab only and was
    not uploaded to Claude Project. Draft 0.3 (`42337818a2caba3c…`) is
    preserved as historical lineage.

These are owner/colleague/Claude-reported checks of byte identity only;
they imply no approval, policy acceptance, G0 closure or runtime
evidence.

### Historical record --- Per-Class Draft 0.11 review and provenance (R7.0 snapshot; superseded)

`PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_11.md`
was the supplementary working proposal at that historical snapshot; it is superseded by Draft 0.12.
It remains WORKING TECHNICAL DESIGN PROPOSAL --- NOT APPROVED.

-   SHA-256:
    `feb4124be9b5b14e4b4fd761b850dcabd3ea0a3c3d72c73878fcaa8050baeeca`;
    76,194 bytes; 620 lines; final newline. The hash and byte/line
    counts were recalculated from the exact materialized Draft 0.11 file
    in the current working container.
-   Draft 0.10 resolved the four previous Draft 0.9 findings F-01...F-04
    and received Gemini's `PASS WITH FINDINGS` verdict. Draft 0.11
    addresses ADV-02 with a narrow §4.5 evidence-wording correction and
    a §4.6.1 boundary note for the Process semantic-gate matrix and
    co-occurring non-clean conditions. No precedence or overall mapping
    is introduced.
-   ADV-01 is explicitly left OPEN for E2-D05 subtype-specific
    ownership/attribution criteria; the Process-only
    `SEMANTICS_UNRESOLVED` state is not extended to other classes.
    Before any E2-D05 subtype can be `COMPLETE_NO_FINDING`, its subtype
    contract must address target-relation/attribution criteria and
    no-false-CLEAN requirements.
-   Gemini's targeted follow-up review returned `PASS` on the four
    requested questions. Gemini had already reviewed Draft 0.10; this is
    a targeted follow-up, not a fully blind independent sign-off, full
    technical approval or human acceptance.
-   UID namespace/mapping, process-versus-thread/task unit and
    credential semantics, formal reviewer/technical acceptance
    authority, evidence persistence and overall aggregation/precedence
    remain OPEN. No mapping, enumeration method, result precedence,
    aggregation, policy or authority is selected.
-   Drafts 0.1--0.10 are preserved as historical lineage. No
    Lab/DB/runtime, code, tests, Project upload, commit or push was
    performed in preparing Draft 0.11 or this pointer-sync candidate
    set.

*Numbering note (R10.12): this revision has no §7.3.1 or §7.3.2; the historical Per-Class Draft 0.5 and Draft 0.11 provenance records above are unnumbered archive subsections. Historical references to §7.3.2 point to a section that no longer exists. No section was renumbered.*

### 7.3.3 Historical documentary pointer synchronization --- R7.1

The owner previously reported that the R7.0 predecessor candidate set
(Per-Class Draft 0.11, Register Draft 0.19, Human Decision Sheet Draft
0.4 and Master R7.0) had been uploaded to the Lab Project staging folder
`/tmp/Project/`. This is an owner-reported fact only: ChatGPT has not
independently inspected the Lab filesystem or verified filenames, hashes
or byte identity there. That report does not establish that the newly
prepared R7.1 candidate files are uploaded. The new Draft 0.12 /
Register 0.20 / Sheet 0.5 / Master R7.1 files are local candidates;
their upload remains the owner's responsibility. No acceptance,
installation, technical approval, G0 closure or execution authority is
implied.

The R7.1 local candidate set at that snapshot was Per-Class Draft 0.12,
Register Draft 0.20, Human Decision Sheet Draft 0.5 and Master R7.1. The
set resolved the prior documentary findings as follows: DOC-01,
Per-Class header pointers and completed review next-step synchronized;
DOC-02, Sheet header register pointer updated only; DOC-03, Master
upload statement updated with explicit owner-report provenance. The
Sheet Draft 0.5 was derived from the full text export of Draft 0.4;
raw-byte verification of the Draft 0.4 source was unavailable and is
disclosed in the Sheet change log.

No technical content, criteria, human decision, OPEN status, authority
or execution permission is changed. All E2-D01...D12 and HD-E2-01...08
remain OPEN; G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED.

### 7.3.4 E2-D04 UID namespace/task credential analysis and adversarial review --- R7.2

The owner reports that Analysis Draft 0.1 was uploaded to Lab
`/tmp/Project/`. ChatGPT has not independently verified that Lab copy or
its hash. The full local Draft 0.1 was reviewed against Linux
documentation and kernel source. The ChatGPT adversarial review verdict
is `PASS WITH MATERIAL FINDINGS`: F-01 MODERATE identified that
`/proc/<pid>/status` UID values are rendered in the user namespace
associated with the opened seq-file credentials
(`seq->file->f_cred->user_ns`), not automatically in the observed task's
user namespace; F-02 MODERATE identified ambiguous "process group"
terminology where thread-group/TGID was intended, distinct from PGID;
F-03 MINOR clarified thread-group user-namespace consistency while
preserving per-task UID credentials.

Analysis Draft 0.2 was prepared as a bounded documentary correction: it
adds the status-file opener coordinate frame and overflow UID ambiguity;
uses thread-group/TGID rather than PGID as the grouping key; and records
the user namespace at thread-group level. Draft 0.2 remains TECHNICAL
ANALYSIS --- WORKING DOCUMENT --- NOT APPROVED. The adversarial review
is ChatGPT-authored, not independent external technical acceptance. The
owner-reported upload applies only to Draft 0.1; no upload is claimed
for Draft 0.2 or the review note.

The task-level credential evidence direction remains a technical
recommendation, not an accepted owner decision. Authoritative target UID
namespace, common comparison namespace, credential evidence unit, task
coverage, PID/TID identity/race semantics, visibility baseline and
reviewer/technical acceptance authority remain OPEN. Per-Class Draft
0.12 has not been changed by this analysis. E2-D04, E2-D03, E2-D11,
HD-E2-07, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. No
Lab/DB/runtime inventory, implementation, tests, permissions, production
action, commit or push was performed.

### 7.3.5 E2-D04 target UID authority-coordinate proposal --- R7.3

The current source documents establish a persistent UID-pool direction
and distinguish the UID-pool journal (OS UID resource allocation/state
authority) from the Access Ledger (scientific access/exclusivity
authority). The canonical E2 specification requires checking the lease
target UID against RUID/EUID/SUID but does not identify the user
namespace in which that target UID is authoritative. The source set
therefore does not prove the namespace coordinate.

A bounded documentary proposal was created:
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_TARGET_UID_AUTHORITY_COORDINATE_DECISION_PROPOSAL_DRAFT_01.md`.
It recommends the initial user namespace of the kernel instance that
owns the persistent UID pool as the target UID authority coordinate.
This is an architectural inference from the UID pool's role as an
OS-resource allocator, not a source-explicit fact or accepted owner
decision. The proposal conditions acceptance on confirming the
allocator→pool record→lease identity lineage and that the UID is
persisted unchanged in that coordinate. It rejects the observer's
current namespace and the observed task's namespace as authorities;
those are observation contexts, not target identity authorities.

The proposal also preserves the Analysis Draft 0.2 requirement that
`/proc/<pid>/status` UID values be interpreted in the open-time
status-file credential namespace and mapped into the common comparison
coordinate before equality comparison. Missing, partial, unreadable,
inconsistent, overflow-ambiguous or otherwise unproven mapping remains
unresolved/non-assessable and cannot support a negative match or CLEAN.

This proposal does not change Per-Class Draft 0.12 or Analysis Draft
0.2, does not resolve the common comparison namespace implementation or
task-level credential unit, and does not change E2-D04/E2-D03/E2-D11,
HD-E2-07, G0-VAL-E2, G0 or D6.6b status. No Lab/DB/runtime inventory,
implementation, tests, permissions, production action, commit or push
was performed. No Lab upload or independent Lab verification is claimed
for this new proposal or the R7.3 continuity candidates.

### 7.4 Phase-document retrieval

The phase-specific source documents referenced in §4 are available in
the conversation/local archive as identified in this snapshot; they are
not all active Project attachments. For a specific task, retrieve the
exact canonical source, current supplementary proposal, relevant human
decision sheet, current register and necessary review/evidence record.
Do not ask the owner to restore all archived files. Do not rely on a
filename alone: verify the exact version, status and source content
before use.

**Historical pointer snapshot at Master R7.6 (superseded; do not follow):**
At that snapshot, the supplementary per-class proposal was Per-Class Draft
0.12 (for the pending E2-D10 task, D10 Draft 0.5), and the then-current
local pointer-aligned candidate set was Per-Class Draft 0.12 + Register
Draft 0.25 + Human Decision Sheet Draft 0.10 + Master R7.6. Sheet Draft
0.10 pointed to Register Draft 0.25 and changed no HD-E2 decision field.
Analysis Draft 0.4, the source-trace adjudication note, and Target UID
Authority Coordinate Decision Proposal Draft 0.2 were supporting working
documents at that historical snapshot. The owner-reported Lab upload and
Claude Task Draft 0.1 execution statements are historical provenance only;
ChatGPT did not independently verify Lab presence, bytes, hashes or
repository state. Prior Register Draft 0.24, Sheet Draft 0.9 and Master
R7.5 remain preserved unchanged.

### 7.5 Versioning and replacement

-   Maintain one active canonical filename per document role.
-   For a correction, prepare and review a revised local file first;
    replace the active Project copy only after the owner accepts the
    replacement.
-   Preserve the prior version in the local archive before replacing the
    Project attachment.
-   Keep a concise change log inside each revised artifact.
-   Update this Master at session closeout. Update a phase register only
    when a proposal review or human decision changes its recorded state.
-   Never mark an item closed merely because a draft exists or a
    consistency review found no contradiction.

## 8. Historical snapshot provenance and limitations (R7.1/R7.3; superseded)

**Historical provenance note:** this section records the R7.1/R7.3
snapshot only. Its uses of "current" and its R7.x candidate pointers are
historical and superseded by the current authority pointers in §§3 and
4.2.1. Do not follow its R7.x pointer/status statements.

This historical snapshot preserves the R7.1 baseline provenance (full Files text
exports of Register Draft 0.18 and Master R6.9, exact materialized
Per-Class Draft 0.11, Gemini targeted follow-up review, and documentary
review recorded in the historical D10 review subsection) and adds the current E2-D04 review sources recorded in
§7.3.4: exact local Analysis Draft 0.1 and Draft 0.2, ChatGPT
Adversarial Review Draft 0.1, Linux man-pages/kernel source review, and
the new local Register Draft 0.22, Sheet Draft 0.7 and Master R7.3
candidates, plus the target UID authority-coordinate proposal. The
Per-Class Draft 0.11 SHA-256/size/line count were recalculated from its
materialized bytes. The source Register 0.18 and Master R6.9 were
available through full text export but their raw-byte materialization
was unavailable; therefore this update does not claim byte-for-byte
verification of those baselines. Per-Class Draft 0.12 is the current
local source for this candidate set; Drafts 0.1--0.11 remain historical
lineage. Register Draft 0.21, Master R7.2, Sheet Draft 0.6, Per-Class
Draft 0.12, E2-D04 Analysis Draft 0.2 and Adversarial Review Draft 0.1
are the current local documentary candidates. The owner reports upload
of E2-D04 Analysis Draft 0.1; this is not independently verified. That
report does not establish upload of Analysis Draft 0.2, the adversarial
review, or the R7.2 pointer-sync documents. ChatGPT has not
independently verified Lab copies. Prior Register Draft 0.18 and Master
R6.9 are preserved unchanged. No claim is made that any candidate has
been uploaded to Claude Project or ChatGPT Project. No candidate is
accepted.

The snapshot is document-derived only. File presence in the conversation
or local archive does not imply active Project attachment, approval, or
runtime verification.

It is not a live Lab snapshot. No current state of `192.168.0.63`,
Production `192.168.0.213`, PostgreSQL `pishadow_v2`, systemd,
repository, or runtime is asserted here.

No code, DB, service, permission, mount, ledger or production change was
made in preparing this continuity record.

------------------------------------------------------------------------

> **Historical archive boundary:** the closeout entries from the earlier
> R3 snapshot through R10.12 (§37) are append-only historical snapshots. Their
> headings are descriptive archive labels, not current section-number
> authorities. Statements such as
> "Current status", "Current pointers" and "Next task" inside them describe
> only the named historical snapshot and must not be followed as present
> instructions. The sole current navigation/status source is §§3 and 4.2.1
> above. Historical decisions and evidence are preserved for lineage.

## Historical closeout --- earlier R3 snapshot (superseded)

**Completed in this documentation session:** - confirmed the five-file
Continuity Pack content and identified its current-state/authority-index
duplication; - inspected G0 Closure Assessment A2 and the current
D6.6b.e / E2 design material; - inspected D09 Completion & Budget
Proposal Draft 0.4 locally; - reviewed the active Project attachment
list and identified two simultaneously attached Master versions; -
identified the stale continuity entry point in `01` and the generic
Current State references in `02`; - clarified that archived phase
documents are retrieved one exact source set at a time and are not
required to remain attached to the Project; - removed the unsupported
numeric 25-file cap from the working continuity policy; no user-approved
capacity limit was present in the inspected source set.

**Completed in this documentation update:** - received independent
documentary review `E2-D09-INDEPENDENT-REVIEW-01` of D09 Draft 0.5
against the four specified sources; - verified the five exact source
files and expected SHA-256 values from the conversation-side copies; -
confirmed F-01 as a material semantic contradiction with the canonical
E2 Spec and Per-Class Contract; - created D09 Draft 0.6 with the minimal
F-01 correction only; - created Register Draft 0.9 recording the review
disposition and corrected proposal reference while preserving all OPEN
statuses; - initially classified the reviewer's read-only Lab `/tmp`
listing as out of scope; the owner subsequently clarified that `/tmp` is
the designated document-transfer staging directory, so access to the
exact owner-provided review files is within the intended workflow.

**Completed in the R5 documentation update (historical):** - reviewed
the exact canonical E2 Design Spec Draft 0.1, Per-Class Contract Draft
0.3, Decision/Disposition Matrix Draft 0.1, Human Decision Sheet Draft
0.3, Register Draft 0.10, E2/BL/D6E Alignment Note Draft 0.1, G0-3
source, D6E Trigger / Authority Matrix Draft 0.3 and relevant historical
transcript passages; - confirmed that the sources do not establish a
universal numeric attribution threshold or accepted legitimate/system
allowlist; - prepared E2-D10 Attribution Proposal Draft 0.1 with
separate target-relation and object-role axes, subtype-specific evidence
requirements, positive-evidence requirement for exclusion, and explicit
separation from D6E/R16 vocabularies; - preserved E2-D10 and HD-E2-03 as
OPEN and avoided any D6E mapping, pool escalation rule or downstream
authority assignment; - prepared Master R5 as a continuity-update
candidate, correcting the stale R4 §7.2 attachment note and recording
the exact `_DRAFT_010.md` register filename.

**Not completed:** - owner acceptance of D10 Draft 0.1 or Master R5; -
independent review of D10 Draft 0.1; - any human decisions or G0
approval; - any Lab/DB/runtime inventory or execution by ChatGPT; - any
implementation, test, permissions, production action, commit or push.

**Completed in the R6 alignment update (historical):** - corrected the
active sub-thread pointer to E2-D10 and synchronized the then-current
Register pointer to Draft 0.11 / D10 Draft 0.1; - preserved the
owner-reported R4/R5/R6 candidate distinctions at that time; - preserved
all OPEN statuses and D6.6b NOT APPROVED.

**Completed in the R6.2 pointer-sync candidate (retained historical
record):** - verified the conversation-side baseline hashes for Register
Draft 0.11 and Master R6.1 and the exact D10 Draft 0.3 hash; - updated
current Register/Master navigation references from D10 Draft 0.1 to
Draft 0.3; - recorded the four Draft 0.3 documentary corrections and the
fact that colleague review is not independent sign-off; - recorded the
three-location D10 Draft 0.3 synchronization with provenance
distinctions; - preserved Register Draft 0.11 and Master R6.1 unchanged
as prior baseline files; - explicitly surfaced the still-stale Human
Decision Sheet Draft 0.3 pointer to Register Draft 0.10 without silently
modifying that separate document.

**Next single task at the R6.5 snapshot:** owner review of Register
Draft 0.14 and Master R6.5 as one candidate set. No Lab/DB/runtime work
or Claude execution was authorized by that snapshot.

**Completed in the R6.6 pointer-sync candidate:** - inspected the exact
local source copies of Register Draft 0.14, Master R6.5 and D10 Draft
0.5; - checked the attached D10 Draft 0.5 SHA-256 against
`89cfd37e94b705cc6a157ec170ff7fdec5d476609525dd3695ae3e4e5602046c`; -
created Register Draft 0.15 and Master R6.6 as new local files,
preserving Draft 0.14 and Master R6.5 unchanged; - aligned active D10
references to Draft 0.5 and the paired Register/Master references to
Draft 0.15 + R6.6; - recorded both documentary PASS reviews and the
owner-reported three-location synchronization without changing any
approval or OPEN status.

**Next single task at the R6.6 snapshot:** human consideration of D10
Draft 0.5 under HD-E2-03. A plain-language decision brief should precede
any policy/risk decision. No Lab/DB/runtime work, Claude execution,
Project/Lab upload of Register 0.15 or Master R6.6, code change, test,
commit or push was authorized by that candidate.

**Completed in the R6.7 pointer-sync candidate:** - read the exact local
copies of Register Draft 0.15 and Master R6.6 and located all active
Per-Class Draft 0.3 pointers; - created Register Draft 0.16 and Master
R6.7 as new local files, preserving Draft 0.15 and Master R6.6
unchanged; - pointed the current Per-Class references to Draft 0.5 with
the four required facts: E2-D04 §4 is user-confirmed for documentary
integration; this is not technical approval; E2-D04 remains OPEN; Draft
0.5 has no independent technical review; - recorded Per-Class Draft 0.5
provenance (historical subsection reference) without changing any approval or OPEN status; -
corrected the snapshot date to 2026-12-12 and aligned the active
thread/next task (§3.1, §3.5, §7.4, §9; §3.5 and §9: section no longer exists) to E2-D04 / Per-Class Draft 0.5
per the owner's decision of 2026-12-12; E2-D10 is preserved as OPEN and
pending.

**Next single task:** E2-D04 / Per-Class Draft 0.5, selected by the
owner on 2026-12-12 as the active task (work-sequence choice only: not
technical approval, does not close E2-D04, G0 or G0-VAL-E2, does not
change D6.6b; any review step requires separate explicit authorization).
E2-D10 human consideration under HD-E2-03 remains OPEN and pending, not
active. No Lab/DB/runtime work, Claude execution, Project/Lab upload of
Register 0.16 or Master R6.7, code change, test, commit or push is
authorized by this candidate.

**Revision R3 change log (historical):** records independent D09 Draft
0.5 review verdict `FAIL — MATERIAL FINDINGS`, F-01 correction in Draft
0.6 and the then-current Register Draft 0.9. Its initial
characterization of the read-only `/tmp` file listing as out of scope is
superseded by the owner's clarification recorded in R4.

**Revision R4 change log (historical):** synchronizes current pointers
to D09 Draft 0.7, Human Decision Sheet Draft 0.3 and Register Draft
0.10; preserves historical source references to the actual D09 Draft 0.5
review set; clarifies that read-only access to exact owner-provided
files in the designated Lab `/tmp` staging directory is part of the
document handoff workflow, not general Lab diagnostic access. No
semantic design, human decision, OPEN status, G0 closure, execution
permission or production authority changes.

**Revision R5 change log (historical candidate):** corrects the stale R4
§7.2 attachment snapshot using the owner's report that the four R4
package documents are installed and that D09 Draft 0.6 remains attached
alongside Draft 0.7; records the exact `_DRAFT_010.md` register
filename; records that Register 0.9 and Master R3 were not installed;
adds D10 Draft 0.1 as the current document-only proposal and updates the
next action to owner review. No G0 decision, E2-D10/HD-E2-03 status,
design approval, execution permission, Lab state, or production
authority changes.

**Do not ask the owner to repeat known technical context. Do not start a
second workstream.**

**Revision R6 change log (candidate):** corrects the stale active-thread
pointer from E2-D09 to E2-D10; relabels §3.4 as D09 review history;
synchronizes current Register references to Draft 0.11; records the
already-prepared D10 Draft 0.1 and owner-review next step; and clarifies
that R4 remains the installed Master in the Claude Project per the
owner's report while R5/D10 remain staged in `/tmp/Project/`. R6 and
Register Draft 0.11 are candidates pending owner review, acceptance and
two-sided synchronization. No technical design, human decision, OPEN
status, G0 closure, execution permission, Lab state, or production
authority changes.

**Revision R6.1 change log (historical candidate):** corrects the stale
self-reference in §7.1 from R5 to R6.1. No other content, document
pointer, technical design, human decision, OPEN status, G0 closure,
execution permission, Lab state, or production authority changes.

**Revision R6.2 change log (historical candidate):** synchronizes
current navigation and register references to D10 Draft 0.3; records its
four incorporated documentary corrections and three-location hash
verification; identifies Register Draft 0.12 as a candidate and Register
Draft 0.11/Master R6.1 as unchanged baselines; and flags the still-stale
Human Decision Sheet Draft 0.3 pointer to Register Draft 0.10. R6.2 is
retained unchanged as the prior pointer-sync candidate. No D10 approval,
independent review, human decision, OPEN-status transition, G0 closure,
execution permission, Lab/runtime change or production authority is
created.

**Revision R6.3 change log (historical candidate):** corrects provenance
attribution in §7.2 and §8: Claude-reported checks are attributed to
Claude; the ChatGPT Project check is attributed to the colleague and
explicitly marked as not independently inspected by Claude; the separate
prior ChatGPT-side materialization/hash check is retained as a distinct
verification channel; and the unchanged-baseline statement is attributed
to Claude's execution report under owner authorization. No technical
content, document pointer, status, human decision, approval, execution
permission, Lab/runtime state or production authority changes.

**Revision R6.4 change log (candidate):** aligns the paired Register
pointer to Draft 0.13 and identifies this Master as R6.4; retains
Register Draft 0.12 and Master R6.3 as prior local candidates. No
technical content, human decision, OPEN status, approval, execution
permission, Lab/runtime state or production authority changes.

**Revision R6.5 change log (candidate):** corrects §4.2 register
navigation by identifying Register Draft 0.12 as a prior candidate,
adding Register Draft 0.13 as a prior candidate, and adding Register
Draft 0.14 as the current proposed pointer-aligned register; updates
paired next-action references to Register Draft 0.14 + Master R6.5. No
technical content, criterion, human decision, OPEN status, approval,
execution permission, Lab/runtime state or production authority changes.

**Revision R6.6 change log (pointer-sync candidate):** advances the
paired navigation set to Register Draft 0.15 + Master R6.6; identifies
D10 Draft 0.5 as the current synchronized supplementary proposal;
records the two documentary PASS reviews and the reported three-location
hash synchronization; retains Draft 0.1/0.3 and Register 0.11/Master
R6.1 as historical preserved files, with Draft 0.4 not uploaded. No
E2-D10/HD-E2-03/G0/G0-VAL-E2/D6.6b status, technical criterion, policy,
human decision, execution permission, Lab/DB/runtime state or production
authority changes.

**Revision R6.7 change log (pointer-sync candidate):** advances the
paired navigation set to Register Draft 0.16 + Master R6.7; identifies
Per-Class Contract Draft 0.5 as the current supplementary proposal for
E2-D04...D06/D08 (E2-D04 §4 user-confirmed for documentary integration
only; not technically approved; E2-D04 OPEN; no independent technical
review); extends the Per-Class lineage in §4.4; adds a historical D10 provenance subsection;
retains Register 0.15/Master R6.6 as prior candidates; corrects the
snapshot date to 2026-12-12; records the owner's decision (2026-12-12)
that E2-D04 / Per-Class Draft 0.5 is the active sub-thread and next
task, with E2-D10 OPEN and pending. No
E2-D04/E2-D10/HD-E2-03/G0/G0-VAL-E2/D6.6b status, technical criterion,
policy, human decision, execution permission, Lab/DB/runtime state or
production authority changes.

**Revision R6.8 change log (local pointer-sync candidate):** advances
the active E2-D04 supplementary proposal from Per-Class Draft 0.5 to
Draft 0.9; records the Draft 0.9 completeness/attribution-certainty gate
and the still-OPEN UID namespace/mapping and process/thread credential
semantics; advances the paired register from Draft 0.16 to Draft 0.17
and the Human Decision Sheet from Draft 0.3 to Draft 0.4; records the
ChatGPT documentary source-alignment PASS as distinct from technical
approval and human acceptance; adds Draft 0.9 hash/size/line provenance.
Register Draft 0.16, Master R6.7, Sheet Draft 0.3, and Per-Class Draft
0.8 remain preserved unchanged. E2-D01...D12, HD-E2-01...08,
cross-cutting OPEN items, G0-VAL-E2 and G0 remain OPEN; D6.6b remains
NOT APPROVED. No technical criterion beyond the Draft 0.9 proposal,
policy, human decision, execution permission, Lab/DB/runtime state,
production authority, upload, commit or push is changed or asserted.

**Revision R6.9 change log (local pointer-sync candidate):** advances
the paired register pointer from Draft 0.17 to Draft 0.18; updates §4.2
so Register Draft 0.18 is current and Draft 0.17 is prior; corrects §4.4
Per-Class lineage so Draft 0.9, not Draft 0.5, is the current
supplementary proposal and records Drafts 0.1--0.8 as historical;
updates the active next-step and snapshot pointers to Register Draft
0.18 + Master R6.9 + unchanged Human Decision Sheet Draft 0.4 +
Per-Class Draft 0.9. F-09 is corrected without altering technical
content or statuses. All E2-D01...D12, HD-E2-01...08, cross-cutting OPEN
items, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. No
technical criteria, policy, human decision, execution permission,
Lab/DB/runtime state, production authority, upload, commit or push is
changed or asserted.

**Completed in this R7.0 / Register Draft 0.19 pointer-sync candidate
update:** - inspected the full Files text exports of Register Draft 0.18
and Master R6.9, and the exact materialized Per-Class Draft 0.11 file; -
recalculated Per-Class Draft 0.11 SHA-256, byte size and line count
(hash verified locally); - integrated Gemini's targeted Draft 0.11 PASS
with its limited scope and prior-exposure caveat; recorded ADV-02 as
resolved and ADV-01 as OPEN for E2-D05; - created Register Draft 0.19
and Master R7.0 as new local candidate files; Register Draft 0.18 and
Master R6.9 remain unchanged; - synchronized active Per-Class pointers
in the G0-VAL-E2 row, E2-D04 row, Register §5, Master §§3.1, 3.5, 4.2,
4.4, 7.3.2, 7.4 and 8 (§3.5 and §7.3.2: section no longer exists); - preserved Human Decision Sheet Draft 0.4
unchanged, including its documented header pointer to Register Draft
0.17; - preserved all OPEN / NOT APPROVED statuses and all authority
boundaries.

**Next single task at R7.0:** owner documentary review of the
four-document candidate set; this task was subsequently completed as a
source-alignment review with documentary findings DOC-01...DOC-03. No
Lab/DB/runtime inventory, implementation, tests, permission changes,
production action, commit or push was authorized by that candidate set.

**Revision R7.0 change log (local pointer-sync candidate):** advances
the active E2-D04 supplementary proposal from Per-Class Draft 0.9
through Drafts 0.10 and 0.11; records Gemini's Draft 0.10
`PASS WITH FINDINGS` and Draft 0.11 targeted follow-up `PASS` with their
review limitations; records ADV-02 as resolved and ADV-01 as OPEN for
E2-D05; advances the paired register from Draft 0.18 to Draft 0.19;
preserves Human Decision Sheet Draft 0.4 unchanged and notes its header
pointer to Register Draft 0.17; adds Draft 0.11 hash/size/line
provenance. Register Draft 0.18 and Master R6.9 remain preserved
unchanged. All E2-D01...D12, HD-E2-01...08, cross-cutting OPEN items,
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. No technical
criteria are accepted, no human decision or authority changes, and no
Lab/DB/runtime state, production action, upload, commit or push is
asserted.

**Completed in the R7.1 documentary synchronization:** - completed owner
documentary review of Per-Class Draft 0.11 + Register Draft 0.19 + Sheet
Draft 0.4 + Master R7.0; disposition `PASS WITH DOCUMENTARY FINDINGS`
(DOC-01...DOC-03); - created Per-Class Draft 0.12 with
pointer/next-step-only corrections; retained technical semantics and
historical change log; - created Human Decision Sheet Draft 0.5 with
header pointer-only update to Register Draft 0.20; retained all decision
fields OPEN; disclosed text-export-derived provenance limitation; -
created Register Draft 0.20 and paired it with Master R7.1; retained all
OPEN / NOT APPROVED statuses; - recorded the owner's earlier report that
the predecessor R7.0 candidate set was uploaded to Lab `/tmp/Project/`;
explicitly did not extend that report to the new R7.1 revisions; -
recalculated SHA-256, byte size and line count for all four new local
files and ran structural assertions; prior versions remain unchanged.

**Next single task:** owner documentary review of Per-Class Draft 0.12 +
Register Draft 0.20 + Human Decision Sheet Draft 0.5 + Master R7.1 as
one candidate set. No technical approval, human decision, G0 closure,
Lab/DB/runtime inventory, Claude execution, implementation, tests,
permission changes, production action, commit or push is authorized by
this candidate set.

**Revision R7.1 change log (local documentary synchronization
candidate):** resolves DOC-01...DOC-03 from the R7.0 four-document
review through pointer/provenance-only updates; records the
owner-reported Lab `/tmp/Project/` upload without claiming independent
verification; pairs Per-Class Draft 0.12, Register Draft 0.20 and Human
Decision Sheet Draft 0.5 with this Master. The Sheet source limitation
is disclosed. All E2-D01...D12, HD-E2-01...08, cross-cutting OPEN items,
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. No technical
criteria are accepted, no human decision or authority changes, and no
Lab/DB/runtime state, production action, commit or push is asserted.

**Completed in the R7.2 E2-D04 technical review update:** - reviewed the
full local E2-D04 UID Namespace and Task-Credential Semantics Analysis
Draft 0.1 against canonical E2 requirements and Linux man-pages/kernel
source; - recorded ChatGPT adversarial verdict
`PASS WITH MATERIAL FINDINGS` (F-01 MODERATE, F-02 MODERATE, F-03
MINOR), explicitly not an independent external sign-off; - created
Analysis Draft 0.2 with bounded corrections for proc-status open-time
UID rendering context/overflow ambiguity, thread-group/TGID versus PGID
terminology, and thread-group user-namespace consistency; - created
Adversarial Review Draft 0.1 and recalculated SHA-256/size/line counts
for both new local documents; - created Register Draft 0.21, Human
Decision Sheet Draft 0.6 (pointer-only), and this Master R7.2 as local
continuity candidates; - recorded the owner's report that Analysis Draft
0.1 was uploaded to Lab `/tmp/Project/`, without claiming independent
verification or upload of Draft 0.2/review/R7.2 documents.

**Next single task:** owner review of Analysis Draft 0.2 + Adversarial
Review Draft 0.1. Decide only the owner-level semantic choices
identified there; do not mark dependencies resolved or update Per-Class
Draft 0.12 until the relevant owner decisions and technical acceptance
path are explicit. All E2-D01...D12, HD-E2-01...08, three cross-cutting
E2 items, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED. No
Lab/DB/runtime inventory, Claude execution, implementation, tests,
permission changes, production action, commit or push is authorized.

**Revision R7.2 change log (local documentary continuity candidate):**
advances the paired navigation set from Register Draft 0.20 / Sheet
Draft 0.5 / Master R7.1 to Register Draft 0.21 / Sheet Draft 0.6 /
Master R7.2; records the owner-reported upload of E2-D04 Analysis Draft
0.1 and the ChatGPT adversarial review findings; identifies Analysis
Draft 0.2 as the corrected local working analysis; preserves all OPEN /
NOT APPROVED statuses and authority boundaries. No technical decision,
human decision, Lab state, execution permission, production authority,
commit or push is changed or asserted.

**Completed in the R7.3 E2-D04 target-UID authority-coordinate
documentary update:** - reviewed the canonical E2 specification and the
existing UID-pool / Access Ledger source distinction; - confirmed that
the available source documents do not explicitly name the user namespace
in which lease `target_uid` is authoritative; - created
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_TARGET_UID_AUTHORITY_COORDINATE_DECISION_PROPOSAL_DRAFT_01.md`
with a bounded recommendation: initial user namespace of the kernel
instance owning the persistent UID pool, conditional on confirmation of
allocator→pool→lease lineage; - preserved the distinction between source
fact, architectural inference, recommendation and owner acceptance; -
created Register Draft 0.22, Human Decision Sheet Draft 0.7
(pointer-only), and Master R7.3 as local continuity candidates.

**Next single task:** owner review of the target UID
authority-coordinate proposal and confirmation of the existing
allocator/lease identity contract. If the source lineage cannot
establish the coordinate, the owner must explicitly decide it or
separately authorize a read-only source inspection. Do not update
Per-Class Draft 0.12 until the authority coordinate and technical
acceptance path are explicit. All E2-D04/E2-D03/E2-D11, HD-E2-01...08,
three cross-cutting E2 items, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED. No Lab/DB/runtime inventory, Claude execution,
implementation, tests, permission changes, production action, commit or
push is authorized.

**Revision R7.3 change log (local documentary continuity candidate):**
adds the target UID authority-coordinate proposal, updates paired
pointers to Register Draft 0.22 and Sheet Draft 0.7, and records the
recommended initial-user-namespace coordinate as a conditional inference
only. It does not claim Lab upload or verification, does not alter
Per-Class Draft 0.12, and preserves all OPEN / NOT APPROVED statuses and
authority boundaries.

**Completed in the R7.4 E2-D04 owner-decision and comparison-coordinate
update:** - recorded the owner's explicit 2026-12-13 acceptance of the
initial user namespace of the Linux kernel instance owning the
persistent UID pool as authoritative coordinate for lease `target_uid`,
conditional on proof of allocator→pool record→lease lineage; - inspected
the available local source documents and confirmed they distinguish UID
pool journal as OS-resource allocation authority from Access Ledger as
scientific access/exclusivity authority, but do not establish the
allocator's namespace coordinate or prove unchanged UID propagation to
the lease; - created Target UID Authority Coordinate Decision Proposal
Draft 0.2, recording the conditional owner decision without claiming
source-lineage verification; - created UID Namespace and Task-Credential
Semantics Analysis Draft 0.3, using the accepted authority coordinate as
the common comparison coordinate and preserving proc-status open-time
rendering namespace, overflow ambiguity, TGID/TID distinctions, and OPEN
task-credential semantics; - created Register Draft 0.23 and Sheet Draft
0.8 (pointer-only); paired this Master R7.4 with them; - preserved
Per-Class Draft 0.12 unchanged; all E2-D04/E2-D03/E2-D11, HD-E2-01...08,
cross-cutting OPEN items, G0-VAL-E2 and G0 remain OPEN; D6.6b remains
NOT APPROVED.

**Next single task at R7.4:** continue documentary source-contract
review of allocator→UID-pool record→lease identity lineage using only
available authoritative documents. The known source gap is exact:
allocator namespace coordinate and whether the pool UID is preserved
unchanged into the lease are not documented in the reviewed materials.
If this cannot be established from documents, stop and present the
precise gap; no Lab/source/runtime inspection is authorized without
separate explicit owner authorization. Do not update Per-Class Draft
0.12 until lineage, mapping evidence criteria, task credential
semantics, and technical acceptance path are explicit. No Claude task,
Lab/DB/runtime inventory, implementation, tests, permissions,
production, commit or push is authorized.

**Revision R7.4 change log (local documentary decision candidate):**
records the owner-accepted conditional target UID authority coordinate,
adds Analysis Draft 0.3 and Proposal Draft 0.2, updates Register to
Draft 0.23 and Sheet to Draft 0.8, and preserves the exact unresolved
allocator→pool→lease source-lineage gap. Does not claim Lab upload or
independent Lab verification. Per-Class Draft 0.12 remains unchanged;
all phase and technical approval statuses remain OPEN / NOT APPROVED. No
execution permission or production authority is created.

**Completed in the R7.5 E2-D04 bounded source-inspection authorization
update:** - owner explicitly authorized one bounded Claude read-only
source inspection after the owner confirmed that the project files are
uploaded to the Lab project folder; this is owner-reported availability,
not independent Lab verification; - created
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_SOURCE_INSPECTION_TASK_DRAFT_01.md`
with exact source path, evidence requirements, required lineage
questions, verdict vocabulary, and strict prohibitions; SHA-256
`aea01d59c9cb32000cabd751f3d96ff306f0af9fa7ba7b4b97e605b020b24e6b`
(10,283 bytes; 154 lines); - locally verified supporting source hashes:
Analysis Draft 0.3
`9a70878d0cefa4e8f726845bcb0adbe12331fb657f90172272cd6bc535542336`
(33,158 bytes; 351 lines); Target UID Authority Proposal Draft 0.2
`9ad932834526887668f3e1c1517a02e624e88031075b738ab8a3f231247383d2`
(9,657 bytes; 123 lines); - updated Register Draft 0.24 and Human
Decision Sheet Draft 0.9 (pointer-only), preserving all human decision
fields and all OPEN / NOT APPROVED statuses; - paired this Master R7.5
with Register Draft 0.24, Sheet Draft 0.9 and unchanged Per-Class Draft
0.12; - no Claude source inspection has been executed yet; no source
findings, DB/runtime/host facts, code/test execution, writes,
permissions, production action, commit or push are claimed.

**Next single task at R7.5:** execute only the owner-authorized
read-only source inspection in Task Draft 0.1. After Claude returns,
review the evidence against the owner-accepted UID authority coordinate
and determine whether allocator→pool→lease lineage is proven. If a link
requires runtime/DB evidence, stop and request separate authorization.
Do not modify Per-Class Draft 0.12 or change any OPEN status before
evidence review and the remaining semantic/technical acceptance
dependencies are resolved.

**Revision R7.5 change log (local continuity candidate):** records the
owner's bounded read-only source-inspection authorization, adds Task
Draft 0.1, updates Register to Draft 0.24 and Sheet to Draft 0.9, and
preserves all phase/technical statuses and authority boundaries.
Owner-reported Lab project-folder availability is not independently
verified. No execution beyond the authorized source-only inspection is
permitted.

## Historical closeout --- R7.6 session closeout --- E2-D04 source-trace adjudication

**Completed:** - reviewed the owner-provided Claude report for the
authorized read-only V3 source inspection; - adjudicated
`LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE`; - distinguished the
experiment launch lease (`unit`/`invocation_id`) from a UID lease; -
corrected Analysis Draft 0.3 to Draft 0.4 so it no longer assumes a
current V3 UID pool/UID-bearing lease; - created the source-trace
adjudication note, Register Draft 0.25, and pointer-only Human Decision
Sheet Draft 0.10; paired them with this Master R7.6.

**Not done / not claimed:** no independent Lab source verification by
ChatGPT; no V2 search; no DB/runtime/host inventory; no `/proc` or
service inspection; no tests, code/config changes, permissions,
production, commit or push. The source-trace report's hashes and line
ranges have not been independently recomputed or verified by ChatGPT.

**Current status:** E2-D04/E2-D03/E2-D11, E2-D01...D12, HD-E2-01...08,
three E2 cross-cutting items, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED. Per-Class Draft 0.12 is unchanged.

**Next single task:** owner decision/clarification on the future V3
target-UID producer: a future V3-owned persistent pool/launcher path or
another explicitly named allocator. Static pool versus `DynamicUser`
remains OPEN. Do not search V2 unless the owner explicitly requests
legacy archaeology; do not treat V2 findings as V3 implementation
evidence.

## Historical closeout --- R7.7 session closeout --- V3-owned UID producer boundary

**Completed:** - recorded the owner's explicit confirmation (2026-12-13)
that future UID identity/provisioning and trusted launcher capability
must be V3-owned, not sourced from V2 or an unnamed external
allocator; - reconciled this confirmation with the prior project-history
owner-accepted direction of one stable `v3-research` UID plus trusted
system-level launcher, where the system unit/cgroup is the experiment
invocation identity; - created
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_04.md`
as a working contract proposal, distinguishing OS principal UID,
experiment identity, invocation identity, Access Ledger authorization
and E2 observation; - created Register Draft 0.26 and pointer-only Human
Decision Sheet Draft 0.11; paired this Master R7.7 with them; -
preserved the conditional initial-user-namespace decision for the
persistent-pool mode without claiming that a V3 pool exists or choosing
static pool versus `DynamicUser`.

**Adjudicated open design question:** whether E2 lease `target_uid` is
the same identity as the broker-facing `v3-research` UID or a separate
lease-owned OS principal, and how both are bound to the same
invocation/unit. The proposal recommends keeping the broker-facing
principal and E2 lease target as distinct logical roles until their
relationship is explicitly established; it does not assert that they
must be different numeric UIDs. This recommendation is not an owner
decision.

**Not done / not claimed:** no independent Lab verification by ChatGPT;
no new Claude source inspection; no V2 search; no DB/runtime/host
inventory; no `/proc` or service inspection; no code/config changes,
tests, permissions, production, commit or push. The user reports that
the R7.6 files are uploaded to Lab; this is owner-reported only and does
not establish independent verification of those files or the new R7.7
candidate set.

**Current status:** E2-D01...D12, E2-D04/E2-D03/E2-D11, HD-E2-01...08,
three E2 cross-cutting items, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED. Per-Class Draft 0.12 remains unchanged.

**Next single task:** perform a focused design adjudication of whether
the broker-facing `v3-research` UID is also the E2 lease target UID or a
separate lease-owned principal, and how the launcher/unit contract binds
both to one invocation. Do not change Per-Class Draft 0.12 until that
distinction, provisioning mode, authority coordinate and
invocation-binding evidence are explicit.

**Revision R7.7 change log (local documentary continuity candidate):**
records the owner-confirmed V3 ownership boundary, adds the UID
Producer/Invocation-Binding Contract Draft 0.1, Register Draft 0.26 and
Sheet Draft 0.11, and explicitly surfaces the unresolved relationship
between broker-facing `v3-research` UID and E2 lease target UID. It does
not select static pool/`DynamicUser`, change human decision fields,
alter E2/phase OPEN statuses, approve technical semantics or grant
execution permission.

## Historical closeout --- R7.8 session closeout --- UID-role and pre-execution adversarial review

**Completed:** - reviewed the canonical E2 G0 design,
Producer/Invocation-Binding Contract Draft 0.1, UID
namespace/task-credential analysis, source-trace adjudication, Register
Draft 0.26 and Human Decision Sheet Draft 0.11; - identified the
whole-visible-`/proc` collision if a persistent/shared broker-facing
`v3-research` UID is also treated as E2 target while unrelated tasks use
it; cgroup-only filtering would contradict the current E2 scope; -
identified the self-match hazard if E2 runs after the first task under
target UID starts; - created
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_ROLE_AND_PRE_EXECUTION_ADVERSARIAL_DESIGN_REVIEW_DRAFT_01.md`
with verdict
`PASS WITH MATERIAL DESIGN FINDINGS — CONTRACT REVISION REQUIRED`; -
created Producer/Invocation-Binding Contract Draft 0.2, separating
planned invocation/unit identity before E2 from actual unit/cgroup and
task-credential attestation after launch; - created Register Draft 0.27
and pointer-only Human Decision Sheet Draft 0.12; - preserved Per-Class
Draft 0.12 unchanged and all human/phase approval states.

**Design recommendation:** keep the broker/control identity and E2 lease
target as distinct logical roles under the current whole-visible-`/proc`
contract. A separate lease-owned execution UID is the more coherent
candidate, but it is not owner-decided. Static pool versus `DynamicUser`
remains OPEN; `DynamicUser` must prove target UID availability before
the first task starts.

**Still OPEN:** exact role of the `v3-research` process; broker
peer-identity acceptance; same-numeric-UID exclusive-lifecycle
alternative; target UID provisioning mode; non-pool namespace
coordinate; exact Access Ledger state/order; downstream launch-gate
owner; planned-versus-actual unit/cgroup evidence; E2 observation timing
acceptance; mapping/task credential technical acceptance. E2-D01...D12,
HD-E2-01...08, cross-cutting items, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED.

**Not done / not claimed:** no independent Lab verification; no
DB/runtime/host inventory; no `/proc` or service inspection; no Claude
task execution; no code/config changes or tests; no permissions,
production, commit or push. User-reported Lab upload is not independent
verification. No files in the new R7.8 candidate set are claimed
uploaded to Lab.

**Next single task:** resolve the process-role contract for
`v3-research` and the broker's accepted peer identity against the
proposed separate lease-owned execution UID, without selecting static
pool/`DynamicUser` prematurely. Do not update Per-Class Draft 0.12 until
that role contract, pre-execution timing, UID authority/mapping and
technical acceptance path are explicit.

**Revision R7.8 change log (local documentary continuity candidate):**
adds the UID-role/pre-execution adversarial review, Producer Contract
Draft 0.2, Register Draft 0.27 and Sheet Draft 0.12; preserves all OPEN
/ NOT APPROVED states, Per-Class Draft 0.12, and authority/execution
boundaries.

## Historical closeout --- R7.9 session closeout --- process-role reconciliation

**Completed:** - revisited the full available project-history record for
the owner-accepted broker-client/research identity model and later D6.6b
UID-pool/VERIFY-AT-LEASE direction; - corrected terminology:
`v3-research` is the research/experiment-side broker client principal,
not the broker daemon identity; the historical broker daemon runs under
`pishadow-data`; - identified the unresolved conflict between the
earlier experiment system unit `User=v3-research` decision and the later
per-invocation UID-pool lease direction; - created
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_RESEARCH_AND_UID_POOL_PROCESS_ROLE_ADJUDICATION_DRAFT_01.md`; -
recommended that the actual experiment worker run under the
per-invocation lease-owned UID, with `v3-research` retained only as
launcher/control if a concrete role is required; this explicitly needs
owner decision because it narrows/supersedes the earlier worker
decision; - updated Register Draft 0.28 and Human Decision Sheet Draft
0.13; added HD-E2-09 as OPEN, with no decision populated.

**Not done / not claimed:** no independent Lab verification; no new
Claude source inspection; no DB/runtime/host inventory; no `/proc` or
service inspection; no code/config changes or tests; no permissions,
production, commit or push. The user reports that the R7.8 candidate
files are uploaded to Lab; this is owner-reported only. The new R7.9
candidate files are local and are not claimed uploaded or verified on
Lab.

**Current status:** E2-D01...D12, E2-D03/E2-D04/E2-D11, HD-E2-01...09,
three E2 cross-cutting items, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED. Per-Class Draft 0.12 remains unchanged.

**Next single task:** obtain the owner's decision on HD-E2-09: should
the actual experiment worker run under the per-invocation lease-owned
UID, with `v3-research` retained only if a separately justified
launcher/control role is required, thereby narrowing/superseding the
earlier `User=v3-research` worker decision? Do not update Per-Class
Draft 0.12, select static pool/`DynamicUser`, introduce a broker proxy,
or change the launcher contract until this decision is explicit.

**Revision R7.9 change log (local continuity candidate):** adds the
process-role adjudication, Register Draft 0.28 and Human Decision Sheet
Draft 0.13; preserves all OPEN / NOT APPROVED states, the Per-Class
Draft 0.12 baseline and all authority/execution boundaries.

## Historical closeout --- R8.0 session closeout --- owner-accepted process roles and broker identity

**Completed:** - Recorded the owner's explicit acceptance of HD-E2-09:
per-invocation V3 UID-pool lease is the experiment worker identity; the
earlier `User=v3-research` worker model is narrowed/superseded;
`v3-research` is optional control/launcher only if concretely needed. -
Re-read the exact project-history passages for the broker identity
model, D6.5 PIDFD resolution, D6.6 invocation principal and D6.6b
UID-pool direction. - Corrected the broker chain from the earlier
shorthand `SO_PEERCRED → PID → cgroup` to the later recorded contract:
per-message `SCM_PIDFD` → systemd unit/InvocationID → cgroup cross-check
→ PIDFD revalidation; unsafe `SO_PEERCRED → pidfd_open(pid)` fallback is
rejected. - Preserved `(unit, InvocationID)` as broker authorization
principal and UID as OS isolation identity. Worker is direct broker
client; no proxy. - Created Broker Peer Identity/Invocation-Binding
Adjudication Draft 0.1 and Producer/Broker Invocation-Binding Contract
Draft 0.3. The adjudication artifact is not present in the historical R10.9 document set reviewed at that time
and is not relied on as current evidence; updated Register Draft 0.29 and Human Decision Sheet Draft
0.14. - Explicitly preserved D6.6 FD recipient isolation as a material
unresolved blocker; a per-invocation UID pool alone does not prove
recipient isolation.

**Not done / not claimed:** no independent Lab verification; no
DB/runtime/host inventory; no `/proc`/service/kernel check; no code or
tests; no permissions, service, production, commit or push. The user
reports that the R7.9 files are uploaded to Lab; this is owner-reported
only. The new R8.0 document set is local and is not claimed uploaded or
verified on Lab.

**Current status:** HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN.
E2-D04/E2-D03/E2-D11, E2-D01...D12, three E2 cross-cutting items,
G0-VAL-E2 and G0 remain OPEN. D6.6b remains NOT APPROVED. Per-Class
Draft 0.12 remains unchanged / NOT APPROVED.

**Next single task:** finish the broker/launcher invocation-binding
contract review, including the pre-launch reservation to actual systemd
InvocationID join, Access Ledger order, direct worker broker request
path, PIDFD/cgroup evidence and FD recipient-isolation dependency.

**Revision R8.0 change log (local documentary continuity candidate):**
records accepted HD-E2-09, updates the broker identity chain to the
later D6.5/D6.6 project-history design, creates the broker
invocation-binding review and contract, and preserves all unrelated OPEN
/ NOT APPROVED states and execution boundaries.

## Historical closeout --- R8.1 systemd pre-start gate candidate (superseded)

**Completed:** reviewed official systemd 259.6/258.8 documentation and
project history. `ExecStartPre` executes before `ExecStart`; systemd
assigns `$INVOCATION_ID` at activation; `GetUnitByPIDFD` is documented
since systemd 253; `!` changes only user/group credential handling,
while `+` bypasses broader restrictions. Created systemd pre-start gate
adversarial review Draft 0.1, Register Draft 0.30 and Human Decision
Sheet Draft 0.15.

**Historical candidate finding --- superseded and NOT ADOPTED:** the
`ExecStartPre=!` mechanism and the statement that the helper belongs to
the same principal as the leased-UID worker were not accepted. The current
normative helper boundary is Contract Draft 2.4 §§4.3 and 6: the helper
must not be a second OS writer principal and must not run under the leased
target UID. No systemd helper mechanism is selected. The historical
candidate is retained only for decision lineage.

**External source basis:** systemd 259.6 `systemd.service`, systemd
258.8 `systemd.exec`, systemd 258 `org.freedesktop.systemd1`. Public
docs are not Lab runtime evidence. Earlier project-history report of
systemd 259.5 is not independently verified as current.

**Not done / not claimed:** no Lab/DB/runtime/host inspection, no
code/tests, no permissions, service, production, commit or push. User
confirmation applies to prior R7.9 upload only; R8.0/R8.1 and new
review/register/sheet candidates are local and not claimed uploaded.

**Current status:** HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN. E2-D01...D12
and cross-cutting items remain OPEN; G0-VAL-E2/G0 OPEN; D6.6b NOT
APPROVED; Per-Class Draft 0.12 unchanged / NOT APPROVED.

**Next single task:** review the actual V3 Access Ledger writer/launcher
handoff for a pre-start actual InvocationID binding, then prepare a
bounded read-only Lab verification task requiring owner authorization.

## Historical closeout --- R8.2 session closeout --- Access Ledger integration boundary

**Completed:** re-read project-history evidence for Phase 1B. The
existing library has `ledger_v3.py` pure logic (including
`_prep_launch`, `find_launch`, `resolve_claim`) and `ledger_store.py`
append-only I/O (`flock`, `fsync`, snapshot/recovery). The historical
audit explicitly states there was no production caller for
`find_launch()`/`resolve_claim()` and no active launcher/runtime
identity enforcement in the inspected state. The bounded V3 source trace
also reports no current production launcher or UID-bearing lease in its
searched scope.

**Adjudication:** no production Access Ledger launch-writer path is
proven to exist. The minimal candidate is one V3-owned trusted pre-start
writer composing existing `ledger_v3` and `ledger_store` components
after E2 passes and after systemd has assigned actual InvocationID. Do
not duplicate `_prep_launch`, create a second Ledger/journal, or claim
production integration exists. Exact current APIs/callers, writer
exclusivity, append ordering, permissions and failure recovery require
source-level verification.

**Documents:** Systemd Pre-Start Gate Adversarial Review Draft 0.2; V3
UID Producer/Broker Invocation-Binding Contract Draft 0.4; Register
Draft 0.31; Human Decision Sheet Draft 0.16. All are local documentary
candidates.

**Not done / not claimed:** no Lab source re-inspection by ChatGPT, no
DB/runtime/host inventory, no code/tests, no permissions, service,
production, commit or push. User confirmation applies to the earlier
R7.9 upload only; R8.0--R8.2 and new candidates are not claimed uploaded
or verified on Lab.

**Current status:** HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN. E2-D01...D12
and cross-cutting items remain OPEN; G0-VAL-E2/G0 OPEN; D6.6b NOT
APPROVED; Per-Class Draft 0.12 unchanged / NOT APPROVED.

**Next single task:** source-level review of exact current
`ledger_v3.py` / `ledger_store.py` signatures and actual callers, with
no writes or runtime.

## Historical closeout --- R8.3 session closeout --- bounded Claude source handoff

**Completed:** created
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_LEDGER_WRITER_AND_PRESTART_BINDING_INSPECTION_TASK_DRAFT_01.md`.
The handoff requests exact source-level evidence for `ledger_v3.py`,
`ledger_store.py`, `_prep_launch`, all production/test callers, the
writer boundary, field lineage, launcher/systemd source artefacts and
the `ExecStartPre=!` binding candidate. It explicitly prohibits tests,
app execution, DB, `/proc`, `systemctl`, runtime/service/permission
changes, writes, protected protocols/results, archives, commit and push.

**Not executed:** Claude has not run the handoff in this turn. No Lab
source re-inspection is claimed. User confirmation applies to the
earlier R7.9 upload only; R8.0--R8.3 and new candidates are not claimed
uploaded or verified on Lab.

**Current status:** HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN. E2-D01...D12
and cross-cutting items OPEN; G0-VAL-E2/G0 OPEN; D6.6b NOT APPROVED;
Per-Class Draft 0.12 unchanged / NOT APPROVED.

**Next single task:** execute the bounded source-only Claude handoff
only after it is made available in Lab; then adjudicate the exact source
evidence. No runtime work is included.

## Historical closeout --- R8.4 session closeout --- Access Ledger source-report adjudication

**Evidence received:** owner-provided Claude source-only report dated
2026-12-13T10:13Z, SHA-256
`446cf55e643c0667102ec9ded1d40506d083ee688eb38b4fdb7c78881ad36084`. The
report identifies `/home/lab/pishadow_v3`, branch `main`; HEAD was not
reread; working tree reported as one modified tracked file and 19
untracked paths. `data_contract/ledger_v3.py` and `ledger_store.py` are
reported untracked and not committed.

**Adjudication:** `PARTIAL LIBRARY CAPABILITY ONLY`. The pure transition
layer and append-only store are reusable library components. No
production writer/caller, broker consumer, E2 module, UID allocator/pool
journal/target UID producer, PIDFD helper, `GetUnitByPIDFD` client or
`InvocationID` source was found in the searched V3 scope. Launch `unit`
and `invocation_id` remain caller-supplied strings in the inspected
path; launch record schema has no target UID, UID lease reference or E2
result reference. Cooperative `flock` serialization is not an
OS-enforced trusted-writer boundary.

**Material risks:** (1) no attested actual systemd invocation binding;
(2) no cross-reference lineage between UID pool lease, E2 result and
Access Ledger launch authorization; (3) no demonstrated trusted file
owner/directory/writer policy; (4) no production compensation caller for
a successful Ledger append followed by unit/ExecStart failure; (5) no
broker/E2 implementation in searched source. The report identifies a
Phase 1A versus D6.5/D6.6 documentation/source alignment gap for peer
identity.

**Next single task:** documentary integration contract for one trusted
V3-owned pre-start writer reusing existing Ledger components, with no
new Ledger/journal, proxy or implementation. It must define the trusted
writer boundary, actual InvocationID acquisition, UID/E2 reference
lineage, append ordering and abort/recovery. Separate owner
authorization is required before Lab runtime verification.

**Not done / not claimed:** ChatGPT did not independently access Lab; no
host, DB, `/proc`, systemd runtime or service inventory; no tests or
application execution; no code/document changes on Lab; no permissions,
production, commit or push. The source report's scope exclusions and
pattern-search limitations remain in force.

**Current status:** HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN. E2-D01...D12
and cross-cutting items OPEN; G0-VAL-E2/G0 OPEN; D6.6b NOT APPROVED;
Per-Class Draft 0.12 unchanged / NOT APPROVED.

## Historical closeout --- R8.5 session closeout --- Access Ledger launch-writer integration contract

**Owner authorization:** the user accepted the documentary plan for one
trusted V3-owned pre-start writer reusing the existing Ledger library.
This authorizes this contract drafting only; it does not authorize code,
tests, DB/runtime, permission changes, production, commit or push.

**Created:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_01.md`.
It preserves separate authority for UID-pool lifecycle, Access Ledger
scientific authorization, systemd invocation identity and E2
observation. It proposes a shared `launch_attempt_ref`, conditionally
mapped to existing `launch_id` only after semantic confirmation, and
does not expand the Access Ledger schema or create a second
Ledger/journal.

**Critical newly surfaced gate:** the owner-provided Claude report says
`_prep_launch` creates a `RUNNING` launch state with a lease. The
proposed Access Ledger append occurs in `ExecStartPre`, before worker
`ExecStart`. It is not established that `RUNNING` means
authorization/lease active rather than worker actually started.
Therefore pre-start append is NOT APPROVED until the exact transition
semantics and all downstream consumers are source-adjudicated. Do not
silently reinterpret `RUNNING` or add a new `PREPARED` state.

**Recovery gap:** after successful append but failed `ExecStart`, an
authorized `close(outcome=aborted)`/compensation caller is required. The
source report found no production caller. Its owner, trigger and
crash-recovery semantics remain OPEN.

**Historical pointers at the cited revision (superseded):** Register Draft 0.34; Human Decision Sheet Draft
0.19; Master Continuity R8.5; Integration Contract Draft 0.1. Per-Class
Draft 0.12 remains unchanged.

**Next single task:** bounded read-only source adjudication of
`_prep_launch` / `RUNNING` semantics, downstream consumers,
`close(outcome=aborted)`, resume and recovery callers. No tests,
runtime, DB, writes or implementation.

**Not done / not claimed:** ChatGPT has not independently accessed Lab.
No host, DB, `/proc`, systemd runtime or service inventory; no
tests/application execution; no code or Lab document changes; no
permissions, production, commit or push. User confirmation of prior
uploads is owner-reported only; this new R8.5 candidate set has not been
independently verified on Lab.

**Status:** HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN; E2-D04 OPEN;
G0-VAL-E2/G0 OPEN; D6.6b NOT APPROVED; Per-Class Draft 0.12 unchanged /
NOT APPROVED.

## Historical closeout --- R8.6 session closeout --- RUNNING semantics source handoff (historical)

**Created:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_RUNNING_SEMANTICS_AND_ABORT_RESUME_INSPECTION_TASK_DRAFT_01.md`.
This is a bounded static source/docs/tests inspection task; it is
prepared but NOT EXECUTED.

**Purpose:** determine whether `_prep_launch`'s `RUNNING` state
represents an active authorization/lease or asserts that the worker has
already started; enumerate all downstream consumers and exact
production/test/measurement callers; establish `close(outcome=aborted)`,
resume, lease-expiry and uncertain-write recovery semantics.

**Decision gate:** one of `PRE-START SEMANTICS COMPATIBLE`,
`PRE-START SEMANTICS INCOMPATIBLE`, or `SEMANTICS UNRESOLVED`. Until the
source evidence supports compatibility, Access Ledger append inside
`ExecStartPre` is NOT APPROVED. No reinterpretation of `RUNNING`, new
`PREPARED` state or schema expansion is authorized.

**Historical pointers at the cited revision (superseded):** Register Draft 0.35; Human Decision Sheet Draft
0.20; Master Continuity R8.6; Integration Contract Draft 0.1; Claude
RUNNING-semantics handoff Draft 0.1.

**Not done / not claimed:** handoff not yet executed; ChatGPT has not
independently accessed Lab. No tests, application execution, DB,
`/proc`, systemd/runtime, writes, permissions, code changes, production,
commit or push. User confirmation of earlier file uploads remains
owner-reported; this new R8.6 set is local and not independently
verified on Lab.

**Status:** HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN; E2-D04 OPEN;
G0-VAL-E2/G0 OPEN; D6.6b NOT APPROVED; Per-Class Draft 0.12 unchanged /
NOT APPROVED.

## Historical closeout --- R8.7 session closeout --- RUNNING semantics adjudication (historical)

**Owner-provided source report:** Claude read-only report dated
2026-12-13T10:29Z, supplied as `Pasted markdown(20261213-103137).md`.
The reported scope was static source/docs/tests inspection in
`/home/lab/pishadow_v3`; no DB, host, `/proc`, systemd runtime or
application execution.

**Adjudication created:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_RUNNING_SEMANTICS_AND_ABORT_RESUME_SOURCE_ADJUDICATION_DRAFT_01.md`.
Verdict: **`SEMANTICS UNRESOLVED`**. Code consumers treat `RUNNING` as
recorded authorization/lease; documentation does not define the domain
meaning. No production abort/recovery caller was found in the searched
scope. This is owner-provided evidence, not independent ChatGPT Lab
verification.

**Updated documents:** - Integration Contract Draft 0.2. - Register
Draft 0.36. - Human Decision Sheet Draft 0.21. - This Master Continuity
R8.7.

**Next single task:** owner decision review of the meaning of `RUNNING`
(including lease clock beginning at append) and the single trusted
abort/recovery authority/trigger. The permanent Ledger `unit` uniqueness
versus systemd unit reuse is an additional technical contract blocker to
resolve before implementation.

**Not done / not claimed:** no implementation, tests, DB/runtime,
`/proc`, systemd runtime, host inventory, permissions, production
action, commit or push. No Lab upload or independent Lab verification is
claimed for these locally generated documents.

**Status:** HD-E2-09 ACCEPTED; HD-E2-01...08 OPEN; the two new E2-D04
owner decisions OPEN; E2-D04 OPEN; G0-VAL-E2/G0 OPEN; D6.6b NOT
APPROVED; Per-Class Draft 0.12 unchanged / NOT APPROVED.

## Historical closeout --- R8.8 session closeout --- owner decisions and residual E2-D04 blockers

**Owner decisions (2026-12-13):**

-   `HD-E2-D04-RUNNING-01` ACCEPTED: `RUNNING` means durable
    authorization/lease recorded, not worker-start proof. The lease
    clock starts at durable append and includes pre-start delay.
-   `HD-E2-D04-ABORT-02` ACCEPTED at the responsibility-boundary level:
    a single trusted V3 launch coordinator owns append →
    activation/start and coordinates failure/uncertain-outcome
    reconciliation. Exact abort trigger, process/host crash recovery,
    idempotency and resume protocol remain OPEN.

**Updated local documents:** Integration Contract Draft 0.3; Human
Decision Sheet Draft 0.22; Decision & Criteria Register Draft 0.37; this
Master Continuity R8.8. Local structural checks and SHA-256 manifest
were created.

**Owner upload confirmation:** owner reports the updated document set
has been uploaded to Lab. This is owner-reported only. ChatGPT has not
independently verified Lab paths, contents or hashes.

**Next single task:** resolve Ledger permanent/global `unit` uniqueness
versus systemd unit-name reuse/restart semantics by bounded
source/design review. After that, specify exact coordinator triggers and
crash/recovery protocol. No implementation until these and other
technical gates are closed.

**Not done / not authorized:** no code, tests, DB/runtime, `/proc`,
systemd runtime, host inventory, permissions, production action, commit
or push. Pre-start Ledger append remains NOT APPROVED.

**Status:** HD-E2-09 ACCEPTED; HD-E2-D04-RUNNING-01 ACCEPTED;
HD-E2-D04-ABORT-02 ACCEPTED at responsibility-boundary level;
HD-E2-01...08 OPEN; E2-D04 OPEN; G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED;
Per-Class Draft 0.12 unchanged / NOT APPROVED.

## Historical closeout --- R8.9 session closeout --- unit identity source-review handoff

**Owner confirmation (2026-12-13):** owner confirms upload of the R8.8
document set to Lab. Recorded as owner-reported upload only; ChatGPT has
not independently verified Lab paths, contents or hashes.

**Next bounded task:** prepared
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_LEDGER_UNIT_IDENTITY_AND_SYSTEMD_REUSE_INSPECTION_TASK_DRAFT_01.md`
for Claude. It requests read-only inspection of Ledger's
permanent/global `unit` uniqueness and the actual V3 systemd unit
naming/reuse/restart/resume design. Required output includes exact
source line evidence, unit-definition inventory, caller classification,
lifecycle scenario matrix and one of three verdicts: compatible
per-attempt identity proven; stable unit reuse required; or lifecycle
unspecified.

**Scope:** static V3 source/docs inspection only. No tests or
application execution, DB, `/proc`, systemd manager/runtime, host
inventory, permissions, writes, implementation, production, staging,
commit or push. No naming scheme or uniqueness relaxation is authorized.

**Updated local documents:** Integration Contract Draft 0.4; Decision &
Criteria Register Draft 0.38; Human Decision Sheet Draft 0.23; this
Master Continuity R8.9; Claude read-only handoff Draft 0.1.

**Status unchanged:** HD-E2-09 ACCEPTED; HD-E2-D04-RUNNING-01 ACCEPTED;
HD-E2-D04-ABORT-02 ACCEPTED at responsibility-boundary level;
HD-E2-01...08 OPEN; E2-D04 OPEN; G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED;
Per-Class Draft 0.12 unchanged / NOT APPROVED. Unit uniqueness vs
systemd lifecycle OPEN. Pre-start Ledger append NOT APPROVED.

No code, tests, DB/runtime, `/proc`, systemd runtime, host inventory,
permissions, production action, commit or push was performed or
authorized.

## Historical closeout --- R9.0 session closeout --- unit identity source-review adjudication

**Input evidence:** owner-provided Claude source-only report dated
2026-12-13T11:41Z, uploaded as `Pasted markdown(20261213-114214).md`.
Claude's verdict is `UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`.

**Established within reported Ledger source:** permanent/global
uniqueness of `unit`, `launch_id` and `invocation_id` is enforced for
launch and resume; indexes are not removed by close, lapse, expiry or
resume; replay reconstructs the indexes. A new unit identity is
therefore required for each launch/resume record. This is a
Claude-reported source finding, not independent ChatGPT Lab
verification.

**Not established:** no V3 worker unit, launcher, template/transient
definition, production caller, restart policy or retry lifecycle was
found in the searched scope. The report excluded `protocols/results/`
and `review_archives/`; V2 was not inspected. The only discovered
service/timer pair is an unrelated exchange-info collector.

**Adjudication:** no systemd naming/reuse design is selected. Ledger
uniqueness is not relaxed. The source-review gate remains OPEN because
neither per-attempt unit identity nor stable-unit reuse is proven by an
accepted V3 design. Prepared a narrowly scoped, read-only Claude handoff
to inspect only `protocols/results/` and `review_archives/`, classifying
hits by authority and preserving `UNKNOWN` where unsupported.

**Updated local documents:** Integration Contract Draft 0.5; Decision &
Criteria Register Draft 0.39; Human Decision Sheet Draft 0.24; this
Master Continuity R9.0; Claude evidence-gap handoff Draft 0.1.

**Status unchanged:** HD-E2-09 ACCEPTED; HD-E2-D04-RUNNING-01 ACCEPTED;
HD-E2-D04-ABORT-02 ACCEPTED at responsibility-boundary level;
HD-E2-01...08 OPEN; E2-D04 OPEN; G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED;
Per-Class Draft 0.12 unchanged / NOT APPROVED. Unit uniqueness vs
systemd lifecycle OPEN. Detailed abort/crash recovery OPEN. Pre-start
Ledger append NOT APPROVED.

No code, tests, DB/runtime, `/proc`, systemd runtime, host inventory,
permissions, production action, commit or push was performed or
authorized. The owner-reported upload status of R8.9 remains a report
only; this R9.0 set is local and has not been reported uploaded or
independently verified on Lab.

------------------------------------------------------------------------

## Historical closeout --- R9.1 --- E2-D04 unit-lifecycle evidence-gap closure (superseded by R9.2 owner decision)

### New source-only result

Claude's bounded inspection dated 2026-12-13T11:54Z returned:

`NO AUTHORITATIVE UNIT-LIFECYCLE DESIGN FOUND IN SEARCHED AREAS`.

Only `protocols/results/` and `review_archives/` were searched. Text
files in `protocols/results/` were searched; binary/numeric `parquet`,
`npz` and `npy` files were not. The review archives contain historical
Ledger source/test/document copies and review diffs, not an
authoritative worker/systemd lifecycle design. This is not a
repository-wide absence claim and not independent ChatGPT Lab
verification.

### Current technical conclusion

The reported Ledger source rule remains: each launch/resume record needs
a globally new `unit`, `launch_id` and `invocation_id`; indexes persist
through close, lapse and expiry and are rebuilt by replay. No accepted
V3 design specifying worker-unit lifecycle was found in the searched
areas. No stable-unit-reuse requirement was found. No naming mechanism
is selected.

### Owner decision status at R9.1 (superseded)

Human Decision Sheet Draft 0.25 adds `HD-E2-D04-UNIT-IDENTITY-03`:
decide whether each launch/resume attempt gets a distinct worker-unit
identity or a stable unit identity is reused. The technical
recommendation is per-attempt identity because it preserves current
Ledger uniqueness. This decision does not choose static/template/
transient systemd mechanics, prove systemd behavior, or authorize
implementation.

### Updated local documents

-   Integration Contract Draft 0.6
-   Human Decision Sheet Draft 0.25
-   Decision & Criteria Register Draft 0.40
-   Master Continuity R9.1

### Status

HD-E2-09 ACCEPTED; HD-E2-D04-RUNNING-01 ACCEPTED; HD-E2-D04-ABORT-02
ACCEPTED at responsibility-boundary level; HD-E2-01...08 OPEN. New unit
identity decision OPEN. E2-D04/G0/G0-VAL-E2 OPEN. D6.6b NOT APPROVED.
Per-Class Draft 0.12 unchanged / NOT APPROVED. Unit lifecycle mechanism
OPEN; abort/crash-recovery OPEN; pre-start Ledger append NOT APPROVED.

No code, tests, DB/runtime, `/proc`, systemd runtime, host inventory,
permissions, production action, commit or push was performed or
authorized. Prior R8.9 upload is owner-reported only. R9.1 is local and
has not been reported uploaded or independently verified on Lab.

------------------------------------------------------------------------

## Historical closeout --- R9.2 --- owner acceptance of per-attempt worker-unit identity

### Owner decision

On 2026-12-13 the owner explicitly accepted
`HD-E2-D04-UNIT-IDENTITY-03`, Option A:

**Every Access Ledger launch/resume attempt must use a distinct,
globally non-reused worker systemd unit identity.**

This preserves the existing Ledger permanent/global uniqueness rule.
Stable unit-name reuse is not accepted.

### Scope boundary

The owner decision establishes identity cardinality only. It does not
select static, template-instance, transient or another systemd
mechanism. It does not prove runtime behavior, attest actual
unit/InvocationID, resolve restart/retry semantics, or close abort/crash
recovery.

### Updated documents

-   Integration Contract Draft 0.7
-   Human Decision Sheet Draft 0.26
-   Decision & Criteria Register Draft 0.41
-   Master Continuity R9.2
-   Claude read-only systemd mechanism design handoff Draft 0.1
    (prepared; not executed)

### Current status

HD-E2-09 ACCEPTED; HD-E2-D04-RUNNING-01 ACCEPTED; HD-E2-D04-ABORT-02
ACCEPTED at responsibility-boundary level; HD-E2-D04-UNIT-IDENTITY-03
ACCEPTED --- OPTION A. HD-E2-01...08 OPEN. Exact systemd unit-creation
mechanism OPEN. Abort/crash-recovery OPEN. Writer OS authorization OPEN.
Actual PIDFD/systemd binding OPEN. E2 persistence/lineage OPEN.
Degraded-append reconciliation OPEN. Broker implementation and FD
isolation OPEN. E2-D04/G0/G0-VAL-E2 OPEN. D6.6b NOT APPROVED. Per-Class
Draft 0.12 unchanged / NOT APPROVED. Pre-start Ledger append NOT
APPROVED.

R9.1 upload is owner-reported. R9.2 is a new local document set and has
not been reported uploaded or independently verified on Lab. No code,
tests, DB/runtime, `/proc`, systemd runtime, host inventory,
permissions, production action, commit or push was performed or
authorized.

------------------------------------------------------------------------

## Historical closeout --- R9.3 --- systemd activation / InvocationID ordering clarification

### New Claude source-only result

Claude's 2026-12-13T12:09Z report returned
`NO CANDIDATE PROVEN — DESIGN CONTRACT INCOMPLETE`. The current Ledger
regex rejects conventional template-instance unit names containing `@`.
No V3 coordinator, worker unit, PIDFD helper, E2 module, UID-pool
producer or production launch caller was found in the inspected source.
Static and transient mechanisms remain unsupported by an existing V3
design. The report did not inspect the external D6.5/D6.6 documents or
verify the Lab systemd version.

### Official systemd documentation checked

The official manuals state that: - `$INVOCATION_ID` is generated when a
unit transitions from inactive to activating/active and is passed to all
processes in that unit; - `ExecStartPre=` runs before `ExecStart=` and a
required pre-start failure prevents `ExecStart=`; - `GetUnitByPIDFD()`
resolves a PIDFD to the actual unit ID and InvocationID and was added in
systemd 253; - `ExecStartPre=` is not for long-running processes and
forked children are killed before the next service process.

This is general upstream documentation, not proof of Lab's installed
systemd version or runtime behavior.

### Ordering distinction

Systemd unit activation and worker `ExecStart=` are separate events. The
candidate sequence is:

systemd activation → short-lived `ExecStartPre` helper → PIDFD /
`GetUnitByPIDFD` actual identity attestation → cgroup cross-check →
independent E2 → Access Ledger append → worker `ExecStart=`.

This places the Ledger append after systemd has assigned an actual
InvocationID, but before worker execution. The `$INVOCATION_ID`
environment string is not authorization by itself.

The earlier shorthand `append → activation/start` is ambiguous. The
trusted coordinator remains the sole responsibility owner, but the
precise event order is now a new owner decision in Human Decision Sheet
Draft 0.27. Pre-start append remains NOT APPROVED.

### New durable uniqueness gap

Because systemd activation precedes Ledger append in the candidate
order, a crash may occur after the unit name is consumed but before the
Ledger records it. Ledger uniqueness enforced only at append cannot
alone guarantee non-reuse for this pre-append crash window.

The existing proposed `launch_attempt_ref` and future UID-pool lease
record are candidates for a durable pre-activation correlation anchor.
No UID-pool producer or permanent non-reuse guarantee is proven. Do not
create a second registry/journal. This gate remains OPEN.

### Current local document set

-   Integration Contract Draft 0.8
-   Human Decision Sheet Draft 0.27
-   Decision & Criteria Register Draft 0.42
-   Master Continuity R9.3
-   Claude Read-Only Pre-Start Order & Attempt-Identity Durability
    Review Task Draft 0.1

### Current status

HD-E2-09 ACCEPTED; HD-E2-D04-RUNNING-01 ACCEPTED; HD-E2-D04-ABORT-02
ACCEPTED at responsibility-boundary level; HD-E2-D04-UNIT-IDENTITY-03
ACCEPTED. New `HD-E2-D04-ORDER-04` OPEN. Per-attempt identity policy
ACCEPTED; exact systemd mechanism OPEN; event ordering OPEN pending
owner decision; durable pre-activation attempt identity OPEN; Lab
systemd version/API availability OPEN. Abort/crash recovery, writer OS
authorization, E2 persistence/lineage, degraded-append reconciliation,
broker implementation and FD isolation remain OPEN. E2-D04/G0/G0-VAL-E2
OPEN; D6.6b NOT APPROVED. Pre-start Ledger append NOT APPROVED.

No code, tests, DB/runtime, `/proc`, systemd runtime, host inventory,
permissions, production action, commit or push was performed or
authorized. R9.2 upload is owner-reported; R9.3 is local and not
reported uploaded or independently verified on Lab.

------------------------------------------------------------------------

## Historical closeout --- R9.4 --- owner acceptance of E2-D04 event ordering (2026-12-13)

### Owner decision

`HD-E2-D04-ORDER-04` is **ACCEPTED --- OPTION A**. The accepted sequence
is:

1.  systemd activates the unique per-attempt unit (transition to
    `activating`);
2.  short-lived `ExecStartPre=` helper attests actual identity via PIDFD
    → `GetUnitByPIDFD()` unit/InvocationID resolution, with cgroup
    cross-check;
3.  independent E2 read-only gate completes;
4.  trusted writer durably appends the Access Ledger launch record;
5.  systemd proceeds to worker `ExecStart=`.

`$INVOCATION_ID` is corroborating consistency data only, not
authorization by itself. Unit activation is not worker start.

### Scope and non-approval

The owner accepted event ordering only. No unit creation mechanism,
implementation, UID-pool producer/lease behavior, writer permissions,
Lab runtime/API availability, E2 implementation, crash recovery, tests,
G0/G0-VAL-E2, D6.6b, production or execution of pre-start Ledger append
is approved.

### Next blocker

Prove a durable pre-activation attempt identity/name reservation that
cannot be reused after crash-before-Ledger-append. `launch_attempt_ref`
and the UID-pool lease record are candidates only until their real V3
producer, persistence and non-reuse guarantees are source-proven. Do not
create a second registry/journal.

### Current local successor documents

-   Integration Contract Draft 1.0
-   Human Decision Sheet Draft 0.28
-   Decision & Criteria Register Draft 0.43
-   Master Continuity R9.4
-   Claude Read-Only Pre-Start Order & Attempt-Identity Durability
    Review Task Draft 0.2

### Current status

HD-E2-09 ACCEPTED; HD-E2-D04-RUNNING-01 ACCEPTED; HD-E2-D04-ABORT-02
ACCEPTED at responsibility-boundary level; HD-E2-D04-UNIT-IDENTITY-03
ACCEPTED; HD-E2-D04-ORDER-04 ACCEPTED (OPTION A). Event ordering is
resolved. Exact systemd mechanism OPEN; durable pre-activation attempt
identity/name non-reuse OPEN; Lab systemd version/API availability OPEN;
writer OS authorization OPEN; abort/crash recovery OPEN; E2
persistence/lineage OPEN; degraded-append reconciliation OPEN; broker
implementation and FD isolation OPEN. E2-D04/G0/G0-VAL-E2 OPEN; D6.6b
NOT APPROVED; pre-start Ledger append NOT APPROVED.

No code, tests, DB/runtime, `/proc`, systemd manager/runtime, host
inventory, permissions, production action, commit or push was performed
or authorized. R9.4 and its companion documents are local working
artifacts only; no Lab upload or independent Lab verification is
claimed.

## Historical closeout --- R9.5 --- accepted event order and synchronized current authority (2026-12-13)

**Owner decision:** HD-E2-D04-ORDER-04 ACCEPTED --- OPTION A. The exact
accepted event order and strict scope are stated in §3.1 and Human
Decision Sheet Draft 0.30.

**Current companion documents:** - Integration Contract Draft 1.0 -
Human Decision Sheet Draft 0.30 - Decision & Criteria Register Draft
0.45 - Claude Read-Only Pre-Start Order & Attempt-Identity Durability
Review Task Draft 0.2

**Next blocker:** prove a durable pre-activation attempt identity and
unit-name non-reuse anchor that survives crash-before-Ledger-append,
using an existing V3 authority such as `launch_attempt_ref` / UID-pool
lease record only if its actual producer, consumer, persistence and
permanent non-reuse guarantee are evidenced. Do not create a second
registry/journal.

**Execution status:** the Claude task remains a prepared handoff
artifact and has not been executed in this session. No implementation,
tests, DB/runtime, `/proc`, systemd manager/runtime, host inventory,
permissions, production action, commit or push was performed or
authorized. R9.5 and companion documents are local working artifacts
only; no Lab upload or independent Lab verification is claimed.

------------------------------------------------------------------------

## Historical closeout --- R9.6 --- bounded source result and identity-policy scope gate (2026-12-13)

### Claude read-only result

Owner-provided report dated 2026-12-13T13:06Z inspected
`/home/lab/pishadow_v3`, branch `main`, HEAD
`d0f4d1581f08df5c54cec14849de086327051f23`. In the declared search
scope, no producer for `launch_attempt_ref`, UID-pool lease record,
planned unit-name reservation or pre-activation non-reuse authority was
found. Ledger uniqueness is enforced only after append. The report did
not inspect `/tmp/Project`, Phase 1A registry contents or Lab systemd
runtime/version. Negative findings are limited to the reported scope.

For a systemd activation that crashes before Ledger append, there is no
Ledger record. The report states unknown unit/InvocationID lookup fails
closed for broker authorization. This does not give the project a
permanent record of the unappended unit name.

### Adjudication and owner decision required

The earlier accepted identity decision is worded per Ledger
launch/resume attempt. The report exposes an ambiguity: whether that
policy should also cover a systemd activation that never reaches Ledger
append and therefore never reaches worker `ExecStart=`. New decision
`HD-E2-D04-UNIT-SCOPE-05` is OPEN. Option B is recommended: retain
non-reuse for durable Ledger launch/resume attempts; treat a pre-append
failed activation as an unauthorized/aborted preparation, with no worker
start or broker authorization, and do not require permanent project
history for that helper-only activation. This avoids creating a second
identity authority. Explicit owner acceptance is required; it is not
assumed.

### Current companion documents

-   Integration Contract Draft 1.0
-   Human Decision Sheet Draft 0.30
-   Decision & Criteria Register Draft 0.45

### Current status

HD-E2-D04-ORDER-04 ACCEPTED (Option A event order);
HD-E2-D04-UNIT-IDENTITY-03 ACCEPTED; HD-E2-D04-UNIT-SCOPE-05 OPEN; exact
systemd mechanism OPEN; Lab systemd version/API availability OPEN;
writer OS authorization OPEN; abort/crash recovery OPEN; E2
persistence/lineage OPEN; degraded-append reconciliation OPEN; broker
implementation and FD isolation OPEN. E2-D04/G0/G0-VAL-E2 OPEN; D6.6b
NOT APPROVED; pre-start Ledger append NOT APPROVED.

No implementation, tests, DB/runtime, `/proc`, systemd manager/runtime,
host inventory, permissions, production action, commit or push was
performed or authorized. R9.6 and companion documents are local working
artifacts; no Lab upload or independent Lab verification is claimed.

------------------------------------------------------------------------

## Historical closeout --- R9.7 --- owner acceptance of identity scope and Lab systemd capability evidence (2026-12-13)

### Owner decision: HD-E2-D04-UNIT-SCOPE-05 ACCEPTED --- OPTION B

Permanent unit-name non-reuse remains scoped to durable Access Ledger
`launch`/`resume` attempts. A pre-append activation that fails before
durable Ledger append is an aborted preparation, not an authorized
worker launch. It must not reach worker `ExecStart=` and must have no
broker authorization. The project does not require permanent
project-level identity history for such helper-only activations. Reuse
is outside the accepted policy until systemd has released/unloaded the
failed unit. This does not weaken uniqueness for recorded Ledger
launch/resume attempts.

Decision scope only: no systemd unit mechanism, implementation, cleanup
automation, writer credentials, tests, G0/G0-VAL-E2, D6.6b or production
work is approved.

### Owner-reported Lab systemd read-only result

The owner reports executing the three authorized read-only commands as
`lab` on 2026-12-13T13:29Z. Reported results:

-   `systemctl --version`: `systemd 259 (259.5-0ubuntu3.4)`
-   systemd D-Bus Manager `Version`: `259.5-0ubuntu3.4`
-   `GetUnitByPIDFD`: present; input `h`, output `osay` (object path,
    unit ID, InvocationID)
-   `GetUnitByInvocationID`: present; input `ay`, output `o`

The two reported version sources agree. This closes the host-version/API
availability evidence item at the level of owner-reported command
output. ChatGPT did not independently access Lab or execute these
commands. The methods were not invoked; effective caller
authorization/policy, actual PIDFD resolution behavior and end-to-end
attestation remain OPEN. Introspection presence is not proof of
permission or successful call behavior.

### Current status and next blocker

HD-E2-D04-ORDER-04 ACCEPTED (Option A event order);
HD-E2-D04-UNIT-IDENTITY-03 ACCEPTED; HD-E2-D04-UNIT-SCOPE-05 ACCEPTED
(Option B). Lab systemd version and method introspection: OWNER-REPORTED
VERIFIED (`259.5-0ubuntu3.4`; `GetUnitByPIDFD` and
`GetUnitByInvocationID` present). Actual method
invocation/authorization, exact unit mechanism, effective pre-start
credentials and Ledger write authorization, abort/crash/uncertain-append
recovery, E2 persistence/lineage, degraded-append reconciliation, and
broker implementation/FD isolation remain OPEN. E2-D04/G0/G0-VAL-E2
remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains
NOT APPROVED.

The next technical evidence gap is not systemd API availability. It is
the effective authorization and safe invocation path for the pre-start
identity attestation, followed by the still-open failure and recovery
contract. No API invocation, policy inspection, `/proc` read, permission
change, implementation, tests, DB operation, production action, commit
or push is claimed by this update.

**Current companion documents:** Integration Contract Draft 1.3; Human
Decision Sheet Draft 0.32; Decision & Criteria Register Draft 0.48.

R9.7 and companions are local working artifacts. Owner has previously
reported uploading R9.6; this does not establish that R9.7 has been
uploaded or independently verified in Lab.

------------------------------------------------------------------------

## Historical closeout --- R9.8 --- owner confirmation of R9.7 Lab upload and next read-only authorization review (2026-12-13)

### Owner-reported upload confirmation

The owner explicitly confirms that the R9.7 document set was uploaded to
Lab. This is recorded as OWNER-REPORTED UPLOAD CONFIRMATION only.
ChatGPT has not independently inspected the Lab copies, compared their
hashes, or verified their contents on the host.

### Scope accepted for the next review

The owner agrees with the proposed bounded read-only analysis of the
authorization contract for the pre-start identity-attestation path. The
review is limited to: (1) systemd D-Bus authorization/policy relevant to
`GetUnitByPIDFD`; (2) actual, existing systemd unit/service credentials,
capabilities and execution restrictions relevant to a possible
short-lived pre-start helper; and (3) existing V3 Access Ledger writer
authorization, file/directory ownership and permissions, and actual
writer callers.

This authorizes inspection only. It does not authorize invoking
`GetUnitByPIDFD` or `GetUnitByInvocationID`, starting or activating any
unit, changing policy/permissions, editing files, running tests,
changing DB or runtime state, or implementing a helper. If no deployed
helper/coordinator exists, report the relevant properties as NOT PRESENT
/ NOT ESTABLISHED; do not infer effective credentials from a proposed
design.

### Required evidence discipline

For each claimed capability, distinguish: documented systemd behavior;
repository source/configuration; static host configuration; effective
runtime state (only if readable without invoking the API or changing
state); and owner-reported evidence. Trace actual callers and the exact
Ledger append path. Do not equate imported, configured, or declared with
actually called, authorized, or used. Do not infer write authorization
from cooperative `flock`/thread locking. Do not infer D-Bus method
permission from introspection presence.

The review must produce a principal/operation/evidence matrix for: -
calling `GetUnitByPIDFD` with a valid PIDFD; - resolving the systemd
unit and InvocationID; - reading the exact E2 evidence for the same
attempt; - appending the existing Ledger launch/resume record; -
preventing workers and `v3-research` from writing the Ledger; and -
preserving the accepted direct worker-to-broker model.

No principal, permission, service account, capability set, or unit
mechanism is selected by this review. Any missing evidence remains OPEN.

### Current status

HD-E2-D04-ORDER-04 ACCEPTED (Option A); HD-E2-D04-UNIT-IDENTITY-03
ACCEPTED; HD-E2-D04-UNIT-SCOPE-05 ACCEPTED (Option B). Lab systemd
version/API availability remains OWNER-REPORTED VERIFIED
(`259.5-0ubuntu3.4`; `GetUnitByPIDFD` and `GetUnitByInvocationID`
present by introspection). R9.7 upload is OWNER-REPORTED CONFIRMED, not
independently verified. Actual API authorization, actual PIDFD call
behavior, effective helper credentials/capabilities, Ledger writer OS
authorization, E2 evidence access, failure/recovery and broker FD
isolation remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED; pre-start Ledger append remains NOT APPROVED as an
implementation permission.

No implementation, API invocation, tests, DB/runtime mutation,
permission change, production action, commit or push is performed or
authorized by this documentary update.

------------------------------------------------------------------------

## Historical closeout --- R9.9 --- read-only authorization review findings (2026-12-13)

**Evidence:** owner-provided Claude report
`Pasted markdown(20261213-140304).md`; repository
`/home/lab/pishadow_v3`, branch `main`, HEAD
`d0f4d1581f08df5c54cec14849de086327051f23`, checked `2026-12-13T13:48Z`.
Report SHA-256:
`f7cbfe52e1df0c6859724411ce9682534bea0e88b2b457b22cfc1c53f1f6b957`.
ChatGPT did not independently access Lab or execute the checks.

**Verdict:** `PARTIALLY PROVEN`.

### D-Bus

The inspected systemd bus policy contains explicit default-context
`allow` rules for `GetUnitByInvocationID` and `GetUnitByPIDFD`. This is
evidence about the inspected policy file, not complete proof of
effective authorization: `/etc/polkit-1/rules.d` was not readable as
`lab`, other bus configuration and systemd 259.5 internal checks were
not fully inspected, and neither method was invoked. Do not treat method
visibility or this partial policy inspection as a trusted-principal
boundary. PIDFD provenance remains OPEN.

### Pre-start execution context

No deployed V3 coordinator, pre-start helper or worker unit was found in
the inspected scope. The existing `pishadow-v3-exchangeinfo.service` is
a `User=lab` oneshot collector, not the proposed helper. Effective
credentials, capabilities, filesystem view and restrictions for a
proposed helper are `NOT PRESENT / NOT ESTABLISHED`.

### Ledger writer and filesystem boundary

No production `Ledger.append` caller or configured production Ledger
path/file was found in the inspected scope. `Ledger(path)` receives its
path from the caller. No E2 implementation/evidence path was found.
Inspected directories include `/home/lab` (`lab:lab`, `750`) and the V3
repository, `registry`, and `data_contract` (`lab:lab`, `775`).
`getfacl` was unavailable; group membership for group `lab` was not
inventoried. The report identifies `lab` as a member of `sudo` and
`lxd`, making this account effectively privileged for this
access-boundary review. `flock` and thread locks are cooperative, not OS
authorization.

No evidence proves worker or `v3-research` write denial, nor the owner,
mode or ACL of a real Ledger file. No principal, coordinator, Ledger
path, permission set, capability set or new registry is selected.

### Consequence and gates

The V3 source currently demonstrates reusable Ledger library capability,
not a deployed writer or an OS-enforced exclusive writer boundary.
PIDFD-based systemd identity resolution remains a possible mechanism,
but PIDFD provenance and the full authorization chain remain OPEN.

E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED;
pre-start Ledger append remains NOT APPROVED as an implementation
permission. No API invocation, policy/permission change, file edit on
Lab, test, DB/runtime mutation, production action, commit or push was
performed or authorized.

**Historical companion pointers recorded at the R9.9 snapshot (superseded):** Decision & Criteria Register Draft
0.48; Human Decision Sheet Draft 0.32 (file suffix 33); Access Ledger
Launch-Writer Integration Contract Draft 1.3 (file suffix 13).

## Historical closeout --- R10.0 --- owner acceptance of OS-enforced Access Ledger writer boundary (2026-12-13)

**Owner decision:** ACCEPTED. The Access Ledger must have an OS-enforced
authorization boundary under which only the trusted V3 coordinator is
authorized to write, replace, or rename the Ledger. Workers,
`v3-research`, and other untrusted processes must be denied those direct
write/replace/rename operations by the operating system, not merely by
application convention, `flock`, or thread locks. Privileged system
administration remains a separate trusted boundary.

**Decision scope:** this accepts a required security property and
sole-writer responsibility. It does NOT select a service UID,
coordinator unit, Ledger path, owner/group, mode, ACL, capability set,
D-Bus policy, helper mechanism, or implementation. Those remain design
inputs requiring evidence and, where applicable, owner review. It does
not authorize implementation, permission changes, runtime/API
invocation, tests, production action, commit, or push.

**Upload status:** owner confirmed that the current R9.9 companion files
were uploaded to Lab. This is recorded as
`OWNER-REPORTED UPLOAD CONFIRMED`, not independently verified by
ChatGPT. The R10.0 files generated in this session are local artifacts;
their upload is not confirmed.

**Gates unchanged:** HD-E2-01...08 remain OPEN; E2-D04 remains OPEN;
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start
Ledger append remains NOT APPROVED as implementation permission. PIDFD
provenance, effective authorization and the concrete OS writer boundary
remain to be proved by a later bounded design/evidence review.

**Historical pointers at this snapshot (superseded): R10.0 companion pointers** Decision & Criteria Register Draft
0.49; Human Decision Sheet Draft 0.33 (file suffix 34); Access Ledger
Launch-Writer Integration Contract Draft 1.4 (file suffix 14).

------------------------------------------------------------------------

## Historical closeout --- R10.1 --- minimum OS-enforced sole-writer design contract proposal (2026-12-13)

**Owner decision carried forward:** the OS-level Access Ledger writer
boundary is ACCEPTED. Only the trusted V3 coordinator may write, replace
or rename the Ledger; workers, `v3-research` and other untrusted
processes must be denied those operations by the OS. Privileged system
administration is a separate trusted boundary.

**Documentary work completed:** Access Ledger Integration Contract Draft
1.5 defines the minimum security property and operation-level allow/deny
matrix; requires OS-distinguishable coordinator and worker identities;
requires coverage of the Ledger file, all parent directories, ACLs,
groups, mounts/namespaces, capabilities, inherited FDs and alternate
paths; and specifies positive/negative proof plus fail-closed
conditions.

**Important existing evidence:** prior Claude review reported `lab` is a
member of `sudo` and `lxd`; `getfacl` was unavailable; group membership
was not fully inventoried; no deployed V3 coordinator/worker or
configured production Ledger path was found in the inspected scope.
Therefore no actual effective OS writer boundary is proven. `lab` cannot
be assumed to be an ordinary unprivileged coordinator principal without
further design and evidence.

**No design choices silently made:** no service UID/GID, account, Ledger
path, owner/group/mode/ACL, capability set, systemd unit mechanism,
helper placement or sandbox configuration is selected. No parallel
Ledger, journal, registry, proxy or schema change is proposed.

**Next technical step:** bounded source-only feasibility review of the
existing V3 Ledger store's exact append/atomic-commit filesystem
operations and current repository callers/configuration. The task is
limited to repository source and existing checked-in definitions. No
host, DB, systemd API, `/proc`, runtime, permission or filesystem
mutation operation; no tests or implementation.

**Gates unchanged:** HD-E2-01...08 OPEN; E2-D04 OPEN; G0-VAL-E2 and G0
OPEN; D6.6b NOT APPROVED; pre-start Ledger append NOT APPROVED for
implementation. No Lab execution, tests, permission changes, production,
commit or push were performed or authorized.

**Upload status:** owner confirmed the R10.0 companion files were
uploaded to Lab. R10.1 and its companion revisions are new local
artifacts; their upload is not yet confirmed.

**Historical pointers at this snapshot (superseded): R10.1 companion pointers** Decision & Criteria Register Draft
0.50; Human Decision Sheet Draft 0.34 (file suffix 35); Access Ledger
Launch-Writer Integration Contract Draft 1.5 (file suffix 15); Claude
source-only feasibility review task Draft 0.1 (file suffix 01).

## Historical closeout --- R10.2 --- owner acceptance of recovery-writer responsibility and source-feasibility adjudication (2026-12-13)

**Owner decision:** ACCEPTED. `recover_uncertain()` is exclusively the
responsibility of the same trusted Ledger writer identity that performs
normal append/commit. It is not a second permanent writer identity and
not an independent operator process. This decision allocates
responsibility only; it does not authorize implementation, runtime
recovery, permission changes, or production activity.

**Source evidence:** owner-provided Claude report, "Source-only преглед:
OS граница на единствения писач на Ledger-а", checked at
2026-12-13T14:28Z against repository `/home/lab/pishadow_v3`, branch
`main`, HEAD `d0f4d1581f08df5c54cec14849de086327051f23`. Claude verdict:
`PARTIALLY ESTABLISHED`. The inspected scope and exclusions are recorded
in the report; no host authorization or runtime state was inspected.

**Established source facts:** the existing store's append path creates
an intent marker in the Ledger parent directory, fsyncs it,
writes/fsyncs the Ledger, and removes the marker with a directory fsync.
Error handling can rename the marker; quarantine can create a sidecar
and truncate the Ledger. `recover_uncertain()` opens the Ledger
read/write, takes an exclusive flock, and may truncate the Ledger and
rename a marker. No production caller, configured production Ledger
path, or coordinator was found in the inspected repository scope. This
is a bounded-scope result, not a repository/host-wide absence claim.

**Security consequence:** the trusted writer needs mutation authority
over the Ledger parent directory for the existing marker/quarantine
protocol. Directory write is broader than append-only authority over the
Ledger file and can also permit rename/unlink of directory entries,
including the Ledger file, unless a separately proven OS mechanism
constrains it. Sidecar marker creation can affect Ledger availability.
This limitation must remain explicit in the threat model and proof
obligations.

**Recovery allocation:** normal append/commit, quarantine/rollback
paths, and `recover_uncertain()` belong to one trusted writer identity.
Read-only consumers must use the dedicated `load_state()` path; the
`Ledger()` constructor opens `O_RDWR` and is not a read-only API. This
is a source-derived integration constraint, not a claim that the future
runtime already follows it.

**Liveness caveat:** the writer's blocking `flock(LOCK_EX)` can be
delayed by a reader holding `LOCK_SH`. This is a source-level risk, not
a measured runtime stall. No lock redesign is approved or proposed at
this stage.

**Next technical step:** do not perform a generic host permission audit
without a grounded production path. The source review did not identify
one. First establish from an actual future production
caller/configuration the exact Ledger path and coordinator/worker
topology; then prepare a separately bounded, read-only Lab evidence
request for that exact path, including owner/group/mode/ACL/mount and
effective process credentials. No identity/path/permission selection is
made here.

**Gates unchanged:** E2-D04 OPEN; G0-VAL-E2 OPEN; G0 OPEN; D6.6b NOT
APPROVED; pre-start Ledger append NOT APPROVED for implementation. No
tests, runtime/DB/systemd/`/proc` checks, permission changes,
implementation, commit or push were performed or authorized.

**Historical pointers at this snapshot (superseded): R10.2 companion pointers** Decision & Criteria Register Draft
0.51; Human Decision Sheet Draft 0.35 (file suffix 36); Access Ledger
Launch-Writer Integration Contract Draft 1.6 (file suffix 16). The
source-feasibility review task Draft 0.1 is completed as a bounded
source-review request; its report is evidence, not host authorization
proof.

------------------------------------------------------------------------

## Historical closeout --- R10.3 --- bounded Lab production path and coordinator/worker topology result (2026-12-13)

**Evidence source:** owner-provided Claude report, "Production Ledger
path и coordinator/worker топология (само четене)", checked
2026-12-13T14:39Z (UTC) against `/home/lab/pishadow_v3`, branch `main`,
HEAD `d0f4d1581f08df5c54cec14849de086327051f23`. Claude verdict:
`NO PRODUCTION PATH/TOPOLOGY FOUND IN INSPECTED SCOPE`. The report
confirms that the uploaded read-only task SHA-256 matched its manifest.

**Bounded repository result:** the report searched the repository using
the documented patterns and exclusions. No production Ledger path
key/environment configuration, production Ledger caller, coordinator,
worker, or deployed Ledger/recovery entrypoint was found in that
inspected scope. The visible Ledger paths remain test/measurement paths
only. `PISHADOW_REGISTRY_DIR` belongs to the Phase 1A registry
(`hypotheses.jsonl` / `access_log.jsonl`) and is not the V3 Access
Ledger path. `EXCHANGE_INFO_DIR` belongs to the unrelated Exchange Info
collector.

**Bounded systemd result:** the only V3 units found by the specified
filters were `pishadow-v3-exchangeinfo.service` and its timer. The
service is a `Type=oneshot` collector running
`collectors/exchange_info_snapshot.py` as configured `User=lab`; it is
not a Ledger coordinator or worker. The timer is active/waiting. Other
filtered coordinator/ledger/launch/broker/experiment names returned no
matching V3 unit files or loaded units. This is not a host-wide absence
claim because the search was filtered and performed as `lab` without
sudo.

**Recovery:** no deployed unit/entrypoint configured to call
`recover_uncertain()` was found in the inspected repository/unit scope.
The owner-accepted responsibility remains unchanged: recovery belongs to
the same trusted Ledger writer identity as append/commit, if/when that
production writer is defined.

**What is and is not established:** this report establishes a bounded
negative result for configured source/unit topology. It does not
establish a runtime-opened Ledger path, effective process credentials,
file/directory permissions, ACLs, mount options, or effective OS
authorization. Candidate-path metadata was correctly not inspected
because no production candidate path was evidenced. No runtime, `/proc`,
DB, D-Bus/polkit, service lifecycle, permission, test, or implementation
action occurred.

**Adjudication / next blocker:** do not launch a generic permission
audit without a grounded production path. The next prerequisite is an
explicit V3 production integration/deployment design that identifies (a)
the production Ledger path and its configuration source, and (b) the
coordinator/worker topology that will consume it. These are currently
undefined in the inspected scope. No concrete path, unit name, UID/GID,
account, owner/group/mode/ACL, capability set, or sandbox mechanism is
selected by this result. The assistant recommendation is to keep the
security contract deployment-neutral until the production integration
design supplies those values; do not invent placeholder production
values merely to continue a permissions audit.

**Owner decisions carried forward:** OS-enforced sole-writer requirement
ACCEPTED; `recover_uncertain()` responsibility assigned to the same
trusted writer identity ACCEPTED. Neither is implementation
authorization.

**Gates unchanged:** E2-D04 OPEN; G0-VAL-E2 OPEN; G0 OPEN; D6.6b NOT
APPROVED; pre-start Ledger append NOT APPROVED for implementation. No
implementation, tests, DB/runtime, service lifecycle, permission
changes, commit or push were performed or authorized.

**Historical pointers at this snapshot (superseded): R10.3 companion pointers** Decision & Criteria Register Draft
0.52; Human Decision Sheet Draft 0.36 (file suffix 37); Access Ledger
Launch-Writer Integration Contract Draft 1.7 (file suffix 17).

------------------------------------------------------------------------

## Historical closeout --- R10.4 --- Production V3 Integration Design Proposal Draft 0.1 (2026-12-13)

**Owner authorization:** the owner agreed to proceed with a
document-only Production V3 Integration Design Proposal and confirmed
the R10.3 document set uploaded to Lab. This authorizes
preparation/review of a documentary proposal only.

**New proposal:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_01.md`.
It defines logical roles and data/control flow across the accepted V3
authorities: coordinator/writer, UID-pool authority, independent E2
observer, systemd identity binding, per-invocation leased-UID worker,
and direct broker authorization. It reuses the existing Access Ledger
concept and explicitly avoids a second Ledger, parallel UID journal,
broker proxy, or general orchestration layer.

**Critical distinctions preserved:** - Logical coordinator
responsibility does not select a concrete process/unit mapping. -
Pre-start helper is a candidate, not an approved systemd mechanism. Its
writer credentials must be distinct from the worker's effective
credentials enough to enforce the accepted sole-writer boundary, while
binding the same actual unit/InvocationID. - The trusted writer must
mutate both Ledger file and parent directory under current store
behavior; this is broader than append-only permission. -
`recover_uncertain()` responsibility belongs to the same trusted writer
identity by owner decision, but the exact trigger/procedure is not
approved. - Current Contract Draft 1.7 has stale conflicting language:
§4.1 says the writer does not recover uncertain writes; §7 describes
operator recovery and leaves recovery owner OPEN in a failure row. A
successor contract must reconcile this before implementation. - No
production path, coordinator, worker, UID-pool producer, E2 evidence
store, or broker consumer is inferred from tests, Phase 1A registry,
collector or V2 services.

**No concrete deployment choices:** no Ledger path, configuration key,
unit name/mechanism, account, UID/GID, owner/group/mode/ACL,
capabilities, mount/sandbox design, E2 persistence location or schema
selected.

**Status:** proposal `DOCUMENTED — NOT APPROVED`; OS sole-writer
requirement ACCEPTED; same-writer recovery responsibility ACCEPTED;
effective OS authorization OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b NOT APPROVED; pre-start Ledger append implementation NOT
AUTHORIZED.

**Next step:** bounded technical review of Proposal Draft 0.1 against
current source/authority documents, focusing on role consistency, exact
data lineage, pre-start writer-vs-worker credential feasibility, and
recovery-contract contradiction. Do not implement or select deployment
values.

------------------------------------------------------------------------

## Historical closeout --- R10.5 candidate --- R10.4 upload confirmation and Proposal Draft 0.1 review

**Upload provenance:** owner confirmed that the R10.4 package was
uploaded to Lab. This is recorded as `OWNER-REPORTED UPLOADED TO LAB`;
ChatGPT has not independently verified Lab attachment membership or
hashes.

**Documentary review:** Proposal Draft 0.1 was reviewed against the
current R10.4 authority set, Register Draft 0.53, Human Decision Sheet
Draft 0.37 and Access Ledger Integration Contract Draft 1.8. Review
verdict:
`PARTIALLY ALIGNED — MATERIAL DOCUMENTARY CORRECTIONS REQUIRED BEFORE INDEPENDENT REVIEW`.

**Material findings:** - Proposal Draft 0.1 cited stale R10.3 / Register
0.52 / Human Sheet 0.36 / Contract 1.7 pointers. - The current Contract
Draft 1.8 still has conflicting normative body text in §§4.1/7; §18.2
explicitly records that reconciliation remains outstanding. The
same-writer recovery responsibility is accepted, but no automatic
recovery trigger/procedure is accepted. - The pre-start helper's OS
principal must not silently become a second Ledger writer. The
coordinator remains the sole accepted writer principal. - The pre-start
helper/E2 observer must not run under the leased target UID, or E2's
whole-visible `/proc` observation may observe the helper itself. -
Contract §18.1's durable pre-activation correlation anchor must be
reconciled with accepted Option B in §19.1: transient pending
reservation and crash reconciliation versus no permanent project-level
history for failed pre-append preparation. UID-pool producer/capability
remains unproven.

**New local review artifacts (not yet owner-reported uploaded):** 1.
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_CROSS_DOCUMENT_REVIEW_DRAFT_01.md`
2.
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_02.md`

**Authority status unchanged:** E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b NOT APPROVED; pre-start Ledger append NOT AUTHORIZED. No Lab, DB,
runtime, systemd, `/proc`, permission, test, implementation, commit or
push activity was performed.

**Next bounded step:** prepare a successor Access Ledger Integration
Contract to reconcile §§4.1/7 with the accepted same-writer recovery
responsibility while leaving trigger/procedure OPEN; then obtain an
independent documentary review. No deployment values or implementation
are selected.

------------------------------------------------------------------------

## Historical closeout --- R10.6 candidate --- Access Ledger Contract Draft 1.9

> Historical snapshot only. The R10.6 package and its Draft 1.9 / 0.3 review handoff are superseded by the R10.7 repair candidates and Draft 0.2 review handoff recorded in §32. Do not follow the historical next-step instructions below.

**Owner-reported upload:** R10.5 candidate package confirmed uploaded to
Lab. This remains owner-reported provenance; no independent Lab
attachment/hash verification by ChatGPT.

**Completed documentary action:** Access Ledger Launch-Writer
Integration Contract Draft 1.9 prepared from the exact local Draft 1.8
source. It reconciles: 1. same trusted Ledger writer identity owns
`recover_uncertain()` responsibility, consistent with the accepted owner
decision; 2. the recovery trigger, evidence, invocation procedure,
idempotency, crash/restart and resume protocol remain OPEN; no automatic
recovery is authorized; 3. uncertain/degraded append remains fail-closed
pending a separately reviewed/approved procedure; 4. accepted Option B
permanent non-reuse scope applies to durable Ledger launch/resume
attempts; pending pre-append activation correlation while a unit may
still be active/loaded is distinguished from permanent project-level
identity history; 5. no new journal, registry, table, schema, production
path, account, unit or permission is selected.

**Companion proposal pointer correction:** Proposal Draft 0.2 contained
a stale Draft 0.1 title line and references to Contract 1.8. Proposal
Draft 0.3 corrects the document version metadata and synchronizes its
authority pointers to R10.5 / Register 0.54 / Human Decision Sheet Draft
0.38 / Contract 1.9. This is pointer/documentary alignment only, not
approval.

**New local candidates (not yet owner-reported uploaded):** -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_20.md` -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_04.md` -
`PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_056.md` -
`PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_41.md`

**Unresolved:** actual recovery trigger/procedure; crash/restart
reconciliation of pending pre-append activation; proof of systemd
release/unload; UID-pool producer and `launch_attempt_ref` persistence;
helper/writer effective credentials; production Ledger path/topology;
effective OS writer authorization; E2 persistence and broker FD
isolation.

**Status unchanged:** E2-D04, G0-VAL-E2 and G0 OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT AUTHORIZED. No Lab, DB, runtime, systemd,
`/proc`, permission, test, implementation, commit or push action
performed.

**Next step:** after owner-reported upload of this candidate package,
obtain an independent documentary review of Proposal Draft 0.3 and
Contract Draft 1.9. Do not proceed to implementation or runtime
authorization.

### 31.1 Independent review handoff prepared

`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_INDEPENDENT_DOCUMENTARY_REVIEW_TASK_DRAFT_01.md` is included in the R10.6 candidate package. It requests a read-only independent documentary review of Contract Draft 1.9 and Proposal Draft 0.3 against the exact current authority documents. It explicitly prohibits Lab/repository/DB/runtime/systemd/`/proc` inspection, command execution and file edits.

This task is not yet issued to Claude and is not an execution authorization. It is the next review handoff after the owner reports the candidate package uploaded to Lab.

## Historical closeout --- R10.7 --- independent documentary review and bounded repair candidates (superseded by §33; 2026-12-13)

### 32.1 Independent review result

Claude's independent documentary review of Contract 1.9 / Proposal 0.3
returned `FAIL — MATERIAL FINDINGS`. Three MAJOR findings were
identified: inconsistent version/header metadata and authority pointers
(F-01/F-02), and duplicate section numbering in Contract 1.9 (F-03).
Additional findings F-04...F-12 concern historical-status hygiene, helper
trust-boundary wording, attempt lifecycle wording, evidence-versus-decision
classification, recovery mutation semantics, three-way recovery evidence,
missing coordinator/helper pre-append crash row, writer identity wording
and historical review status. The reviewer did not find an incorrect
owner-accepted decision or gate semantic in the inspected portions.
Master/Register/Sheet were only partially read by that reviewer; their
findings were explicitly limited to inspected portions.

### 32.2 Local repair candidates created

-   Contract Draft 2.0: unique descriptive headings for historical
    addenda; current normative body separated from history; helper is not a
    second writer principal and must not run under leased target UID; no
    `ExecStartPre=!` mechanism presumption; recovery responsibility is
    distinct from authority to mutate/truncate; three-way recovery evidence
    capability explicitly OPEN.
-   Proposal Draft 0.4: evidence and owner decisions separated; Stage B
    uses planned/intended attempt wording; broker identity contract cited;
    helper constraints and coordinator/helper crash-before-append row
    explicit; recovery classification limitation OPEN.
-   Register Draft 0.56 and Human Decision Sheet Draft 0.40: current
    pointers synchronized and review outcome recorded without changing
    human decisions or gates.
-   Claude independent documentary review task Draft 0.2 prepared for a
    complete read-only review of the repaired candidates.

All above are local candidates only. No owner upload confirmation is
recorded for R10.7. No independent Lab verification is claimed.

### 32.3 Review-process deviation

The Claude review report records that its reviewer read six files from
Lab `/tmp/Project` despite the prepared task's explicit prohibition on Lab
commands. The report states that this was read-only file inspection; no
repository, DB, runtime, `/proc`, systemd, permissions, tests or file
modifications were performed. This deviation is preserved as a process
limitation and is not represented as compliant execution of the original
review task.

### 32.4 Current status and next action

The repair candidates do not close any gate. HD-E2-01...08 remain OPEN;
HD-E2-09 and accepted E2-D04 decisions remain ACCEPTED; E2-D04,
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start
Ledger append remains NOT AUTHORIZED. Effective OS authorization,
production path/topology, helper credential mapping, UID-pool producer,
E2 persistence, recovery trigger/procedure, crash reconciliation,
three-way recovery evidence classification, broker FD isolation and
implementation mechanism remain OPEN.

**Next action at the R10.7 snapshot (superseded by §33):** owner uploads the R10.7 candidate package; after
owner-reported upload confirmation, issue Claude's Draft 0.2 read-only
documentary review task. No Lab commands, implementation, tests, DB or
runtime operations are authorized by this record.

## Historical closeout --- R10.8 independent review of R10.7 and bounded documentary repair (2026-12-13)

### 33.1 Independent review result

Claude's independent documentary review of Contract 2.0, Proposal 0.4,
Master R10.7, Register 0.56 and Human Decision Sheet 0.40 returned
`FAIL — MATERIAL FINDINGS`. The reviewer confirmed that the previous
three MAJOR findings were corrected in substance, but identified one
remaining MAJOR finding in Contract 2.0's section identifiers (F-01).
Moderate findings concerned the missing normative pre-append crash row
(F-02), an unresolvable broker source pointer (F-03), and historical
sections still labelled "Current pointers" (F-04). Minor findings
concerned inconsistent historical register headings (F-05) and stale
Contract header metadata (F-06).

The review did not identify an incorrectly transmitted accepted decision
or gate semantic. Master, Register and Sheet were not read fully by the
reviewer; conclusions about them remain limited to the inspected
sections. The review also records that Lab files were read despite the
task prohibition; this deviation is preserved, not represented as
compliant execution.

### 33.2 R10.8 local repair candidates

-   Contract Draft 2.1: normative subsection identifiers are restored;
    §19 is explicitly a current owner-decision supplement; §20 is the
    revision record; historical subsection labels are descriptive;
    stale §12 reference is removed; §7 now includes the coordinator/helper
    pre-append crash case; §9 explicitly records both the three-way recovery
    evidence capability and pending-activation reconciliation as OPEN.
-   Proposal Draft 0.5: the invalid broker pointer is replaced with the
    exact available UID Producer/Broker Invocation Binding Contract Draft
    0.4 and precise sections; its separate helper mechanism is not adopted.
    The crash row blocks reuse until release/unload is proven.
-   Register Draft 0.57 and Human Decision Sheet Draft 0.41: old pointers
    are explicitly historical/superseded; current pointers converge on the
    R10.8 candidate baseline; historical register headings are normalized.
-   Claude review task Draft 0.3 requires full reading of all five authority
    documents and the cited broker support contract, using supplied files
    only and no Lab/source/runtime commands.

### 33.3 Verification limits and status

These are local documentary candidates. The reviewer has not yet
independently reviewed R10.8. No full independent review of Master,
Register or Sheet is claimed. No Lab upload or Lab verification is
claimed. No repository, DB, runtime, systemd, `/proc`, permissions,
tests, implementation, commit or push action has been performed.

HD-E2-01...08 remain OPEN; HD-E2-09 and accepted E2-D04 decisions remain
ACCEPTED; E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT
APPROVED; pre-start Ledger append remains NOT AUTHORIZED.

**Next action:** owner uploads the R10.8 candidate package and reports
completion. Then issue Claude's Draft 0.3 full documentary review task.
Do not perform Lab/source/runtime operations under that task.

------------------------------------------------------------------------

## Historical closeout --- R10.9 --- independent review of R10.8 and bounded documentary repair (2026-12-13)

### 34.1 Independent review result

Claude's independent documentary review Task Draft 0.3 returned
`FAIL — MATERIAL FINDINGS (narrowed)`. Contract 2.1 and Proposal 0.5
were found substantively repaired. The remaining MAJOR findings were in
Master R10.8: its current authority pointers still named R10.7, and its
§3.1 current-gates block omitted accepted UNIT-SCOPE-05 Option B, the
OS sole-writer requirement and same-writer `recover_uncertain()` decision,
while incorrectly listing the owner-reported Lab systemd version/API as
OPEN. Moderate findings concerned duplicate historical section IDs,
unbounded stale "current" claims, the stale R8.1 helper design, supporting
broker-contract hash/size/line-count mismatch, and missing adjudication
file references. Additional findings concerned stale Register/Sheet
history labels and Proposal cross-references/table formatting.

Claude reported full reads of all six files and supplied line counts and
hashes. The reviewer also reported read-only access to the exact files
under Lab `/tmp/Project`, despite Task 0.3's prohibition. This process
deviation is recorded. No repository, DB, runtime, systemd, `/proc`,
permission, test or file-mutation operation was reported.

### 34.2 R10.9 documentary repairs

-   Current Master header, §3.1 gates, §4.2.1 package inventory and
    supporting-document identity now point to R10.9 / Register 0.58 /
    Sheet 0.42 (suffix 43) / Contract 2.2 / Proposal 0.6.
-   The current gates now carry all accepted decisions: UNIT-SCOPE-05
    Option B, OS-level sole-writer, same-writer `recover_uncertain()`,
    RUNNING, ABORT and ORDER. Owner-reported systemd version/API presence
    is OWNER-REPORTED VERIFIED; actual method invocation, authorization
    and end-to-end behavior remain OPEN.
-   Historical closeouts R3 through R10.8 are explicitly archival and
    descriptive, not current status or next-step instructions. Duplicate
    numeric headings have been removed from the historical closeout range.
-   The R7.6 pointers in §7.4 and the R7.1/R7.3 provenance in §8 are
    explicitly historical/superseded; the old Sheet Draft 0.20 inventory
    row is no longer labelled current.
-   The old R8.1 `ExecStartPre=!`/same-principal helper proposal is marked
    historical and NOT ADOPTED; current helper constraints are pointed to
    Contract §§4.3 and 6.
-   The exact supplied broker support contract identity is recorded as
    SHA-256 `e69a319557e14d7f8c16b57985107c89d768cff9f6b38ccc5ddd50bdd0d843bc`, 13,562 bytes and 126 lines (snapshot-time record; not current --- see §4.2.1 for the Broker Draft 0.6 identity).
    The previously cited broker adjudication artifact is marked as not
    present in the supplied set and is not used as current evidence.
-   Register, Sheet and Proposal histories now distinguish snapshot-time
    pointers/statuses from current authority. Proposal cites broker §§2
    and 4 only; broker §3's candidate sequence is explicitly NOT ADOPTED.
-   Contract 2.2, Proposal 0.6, Register 0.58, Sheet 0.42 and Claude
    review task 0.4 preserve all accepted decisions and current gate states.

### 34.3 Current status and verification limits

These are local documentary candidates only. No owner upload confirmation
or independent Lab verification is claimed. No code, DB, runtime,
systemd, `/proc`, permissions, tests, production operation, commit or push
was performed.

HD-E2-01...08 remain OPEN; HD-E2-09 and accepted E2-D04 decisions remain
ACCEPTED; E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT
APPROVED; pre-start Ledger append remains NOT AUTHORIZED.

**Next action:** owner uploads the R10.10 candidate package and reports
completion. Then issue Claude's Draft 0.5 read-only documentary review
task against the exact named package files. The task permits only
read-only inspection of those documents; it prohibits repository, DB,
runtime, systemd, `/proc`, permissions, tests and mutation operations.

------------------------------------------------------------------------

## 35. Historical closeout --- R10.10 --- R10.9 documentary review reconciliation (2026-12-13)

Claude's full-document review of R10.9 returned
`FAIL — MATERIAL FINDINGS (narrowed)` and identified 17 documentary findings.
This R10.10 candidate makes bounded corrections to current pointers,
historical labels, revision records, section numbering and the review handoff.
It does not change architecture, owner decisions, technical policy or gates.

The candidate set at that R10.10 snapshot (superseded; see §§3.1, 4.2.1 and 37) was Contract Draft 2.3, Proposal Draft 0.7,
Register Draft 0.59, Human Decision Sheet Draft 0.43 (filename suffix 44),
Broker support Contract Draft 0.5, Master R10.10 and Claude review task
Draft 0.5, plus the SHA-256 manifest.

All accepted decisions remain ACCEPTED: HD-E2-09, RUNNING-01, ABORT-02
(responsibility boundary only), UNIT-IDENTITY-03, ORDER-04 Option A,
UNIT-SCOPE-05 Option B, OS-level sole-writer and same-writer
`recover_uncertain()` responsibility. HD-E2-01...08 remain OPEN. E2-D04,
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger
append remains NOT AUTHORIZED.

This is a local documentary candidate only. No Lab upload, source inspection,
DB/runtime/systemd/permission operation, test, production action, commit or
push is claimed. Next action at that snapshot (superseded by §§36 and 37): owner uploads the R10.10 package and reports
completion; then issue Task Draft 0.6 for exact-document read-only review.


------------------------------------------------------------------------

## 36. Historical closeout --- R10.11 --- R10.10 documentary review reconciliation (2026-12-13)

Claude's full-document review of R10.10 returned
`FAIL — MATERIAL FINDINGS (narrowed)`: 16 of F-01...F-17 were resolved,
F-13 was partially resolved, and new findings N-01...N-11 were recorded.
R10.11 applies bounded documentary corrections only. It does not change
architecture, accepted decisions, technical policy or gates.

The candidate set at that R10.11 snapshot (superseded; see §§3.1, 4.2.1 and 37) was Contract Draft 2.3, Proposal Draft 0.7,
Register Draft 0.59, Human Decision Sheet Draft 0.43 (filename suffix 44),
Broker support Contract Draft 0.5, Master R10.11 and Claude review task
Draft 0.6, plus the SHA-256 manifest.

All accepted decisions remain ACCEPTED: HD-E2-09, RUNNING-01, ABORT-02
(responsibility boundary only), UNIT-IDENTITY-03, ORDER-04 Option A,
UNIT-SCOPE-05 Option B, OS-level sole-writer and same-writer
`recover_uncertain()` responsibility. HD-E2-01...08 remain OPEN. E2-D04,
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger
append remains NOT AUTHORIZED.

This is a local documentary candidate only. No Lab upload, source inspection,
DB/runtime/systemd/permission operation, test, production action, commit or
push is claimed. Next action at that snapshot (superseded by §37): owner uploads the R10.11 candidate package
and reports completion; then Claude performs the bounded read-only review
defined in Task Draft 0.6.


------------------------------------------------------------------------

## 37. Historical closeout --- R10.12 --- R10.11 documentary review reconciliation (2026-12-13)

Claude's independent full-document review of the R10.11 package returned `FAIL — MATERIAL FINDINGS` (narrowed to one MAJOR): N-01 remained open because Master recorded a stale identity (SHA-256, size) for the Broker support contract; two MODERATE findings (Master §35 stale "current" claims; two "Current revision record" headings in the Proposal), minor findings NF-4...NF-7 and a partial N-11 (Register historical table row) were also recorded. R10.12 applies bounded documentary corrections only. It does not change architecture, accepted decisions, technical policy or gates.

The candidate set at that R10.12 snapshot (superseded; see §§3.1, 4.2.1 and 38) was Contract Draft 2.4 (new successor; Draft 2.3 preserved unchanged), Proposal Draft 0.8, Register Draft 0.60, Human Decision Sheet Draft 0.44 (filename suffix 45), Broker support Contract Draft 0.6 (header metadata only; Draft 0.5 preserved unchanged) and Master R10.12, plus the SHA-256 manifest `SHA256SUMS_R10.12_CANDIDATE.txt`. Every file whose content changed received a new semantic version and filename; the R10.11 files are preserved unchanged as historical evidence. The exact Broker Draft 0.6 identity is recorded in §4.2.1.

All accepted decisions remain ACCEPTED: HD-E2-09, RUNNING-01, ABORT-02 (responsibility boundary only), UNIT-IDENTITY-03, ORDER-04 Option A, UNIT-SCOPE-05 Option B, OS-level sole-writer and same-writer `recover_uncertain()` responsibility. HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED; Per-Class Draft 0.12 remains NOT APPROVED. No implementation, runtime, permission or production authority is created.

This is a local documentary candidate only. No Lab upload, source inspection, DB/runtime/systemd/permission operation, test, production action, commit or push is claimed. Next action at that snapshot (superseded by §38): owner uploads the R10.12 candidate package and reports completion; a separate independent read-only review task must then be prepared (none is prepared by this revision).


------------------------------------------------------------------------

## 38. R10.13 --- R10.12 Lab file-identity verification and two-agent working agreement (2026-12-13)

**Owner-reported upload:** the owner confirms that the R10.12 package was uploaded to Lab. This is owner-reported provenance.

**Claude-verified file identity (read-only, 2026-12-13):** the only R10.12 copy found at the known destination `/tmp/Project/R10.12/` was checked with `ls`, `wc`, `sha256sum` and `sha256sum -c` (exit 0). This copy was created in that directory by Claude during the R10.12 repair; no other R10.12 copy exists in the `/tmp/Project` root. The verification therefore establishes the identity of the Lab copy against its manifest and against the recorded hashes below. It does not establish the identity of any copy held in the ChatGPT Project or the Claude Project, which were not inspected. No broad filesystem or repository search was performed.

| Файл | Байтове | Редове | SHA-256 |
|---|---|---|---|
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_24.md` | 100,649 | 1905 | `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3` |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_08.md` | 38,445 | 731 | `afd3024c44c37eb5f389aa7c7802d39b822a6983cd1a4c0c13ba42986950d4cc` |
| `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R10.12.md` | 184,128 | 3142 | `97e7a549b60050588ce0faa219d842c7897a71791ffad6715998351c2ec2cc39` |
| `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_060.md` | 176,697 | 2131 | `d0541ac1e7d1075878dcbac57dda537eca8878271e35c3ce96f05f1c719d8051` |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_45.md` | 71,105 | 1339 | `fe3b75a139f6183328c58f67d844d6fe18402b505ab602fea58b2ba192f1a005` |
| `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_06.md` | 13,975 | 130 | `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18d13066c79272e1733` |

`SHA256SUMS_R10.12_CANDIDATE.txt` (6 lines, 877 bytes) verifies OK for all six files. `R10.12_DIFFS.txt` is 46 801 bytes, 587 lines, SHA-256 `7176f5310a7d2c3879780311fd7001713ae923f042b8574d177492de417f0c2d`. Master R10.12 is complete: §37 is present, the file ends with a newline, and its predecessor R10.11 files still verify OK against `SHA256SUMS_R10.11_CANDIDATE.txt`.

**Two-agent working agreement (owner-accepted):** ChatGPT and Claude are the permanent internal two-agent team; a third independent reviewer is not a default requirement. ChatGPT is the architectural integrator and evidence reviewer; Claude is the technical executor and challenger. One complete review cycle is the default; repeat only for new evidence, a material contradiction or a genuine defect. Prefer minimal corrections; do not re-ask the owner for routine steps inside an authorized scope; an internal two-agent review is never described as an external independent audit. The text is prepared as Collaboration Protocol Draft 2.1 (`02_PI_SHADOW_COLLABORATION_PROTOCOL_2.1_DRAFT.md`), which becomes the active Protocol only when the owner installs it. No safety, approval or evidence boundary is weakened.

**Review status of the R10.12 package:** the R10.12 corrections were produced by Claude in response to its own R10.11 review findings and have not been re-reviewed. Under the two-agent agreement a further full cycle is not required by default; this record states the fact and does not present the package as independently re-reviewed.

All accepted decisions remain ACCEPTED: HD-E2-09, RUNNING-01, ABORT-02 (responsibility boundary only), UNIT-IDENTITY-03, ORDER-04 Option A, UNIT-SCOPE-05 Option B, OS-level sole-writer and same-writer `recover_uncertain()` responsibility. HD-E2-01...08 remain OPEN. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED; Per-Class Draft 0.12 remains NOT APPROVED. No implementation, runtime, permission or production authority is created.

**Next single task (recommended; owner confirmation not recorded):** a document-only Production V3 deployment-topology decision brief prepared by ChatGPT, with one Claude challenge pass. It identifies, without inventing values, the owner decisions needed for: the configuration source and canonical location of the production Ledger; the coordinator and worker unit topology; and the writer-principal model separated from worker and helper identities. This addresses the blocker recorded in the R10.3 and R10.4 closeouts. No implementation, runtime inspection, DB access, permission change, production action, commit or push.

This is a local documentary record. No code, DB, Ledger, runtime, systemd, permission, test, production, commit or push operation is claimed.

------------------------------------------------------------------------

## 39. R10.14 --- continuity entrypoint and active-thread correction (2026-12-14)

R10.14 makes a bounded continuity correction after identifying that the
R10.13 operational pointer no longer described the active work. The
R10.13 §3.1 still pointed to the R10.12 documentary package and the
topology brief, while the actual active thread had moved to Existing
Infrastructure Reuse Assessment and Reuse Mapping. R10.14 updates §0,
§3.1 and the current Master pointer in §4.2.1. Historical sections,
including §38, remain historical and are not rewritten.

A compact derived operational snapshot is introduced:
`PI_SHADOW_V3_CURRENT_STATE_2026-12-14.md`. It is not a second Master,
not an authority source and not an append-only knowledge base. It is
replaced as a complete snapshot when the active state changes. It points
to the Master and exact task artifacts; it does not duplicate their
full contents.

**Current task pointer:** Existing Infrastructure Reuse Mapping Draft
0.3 is PROPOSED / NOT APPROVED. Its only outstanding documentary
precision correction is the §3.1 `OWNER-ACCEPTED` definition. The next
task is a bounded Draft 0.4 correction and verification, not a new
architecture decision or implementation action.

**Continuity source observations (2026-12-14):**
- The supplied Project Instructions file still has status
  `proposed replacement` and its §8 points to Master R2. A corrected
  Draft 0.2 is prepared separately; this record does not activate it.
- The Project contains two attachments with the same filename
  `02_PI_SHADOW_COLLABORATION_PROTOCOL.md`. The later Project copy
  (`file_00000000bfe881f485055a4276273bfd`) is the 2.0 draft whose
  §2 defines the Current State source order. The older duplicate
  (`file_000000001b3c8210a6608d7722704255`) contains a stale Master R2
  pointer. The duplicate is not silently deleted or treated as a second
  protocol. The owner should retain one canonical Project attachment
  after checking the file identity. Protocol 2.1 remains a draft and is
  not active until explicitly installed by the owner.
- The owner clarified that V3 has no implementation beyond
  documentation. Earlier untracked Ledger research files/tests remain
  a historical discrepancy and are not promoted to accepted V3
  implementation. No repository inspection was performed for R10.14.

**No authority change:** no owner decision, architecture, technical
policy, implementation permission, production approval or phase gate
changed. The following remain: D-02.A / E2-D04 / G0-VAL-E2 / G0 OPEN;
D6.6b and Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append
NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED; implementation and
Production NOT AUTHORIZED / NOT APPROVED.

**Scope and verification:** documentary continuity update only. No
Lab/Production/repository/DB/runtime/systemd/permissions operation,
code change, test, commit or push is claimed. R10.13 and all
phase-specific source documents remain preserved unchanged.

## 40. R10.15 --- owner acceptance of Option A launch-attempt identity semantics (2026-12-15)

**Decision recorded (OWNER-ACCEPTED, 2026-12-15).** The owner accepted
Option A of
`PHASE_1C_0_E2_D04_LAUNCH_ATTEMPT_IDENTITY_SEMANTICS_DECISION_NOTE_DRAFT_01.md`
(SHA-256 `737d960fdadc33fcee6752d0303a9fd85fd191d89ff782495323f8d5b3580f79`;
the Note itself remains a DRAFT and is not elevated by this record).
`OWNER-ACCEPTED` here means an owner decision explicitly accepted and
recorded in a source document, per Mapping Draft 0.4 §3.1. No separate
HD identifier is assigned by this record; refer to the decision as
"Option A of the Launch Attempt Identity Semantics Decision Note".

**Exact accepted semantics:**
- `launch_attempt_ref = launch_id`.
- `launch_id` is a correlation identifier created and held by the
  trusted launcher before the Ledger append.
- `launch_id` has no independent durability and carries no promise of
  recovery if it is lost before the durable append.
- Pre-append uniqueness is the responsibility of its generator.
- No new field, journal, registry or identity abstraction is introduced
  by this decision.

**Correlation identity versus durable recovery evidence.** A
correlation identifier names an attempt while the holder is alive and
after a durable Ledger record exists; it is not evidence that survives
loss of its holder. Durable recovery evidence is a persisted source
that can be read after a Coordinator or host restart. The accepted
decision gives `launch_id` the first role only. The question whether a
durable pre-append anchor is required remains OPEN / NOT PROVEN until a
specific failure window (2: after unit activation before attestation;
3: after attestation before E2 gate completion; 4: after E2 completion
before Ledger append) is demonstrated unreconcilable through already
available and accepted sources. The Existing Discovery/Reconciliation
Audit Draft 0.1 did not demonstrate this for any window; it also did
not demonstrate reconcilability (both depend on the OPEN unit mechanism
and name-to-`launch_id` mapping).

**What this decision does not do.** It is a semantic decision only. It
does not authorize implementation, production, a UID-pool mechanism, a
unit mechanism, a new persistence structure, pre-start Ledger append,
or any previously unauthorized action. It does not select the unit
mechanism, does not create a UID-lease producer, and does not change
G-D, G-E or G-F (gap definitions from the Ledger Integration Boundary
Audit Draft 0.1, which remain OPEN gap descriptions, not approved
design).

**Dependent references NOT updated in this revision.** The following
local candidate documents still carry conditional or pre-decision
language and are not rewritten here; they are to be superseded by later
revisions at the owner's direction: Contract Draft 2.4 (§3.1, §9 item 3,
§20.2), Minimum Capability Map Draft 0.3 §2.2 (lines 86--88), Human
Decision Sheet Draft 0.44 (file suffix `45`), Decision and Criteria
Register Draft 0.60. Their statuses are unchanged.

**Gates and classifications preserved unchanged.** G0 OPEN;
G0-VAL-E2 OPEN; E2-D04 OPEN; D-02.A OPEN; D-02.B / D-02.C / D-01 /
D-03 OPEN; D6.6b NOT APPROVED; HD-E2-01...08 OPEN; Per-Class Draft 0.12
NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; implementation
NOT AUTHORIZED; production NOT APPROVED; Broker Draft 0.6 §3 NOT
ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project
Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED. The
documentary classification discrepancies recorded earlier (single
launch-authorization source tagging across Brief 0.2 / UID-Pool 0.3 /
Adjudication 0.2 / Master; wider E2 design `PROPOSED / NOT APPROVED`
versus Adjudication "OWNER-ACCEPTED (ORDER-04 gate)") are preserved,
not resolved.

**Scope and verification:** documentary continuity update only. The
Option A semantics are quoted from the owner's task text of
2026-12-15. Historical sections, including §38 and §39, are not
rewritten. R10.14, R10.13, the Current State 2026-12-14 and every
phase-specific source document remain preserved unchanged. No
Lab/Production/DB/runtime/systemd/permissions operation, code change,
test, commit or push is claimed for this update.

## 41. R10.16 --- owner acceptance of the unit-name mapping policy: Alternative 1 + Reading X (2026-12-15)

**Relationship to §40.** This section is a successor to §40. It does not rewrite §40. Accepted Option A (§40: `launch_attempt_ref = launch_id`; `launch_id` is a correlation identifier with no independent durability; no new field, journal, registry or identity abstraction; durable pre-append anchor OPEN / NOT PROVEN) is unchanged.

**Decision recorded (OWNER-ACCEPTED, 2026-12-15).** The owner accepted Alternative 1 (reversible / embedded mapping) and Reading X (existing host-managed representation) of
`PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_DRAFT_03.md`
(SHA-256 `fec9fe8d767002bbfc4a7e6f4edc5f411d846f26af4d462aa91ea25541767a3b`; the draft is preserved unchanged and remains a historical draft with its own status line). Decision record:
`PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15_R10.17.md`
(SHA-256 `2e5b19e64fd83f1e36d391059edd9dc3852920e77cf9ad92957ceeb9344f2427`; R10.17 successor of the R10.16 record `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15.md`, SHA-256 `3e5f093b397b21de100a484743a1aea209ea961d7cad7c455794fb73d2cf5ebe`). No HD identifier or new policy identifier is assigned.

**Accepted rule.** A future systemd unit-name mapping must be deterministic and reversible: an enumerated, already-materialized unit name must identify or recover its originating `launch_id`. The unit name is an existing host-managed representation of the identifier. It is not a new Pi Shadow identity abstraction, Source of Truth, registry, journal or independent persistence mechanism. This is not a guarantee of recovery or durability.

**Exact boundaries preserved.**
- Accepted `HD-E2-D04-UNIT-SCOPE-05` Option B is unchanged.
- `launch_id` remains a correlation identifier with no independent durability; if it is lost before the unit name is materialized, this decision provides no recovery.
- Systemd manager state carries the name only while the unit is loaded. The journal may carry the name only if corresponding records were created and retained; retention and completeness remain NOT VERIFIED.
- No guaranteed journal recovery path and no durable pre-append anchor is created.
- No new persistence structure, registry, manifest, metadata store or identity abstraction is authorized.
- No lifecycle-state recovery, attestation proof, E2 completion proof, Ledger append proof, release proof or safe-reuse proof is implied.
- Windows 2, 3 and 4 remain NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D remains OPEN / NOT PROVEN; G-E and G-F are unchanged.
- The unit mechanism (static / template / transient) remains OPEN.
- Implementation remains NOT AUTHORIZED; production remains NOT APPROVED / NOT AUTHORIZED. This is a naming-policy decision and is not implementation authorization; no concrete encoding is selected.

**Current thread pointer.** Active thread: Phase 1C-0 / E2-D04, launch attempt identity / unit-name identity discovery. Proposed next single task (proposal only, not authorization): the bounded documentary brief
`PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_02.md`
(SHA-256 `81cad9bb35b4092714595da13fdb50580097cab41999142c01e12b3642590f78`; successor of Draft 0.1 `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_01.md`, SHA-256 `3f4fb97d8e7b55fdf396c6fdaaa032c6e45670df1d49606707ce05a0fb9e1766`), covering reversible encoding of the accepted `launch_id` character set, unit-name constraints with authoritative sources, injectivity, collision handling, namespace separation, parsing and rejection of foreign names, compatibility with per-attempt identity and Option B, and behaviour when the name is unloaded and no journal record is retained.

**Dependent references NOT updated.** Contract Draft 2.4, Minimum Capability Map Draft 0.3, Human Decision Sheet Draft 0.44, Register Draft 0.60 and the other local candidate documents may carry pre-decision language and are not rewritten here. Historical sections (including §40) are not rewritten.

**Gates and classifications preserved unchanged.** G0 OPEN; G0-VAL-E2 OPEN; E2-D04 OPEN; D-02.A OPEN; D-02.B / D-02.C / D-01 / D-03 OPEN; D6.6b NOT APPROVED; HD-E2-01...08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED. Documentary classification discrepancies recorded earlier are preserved, not resolved.

**Provenance (corrected in R10.17):** the decision source is the direct owner acceptance message in the 2026-12-15 conversation, in which the owner explicitly accepted Alternative 1 + Reading X. No message identifier, timestamp or external evidence reference is recorded or invented. The earlier R10.16 §41 provenance wording is superseded here, and R10.16 is retained unchanged.

**Scope and verification:** documentary continuity update only. No Lab/Production/DB/runtime/systemd/permissions operation, code change, test, commit or push is claimed. R10.15, Draft 0.3 and every other source document remain preserved unchanged.

## 42. R10.17 --- documentary successor: provenance correction and source-hash traceability (2026-12-15)

R10.17 is a documentary correction. R10.16 is a historical immutable baseline and is not edited, renamed or regenerated; §40 and the historical text of this Master are not rewritten.

**What changed.**
1. Provenance of the owner decision (§41): the owner explicitly accepted Alternative 1 + Reading X in a direct owner chat message on 2026-12-15. The earlier R10.16 provenance wording is superseded. No message identifier, timestamp or external evidence reference is invented.
2. Decision record: versioned successor `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15_R10.17.md`, SHA-256 `2e5b19e64fd83f1e36d391059edd9dc3852920e77cf9ad92957ceeb9344f2427` (predecessor `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15.md`, SHA-256 `3e5f093b397b21de100a484743a1aea209ea961d7cad7c455794fb73d2cf5ebe`, retained unchanged).
3. Feasibility brief: versioned successor `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_02.md`, SHA-256 `81cad9bb35b4092714595da13fdb50580097cab41999142c01e12b3642590f78` (predecessor Draft 0.1, SHA-256 `3f4fb97d8e7b55fdf396c6fdaaa032c6e45670df1d49606707ce05a0fb9e1766`, retained unchanged). Only the source file name and SHA-256 of the `launch_id` pattern source (`PHASE_1C_0_E2_D04_ACCESS_LEDGER_LAUNCH_RESUME_RECORD_DATA_CONTRACT_TRACE_DRAFT_01.md`, SHA-256 `e05eb84a1d6e25021ebfc3f75cf1efa344c0cef69d78709c0ba74fbebacd0c30`) and the successor pointer were added. Scope, deliverable, exit criteria and non-authorization are unchanged. The brief remains PROPOSED / NOT APPROVED until a separate explicit owner approval; the feasibility specification work has not started.
4. Source-identity limitation: the Lab file `/tmp/Project/R10.13/PHASE_1C_0_E2_D04_ACCESS_LEDGER_LAUNCH_RESUME_RECORD_DATA_CONTRACT_TRACE_DRAFT_01.md` was hashed and equals `e05eb84a1d6e25021ebfc3f75cf1efa344c0cef69d78709c0ba74fbebacd0c30`, the hash the task text reports for the two mounted copies. The mounted copies themselves were not accessed by the executor.
5. Current State R10.17 (`PI_SHADOW_V3_CURRENT_STATE_2026-12-15_R10.17.md`) and the R10.17 manifest are new complete files; the R10.16 set and manifest are retained unchanged.

**Unchanged.** Option A; Alternative 1 + Reading X (naming policy only; unit name is an existing host-managed representation, not a new identity abstraction or independent persistence mechanism; no recovery or durability guarantee; no recovery if `launch_id` is lost before unit-name materialization); no new registry, journal, manifest, metadata store or persistence abstraction; unit mechanism OPEN; windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D OPEN / NOT PROVEN; G-E and G-F unchanged; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED. All other gates and statuses as listed in §3.1 and §41. No HD or policy identifier is assigned.

**Scope and verification:** documentary only. No code, configuration, systemd, runtime, DB, Ledger, test, permission, production, commit or push operation is claimed.

## 43. R10.18 --- cross-chat continuity repair and current E2-D04 task pointer (2026-12-15)

R10.18 is a documentary continuity successor. R10.17 remains preserved unchanged. No accepted technical decision, architecture, gate, authorization or production policy is altered by this revision.

**43.1 Proven root cause of the cross-chat rollback.** A direct inventory of the current Project-backed files found the following set: `New Text Document.md`; `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_02.md`; `PI_SHADOW_V3_CURRENT_STATE_2026-12-14.md`; `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-14_R10.14.md`; and `PI_SHADOW_V3_CONTINUITY_R10.14_SHA256SUMS.txt`. No R10.17 continuity file was Project-backed in that inventory. R10.17 files existed only as uploads attached to this conversation. The new-chat startup section in Project Instructions Draft 02 §8 also hardcodes the R10.14 Current State and Master filenames. Consequently, a new chat started in the Project could correctly discover and load R10.14 even though a later R10.17 package existed in a different conversation. This is a Project attachment/synchronization failure, not evidence that R10.17 never existed.

**43.2 Additional stale pointer.** R10.17 Current State §3 and Master §42 still described the reversible unit-name feasibility brief as `PROPOSED / NOT APPROVED`. The owner subsequently gave explicit approval on 2026-12-15 and the bounded Claude handoff was issued. Candidate Draft 02 deliverables are now present in conversation uploads. Their technical conclusions have not yet been reviewed/accepted by the assistant/owner; their status is `SUBMITTED / REVIEW PENDING`.

**43.3 Current submitted artifacts (not yet accepted).**
- Primary candidate: `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_AND_CONSTRAINTS_DRAFT_02.md`, SHA-256 `cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165`.
- Supporting case-sensitivity source analysis: `PHASE_1C_0_E2_D04_SYSTEMD_UNIT_NAME_CASE_SENSITIVITY_SOURCE_ANALYSIS_DRAFT_02.md`, SHA-256 `29bd8d014ea4d6994b0ce461b64abaab06f35be0c9df4ac9f32f120a19fc2892`.
- Supporting local documentation evidence supplement: `PHASE_1C_0_E2_D04_SYSTEMD_259_5_LOCAL_DOCUMENTATION_EVIDENCE_SUPPLEMENT_DRAFT_03.md`, SHA-256 `3ffbacc56820e1609479b93a60f3bf81bb2511e3eb3fda6292ae66814e604227`.
- Owner-approved task brief: `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_02.md`, SHA-256 `81cad9bb35b4092714595da13fdb50580097cab41999142c01e12b3642590f78`.

These are candidate documents and pointers only. R10.18 does not adjudicate their findings. The immediate next action is review of the submitted Draft 02 and its supporting source analyses against the approved brief.

**43.4 Corrective continuity package.** New successors prepared: `PI_SHADOW_V3_CURRENT_STATE_2026-12-15_R10.18.md` and this Master R10.18. A corrected `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_03.md` is also prepared as a proposed replacement; it remains `PROPOSED / NOT INSTALLED`. The R10.18 manifest binds the package and selected current task sources by SHA-256. These files are currently conversation artifacts; Project installation is not complete until a fresh Project inventory confirms that the files are attached as Project-backed sources.

**43.5 Other Project inventory gap.** The Collaboration Protocol 2.0 Project copy referenced in R10.17 was not present in the Project-backed file inventory inspected for this revision. Its current Project presence and version are `NOT VERIFIED`. No stale file ID is promoted as a current pointer.

**43.6 Required closeout control.** Future continuity closeout must distinguish “file generated/uploaded in this conversation” from “file attached to the Project”. The latter must be verified by listing Project-backed files. If Project attachment management is unavailable to the assistant, closeout must explicitly state `PROJECT SYNC NOT COMPLETE` and provide the exact files for owner upload. R10.14 attachments must not be retired until the R10.18 package is present and verified in the Project.

**43.7 Unchanged technical authority and gates.** Option A; Alternative 1 + Reading X; UNIT-SCOPE-05 Option B; the unresolved interpretation of reuse after systemd release/unload; windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D OPEN / NOT PROVEN; G-E/G-F unchanged; E2-D04, G0-VAL-E2 and G0 OPEN; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED. No unit encoding/mechanism, recovery guarantee, durable anchor, lifecycle/reuse semantics or implementation is selected or authorized by R10.18.

**Scope and verification.** Documentary continuity work only. Project file inventory was inspected; no Lab/Production/repository/DB/runtime/systemd/permission operation, code change, test, commit or push was performed or is claimed. R10.17 and all prior evidence remain preserved unchanged.



------------------------------------------------------------------------

## 44. R10.19 — owner acceptance of Variant A: no reuse after release/unload (2026-12-16)

R10.19 records the owner's explicit acceptance of Variant A for the unresolved reuse interpretation in `HD-E2-D04-UNIT-SCOPE-05` Option B. This is a policy clarification, not implementation authorization.

**44.1 Accepted owner rule.** A systemd unit name that has already been materialized for a Pi Shadow launch preparation must never be reused, even after systemd has released/unloaded the unit. This includes a pre-append failed activation that did not reach durable Access Ledger append and was an aborted helper-only preparation. A later attempt must have a fresh `launch_id` and, through the accepted deterministic/reversible mapping, a fresh unit name.

**44.2 Decisions carried forward unchanged.**
- Launch Attempt Identity Option A: `launch_attempt_ref = launch_id`; correlation identifier only; no independent durability.
- Alternative 1 + Reading X: deterministic/reversible mapping in the existing host-managed unit-name representation; no new identity abstraction or persistence mechanism.
- `HD-E2-D04-UNIT-IDENTITY-03` Option A: distinct, globally non-reused worker unit identity per durable Ledger launch/resume attempt.
- `HD-E2-D04-UNIT-SCOPE-05` Option B: permanent non-reuse scope for durable Ledger attempts; failed pre-append activation is aborted preparation, must not reach worker `ExecStart=`, has no Broker authorization, and no permanent project-level identity history is required for helper-only activations.
- Release/unload no longer creates eligibility to reuse a previously materialized name.

**44.3 Newly explicit feasibility tension — NOT RESOLVED.** The accepted no-reuse rule covers a helper-only activation's materialized unit name, but Option B still does not require permanent project-level identity history for such helper activations. The means by which the existing `launch_id` generator guarantees global non-reuse across helper-only materializations, without introducing a new persistence authority, is OPEN / NOT PROVEN. Random generation alone is not accepted as proof of global uniqueness. No registry, journal, manifest, durable allocator or other store is created or authorized by this decision. This is the next bounded documentary feasibility task.

**44.4 Immediate next action.** Prepare a bounded, document-only feasibility audit of whether the existing accepted identity and generator responsibilities can satisfy global non-reuse for every materialized helper-only unit name while preserving Option B's no-permanent-project-history boundary. Use only already-reviewed source artifacts and clearly separate proven behavior, inference, and missing evidence. If the existing contract cannot satisfy both constraints, report the exact contradiction; do not silently invent a persistence layer or weaken either owner decision. No runtime, DB, Ledger, systemd, host, code, test, permission or production operation is authorized.

**44.5 Unchanged gates and authorization.** E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED; implementation remains NOT AUTHORIZED; production remains NOT APPROVED / NOT AUTHORIZED. Windows 2–4, G-D, G-E and G-F are unchanged. Unit mechanism, encoding, prefix/suffix, parser and enforcement point remain OPEN.

**44.6 Scope and provenance.** The owner acceptance was made directly in chat on 2026-12-16. No message identifier or timestamp is invented. This is a documentary continuity update only. No Lab/Production/repository/DB/runtime/systemd/permission operation, code change, test, commit or push is claimed.


------------------------------------------------------------------------

## 45. R10.20 — documentary closeout of the global non-reuse feasibility audit and continuity metadata correction (2026-12-16)

R10.20 is a documentary successor of R10.19. R10.19 and all earlier revisions remain preserved unchanged. R10.20 changes no accepted decision, gate, authorization, architecture or production policy. The closeout below is documentary; it is **not** technical feasibility closure.

**45.1 R10.19 baseline verification.** Before R10.20 was built, the R10.19 baseline in `/tmp/Project/R10.19/` on Lab was checked file by file (SHA-256 and byte size) against `PI_SHADOW_V3_R10.19_SHA256SUMS.txt`. All six listed entries matched. That manifest uses the line format `<sha256>  <name>  <N> bytes`; it does not list itself.

| R10.19 source file | SHA-256 | Bytes |
|---|---|---|
| `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.19.md` | `77003def2c254664283921788584f674391be3c56371b5a09b6689b5d411f22d` | 218230 |
| `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.19.md` | `5bd86a00c8f0a9f91542e9a9a4cc756c84279fdec926125e0d28ed61618998d6` | 10934 |
| `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-16_R10.19.md` | `60691e9365c6d98775d16da31e85cb6be559af4a3dda65cf321317148139278d` | 8728 |
| `PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_HELPER_UNIT_NAMES_FEASIBILITY_TASK_BRIEF_DRAFT_01.md` | `5414d7fb6b680aed6380e03b76225c935ba44a2096bdb7385503a66ee64af8a3` | 5727 |
| `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_AND_CONSTRAINTS_DRAFT_02.md` | `cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165` | 24340 |
| `PI_SHADOW_V3_R10.19_README.md` | `ce65978e0e5c784c215af67181d86e104a9586e128296e9aab0893dcf8575b82` | 1841 |

The R10.19 manifest file itself has SHA-256 `03de2ba84b866a2e54036a71c499bd816678fe6827ca1fbaae566f8bcc442399`. In the R10.20 task text the "Reversible Unit-Name Mapping Feasibility Draft 0.2" is the baseline file named `…FEASIBILITY_AND_CONSTRAINTS_DRAFT_02.md` (`cf78dc70…`), the only such file in the R10.19 manifest.

**45.2 Audit outcome (documentary).** Global Non-Reuse Feasibility Audit Draft 0.1 (`PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_HELPER_UNIT_NAMES_FEASIBILITY_AUDIT_DRAFT_01.md`, SHA-256 `03432ff8ebb7d33aafebd054292460c5ee65c9c624ffebcb5b19c208234c3570`) and Draft 0.2 (`…AUDIT_DRAFT_02.md`, SHA-256 `6d70a9761322ab1ce19d20428149d411164b4284f9647f5f54099b51bba42b92`, 22,168 bytes) are preserved unchanged. Draft 0.2 is recorded as **internally reviewed**: the documentary correction review result is PASS and the integrity of the uploaded Draft 0.2 (SHA-256) was verified, as stated in the owner task of 2026-12-16 05:33 Europe/Sofia; this is an internal review, not an external audit. The bounded audit is **closed at `NOT PROVEN`**; the verdict is not upgraded to `NOT FEASIBLE`. Source findings are unchanged: no production `launch_id` generator and no trusted helper-only caller were found in the inspected V2/V3 working trees.

**45.3 Owner assessment — `OWNER-REPORTED ASSESSMENT / NOT SOURCE-VERIFIED`.** The owner has no identified production generator or helper-only caller and considers it likely that they do not yet exist because Pi Shadow V3 is still under development. This is an assessment, not proof of global source absence, not a source-verified finding and not an architectural decision.

**45.4 Search closure.** The bounded source search is closed and must not be repeated. No further repositories, hosts, branches, directories or runtime state are to be searched for this purpose. No generator or helper-only caller is invented or assumed. No new persistence mechanism is proposed. The exact missing source is the production `launch_id` generator and the trusted helper-only caller path, if and when implemented.

**45.5 Global non-reuse proof obligation — `OPEN`.** Before any future implementation of this identity path is authorized, its actual producer/caller/consumer lifecycle must demonstrate: (1) a fresh `launch_id` for each attempt; (2) a deterministic and reversible unit-name mapping; (3) permanent non-reuse after materialization, including failed helper-only activations and release/unload (Variant A, §44.1); (4) compatibility with `HD-E2-D04-UNIT-SCOPE-05` Option B (exact wording preserved: no permanent project-level identity history is required for helper-only activations); (5) no unapproved persistence authority; (6) no reliance on random generation alone as proof of global uniqueness. If the accepted constraints cannot be satisfied together, the contradiction is returned for owner decision and is not resolved unilaterally. Nothing in R10.20 satisfies, waives or weakens this obligation.

**45.6 Metadata corrections.**
- *R10.19 installation.* The R10.20 task states that Project-backed installation of R10.19 in the ChatGPT Project is now confirmed. R10.20 records it as owner-reported and not independently verified by the executor. The statements in R10.19 Current State and R10.19 README that R10.19 is "not yet installed" are historical and superseded; those files are preserved unchanged. R10.20 itself is not claimed to be Project-backed: `PROJECT SYNC NOT COMPLETE` for R10.20 until a fresh Project inventory confirms the exact R10.20 files.
- *Header.* The R10.19 Master header still described R10.18 as the current revision, and §0 pointed new chats at the R10.18 Current State. The R10.20 Master header and §0 now name R10.20 and the R10.20 Current State. R10.19 §43 (R10.18) and §44 (R10.19) are retained as historical sections.
- *Manifest name.* R10.19 Current State §1 cited `PI_SHADOW_V3_CONTINUITY_R10.19_SHA256SUMS.txt`; the actual R10.19 manifest is `PI_SHADOW_V3_R10.19_SHA256SUMS.txt`. R10.20 uses `PI_SHADOW_V3_R10.20_SHA256SUMS.txt`.
- *Superseded next action.* §44.4 (run the bounded feasibility audit) was carried out and is closed per §45.2; §45.8 is the current next action.

**45.7 Package and lineage.** The R10.20 package is described in `PI_SHADOW_V3_R10.20_README.md`: the four R10.20 successors (Master, Current State, README, manifest) are new; the seven R10.19 baseline files and audit Drafts 0.1 and 0.2 are inherited byte-for-byte unchanged; `PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_AUDIT_CLOSEOUT_RECORD_DRAFT_01.md` (SHA-256 `d212aa4e4d4cbee1e928f29be617cf14396cf994b92bb1d72cfff157a63b8e07`) is carried as a separate preserved artifact. Its §8 states the staging-time position (R10.20 not yet built) and is superseded by this package; it is not edited.

**45.8 Next action.** Resume only when an actual V3 implementation source exists or a separately approved design task exists. Until then no work on this path is scheduled.

**45.9 Unchanged decisions and gates.** Accepted: HD-E2-09; HD-E2-D04-RUNNING-01; ABORT-02; UNIT-IDENTITY-03 Option A; ORDER-04 Option A; UNIT-SCOPE-05 Option B; OS-level Access Ledger sole-writer; same-writer `recover_uncertain()` responsibility; UID-pool authority scope; Launch Attempt Identity Option A; Alternative 1 + Reading X; Variant A. Open/not approved/not authorized: G0 OPEN; G0-VAL-E2 OPEN; E2-D04 OPEN; D-02.A OPEN; D-02.B / D-02.C / D-01 / D-03 OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED (Draft 03 PROPOSED / NOT INSTALLED); windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D OPEN / NOT PROVEN; G-E and G-F unchanged; unit mechanism, encoding, prefix/suffix, parser and enforcement point OPEN; global non-reuse enforcement without permanent project-level history OPEN / NOT PROVEN.

**45.10 Scope and provenance.** Documentary work only. The Lab operations were limited to reading and writing files under `/tmp/Project` (and scratch files in `/tmp`, removed afterwards) and to read-only `git rev-parse HEAD` / `git status --porcelain` checks confirming that the V3 repository (`d0f4d1581f08df5c54cec14849de086327051f23`, 20 status entries) and the V2 repository (`e56bcb22098434949c0a92e9f97aedfa14408a42`, 0 entries) were unchanged. No new source search for the generator or helper-only caller, no code, configuration, test, build, DB, Access Ledger, journal, systemd, host/runtime, permission or production operation, no new persistence, no commit and no push was performed or is claimed. No economic, runtime or implementation progress is claimed.


------------------------------------------------------------------------

## 46. R10.21 — verification of R10.20 Project installation and continuity metadata correction (2026-12-16)

R10.21 is a documentary successor of R10.20. R10.20 and all earlier revisions remain preserved unchanged. This section records a later verification event after the R10.20 package was created. It does not retroactively alter the historical truth of R10.20's staging-time statements, and it changes no accepted technical decision, gate, authorization, architecture or production policy.

**46.1 Project inventory verification.** After the owner reported that the older files had been archived and the new R10.20 files uploaded, the active ChatGPT Project inventory was enumerated. The inventory contained 18 Project-backed items. The exact four R10.20 continuity files were present as Project-backed files:
- `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.20.md` — Project file ID `file_00000000293c81f4af8e8180b668abde`.
- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.20.md` — Project file ID `file_00000000316482108baf3c570b255ae4`.
- `PI_SHADOW_V3_R10.20_README.md` — Project file ID `file_000000005fb8821084837afecd3e4648`.
- `PI_SHADOW_V3_R10.20_SHA256SUMS.txt` — Project file ID `file_000000004ccc82438bce5f26aba1d9d5`.

**46.2 Exact content integrity.** The four Project-backed files were materialized from those exact Project file IDs into the verification workspace. The three content files matched the SHA-256 values listed in the R10.20 manifest:
- Current State: `e7b12f577716b9a5993535cb7b5892663bd4dc929faa0e324daa622a25a2173f` (11,787 bytes).
- Master: `be0941e6b3910707f47c23e262d35b7da75c14e20793c7e383325a71adecfa10` (227,491 bytes).
- README: `44d80c5e1cb3a39b7fb133e528c7ef38088dcfb0719c4af09f64e224345f204e` (3,555 bytes).
The manifest is not self-listed; its independently computed SHA-256 is `93febfcb122a6df42a37637c80cd4b8b2c60cab5b7310d56864f1c9fd5de7dcc` (1,694 bytes). The four files' Project presence and exact content hashes are therefore **VERIFIED**.

**46.3 Correction of staging-time statements.** R10.20 Current State §5 and R10.20 README §Project installation state that R10.20 Project synchronization was not complete. Those statements were accurate at R10.20 package creation, but became stale after the later owner upload and inventory/hash verification. R10.20 files are not edited. R10.21 supersedes those statements for current continuity: **R10.20 Project installation VERIFIED**. R10.20 Master §45.6 is retained as a historical as-of-creation statement and is not rewritten.

**46.4 Supporting audit artifacts.** The active Project inventory did not contain the three standalone supporting artifacts listed here at the time of the inventory:
- `PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_AUDIT_CLOSEOUT_RECORD_DRAFT_01.md`
- `PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_HELPER_UNIT_NAMES_FEASIBILITY_AUDIT_DRAFT_01.md`
- `PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_HELPER_UNIT_NAMES_FEASIBILITY_AUDIT_DRAFT_02.md`
Their absence from the active Project inventory is **VERIFIED** for that inventory snapshot only. Their archival location or continued availability outside the active Project is **NOT VERIFIED**; do not infer deletion or loss. Preserve their historical hashes and lineage in the R10.20 package/manifest records. Do not recreate, rewrite or replace them merely to fill the Project inventory.

**46.5 Current E2-D04 status — unchanged.** The bounded global non-reuse feasibility audit remains documentarily closed at `NOT PROVEN`, not `NOT FEASIBLE`. The global non-reuse proof obligation remains `OPEN / NOT PROVEN`. The owner assessment remains `OWNER-REPORTED ASSESSMENT / NOT SOURCE-VERIFIED`. The bounded source search remains closed and must not be repeated. The next action remains: resume only when an actual V3 implementation source exists or a separately approved design task exists.

**46.6 Unchanged accepted decisions, gates and authorization.** Variant A remains owner-accepted: a systemd unit name once materialized for any Pi Shadow launch preparation is never reused, including failed helper-only activations and after release/unload. UNIT-SCOPE-05 Option B remains accepted. No new persistence authority, registry, journal, manifest, durable allocator or identity abstraction is authorized. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED; implementation remains NOT AUTHORIZED; production remains NOT APPROVED / NOT AUTHORIZED.

**46.7 Scope and provenance.** This is a documentary continuity correction based on the Project inventory and exact-file hash verification described above. It did not inspect or change Lab runtime, Production, DB, services, systemd, permissions or source code. No code, configuration, test, build, DB, Access Ledger, journal, systemd, host/runtime or production operation, no new persistence, no commit and no push was performed or is claimed. No economic, runtime or implementation progress is claimed.


## 47. R10.22 — verification of R10.21 Project installation (2026-12-16)

R10.22 is a documentary successor of R10.21. R10.21 and every earlier revision remain preserved unchanged. This section records the later Project installation verification of the exact R10.21 continuity set. It corrects only the current Project-sync status; it does not retroactively rewrite the staging-time statements in R10.21, and it changes no accepted technical decision, gate, authorization, architecture or production policy.

**47.1 Project inventory verification.** The active Project inventory was enumerated after the owner confirmed that the R10.21 files had been uploaded. The exact four R10.21 files were present as Project-backed files:
- Current State: `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.21.md` — Project file ID `file_00000000e6e081f48c3b915c27d56eb4`.
- Master: `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.21.md` — Project file ID `file_00000000baf88210a708c2cb3507b937`.
- README: `PI_SHADOW_V3_R10.21_README.md` — Project file ID `file_00000000dc1881f4a6f24418c480ffac`.
- SHA-256 manifest: `PI_SHADOW_V3_R10.21_SHA256SUMS.txt` — Project file ID `file_0000000021008210bf5d29e0de79a81b`.

**47.2 Exact content integrity.** The four Project-backed files were materialized from those exact Project file IDs. The three content files matched the SHA-256 manifest exactly:
- Current State: `9433bc3adb38cffa0f0a6912ac2469c0e2a22478dad34d58ce09bd0696ac1cba` (13,370 bytes).
- Master: `8794ee180774a97571d2481851f77770ccf6321443050b3db58fc8e33e89066d` (232,566 bytes).
- README: `9d3898dc56b598f43d7ce844f6dba2b4fc6cf00840fcb6e34c18da4f41de2c69` (2,915 bytes).
The manifest is not self-listed; its independently computed SHA-256 is `ab705b86af1223abed0df19ad963ab9c9f73471022ffd222cc81ffc15f3075c0` (346 bytes). All three content-file checks passed; the four-file Project presence and content integrity are **VERIFIED**.

**47.3 Correction of staging-time statements.** R10.21 Current State and README state that R10.21 was not yet installed. Those statements were accurate when R10.21 was prepared, but became stale after the later owner upload, Project inventory and exact content-hash verification. R10.21 files are not edited. R10.22 supersedes those staging-time statements for current continuity: **R10.21 Project installation VERIFIED**.

**47.4 Technical status and boundaries unchanged.** E2-D04 remains OPEN; the bounded global non-reuse feasibility audit remains closed at `NOT PROVEN`; the global non-reuse proof obligation remains `OPEN / NOT PROVEN`; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED; implementation remains NOT AUTHORIZED; production remains NOT APPROVED / NOT AUTHORIZED. Variant A and UNIT-SCOPE-05 Option B remain owner-accepted. The bounded source search remains closed and must not be repeated. The next technical action remains unscheduled until an actual V3 implementation source exists or a separately approved design task exists.

**47.5 Scope and provenance.** Documentary continuity update only, based on the exact Project inventory, materialization of the four Project file IDs above, and SHA-256 verification. No Lab/Production/DB/runtime/systemd/permissions operation, code change, test, build, Access Ledger/journal operation, new persistence, commit or push was performed or is claimed. No economic, runtime or implementation progress is claimed.


------------------------------------------------------------------------

## 48. R10.23 — R10.22 Lab verification, Mapping Feasibility Draft 0.4 status and next-phase readiness assessment (2026-12-16)

R10.23 is a documentary successor of R10.22. R10.22 and all earlier revisions remain preserved unchanged. R10.23 changes no accepted decision, gate, authorization, architecture or production policy and claims no economic, runtime or implementation progress.

**48.1 R10.22 verification on Lab — chronological events (not rewritten).** Details, hashes and the manifest output are in `PI_SHADOW_V3_R10.22_LAB_VERIFICATION_RECORD_DRAFT_01.md` (SHA-256 `c1714f8aab81bb0c1091219a5bc1481c630798b99accd17c62ba211c8f292471`).
- *E1 (turn answering the task received 06:52 Europe/Sofia):* no R10.21 or R10.22 file existed on Lab for the executor; Mapping Feasibility Draft 0.3's successor note therefore records R10.22 as `NOT VERIFIED`. That statement was accurate then and is preserved; Draft 0.3 is immutable. The R10.22 files carry a modification time of 2026-12-16 07:00:46 Europe/Sofia.
- *E2 (turn answering the task received 07:01):* the executor first observed `/tmp/Project/R10.22/` and ran the manifest check (three `OK` lines; clock time of that command not recorded).
- *E3 (2026-12-16T05:07:38Z = 07:07:38 +0200, host `lab`):* `sha256sum -c PI_SHADOW_V3_R10.22_SHA256SUMS.txt` in `/tmp/Project/R10.22` gave 3/3 `OK`: Master `291a82c4a91b0fe2c97a1e102447a50aabd00d13c0c95836bae0317b63431c07` (235,912 bytes); Current State `4128d0cb9e4d9d82c40e2e93a0fc6d2d0108ff65b95f49bc0d93fb101717d92e` (13,918 bytes); README `3a2040e842dca55d2657b714d9ad1ec0db1cf8ebc4050da02303fa0859ec7b0d` (2,472 bytes). The manifest (not self-listed) has SHA-256 `6966bac6caa8cbb018e084325488cc988cf711a7f2bd92edd010e3b0d3a99df4` (346 bytes). The folder also holds Mapping Feasibility Draft 0.3 (`836f7bf741ee38e65c6b47039a80a7c792bc098881189f213f6624c7bace5dc8`), which is outside that manifest.
- *Cross-check:* the R10.20 hashes stated in §46.2 equal the executor's own R10.20 files (including the R10.20 manifest, `93febfcb…`). The R10.21 hashes stated in §47.2 cannot be checked by the executor (no R10.21 file on Lab): `NOT VERIFIED` by the executor. Project-backed status in §§46–47 is ChatGPT-Project evidence not inspected by the executor.
- *Not verified:* Project installation of R10.22 and of R10.23.

**48.2 Mapping Feasibility Draft 0.4.** `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_DRAFT_04.md`, SHA-256 `9c556051cc66c253177724a7987832a4a2a2317e9d221ce2128d01241e6864c9` (40,363 bytes; 141 logical lines; 140 CRLF separators; no final newline), status `DOCUMENTARY FEASIBILITY SPECIFICATION / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION`. Predecessor Draft 0.3 is immutable. Two verified corrections: (1) the Option B historical reuse wording is explicitly superseded by Variant A; (2) §10 states that Draft 0.4 records but does not alter or extend Variant A. Status record: `PHASE_1C_0_E2_D04_MAPPING_FEASIBILITY_DRAFT_04_STATUS_RECORD_DRAFT_01.md` (SHA-256 `94d10765b67c3b64bad978e0f74405b9d896e58b6afbcf908ec8eb68ddc27448`). The executor verified the diff; no independent review is claimed.

**48.3 Technical status — preserved exactly.** Global Non-Reuse Audit: `CLOSED — NOT PROVEN` (not repeated; the bounded source search remains closed). Global non-reuse proof obligation: `OPEN / NOT PROVEN`. Variant A / Option B mechanism-level compatibility: `OPEN / NOT PROVEN` (neither compatible nor contradictory shown). E2-D04, G0-VAL-E2 and G0: `OPEN`. D6.6b: `NOT APPROVED`. Implementation: `NOT AUTHORIZED`. Production: `NOT APPROVED / NOT AUTHORIZED`.

**48.4 Next-phase readiness assessment.** Full text: `PHASE_1C_0_E2_D04_NEXT_PHASE_READINESS_ASSESSMENT_DRAFT_01.md` (SHA-256 `a6b60e627f2d6c680c7ac4e769cc147f5ce41726878fc9e82420629c9b73d68d`). Summary: the technical/proof phase (global non-reuse proof obligation, mechanism compatibility, durable anchor) cannot be responsibly bounded now; the single blocking evidence gap is the absence of an actual V3 producer/caller source (the production `launch_id` generator and trusted helper-only caller path). One bounded documentary task is available within the same thread, limited to the five open specification decisions of Draft 0.4 §9 items 1–5, decision-support only, consuming only existing documents; it requires the owner's explicit approval to start and selects nothing. The assessment is not an owner decision and does not recommend starting. Next action in the Current State is unchanged: resume only when an actual V3 implementation source exists or a separately approved design task exists.

**48.5 Documentary observations (nothing rewritten).** R10.22 README says "four R10.22 files" while the Lab folder holds five (Draft 0.3 is the fifth, outside the manifest). R10.22 Current State has two sections numbered 7; the R10.23 Current State renumbers its copy. R10.22 Master and Current State do not mention Draft 0.3 or 0.4; R10.23 records them.

**48.6 Unchanged decisions and gates.** Accepted: HD-E2-09; HD-E2-D04-RUNNING-01; ABORT-02; UNIT-IDENTITY-03 Option A; ORDER-04 Option A; UNIT-SCOPE-05 Option B (exact wording preserved); OS-level Access Ledger sole-writer; same-writer `recover_uncertain()` responsibility; UID-pool authority scope; Launch Attempt Identity Option A; Alternative 1 + Reading X; Variant A. Open / not approved / not authorized: G0, G0-VAL-E2, E2-D04, D-02.A OPEN; D-02.B / D-02.C / D-01 / D-03 OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED (Draft 03 PROPOSED / NOT INSTALLED); windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D OPEN / NOT PROVEN; G-E and G-F unchanged; unit mechanism, encoding, prefix/suffix, parser and enforcement point OPEN.

**48.7 Scope and provenance.** Documentary work only. Lab operations: reading files, computing hashes and writing files under `/tmp/Project` (new folders `DRAFT_03_STAGED`, `DRAFT_04_STAGED`, `R10.23`; scratch files removed). No source search, no code, configuration, test, build, DB, Access Ledger, journal, systemd, host/runtime, permission or production operation, no new persistence, no commit and no push.

## 49. R10.24 --- Production Deployment-Topology Decision Brief Draft 0.3 (2026-12-16)

R10.24 is a documentary successor of R10.23. R10.23 and all earlier revisions remain preserved unchanged. R10.24 changes no accepted decision, gate, authorization, architecture or production policy and claims no economic, runtime or implementation progress.

**49.1 Artifacts (new, all in the R10.24 folder).**
- `PI_SHADOW_V3___Production_Deployment-Topology_Decision_Brief_DRAFT_03.md` --- SHA-256 `d24526adc661a056f1beb1c3aceb6f8b13e847662277111219d7cd4da7ed4aed`, 36,437 bytes. `PROPOSED / NOT APPROVED`; successor of Draft 0.2 (`13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d`, preserved unchanged, historical baseline).
- Change map Draft 0.2 → 0.3: `PI_SHADOW_V3___Topology_Brief_DRAFT_02_TO_03_CHANGE_MAP.md`, SHA-256 `228c226461dbc860cf52a5ff10dce5a0e464ca3d9a5c6a16393f18475e6db6c6`.
- Internal review (one cycle, findings F-1…F-8, all dispositioned): `PI_SHADOW_V3___Topology_Brief_DRAFT_03_INTERNAL_REVIEW.md`, SHA-256 `87d1061ea871567f8f98953954e0a21f9d3685929d9cd8827f70893457298e11`.
- Source inventory and hash manifest: `PI_SHADOW_V3___Topology_Brief_DRAFT_03_SOURCE_INVENTORY.md` `f2f04f6057219db431720210418b63bc3239638125833f651262a8920baf9b19`; `PI_SHADOW_V3___Topology_Brief_DRAFT_03_SOURCE_SHA256SUMS.txt` `a98d3cb97cd39bb687745885f03c3cc7f26ae5a4769ffeb273b6becd90ce4a72`.
- Decision-readiness matrix `e1e447d734cd352ef3aec5cd6ecd63bfbc650a1bd9321123f882a66be05587d5`; dependency graph `64b0dd63db734fa841b172042b4f6e43abdd8e130315da7c48f4e5d72f26742d` (both are extracts of Brief §§6–7).

**49.2 Verification performed (2026-12-16, host `lab`, read-only apart from writing new files under `/tmp/Project/R10.24`).** Draft 0.2 identity (18,573 bytes, 284 lines, LF); R10.22 manifest 3/3 OK; R10.23 manifest 15/15 OK; R10.12 candidate manifest 6/6 OK. The latest versions of the five phase-specific sources are Contract Draft 2.4 (suffix 24), Proposal Draft 0.8, Register Draft 0.60, Human Decision Sheet Draft 0.44 (file suffix 45) and UID Producer/Broker Contract Draft 0.6; no newer file of those families exists, and their hashes equal the Master R10.22 pointers. All five date from R10.12 (2026-12-13) and still carry pre-Variant A reuse wording; this is recorded as a source-age caveat, not edited.

**49.3 Result (decision readiness).** Ready for an owner decision: D-02.A (coordinator lifecycle; options A persistent / B on-demand / C keep OPEN, as framed in Owner Decision Review Draft 0.6; its technical recommendation is C) and the D-01 configuration-source principle (identify an existing V3 authority / dedicated deployment configuration / keep OPEN; no path, key or value). Not ready: D-02.B, D-02.C, D-03 and all D-01 values. Dependency summary: D-01 couples with D-03 through the Ledger parent-directory boundary; D-02.A and D-02.C inform D-03; D-02.B (inferred) precedes D-02.C; D-02.B waits for the open global non-reuse proof obligation and a production generator/caller source. Readiness is not a recommendation and creates no owner decision, identifier, gate or authorization.

**49.4 Next-step pointer.** Active document: Brief Draft 0.3, for owner review. No owner decision is scheduled; the owner may decide D-02.A and/or the D-01 principle, or keep them OPEN. The technical/proof phase of the unit-name thread is unchanged: it resumes only when an actual V3 implementation source exists or a separately approved design task exists. Implementation and production remain unauthorized.

**49.5 Unchanged.** Global Non-Reuse Audit `CLOSED — NOT PROVEN` (not repeated); proof obligation `OPEN / NOT PROVEN`; Variant A / Option B mechanism compatibility `OPEN / NOT PROVEN`; owner assessment `OWNER-REPORTED ASSESSMENT / NOT SOURCE-VERIFIED`; Mapping Feasibility Draft 0.4 `NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION`. Accepted: HD-E2-09; RUNNING-01; ABORT-02; UNIT-IDENTITY-03 Option A; ORDER-04 Option A; UNIT-SCOPE-05 Option B (exact wording; final sentence superseded by Variant A); OS-level Access Ledger sole-writer; same-writer `recover_uncertain()` responsibility; UID-pool authority scope; Option A; Alternative 1 + Reading X; Variant A. Open / not approved / not authorized: G0, G0-VAL-E2, E2-D04, D-02.A OPEN; D-02.B / D-02.C / D-01 / D-03 OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED (Draft 03 PROPOSED / NOT INSTALLED); windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable; G-D OPEN / NOT PROVEN; G-E and G-F unchanged; unit mechanism, encoding, prefix/suffix, parser and enforcement point OPEN.

**49.6 Not verified.** Project installation of R10.23 and R10.24 (the executor has no access to the ChatGPT Project inventory). The R10.21 hashes (§47.2) remain not checkable by the executor.

**49.7 Scope and provenance.** Documentary work only. Lab operations: reading and hashing files under `/tmp/Project`, writing new files under `/tmp/Project/R10.24`, one single-line read of an untracked research file during review (disclosed in the internal review, F-2; not used as a citation). No source search, no repository search, no code, configuration, test, build, DB, Access Ledger, journal, systemd, host/runtime, permission or production operation, no new persistence, no commit and no push.

## 50. R10.25 --- Owner direction: D-02.A and D-01 KEEP OPEN (2026-12-16)

R10.25 is a documentary successor of R10.24. R10.24, Brief Draft 0.3 and all earlier revisions remain preserved unchanged. R10.25 changes no accepted decision, gate, authorization, architecture or production policy and claims no economic, runtime or implementation progress.

**50.1 Record.** `PHASE_1C_0_E2_D04_OWNER_DECISION_RECORD_D02A_D01_KEEP_OPEN_2026-12-16_R10.25.md`, SHA-256 `4b6271937178b2dae6c0f2d81f5eb28c102cfa1e0442806302c492416e182476`, 8,446 bytes (CRLF, no final newline). It records, with the owner's wording quoted verbatim, that the owner accepted the technical recommendation presented in the Owner Review of Brief Draft 0.3 and selected **Option C --- KEEP OPEN** for **D-02.A** (coordinator lifecycle) and for **D-01** (configuration-source principle). This is an explicit owner decision to defer selection, not technical acceptance of either architecture. No decision identifier was assigned: the repository holds no owner-decision register, the HD-E2 sheet carries no D-01/D-02 identifiers, and the established convention (Owner Decision Record R10.19; §§40–42) assigns none unless an existing accepted convention requires it.

**50.2 Status.** D-02.A: OPEN (Option C). D-01: OPEN (Option C), coupled to D-03. D-02.B, D-02.C and D-03: OPEN, not ready for an owner decision. D-01 concrete values: not ready. The Brief Draft 0.3 §10 prerequisite (D-01, D-02 and D-03 each recorded as accepted owner decisions before a path-specific permissions review) remains unmet. The owner may reopen D-02.A or D-01 at any time.

**50.3 Next-step pointer.** No owner decision is awaiting a response. No next single task is scheduled. The technical/proof phase of the unit-name thread resumes only when an actual V3 implementation source exists or a separately approved design task exists. The Brief §8 agenda is closed by these directions; §49.4 is superseded for the active-document pointer.

**50.4 Unchanged.** Global Non-Reuse Audit `CLOSED — NOT PROVEN` (not repeated); proof obligation `OPEN / NOT PROVEN`; Variant A / Option B mechanism compatibility `OPEN / NOT PROVEN`; Mapping Feasibility Draft 0.4 `NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION`. All accepted decisions in §49.5 unchanged. G0, G0-VAL-E2, E2-D04 OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED (Draft 03 PROPOSED / NOT INSTALLED); implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED; unit mechanism, encoding, prefix/suffix, parser and enforcement point OPEN.

**50.5 Not verified.** Project installation of R10.23, R10.24 and R10.25 (no access to the ChatGPT Project inventory).

**50.6 Scope and provenance.** Documentary work only. Lab operations: reading and hashing files under `/tmp/Project`, listing repository folder names and `git status` read-only to confirm the recording convention, writing new files under `/tmp/Project/R10.25`. No source search, no code, configuration, test, build, DB, Access Ledger, journal, systemd, host/runtime, permission or production operation, no new persistence, no commit and no push. Proposed commit scope (not executed): none in the V3 repository; the continuity files are Project/Lab documents outside the repository.
