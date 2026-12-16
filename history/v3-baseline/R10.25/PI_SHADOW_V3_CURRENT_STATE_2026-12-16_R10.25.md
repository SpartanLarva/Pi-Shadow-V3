# PI SHADOW V3 — CURRENT STATE

**Snapshot date:** 2026-12-16  
**Revision:** R10.25  
**Status:** DERIVED OPERATIONAL SNAPSHOT — NOT AN AUTHORITY DOCUMENT  
**Purpose:** reliable recovery of active work in a new chat. This snapshot must be present in the Project, not only as an upload in an earlier conversation.  
**Important:** R10.20 and R10.21 Project installations in the ChatGPT Project are reported **VERIFIED** (Master R10.22 §§46–47; the R10.20 hashes were also confirmed by the executor against the Lab copies, the R10.21 hashes could not be). The R10.22 files on Lab were verified for integrity (3/3 manifest match, 2026-12-16 07:07:38 Europe/Sofia, host `lab`; Master R10.23 §48.1). Project installation of R10.22 and of this R10.23 package is **NOT VERIFIED**.

## 1. Start here — mandatory new-chat recovery

1. Inspect the actual Project file inventory. Do not assume that conversation uploads are available to another chat.
2. Locate this exact file: `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.25.md` and verify it against `PI_SHADOW_V3_R10.25_SHA256SUMS.txt`.
3. Read `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.25.md` (§§46–47 record the R10.20/R10.21 Project-installation reports; §48 records the R10.22 Lab verification, Draft 0.4 status and the readiness assessment; §49 records Topology Brief Draft 0.3 and its readiness result; §50 records the owner KEEP OPEN directions for D-02.A and D-01).
4. Read the installed Project Instructions and current Collaboration Protocol only if their Project copies are present and their status/version is verified. The candidate `01_PI_SHADOW_V3_PROJECT_INSTRUCTIONS_DRAFT_03.md` is **PROPOSED / NOT INSTALLED**; it is not active policy.
5. Open only the phase-specific sources listed in §3 that are needed for the current review.
6. If R10.25 is absent, use the latest verified Project-backed continuity set (currently R10.21; R10.22, R10.23 and R10.24 Project installation are NOT VERIFIED) and report its exact revision; do not reconstruct R10.25 from chat memory or assume conversation attachments carry across chats.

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

- **Mapping Feasibility Draft 0.4** (`PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_DRAFT_04.md`, SHA-256 `9c556051cc66c253177724a7987832a4a2a2317e9d221ce2128d01241e6864c9`): `DOCUMENTARY FEASIBILITY SPECIFICATION / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION`. Corrections: Option B's old reuse wording is superseded by Variant A; §10 records but does not alter or extend Variant A. Predecessor Draft 0.3 (`836f7bf741ee38e65c6b47039a80a7c792bc098881189f213f6624c7bace5dc8`) is immutable. Status record SHA-256 `94d10765b67c3b64bad978e0f74405b9d896e58b6afbcf908ec8eb68ddc27448`.
- **Next-phase readiness assessment** (SHA-256 `a6b60e627f2d6c680c7ac4e769cc147f5ce41726878fc9e82420629c9b73d68d`): technical/proof phase not responsibly boundable now; single blocking evidence gap = no actual V3 producer/caller source (production `launch_id` generator, trusted helper-only caller). One documentary option (owner decision brief on Draft 0.4 §9 items 1–5) exists only if the owner explicitly approves it; not scheduled, not recommended by the assessment.
- **R10.22 Lab verification record** (SHA-256 `c1714f8aab81bb0c1091219a5bc1481c630798b99accd17c62ba211c8f292471`): E1 `NOT VERIFIED` at Draft 0.3 time (preserved); E3 3/3 manifest match on 2026-12-16 07:07:38 +0200.

- **Production Deployment-Topology Decision Brief Draft 0.3** (`PI_SHADOW_V3___Production_Deployment-Topology_Decision_Brief_DRAFT_03.md`, SHA-256 `d24526adc661a056f1beb1c3aceb6f8b13e847662277111219d7cd4da7ed4aed`, 36,437 bytes): `PROPOSED / NOT APPROVED`, document-only; successor of Draft 0.2 (preserved). Ready for an owner decision: **D-02.A** (options A persistent / B on-demand / C keep OPEN; Owner Decision Review Draft 0.6, technical recommendation C) and the **D-01 configuration-source principle** only. NOT ready (wait for technical evidence): D-02.B, D-02.C, D-03 and all D-01 values. Companions: change map `228c2264…`, internal review `87d1061e…`, source inventory `f2f04f60…`, hash manifest `a98d3cb9…`, readiness matrix `e1e447d7…`, dependency graph `64b0dd63…` (full hashes in Master §49.1). Not a recommendation; no owner decision created.

- **Owner direction record — D-02.A and D-01 KEEP OPEN** (`PHASE_1C_0_E2_D04_OWNER_DECISION_RECORD_D02A_D01_KEEP_OPEN_2026-12-16_R10.25.md`, SHA-256 `4b6271937178b2dae6c0f2d81f5eb28c102cfa1e0442806302c492416e182476`, 8,446 bytes): the owner accepted the technical recommendation on Brief Draft 0.3 and selected Option C --- KEEP OPEN --- for D-02.A (coordinator lifecycle) and D-01 (configuration-source principle). Both items stay **OPEN** and are **not awaiting an owner response**. This is a deferral of selection, not technical acceptance of Persistent, On-demand, an existing V3 configuration authority or a dedicated configuration. D-02.B, D-02.C, D-03 and all D-01 values remain OPEN and not ready. No identifier assigned. The Brief Draft 0.3 bullet above is a historical baseline; its "ready for an owner decision" wording is superseded for the next-step pointer by this bullet.

**OPEN proof obligation (global non-reuse):** before any future implementation of this identity path is authorized, its actual producer/caller/consumer lifecycle must demonstrate: a fresh `launch_id` per attempt; deterministic and reversible unit-name mapping; permanent non-reuse after materialization including failed helper-only activations and release/unload; compatibility with UNIT-SCOPE-05 Option B; no unapproved persistence authority; no reliance on random generation alone as proof of global uniqueness. If the accepted constraints cannot be satisfied together, return the contradiction for owner decision; do not resolve it unilaterally.

**Immediate next action:** none scheduled; no owner decision is awaiting a response (D-02.A and D-01 recorded as KEEP OPEN; the owner may reopen either at any time). The technical/proof phase of the unit-name thread resumes only when an actual V3 implementation source exists or a separately approved design task exists. Do not begin implementation.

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
- Variant A / Option B compatibility at the enforcement/mechanism level — `OPEN / NOT PROVEN` (neither compatible nor contradictory shown).

## 5. Continuity source-of-truth status — critical

History: an earlier inventory found only an R10.14 set Project-backed (R10.17 existed only as conversation uploads), which caused a cross-chat rollback (Master §43.1). R10.18 repaired the pointers. R10.19 installation was initially owner-reported; R10.20 installation is now independently verified by exact Project inventory and SHA-256 checks (Master R10.21 §46).

**Project installation status:** R10.20 and R10.21 Current State, Master, README and manifest sets are Project-backed and their exact content hashes are verified. R10.21 installation is recorded in Master R10.22 §47. R10.22 Project installation is **NOT VERIFIED** (the executor checked only the Lab copies). This R10.23 package is prepared in this conversation; its Project installation is **NOT YET VERIFIED** until its exact files are uploaded and a fresh Project inventory plus hash check confirms them.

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

**Next single task:** none scheduled (D-02.A and D-01 KEEP OPEN recorded); the technical/proof phase resumes only when an actual V3 implementation source exists or a separately approved design task exists. Implementation and production remain unauthorized.

## 8. R10.20 closeout summary (historical; current Project sync corrected in R10.21)

Variant A (owner-accepted 2026-12-16) is unchanged: a systemd unit name already materialized for a Pi Shadow launch preparation must never be reused, even after release/unload, including failed pre-append helper-only activations; each later attempt requires a fresh `launch_id` and mapped name.

The bounded global non-reuse audit is documentarily closed at `NOT PROVEN`. This is not technical feasibility closure, and it is not a finding that the requirement is infeasible. Option B still requires no permanent project-level identity history for helper-only activations; how global non-reuse of their materialized names is guaranteed without a new persistence authority is `OPEN / NOT PROVEN`. Do not assume random generation proves global uniqueness; do not add a registry or other store.

No gate or implementation authorization changes.


## 9. R10.21 Project-installation verification update (historical staging-time text; superseded by R10.22)

The exact four R10.20 continuity files are present in the active ChatGPT Project inventory. The three content files were materialized from their Project file IDs and matched the R10.20 SHA-256 manifest; the manifest's own SHA-256 was separately computed. R10.20 Project installation is therefore **VERIFIED**. The R10.20 Current State and README still contain staging-time `PROJECT SYNC NOT COMPLETE` wording; those historical files are intentionally unchanged and are superseded for current status by this R10.21 snapshot and Master §46.

Three supporting audit artifacts were not present in the active Project inventory snapshot: the standalone closeout record and global non-reuse audit Drafts 0.1 and 0.2. Their archival location/availability is **NOT VERIFIED**. This does not establish deletion or loss; do not recreate or rewrite them merely to restore Project inventory.

At R10.21 package creation, R10.21 itself remained **NOT YET INSTALLED**. This was a staging-time statement and is superseded by the verified installation recorded in Master R10.22 §47; R10.21 is not edited in place.

No E2-D04 technical verdict, proof obligation, accepted decision, gate or authorization changes. The audit remains `NOT PROVEN`; the proof obligation remains `OPEN`; implementation and production remain unauthorized.


## 10. R10.22 package installation status (historical; R10.22 numbered this section 7 a second time, renumbered in R10.23)

R10.22 is the current prepared documentary successor. Its Project installation is **NOT YET VERIFIED** at package creation. After the owner uploads/attaches the exact four R10.22 files, a fresh Project inventory and exact SHA-256 verification are required. Do not treat this conversation package as Project-backed until that verification is complete. R10.21 remains preserved unchanged and its Project installation is VERIFIED.

## 11. R10.23 package status

R10.23 is the current prepared documentary successor. Its Project installation is **NOT YET VERIFIED**: `PROJECT SYNC NOT COMPLETE`. After the owner uploads/attaches the exact R10.23 files, a fresh Project inventory and exact SHA-256 verification are required. R10.22 and all earlier files are preserved unchanged. Next action unchanged: resume only when an actual V3 implementation source exists or a separately approved design task exists; no gate or authorization changes.

## 12. R10.24 package status

R10.24 is the current prepared documentary successor. Its Project installation is **NOT YET VERIFIED**: `PROJECT SYNC NOT COMPLETE`. After the owner uploads/attaches the exact R10.24 files, a fresh Project inventory and exact SHA-256 verification are required. R10.23 and all earlier files are preserved unchanged; R10.23's Project installation is also NOT VERIFIED. No gate or authorization changes.

## 13. R10.25 package status

R10.25 is the current prepared documentary successor. Its Project installation is **NOT YET VERIFIED**: `PROJECT SYNC NOT COMPLETE`. After the owner uploads/attaches the exact R10.25 files, a fresh Project inventory and exact SHA-256 verification are required. R10.24 and all earlier files are preserved unchanged; the Project installation of R10.23 and R10.24 is also NOT VERIFIED. No gate or authorization changes.
