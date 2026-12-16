# Phase 1C-0 / E2-D04 — Claude Read-Only Ledger `unit` Identity and systemd Reuse Inspection Task (DRAFT 0.1)

**Status:** PREPARED — NOT EXECUTED. Bounded source/design inspection only.
**Purpose:** Resolve the documented Ledger constraint that `unit` is globally unique across Ledger history against the intended systemd unit lifecycle, without changing code, relaxing uniqueness or inventing a naming scheme.
**Authority:** Owner confirmed upload of the R8.8 document set (owner-reported only) and agreed to proceed with this source-only review. This is not authorization for runtime inspection, tests, implementation, permissions, DB, production, commit or push.

## 1. Exact question

The current source report says `ledger_v3` enforces permanent/global uniqueness for `unit` (in addition to `launch_id` and `invocation_id`). The integration design expects actual `unit + InvocationID` to identify a systemd invocation, while ordinary systemd services may be restarted or activated repeatedly under a stable unit name. Determine from the inspected source and existing project design whether the intended V3 launch path uses:

- one stable unit name reused across multiple invocations;
- a distinct systemd unit name for each launch attempt;
- a systemd template/instance model;
- transient units;
- another already-existing, explicitly documented lifecycle.

Do not assume any of these. Report only what the inspected artifacts prove.

## 2. Strict scope — read only

Inspect only the V3 repository source and documentation needed to answer the question:

- `ledger_v3.py`: `unit` validation, uniqueness indexes/sets, state reconstruction, replay and validation paths;
- `ledger_store.py`: serialization/persistence/replay paths relevant to `unit` identity and duplicate detection;
- relevant tests and measurement files, classifying each as test/measurement/import-only (do not execute them);
- tracked and untracked V3 service/unit definitions, systemd templates, launch scripts, configuration and docs that define the intended worker/launcher unit lifecycle;
- source callers or references that create, persist, compare, look up or reuse `unit` and `InvocationID`;
- existing project decisions/docs that explicitly specify unit naming, restart, retry, resume or per-attempt identity.

First establish repository path, branch, HEAD and `git status --short`. Do not modify, stage, clean, checkout, reset or otherwise alter the worktree. Record the exact search scope and exclusions.

Do not inspect or access: host runtime, systemd manager/D-Bus, active/inactive units, `/proc`, processes, sockets, DB, services, timers, permissions/ACLs, mount state or production. Do not execute application code, tests, scripts, measurements, builds or benchmarks. Do not create files in the repository. No code change, schema change, test execution, permission change, commit or push.

## 3. Required trace and evidence

For each finding provide exact file path and line range, plus a short source excerpt or precise description. Separate **source fact**, **documented design intent**, **test assertion**, and **inference**.

### A. Ledger identity semantics

1. Identify every place `unit` is validated and every place global uniqueness is enforced.
2. Establish whether uniqueness applies to all historical launch/resume records, only currently active records, or another scope.
3. Trace state reconstruction/replay and determine whether closed, aborted, lapsed, expired or resumed records retain the unit in the uniqueness set.
4. Determine whether `resume` requires a new `unit`, `InvocationID` and `launch_id`; cite exact checks.
5. Identify whether the uniqueness rule is part of the persisted schema/data contract or only an implementation detail.
6. Identify all readers/consumers that use `unit`, alone or paired with `InvocationID`, and whether any lookup assumes unit reuse.

### B. Actual V3 systemd launch design in repository

1. Find all V3 `.service`, `.socket`, `.target`, `.timer`, template (`@`) or generated/transient-unit definitions and related launch configuration. Do not infer existence from filenames alone; inspect contents.
2. Trace the intended launcher → unit activation → pre-start helper → worker `ExecStart` relationship from source/docs.
3. Determine whether the worker unit name is static, templated/instance-specific, dynamically generated, transient, or unspecified. Quote exact evidence.
4. Determine what existing design says about retries, service restarts, repeated launches, multiple concurrent invocations, failed starts and resume.
5. Distinguish the unit name from `InvocationID`, PID/TID, cgroup, `launch_id` and proposed `launch_attempt_ref`.
6. Classify every discovered caller as production, test, measurement, import-only, docs-only, or unknown. Imported/mentioned is not actually called.

### C. Compatibility matrix

Give a table for only evidence-backed scenarios:

- first launch;
- second launch after normal completion;
- second launch after `close(aborted)`;
- resume after `LEASE_LAPSED`;
- systemd restart/restart policy using the same unit name;
- concurrent invocations, if the design permits them;
- retry after pre-start failure.

For each scenario show whether the same `unit` would be reused, whether the Ledger would accept it, and whether the systemd behavior is actually specified. Use `UNKNOWN` where evidence is absent. Do not manufacture a hypothetical answer as a source fact.

### D. Minimal adjudication

Choose exactly one verdict:

- `COMPATIBLE — EXISTING PER-ATTEMPT UNIT IDENTITY PROVEN`: existing V3 design already provides a distinct unit name for every Ledger launch attempt, and all relevant lifecycle paths preserve this.
- `INCOMPATIBLE — STABLE UNIT REUSE REQUIRED`: existing V3 design requires or demonstrably uses the same unit name across multiple Ledger launch attempts.
- `UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`: repository evidence does not establish the intended unit naming/reuse behavior, or relevant source/callers are missing.

Do not select compatibility merely because systemd supports templated/transient units in general. It must be the actual documented/implemented V3 design.

## 4. Prohibited conclusions and changes

- Do not relax or modify Ledger `unit` uniqueness.
- Do not invent a per-attempt naming convention, template instance ID, transient-unit policy or unit garbage-collection scheme.
- Do not conclude that a distinct unit name is operationally safe without source evidence for cleanup, lifecycle, authorization and recovery.
- Do not use PID, cgroup, UID or `InvocationID` as a silent substitute for the Ledger `unit` field.
- Do not conflate systemd unit identity with an individual invocation identity.
- Do not propose a new Ledger, journal, table, schema or abstraction unless the evidence proves an unavoidable gap; if so, state the gap only and return it for owner review.
- Do not mark E2-D04, G0, G0-VAL-E2 or D6.6b approved.

## 5. Required report format

1. Identity and repository provenance: path, branch, HEAD, status; relevant file hashes if feasible without changing files.
2. Scope and exclusions.
3. Ledger uniqueness trace with exact line citations.
4. V3 systemd unit-definition inventory and caller matrix.
5. Lifecycle compatibility matrix.
6. Source facts vs documentation vs tests vs inferences.
7. One exact verdict from §3.D.
8. Minimal consequence for the integration contract; no implementation proposal beyond what evidence supports.
9. Explicit unknowns and evidence that would be needed to close them.
10. Confirmation that no tests, runtime, DB, `/proc`, systemd manager, permissions, code changes, writes, staging, commit or push were performed.

## 6. Decision boundary

This handoff requests evidence, not an owner decision. If the verdict is `UNRESOLVED` or `INCOMPATIBLE`, stop and return the evidence. Do not continue into naming design, uniqueness relaxation or implementation without a separate owner decision. Even a `COMPATIBLE` verdict only closes this one documentary blocker; it does not approve pre-start append or implementation.
