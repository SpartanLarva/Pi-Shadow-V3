# V3-ACCESS-001 — Trace registry authorization into the active V3 data-access path

**Task ID:** V3-ACCESS-001  
**Date issued:** 2026-12-20  
**Issued by:** ChatGPT (within Owner-approved non-production V3 scope)  
**Priority:** P0

## Objective

Establish, from current V3 source evidence, how the implemented `registry/v2` contract and Phase 1A access policy relate to the actual data loaders and their callers. Identify the smallest safe next engineering step, without assuming that an unapproved draft is an accepted architecture.

## Context

- The Owner-approved direction is to continue building V3 without speculative V2 collector migration. Under [DL-020](../../DECISION_LOG.md) and the sequencing clarification [DL-027](../../DECISION_LOG.md), a collector is reviewed/adapted only when a concrete V3 capability requires it.
- [DL-017](../../DECISION_LOG.md) authorizes scoped non-production V3 implementation; the territory invariant and sole authority in [DL-018](../../DECISION_LOG.md) remain mandatory.
- `data_contract/registry_contract.py` defines strict `registry/v2` records; `data_contract/access_policy.py` is a pure fail-closed policy layer.
- `data_contract/loader.py` currently documents and implements a legacy hypothesis-file guard and access log. [docs/V3_PHASE_1A_ACCESS_POLICY.md](../../docs/V3_PHASE_1A_ACCESS_POLICY.md) explicitly records that the loader and registration writer were unchanged in Phase 1A.
- A previous bounded E2-D04 review found no production caller composing the registry/access-policy path with the V3 Ledger. This task is limited to the separate registry-to-data-loader path and must not reopen E2-D04.

## Scope

1. Trace actual imports, callers and producers/consumers for:
   - `registry_contract.py`
   - `access_policy.py`
   - `data_contract/loader.py`
   - the existing hypothesis registration and access-log files/APIs.
2. Identify which authorization checks are actually active on each relevant loader path, including the observation-territory check.
3. Establish whether any V3 code writes valid `registry/v2` registration/revocation records, and whether the pure policy is called by any active loader.
4. Compare the active implementation with the existing Phase 1A contract and report the exact missing link(s).
5. Recommend the smallest next step, with measurable acceptance criteria and explicit dependencies. Separate implementation details from any architecture/policy decision reserved to the Owner.

## Restrictions

- Evidence/source review only: do not modify code, tests, configuration, registries, data, historical results or decisions.
- Do not create a new persistence mechanism, registry, broker, service, abstraction or schema.
- Do not infer that a component is active merely because it exists or is imported; trace actual callers and data flow.
- Do not treat `V3_BACKBONE_DRAFT.md`, `V3_BACKBONE_SPEC_DRAFT.md` or other unapproved drafts as accepted architecture.
- Do not reopen collector migration, inspect V2 Lab/runtime, or inspect any Lab, host, systemd manager, database or Production environment.
- Do not access raw/holdout data or run tests/scripts that read real market data.
- Preserve the invariant `loaded_symbols ⊆ get_observation_territory()`; do not alter its authority or semantics.
- Do not make architecture/policy decisions or widen the task scope. Report any Owner-reserved decision as an explicit blocker.

## Expected deliverables

- `handoffs/claude_to_chatgpt/V3-ACCESS-001-REPORT.md` using the repository report template.
- A concise source/dataflow map with exact repository paths and line references.
- A matrix showing for each relevant loader: active territory enforcement, active registry/authorization check, actual record format, and evidence status.
- The smallest recommended next task and any Owner decision required before implementation.

## Acceptance criteria

- Every claimed caller/producer/consumer is supported by a concrete source reference.
- Absence claims are bounded to the searched repository paths and search terms; no global/runtime absence is claimed.
- The report clearly distinguishes implemented pure policy, active loader behavior, legacy compatibility and unverified/external invocation.
- The next-step recommendation does not silently adopt any unapproved architecture draft or introduce a new source of truth.
- No project source, test, configuration, registry, data or historical evidence is changed.

## Required verification

- Perform bounded repository source searches for imports/calls/writes of the named APIs and registry record types.
- Inspect only the relevant source files and focused tests needed to substantiate the dataflow.
- Do not run real-data tests. If no safe synthetic-only verification is necessary, state that tests were not run.
- Report the exact branch and commit reviewed, paths inspected, searches performed, and any limitations.
