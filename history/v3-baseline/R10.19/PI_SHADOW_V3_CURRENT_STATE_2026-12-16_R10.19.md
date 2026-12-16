# PI SHADOW V3 — CURRENT STATE

**Snapshot date:** 2026-12-16  
**Revision:** R10.19  
**Status:** DERIVED OPERATIONAL SNAPSHOT — NOT AN AUTHORITY DOCUMENT  
**Purpose:** reliable recovery of active work in a new chat. This snapshot must be present in the Project, not only as an upload in an earlier conversation.  
**Important:** R10.18 is present as a Project-backed source in the current Project context. R10.19 is prepared in this conversation but is **NOT YET INSTALLED in the Project**; cross-chat continuity must not be claimed updated to R10.19 until the Project inventory confirms its installation.

## 1. Start here — mandatory new-chat recovery

1. Inspect the actual Project file inventory. Do not assume that conversation uploads are available to another chat.
2. Locate this exact file: `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.19.md` and verify it against `PI_SHADOW_V3_CONTINUITY_R10.19_SHA256SUMS.txt`.
3. Read `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.19.md`.
4. Read the installed Project Instructions and current Collaboration Protocol only if their Project copies are present and their status/version is verified. The candidate `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_03.md` is **PROPOSED / NOT INSTALLED**; it is not active policy.
5. Open only the phase-specific sources listed in §3 that are needed for the current review.
6. If R10.19 is absent, use the latest verified Project-backed continuity set and report its exact revision; do not reconstruct R10.19 from chat memory or assume conversation attachments carry across chats.

## 2. Project objective and invariants

Pi Shadow V3 is a new research laboratory intended to discover real market edges and carry them through scientific validation, economic evaluation, technical conformance and human review. The objective is economically validated strategies/bots, not document production.

- V2 is an operational asset and evidence source, not an architecture to copy automatically.
- Scientific evidence ≠ economic evaluation ≠ production decision.
- Human Approval remains the only production gate.
- Diagnose before fixing; prove callers/producers/consumers and input → processing → output.
- Preserve evidence/lineage; one active technical thread; measure before/after any fix.
- Do not infer live Lab/Production/DB/runtime state from documentary continuity files.

## 3. Active thread — one only

**Phase:** Phase 1C-0 / D6.6b / G0 closure.  
**Sub-thread:** E2-D04 — Access Ledger launch-writer integration.  
**Work mode:** DOCUMENT-ONLY.

**Accepted basis (unchanged):**
- Option A: `launch_attempt_ref = launch_id`; correlation identifier only, no independent durability; durable pre-append anchor remains `OPEN / NOT PROVEN`.
- Alternative 1 + Reading X: future unit-name mapping must be deterministic and reversible so an enumerated, already-materialized unit name identifies/recovers its originating `launch_id`. Unit name is an existing host-managed representation, not a new identity abstraction or persistence mechanism. No recovery/durability guarantee is implied.
- `HD-E2-D04-UNIT-SCOPE-05` Option B remains accepted. The owner has now accepted Variant A: a previously materialized unit name is never reused, even after release/unload, including failed pre-append helper activations. A later attempt requires a fresh `launch_id` and therefore a fresh mapped unit name.

**Current bounded task status:**
- Owner explicitly approved the documentary task “E2-D04 — Reversible Unit-Name Mapping Contract — Feasibility and Constraints” on 2026-12-15.
- Claude handoff was issued. Candidate deliverables are now present as conversation uploads; assistant review is pending.
- Primary submitted candidate: `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_AND_CONSTRAINTS_DRAFT_02.md` — SHA-256 `cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165`.
- Related source analysis: `PHASE_1C_0_E2_D04_SYSTEMD_UNIT_NAME_CASE_SENSITIVITY_SOURCE_ANALYSIS_DRAFT_02.md` — SHA-256 `29bd8d014ea4d6994b0ce461b64abaab06f35be0c9df4ac9f32f120a19fc2892`.
- Related local documentation supplement: `PHASE_1C_0_E2_D04_SYSTEMD_259_5_LOCAL_DOCUMENTATION_EVIDENCE_SUPPLEMENT_DRAFT_03.md` — SHA-256 `3ffbacc56820e1609479b93a60f3bf81bb2511e3eb3fda6292ae66814e604227`.
- Task brief: `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_TASK_BRIEF_DRAFT_02.md` — SHA-256 `81cad9bb35b4092714595da13fdb50580097cab41999142c01e12b3642590f78`.
- These are submitted candidate artifacts, not accepted findings. Review them against the approved brief before making any status change.

**Immediate next action:** run the bounded document-only feasibility audit defined in Master R10.19 §44.4: determine whether the existing `launch_id` generator responsibilities can guarantee non-reuse across helper-only materializations without adding permanent project-level identity history or a new persistence authority. Do not begin implementation.

## 4. Current authority and gates

Accepted decisions (scope limited to their exact wording):
- HD-E2-09 — `ACCEPTED`.
- HD-E2-D04-RUNNING-01 — `ACCEPTED`.
- HD-E2-D04-ABORT-02 — `ACCEPTED` (responsibility boundary only).
- HD-E2-D04-UNIT-IDENTITY-03 — `ACCEPTED`.
- HD-E2-D04-UNIT-SCOPE-05 — `ACCEPTED` (Option B).
- HD-E2-D04-ORDER-04 — `ACCEPTED` (Option A, event ordering only).
- OS-level Access Ledger sole-writer requirement — `ACCEPTED`.
- Same trusted Ledger writer identity owns `recover_uncertain()` responsibility; this does not authorize invocation or mutation.
- UID-pool authority scope — `OWNER-ACCEPTED / SCOPE ONLY`; durable lease anchor is conditional and `NOT PROVEN`.
- Launch attempt identity, Option A — `OWNER-ACCEPTED` (semantics only): `launch_attempt_ref = launch_id`; no new field/journal/registry; durable anchor `OPEN / NOT PROVEN`.
- Unit-name mapping policy, Alternative 1 + Reading X — `OWNER-ACCEPTED` (naming policy only); unit mechanism remains `OPEN`; no implementation authorized.
- `HD-E2-D04-UNIT-SCOPE-05` reuse interpretation — `OWNER-ACCEPTED / VARIANT A`: never reuse a previously materialized unit name, even after release/unload; applies to failed pre-append helper activations too.

Open / not approved / not authorized:
- D-02.A, E2-D04, G0-VAL-E2, G0 — `OPEN`.
- HD-E2-01…08 — `OPEN`.
- D6.6b and Per-Class Draft 0.12 — `NOT APPROVED`.
- Pre-start Ledger append — `NOT AUTHORIZED`.
- Broker support Contract Draft 0.6 §3 — `NOT ADOPTED`.
- Implementation — `NOT AUTHORIZED`.
- Production — `NOT APPROVED / NOT AUTHORIZED`.
- Collaboration Protocol 2.1 — `DRAFT / NOT ACTIVE` unless owner explicitly installs it.
- Reversible unit-name mapping feasibility Draft 02 — reviewed; integrity/correction/scope review PASS; the owner decision on reuse interpretation is now recorded separately.
- Global non-reuse enforcement for helper-only materializations without permanent project-level history — `OPEN / NOT PROVEN`.

## 5. Continuity source-of-truth status — critical

A direct Project file inventory in this conversation found only these Project-backed files:
- `New Text Document.md` (historical project context).
- `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_02.md`.
- `PI_SHADOW_V3_CURRENT_STATE_2026-12-14.md`.
- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-14_R10.14.md`.
- `PI_SHADOW_V3_CONTINUITY_R10.14_SHA256SUMS.txt`.

R10.17 files were present as conversation uploads, **not** as Project-backed files. Therefore the next chat in the Project was exposed to the R10.14 set. The Project Instructions Draft 02 §8 also hardcodes the R10.14 startup filenames. This is the proven root cause of the cross-chat rollback.

The R10.17 snapshot also became stale after the owner approved the feasibility task: it still described the brief as proposed/not approved. R10.18 corrects that task status and records the Project attachment mismatch.

**Project installation status:** R10.18 Master and Current State are present as Project-backed sources in the current Project context. R10.19 package is prepared in this conversation but is not yet attached to/replacing the Project files. Do not claim cross-chat continuity is updated to R10.19 until a fresh Project inventory confirms the R10.19 files are Project-backed.

**Collaboration Protocol:** R10.17 referenced a Project copy of Protocol 2.0, but that file was absent from the Project inventory inspected here. Its Project presence/current version is `NOT VERIFIED`. Do not rely on the old file ID pointer without a fresh inventory.

## 6. Live-state caution

This continuity repair did not inspect Lab, Production, repository, DB, services, systemd or permissions. It makes no claim about live runtime state. No code, configuration, systemd, DB, Ledger, permission, test, production, commit or push operation was performed.

## 7. Session closeout — mandatory Project synchronization

When continuity material changes:
1. Update the phase-specific evidence/decision source first where appropriate.
2. Produce a new complete Current State snapshot and Master successor only when their pointers/statuses materially change.
3. Generate and verify a SHA-256 manifest.
4. **Ensure the new continuity files are actually attached to the Project**, not merely uploaded into the current conversation. If the assistant cannot perform Project attachment management, state `PROJECT SYNC NOT COMPLETE` and provide the exact files for the owner to attach.
5. Re-list Project files and verify that the intended current snapshot, matching Master and manifest are Project-backed. Retire/replace stale R10.14 Project attachments only after the new package is present and verified.
6. Preserve historical versions and lineage; do not delete evidence to make the Project look tidy.

**Next single task:** document-only feasibility audit of global non-reuse across materialized helper-only unit names under the unchanged Option B no-permanent-project-history boundary. Keep both accepted owner decisions unchanged; report incompatibility if no existing mechanism can satisfy them. Implementation and production remain unauthorized.


## 8. R10.19 owner decision clarification

Owner accepted Variant A on 2026-12-16: a systemd unit name already materialized for a Pi Shadow launch preparation must never be reused, even after release/unload. This includes failed pre-append helper-only activations. Each subsequent attempt requires a fresh `launch_id` and corresponding mapped name.

**Open proof obligation:** Option B still requires no permanent project-level identity history for helper-only activations. How global non-reuse of their already-materialized names is guaranteed without a new persistence authority is OPEN / NOT PROVEN. Do not assume random generation proves global uniqueness; do not add a registry or other store.

No gate or implementation authorization changes.
