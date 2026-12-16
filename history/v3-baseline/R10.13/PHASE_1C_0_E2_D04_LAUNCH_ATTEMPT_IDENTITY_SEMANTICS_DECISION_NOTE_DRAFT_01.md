# PHASE 1C-0 / D6.6b / G0 closure — E2-D04
# Launch Attempt Identity Semantics — Decision Note, Draft 0.1

**Date:** 2026-12-14  
**Task type:** DOCUMENTARY ANALYSIS ONLY.  
**Status:** ARCHITECTURAL ANALYSIS — PROPOSED / NOT APPROVED. Preparation of this note is authorized; implementation is NOT AUTHORIZED; production is NOT APPROVED / NOT AUTHORIZED.  
**Effect on decisions:** none. This note elevates no OPEN or PROPOSED item to ACCEPTED and changes no accepted decision, gate or classification.  
**Independence:** Claude prepared this note and also authored earlier E2-D04 documents, including the two Lab audit reports it cites (§1.4). This is internal team work, not an external audit.

Basis labels: **[SOURCE]** read in a source file (the untracked Ledger research code is *not* an accepted or deployed V3 implementation — Current State §6, Master R10.14 §3.1); **[DOC]** stated in a project document (not evidence of behavior); **[RUNTIME]** only from an existing evidence record (here, my Boundary Audit §8); **[INFERENCE]** my reasoning, not observed or decided.

Abbreviations: **M** = Master Continuity R10.14 (line numbers of the file); **C2.4** = Access Ledger Launch-Writer Integration Contract Draft 2.4 (file `…CONTRACT_DRAFT_24.md`); **Map 0.3** = Minimum Capability Boundary and Dependency Map Draft 0.3; **ODR 0.6** = Coordinator Topology Owner Decision Review Draft 0.6; **BA** = my Ledger Integration Boundary Audit Report Draft 0.1 (gaps G-D/G-E/G-F, §9 there).

---

## 1. Executive conclusion

1. **`launch_id` is a caller-supplied, opaque string.** It first exists wherever its caller creates it, is validated only when a `launch`/`resume` record is prepared for append, and becomes durable only with the fsynced Ledger line (the intent marker, which embeds the intended line, is durable slightly earlier but only for an append that has already passed validation). The Ledger never generates it. [SOURCE §3]
2. **The source does not contradict using `launch_id` as a pre-append correlation identifier** — format, uniqueness (checked only at append) and per-launch/resume cardinality are compatible. It does **not** show that `launch_id` can be a durable pre-append anchor, and nothing in the Ledger can recover an identifier that was lost before the intent marker. Whether it *may* serve as `launch_attempt_ref` is an owner-level semantic decision that C2.4 §9 item 3 still lists as OPEN. [SOURCE][DOC]
3. **A durable pre-append anchor is not an accepted requirement.** The accepted sequence (ORDER-04) requires a durable Ledger record only before worker `ExecStart`, and Option B (UNIT-SCOPE-05) explicitly requires no permanent project-level history for failed pre-append activations. What the accepted decisions do require is that such an activation not be reused until systemd has released/unloaded it, and that the Coordinator own pending-attempt reconciliation. [DOC]
4. **The need for a durable anchor arises, if at all, only in failure windows 2–4** (activation consumed, no durable Ledger record, Coordinator lost). Whether those windows can be reconciled from sources that already exist or are already accepted — the manager's own record of loaded units, a UID-pool lease record, persisted E2 evidence — is **not established**, because the unit mechanism, the discovery source, E2 persistence and the UID-pool producer are all OPEN. Windows 1 and 5–7 do not need a new anchor. [DOC][INFERENCE]
5. **The UID lease as anchor is `NOT PROVEN`** on every property the task requires (§5). No UID-pool producer, lease record or lifecycle is in the searched scope, and UID-Pool Authority Technical Feasibility Proposal Draft 0.3 could not be located on Lab (§11).
6. **Recommendation (one):** the owner decides the *semantics* only — treat `launch_id` as the pre-append correlation identifier (Option A) and keep the durable-anchor question OPEN until a specific window is shown unreconcilable (§9). No new journal, registry or identity abstraction is recommended.

## 2. Definitions and lifecycle distinction

| Term | Meaning in this note | Status of the term |
|---|---|---|
| `launch_id` | The Ledger launch/resume record field, `_REF` pattern, unique across all launch and resume records. | [SOURCE] existing field |
| `launch_attempt_ref` | Proposed opaque key created by the trusted launcher before UID reservation, used across UID-pool, E2, Ledger and systemd records; "a correlation identifier only … not an authority, credential, UID, lease or authorization" (C2.4 §3.1, lines 98-127). Proposed to equal `launch_id` "only if source review confirms that `launch_id` has compatible launch-attempt semantics". Generator and owner OPEN (Map 0.3 §2.2). | [DOC] PROPOSED / OPEN |
| Correlation identity | Ability to say "these records concern the same attempt". Needs a shared value; needs no durability of its own beyond the records that carry it. | analytic term |
| Durable identity | A value that survives process/host crash because some persistent record contains it. | analytic term |
| Durable pre-append recovery anchor | A persistent record, existing **before** the Ledger append, that lets a restarted party discover that an attempt exists and which resources it consumed. | analytic term; see criteria below |
| `uid_lease_ref` | Proposed UID-pool-produced lease reference (C2.4 §2, §3.1). No producer found. | [DOC] PROPOSED |
| `invocation_id` / `unit` | Ledger launch-record fields; the *actual* values come from systemd (ORDER-04 attestation) and exist only after unit activation. | [SOURCE] fields; attestation [DOC] |

Lifecycle ordering that matters for this note (accepted event order only, M:2182-2200; ORDER-04 is event ordering, not a mechanism): `systemd unit activation → PIDFD / GetUnitByPIDFD() attestation + cgroup cross-check → independent E2 read-only gate → durable Access Ledger append → worker ExecStart`. Steps before activation (create `launch_attempt_ref`; reserve UID durably) are **proposed** in C2.4 §6 (lines 282-312) and are not part of ORDER-04.

**Criteria for a durable pre-append anchor** (analysis tests taken from the task; they are not accepted requirements): P1 crash survival; P2 uniqueness; P3 lifecycle with terminal states; P4 correlation to the eventual Ledger record; P5 recovery authority; P6 consistent with the sole-writer boundary and no duplicate source of truth.

## 3. Source-backed current `launch_id` behavior

All lines in `/home/lab/pishadow_v3/data_contract/` (SHA-256 `ledger_v3.py 2de491f3…`, `ledger_store.py 07a8ee20…`, `test_ledger_v3.py 4894481d…`).

| Question | Finding | Basis |
|---|---|---|
| Who supplies it? | The caller of `append`. It is a key of `rec` (`LAUNCH_KEYS`, `ledger_v3.py:43`); read by `_str(rec,'launch_id',_REF)` (`:283`). | [SOURCE] |
| Does the implementation require the Ledger to generate it? | No. No generation code exists in `ledger_v3.py`, `ledger_store.py`, `strict_json.py` (search for uuid/secrets/random/urandom/token_hex found nothing). The only generator is the test helper `launch_rec` (`test_ledger_v3.py:39-43`, `'launch-%s-%d'`), which is test-only. | [SOURCE] |
| When can it first exist? | Whenever its caller creates it; the Ledger has no prior knowledge. Validation happens only inside `prepare` → `_prep_launch` (`ledger_v3.py:275-306, 390-405`). | [SOURCE] |
| What does it identify? | One durable launch or resume authorization episode of one experiment: stored in `exp['launch']` (`:301`) and `State.launch_ids` (`:302`); `close` must present the current `launch_id` (`:358-373`); a `resume` needs a **new** `launch_id` (`:283-285`), so ids are never reused across launch/resume. It does not identify the unit alone (unit and `invocation_id` are separately unique, `:284-285, 303`) and carries no UID-lease or E2 reference (`:43`; BA §5). | [SOURCE] |
| Format and uniqueness | `[A-Za-z0-9-]{8,64}` (`:29`); rejected as `DUPLICATE_ID` if already used (`:284-285`). Uniqueness is checked only against records already appended. | [SOURCE] |
| When does it become durable? | With the fsynced ledger line (`ledger_store.py:393-395`). The write-ahead intent marker, fsynced before the first ledger byte (`:129-141, 389`), embeds the full intended line (`line_b64`, `:383-387`) and therefore the `launch_id`, but is created only after validation succeeds. | [SOURCE] |
| Can it serve as a correlation identifier before append? | Technically yes: nothing in the Ledger forbids the caller from holding the string earlier and using it in other records. Two holders of the same string would be detected only when the second append is attempted (`DUPLICATE_ID`, fail-closed, no overwrite). Ordinary uniqueness before append is therefore the creator's property, not the Ledger's. | [SOURCE][INFERENCE] |
| Recovery evidence after a crash before the intent marker | None in the Ledger: no marker, no line. If marker creation fails, the handle degrades with "append not started" (`ledger_store.py:388-392`; `_abort_intent` `:120-127`). | [SOURCE] |
| Recovery evidence once the marker exists | `recover_uncertain` returns `ABSENT` / `LANDED` or raises `LedgerDegraded` (`:214-273`); the same trusted writer identity owns it by owner decision, trigger/procedure OPEN and NOT AUTHORIZED (M:2735-2737). Power loss and OS fsync semantics are not covered (`ledger_store.py:20-23`). | [SOURCE][DOC] |

Source-versus-contract note: C2.4 §9 item 12 (lines 507-510) keeps OPEN whether the store can distinguish *committed*, *proven-absent* and *uncertain/degraded* on every failure path. This note supplies source facts only; it does **not** close that item.

## 4. Failure-window matrix

"Anchor required?" asks whether a *new* durable pre-append anchor is needed for that window, given what is accepted, proposed or already present. Evidence outside the Ledger is mostly proposed or unproven; that is stated per cell.

| # | Window | Durable evidence | Can be reconstructed | Remains uncertain | Accepted owner | Anchor actually required? |
|---|---|---|---|---|---|---|
| 1 | Before unit activation | None accepted. Proposed: `launch_attempt_ref` created, UID reserved durably before activation (C2.4 §6 steps 1-2, §7 row at line 341 "UID reservation not durable or ambiguous → do not activate"). | Nothing needs reconstruction for unit or Ledger identity: no unit name or Ledger record has been consumed. | An orphaned UID lease (if one was created) — a UID-pool lifecycle matter. | UID-pool authority / launcher ([DOC] C2.4 line 341); lease release is not inferred from expiry (Map 0.3 §2.3, lines 92-118). | **No** for unit/Ledger identity. Orphan-lease handling belongs to UID-pool lifecycle (C3/C4), not to this question. |
| 2 | After unit activation, before attestation | Systemd's own record that the unit is loaded or activating [INFERENCE: external OS evidence; not verified here]. Lease record, if one exists and carries the ref (UNPROVEN). No Ledger record. | Unit presence, if discovered through the manager. Which attempt it belongs to is reconstructable only if the unit name or the lease carries the attempt reference (mechanism OPEN). | Whether the helper ran; whether the unit is still loaded. Worker cannot reach `ExecStart` because ORDER-04 puts the durable append first [DOC] (mechanism OPEN). | Coordinator owns pending-attempt reconciliation; no reuse until release/unload proven; no UID release (C2.4 §7 row at line 380; §9 item 13, lines 511-514; ABORT-02 M:1876-1879; Option B M:2324-2332). | **CONDITIONAL — not established.** Required only if the Coordinator must find this activation after its own crash from something other than the manager's loaded-unit state. |
| 3 | After attestation, before E2 gate completes | As window 2. The attested `InvocationID` exists in systemd and in the helper's memory only; no durable record is required by ORDER-04. Partial E2 evidence may exist (proposed C2.4 §3.2, lines 129-150; location OPEN). | As window 2, plus whatever E2 persisted. | E2 non-terminal → "No Ledger append; worker does not start" (C2.4 §7 row line 349). | E2 reports; launch gate blocks ([DOC]); Coordinator reconciles. | **CONDITIONAL — not established**, same condition as window 2. |
| 4 | After E2 completes, before Ledger append | Proposed: durable E2 observation keyed by `launch_attempt_ref` + `uid_lease_ref` before the writer appends (C2.4 §3.2) — E2 persistence selection is OPEN. Ledger: nothing until the intent marker. | E2 evidence and lease (if both exist and carry the ref) would identify the attempt. | Whether an append began: before `_create_intent` completes there is no Ledger trace (§3). | Coordinator; trusted writer for append. | **CONDITIONAL — not established.** A correlation record exists *if* C2.4 §3.2 persistence is adopted, which is OPEN; whether it counts as an adequate recovery source is the owner/reviewer's question. |
| 5 | During an uncertain Ledger append | Ledger intent marker (fsynced before any ledger byte), containing seq, old head, old offset, line length, line SHA-256 and the intended line (`ledger_store.py:129-141, 383-389`); a partial or malformed marker yields `LedgerDegraded`, never "absent" (`_read_marker :173-211`; tests `test_ledger_v3.py:915-1066, 1217-1515`). | `recover_uncertain` can prove `ABSENT` or `LANDED`, otherwise it leaves everything unchanged and degraded (`:214-273`). | Power-loss behavior (`:20-23`); fail-closed hold until a procedure is approved (C2.4 §7 lines 396-447). | Same trusted Ledger writer identity — responsibility accepted; trigger/procedure OPEN and NOT AUTHORIZED (M:2735-2737). | **No.** The existing marker is the evidence for this window; a second marker would contradict the accepted boundary against an independent marker (ODR 0.6 line 163). |
| 6 | After durable append, before worker `ExecStart` | The Ledger record (`RUNNING` = durable authorization/lease recorded, not worker start — RUNNING-01, M:1873-1875; lease clock from the record's `ts`, `ledger_v3.py:286-288`). | Full launch tuple: experiment id, `launch_id`, `unit`, `invocation_id`, lease expiry. | Whether the worker started; `close(outcome=aborted)` has no production caller, trigger or procedure (M:1775-1780; C2.4 §7 row at line 368). Lazy lease lapse and `resume` rule exist in source (`ledger_v3.py:135-143, 275-306`) with no consumer. | Coordinator reconciliation responsibility (ABORT-02, boundary only). | **No.** A durable record exists; the open issue is the abort trigger and procedure, not a missing anchor. |
| 7 | After worker start | Ledger record; systemd unit; UID lease; broker resolves unit+InvocationID to the launch (`find_launch`, `ledger_v3.py:455-463`; [DOC] HD-E2-09). | Everything needed to authorize or deny a request is reconstructable from those records. | Normal run/exit/crash handling belongs to a different capability (Map 0.3 §2.10). | Broker for per-request authorization; Coordinator for lifecycle. | **No.** The pending-attempt concept has ended at the append. |

**Window conclusion.** On the evidence available, windows 1 and 5–7 do not need a new anchor. Windows 2–4 are the only ones where a pre-append record might matter, and each depends on three unproven conditions: (i) how the Coordinator discovers outstanding activations after its own crash (Map 0.3 §2.4 (line 125) states that in-memory Coordinator state is not durable evidence — that document is itself PROPOSED / NOT APPROVED); (ii) whether the manager's own unit state, the UID lease or persisted E2 evidence may serve as that discovery source; (iii) the unit-creation mechanism (OPEN), which determines whether the unit name itself can carry the attempt reference. None of these is decided; this note does not decide them.

## 5. UID lease assessment

UID-pool authority scope is `OWNER-ACCEPTED / SCOPE ONLY`: it owns UID allocation and lease lifecycle; it has no Access Ledger mutation authority and no scientific launch authorization; "a lease record may serve as the durable pending-attempt anchor only if technically proven; an existing UID-pool producer is not assumed" (ODR 0.6 line 150; M:183-184). Accepted scope is not a mechanism.

| Property required by the task | Evidence | Status |
|---|---|---|
| Durable creation **before** the relevant launch stage | Proposed only: C2.4 §6 step 2 ("reserve … durably … before unit activation"); not part of ORDER-04. No producer in the searched scope (BA §3-§4; Master R9.6 report, M:2269-2276). | `NOT PROVEN` |
| Globally unique lease identity | `uid_lease_ref` is proposed (C2.4 §2, §3.1); uniqueness scope, permanence and generator are undefined in the documents read. | `NOT PROVEN` |
| Lifecycle and terminal states | Map 0.3 §2.3 requires lifecycle evidence but lists as unresolved: crash consistency, process-absence proof and quarantine-release policy. The proposed immutable-event model sits in UID-Pool Draft 0.3, `PROPOSED / NOT APPROVED` (Map 0.3 line 98), which I could not read. | `NOT PROVEN` |
| Crash-recovery semantics | Unresolved per Map 0.3 §2.3; ODR 0.6 line 166 keeps UID-Pool §9.1 invariants I-1 and I-2 OPEN / NOT PROVEN. | `NOT PROVEN` |
| Unambiguous correlation with `launch_id` | The join exists only if `launch_attempt_ref` is created first, stored in the lease record and equal to `launch_id`. The generator is OPEN and the `launch_attempt_ref` ↔ `launch_id` mapping is OPEN (C2.4 §9 item 3; Map 0.3 line 88). The Ledger record has no lease field (`ledger_v3.py:43`) and C2.4 §3.3 forbids adding one silently. | `NOT PROVEN` |
| No Access Ledger mutation by UID-pool | Accepted scope boundary (ODR 0.6 line 150). Compliance of any design cannot be assessed: no design exists. | scope `ACCEPTED`; compliance `NOT PROVEN` |
| No second journal or identity registry | The UID-pool journal already exists as the UID authority in the contract, but storing launch-attempt identity in it makes it carry an attempt identity. Whether that creates a second source of truth for launch attempts is an owner-level classification (see ODR 0.6 line 163, Map 0.3 line 84: "must not become a second scientific journal or copy Ledger lifecycle facts"). | `NOT PROVEN` |

**Additional observation [INFERENCE].** A lease record keyed by an attempt reference could help *discover* an attempt. It would prove nothing about unit-name non-reuse unless the unit name is derived from, or recorded with, the same reference. No "planned unit-name reservation" producer exists (M:2269-2276), and the unit mechanism is OPEN. So even a proven lease would address discovery (windows 2–4), not the separate question of unit-name release/unload.

**Classification: the UID lease anchor proposition remains `NOT PROVEN`.**

## 6. Option comparison

The three options are not exclusive in meaning: Option A defines what `launch_id` is; B and C concern what, if anything, provides a durable pre-append record.

| | **Option A** — `launch_id` is a pre-append correlation identifier, not a durable anchor | **Option B** — an existing UID lease may provide the durable anchor, conditional on proof | **Option C** — a separate durable anchor, only if a concrete window cannot be reconciled |
|---|---|---|---|
| Evidence supporting it | §3: caller-supplied, opaque, unique per launch/resume; ORDER-04 needs durable evidence only at append; Option B (UNIT-SCOPE-05) requires no permanent history for aborted preparation; windows 1 and 5–7 are covered by the Ledger marker/record. | Accepted scope conditionally permits a lease record as anchor (ODR 0.6 line 150); proposed key structure C2.4 §3.1; lease reserved before activation (C2.4 §6 step 2); Map 0.3 §2.2 names it candidate anchor. | Windows 2–4 are the only places a gap could exist (§4); C2.4 §7 line 380 and §9 item 13 require pending-attempt reconciliation. |
| Unresolved assumptions | (a) Generator and owner of the value; (b) pre-append uniqueness is the creator's property, not the Ledger's; (c) how windows 2–4 are reconciled without a durable record; (d) owner confirmation of the semantic mapping. | All seven properties in §5 are unproven; producer, lifecycle, uniqueness scope and crash semantics do not exist in the searched scope; UID-Pool Draft 0.3 unavailable. | That windows 2–4 *cannot* be reconciled from the manager state, UID lease or E2 evidence — not shown; the unit mechanism and discovery source are OPEN. |
| Impact on G-D (no pre-append anchor, `launch_id` has no existence before append) | Resolves the *semantic* part (what `launch_id` means before append). Leaves durable pre-append persistence to other responsibilities; may reduce G-D to windows 2–4. | Would close G-D only if every §5 property is proven. | Would close G-D by definition, at the cost of a new record. |
| Impact on G-E (no UID-pool producer/lease lifecycle) | Neutral: UID-pool remains the UID authority; it need not carry the attempt reference. | Makes the UID-pool producer, lifecycle and ref persistence a critical-path dependency. | Neutral; may duplicate what the UID-pool records. |
| Impact on G-F (no Coordinator / consumer for uncertain outcomes) | Coordinator reconciliation for windows 2–4 must rely on evidence outside any new anchor; the discovery source stays undefined. | Coordinator discovery would use lease records (if proven). | Coordinator discovery would use the new record. |
| Compatibility with accepted decisions | Compatible with UNIT-IDENTITY-03 A, UNIT-SCOPE-05 B (no permanent history), ORDER-04 A (event order only), sole-writer, same-writer recovery, ABORT-02, UID-pool scope. | Compatible only if proven; the accepted scope states exactly that condition. | **In tension** with the owner-accepted boundary "no second journal, independent marker, naming registry or alternative Ledger authority" (ODR 0.6 line 163; ABORT-02 scope, M:1876-1879) — any form of C needs an explicit owner decision that addresses that boundary. |
| Additional owner decision required | Yes — confirm `launch_attempt_ref` = `launch_id` (C2.4 §9 item 3), and that windows 2–4 reconciliation may rely on non-anchor evidence once the mechanism is chosen. | Yes, *after* proof: acceptance of lease records carrying the attempt reference, plus the UID-pool producer design (separate task, not authorized). | Yes: a concrete unreconcilable window must first be shown, then an owner decision on the boundary conflict. |

## 7. Impact on G-D, G-E and G-F (summary)

- **G-D** (no durable pre-append anchor; `launch_id` has no existence before append): the evidence reduces it to a precise question — windows 2–4 — rather than a general absence. `launch_id` can be a correlation identifier (A); it cannot, by itself, be a durable anchor.
- **G-E** (no UID-pool producer, lease record or lifecycle): becomes critical-path only if Option B is chosen; otherwise it stays an independent dependency of HD-E2-09 and of UID allocation.
- **G-F** (no Coordinator, no consumer for uncertain-launch outcomes): its discovery source for outstanding activations (window 2–4) is undefined; this note does not select one.

## 8. Explicit OPEN / NOT PROVEN questions

1. Whether `launch_id` may serve as `launch_attempt_ref` (C2.4 §9 item 3). OPEN.
2. Who generates `launch_attempt_ref`, and where. OPEN (Map 0.3 §2.2).
3. How the Coordinator discovers outstanding activations after its own crash (windows 2–4). OPEN; discovery capability is C4 in Map 0.3 (proposed).
4. Whether the manager's own record of loaded units may be a discovery source, and what it can show after a host restart. OPEN; unit mechanism OPEN; not verified here.
5. How the unit name relates to the attempt reference (derived, recorded, or independent). OPEN.
6. What evidence proves systemd has released/unloaded a failed activation (C2.4 §9 item 10, §20.2). OPEN.
7. Where E2 observation evidence is persisted and whether it is keyed by `launch_attempt_ref` (C2.4 §3.2, §9 item 4). OPEN.
8. UID-pool producer, lease identity uniqueness, lifecycle, terminal states and crash semantics. `NOT PROVEN`.
9. UID-Pool Draft 0.3 invariants I-1 and I-2 (ODR 0.6 line 166). OPEN / NOT PROVEN.
10. Whether the store distinguishes committed / proven-absent / uncertain on every failure path (C2.4 §9 item 12). OPEN.
11. `close(outcome=aborted)` trigger and the conditions for invoking `recover_uncertain()`. OPEN; invocation NOT AUTHORIZED.
12. Pre-start Ledger append. NOT AUTHORIZED. Classification discrepancies about the Access Ledger as "single scientific launch-authorization source" and about the wider E2 design (ODR 0.6 lines 154-162) are **preserved, not resolved**.

## 9. One minimal recommendation for owner decision

**Decide the semantics of Option A only, and keep the durable-anchor question OPEN.** Concretely, ask the owner to decide: *"Is `launch_attempt_ref` the same value as the Ledger `launch_id` — a correlation identifier that the trusted launcher holds before append, with no durability of its own and no promise that it is recoverable — while any durable pre-append record (UID lease or other) remains OPEN / NOT PROVEN until a specific failure window (2, 3 or 4 in §4) is shown unreconcilable through already accepted responsibilities?"*

Why this is the smallest sufficient step (analysis, not a decision): it answers C2.4 §9 item 3 without elevating any proposed mechanism; it matches the accepted Option B (no permanent history for failed preparation); it introduces no journal, registry, schema field or authority; and it leaves the real remaining question — how windows 2–4 are reconciled — as an explicit, bounded OPEN item for the mechanism decisions that must come first (unit mechanism, discovery source). A later owner decision on Options B or C would be requested only on evidence. This is a recommendation for the owner's consideration; it is not an accepted decision.

## 10. Non-authorization statement

This note creates **no** implementation authorization and **no** production authorization. It does not accept or reject any decision; does not authorize a UID pool, a unit mechanism, a helper, a journal, a registry, a schema change, `recover_uncertain()` invocation, pre-start Ledger append, tests, DB/runtime/systemd/permission actions, commit or push. All accepted decisions remain exactly as recorded: HD-E2-09; RUNNING-01; ABORT-02 (responsibility boundary only); UNIT-IDENTITY-03 Option A; UNIT-SCOPE-05 Option B; ORDER-04 Option A (event ordering only); the OS-level Ledger sole-writer requirement; same-writer `recover_uncertain()` responsibility (trigger/procedure OPEN, NOT AUTHORIZED); UID-pool authority scope (`OWNER-ACCEPTED / SCOPE ONLY`; durable lease anchor `PROPOSED / NOT PROVEN`). Gates unchanged: D-02.A, E2-D04, G0-VAL-E2, G0 OPEN; HD-E2-01…08 OPEN; D6.6b and Per-Class Draft 0.12 NOT APPROVED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED.

## 11. Sources read, conflicts and unavailable documents

**Documents read (exact files, SHA-256; ranges read, not full files unless stated):**

| Document | Path | SHA-256 | Read |
|---|---|---|---|
| Current State 2026-12-14 | `/tmp/Project/Instruction/PI_SHADOW_V3_CURRENT_STATE_2026-12-14.md` | `a40fe078be9af54e9dff879ec9308cb053162eaf95bbefa8735ddd273e165cf7` | in full |
| Master R10.14 | `/tmp/Project/Instruction/PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-14_R10.14.md` | `429acfa10728695aff642f77f8330878e202ff6a326b25b531de6c4368687562` | lines 1-190, 1715-1790, 1870-1880, 1998-2030, 2128-2150, 2200-2215, 2248-2312, 2324-2345, 2518-2540, 2735-2782, 2815-2895, 2975-3010, plus targeted searches; **not read in full** |
| Project Instructions Draft 02 | `/tmp/Project/Instruction/01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_02.md` | `092c8551c0c968b6154a8ccb3dc77b608f5993aed46bb4364e5cad0be28a16a3` | lines 1-12, 36-60, 92-115 and searches; status `PROPOSED REPLACEMENT / NOT INSTALLED` preserved |
| Collaboration Protocol 2.0 | `/tmp/Project/02_PI_SHADOW_COLLABORATION_PROTOCOL.md` | `c1f5ca168ea9c11ed71c898e367e30d727657efb068c65dc85f88218ee2457a2` | lines 1-12, 24-40, 100-125 and searches. A second same-named copy exists at `/tmp/02_…` (`4b590396…`); no canonical copy is selected here |
| Integration Contract Draft 2.4 | `/tmp/Project/R10.12/PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_24.md` | `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3` | lines 1-30, 44-165, 282-516, 1082-1118, 1173-1227, 1744-1782 |
| Minimum Capability Map Draft 0.3 | `/tmp/Project/R10.13/PHASE_1C_0_E2_D04_MINIMUM_CAPABILITY_BOUNDARY_AND_DEPENDENCY_MAP_DRAFT_03.md` | `628a51dc83235cf90cc4be346becd3a0cdb74b8bf2ad142747a0064c4b36e3ea` | lines 1-12, 60-125 and headings |
| Owner Decision Review Draft 0.6 | `/tmp/Project/R10.13/PHASE_1C_0_E2_D04_COORDINATOR_TOPOLOGY_OWNER_DECISION_REVIEW_DRAFT_06.md` | `111cf9aeaa542edaab26112a53977ed2cb626ebb3c8fe5a7f56eacabdf491f90` | lines 139-170, 249 and searches |
| Ledger source | `/home/lab/pishadow_v3/data_contract/ledger_v3.py`, `ledger_store.py`, `test_ledger_v3.py` (line 39-43) | `2de491f3…`, `07a8ee20…`, `4894481d…` | as in the Data Contract Trace (read in full earlier); re-checked lines cited here |
| Data Contract Trace Draft 0.1 | `/tmp/Project/R10.13/PHASE_1C_0_E2_D04_ACCESS_LEDGER_LAUNCH_RESUME_RECORD_DATA_CONTRACT_TRACE_DRAFT_01.md` | `e05eb84a1d6e25021ebfc3f75cf1efa344c0cef69d78709c0ba74fbebacd0c30` | cited for source facts |
| Ledger Integration Boundary Audit Draft 0.1 | `/tmp/Project/R10.13/PHASE_1C_0_E2_D04_LEDGER_INTEGRATION_BOUNDARY_AUDIT_REPORT_DRAFT_01.md` | `a9ed685be96f2878e1dc24b67e971cdf9dd535199ff5d1dffce5beaeec69ff1d` | cited for G-D/G-E/G-F and runtime facts |

**Unavailable documents and source conflicts:**

1. **UID-Pool Authority Technical Feasibility Proposal Draft 0.3** (SHA-256 `adb7003f05266c1d850c117802b594b73d4e2890d81371eb8ca87dc290779f4a`, listed in ODR 0.6 line 249) was **not found on Lab** (name search; content search of `/tmp/Project` markdown/text; hash comparison of `/tmp/Project` markdown files, which skipped file names containing spaces). It is quoted here only through ODR 0.6 and Map 0.3, which are secondary sources, so the §4 / §9.1 / I-1, I-2 content is `NOT VERIFIED` at the primary document.
2. Coordinator Lifecycle Feasibility Adjudication Draft 0.2 and Production Deployment-Topology Decision Brief Draft 0.2 §2 were **not re-read** for this note; their classifications are quoted from ODR 0.6 lines 154-162.
3. **Classification discrepancies preserved, not resolved:** "Access Ledger is the single scientific launch-authorization source" — Brief 0.2 §2 `NOT APPROVED`; UID-Pool 0.3 §4 and Adjudication 0.2 §3 `OWNER-ACCEPTED`; Master R10.13 does not record it as owner-accepted (ODR 0.6 lines 154-158). Wider E2 design — `PROPOSED / NOT APPROVED` (Brief) vs `OWNER-ACCEPTED (ORDER-04 gate)` (Adjudication).
4. **Sequence mismatch to note, not a conflict:** C2.4 §6 (a proposed ordering) starts with `launch_attempt_ref` creation and UID reservation; the accepted ORDER-04 begins at unit activation. Steps 1-2 of C2.4 §6 are not accepted decisions.
5. **Current State §7 / Master R10.14:** two Project attachments share the Protocol filename; their identity mapping to Lab copies is `NOT VERIFIED` and is not used here.
6. The Ledger files are untracked research code; Current State §6 and Master §3.1 state they are not an accepted or deployed implementation. §3 describes that code's behavior, not an accepted V3 behavior.

## 12. Verification record

No code, test, DB, runtime, systemd, permission or service action was performed. No `Ledger()`, `append()` or `recover_uncertain()` was invoked. No UID pool, journal or registry was created. No document other than this note was created or modified. Before the task: V3 HEAD `d0f4d1581f08df5c54cec14849de086327051f23`, 20 status entries, sorted-status hash `b3995fc6c609f43a957f74e59515a66dfeb590a641e5294e3be5307cffb1feeb`; V2 HEAD `e56bcb22098434949c0a92e9f97aedfa14408a42`, 0 entries. The after-state is given in the delivery message. Scratch files outside the repositories: `/tmp/.m.txt` and `/tmp/.c24.txt` (CR-stripped working copies of Master R10.14 and Contract Draft 2.4), removed at the end.