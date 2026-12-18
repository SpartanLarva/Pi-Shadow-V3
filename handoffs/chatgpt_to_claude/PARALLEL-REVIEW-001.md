# PARALLEL-REVIEW-001 — Independent Documentary Reviews + Central Integration

**Task ID:** PARALLEL-REVIEW-001  
**Status:** READY FOR CLAUDE EXECUTION — DOCUMENT-ONLY  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Task branch:** `handoff/PARALLEL-REVIEW-001`  
**Base:** `main` at `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f` (verified when this handoff branch was created)  
**Channel:** A — `handoffs/chatgpt_to_claude/`  
**Task file:** `handoffs/chatgpt_to_claude/PARALLEL-REVIEW-001.md`

---

## 1. Objective

Apply the approved parallel-work method to Pi Shadow V3: conduct three independent, bounded documentary reviews concurrently, then perform one central integration review.

The purpose is to increase throughput without weakening evidence quality, authority boundaries, or architectural control.

This task is a review/handoff only. It does not reopen or alter any accepted decision and does not authorize implementation.

## 2. Authority and hard boundaries

Use the R10.25 continuity set as the current navigation/status pointer, while resolving authority against the phase-specific accepted records and Master authority. If a referenced source is absent or conflicting, mark it `NOT VERIFIED`; do not reconstruct it from memory.

The following boundaries are mandatory:

- Current phase remains `DOCUMENT-ONLY`.
- E2-D04 remains `OPEN`; D-02.A and D-01 remain `KEEP OPEN`; D-02.B, D-02.C and D-03 remain `OPEN`.
- D6.6b remains `NOT APPROVED`; implementation remains `NOT AUTHORIZED`; production remains `NOT APPROVED / NOT AUTHORIZED`.
- Do not repeat the closed global non-reuse audit or the bounded V3 source search.
- Do not invent a production `launch_id` generator, trusted helper caller, producer, consumer, persistence mechanism, or source of truth.
- Do not claim absence outside the exact scope previously searched.
- No code/configuration changes, tests/builds, DB/Access Ledger/journal operations, host/runtime/service/systemd inventory, permission/account changes, production actions, commits or pushes as part of this task.
- No new architecture, identifier, persistence authority, owner decision, or change to accepted gates.
- Do not modify existing project documents. Return review findings in the task response. If a proposed correction requires a new or changed document, describe it and wait for separate review/authorization.
- Do not create additional continuity documents merely to show activity.

## 3. Execution model

Run Lanes A, B and C as independent reviews in parallel, provided their source sets do not conflict. Each lane must remain within its own scope.

The integrator must then compare the three outputs for shared assumptions, duplicated work, contradictions, dependency relationships and any accidental scope crossing.

Parallelism applies to independent investigation, not to simultaneous mutation of shared files or architecture. No lane may make decisions on behalf of another lane or the project owner.

For every conclusion, use one of these evidence classifications:

- `SOURCE-VERIFIED`
- `DERIVED`
- `INFERRED`
- `OPEN`
- `NOT PROVEN`
- `NOT VERIFIED`

Cite exact source filename and section/heading; include line/page/hash when available. Clearly separate source facts from interpretation.

## 4. Parallel review lanes

### Lane A — Existing infrastructure reuse mapping

Perform a bounded documentary assessment of existing documented infrastructure capabilities against V3 C1/C2/C3 and Coordinator lifecycle requirements, following the active Master R10.25 §3.1 pointer.

Required work:

1. Identify each relevant capability and its exact documentary source.
2. Map each capability as:
   - reusable as-is;
   - reusable with constraints;
   - not reusable;
   - unknown / not evidenced.
3. Separate documented capability from assumption, proposal, and V2 precedent.
4. Identify which gaps are genuinely blocking and which can be investigated independently.
5. Identify dependencies between capabilities without proposing an unapproved architecture.

Restrictions:

- Documentary sources only.
- No host/runtime inventory, service inspection, source-code search, DB access or implementation.
- Do not assume a V2 capability exists in V3.
- Do not promote a proposed capability to implemented or verified status.

Deliverable: a concise capability-to-requirement matrix with evidence references, status, limitations and exact unresolved gaps.

### Lane B — Deployment-topology brief consistency review

Independently review:

- `PI_SHADOW_V3___Production_Deployment-Topology_Decision_Brief_DRAFT_03.md`
- `PI_SHADOW_V3___Topology_Brief_DRAFT_03_DECISION_READINESS_MATRIX.md`
- `PI_SHADOW_V3___Topology_Brief_DRAFT_03_DEPENDENCY_GRAPH.md`
- `PI_SHADOW_V3___Topology_Brief_DRAFT_03_INTERNAL_REVIEW.md`
- R10.25 Master / Current State and the owner KEEP OPEN decision record.

Required work:

1. Find stale statements, internal contradictions, dependency errors, unsupported conclusions, or status labels that overreach the evidence.
2. Check that the Brief and its extracts remain consistent with the owner KEEP OPEN directions.
3. Explicitly preserve D-02.A and D-01 as `KEEP OPEN`; they are not awaiting an owner response.
4. Preserve D-02.B, D-02.C and D-03 as OPEN and not ready where the evidence says so.
5. Do not reopen the global non-reuse audit or bounded source search.
6. Do not turn a proposal, readiness statement, or inferred dependency into an accepted decision.

Deliverable: findings table with severity, exact source location, evidence, consequence and recommendation. If no findings are supported, state `NO FINDINGS` and explain the reviewed scope.

### Lane C — systemd 259.5 local-documentation evidence review

Review the supplied evidence supplement:

`PHASE_1C_0_E2_D04_SYSTEMD_259_5_LOCAL_DOCUMENTATION_EVIDENCE_SUPPLEMENT_DRAFT_03.md`

Also inspect only the exact cited local documentation excerpts/files needed to validate claims in that supplement.

Required work:

1. For each material systemd 259.5 claim, identify the cited upstream/local source and verify whether the claim is supported.
2. Check that the supplement's wording is no broader than the source.
3. Distinguish:
   - upstream systemd capability;
   - documented behavior/version qualification;
   - a possible Pi Shadow design option;
   - an adopted/authorized Pi Shadow mechanism.
4. Flag unsupported inference, missing version/scope qualifiers, ambiguous terminology, or statements that could be misread as implementation authorization.
5. Preserve `ExecStartPre=!` as `NOT ADOPTED` where the authority record says so.

Restrictions:

- No new host operations, systemd commands against Lab/Production, runtime inspection, implementation or configuration changes.
- Do not infer that an upstream capability has been selected for Pi Shadow.
- Do not change any accepted E2-D04 decision.

Deliverable: claim-by-claim evidence matrix: claim, exact source, support level, safe wording/qualification, and consequence.

## 5. Central integration review

After all three lanes complete, the integrator must:

1. Compare their outputs and identify common assumptions, contradictions, duplicated effort and dependencies.
2. Resolve only factual/documentary inconsistencies directly supported by source evidence. Otherwise retain `OPEN`, `NOT PROVEN` or `NOT VERIFIED`.
3. Determine whether the lanes were genuinely independent and whether any future work must be serialized.
4. Produce a concise integrated result containing:
   - findings by lane;
   - exact evidence references;
   - status/classification;
   - impact and consequence;
   - whether any real blocker was removed;
   - recommended next bounded task.
5. State explicitly that no runtime, implementation, production or economic progress is claimed.
6. If a lane needs broader permissions, source inspection, implementation or an owner decision, stop only that lane at the boundary, preserve the other independent lanes, and report the exact missing evidence/authorization.

## 6. PASS criteria

The task passes only if:

- All three lanes return independent evidence-backed findings or explicit no-finding results.
- Every material conclusion has traceable source references and an evidence classification.
- No prohibited scope is crossed.
- No accepted decision, gate or authorization is changed.
- The integration identifies whether the lanes were independent and records any required serialization.
- The result distinguishes documentary progress from technical/runtime/economic progress.
- No real blocker is claimed removed unless the evidence demonstrates that it is removed.

## 7. FAIL / STOP criteria

Stop the affected lane if any of the following occurs:

- an authoritative source is missing, conflicting or cannot be verified;
- scope or authority is ambiguous;
- the lane would repeat a closed audit/search;
- the lane requires unauthorized runtime/source operations;
- a reviewer attempts to resolve an owner-reserved decision;
- a conclusion depends on an unsupported assumption.

Do not stop unrelated lanes solely because one lane is blocked. Record the blocked lane, exact reason, and evidence needed to resume it.

## 8. Required Claude response format

Return one integrated report with these sections:

1. **Execution summary** — lanes started/completed/blocked.
2. **Lane A findings** — matrix + evidence.
3. **Lane B findings** — findings/no-findings + evidence.
4. **Lane C findings** — claim-by-claim matrix + evidence.
5. **Cross-lane integration** — contradictions, dependencies, independence assessment.
6. **PASS/FAIL** — against every criterion in §6 and §7.
7. **Blockers remaining** — exact evidence or owner authorization needed.
8. **Next recommended task** — one bounded next action, or explicitly `NONE` if no safe action is presently justified.
9. **Scope attestation** — confirm no prohibited operations were performed.

Do not commit, push, merge, or modify other branches. This task branch is the handoff location; the execution report should be returned to ChatGPT for independent review before any further action.
