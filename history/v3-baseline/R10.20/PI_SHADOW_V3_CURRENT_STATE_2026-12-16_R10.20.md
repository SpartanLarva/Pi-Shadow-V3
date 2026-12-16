# PI SHADOW V3 — CURRENT STATE

**Snapshot date:** 2026-12-16  
**Revision:** R10.20  
**Status:** DERIVED OPERATIONAL SNAPSHOT — NOT AN AUTHORITY DOCUMENT  
**Purpose:** reliable recovery of active work in a new chat. This snapshot must be present in the Project, not only as an upload in an earlier conversation.  
**Important:** Project-backed installation of R10.19 in the ChatGPT Project is owner-reported as confirmed (R10.20 task text); the executor did not independently verify it. R10.20 is prepared in this conversation and is **NOT YET INSTALLED in the Project**: `PROJECT SYNC NOT COMPLETE` for R10.20 until a fresh Project inventory confirms the exact R10.20 files.

## 1. Start here — mandatory new-chat recovery

1. Inspect the actual Project file inventory. Do not assume that conversation uploads are available to another chat.
2. Locate this exact file: `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.20.md` and verify it against `PI_SHADOW_V3_R10.20_SHA256SUMS.txt`.
3. Read `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.20.md` (§45 is the R10.20 record).
4. Read the installed Project Instructions and current Collaboration Protocol only if their Project copies are present and their status/version is verified. The candidate `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_03.md` is **PROPOSED / NOT INSTALLED**; it is not active policy.
5. Open only the phase-specific sources listed in §3 that are needed for the current review.
6. If R10.20 is absent, use the latest verified Project-backed continuity set and report its exact revision; do not reconstruct R10.20 from chat memory or assume conversation attachments carry across chats.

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
- `HD-E2-D04-UNIT-SCOPE-05` Option B remains accepted. The owner has accepted Variant A: a previously materialized unit name is never reused, even after release/unload, including failed pre-append helper activations. A later attempt requires a fresh `launch_id` and therefore a fresh mapped unit name.

**Current bounded task status:**
- Reversible unit-name mapping feasibility Draft 02 (`PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_AND_CONSTRAINTS_DRAFT_02.md`, SHA-256 `cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165`) — reviewed; integrity/correction/scope review PASS (as carried from R10.19).
- **Global non-reuse feasibility audit — CLOSED at `NOT PROVEN` (documentary closeout, Master §45).** Audit Draft 0.1 (SHA-256 `03432ff8ebb7d33aafebd054292460c5ee65c9c624ffebcb5b19c208234c3570`) and Draft 0.2 (SHA-256 `6d70a9761322ab1ce19d20428149d411164b4284f9647f5f54099b51bba42b92`) are preserved unchanged. Draft 0.2 is internally reviewed (documentary correction review PASS; uploaded-file integrity verified; internal review, not external audit). Technical verdict `NOT PROVEN`, not upgraded to `NOT FEASIBLE`. No production `launch_id` generator and no trusted helper-only caller were found in the inspected V2/V3 working trees.
- Owner assessment — `OWNER-REPORTED ASSESSMENT / NOT SOURCE-VERIFIED`: the owner has no identified production generator or helper-only caller and considers it likely that they do not yet exist because V3 is still under development. Not proof of global source absence; not a source-verified finding; not an architectural decision.
- The bounded source search is closed and must not be repeated; no generator or caller is to be invented; no new persistence is proposed.
- Standalone closeout record: `PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_AUDIT_CLOSEOUT_RECORD_DRAFT_01.md`, SHA-256 `d212aa4e4d4cbee1e928f29be617cf14396cf994b92bb1d72cfff157a63b8e07` (preserved unchanged; its §8 is a staging-time statement superseded by this package).
- Earlier related sources, referenced as pointers only (not in the R10.20 package): case-sensitivity source analysis Draft 02 (SHA-256 `29bd8d014ea4d6994b0ce461b64abaab06f35be0c9df4ac9f32f120a19fc2892`); local documentation evidence supplement Draft 03 (SHA-256 `3ffbacc56820e1609479b93a60f3bf81bb2511e3eb3fda6292ae66814e604227`); mapping feasibility task brief Draft 02 (SHA-256 `81cad9bb35b4092714595da13fdb50580097cab41999142c01e12b3642590f78`).

**OPEN proof obligation (global non-reuse):** before any future implementation of this identity path is authorized, its actual producer/caller/consumer lifecycle must demonstrate: a fresh `launch_id` per attempt; deterministic and reversible unit-name mapping; permanent non-reuse after materialization including failed helper-only activations and release/unload; compatibility with UNIT-SCOPE-05 Option B; no unapproved persistence authority; no reliance on random generation alone as proof of global uniqueness. If the accepted constraints cannot be satisfied together, return the contradiction for owner decision; do not resolve it unilaterally.

**Immediate next action:** none scheduled. Resume only when an actual V3 implementation source exists or a separately approved design task exists. Do not begin implementation.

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
- D-02.B, D-02.C, D-01, D-03 — `OPEN`.
- HD-E2-01…08 — `OPEN`.
- D6.6b and Per-Class Draft 0.12 — `NOT APPROVED`.
- Pre-start Ledger append — `NOT AUTHORIZED`.
- Broker support Contract Draft 0.6 §3 — `NOT ADOPTED`.
- Implementation — `NOT AUTHORIZED`.
- Production — `NOT APPROVED / NOT AUTHORIZED`.
- Collaboration Protocol 2.1 — `DRAFT / NOT ACTIVE` unless owner explicitly installs it.
- Windows 2–4 — `NOT PROVEN reconcilable / NOT PROVEN unreconcilable`; G-D `OPEN / NOT PROVEN`; G-E and G-F unchanged.
- Global non-reuse enforcement for helper-only materializations without permanent project-level history — `OPEN / NOT PROVEN` (audit closed at `NOT PROVEN`; proof obligation `OPEN`).

## 5. Continuity source-of-truth status — critical

History: an earlier inventory found only an R10.14 set Project-backed (R10.17 existed only as conversation uploads), which caused a cross-chat rollback (Master §43.1). R10.18 repaired the pointers; R10.19 was later reported installed in the ChatGPT Project (owner-reported; not independently verified by the executor).

**Project installation status:** R10.20 is a conversation/Lab artifact set. Do not claim cross-chat continuity is updated to R10.20 until a fresh Project inventory confirms the exact R10.20 files are Project-backed. Until then, `PROJECT SYNC NOT COMPLETE` for R10.20.

**Collaboration Protocol:** the Project presence/current version of the Protocol 2.0 copy remains `NOT VERIFIED`. Do not rely on an old file ID pointer without a fresh inventory.

## 6. Live-state caution

This continuity update did not inspect Lab runtime, Production, DB, services, systemd or permissions. It makes no claim about live runtime state. Lab access was limited to reading/writing files under `/tmp/Project` and read-only repository HEAD/status checks confirming no change. No code, configuration, systemd, DB, Ledger, permission, test, production, commit or push operation was performed.

## 7. Session closeout — mandatory Project synchronization

When continuity material changes:
1. Update the phase-specific evidence/decision source first where appropriate.
2. Produce a new complete Current State snapshot and Master successor only when their pointers/statuses materially change.
3. Generate and verify a SHA-256 manifest.
4. **Ensure the new continuity files are actually attached to the Project**, not merely uploaded into the current conversation. If the assistant cannot perform Project attachment management, state `PROJECT SYNC NOT COMPLETE` and provide the exact files for the owner to attach.
5. Re-list Project files and verify that the intended current snapshot, matching Master and manifest are Project-backed. Retire/replace stale Project attachments only after the new package is present and verified.
6. Preserve historical versions and lineage; do not delete evidence to make the Project look tidy.

**Next single task:** none scheduled — resume only when an actual V3 implementation source exists or a separately approved design task exists. Implementation and production remain unauthorized.

## 8. R10.20 closeout summary

Variant A (owner-accepted 2026-12-16) is unchanged: a systemd unit name already materialized for a Pi Shadow launch preparation must never be reused, even after release/unload, including failed pre-append helper-only activations; each later attempt requires a fresh `launch_id` and mapped name.

The bounded global non-reuse audit is documentarily closed at `NOT PROVEN`. This is not technical feasibility closure, and it is not a finding that the requirement is infeasible. Option B still requires no permanent project-level identity history for helper-only activations; how global non-reuse of their materialized names is guaranteed without a new persistence authority is `OPEN / NOT PROVEN`. Do not assume random generation proves global uniqueness; do not add a registry or other store.

No gate or implementation authorization changes.
