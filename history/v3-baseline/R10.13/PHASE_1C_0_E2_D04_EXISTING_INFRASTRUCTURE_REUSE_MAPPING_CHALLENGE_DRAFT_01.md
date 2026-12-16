# PHASE 1C-0 / E2-D04
# Existing Infrastructure Reuse Mapping to V3 Contracts — Architectural Challenge, Draft 0.1

**Document:** Challenge Draft 0.1 — independent critical review of `Existing Infrastructure Reuse Mapping to V3 Contracts — Draft 0.1`  
**Review date:** 2026-12-14  
**Execution scope:** DOCUMENTS ONLY  
**Status:** PROPOSED / NOT APPROVED — review record, not an owner decision  
**Independence disclosure:** this is an internal team review, not an external audit. Claude authored the Existing Infrastructure Reuse Assessment Draft 0.1 that the mapping relies on, co-authored most other inputs, and earlier produced a first review of the same mapping and a corrected Mapping Draft 0.2. Findings below are re-derived from the source text; the overlap with the earlier review is expected and is not independent confirmation.

---

## 1. Review scope and exact input identities

**Target.** `Existing Infrastructure Reuse Mapping to V3 Contracts — Draft 0.1` (ChatGPT). Available to this review only as pasted text; no file and no SHA-256 exist. Section numbers and quotations below refer to that text. It was not reconstructed from memory.

| # | Source | Identity | Status |
|---|---|---|---|
| 1 | Existing Infrastructure Reuse Assessment Draft 0.1 | SHA-256 `91dfee3627d50eab1a2cb976efa46f2c6e9cbf5285b9cb2e68d7bf1eff3f6250` | read on Lab, matches |
| 2 | Mapping Draft 0.1 | pasted text | no hash |
| 3 | Master Continuity R10.13 | `dded0835cc03b1ae3cc53c823ee8b43e8d41d3253db57a153d92c9dfc14cba7c` | read on Lab, matches |
| 4 | Access Ledger Launch-Writer Integration Contract Draft 2.4 | `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3` | read on Lab (R10.12), matches |
| 5 | Production V3 Integration Design Proposal Draft 0.8 | `afd3024c44c37eb5f389aa7c7802d39b822a6983cd1a4c0c13ba42986950d4cc` (38,445 B), R10.12 folder | read on Lab; no expected hash was supplied, so identity is recorded, not matched |
| 6 | UID-Pool Authority Technical Feasibility Proposal Draft 0.3 | `adb7003f05266c1d850c117802b594b73d4e2890d81371eb8ca87dc290779f4a` | Claude working copy only; not on Lab |
| 7 | Coordinator Lifecycle Feasibility Adjudication Draft 0.2 | `425c03bd9e85e9eda22e96aebb6a4144dcfea2e9d3f01eb15d7a3e58d117c63d` | Claude working copy only; not on Lab |
| 8 | Minimum Capability Boundary and Dependency Map Draft 0.3 | `628a51dc83235cf90cc4be346becd3a0cdb74b8bf2ad142747a0064c4b36e3ea` | read on Lab, matches |
| 9 | Coordinator Topology Owner Decision Review Draft 0.6 | `111cf9aeaa542edaab26112a53977ed2cb626ebb3c8fe5a7f56eacabdf491f90` | read on Lab, matches |
| 10 | C1 OS Authorization Boundary Audit Draft 0.1 | `72909ab7234382e7079af1052b5f816dd351ad4b946b305f66acc1f781a5c53d` | read on Lab, matches |

No source was unavailable. Brief Draft 0.2 is not on the required list; where its classification is needed it is cited through Owner Decision Review Draft 0.6 §4. Only document reads were performed. No Lab, V2, DB, OS or Production inspection, no command that changes state, no tests.

---

## 2. Executive verdict

**`PASS WITH FINDINGS`** — six MATERIAL findings, eight MINOR findings, and two self-findings concerning Claude's own earlier documents.

The mapping's direction is supported by authority: Master R10.13 §1 states that V2 is "a legacy/shared runtime and source of lessons, not an architecture to copy automatically", and the owner confirmed (Master closeout R7.7) that UID identity/provisioning and trusted launcher capability "must be V3-owned, not sourced from V2". The mapping's separations (dashboard not an intake, validators do not authenticate, OS primitives as candidates only, no second store, accepted boundaries preserved) are largely sound. Its defects are overstatement: an unsourced owner basis for the collector exception, a blanket label that exceeds the evidence, and several wordings that silently settle things the authority documents leave open.

---

## 3. Material findings

**CH-M1 — Collector exception has no recorded authority and is over-labelled.**
- Where: §1 item 1 ("the only explicitly accepted candidate for reuse, based on the owner's confirmation that they are clean"); §4.1 heading "Collectors — REUSABLE, SCOPED" and "The owner's confirmation that these collectors are clean is the basis for this exception"; §11 "V2 collectors as scoped reuse exception | RECOMMENDED".
- Classification: MATERIAL.
- Why: no source in the required list records an owner statement about collectors being clean or any V2 reuse exception. Master R10.13 mentions V2 nine times; none concerns collectors (lines 42, 875, 1366, 1378–1379, 1386, 1410, 1935, 2760). Where it addresses V2 it points the other way (line 42; lines 1378–1379: "do not treat V2 findings as V3 implementation evidence"; line 1386). The Assessment did not evaluate collector code, data contracts or output quality. "Explicitly accepted" implies a recorded decision; "REUSABLE" contradicts the mapping's own §3 last sentence ("A component does not become REUSABLE merely because it is active in V2") and the Assessment's lack of any collector evidence. The owner statement may exist outside the supplied documents; if so it should be cited, not assumed.
- Correction: replace "explicitly accepted" with "proposed"; label the evidence class `NOT VERIFIED`; state that the basis is an owner statement made outside the supplied source documents and not recorded in Master R10.13; if the owner confirms it, record that decision in the authority documents.
- Source: Master R10.13 lines 42, 1378–1379, 1386, 2760; Assessment §§3–4, §11.

**CH-M2 — Collector runtime evidence is overstated; collector scope is undefined; the exception conflicts with the exclusion of V2 infrastructure.**
- Where: §4.1 "The current infrastructure assessment also observed collector services running and recorded collector progress in the Lab journals."
- Classification: MATERIAL.
- Why:
  1. The Assessment sampled journal progress only for `pishadow-collector.service` (and the non-collector discovery/observation/shadow-collector services). `collector-5m`, `liquidations-ws` and `quotes-ws` are marked "not sampled" (Assessment §3 table). "Collector services … recorded collector progress" generalizes one sampled unit.
  2. "Collectors" is not defined. The Assessment's running set includes `shadow-collector`, which handles shadow trades and approved-evidence lookups (Assessment §3; log line about `approved_evidence_id`), and V3 already has its own collector (Master R10.13 lines 1935–1936, 2673–2678; Draft 0.8 line 33).
  3. The exclusion list in §4.1 forbids importing V2 heartbeat or queue behavior, yet the Assessment §4 records that the collector entry point `collector_runner.py` references the V2 heartbeat helper (grep count 7). Reusing collector processes would therefore import part of the excluded infrastructure. Whether the intent is reuse of collector processes, code, or only consumption of their outputs is not stated.
  4. Observation of a running service says nothing about "scientific validity of collected data", which the mapping correctly disclaims but does not carry into the status table.
- Correction: restrict the sentence to the unit actually sampled; add an enumeration requirement ("collectors" must be named); state explicitly whether process reuse or output consumption is intended and that reuse of any process that depends on V2 heartbeat/DB infrastructure is outside the exception until resolved.
- Source: Assessment §§3, 4 (collector rows; heartbeat importers); Master R10.13 lines 1935–1936.

**CH-M3 — The evidence/policy distinction is missing, so "DO NOT REUSE" is applied against its own definition.**
- Where: §3 table "DO NOT REUSE — Known mismatch with V3 responsibility or unacceptable inherited assumptions"; §4.2 rows for PostgreSQL work queues, `queue_guard.py`, V2 heartbeat helper; §6.4 rows "V2 heartbeat implementation | DO NOT REUSE", "V2 queue/worker lifecycle | DO NOT REUSE".
- Classification: MATERIAL.
- Why: for these rows the cited evidence is that behavior was "not demonstrated" or "not verified" (the mapping's own §2 and §4.2). That is absence of evidence of suitability and lack of runtime/failure testing, not a known mismatch or a defect. The Assessment classified the queue claim pattern, `queue_guard`-style exhaustion handling and heartbeat/stall semantics `ADAPTABLE` (patterns), not `INCOMPATIBLE`; the mapping reverses that without new evidence and without saying it is doing so. The authority supports a narrower rule ("not an architecture to copy automatically", Master R10.13 line 42; V2 findings are not V3 implementation evidence, line 1379), not a blanket prohibition. The mapping does state "This is not a claim that every V2 component is defective"; the labels contradict that sentence.
- Correction: separate two layers: evidence class (Assessment labels) and policy recommendation (the owner's to adopt). Define "DO NOT REUSE (policy)" as a recommendation not to make the component a V3 dependency, and show the Assessment class beside it. Mark the dashboard as the only row with an evidence-based `INCOMPATIBLE`.
- Source: Assessment §§4, 9, 10; Master R10.13 lines 42, 1378–1379.

**CH-M4 — The Access Ledger is described as accepted authority, silencing a documented three-source classification discrepancy; the E2 invariant is stated without its accepted-scope limit.**
- Where: §6.2 table "Access Ledger | PRESERVE AS ACCEPTED AUTHORITY"; §7 item 2 "Access Ledger remains the accepted launch-record authority within its defined scope"; §7 item 6 "E2 remains read-only."
- Classification: MATERIAL.
- Why: the statement that the Access Ledger is the single scientific launch-authorization source is a Proposal constraint `NOT APPROVED` in Brief Draft 0.2 §2, `OWNER-ACCEPTED` in UID-Pool Draft 0.3 §4 (row "The Access Ledger remains the only scientific launch-authorization source") and in Adjudication Draft 0.2 §3, and is not recorded as owner-accepted in Master R10.13 (Owner Decision Review Draft 0.6 §4 records all three). "Accepted authority" adopts one of the three classifications. For E2, the independent read-only gate is accepted as part of ORDER-04; the wider E2 design is `PROPOSED / NOT APPROVED` in Brief §2 while Adjudication §3 labels the ORDER-04 gate `OWNER-ACCEPTED`; a bare "E2 remains read-only" drops the scope. (The accepted sole-writer and `recover_uncertain()` same-writer requirements are separate and are `OWNER-ACCEPTED`, Contract 2.4 lines 1680–1681, 1729.)
- Correction: replace with "the Access Ledger's role is as defined by its accepted contracts; the documentary classification discrepancy (Brief §2 / UID-Pool §4 / Adjudication §3 / Master) is preserved and not resolved here"; add "within its accepted scope (ORDER-04 gate)" to the E2 invariant.
- Source: Owner Decision Review Draft 0.6 §4; UID-Pool 0.3 §4; Adjudication 0.2 §3 (lines 38–39); Contract 2.4.

**CH-M5 — C2 wording adds exclusivity and mislabels the accepted element; the diagram contradicts its own disclaimer.**
- Where: §6.2 "The UID-pool lease record is the only currently permitted candidate for a pending-attempt anchor, subject to technical proof"; table row "UID-pool lease record as pending-attempt anchor | PROPOSED — NOT PROVEN"; §9 diagram `V2 COLLECTORS → V3 DATA / SCIENTIFIC EVIDENCE CONSUMPTION → TRUSTED LAUNCH INTAKE (C1) → ATTEMPT IDENTITY / CORRELATION (C2) → UID-POOL AUTHORITY (C3) → COORDINATOR` with the sentence "The diagram is a responsibility boundary, not an implementation sequence or approved deployment topology."
- Classification: MATERIAL.
- Why: (1) UID-Pool 0.3 §4 records that a lease record "may serve as the durable pending-attempt anchor only if technically proven" (`OWNER-ACCEPTED`, a conditional permission) and that an existing producer is not assumed; it does not make the lease the only candidate. The Minimum Capability Map 0.3 calls it a "Candidate anchor" and "lease anchor `PROPOSED / NOT PROVEN`". "Only currently permitted candidate" is new exclusivity, an owner-decision-adjacent claim. The accepted element is the conditional permission; the mechanism's proof status is `NOT PROVEN`. The row label should say so. (2) The diagram is a linear chain. It places C2 before C3 while the same document makes the C3 lease record the C2 anchor, so C2 would depend on a later box. It places "scientific evidence consumption" before launch intake with no source. It draws C1, C2 and C3 as separate stages preceding the Coordinator, although Minimum Capability Map 0.3 states that capabilities are not components, ABORT-02 gives the Coordinator the orchestration responsibility, and D-02.A, D-02.B/C and D-03 remain OPEN. A disclaimer sentence does not neutralize an arrow chain that implies a sequence and a component split.
- Correction: replace the exclusivity sentence with "UID-Pool 0.3 §4 accepts, conditionally, that a lease record may serve as the anchor if technically proven; the mechanism is `PROPOSED / NOT PROVEN`; this mapping does not exclude other candidates that satisfy the accepted constraints"; replace the diagram with a dependency list (C2 depends on C3 only if the lease anchor is used) or remove the arrows.
- Source: UID-Pool 0.3 §4 (rows 54–55, 60); Min. Capability Map 0.3 lines 34, 82–90, 278; Owner Decision Review 0.6 §§1, 5.

**CH-M6 — §10 states conditions that behave as gates.**
- Where: §10 item 5 "Keep C2 pending-attempt persistence unresolved until the UID-pool lease-anchor properties are technically proven against the accepted constraints"; item 6 "… unless a real existing OS capability is demonstrated"; closing paragraph "Only after the relevant contracts and technical evidence are sufficient should a narrowly scoped implementation proposal be prepared."
- Classification: MATERIAL.
- Why: "until … proven" and "Only after … sufficient" create a precondition and sequencing rule that no accepted authority document sets, while the existing Brief 0.2 §6 prerequisite concerns only the path-specific permissions review and the Owner Decision Review explicitly "creates no new gate". This is the conditional-deferral pattern previously found and corrected in the Owner Decision Review drafts. Also "Do not run DB queries … as part of this documentary mapping" is an operations statement about the document, not a priority.
- Correction: restate as a recommended work order that is expressly not a gate and does not constrain the owner's ability to decide at any time; move the operations sentence to the non-authorization statement.
- Source: Owner Decision Review 0.6 §3 Option C (line 131); Master R10.13 gates; Adjudication 0.2.

---

## 4. Minor findings

- **CH-m1 — §2 and §6.4 resource ownership.** §2 "Nine loaded V2 services and two timers"; §6.4 row "V2 timers". Of the two timers, `pishadow-v3-exchangeinfo.timer` is V3, and the Assessment table lists ten service units (nine V2 plus the V3 exchangeInfo oneshot). The "nine loaded" count originates in Assessment §1.3 and §3 ("Only nine `pishadow-*` units were loaded") and is imprecise there too (see SF-2). Correction: "ten loaded service units (nine V2 services and the V3 exchangeInfo oneshot) and two timers (one V2, one V3)"; "Lab timers". Source: Assessment §3 table; Master R10.13 lines 1935–1936.
- **CH-m2 — §6.4 row "V2 systemd Restart= configuration".** `Restart=` is an OS facility configured per unit; tying it to V2 contradicts the mapping's own principle that OS facilities are not V2 inheritance. Correction: "systemd `Restart=` configuration on Lab services (platform facility)".
- **CH-m3 — §5 row "systemd service supervision … Potential support for a persistent Coordinator".** Leans toward the persistent lifecycle while D-02.A is OPEN. Correction: "if a persistent lifecycle is ever selected (D-02.A OPEN)". Source: Owner Decision Review 0.6 §1.
- **CH-m4 — §6.3 "V2 account/UID handling | DO NOT REUSE".** There is no V2 UID handling to reuse (Assessment §7: `MISSING`); the label is a category error. Correction: `MISSING` / no existing capability.
- **CH-m5 — §6.1 "V2 worker APIs or queues | DO NOT REUSE".** The Assessment found no V2 worker APIs; the only HTTP interface is the dashboard. Correction: remove "worker APIs" or restate as "no V2 worker request interface exists (Assessment §4)".
- **CH-m6 — Classification vocabulary.** §3 defines six labels; the document also uses `INCOMPATIBLE` (§4.2, once), `DO NOT ADOPT`, `PLATFORM FACT ONLY`, `RETAIN AS V3 MATERIAL — NOT PRODUCTION-CALLED`, `PRESERVE AS ACCEPTED AUTHORITY`, `PROPOSED — NOT PROVEN`, `ADAPTABLE — OS ONLY`, `ADAPTABLE — NOT YET ADOPTED`. The dashboard is `INCOMPATIBLE` in §4.2 and `DO NOT REUSE` in §6.1. Correction: one defined vocabulary, two layers (CH-M3).
- **CH-m7 — Preserved-decision coverage.** §7 omits two items that §3H of this task lists: the OS-level Access Ledger sole-writer requirement (`OWNER-ACCEPTED`) and HD-E2-09 / HD-E2-D04-ABORT-02 as named items (they appear only inside table cells). The §11 status table omits HD-E2-01…08 OPEN and Per-Class Draft 0.12 NOT APPROVED, which earlier reviews required. Correction: add them to §7 and §11.
- **CH-m8 — Source basis.** The mapping cites the Assessment by name and date only, without SHA-256, and does not list the other inputs it depends on (C1 OS Boundary Audit, UID-Pool 0.3, Adjudication 0.2, Master R10.13). Correction: add a source-basis table with SHA-256.

**Self-findings (Claude's own earlier documents)**
- **SF-1 — Mapping Draft 0.2 (Claude), §4.1.** It states that `collector-5m` "reads `/etc/pishadow/db.env`". The Assessment text records only that `/etc/pishadow/db.env` is the DB credentials file; the unit→`EnvironmentFile` binding came from a tool output that is not stored in the Assessment. The statement should be removed or backed by recording that unit evidence in a document. This challenge relies only on the documented heartbeat reference.
- **SF-2 — Assessment Draft 0.1 (Claude), §1.3 and §3.** "Nine loaded V2 services" and "Only nine `pishadow-*` units were loaded" conflict with its own table of ten service units. Correction belongs in a later Assessment version.

---

## 5. Contract and authority consistency matrix

| Item | Mapping Draft 0.1 reference | Authority source | Result |
|---|---|---|---|
| HD-E2-09 (per-invocation UID lease, direct Broker client, no proxy) | §6.3 table only | Master R10.13 lines 146, 453–456 | Preserved by reference; not in §7 list (CH-m7) |
| HD-E2-D04-ABORT-02 (responsibility boundary only) | §6.4 conclusion | Master R10.13 line 147; Adjudication §3 | Consistent |
| UNIT-IDENTITY-03 Option A; UNIT-SCOPE-05 Option B | §7 item 9 | Master R10.13 lines 149–151 | Consistent |
| ORDER-04 Option A — event ordering only | §7 item 8, §5 | Master R10.13 lines 134, 156 | Consistent |
| OS-level Access Ledger sole-writer requirement | not mentioned | Contract 2.4 lines 1680–1681, 1729; Master | Omitted (CH-m7) |
| Same-writer `recover_uncertain()` | §6.4, §7 item 7 | Adjudication §3 line 41; Contract 2.4 | Consistent |
| E2 read-only | §7 item 6 | Brief §2 / Adjudication §3 | Scope limit missing (CH-M4) |
| Broker authorization principal `(unit, InvocationID)` | §7 item 5 | HD-E2-09 | Consistent |
| No second journal, marker or naming registry | §7 item 1, §6.2 | UID-Pool 0.3 §4 row 60; ABORT-02 | Consistent; see CH-M5 on exclusivity |
| Access Ledger classification | §6.2, §7 item 2 | three sources disagree | Silently adopted (CH-M4) |
| Human Approval only production gate | §7 items 11–12 | Master R10.13 lines 71–72 | Consistent |
| D-02.A, E2-D04, G0-VAL-E2, G0 OPEN; D6.6b, production, implementation, pre-start append, Broker §3 | §11 | Master | Consistent; HD-E2-01…08 and Per-Class 0.12 omitted (CH-m7) |
| V2 as legacy, not to copy automatically; UID provisioning V3-owned | §1 | Master R10.13 lines 42, 1386 | Supported; blanket wording exceeds it (CH-M3) |
| Static pool vs `DynamicUser` OPEN | §5, §6.3 | Master R10.13 lines 1376–1377 | Consistent (`NOT VERIFIED`); cite the OPEN status |

---

## 6. Collector-only reuse boundary assessment

| Element | Distinguished in the mapping? | Assessment |
|---|---|---|
| Owner's confirmation that collectors are clean | stated as the basis | Not recorded in any supplied authority; must be cited or marked unsourced (CH-M1) |
| Runtime observation of collector services | stated | Overstated to all collectors; sampled for one unit (CH-M2) |
| Scientific validity of collected data | correctly disclaimed | Not carried into status table |
| Permission to reuse collector code | implied | No decision; scope undefined (CH-M2) |
| Permission to reuse adjacent V2 infrastructure | correctly excluded | Contradicted by collectors' own heartbeat reference (CH-M2) |

The exception must not be widened to queues, retry, heartbeat, database or worker-control infrastructure. The mapping's exclusion list is correct in intent and must be preserved.

## 7. V2 application-layer exclusion assessment

| Distinction | Where it applies |
|---|---|
| Evidence of a defect | None found for queues, `queue_guard`, heartbeat. The dashboard is `INCOMPATIBLE` for C1 on evidence (all-interface listener, no authentication indicators; effective protection `NOT VERIFIED`) |
| Absence of evidence of suitability | Queue claim/expiry, heartbeat DB writes, worker lifecycle |
| Architectural incompatibility | At-least-once re-claim versus external UID/systemd side effects (`INFERENCE` from source); second-store conflict if used as pending-attempt store |
| Lack of runtime/failure testing | Applies to all V2 queue/heartbeat evidence (no DB query, no fault test) |

Judgment: the exclusion as a policy is justified by Master R10.13 §1 and the second-store constraint; it is not justified as "known mismatch" for queues, `queue_guard` and heartbeat. The two-layer correction (CH-M3) fixes this without weakening the policy. Reverse risk: stating "not defective" in prose while labelling "DO NOT REUSE" invites later readers to infer defects that were never found.

## 8. OS facility assessment

Treated as independent platform capabilities (§5 of the mapping): systemd `Restart=` and timers, kernel peer credentials, D-Bus `EXTERNAL`, `DynamicUser=`, subuid/subgid, sudoers/polkit. No row asserts that a generic OS facility already satisfies a V3 requirement; every row is `ADAPTABLE`/`NOT VERIFIED` with "no mechanism selected". Issues: CH-m2 (V2 label on a platform facility), CH-m3 (persistent-lifecycle lean), and the absence of a reference to Master R10.13 lines 1376–1377 ("Static pool versus `DynamicUser` remains OPEN"). No requester principal, transport, unit mechanism or authorization policy is selected. Assessment: PASS with minor findings.

## 9. C1/C2/C3 and Coordinator mapping assessment

- **C1:** preserved correctly: no dashboard reuse; validators retained as V3 material, not production-called, and "do not authenticate a requester"; requester identity, authorization policy and transport remain OPEN; OS primitives are candidates only. No finding beyond CH-m5 and CH-m6.
- **C2:** V2 queue IDs and `claimed_by` tokens are correctly kept as reference only; V2 DB not adopted; the second-store question is left to the owner; request→process→InvocationID correlation is not claimed. Issues: CH-M5 (exclusivity, label), CH-M6 (gate wording).
- **C3:** accepted scope preserved (allocation and lease lifecycle; no Ledger mutation; no scientific authorization); `DynamicUser=` and subuid not assumed to satisfy the contract. Issue: CH-m4 (category error). The wording "or a separately proven existing OS capability" is consistent with Master R10.13 lines 1376–1377 (static pool vs `DynamicUser` OPEN) and with the owner confirmation that provisioning is V3-owned; it should cite them.
- **Coordinator:** the mapping separates systemd supervision (`Restart=`), liveness/stall detection (heartbeat pattern), Coordinator orchestration and reconciliation, UID-pool lifecycle and Ledger mutation, and states that systemd restart is not Coordinator reconciliation. That separation is correct and is the document's strongest section. Issues: CH-m1, CH-m2, CH-M3 (heartbeat label).

## 10. Exact corrections required

1. §1/§4.1/§11: collectors "proposed", evidence class `NOT VERIFIED`, owner-statement basis marked as outside the supplied authority; define "collectors"; restrict the runtime sentence to the sampled unit; state process-reuse versus output-consumption and the heartbeat dependency (CH-M1, CH-M2).
2. §3/§4.2/§6: two-layer classification (evidence class + policy); redefine `DO NOT REUSE (policy)`; show Assessment classes; one vocabulary (CH-M3, CH-m6).
3. §6.2/§7: remove "accepted authority"; record the three-source discrepancy; add the E2 accepted-scope limit (CH-M4).
4. §6.2/§9: remove exclusivity; state the conditional permission and the mechanism's `NOT PROVEN` status; replace the diagram with a dependency list (CH-M5).
5. §10: restate as a non-gate recommended work order (CH-M6).
6. §2/§6.4/§5/§6.1/§6.3: counts and ownership, `Restart=` label, persistent-lifecycle lean, "worker APIs", "V2 account/UID handling" (CH-m1…m5).
7. §7/§11/source basis: add sole-writer, HD-E2-09, ABORT-02, HD-E2-01…08, Per-Class Draft 0.12 and a source-basis table with SHA-256 (CH-m7, CH-m8).
8. Claude's own documents: remove or substantiate the `collector-5m` `EnvironmentFile` statement in Mapping Draft 0.2 §4.1 (SF-1); fix the "nine loaded" count in a later Assessment version (SF-2). Neither was edited by this review.

Mapping Draft 0.2 (created earlier by Claude) already addresses CH-M2 (partly), CH-M3, CH-M4, CH-M5, CH-M6 and CH-m1…m8 in substance; it does not yet address SF-1 and does not cite Master R10.13 lines 1376–1377 or define a collector enumeration beyond a list. This review does not treat Draft 0.2 as a confirmed correction.

## 11. Explicit statement

No implementation, architecture selection, owner-decision resolution or production authorization occurred in this review. No source, configuration, database, service, UID, permission or systemd state was read or changed beyond document reads; no tests, commits or pushes were made. The collector exception, the "do not reuse" policy, the C2 anchor, any OS facility and D-02.A remain for the owner. Statuses unchanged: D-02.A OPEN; E2-D04 OPEN; G0-VAL-E2 OPEN; G0 OPEN; D6.6b NOT APPROVED; Implementation NOT AUTHORIZED; Production NOT APPROVED; Pre-start Ledger append NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED.

**Document status:** PROPOSED / NOT APPROVED — review record.