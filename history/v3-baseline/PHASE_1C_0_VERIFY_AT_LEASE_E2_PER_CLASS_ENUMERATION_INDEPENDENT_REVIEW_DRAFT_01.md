# Phase 1C-0 — VERIFY-AT-LEASE E2 Per-Class Enumeration & Failure Contract
## Independent Document Review (DRAFT 0.1)

**Статус:** INDEPENDENT DOCUMENT REVIEW — NOT APPROVAL.  
**Review target:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_01.md`.  
**Compared sources:** canonical `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`; `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_01.md`; current `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_07.md`; `PHASE_1C_0_VERIFY_AT_LEASE_E2_CONSISTENCY_REVIEW_DRAFT_02.md`.

**Boundary:** documentary review only. No Lab/DB/runtime inventory, commands, tests, code execution or operational actions. No human decision or OPEN status is changed.

---

## 1. Executive conclusion

Draft 0.1 follows the correct design boundaries and substantially answers the prior Consistency Review requirement for source-grounded per-class proposals covering E2-D04…D06 and D08. Four concrete corrections are required before acceptance review:

1. §8 reverses the declared-scope/actual-coverage condition for `CLEAN_WITHIN_DECLARED_SCOPE`.
2. §3 does not clearly distinguish completeness/race observations from the per-class result vocabulary.
3. E2-D04 does not explicitly state the limitation for a process that appears and exits entirely between observations without becoming visible to the approved method.
4. E2-D05 does not explicitly separate namespace visibility/scope from proof of target-UID ownership or relation.

These are documentary findings. They do not establish any Lab visibility, method or capability.

## 2. Findings

### PC-01 — Reversed coverage condition in CLEAN mapping
**Severity:** MATERIAL — MUST CORRECT.

Draft 0.1 §8 says CLEAN may result when “declared scope covers actual coverage.” This only establishes that observed coverage is contained within the declared scope; it does not establish that all mandatory declared-scope items were checked.

The canonical E2 Design Specification requires declared scope and actual coverage to be compared and prohibits CLEAN when a mandatory part of declared scope is not visible or checked to completion (§5 and §7.1). The Draft 0.1 wording can therefore be read as permitting partial coverage to satisfy CLEAN.

**Required correction:** actual coverage must cover every mandatory item in the approved declared scope, with no mandatory scope gap, unresolved race or visibility gap. This must not permit actual coverage to silently expand declared scope.

**Draft 0.2 disposition:** corrected in §8.

### PC-02 — Per-class result fields have overlapping vocabularies
**Severity:** MATERIAL — MUST CLARIFY.

Draft 0.1 §3 proposes `completeness_result` (COMPLETE / INCOMPLETE / NOT OBSERVABLE), `race_result` (STABLE / CHANGED / UNRESOLVED), and `class_result`. §7.2 separately proposes `COMPLETE_NO_FINDING`, `COMPLETE_WITH_FINDING`, `INCOMPLETE`, `NOT_OBSERVABLE`, `RACE_UNRESOLVED`. The document does not say clearly whether the first two are independent observation dimensions or competing class-result vocabularies, nor how they relate to `class_result`.

Defining a mapping now would exceed the proposal’s authority because the vocabulary remains proposed.

**Required correction:** distinguish completeness/race as independent observations from the single proposed per-class `class_result`; keep the derivation/mapping rule OPEN pending review and acceptance.

**Draft 0.2 disposition:** clarified in §3 without introducing a mapping rule.

### PC-03 — Process enumeration temporal completeness boundary
**Severity:** MATERIAL — MUST MAKE LIMITATION EXPLICIT.

Draft 0.1 correctly rejects an atomic host-wide snapshot claim and says repeated scans do not prove completeness. It does not explicitly state the limitation for a process that starts and exits entirely between observations and is never visible to the approved enumeration method. Without this boundary, COMPLETE may be interpreted more broadly than the proposed non-atomic observation supports.

**Required correction:** completeness is bounded by the accepted procfs/PID view, method and observation semantics. It is not an atomic or continuous-time guarantee and does not prove detection of every transient process. If an unresolved race could hide a target-UID process in mandatory scope, CLEAN is not permitted.

**Draft 0.2 disposition:** limitation added to §4.3; exact acceptable temporal boundary remains a design/review item. No method is selected.

### PC-04 — Namespace visibility is not, by itself, target-UID attribution
**Severity:** MATERIAL — MUST CLARIFY.

Draft 0.1 §5.2 lists `namespace relation` alongside owner UID, creator UID and process reference as a possible target relation. Namespace membership may establish the visibility domain or scope in which an object is observed, but does not by itself prove that the object is owned by or attributable to the target UID.

**Required correction:** separate namespace visibility/scope from evidence establishing target-UID relation. Any subtype-specific relation must be supported by explicit evidence and remain subject to E2-D10.

**Draft 0.2 disposition:** clarified in §5.2.

## 3. Alignment review

### Canonical E2 Design Specification
The proposal preserves read-only observation authority; source-derived process scope and RUID/EUID/SUID relation; distinct per-subtype IPC/socket/memory and scheduler contracts; declared scope versus actual coverage; no CLEAN on mandatory visibility/completeness/race gaps; no holder-termination inference; no Access Ledger or UID lifecycle authority; no automatic mapping to D6E/R16; and no invented Lab-specific paths, namespaces, privileges or methods.

No change to the canonical E2 specification is indicated.

### Human Decision Sheet
The proposal correctly treats E2-D04…D06 and D08 as documentary/technical design work rather than human choices about commands or libraries. It does not pre-empt HD-E2-01…08, especially inventory-dependent scope acceptance, attribution/residual-risk acceptance, overall-result aggregation, downstream lifecycle authority, or evidence schema/persistence/ownership. No human decision is made or implied.

### Register Draft 0.7
The proposal remains a supplement to the canonical E2 Design Specification, not a parallel specification. It addresses only E2-D04…D06 and D08 and closes no E2-D row or cross-cutting item. The related-document reference is updated to current Register Draft 0.7 in the corrected proposal.

## 4. Items correctly left OPEN

Exact PID/procfs, mount, IPC, socket and manager namespace inventory; exact paths, subtypes and Lab visibility; concrete commands/APIs/libraries/implementation; pending signals/timers (E2-D07); timeout/completion/retry budget (E2-D09); attribution thresholds and legitimate/system object policy (E2-D10); privileges/observer contract (E2-D11); overall-result precedence/aggregation; evidence schema, persistence, retention/integrity and reviewer; downstream lifecycle owner; and human risk acceptance remain OPEN.

## 5. Review disposition

**Draft 0.1:** NOT READY for acceptance without PC-01…PC-04 corrections.

**Draft 0.2:** incorporates the four documentary corrections. It remains a corrected proposal, not an approved design, and requires focused independent re-review of PC-01…PC-04 before being treated as `DOCUMENTED FOR REVIEW`.

No E2-D item is closed by this report. G0-VAL-E2 remains OPEN; G0 remains OPEN; D6.6b remains NOT APPROVED.

No Claude execution, Lab inventory, sandbox implementation, E2/E3(b), AW-4, commands, tests, DB/ledger/runtime changes, permission/mount/systemd/root actions, Production, commit/push or Phase 1C-1 is authorized.
