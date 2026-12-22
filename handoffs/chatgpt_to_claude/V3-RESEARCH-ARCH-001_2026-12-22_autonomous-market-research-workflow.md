# V3-RESEARCH-ARCH-001 — First autonomous market-research workflow

**Task ID:** V3-RESEARCH-ARCH-001
**Date issued:** 2026-12-22
**Issued by:** ChatGPT (within the Owner-approved scope to prepare a bounded architecture project)
**Priority:** P0

## Objective

Produce an evidence-backed, non-binding architecture proposal for the first V3 research workflow that allows the system itself to explore market observations, discover candidate phenomena, formulate testable hypotheses and execute repeatable scientific checks. The steady-state research loop must not depend on a human manually discovering the phenomenon or writing each hypothesis; human involvement remains limited to decisions and boundaries that are explicitly reserved or not yet approved.

## Context

The Owner's central objective is to build a system that researches the market, rather than having the Owner and ChatGPT perform market research manually. This objective is the acceptance lens for this task.

Use the current repository as the source of truth and the following bounded evidence:

- `PROJECT_ENTRY.md`, `PROJECT_INSTRUCTIONS.md`, `PISHADOW_V3.md`, `CLAUDE.md`
- `NEXT_ACTIONS.md`, relevant sections of `CURRENT_STATE.md`, and the governing entries in `DECISION_LOG.md`
- `architecture/V3_ARCHITECTURE_RECONSTRUCTION_DRAFT_01.md` (documentary reconstruction only; not approved architecture)
- `handoffs/claude_to_chatgpt/V3-CAPABILITY-001-REPORT.md` on branch `task/V3-CAPABILITY-001-current-capability-map` (source inventory; its classifications and limitations must be preserved)
- Relevant current source only: `collectors/`, `data_contract/`, and the specific protocol files needed to trace the existing market-data-to-research path, especially the EXP-0001 and EXP-0002 chains.

Relevant decisions:
- DL-018: `get_observation_territory()` is the sole authority for observation territory; loaded symbols must remain a subset.
- DL-020: V2 readers, workers and downstream/runtime components are excluded; only selectively reviewed and adapted collectors may be considered.
- DL-027: collector migration is deferred until a concrete V3 capability requires a specific collector.
- DL-029: accepted/frozen work is a current baseline, not permanently immutable; reconsideration requires evidence and a separately scoped task.
- DL-016: routine work is authorized only within the approved scope; it does not authorize architecture or policy decisions.

## Scope

1. Reconstruct the smallest real V3 path from market observations through current data access into existing research protocols. Identify exact producers, callers, consumers, inputs, outputs and manual handoffs. Do not infer a runtime edge from an import or a filename.
2. Identify which parts of an autonomous discovery → hypothesis → scientific-validation loop are already executable, which are specification-only, and which are absent.
3. Propose one first end-to-end research workflow that can operate repeatedly without a human manually selecting every phenomenon or authoring every hypothesis. Explain how the system:
   - explores the approved observation territory and available market data;
   - detects and describes candidate phenomena using explicit, testable criteria;
   - turns candidates into machine-readable, falsifiable hypotheses;
   - evaluates data sufficiency and applies suitable controls/null models;
   - runs repeatable scientific checks and preserves the evidence and lineage;
   - records negative, inconclusive and failed outcomes rather than silently dropping them;
   - uses results to guide subsequent automated research without treating a promising result as economic or production approval.
4. Define the proposed stage boundaries and minimum input/output contracts for this first workflow. For each boundary, identify the actual current capability that can be reused, the gap, and the smallest justified addition or change.
5. Define measurable acceptance criteria for the first working vertical slice. Measures must demonstrate autonomous research activity and scientific traceability, not merely that scripts execute or documents exist.
6. Compare only the smallest credible implementation alternatives where the evidence leaves a genuine choice. Identify any architecture, persistence, source-of-truth, policy, risk or scope decision that must be reserved for the Owner.

## Restrictions

- This is evidence and design only. Do not implement code, change configuration, run tests, execute collectors or protocols, access raw market data, inspect binary artifacts, or access Lab, databases, services, networks, exchanges or Production.
- Do not modify existing EXP-0001, EXP-0002, ABS-H2 or other protocol scripts, outputs or historical evidence. DL-029 does not itself authorize a retrofit.
- Do not begin collector migration. Do not use V2 readers, workers, feature stores, downstream readers or other V2 runtime components.
- Do not create a registry, ledger, database, orchestration layer, framework or other persistence mechanism as a presumed solution. First demonstrate the precise gap; present any new mechanism only as a clearly labelled option requiring Owner approval.
- Do not decide or imply approval of the target architecture, lifecycle stages, policy, schemas, storage ownership, compute budget, risk limits or production path.
- Preserve the territory invariant: every observation-aware read must remain within `get_observation_territory()`.
- Scientific validation, economic evaluation and production decisions remain separate. Do not use PF/ROI as Factory selection criteria. No automatic process may approve or deploy to Production.
- Do not treat the reconstruction draft, capability report or any other proposal as an accepted architecture. Label source facts, inferences, proposals and unresolved questions separately.
- Do not include private paths, internal addresses, host/account names, secrets, raw market data, trading positions or balances in the public repository.

## Expected deliverables

1. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-REPORT.md` — source-backed evidence and dataflow findings, with exact paths/symbols and limitations.
2. `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_01.md` — a non-binding proposal for the first autonomous research workflow, including:
   - purpose and explicit non-goals;
   - current-state capability map for this workflow;
   - workflow diagram and stage responsibilities;
   - proposed contracts (inputs, outputs, identity, lineage, status and failure outcomes);
   - how discovery and hypothesis generation are automated;
   - scientific controls, null models, data sufficiency and repeatability;
   - feedback loop for subsequent research;
   - minimal implementation sequence and measurable acceptance criteria;
   - alternatives, unresolved evidence and Owner-reserved decisions.
3. No source-code, test, configuration, data, result, registry, decision-log or production changes.

## Acceptance criteria

- Every claimed existing capability and dataflow edge is tied to inspected source evidence; unsupported edges are labelled NOT PROVEN.
- The proposal describes an actual autonomous market-research loop, not a human-authored sequence of one-off experiments.
- It distinguishes automatic system activity from human-reserved decisions and does not quietly make the human the discovery/hypothesis engine.
- It reuses existing V3 capabilities where justified and demonstrates each proposed new mechanism is necessary rather than assumed.
- It explicitly respects DL-018, DL-020, DL-027, DL-029 and the public-repository rules.
- It preserves the separation between scientific evidence, economic evaluation and production decisions.
- It is clearly marked PROPOSED / NOT APPROVED and makes no Owner decision.
- The report states all inspected paths, exact source ref, methods, exclusions and limitations; no unrun tests or inspections are claimed.

## Required verification

- Verify the source branch/ref before inspection and record the exact commit SHA.
- Recheck each important producer → consumer edge in source; identify actual call sites and file reads/writes.
- Cross-check the proposal against the current capability report and governing decisions; do not broaden the task into a repository-wide audit.
- Review both deliverables for unsupported claims, scope drift, private information and accidental implication of approval.
- Report explicitly: no code or tests run; no raw data/binary artifacts accessed; no runtime/Lab/DB/network/Production access; unless any of those restrictions were violated, in which case stop and report the deviation.
