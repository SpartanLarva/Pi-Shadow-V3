# V3-FEATURE-001 — Evidence inventory of existing EXP-0001 feature calculations

**Task ID:** V3-FEATURE-001  
**Date issued:** 2026-12-20  
**Issued by:** ChatGPT (within the non-production V3 implementation scope approved by DL-017)  
**Priority:** P1

## Objective

Establish from the current V3 source code what feature calculations already exist, where they are computed, and how they are consumed in the EXP-0001 path. Determine whether the evidence supports a small, reusable V3 feature capability as the next build step, or whether the calculations are currently too protocol-specific to extract safely.

This is an evidence-only task. It does not approve or implement a Feature Engine architecture.

## Context

The V3-ACCESS-002 work is complete and independently accepted. NEXT_ACTIONS has no remaining unblocked P0 task.

The current source contains an EXP-0001 data-access wrapper and calculations distributed across protocol scripts. Initial source inspection identifies these relevant files:

- `protocols/exp0001_common.py` — territory-backed symbol enumeration and central-loader data access.
- `protocols/exp0001_g_selection.py` — tick derivation and ATR/tick gate calculations.
- `protocols/exp0001_events.py` — ATR, time/calendar features, rolling OLS residuals and event construction.
- `protocols/exp0001_power_table.py` — a separate counts-only implementation with overlapping calculations.
- `protocols/exp0001_primary.py` — statistical aggregation, bootstrap, multiple-testing correction and shrinkage over an existing event result.
- `data_contract/loader.py` and `data_contract/observation_territory.py` — existing data-access and territory authorities.

The draft documents `docs/ARCHITECTURE_V3_DRAFT.md`, `docs/V3_BACKBONE_DRAFT.md` and `docs/V3_BACKBONE_SPEC_DRAFT.md` are proposals only. In particular, the draft Feature Engine descriptions are not approved architecture and must not be treated as implementation authority.

Governing boundaries: DL-017 (non-production V3 implementation), DL-018 (sole global observation-territory authority), DL-020 (no V2 readers/workers/downstream runtime), DL-021 (collector/diagnostic scope), DL-027 (defer collector migration until a concrete dependency exists).

## Scope

1. Trace the relevant feature/calculation functions in the named source files, including actual callers and consumers.
2. Classify each calculation as one of:
   - reusable data representation / feature candidate;
   - protocol-specific event or eligibility logic;
   - statistical validation / result calculation;
   - data-access or time/territory control (not a feature).
3. For each calculation, record:
   - source function and file;
   - input columns and data source;
   - time window, lookback, availability/PIT assumptions and boundary behavior;
   - output shape and consumers;
   - whether the same calculation is duplicated elsewhere;
   - existing tests and what they actually establish.
4. Compare the overlapping event-building and power-table paths. Identify exact shared calculations and any semantic differences; do not assume that similarly named calculations are equivalent.
5. Identify the smallest candidate calculation (if any) that could be extracted without changing EXP-0001 semantics, and define a measurable parity criterion. If no safe candidate exists, state that explicitly.
6. Assess whether historical and live-stream parity can be demonstrated from current repository evidence. Mark live-stream inputs or behavior NOT VERIFIED if absent.
7. Recommend the next bounded implementation task only if the evidence supports one. Separate source facts from recommendations.

## Restrictions

- No source-code, test, protocol, data, registry, manifest, result, configuration or architecture changes.
- No new files except the required Channel B report.
- Do not implement, name, or approve a new Feature Engine layer/API/registry.
- Do not treat any draft architecture/backbone document as approved authority.
- Do not alter EXP-0001 protocol parameters, registered results, trial ledger or historical evidence.
- Do not run scripts or tests that open real market/holdout data or write result artifacts.
- No Lab, runtime, host, systemd, database, external-service or Production access.
- Do not inspect or migrate V2 readers/workers/downstream runtime. Collector migration remains deferred under DL-027.
- Preserve the territory invariant: any observation-aware source must obtain scope solely from `get_observation_territory()`; do not propose bypasses or broaden scope.
- Do not make Owner-reserved architecture or policy decisions.

## Expected deliverables

Create only:

`handoffs/claude_to_chatgpt/V3-FEATURE-001-REPORT.md`

The report must include:
- branch and exact source ref/commit;
- inspected files and relevant functions;
- caller/consumer map;
- calculation classification and input/output/time semantics;
- duplicated calculations and semantic differences;
- existing test coverage and limitations;
- live-stream parity evidence or explicit NOT VERIFIED;
- smallest justified next step (or why none is justified);
- changed paths (report only);
- commands/searches actually performed;
- confirmation that no code/tests/data/Lab/runtime/Production were changed or accessed.

## Acceptance criteria

- AC-01: Every material feature/calculation in the named EXP-0001 path is traced to its source and actual consumers.
- AC-02: Event-builder and power-table overlaps are compared at calculation level, with differences explicitly recorded.
- AC-03: Feature candidates are distinguished from protocol logic, statistical validation and data-access controls.
- AC-04: Time windows, lookbacks, data inputs and point-in-time assumptions are documented from source, not inferred from draft documents.
- AC-05: The report states whether any smallest safe extraction candidate exists and gives a parity measurement; no implementation is performed.
- AC-06: Existing test evidence is correctly scoped; no real-data script or test is run.
- AC-07: Only the Channel B report is added; no other repository path changes.

## Required verification

Before writing, verify `development/v3-build` is still at the expected current head and the working tree is clean. Do not overwrite or amend anything.

Use source inspection and bounded searches. If any relevant caller or producer cannot be established from repository evidence, mark it UNKNOWN / NOT VERIFIED.

Review the complete report diff before committing. Publish the report on `development/v3-build` only. Do not touch `main`.
