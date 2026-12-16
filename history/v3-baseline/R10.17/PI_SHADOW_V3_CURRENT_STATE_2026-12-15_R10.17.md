# PI SHADOW V3 — CURRENT STATE

**Snapshot date:** 2026-12-15  
**Status:** DERIVED OPERATIONAL SNAPSHOT — NOT AN AUTHORITY DOCUMENT  
**Purpose:** fast recovery of the active work in a new chat. Read this first, then open the linked authoritative sources.  
**Target size:** keep this file at or below 3 pages. Replace it as a complete snapshot when the operational state changes; do not append session history.

## 1. Start here

1. Read this file.
2. Read `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-15_R10.17.md` (current navigation/status record; not a substitute for phase decisions or primary evidence).
3. Read `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS.md` (permanent invariants; current Project copy is marked proposed replacement; see §7).
4. Read the current Project copy of `02_PI_SHADOW_COLLABORATION_PROTOCOL.md` (2.0 draft; exact Project file ID below).
5. Open only the phase documents needed for the active task in §3.
6. If a source is missing, duplicated, stale or conflicting, mark it `NOT VERIFIED`; do not infer its contents from chat history.

## 2. Project north star and working rules

Pi Shadow V3 is a new research laboratory intended to discover real market edges and carry them through scientific validation, economic evaluation, technical conformance and human review. The objective is economically validated strategies/bots, not document production.

- V2 is an operational asset and evidence source, not an architecture to copy automatically.
- No V2 application/control-plane component is presumed reusable. Evaluate each asset against V3 contracts.
- Owner-reported collector cleanliness is not a blanket reuse approval or proof of data quality.
- OS facilities (systemd/kernel identity/authorization) are assessed independently from V2 application code.
- Preserve separation: scientific evidence ≠ economic evaluation ≠ production decision.
- Human Approval remains the only production gate.
- Diagnose before fixing; prove callers/producers/consumers and input → processing → output.
- Preserve evidence/lineage; one active technical thread; measure before/after any fix.

## 3. Active thread — one only

**Phase:** Phase 1C-0 / D6.6b / G0 closure.  
**Sub-thread:** E2-D04 — Access Ledger launch-writer integration.  
**Active technical work:** launch attempt identity / unit-name identity discovery. Option A (Master R10.15 §40, unchanged): `launch_attempt_ref = launch_id`, a correlation identifier with no independent durability; the durable pre-append anchor stays `OPEN / NOT PROVEN`. On 2026-12-15 the owner also accepted Alternative 1 + Reading X (Master R10.16 §41): a future unit-name mapping must be deterministic and reversible so an enumerated, already-materialized unit name identifies/recovers its `launch_id`; the unit name is an existing host-managed representation, not a new identity abstraction; no recovery or durability guarantee.  
**Work mode:** DOCUMENT-ONLY.

**Latest artifacts (DRAFT / NOT APPROVED unless stated):**
- Decision record (OWNER-ACCEPTED, naming policy only; R10.17 successor with corrected provenance: direct owner chat message of 2026-12-15): `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15_R10.17.md` (SHA-256 `2e5b19e64fd83f1e36d391059edd9dc3852920e77cf9ad92957ceeb9344f2427`). Predecessor `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-15.md` retained unchanged.
- Decision basis, historical draft: `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_DRAFT_03.md` (SHA-256 `fec9fe8d767002bbfc4a7e6f4edc5f411d846f26af4d462aa91ea25541767a3b`).
- Existing Discovery/Reconciliation Audit Draft 0.2 (SHA-256 `d76cbe2f934cf820c7acbc3d78969ca7a6abc140ccf215aa978a54914e88ac93`): windows 2–4 NOT PROVEN reconcilable / NOT PROVEN unreconcilable.
- Proposed next task brief (proposal only; PROPOSED / NOT APPROVED until a separate explicit owner approval; specification work not started): `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_02.md` (SHA-256 `81cad9bb35b4092714595da13fdb50580097cab41999142c01e12b3642590f78`). Draft 0.2 adds the `launch_id` pattern source file and hash (`PHASE_1C_0_E2_D04_ACCESS_LEDGER_LAUNCH_RESUME_RECORD_DATA_CONTRACT_TRACE_DRAFT_01.md`, SHA-256 `e05eb84a1d6e25021ebfc3f75cf1efa344c0cef69d78709c0ba74fbebacd0c30`; Lab file hash-verified; mounted copies not accessed by the executor). Draft 0.1 retained unchanged.

**Immediate next action:** review of the proposed brief for the bounded "Reversible Unit-Name Mapping Contract — feasibility and constraints" task. It is a proposal, not authorization; no encoding or unit mechanism is selected.

## 4. Current authority and gates

Accepted decisions (scope is limited to the exact decision):
- HD-E2-09 — `ACCEPTED`.
- HD-E2-D04-RUNNING-01 — `ACCEPTED`.
- HD-E2-D04-ABORT-02 — `ACCEPTED` (responsibility boundary only).
- HD-E2-D04-UNIT-IDENTITY-03 — `ACCEPTED`.
- HD-E2-D04-UNIT-SCOPE-05 — `ACCEPTED` (Option B).
- HD-E2-D04-ORDER-04 — `ACCEPTED` (Option A, event ordering only).
- OS-level Access Ledger sole-writer requirement — `ACCEPTED`.
- Same trusted Ledger writer identity owns `recover_uncertain()` responsibility; this does not authorize invocation or mutation.
- UID-pool authority scope — `OWNER-ACCEPTED / SCOPE ONLY`; durable lease anchor is conditional and `NOT PROVEN`.
- Launch attempt identity, Option A — `OWNER-ACCEPTED` (semantics only, 2026-12-15): `launch_attempt_ref = launch_id`; no new field/journal/registry; durable anchor `OPEN / NOT PROVEN`.
- Unit-name mapping policy, Alternative 1 + Reading X — `OWNER-ACCEPTED` (naming policy only, 2026-12-15): reversible mapping; unit name is an existing host-managed representation; no guarantee of recovery/durability; unit mechanism `OPEN`; no implementation authorized.

Open / not approved / not authorized:
- D-02.A, E2-D04, G0-VAL-E2, G0 — `OPEN`.
- HD-E2-01…08 — `OPEN`.
- D6.6b and Per-Class Draft 0.12 — `NOT APPROVED`.
- Pre-start Ledger append — `NOT AUTHORIZED`.
- Broker support Contract Draft 0.6 §3 — `NOT ADOPTED`.
- Implementation — `NOT AUTHORIZED`.
- Production — `NOT APPROVED`.
- Collaboration Protocol 2.1 — `DRAFT / NOT ACTIVE` unless owner installs it.

## 5. Evidence and source pointers

**Current Master R10.17**
- File: `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-15_R10.17.md`
- SHA-256: `f0d2a2c37cf28f39b3cf6f65d3bc33bd22d5a685d4fe3134936b3043fea2882f`
- Source baseline R10.16 SHA-256: `3acfca7cbaa0d4d8893a458aa149002049046c97fdc90ed6570a6fcbce3fe8e5` (preserved unchanged; R10.15 `08ee84b6d9921e94c710a98b52acf463391aefc40fd2b051ff5bc9aae7f861de` also preserved).

**Existing Infrastructure Reuse Mapping**
- Draft 0.4 SHA-256: `c2562d8d82676a53f5ca191093c4ab35a233674a1fab3841ccadd866c9c04787` (Draft 0.3 `3de03ce0b88dc84aed3dd2dd480c89db509fa19f9efc175cee0a88ad567a43cd` preserved).
- Assessment Draft 0.1 SHA-256: `91dfee3627d50eab1a2cb976efa46f2c6e9cbf5285b9cb2e68d7bf1eff3f6250`.
- Mapping Challenge Draft 0.1 SHA-256: `ac10d1dc815f91c75b35bbe628b04386711dcabe3c52c77bd81a133d7bdd32d4`.

**Current Project Instructions candidate**
- `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_02.md`
- SHA-256: `092c8551c0c968b6154a8ccb3dc77b608f5993aed46bb4364e5cad0be28a16a3`
- Status: `PROPOSED REPLACEMENT / NOT INSTALLED`.

**Collaboration Protocol**
- Current working copy: `02_PI_SHADOW_COLLABORATION_PROTOCOL.md`, Version 2.0 draft.
- Project file ID for the later copy surfaced in the Project: `file_00000000bfe881f485055a4276273bfd`.
- A second Project attachment has the same filename but stale Master R2 pointer: `file_000000001b3c8210a6608d7722704255`. Do not treat both as separate active protocols; owner should archive the stale duplicate after confirming the canonical copy.
- `02_PI_SHADOW_COLLABORATION_PROTOCOL_2.1_DRAFT.md` is not active until owner installs it.

## 6. Live-state caution

The Existing Infrastructure Reuse Assessment reports a bounded Lab/V2/OS inspection dated 2026-12-14. It is a source snapshot, not a guarantee of current live state. No database query or fault-injection test was performed in that assessment. This continuity update did not inspect Lab, Production, repository, DB, services, systemd or permissions.

The owner clarified that V3 has no implementation beyond documentation. Earlier bounded reports mentioned untracked Ledger-related research files/tests; they are not treated here as accepted or deployed V3 implementation, and their current repository status is `NOT VERIFIED` in this update.

## 7. Known continuity defects to resolve administratively

- The Project Instructions attachment currently has status `proposed replacement`; its §8 points to obsolete Master R2. Draft 0.2 above corrects the pointer and adds the compact-snapshot lifecycle, but is not installed.
- Two Project attachments share the filename `02_PI_SHADOW_COLLABORATION_PROTOCOL.md`. The later copy is identified by the Project file ID in §5; the older duplicate contains the stale R2 pointer. No file was deleted.
- Master R10.13 §3.1 pointed to the old R10.12/topology-brief task. Master R10.14 corrects this pointer.
- The legacy Knowledge Base is retained as historical reference; it is not the operational startup file and should not be expanded with every session's details.

## 8. Session closeout — update rules

At the end of a session, update this file only if something material changed:
- active thread or next action;
- evidence status or blocker;
- owner decision or approval state;
- canonical document/version/hash pointer.

Do not append a diary. Replace the snapshot with the new current state. Update Master only for durable authority, phase, gate or canonical-pointer changes. Put detailed evidence in the relevant phase-specific document. Preserve old files and lineage; do not delete them to keep this snapshot short.

**Next single task:** review the proposed brief `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_02.md` (PROPOSED / NOT APPROVED); do not start the feasibility specification without a separate explicit owner approval; keep Option A, UNIT-SCOPE-05 Option B, the Alternative 1 + Reading X scope and all gates exactly as recorded.
