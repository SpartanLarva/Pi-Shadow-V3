# V3-RESEARCH-ARCH-001-R47-C2 — Incorporate Owner-approved F4 policy decisions

**Task ID:** V3-RESEARCH-ARCH-001-R47-C2
**Date issued:** 2026-12-26
**Issued by:** ChatGPT (within the Owner-approved project scope and DL-016)
**Priority:** P0

## Objective

Produce an append-only successor to the R47-C1 F4 rejection/reason policy draft that faithfully incorporates all six Owner-approved choices DL-047–DL-052, reconciles every current summary and cross-reference, and preserves the proposal's documentation-only / not-approved status. Provide a Channel B report with exact evidence and verification.

## Context

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Task branch: `task/V3-RESEARCH-ARCH-001-R47-C2-owner-decisions`.
- Base ref: R47-C1 tracking branch `task/V3-RESEARCH-ARCH-001-R47-C1-f4-policy-corrections` at commit `66886600f5cbbd6b8ef1330ed04fc3a693f19bfb`.
- R47-C1 corrected draft: `reviews/V3-RESEARCH-ARCH-001-R47-C1-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-CORRECTED-DRAFT.md`.
- R47-C1 Channel B report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C1-REPORT.md`.
- R47-C1 independent review: `reviews/V3-RESEARCH-ARCH-001-R47-C1-INDEPENDENT-REVIEW.md` (PASS WITH LIMITATIONS).
- Governing Owner decisions: DL-044–DL-052 in `DECISION_LOG.md`. In particular, DL-047 through DL-052 are the six decisions listed below.
- Current task/state records: `NEXT_ACTIONS.md` item 92 is DONE; `CURRENT_STATE.md` §20BL–§20BQ records DL-047–DL-052.
- The corrected R47-C1 draft is still **PROPOSED — NOT APPROVED**. Owner decisions settle the listed policy choices; they do not approve the draft as a whole or authorize implementation.

### Exact decisions to incorporate

1. **DL-047 / O-1 — reason values and pairing:** ordinary F4 `FAILED` accepts only `EXECUTION_FAILED`; ordinary F4 `ABORTED` accepts only `EXECUTION_ABORTED`; neither accepts NULL. The non-closing `CREATED→RUNNING` edge carries no reason. Finer-grained values require a separately justified proposal and Owner decision.
2. **DL-048 / O-2 — result taxonomy:** R1 `REJECTED_RESTORE_BARRIER`; R2 `REJECTED_NO_SUCH_ATTEMPT`; R3 `STALE_FENCE`; R4 `REPLAYED_TERMINAL_STATE`; R5 `REJECTED_REASON_MISMATCH`; R6 `REJECTED_ILLEGAL_EDGE`; R7 `REJECTED_REASON_NOT_ALLOWED`; R8 `REJECTED_CONFLICT_HOLD`; R9 `TRANSITION_APPLIED`. R4 replay and R9 new transition are distinct.
3. **DL-049 / O-3 — check order:** after normal fence/authority checks, evaluate the DL-045 exact terminal-state + exact recorded-reason replay predicate before ordinary caller-supplied reason allow-list validation. Exact replay is read-only and applies to every terminal state, including SUCCEEDED with NULL and exact repeats of F5's internally recorded `CONFLICT_HOLD_OPENED`. This does not make that internal reason caller-valid for a new ordinary transition.
4. **DL-050 / O-5 — active Conflict Hold:** reject ordinary F4 `CREATED→RUNNING` during slot `CONFLICT_HOLD` with R8 and no write. Closing `CREATED/RUNNING→FAILED/ABORTED` transitions remain permitted during the hold. Release remains through the existing audited F6 procedure.
5. **DL-051 / O-6 — enforcement location:** enforce the ordinary F4 caller-supplied reason allow-list inside the F4 function. Do not add a reference table or storage-level CHECK constraint at this stage. F5's internal write remains separate.
6. **DL-052 / O-7 — reason on RUNNING edge:** ordinary F4 `CREATED→RUNNING` requires `p_reason IS NULL`; non-NULL input returns R7 and causes no mutation.

### Boundaries that must remain explicit

- Preserve DL-044–DL-046 and DL-045 terminal-repeat semantics. Do not alter the ordinary F4 first-write edge set, grants, authority/fence checks, slot/attempt lock sequence, transaction boundaries, schema objects, indexes, triggers or any SQL/DDL text.
- Preserve the distinction between caller-supplied ordinary F4 reasons and F5's internal `CONFLICT_HOLD_OPENED`. The latter may be part of the stored reason domain but is not in the caller-supplied ordinary F4 allow-list. Under DL-049 an exact replay of that already-recorded reason is still R4.
- Keep P-36 `REPLACEMENT_TARGET_LOST` deferred/inactive and excluded from ordinary F4 caller reasons.
- O-4 remains withdrawn, not an Owner decision; do not re-open it.
- Do not infer additional policy from the decisions. Where the source draft has a contradiction or an affected cross-reference, reconcile it explicitly and record the precise scope.
- Retain the R47-C1 review limitations: candidate immutability guard is NOT PARSED / NOT EXECUTED; raw terminal transcripts are not retained; do not upgrade these to PASS or claim tests that were not run.

## Scope

Documentation and evidence only.

1. Read the six decision entries and the R47-C1 draft/report/review from this branch.
2. Create one complete, self-contained, append-only successor draft. Update every current normative location affected by DL-047–DL-052, including the header/read-first note, change map, §7.9 and boundary notes, §7.9a tables and check order, reason rules, result definitions, matrix rows, Owner-choice section, summary/consistency sections and review-scope record. Preserve historical R47-C1 text as history with a clear supersession note rather than silently rewriting its historical account.
3. Ensure the final ordered flow is internally consistent: normal fence/authority checks; DL-045 terminal replay/mismatch branch; ordinary edge validation; ordinary reason validation (including NULL-only CREATED→RUNNING); Conflict Hold check for CREATED→RUNNING; then write/result. Preserve the actual ordering constraints already specified by the draft and decisions; if any ambiguity remains, report it rather than inventing semantics.
4. Create a new Channel B completion report with the actual diff scope, commit SHA, checks actually run, unrun checks, limitations, defects and next step.
5. Do not update accepted decisions. DL-047–DL-052 already govern.

## Restrictions

- No SQL/DDL edits, parsing, execution, linting or tests.
- No database, Lab, runtime, guarded-data, exchange, host or Production access.
- No implementation or changes to code/configuration, grants, schema, functions, state machines, locks or transaction behavior.
- Do not change `main` or `development/v3-build`; do not merge or publish to them.
- Do not edit or overwrite the R47, R47-C1, R46 or independent-review historical files. Use new uniquely named successor files.
- Do not change `DECISION_LOG.md`; no new decision is being made.
- Do not mark the proposal approved or implementation-ready. The six decisions are accepted, but the complete successor draft remains **PROPOSED — NOT APPROVED** pending independent review and any further required approval.
- Do not claim tests, scans, diff review, privacy checks or pre-commit results unless actually run and evidenced. Review the complete staged diff before committing.
- Follow public-repository restrictions in `PISHADOW_V3.md` §6 and all `CLAUDE.md` rules.

## Expected deliverables

Exactly two new files relative to the execution-start HEAD:

1. `reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md` — complete successor draft.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C2-REPORT.md` — Channel B report from the existing report template.

The Channel A task file is already present before execution-start HEAD and is not one of the two deliverables.

## Acceptance criteria

- All six decisions DL-047–DL-052 are represented accurately and with no scope expansion.
- All current normative statements and cross-references agree with those decisions; stale open labels for O-1/O-2/O-3/O-5/O-6/O-7 are removed from current sections and retained only where explicitly identified as historical/superseded. O-4 is consistently marked withdrawn.
- R1–R9 use the exact accepted names and meanings; R4 and R9 remain distinct.
- Ordinary caller reason rules are exact: FAILED → EXECUTION_FAILED; ABORTED → EXECUTION_ABORTED; CREATED→RUNNING → NULL only. F5's internal CONFLICT_HOLD_OPENED is not caller-allowed, but exact terminal replay remains accepted under DL-049.
- The hold rule rejects only CREATED→RUNNING during CONFLICT_HOLD; closing transitions remain permitted.
- Function-internal allow-list enforcement is selected; no reference table or storage CHECK is introduced.
- The ordinary F4 edge set, grants, fence/authority checks, lock sequence and all non-policy technical text remain unchanged unless a textual correction is strictly required to prevent contradiction and is identified in the change map.
- P-36 REPLACEMENT_TARGET_LOST remains deferred/inactive and excluded.
- Historical files are untouched; exactly two new deliverable paths are present relative to execution-start HEAD.
- The report accurately records the execution-start HEAD, changed paths, commit SHA, full staged-diff review, commands and actual results; SQL/DB/Lab/runtime/tests/Production are explicitly NOT RUN / NOT ACCESSED.

## Required verification

1. Read and record the actual remote task-branch HEAD immediately before work; use that as execution-start HEAD.
2. Confirm the six decision entries DL-047–DL-052 against `DECISION_LOG.md`; no other interpretation source supersedes them.
3. Build a targeted inventory of every current occurrence of O-1/O-2/O-3/O-5/O-6/O-7 and the old unapproved result/reason labels in the R47-C1 draft; distinguish current normative text from explicitly historical sections. Repeat the same inventory after editing and show the delta.
4. Compare the successor against R47-C1 and confirm the exact changed scope; verify all R1–R9 names, reason mappings, replay order, Conflict Hold rule, enforcement location, ordinary F4 edge set and grants.
5. Review the complete staged diff (`git diff --cached`) before commit; record the actual result.
6. Run the repository's applicable documentation/privacy checks and pre-commit hook if available; record exact commands and actual outcomes. If any check cannot be run, state why.
7. Verify exactly two added deliverable paths from execution-start HEAD and no modifications to historical files; verify remote task-branch HEAD after push.
8. Do not run SQL, tests, database, Lab, runtime, guarded-data or Production operations.
