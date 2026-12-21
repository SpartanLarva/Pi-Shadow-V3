# V3-CAPABILITY-002 — EXP-0002/H1 evidence-chain reconciliation

**Task ID:** V3-CAPABILITY-002  
**Base branch:** `task/V3-FEATURE-004-full-path-synthetic-parity`  
**Task branch:** `task/V3-CAPABILITY-002-exp0002-evidence-reconciliation`  
**Owner:** Claude (bounded read-only evidence reconciliation); ChatGPT (independent review)

## 1. Objective

Reconcile the current EXP-0002/H1 v1.1 producer → artifact → consumer chain using only tracked repository source and tracked result summaries. Establish which quantitative relationships can be verified from committed evidence, which artifacts are unavailable, and where the evidence chain stops. This is an evidence task, not an implementation or protocol redesign.

The task follows V3-CAPABILITY-001's second-ranked candidate: an evidence-only reconciliation of EXP-0002. It is based on the later accepted V3-FEATURE-003/004 branch, not the older `53e63f9` source base used by V3-CAPABILITY-001.

## 2. Context

- V3-FEATURE-003 routed the three EXP-0001 callers through the shared TR/ATR14 helper; V3-FEATURE-004 added synthetic full-path parity tests. Both are accepted with limitations on the base branch.
- V3-CAPABILITY-001 identified a material provenance gap: protocol outputs are commonly consumed by fixed paths without executable input-hash verification, and binary artifacts are not tracked in the repository.
- The Owner accepted DL-029 on 2026-12-21. The exact Owner decision is recorded on `task/V3-CAPABILITY-001-current-capability-map` in commit `4f201a7b40d6de7f1d8e8efd426e075c46888a9a`; its clarification addendum is commit `336103b296a9d0839ecfea5c2c7028088b023fd5`. Acceptance/frozen status is a baseline, not a permanent bar to evidence-led improvement. This task does not modify any frozen protocol.
- EXP-0002's event builder writes `EXP_0002_H1_events_discovery.parquet`, `EXP_0002_H1_eligibility_discovery.parquet` and `EXP_0002_H1_events_discovery.runinfo`. The power-table script consumes the two parquet files and writes a CSV and text summary. The primary and a1/a3 workflows consume further artifacts.
- A preliminary check by ChatGPT found that the runinfo row count (1,376,039) equals the sum of the six `events` values in the tracked power-table CSV (1,376,039). Claude must independently recompute and assess exactly what this identity does and does not prove; do not treat it as proof of the underlying Parquet bytes or full reproducibility.

## 3. Scope

Inspect only the current task-branch HEAD and the directly relevant tracked files:

1. `protocols/exp0002_events.py`: inputs, constants, producer outputs, row/eligibility semantics and runinfo fields.
2. `protocols/exp0002_power_table.py`: exact consumer inputs, group keys, output counts and summary.
3. `protocols/exp0002_primary.py`: event input, transformations, statistical outputs and mode-specific output naming.
4. `protocols/exp0002_a1_run.py`, `exp0002_a3_run.py`, `exp0002_a1_report.py`, `exp0002_a3_report.py`: accumulator producer/consumer links, runinfo and output paths.
5. `protocols/exp0002_independent_check.py`: which inputs it reads, what it recomputes, and what it actually verifies.
6. Relevant tracked `protocols/results/` EXP-0002 files only. Use `git ls-files` to enumerate the tracked set and classify each expected artifact as tracked, not tracked, or not found. Do not access untracked or external copies.

For each producer → artifact → consumer edge, identify exact source path and function or line range. Distinguish:
- source-defined output paths;
- tracked summary/evidence files;
- binary artifacts not present in the tracked tree;
- outputs that are only described by source but have no tracked evidence;
- outputs that are consumed by another executable script versus manually inspected.

Recompute the row-count identity from the tracked `.runinfo` and power-table CSV. Check the per-group values and determine whether the six groups partition the event-builder rows as written by the source. Explain the scope of the identity and any caveats (e.g. duplicated threshold classifications are distinct emitted rows, not necessarily unique underlying signal slots).

Reconcile the power-table summary's symbol-day and symbol counts with the power-table CSV only where the underlying definitions permit a valid comparison. Do not infer a discrepancy merely because metrics have different denominators or eligibility/event criteria.

Check whether the primary/a1/a3 result outputs and independent-check evidence are tracked. Do not claim their numerical outputs were reproduced if their source artifacts are absent.

## 4. Restrictions

- Read-only inspection only. No source, test, config, data, result, registry, documentation or state changes other than the required Channel B report.
- Do not execute protocol scripts, tests, real-data jobs, collectors or audits.
- Do not access Lab, databases, runtime, host, network, exchange, credentials, Production or private/untracked registry files.
- Do not open or materialize untracked/binary data artifacts. If a binary artifact is not tracked, record that fact and stop at the evidence available in Git.
- Do not modify or reinterpret EXP-0002 parameters, statistical methods, protocol semantics or historical results.
- Do not retrofit provenance metadata or introduce a new schema, registry, ledger, runner or persistence mechanism.
- Do not wire Phase 1A policy or resolve the four Owner-reserved access-control decisions.
- Do not migrate V2 collectors or introduce V2 downstream/runtime components.
- Preserve the territory invariant: loaded symbols must remain a subset of `get_observation_territory()`.
- Do not make economic or production decisions from scientific outputs.

## 5. Expected deliverable

Publish one append-only Channel B report:

`handoffs/claude_to_chatgpt/V3-CAPABILITY-002-REPORT.md`

The report must include:

1. Exact branch and commit SHA inspected.
2. Method and bounded file scope; commands used for tracked-file enumeration and any calculations.
3. A compact producer → artifact → consumer table for the EXP-0002/H1 v1.1 chain.
4. The independently recomputed row-count identity, its arithmetic, and its precise evidential meaning.
5. Reconciliation of tracked power-table summary values, with definitions and denominators.
6. A tracked/untracked/not-found inventory of expected EXP-0002 outputs, including primary, a1/a3 and independent-check outputs.
7. Any source-level defects or evidence gaps found, separated from unverified hypotheses.
8. The smallest justified next action, or an explicit statement that no implementation task is supported by this evidence.
9. Limitations and anything not inspected.

## 6. Acceptance criteria

- The report uses the exact current task-branch source ref and does not rely on the older `53e63f9` source base.
- Every claimed dataflow edge is supported by a real producer and consumer in source; filenames or imports alone are insufficient.
- All count arithmetic is independently recomputed from tracked files and shown explicitly.
- The report does not imply that a row-count identity proves binary artifact integrity, source-to-output identity, or end-to-end reproducibility.
- Tracked, absent and unverified artifacts are clearly distinguished.
- No protocol semantics, source, tests, data or historical artifacts are changed.
- No Owner-reserved decision or existing safety boundary is altered.
- Unknown remains UNKNOWN / NOT VERIFIED.

## 7. Required verification

This is a read-only task. Do not run tests or executable workflows. Verify the inspected branch/HEAD, enumerate tracked result files, inspect the complete relevant source and tracked summaries, recompute the stated arithmetic, and report exact results. If any expected file is absent, report the exact path and the method used to establish absence.

## 8. Handoff

Commit and push the report on this task branch. Include the report commit SHA, exact source HEAD, changed path, evidence locations, arithmetic, limitations, and recommended next step. Do not merge or publish to `development/v3-build` or `main`.
