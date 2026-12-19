# V3-VERTICAL-002 — Resume the territory-safe V3 data-access slice

**Task ID:** V3-VERTICAL-002
**Date issued:** 2026-12-19
**Issued by:** ChatGPT within the Owner authorization recorded as DL-017
**Priority:** P0
**Working branch:** development/v3-build
**Expected starting HEAD:** the commit that adds this task file; it must be the remote HEAD of `development/v3-build` when Claude begins. Verify this from GitHub and record the full SHA. If any later commit exists, stop before writing and report the observed SHA.

## Objective

Continue the single active V3 vertical-slice thread from V3-VERTICAL-001: establish the real data-access call path and locate the existing, authoritative `get_observation_territory()` implementation. Enforce the territory invariant only if that existing authority, its contract and a safe baseline are demonstrably available without changing architecture, policy or source-of-truth ownership.

## Context

- This task supersedes the execution instructions in [V3-VERTICAL-001](V3-VERTICAL-001_2026-12-19_territory-safe-data-access.md) solely because its expected starting HEAD (`debb6fa578b4f6ecdc11d62f36ed60c6773e5063`) did not match the branch head when checked. The earlier handoff remains unchanged and preserved; no implementation work is authorized by this reissue beyond DL-017 and this task's scope.
- Current branch head was verified as `5bed475c1b0a9dc68b28fdbebb82ed4e096bc013` immediately before this task was issued. The branch was four commits ahead of the old task's expected base; the intervening changes were repository task/governance/state documentation, not executable implementation.
- Owner authorization: [DECISION_LOG.md](../../DECISION_LOG.md) DL-017. It permits scoped non-production V3 implementation in this branch only; it does not approve the reconstructed architecture or any Production action.
- Relevant published source candidates (trace actual call sites; do not assume they form an integrated path):
  - [data_contract/loader.py](../../data_contract/loader.py)
  - [data_contract/access_policy.py](../../data_contract/access_policy.py)
  - [data_contract/registry_contract.py](../../data_contract/registry_contract.py)
  - [data_contract/build_classification.py](../../data_contract/build_classification.py)
  - [data_contract/build_symbol_month_contract.py](../../data_contract/build_symbol_month_contract.py)
  - relevant protocol entrypoints under [protocols/](../../protocols/)
- The published loader and other transferred files contain sanitized path placeholders and may not be runnable as-is. Do not invent path values or a new configuration framework.
- Raw market data, the live Lab/runtime state and end-to-end data access have not been verified by the GitHub review. The hypothesis registry and access log are intentionally absent from GitHub.

## Scope

1. Trace the actual call path from the narrowest relevant V3 protocol entrypoint through its callers, data-access layer, symbol/universe selection and underlying source. Identify only the producers, callers and consumers material to this path.
2. Locate the existing `get_observation_territory()` implementation, its actual inputs, semantics, callers and tests. Search the relevant V3 source and, if already available to Claude, inspect Lab source **read-only** to establish whether this is the same existing authority used by the real path. Report exact file/function locations and evidence.
3. Establish a repeatable, non-production baseline for the territory invariant before changing code. Do not read raw market data, guarded periods, holdout data, hypothesis records or access logs. A static import/parse check is not a behavioural baseline.
4. Only if the existing authority and intended contract are unambiguous and a safe baseline can be run, make the smallest justified in-scope implementation/test change so every successful load satisfies `loaded_symbols ⊆ observation_territory` and out-of-territory requests fail explicitly and safely.
5. Repeat exactly the same measurement after the change. Keep the work to this one access path.

## Restrictions

- No changes to `main`, Lab, Production, production configuration, services, timers, databases or external systems. Lab source inspection, if available, is read-only; do not read Lab data.
- No production deployment, trading, exchange interaction or production-affecting action.
- No architecture/policy decision, scope expansion, new persistence mechanism, registry, queue, broker, data store, source-of-truth or configuration framework.
- `get_observation_territory()` must remain the sole authority for observation scope. If it is absent, ambiguous, not demonstrably authoritative, or not used by the real call path, stop without implementing a substitute and report the exact blocker and minimum Owner decision required.
- Do not bypass, weaken or reinterpret holdout/access controls. Do not modify hypothesis records, frozen fixtures, historical evidence, thresholds, protocol definitions, scientific results or data values.
- Unknown DSL operators must continue to produce explicit warnings/errors; never translate them silently.
- Synthetic tests, if essential, must be isolated and labelled `SYNTHETIC_TEST_FIXTURE`; they must never enter real discovery, validation or approval workflows.
- Do not treat sanitized placeholders as real paths. Use only an already-existing documented configuration mechanism. If none exists, report the limitation.
- Preserve all existing files and history. No force-push, reset, amend or history rewrite. Never overwrite V3-VERTICAL-001 or any earlier handoff/report.

## Expected deliverables

1. Minimal implementation and tests only if the existing authority and call path support a safe in-scope change.
2. Channel B report: `handoffs/claude_to_chatgpt/V3-VERTICAL-002-REPORT.md`, using the repository report template. Include exact call-path evidence, authority and contract, baseline and post-change measurements, changed paths, commit SHA, commands and actual test results, limitations and remaining risks.
3. If blocked, make no code changes. Submit the same evidence report with the exact blocker, what was inspected, what could not be verified and the minimum next Owner decision.

## Acceptance criteria

- The actual data-access path is established from source, not inferred from filenames or imports.
- The sole authoritative `get_observation_territory()` implementation is identified, its contract is understood, and its relationship to the real loader/callers is proven.
- Every successful load is proven to satisfy `loaded_symbols ⊆ observation_territory`; out-of-territory requests fail explicitly and safely.
- The same repeatable measurement is reported before and after any change.
- Existing holdout, access-policy and evidence-lineage controls remain intact.
- No new architecture, persistence or source-of-truth mechanism is introduced.
- No Production, Lab, `main`, service, timer, database or external state is changed.
- Every test claimed as run has an actual command and result. Unrun tests are labelled NOT RUN with a reason.

## Required verification

- First identify the commit that added this task file and verify that it is the current remote HEAD of `development/v3-build`. Record the full SHA. If the branch has advanced beyond that commit, stop before writing and report the observed head; do not overwrite concurrent work.
- Inspect the full diff before committing and scan all added/changed content against [PISHADOW_V3.md](../../PISHADOW_V3.md) §6 and [CLAUDE.md](../../CLAUDE.md) §3.
- Run narrow relevant tests only in an isolated non-production copy, without writing bytecode/cache into the source tree where possible.
- Run the same territory-invariant measurement before and after any change.
- Confirm that `main`, Lab and Production were not modified and that no live data or holdout data was accessed.
- Push only `development/v3-build` after the task commit and report commit; never push to `main`.
