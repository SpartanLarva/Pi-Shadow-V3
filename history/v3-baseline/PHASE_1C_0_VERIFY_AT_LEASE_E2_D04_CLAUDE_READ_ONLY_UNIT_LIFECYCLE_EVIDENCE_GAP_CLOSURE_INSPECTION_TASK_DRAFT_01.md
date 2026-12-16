# Phase 1C-0 / E2-D04 — Claude Read-Only Unit-Lifecycle Evidence-Gap Closure Inspection (DRAFT 0.1)

**Status:** PREPARED HANDOFF — NOT EXECUTED.**Purpose:** close the specific evidence gap left by the 2026-12-13 unit-identity source review without inventing a systemd naming design.**Input report:** owner-provided Claude report dated 2026-12-13T11:41Z; verdict `UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`.**Scope:** static read-only inspection of the previously excluded V3 repository paths `protocols/results/` and `review_archives/`, limited to evidence about experiment-worker unit identity, launch attempts, restart/retry/resume and the Access Ledger `unit` contract.**Explicit exclusions:** V2, `.git` internals, tests execution, application execution, DB, `/proc`, systemd manager/runtime, host inventory, permissions, file writes, staging, implementation, production, commit and push.

## 1. Why this follow-up exists

The prior report established that `ledger_v3.py` enforces permanent/global uniqueness of `unit` across launch and resume history, but the inspected repository scope did not contain a worker unit, launcher, template/transient unit design or production caller. The report explicitly excluded `protocols/results/` and `review_archives/`; it also did not inspect V2.

This follow-up checks only whether the two excluded V3 repository areas contain an already-existing, authoritative V3 design or decision that defines the worker unit lifecycle. It is not permission to search broadly or to create a design.

## 2. Required questions

1. Does either excluded directory contain an explicit V3 worker/launcher design that defines whether `unit` is per-attempt or reusable?
2. Is that material an accepted/authoritative decision, an unapproved proposal, a test fixture, a measurement artifact, a historical review, or merely a mention/example?
3. Does it define first launch, subsequent launch, `resume`, `close(aborted)`, `LEASE_LAPSED`, retry after pre-start failure, systemd restart and concurrent invocation?
4. Does it identify the source of the actual `unit` and `InvocationID`, and distinguish planned identity from systemd-attested identity?
5. Does any material explicitly require stable unit-name reuse? If yes, cite exact evidence; do not infer from general systemd practice.
6. If no authoritative lifecycle design exists, state that the V3 design remains unspecified and that an owner-level design decision is required before implementation.

## 3. Search boundaries

- Inspect only files under `/home/lab/pishadow_v3/protocols/results/` and `/home/lab/pishadow_v3/review_archives/`.
- Search documentation and result artifacts for: `pishadow-exp`, `unit`, `InvocationID`, `invocation_id`, `launch_id`, `resume`, `LEASE_LAPSED`, `CLOSED_ABORTED`, `ExecStartPre`, `systemd-run`, `transient`, `Restart=`, `%i`, `%I`, worker, launcher, attempt, retry.
- Do not traverse or inspect V2.
- Do not expand into unrelated phases or broad repository archaeology.
- Record exact path, line/range, document status/version, and relevant excerpt summary for every material item.
- If the directories contain no relevant material, report the bounded negative result and exact searched path/file classes. Do not claim repository-wide absence beyond this scope.

## 4. Evidence classification

For every relevant hit, classify separately:

- **Accepted authority:** explicit accepted owner decision or current authoritative V3 contract.
- **Working proposal:** draft / not approved.
- **Historical artifact:** archived or superseded record.
- **Test/measurement evidence:** proves only the behavior it actually asserts/measures.
- **Mention/example:** insufficient to establish design intent.

Do not elevate archived or unapproved material to current authority. Do not treat a sample unit name containing an attempt number as proof of a production naming contract.

## 5. Required output

Return:

1. Repository identity (HEAD and branch) and current `git status --short` summary, read-only.
2. Exact searched paths, exclusions and file classes.
3. A compact evidence table: path, line/range, artifact status, fact established, authority classification.
4. Lifecycle matrix for launch, retry, resume after abort, resume after lease lapse, systemd restart, and concurrent invocation. Use `UNKNOWN` when unsupported.
5. Clear separation of source fact, accepted documentation, draft proposal, historical evidence, test assertion and inference.
6. One verdict:
   - `EXISTING AUTHORITATIVE PER-ATTEMPT DESIGN FOUND`
   - `EXISTING AUTHORITATIVE STABLE-UNIT REUSE DESIGN FOUND`
   - `NO AUTHORITATIVE UNIT-LIFECYCLE DESIGN FOUND IN SEARCHED AREAS`
7. If a design is found, state whether it is consistent with the Ledger's permanent/global `unit` uniqueness. Do not propose code changes.
8. If no authoritative design is found, state the minimum unresolved owner decision without selecting a naming scheme.

## 6. Safety and stop conditions

- Read-only only. Do not run tests, application code, systemd commands, DB queries or host/runtime inspection.
- Do not modify, create, stage, commit or push files.
- Do not change Ledger uniqueness, schema, state names or semantics.
- Do not invent a template/transient naming policy or assume `Restart=` behavior.
- Do not infer a production caller from imports, definitions, examples or tests.
- If the required material is outside the two authorized directories, report the gap; do not search elsewhere without a new scope decision.

**Completion condition:** exact source/document evidence supports one of the three verdicts, with all unsupported lifecycle rows left `UNKNOWN`. This handoff itself grants no implementation or runtime authority.
