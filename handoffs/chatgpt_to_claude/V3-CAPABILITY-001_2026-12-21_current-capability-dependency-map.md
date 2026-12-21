# V3-CAPABILITY-001 — Current V3 capability and dependency map

**Task ID:** V3-CAPABILITY-001  
**Base:** `development/v3-build` at `53e63f9bfcfd5bea0061885a1238e953abba37ad`  
**Branch:** `task/V3-CAPABILITY-001-current-capability-map`  
**Owner:** Claude (bounded source inventory and report); ChatGPT (independent review and next-task definition)  
**Status:** OPEN

## 1. Objective

Establish, from the current V3 repository source only, what executable research capabilities actually exist, how their real callers/producers/consumers connect, and what concrete dependency is missing before the next justified V3 implementation increment can be selected.

This is a current-source investigation, not a reconstruction from V2 or the historical baseline. The result must distinguish implemented behavior from documentation, proposals, test-only code, historical artifacts and inferred relationships.

## 2. Context

- The latest completed work is V3-FEATURE-004. It is accepted on its task branch; it has not been merged into `development/v3-build`.
- `NEXT_ACTIONS.md` currently designates no subsequent implementation task.
- The repository contains current `collectors/`, `data_contract/`, `protocols/` and `registry/` code. The historical architecture reconstruction draft is explicitly documentary, draft and not approved; it cannot be treated as target architecture.
- The Owner expects ChatGPT to drive technical sequencing and will answer critical questions reserved to the Owner.
- V2 downstream readers, workers and runtime components are excluded. Collector migration remains deferred under DL-027.
- Four access-control decisions reserved to the Owner remain open. Do not decide them or wire Phase 1A policy.

## 3. Scope

Read only the current source and directly relevant tests/specifications needed to map:

1. **Data acquisition and access:** current collector entry points and the actual path by which protocol code obtains data, including the observation-territory enforcement boundary.
2. **Research/protocol execution:** executable protocol entry points, their actual inputs, shared helpers, outputs and result artifacts. Classify protocol families by what they really do; do not infer a unified pipeline from naming.
3. **Evidence and reproducibility:** how a run is identified, what run metadata/hashes/logs/results are emitted, and which outputs are consumed by another executable component versus merely inspected manually.
4. **Downstream capabilities:** determine from actual source whether any current implementation performs hypothesis registration/management, scientific validation, StrategySpec creation/versioning, economic evaluation, Factory compilation/package, Conformance, Final Confirmation, Candidate Review, Human Approval or Dry Run. Treat the stage names only as search concepts, not as approved architecture.
5. **Actual dependencies:** trace concrete producer → artifact/API → consumer links for the representative active protocol workflows, prioritizing EXP-0001 and EXP-0002 where useful. Include other protocol families only where a direct dependency or shared capability makes them relevant.
6. **Next build dependency:** identify the single smallest concrete capability that blocks or most directly enables further V3 progress, if the evidence supports one. If it does not, say so and state the exact unresolved fact or Owner decision.

For each material finding, cite exact repository path and function/class/line locator. Include negative findings only with the bounded search method and paths/terms checked.

## 4. Restrictions

- Evidence/source review only: **no code, tests, configuration, data, registry, result or documentation changes**.
- Do not execute protocol scripts, real-data jobs, audits or collectors.
- Do not access Lab, databases, runtime, host, network, exchange, credentials or Production.
- Do not inspect untracked/private registry contents.
- Do not modify or infer the four Owner-reserved access-control decisions.
- Do not wire Phase 1A policy or alter the loader.
- Do not migrate V2 collectors or introduce V2 readers/workers/downstream components.
- Do not propose or implement new architecture, schemas, registries, ledgers or persistence mechanisms.
- Do not treat the historical architecture reconstruction draft, historical V2 documents, a protocol spec, test fixture or result file as proof of implemented behavior.
- Do not make economic/production decisions from scientific outputs.
- Preserve the territory invariant and all current governance boundaries.

## 5. Expected deliverable

Publish one append-only Channel B report:

`handoffs/claude_to_chatgpt/V3-CAPABILITY-001-REPORT.md`

The report must include:

1. Exact source branch/ref and commit inspected.
2. Method and bounded file/path scope.
3. A compact capability matrix with columns: capability; actual implementation entry point; inputs; outputs; actual consumers; evidence/status.
4. A dataflow map of the real current path from collector/data contract to selected protocol outputs, with unsupported edges explicitly marked NOT FOUND / NOT PROVEN.
5. A distinction between:
   - executable implementation;
   - specification/documentation only;
   - tests/fixtures only;
   - historical artifacts/results;
   - unverified or absent capability.
6. A focused account of run identity, provenance, hashes, logs and output-consumption behavior.
7. The most material current dependency gap, supported by direct evidence, and the smallest next task candidate. If multiple options remain, rank no more than three and explain why one is preferred.
8. Owner decisions, if any, that genuinely block the preferred next step. Do not ask the Owner questions that can be answered from source.
9. Explicit limitations and anything not inspected.

No changes other than the report are permitted.

## 6. Acceptance criteria

- Claims are grounded in current V3 source at the named commit, not historical summaries.
- Actual callers, producers and consumers are traced; imports or filename matches alone are not presented as runtime dataflow.
- Existing protocol roles and separate outputs are preserved in the description.
- The report does not imply the historical lifecycle draft is accepted architecture.
- V2 runtime/downstream components are not carried forward.
- The four reserved access-control decisions remain untouched.
- The next-task recommendation is one bounded dependency, not a speculative roadmap or new architecture.
- Unknown remains UNKNOWN / NOT VERIFIED.
- No out-of-scope access, execution or modifications occur.

## 7. Required verification

This is a read-only source task. Do not run tests or executable workflows. Verify the inspected commit/ref and report the exact paths reviewed. Report any inability to inspect a required source path rather than guessing.

## 8. Handoff

After committing and pushing the report on this task branch, provide its commit SHA, changed path, exact source ref, evidence locations, limitations, and recommended next step. Do not merge or publish to `development/v3-build` or `main`.
