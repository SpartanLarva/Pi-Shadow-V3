# V3-VERTICAL-001 — Establish the first territory-safe V3 data-access slice

**Task ID:** V3-VERTICAL-001
**Date issued:** 2026-12-19
**Issued by:** ChatGPT within the Owner authorization recorded as DL-017
**Priority:** P0
**Working branch:** development/v3-build
**Expected starting HEAD:** debb6fa578b4f6ecdc11d62f36ed60c6773e5063

## Objective

Establish the first executable, non-production vertical slice around the existing V3 data-contract access path. The slice must preserve point-in-time scope and prove that every loaded symbol is inside the observation territory, with `get_observation_territory()` as the sole authority.

## Context

- Owner authorization: [DECISION_LOG.md](../../DECISION_LOG.md) DL-017. This permits non-production implementation in this branch; it does not approve the reconstructed architecture or any production action.
- Existing code to trace, not assume integrated:
  - [data_contract/loader.py](../../data_contract/loader.py)
  - [data_contract/access_policy.py](../../data_contract/access_policy.py)
  - [data_contract/registry_contract.py](../../data_contract/registry_contract.py)
  - [data_contract/build_classification.py](../../data_contract/build_classification.py)
  - [data_contract/build_symbol_month_contract.py](../../data_contract/build_symbol_month_contract.py)
  - relevant protocol entrypoints under [protocols/](../../protocols/)
- The published loader and other transferred files contain sanitized path placeholders. Do not invent path values or a new configuration framework.
- The Phase 1A policy module describes `attest()` as an in-process stand-in, not a security boundary. Do not represent it as a production security boundary.
- The hypothesis registry and access log are intentionally absent from GitHub. Do not invent or publish replacement registry records or fixtures.
- Raw market-data files are not in the repository. The task must not pretend that static contract CSVs are raw observations or that an import check proves end-to-end operation.

## Scope

1. Trace the actual call path from the narrowest relevant V3 protocol entrypoint through its data access and symbol/universe selection to the underlying data source. Identify producers, callers and consumers that matter to this path.
2. Locate the existing authoritative implementation of `get_observation_territory()`, its inputs, semantics and tests. Verify whether the existing loader and its callers actually use it.
3. Establish a baseline with a repeatable, non-production test/measurement of the current territory behavior before changing code. Do not read guarded/holdout data to establish the baseline.
4. If the existing authoritative territory function and its intended contract are present and the implementation path can be completed without an architecture, policy, persistence or source-of-truth change, make the smallest justified code/test change to enforce the invariant.
5. Repeat exactly the same measurement after the change and report before/after results.
6. Keep the scope to this one data-access path. Do not attempt to implement the entire V3 lifecycle in this task.

## Restrictions

- No changes to `main`, Production, Lab, production configuration, services, timers, databases or external systems. Do not execute or restart collectors/services.
- No production deployment, trading, exchange interaction, or production-affecting action.
- No architecture/policy decision, scope expansion, new persistence mechanism, registry, queue, broker, data store, source-of-truth or configuration framework.
- Do not create a replacement observation-territory authority. If `get_observation_territory()` is absent, ambiguous, or not demonstrably authoritative, stop without implementing a substitute and report the exact blocker and minimum Owner decision required.
- Do not bypass, weaken or reinterpret holdout/access controls. Do not read periods guarded by the existing code or protocols. Do not modify hypothesis records, frozen fixtures, historical evidence, thresholds, protocol definitions, scientific results or data values.
- Preserve the invariant: loaded symbols must be a subset of the observation territory. Use `get_observation_territory()` as the sole authority for that scope.
- Unknown DSL operators must continue to produce explicit warnings/errors; never translate them silently.
- Synthetic tests, if needed, must be isolated and labelled `SYNTHETIC_TEST_FIXTURE`; they must never enter real discovery, validation or approval workflows.
- Do not use the sanitized placeholders as if they were real paths. Use only an already-existing documented configuration mechanism. If none exists, report the limitation.
- Preserve all existing files and history. No force-push, reset, amend or history rewrite. Do not overwrite any handoff or report.

## Expected deliverables

1. Minimal implementation and tests only if the existing authority and call path support a safe in-scope change.
2. Channel B report: `handoffs/claude_to_chatgpt/V3-VERTICAL-001-REPORT.md`, including exact callers/producers/consumers, baseline and post-change measurements, changed paths, commit SHA, commands, actual test results, limitations and remaining risks.
3. If blocked, no code changes; provide the same call-path and evidence report with the exact blocker and minimum next decision.

## Acceptance criteria

- The actual data-access call path is established from source, not inferred from filenames or imports.
- The sole authoritative `get_observation_territory()` implementation is identified and its contract is understood.
- Every successful load is proven to satisfy `loaded_symbols ⊆ observation_territory`; out-of-territory requests fail explicitly and safely.
- The same repeatable measurement is reported before and after the change.
- Existing holdout, access-policy and evidence-lineage controls remain intact.
- No new architecture, persistence or source-of-truth mechanism is introduced.
- No Production, Lab, `main`, service, timer, database or external state is changed.
- Every test claimed as run has an actual command and result. Any unrun test is labelled NOT RUN with its reason.

## Required verification

- Re-read the remote `development/v3-build` head before work. If it differs from the expected HEAD, stop before writing and report the observed SHA; do not overwrite concurrent work.
- Inspect the full diff before committing and scan all added/changed content against the public-repository rules in [PISHADOW_V3.md](../../PISHADOW_V3.md) §6.
- Run the narrow relevant tests in an isolated non-production copy, without writing bytecode/cache into the source tree where possible.
- Run the same territory-invariant measurement before and after the change.
- Confirm `main` and Lab/Production were not modified or accessed for writes.
- Push only the existing `development/v3-build` branch after the task commit and report commit; do not push to `main`.
