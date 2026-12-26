# V3-RESEARCH-ARCH-001-R48 — Implement the ordinary F4 transition function

**Task ID:** V3-RESEARCH-ARCH-001-R48
**Date issued:** 2026-12-26
**Issued by:** ChatGPT (on behalf of / within scope approved by the Owner)
**Priority:** P0

## Objective

Implement the ordinary initial-profile PostgreSQL F4 function `rss.transition_artifact_attempt` from the Owner-approved R47-C2 contract, as an isolated SQL source artifact, and provide the strongest tests and static verification possible without connecting to or starting any database.

## Context

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Execution base: `766cee39ce1e6083f5e07d486feab6298b343cb5` on the task branch `task/V3-RESEARCH-ARCH-001-R47-C2-F1-R1-C1-command-evidence-qualification`. The branch was compared immediately before task-branch creation and was identical to this commit.
- Owner approval in the current conversation (2026-12-26): “Одобрявам F4 дизайна R47-C2 и разрешавам SQL/DDL реализацията в изолиран task branch, с тестове и независим преглед. Production и реална база данни не се разрешават.”
- Normative F4 contract: `reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md`, blob `e97b952c315ebde26c43cba6b4a4babfff537ee8`, especially §§6.2, 7.1, 7.9, 7.9a (C–F), 8 (T2), 9.1–9.2, 12.A (IB-05/IB-14/IB-15), and 14l.
- Governing Owner decisions: DL-044 through DL-052. In particular: DL-045 terminal replay; DL-047 paired FAILED/ABORTED reason values; DL-048 nine result tokens; DL-049 replay-before-reason-validation; DL-050 Conflict Hold start rejection; DL-051 function-internal reason enforcement; DL-052 NULL-only reason for CREATED→RUNNING.
- The F4 contract is approved as the basis for this bounded implementation task. Do not reinterpret that approval as approval of the entire Research State Store design or any other writer.
- The repository evidence in R47-C1 reports no tracked SQL files or implemented F4 callers at its search HEAD. Re-check the current task branch and use an existing source/test convention if one has since appeared; do not assume one.

## Scope

Implement only the ordinary initial-profile function:

`rss.transition_artifact_attempt(p_artifact_attempt_id uuid, p_fence_token bigint, p_to_state text, p_reason rss.reason_code) RETURNS rss.op_result`

1. Inspect the exact relevant R47-C2 contract and the referenced declarations/guards in the same design. Verify the actual repository source/test layout before choosing file paths.
2. Add the smallest necessary SQL source artifact for this one function. If no SQL source convention exists, a single standalone function-definition file under a clearly named `sql/` path is permitted. Do not create a migration framework, migration registry, version table, bootstrap schema, or unrelated SQL objects.
3. Implement the exact R47-C2 ordered contract:
   - D-1 restore barrier → R1.
   - D-2 non-locking attempt lookup by id; missing attempt → R2; lock slot; lock and re-read attempt; revalidate its `artifact_key` relationship to the locked slot.
   - D-3 compare supplied token with the attempt's own fence → R3.
   - D-4 exact terminal state + null-safe exact recorded-reason match → R4, no write; same terminal state with different reason → R5, no write. Applies to SUCCEEDED (recorded reason NULL), FAILED and ABORTED, and exact replay of F5's recorded `CONFLICT_HOLD_OPENED`.
   - D-5 enforce only the F4 first-write edges `CREATED→RUNNING`, `CREATED→FAILED`, `CREATED→ABORTED`, `RUNNING→FAILED`, `RUNNING→ABORTED`; otherwise R6. Do not add `RUNNING→SUCCEEDED`.
   - D-6 enforce the caller reason inside F4: CREATED→RUNNING requires NULL; FAILED requires exactly `EXECUTION_FAILED`; ABORTED requires exactly `EXECUTION_ABORTED`; otherwise R7.
   - D-7 reject CREATED→RUNNING in `CONFLICT_HOLD` with R8; closing edges remain permitted during a hold.
   - D-8 preserve the defensive current-fence check → R3.
   - D-9 append exactly one transition and update the `is_current` projection as specified; return R9.
4. Preserve the existing T2 transaction boundary and lock order. All rejection and replay outcomes are read-only. Do not add internal COMMIT, autonomous transactions, retries that change semantics, or side effects.
5. Preserve the distinction between caller-supplied F4 reasons and F5's internal `CONFLICT_HOLD_OPENED`. Do not allow that internal reason for a new caller-supplied transition.
6. Keep the existing function signature, grant, edge set, tables, types, indexes, triggers, transaction semantics and all accepted decisions unchanged. Follow the design's SECURITY DEFINER / pinned search_path and writer-context requirements where applicable; do not invent a new authorization rule. The fence is a staleness guard, not authorization.

## Restrictions

- **No connection to any database, no database server or test cluster, no `psql`, no Lab, no runtime, no guarded data, no production or production configuration.** Do not run any database operation.
- Tests and validation must be offline. Use only already available tools/dependencies; do not install packages or introduce a new test framework. If PL/pgSQL behavior cannot be meaningfully tested without a database, state that limitation explicitly rather than claiming runtime coverage.
- Do not modify `main` or `development/v3-build`; do not merge, open a PR, or publish to either branch.
- Do not implement F1, F2, F3, F5, F6, F7, F8, restore functions, grants/roles, schema bootstrap, migration/rollout/versioning, or any replacement/supersession path.
- Do not implement or permit `REPLACEMENT_TARGET_LOST`; P-36 remains deferred/inactive under DL-044.
- Do not add a reason reference table or storage-level CHECK constraint; DL-051 places the ordinary allow-list inside F4.
- Do not change any function signature, grant, schema object, index, trigger, lock order, transaction boundary, accepted decision or policy.
- Do not access secrets, private data, internal host/account names or private filesystem paths. Review all new content for public-repository safety.
- Do not edit or overwrite any earlier task, report, draft, review or evidence file. Do not change `DECISION_LOG.md`.
- If a required dependency is absent or the source contract is internally inconsistent, stop and report the exact blocker. Do not invent a substitute schema or widen scope.

## Expected deliverables

1. One SQL source file containing only the F4 function definition and strictly necessary function-local code.
2. Offline tests in the existing test structure, if available, covering the ordered decision contract and the function source's enforceable static properties. Do not add a parallel implementation or test framework merely to manufacture coverage.
3. One Channel B report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R48-REPORT.md`, with execution status, exact changed paths, commit SHA, tests/commands and actual results, limitations, defects and risks.
4. No state-document updates by Claude in this task; ChatGPT will independently review and then synchronize existing state records if verified status changes.

## Acceptance criteria

- The SQL function signature is byte-for-byte compatible with the R47-C2 signature.
- Every R1–R9 branch and the D-1–D-9 order matches R47-C2 and DL-044–DL-052.
- D-2 follows the non-locking lookup → slot lock → attempt lock/re-read → relationship revalidation sequence; no attempt-first row lock.
- Terminal replay is null-safe and precedes edge/reason validation; all terminal states are covered; replay and mismatch perform no writes.
- The five F4 first-write edges are exact; no RUNNING→SUCCEEDED write is introduced.
- Caller reason validation is inside F4 and matches DL-047/DL-052 exactly; F5's internal reason is replayable but not accepted for a new caller transition.
- CREATED→RUNNING is rejected in CONFLICT_HOLD; closing transitions remain allowed during a hold.
- No changes outside the F4 SQL source and its focused offline tests, plus the required Channel B report.
- No database, server, Lab, runtime, guarded-data or Production resource was accessed or changed.
- All available offline tests/static checks are run and reported truthfully. Any syntax or behavioral property that cannot be verified without a database is explicitly marked NOT VERIFIED.
- Complete staged diff is reviewed before each commit; task branch is pushed and its exact parent, changed paths and commit topology are reported. Do not force-push.

## Required verification

1. Read the current remote task-branch HEAD immediately before work and use it as the execution-start HEAD. Confirm it equals the task branch base unless a concurrent change is discovered; if it differs, stop and report.
2. Re-read the complete R47-C2 sections listed above and trace every referenced object/field/trigger/helper used by F4 before coding.
3. Inspect the repository's existing source and test layout; record why the chosen paths are the minimal fit.
4. Run offline SQL/PLpgSQL static validation only if a suitable tool is already available; identify precisely which grammar it validates. Do not claim that parsing the outer CREATE FUNCTION validates the PL/pgSQL body.
5. Run focused offline tests for the decision table and source-level invariants, if they can be added without introducing a duplicate authority or new framework. Report any gaps.
6. Review the complete staged diff, run public-repository privacy checks, and report exact commands and actual output. Never reconstruct missing command text or output.
7. Commit the implementation and report using the repository's commit/report conventions, push only this task branch, and report exact commit/parent/changed paths. Do not update `main` or `development/v3-build`.
