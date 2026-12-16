# Phase 1C-0 — VERIFY-AT-LEASE E2 Consolidated Design Consistency Review (DRAFT 0.2)

**Статус:** DOCUMENT CONSISTENCY REVIEW — NOT APPROVAL.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **D6.6b:** NOT APPROVED.  
**Review target:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`.  
**Compared documents:** `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_05.md`; `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_01.md`; prior `PHASE_1C_0_VERIFY_AT_LEASE_E2_INDEPENDENT_REVIEW_DRAFT_01.md`.  
**Method/boundary:** documentary cross-check of the current Project copies. No Lab/DB/runtime inventory, commands, tests, code changes or operational actions were performed. No OPEN status is changed and no execution authority is granted.

---

## 1. Executive conclusion

The consolidated E2 G0 Design Specification Draft 0.1 is consistent with the key boundaries recorded in Register Draft 0.5 and Human Decision Sheet Draft 0.1:

- E2 is a proposed G0 read-only design criterion; it is not implementation evidence or an executable test protocol.
- Declared scope and actual coverage are distinct; mandatory classes derive only from an explicitly approved declared scope.
- The six result classes remain proposed, not accepted policy.
- E2 observation/result is separate from downstream disposition/action; E2 does not perform lifecycle or Access Ledger transitions.
- Access Ledger remains the exclusivity source of truth.
- E2 does not prove holder termination and does not replace BL-1/BL-2 recovery.
- E2 attribution uncertainty is not silently mapped to R16 or D6E attribution classes.
- E3(b) and AW-4 remain separate G1/G2 evidence, not G0 prerequisites.

The earlier Independent Review Draft 0.1 findings F-01…F-05 are materially reflected in the consolidated specification. The current review therefore does not recommend another E2 specification consolidation. It identifies the remaining decision/design dependencies below. **This review does not close E2-D01…D12, the three cross-cutting items, G0-VAL-E2 or G0.**

## 2. Cross-document consistency matrix

| Area | Design Spec Draft 0.1 | Register Draft 0.5 / Human Sheet Draft 0.1 | Review result |
|---|---|---|---|
| Canonical E2 source | One consolidated E2 design source | Register §2.2 points to the same file; Human Sheet names it as primary design source | ALIGNED |
| Read-only authority | E2 produces observations/results only; no ledger/lifecycle actions | F-01 and HD-E2-06 preserve separate downstream authority | ALIGNED; owner remains OPEN |
| Evidence separation | Observation/result evidence separate from disposition/action evidence | F-02 and HD-E2-07 require separate records/contracts | ALIGNED; schema/persistence/owners remain OPEN |
| Mandatory class set | Only from explicitly approved declared scope; pending signals/timers remain E2-D07 | F-03 and HD-E2-01/02 preserve the decision boundary | ALIGNED |
| Six result classes | Six proposed classifications; no accepted operational policy | Register lists the same six; Human Sheet asks for residual/attribution risk acceptance | ALIGNED AS PROPOSAL |
| Overall aggregation | Explicitly OPEN; no precedence or tie-break | Register cross-cutting item and HD-E2-05 retain it as OPEN | ALIGNED; acceptance path still requires a complete proposal and human decision |
| Declared scope / actual coverage | Separate, recorded and compared | Register E2-D01…D03/D11 and HD-E2-02 require inventory-dependent scope acceptance | ALIGNED |
| BL/D6E/R16 boundary | No holder-termination proof or automatic attribution mapping | Register and Human Sheet preserve those exclusions | ALIGNED |
| Root/M2 | Exclusion and residual risk remain subject to G0-JA | HD-E2-08 and Register G0-JA leave human acceptance OPEN | ALIGNED |
| G1/G2 evidence | E3(b)/AW-4 separate from G0 design | Register classifies them as non-G0 prerequisites | ALIGNED |

## 3. Findings and remaining work

### CR-01 — No material contradiction found in the canonical E2 design

**Result:** PASS — DOCUMENT CONSISTENCY ONLY.

The canonical specification carries forward F-01, F-02 and F-03 and preserves the more complete source-derived mount/memory boundary from F-04. It also resolves the source-of-truth duplication concern in F-05 by making the consolidated specification the single current E2 design source. The older Surface Specification Draft 0.3 and Design Contract Draft 0.1 remain lineage, not parallel current specifications.

This finding is not implementation verification, operational safety proof or human acceptance.

### CR-02 — E2-D01…D03 and D11 require a declared-scope evidence package before HD-E2-02

**Status:** OPEN — INVENTORY-DEPENDENT.

The documents correctly do not invent exact Lab paths, mount traversal, namespaces, procfs views, IPC/socket visibility or observer privileges. The Human Decision Sheet correctly makes HD-E2-02 dependent on a separately authorized read-only inventory.

Required documentary output before the human scope decision:
- exact candidate path and mount inventory, with explicit exclusions;
- relevant PID/procfs, mount, IPC/socket and memory-backed namespace views;
- observer visibility and permission limitations;
- declared-scope versus achievable-coverage comparison;
- unresolved gaps and residual risk.

No inventory is authorized by this review. Without the required facts, the exact declared scope must remain OPEN and must not be described as established.

### CR-03 — E2-D04…D06 and D08 need concrete per-class design proposals

**Status:** OPEN — DESIGN WORK.

The canonical specification provides the shared per-class contract but intentionally does not invent enumeration methods. The Human Decision Sheet correctly classifies these as technical/documentary work, not choices for the human to make at command/library level.

Required proposals:
- process enumeration/snapshot, RUID/EUID/SUID relation, completeness and race boundary;
- per-type observation/ownership/visibility contracts for memfd, POSIX/SysV IPC, AF_UNIX pathname/abstract sockets and message queues;
- `at`, `cron` and transient systemd subtype/ownership/unfinished semantics;
- permission, visibility and race failure taxonomy, including how each prevents a CLEAN result.

Each proposal must state what is source-derived, what is a proposed method, what remains unobservable, and what cannot be claimed. Do not select tools or claim Lab capability without evidence.

### CR-04 — HD-E2-05 requires a complete aggregation proposal before decision

**Status:** OPEN — DESIGN THEN HUMAN DECISION.

The specification correctly refuses to invent precedence, tie-breaks or a silent CLEAN fallback. Register Draft 0.5 and Human Decision Sheet Draft 0.1 both keep overall aggregation OPEN.

Before HD-E2-05 can be decided, a proposal must enumerate the possible simultaneous per-class outcomes and define deterministic overall-result behavior, including conflicts, incomplete visibility, attribution uncertainty and residual findings. It must not collapse E2 attribution into D6E/R16 classes. The proposal must be independently reviewed before human acceptance.

### CR-05 — HD-E2-03 and E2-D10 require an attribution evidence model

**Status:** OPEN — DESIGN THEN HUMAN RISK DECISION.

The six result labels alone do not define the evidence threshold for attributing an object to the target UID or distinguishing residual from legitimate/system objects. A proposal is still required for:
- positive attribution evidence;
- evidence insufficient to attribute or exclude;
- legitimate/system object handling;
- uncertain/conflicting observations;
- fail-closed consequence without inventing a mapping to D6E/R16.

The human decision is acceptance of the policy boundary and residual risk, not selection of implementation details.

### CR-06 — HD-E2-04 / E2-D09 require a measurable completion and cost proposal

**Status:** OPEN — DESIGN / MEASUREMENT PROPOSAL THEN HUMAN DECISION.

`TIMEOUT` exists as a proposed result, but no budget or completion envelope is accepted. A proposal must state the measurement method, workload/scope assumptions, completion criterion, operational-cost dimensions and behavior when the budget is exceeded. No numerical value is inferred here. Any benchmark requiring Lab execution needs separate authorization.

### CR-07 — HD-E2-06/07 require existing-owner and evidence-contract proposals

**Status:** OPEN — DESIGN THEN HUMAN DECISION.

The specification correctly does not invent a lifecycle owner or persistence location. Before the human decisions:
- identify the existing component/owner that enforces non-clean disposition without giving E2 lifecycle authority or creating a parallel exclusivity source of truth;
- propose separate E2 observation and downstream disposition/action evidence records;
- define linkage, schema/version, persistence, retention/integrity boundary, owner and independent reviewer.

No new component, table or source of truth is recommended absent proof that an existing capability cannot meet the contract.

### CR-08 — HD-E2-08 / G0-JA remains an explicit human boundary decision

**Status:** OPEN — HUMAN DECISION.

Root/M2 exclusion and the absence of GP3/TD-2 prevention guarantees are stated consistently. They are not technical capabilities. The residual-risk boundary still requires explicit human acceptance; this review cannot accept it.

## 4. Decision dependency map

| Dependency | Required next output | Then |
|---|---|---|
| E2-D04…D06, D08 | Source-grounded per-class design proposals | Independent review |
| E2-D09 | Completion/budget/measurement proposal | Independent review, then HD-E2-04 |
| E2-D10 | Attribution evidence and classification proposal | Independent review, then HD-E2-03 |
| Cross-cutting aggregation | Complete outcome-combination and precedence proposal | Independent review, then HD-E2-05 |
| Cross-cutting evidence | Separate observation/disposition evidence contract | Independent review, then HD-E2-07 |
| Cross-cutting authority | Existing-owner responsibility proposal | Independent review, then HD-E2-06 |
| E2-D01…D03, D11 | Separately authorized read-only inventory and coverage report | Independent review, then HD-E2-02 |
| E2-D07 | Scope options with observability consequences | HD-E2-01 |
| E2-D12 / G0-JA | Exact exclusion and residual-risk wording | HD-E2-08 |

HD-E2-01…08 remain OPEN until individually recorded. A blank worksheet is not acceptance. Conditional acceptance, if proposed, must follow the M2 §2б record requirements; no conditional decision is created by this review.

## 5. Corrected next documentary step

The next step is **not** another rewrite of the E2 design specification. It is to prepare the missing source-grounded design proposals in a controlled order, starting with the per-class contracts (E2-D04…D06 and D08), while keeping inventory-dependent facts separate.

The register should point to:
1. the consolidated E2 G0 Design Specification Draft 0.1 as the sole current design source;
2. this Consistency Review Draft 0.2 as the current cross-document review;
3. the Human Decision Sheet Draft 0.1 as the human decision worksheet.

The previous Independent Review Draft 0.1 remains historical review lineage for the consolidation findings F-01…F-05.

## 6. Status and prohibitions

- G0 remains OPEN.
- G0-VAL-E2 remains OPEN.
- E2-D01…D12 and all three cross-cutting items remain OPEN.
- HD-E2-01…HD-E2-08 remain OPEN.
- D6.6b remains NOT APPROVED.
- No E2 operational policy is accepted; no G0 closure or runtime proof is claimed.
- No Claude execution, Lab inventory, sandbox implementation, commands, tests, DB/ledger/runtime changes, permission/mount/systemd/root actions, Production, commit/push or Phase 1C-1 is authorized.
- E3(b), AW-4 and all other G1/G2 evidence remain separately authorized future work, not G0 prerequisites.

**Conclusion:** The current E2 documents are internally and cross-document consistent at the design-boundary level. The remaining blockers are unresolved design proposals, inventory-dependent scope facts and explicit human decisions—not a need to create another parallel E2 specification. This review changes no status and grants no execution authority.
