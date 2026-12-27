# V3-RESEARCH-ARCH-001-R49 — PostgreSQL Lab verification of F4

**Task ID:** V3-RESEARCH-ARCH-001-R49  
**Date issued:** 2026-12-27  
**Issued by:** ChatGPT (on behalf of the Owner, within the explicit authorization in the current conversation)  
**Priority:** P0

## Objective

Execute the R48 F4 SQL function against a genuinely running, disposable PostgreSQL cluster in the authorized Lab environment. Establish whether the committed function parses, resolves against its required schema objects, behaves according to the Owner-approved F4 contract, preserves its trigger/deferred-constraint invariants, and serializes concurrent calls correctly.

This is a test-only verification task. It does not authorize implementation changes, schema rollout, integration with any existing database, or Production activity.

## Context and authority

- Canonical repository: `SpartanLarva/Pi-Shadow-V3`.
- Base: the current HEAD of `task/V3-RESEARCH-ARCH-001-R48-f4-sql-ddl-implementation` at the time this R49 branch was created. R49 is a separate task branch; R48 source and review artifacts must remain unchanged.
- R48 SQL under test: `sql/rss_transition_artifact_attempt.sql`.
- R48 source-level tests: `sql/test_rss_transition_artifact_attempt.py`.
- R48 Channel B report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R48-REPORT.md`.
- Independent review: `reviews/V3-RESEARCH-ARCH-001-R48-INDEPENDENT-REVIEW.md`, verdict PASS WITH LIMITATIONS.
- Normative F4 basis: `reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md`, especially §§6.2, 7.1, 7.3, 7.9, 7.9a (D and F), 8, 9.1–9.2 and 12.A.
- Governing decisions: DL-044–DL-052. Preserve the exact D-1–D-9 order and R1–R9 meanings. Do not reinterpret or amend the accepted decisions.
- The Owner has explicitly agreed in this conversation to a separate, isolated PostgreSQL-backed verification task in Lab after being told that R48 offline tests do not execute SQL. This authorizes only the Lab verification scope below. It does not authorize a real project database, DB server, existing service, guarded data, deployment or Production.

## Phase 0 — read-only Lab and tool preflight

1. Read this task, R48 SQL/report/review, the cited F4 contract sections, DL-044–DL-052, and the relevant Lab safety precedent in R21.
2. Confirm that Claude's Lab access is available and identify the environment using read-only evidence. Record OS, PostgreSQL tool availability and versions, current-user privilege level, and the intended scratch filesystem characteristics in sanitized form.
3. Check whether `initdb`, `pg_ctl`, `psql` and any required client/runtime are already installed. Do not install packages, download binaries, use sudo/root, or change system configuration.
4. Inventory existing PostgreSQL processes/listeners read-only only. Do not connect to, enumerate, inspect, stop, restart, or modify any existing PostgreSQL service, cluster, database, socket or data directory.
5. If Lab is unavailable, the target cannot be safely isolated, suitable tools are absent, or the scratch location is not clearly disposable and user-writable, stop and report BLOCKED. Do not substitute another environment or ask the Owner to run commands.

## Phase 1 — create a disposable test-only PostgreSQL fixture

Proceed only if Phase 0 establishes a safe path.

1. Create a new, uniquely named scratch directory owned by the current Lab user. Confirm every path is newly created and does not already exist. Keep all cluster files, sockets, logs and synthetic data inside this directory.
2. Initialize a fresh disposable PostgreSQL cluster using already-installed tools. Use an isolated Unix socket directory and disable TCP listening. Select no existing cluster or service. Record the PostgreSQL version and exact initialization/start/stop commands.
3. Create only the minimal test fixture required to execute R48 F4. Derive every required type, domain, enum, table, column, constraint, index, helper, trigger and deferred constraint trigger from the cited R47-C2 design. Trace every referenced object in the R48 function before creating the fixture.
4. The fixture may include only the dependencies F4 actually requires: relevant `rss` types (including `digest_bytes`, `reason_code`, `op_result`), slot/attempt/history relations, restore-barrier state and `barrier_open()`, and the applicable transition-chain, projection and deferred-current-flag guards. Include any further dependency only when the R48 function or an applicable guard directly requires it.
5. Do not invent substitute semantics. Do not silently simplify a guard, constraint, type or helper. If a dependency cannot be derived unambiguously from the approved design, stop and report the exact missing/contradictory contract instead of guessing.
6. Do not implement F1–F3 or F5–F9. Test setup may seed synthetic history/projection states directly as the privileged fixture owner where necessary to exercise F4 cases that are normally produced by those other writers. Clearly identify such seeding as test setup, not an implementation of those writers.
7. Reproduce the R48 function source byte-for-byte in the disposable cluster. Do not edit the committed R48 SQL source in this task.
8. Verify the SECURITY DEFINER ownership precondition: create the function as `rss_owner` (or establish ownership exactly as the design requires) and inspect the resulting `pg_proc.proowner`. Create only disposable test roles as needed. Verify calls use the intended `rss_writer` role and that it has no direct table DML privilege. Do not infer this property from the function declaration alone.
9. Preserve the function's pinned search_path and writer-context settings. Test through the granted caller role, not only as the cluster superuser.

## Phase 2 — behavioral contract matrix

Execute and record each applicable scenario from R47-C2 §7.9a F (rows 1–20, including 11a, 11b, 15a and 18a). Cover at minimum:

- R1: restore barrier open.
- R2: unknown attempt id.
- R3: attempt-fence mismatch and defensive slot-current-fence mismatch.
- R4: exact terminal replay for FAILED, ABORTED (including F5's stored `CONFLICT_HOLD_OPENED`) and SUCCEEDED with NULL reason.
- R5: same terminal state with different reason, including SUCCEEDED with non-NULL reason.
- R6: illegal edge, different terminal target, RUNNING→SUCCEEDED and unknown target.
- R7: NULL/wrong/incorrectly paired reasons and `CONFLICT_HOLD_OPENED` supplied for a new caller transition.
- R8: CREATED→RUNNING while the slot is in CONFLICT_HOLD.
- R9: valid CREATED→RUNNING and closing transitions, including a closing transition during CONFLICT_HOLD.

For every R1–R8 case, assert that the call has no database mutation: no added history row and no projection change. For R4 specifically assert read-only idempotency. For R9 assert exactly one history append, correct sequence/from/to/reason, correct `is_current` projection and successful transaction commit.

Test the exact six-field `rss.op_result` payload produced by the R48 implementation. Record fields beyond `result_code` as a provisional R48 implementation choice (R48-L02), not as an Owner-approved API-wide contract.

Also verify:
- R48-L01: actual function owner is `rss_owner` in the disposable fixture.
- Transition-chain guard accepts valid F4 appends and rejects invalid history shape.
- Projection guard accepts the intended true→false current-flag change and rejects unauthorized/direct updates.
- Deferred `check_attempt_current_flag` accepts valid committed results and rejects inconsistent projection/history at transaction end.
- Rejection and replay paths remain read-only and do not leave deferred-constraint failures.
- Restore-barrier check order remains exactly as R47-C2 D-1; do not independently reorder it to resolve the inherited prose tension (R48-L04).
- Record whether D-2's omission of an explicit `is_current` reread (R48-L05) has any observable consequence under the tested contract. Do not change the function in this task.

## Phase 3 — concurrency and locking

Use separate database sessions/processes against the disposable cluster. Do not infer concurrency behavior from sequential calls.

1. Race two valid CREATED→RUNNING calls for the same attempt/fence. Establish the exact outcomes, ensure at most one R9 transition is committed, and verify the losing call observes the post-lock state and returns the contractually correct result without a duplicate append.
2. Exercise a call blocked behind a held slot lock, then release the lock and record the actual result and final history/projection state.
3. Where the fixture supports it without adding semantics, exercise two attempts/operations sharing a slot and verify the slot→attempt lock order does not introduce a deadlock or stale-state acceptance.
4. Capture enough session/lock observations to demonstrate that the calls overlapped and one actually waited. A sequential replay is not concurrency evidence.
5. Use bounded timeouts. If a test hangs, cancel only sessions/processes created by this task; never terminate an existing Lab service.

## Phase 4 — test hygiene and evidence

1. Re-run the existing R48 offline test file unchanged.
2. Run the PostgreSQL integration/behavior tests against the disposable cluster only.
3. Record exact commands, PostgreSQL version, test counts, exit statuses, actual outputs, and every failed/aborted run. Do not omit failed attempts or report only the final clean run.
4. Use synthetic values only. Do not use market data, guarded data, user data, credentials or copied V2 data.
5. Stop the disposable cluster and verify that the task's processes and socket/listener are gone. Remove only the uniquely created scratch directory after confirming it contains no pre-existing data; otherwise retain it and report why.
6. Sanitize all public evidence. Do not publish hostnames, usernames, internal addresses, private paths, mount source/device paths, secrets, environment dumps or raw logs containing such information.
7. Review the complete staged diff and run the repository's public-repository privacy checks before every commit.

## Restrictions

- No connection to, inspection of, or modification to an existing project/Lab/Production database or PostgreSQL service.
- No use of the Lab's existing PostgreSQL cluster, database, socket, data directory or service. Only the newly initialized disposable cluster is allowed.
- No production code/configuration, deployment, Production action, guarded data, market data, V2 data, credentials or private data.
- No package installation, binary download, sudo/root, system configuration changes, persistent service changes or network exposure. TCP listening must remain disabled for the disposable cluster.
- No changes to R48 SQL, R47-C2 contract, DECISION_LOG.md, accepted decisions, grants in any existing database, or any other writer.
- No schema/bootstrap/migration implementation for the real Research State Store. Fixture DDL exists only to support this disposable test and must be clearly labelled test-only.
- No fixes or semantic changes to the F4 function in R49. If a defect is found, preserve the evidence and report it; a correction requires a separate scoped task.
- No changes to `main` or `development/v3-build`; no merge, PR or publication to either branch.
- No overwriting earlier task/report/review files. Use the existing Channel A/Channel B naming and never-overwrite conventions.
- If any dependency is missing, inconsistent, or requires an unapproved assumption, stop that affected phase and report BLOCKED/NOT VERIFIED precisely.

## Expected deliverables

1. One Channel B report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R49-REPORT.md`.
2. A sanitized, reviewable test harness/fixture in the existing `sql/` test area only if it can be derived faithfully from the approved design and does not create a parallel framework. If it cannot be safely committed, keep it in the disposable scratch area and provide a precise sanitized description in the report.
3. A matrix mapping every executed scenario to R1–R9, expected result, observed result, mutation check and evidence.
4. Explicit PostgreSQL parser/runtime, trigger, deferred-constraint, ownership, permissions, concurrency and cleanup results. Mark anything not tested as NOT VERIFIED.
5. Commit(s) on the R49 task branch only. Do not modify state documents; ChatGPT will independently review and synchronize state after verifying the results.

## Acceptance criteria

- The committed R48 function is executed in a newly initialized disposable PostgreSQL cluster on Lab; no existing database/service is used.
- All fixture dependencies are derived from R47-C2 and are not invented or silently simplified.
- The function is created under the intended owner and invoked through the intended caller role; ownership and direct-DML boundaries are queried and recorded.
- The full R47-C2 §7.9a F matrix is covered or each omitted row has an explicit, evidence-backed reason.
- R1–R8 produce the exact expected result and no writes; R9 produces exactly one correct transition/projection update.
- Relevant transition-chain, projection and deferred constraints are exercised and their actual behavior recorded.
- At least one real overlapping-session concurrency test proves the lock wait and resulting serialized outcome.
- Existing R48 offline tests pass unchanged (or their actual failure is reported).
- No R48 source, accepted decision, existing database/service, Lab configuration, Production resource, `main` or `development/v3-build` is changed.
- All runs, failures, limitations and cleanup results are honestly reported; complete staged diff and privacy scan are performed.

## Required verification

- Immediately before execution, read the current R49 branch HEAD and confirm it is the expected task base; if concurrent changes are present, stop and report.
- Before any Lab write, complete Phase 0 and prove the cluster/scratch paths are newly created and isolated.
- Record PostgreSQL version and exact cluster initialization/start/stop commands.
- Compare the fixture definitions to the precise R47-C2 declarations/guards they implement; include a mapping in the report.
- Verify function owner, SECURITY DEFINER, pinned search_path, writer context, execute grant and absence of direct table DML for the caller.
- Run the full matrix and capture pre/post state for every scenario.
- Demonstrate actual concurrent overlap and lock waiting, not just sequential calls.
- Run offline tests, SQL integration tests, privacy scan and complete staged-diff review; report exact commands and observed results.
- Verify no task-created process/socket/listener remains and document scratch cleanup or retention.
- Commit and push only this task branch. Report exact parent, commit SHA, changed paths and branch comparison; never force-push.
