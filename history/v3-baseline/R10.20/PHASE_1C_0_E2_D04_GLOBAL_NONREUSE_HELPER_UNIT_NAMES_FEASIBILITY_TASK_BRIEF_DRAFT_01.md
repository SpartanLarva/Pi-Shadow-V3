# E2-D04 — Global Non-Reuse Feasibility Audit for Materialized Helper Unit Names
**Task brief:** Draft 0.1  
**Date:** 2026-12-16  
**Mode:** DOCUMENT-ONLY / SOURCE-BOUNDED  
**Status:** PREPARED HANDOFF — NOT A RUNTIME OR IMPLEMENTATION AUTHORIZATION

## 1. Objective
Determine whether the already-accepted Pi Shadow identity and generator responsibilities can satisfy the owner's newly accepted Variant A rule — never reuse any already-materialized systemd unit name, including a failed pre-append helper-only activation, even after release/unload — while preserving the accepted `HD-E2-D04-UNIT-SCOPE-05` Option B boundary that no permanent project-level identity history is required for helper-only activations.

The purpose is to expose feasibility or a precise contract contradiction, not to invent a mechanism.

## 2. Authoritative decisions to preserve
1. Launch Attempt Identity Option A: `launch_attempt_ref = launch_id`; correlation identifier only; no independent durability.
2. Alternative 1 + Reading X: deterministic/reversible unit-name mapping in an existing host-managed representation; no new identity abstraction or persistence mechanism.
3. `HD-E2-D04-UNIT-IDENTITY-03` Option A: distinct, globally non-reused worker unit identity per durable Ledger launch/resume attempt.
4. `HD-E2-D04-UNIT-SCOPE-05` Option B: permanent non-reuse applies to durable Ledger launch/resume attempts; failed pre-append activation is aborted preparation, must not reach worker `ExecStart=`, has no Broker authorization; no permanent project-level identity history is required for helper-only activations.
5. Owner's 2026-12-16 Variant A clarification: **a unit name already materialized for any Pi Shadow launch preparation is never reused, even after systemd release/unload; this includes failed pre-append helper-only activations.** A later attempt uses a fresh `launch_id` and mapped unit name.

Do not weaken, reinterpret, or silently supersede any of these.

## 3. Exact question
Can the existing `launch_id` producer/generator guarantee that a previously materialized `launch_id` (and therefore its deterministically mapped unit name) is never generated again across helper-only activations, without:
- a permanent project-level identity history for helper-only activations;
- a new registry, journal, manifest, metadata store, durable allocator or independent persistence authority;
- relying on unit manager state or journal retention after release/unload;
- assuming random generation is a proof of global uniqueness?

If yes, identify the already-existing source/contract and exact proof. If no, state the minimal incompatible requirements and why.

## 4. Allowed evidence and method
Use only already-reviewed documents and source references listed below, plus exact existing source files already present in the approved task context if necessary. First identify the actual producer of `launch_id` and distinguish:
- imported vs actually called;
- generator vs consumer;
- pre-append uniqueness checks vs post-append Ledger uniqueness checks;
- identity creation vs persistence/recovery.

Trace the precise lifecycle:
`launch_id generation → unit-name materialization → systemd activation → possible pre-append abort → release/unload → later launch_id generation`.

For every claim, label `SOURCE-VERIFIED`, `OWNER-ACCEPTED`, `INFERENCE`, `NOT VERIFIED`, or `OPEN`. Provide exact file/line/function references. Do not infer the generator behavior from a regex or from the Ledger's post-append duplicate check.

## 5. Required outputs
1. Producer/caller/consumer trace for `launch_id`.
2. Existing uniqueness guarantee and its temporal scope (before materialization, after materialization, after release/unload).
3. Whether a helper-only materialized name leaves any existing retained evidence that can enforce non-reuse without permanent project-level history.
4. A compatibility matrix for Variant A × Option B × Launch Attempt Identity Option A.
5. One of:
   - `FEASIBLE — EXISTING MECHANISM PROVEN`, with exact proof and no new persistence; or
   - `NOT FEASIBLE UNDER CURRENT ACCEPTED CONSTRAINTS`, with the precise contradiction; or
   - `NOT PROVEN`, identifying the single missing source/evidence needed.
6. Minimal next step recommendation. No design implementation.

## 6. Prohibited scope
Do not:
- edit code/configuration/unit files;
- run tests/builds;
- query or modify DB, Access Ledger, journal, systemd manager, host or filesystem runtime state;
- inspect `/proc`, permissions or production;
- create any registry, journal, durable allocator, manifest or identity store;
- choose a new architecture or weaken owner decisions;
- authorize pre-start Ledger append, implementation or production;
- commit or push.

If the current documents do not prove the generator or caller path, stop and report the gap. Do not broaden searches.

## 7. Primary sources
- `PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_AND_CONSTRAINTS_DRAFT_02.md` — SHA-256 `cf78dc7012f01b3bdafcfa46d92dc73889edcd3bdb4caa8fdc3cc450a2d59165`.
- `PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-16_R10.19.md` — owner decision record.
- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.19.md` — §44.
- `PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.19.md` — active task summary.
- The already-cited Access Ledger contract/source references embedded in Feasibility Draft 02; do not treat historical research files as accepted/deployed implementation.

## 8. Completion condition
Return the evidence-backed verdict and exact proof gap. Preserve all source artifacts. No code change, runtime operation, DB/systemd action, test, commit or push.
