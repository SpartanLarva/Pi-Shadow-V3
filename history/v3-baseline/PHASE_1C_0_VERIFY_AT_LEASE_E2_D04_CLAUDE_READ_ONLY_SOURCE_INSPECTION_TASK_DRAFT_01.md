# Phase 1C-0 — E2-D04 Claude Read-Only Source Inspection Task (DRAFT 0.1)

**Date:** 2026-12-13  
**Status:** OWNER-AUTHORIZED BOUNDED SOURCE-INSPECTION HANDOFF — NOT EXECUTED  
**Active thread:** Phase 1C-0 / D6.6b / G0 closure — E2-D04  
**Authorization:** The owner explicitly authorized the specific read-only source inspection proposed in the 2026-12-13 conversation: trace the allocator → persistent UID-pool record → lease/Access Ledger → VERIFY-AT-LEASE E2 identity path. This authorization is limited to the scope and prohibitions in this task.

---

## 1. Objective

Establish from the existing source code and authoritative project documents whether the numeric `target_uid` used by VERIFY-AT-LEASE E2 is:

1. allocated by the persistent UID-pool allocator in the **initial user namespace of the Linux kernel instance that owns the persistent UID pool** (the owner-accepted authority coordinate); and
2. preserved unchanged, or transformed in a defined and evidence-backed way, from allocation through the UID-pool record, Access Ledger/lease creation, launcher/consumer path, and E2 invocation.

The owner accepted the authority coordinate on 2026-12-13 **with the condition** that the existing allocator → pool record → lease identity lineage be confirmed. This task verifies the existing implementation contract; it does not reconsider or change the owner decision.

## 2. Required inputs to read first

Read the current project instructions and collaboration protocol, then these exact phase documents:

- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R7.4.md`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_023.md`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_TARGET_UID_AUTHORITY_COORDINATE_DECISION_PROPOSAL_DRAFT_02.md`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_NAMESPACE_AND_TASK_CREDENTIAL_SEMANTICS_ANALYSIS_DRAFT_03.md`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_PER_CLASS_ENUMERATION_AND_FAILURE_CONTRACT_DRAFT_12.md`

Also inspect only the directly relevant existing UID-pool, journal, Access Ledger, lease, launcher and E2 source/design documents discovered in the project/repository. Do not broaden into unrelated E2 items.

## 3. Exact source path to trace

Produce a source-backed, end-to-end trace for:

`UID allocation → UID-pool allocation record/journal → Access Ledger and/or lease record → lease consumer/launcher → VERIFY-AT-LEASE E2 target_uid input`

For every edge, identify:

- producer function/module and exact source file + line range;
- actual caller(s), not merely imports or symbol definitions;
- data field/key and its type/units/meaning;
- whether the value is copied unchanged, parsed, normalized, mapped, translated, recomputed, or overwritten;
- persistence boundary and authoritative record identifier;
- consumer function/module and exact source file + line range;
- any namespace assumptions or explicit namespace references;
- any generation/epoch identity already present in the existing contract (do not propose inventing one);
- evidence that links one lease target UID to one specific pool allocation record.

Distinguish clearly between **defined**, **actually called**, **data producer**, and **data consumer**. A symbol being imported or present is not proof that it participates in the live source path.

## 4. Questions that must be answered explicitly

### A. Allocator coordinate

1. Which exact component allocates the persistent pool UID?
2. In which user-namespace coordinate is the allocator's numeric UID defined?
3. Is that coordinate explicitly established by code/API/runtime contract, or only inferred from execution context?
4. Does the implementation guarantee the pool UID is in the initial user namespace of the kernel instance owning the pool? Cite the exact code/contract. If not, state exactly what is and is not known.

### B. Pool record and journal

5. Which exact record is authoritative for the allocation?
6. Which field stores the UID, and is it persisted without transformation?
7. Is there an existing stable allocation identity/generation that binds later lease records to this allocation?
8. Are journal replay, recovery, reuse, release, or reassignment semantics relevant to whether the UID remains the same identity? Report only what the source establishes; do not run recovery or mutate journal state.

### C. Access Ledger / lease path

9. Which component creates the Access Ledger entry and/or lease carrying `target_uid`?
10. Is the value copied from the authoritative pool record or independently looked up/recomputed?
11. Is any user-namespace remapping, container-ID translation, serialization conversion, or numeric coercion performed?
12. What exact record/key/reference ties the lease's `target_uid` to the pool allocation record?
13. If the Access Ledger is authoritative for scientific access/exclusivity but not OS UID allocation, confirm the separation of responsibilities from source evidence.

### D. E2 consumption

14. Which exact function constructs or receives the E2 `target_uid` input?
15. Does E2 receive the same numeric value as the pool record? Trace every intervening transformation.
16. Is the authority namespace coordinate preserved as explicit metadata, derivable from a guaranteed contract, or absent?
17. Are there multiple producers/call paths that can supply `target_uid`? If so, enumerate them and identify which one is actually used in the relevant path.

## 5. Evidence standard

For each claim, provide:

- repository revision (`git rev-parse HEAD`) and working-tree status (`git status --short`) as read-only provenance;
- exact file path, symbol/function, and line range;
- a short excerpt or precise paraphrase of the relevant code;
- caller → producer → persistence → consumer linkage;
- classification: `PROVEN`, `PARTIALLY PROVEN`, `NOT ESTABLISHED`, or `CONTRADICTED`;
- any ambiguity, alternate path, or missing link.

Do not infer namespace semantics solely from a numeric UID, a variable name, a comment, a container path, or the observer's current namespace. Do not infer a live call path solely from imports, tests, dead code, or a symbol definition. If source code and design documents disagree, report the conflict without silently reconciling it.

## 6. Strict scope and prohibitions

**Allowed:** read-only inspection of relevant repository source and relevant project documents; read-only search/navigation; read-only Git revision/status commands for provenance.

**Not authorized:**

- any source, document, configuration, or test-file edits;
- running the application, scripts, unit/integration tests, migrations, or build commands;
- DB queries or DB access of any kind;
- systemd/service/process inspection, runtime commands, `/proc` inspection, or live host inventory;
- permission, ownership, mount, namespace, container, or service changes;
- privileged commands, `sudo`, writes, cleanup, journal replay, allocation/release operations;
- network calls, production access, deployment, restart, or operational intervention;
- commit, push, branch creation, or changes to the working tree.

Do not open, print, or copy secrets, credentials, tokens, private keys, or unrelated environment/config values. If a relevant source file contains secrets, inspect only the minimum surrounding code and redact values.

If answering a question requires runtime/DB evidence, stop and identify that as a separate authorization requirement. Do not attempt it under this task.

## 7. Required report format

Return a concise but complete report with these sections:

1. **Verdict:** `LINEAGE PROVEN`, `LINEAGE PARTIALLY PROVEN`, `LINEAGE NOT ESTABLISHED`, or `CONTRADICTED`.
2. **Revision and working-tree provenance.**
3. **Call-path map:** allocator → pool record → Access Ledger/lease → launcher → E2.
4. **Namespace-coordinate finding:** exact evidence for the allocator coordinate and whether it is the owner-accepted initial-user-namespace coordinate.
5. **UID preservation/transformation table:** each hop, source field, destination field, operation, and evidence.
6. **Allocation-to-lease identity binding:** exact existing key/reference/generation, or explicit absence.
7. **Actual callers and alternate paths:** distinguish imports from actual calls and producers from consumers.
8. **Findings and unresolved gaps:** severity `BLOCKING`, `MATERIAL`, or `INFORMATIONAL`; explain evidence and consequence.
9. **Minimal documentary consequence:** what Analysis Draft 0.3 can safely state, and what must remain OPEN. Do not edit the document.
10. **Explicit statement of prohibited operations not performed.**

Attach exact file/line citations for every material claim. Do not report a PASS merely because no contradictory code was found.

## 8. Acceptance criteria for this inspection

The inspection is complete only if it can answer, with source evidence:

- where the UID is allocated;
- the namespace coordinate of that value;
- whether the pool record preserves that value;
- how the lease is bound to the exact pool allocation;
- whether the Access Ledger/lease path transforms the value;
- which actual E2 caller supplies it and whether the same value reaches E2.

If any link is absent or ambiguous, the correct outcome is `LINEAGE PARTIALLY PROVEN` or `LINEAGE NOT ESTABLISHED`, with the exact missing edge identified. Do not fill gaps by assumption.

## 9. Authority and status after the task

This handoff authorizes **only** the bounded read-only source inspection described above. It does not:

- approve E2-D04 or Per-Class Draft 0.12;
- resolve task/thread credential semantics, procfs/PID namespace visibility, mapping completeness, snapshot/race boundaries, or reviewer/technical acceptance authority;
- change any Register or Human Decision Sheet status;
- authorize implementation, tests, DB/runtime inspection, permissions, production, commit, or push.

Expected next step after Claude returns: ChatGPT reviews the evidence against the owner-accepted authority coordinate and Draft 0.3, adjudicates whether the lineage dependency is proven, and prepares only the minimum documentary update. If the source report exposes a runtime-only gap, request separate owner authorization before any runtime inspection.
