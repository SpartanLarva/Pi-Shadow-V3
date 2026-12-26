# V3-RESEARCH-ARCH-001-R47-C1 — correct R47 F4 rejection/reason policy draft

**Task ID:** V3-RESEARCH-ARCH-001-R47-C1  
**Date issued:** 2026-12-26  
**Issued by:** ChatGPT (within the Owner-approved scope of DL-044–DL-046)  
**Priority:** P0  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R47-C1-f4-policy-corrections`  
**Task-branch creation base:** `83a4871db90079f4591270a23dcd67f8b5f7d4e6`  
**Claude execution-start HEAD:** read the current task-branch HEAD immediately before beginning work and report that exact SHA; use it as the compare base for the exactly-two-deliverable acceptance check.  
**Reviewed R47 task commit:** `eb78d7ed2563d9dad7797ba5ca995251cdc3d6fa`  
**Independent review:** `reviews/V3-RESEARCH-ARCH-001-R47-INDEPENDENT-REVIEW.md` on `review/V3-RESEARCH-ARCH-001-R47-independent-review`, commit `83a4871db90079f4591270a23dcd67f8b5f7d4e6`

## Objective

Produce a corrected, append-only R47 successor that resolves independent-review findings R47-R01–R47-R04 while preserving DL-044, DL-045 and DL-046. This is a bounded documentation/evidence correction only; it does not approve any proposed result token, reason value, schema choice or implementation.

## Context and governing material

Read and apply:
- `DECISION_LOG.md`: DL-044, DL-045, DL-046.
- Original R47 draft: `reviews/V3-RESEARCH-ARCH-001-R47-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-DRAFT.md` on the R47 task branch.
- Original R47 report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-REPORT.md`.
- Independent review: `reviews/V3-RESEARCH-ARCH-001-R47-INDEPENDENT-REVIEW.md` on the review branch above.
- R46 source draft and the specific R16/R18/R20 contract passages already cited by R47.
- `CLAUDE.md` and `handoffs/templates/REPORT_TEMPLATE.md`.

Before writing, read the current remote HEAD of the task branch and report it as the actual execution-start SHA. The branch includes the task setup and state-tracking commits made after its creation base above. Use the actual execution-start SHA—not the task-branch creation base—as the compare base for the two deliverables. If the branch changes concurrently after execution begins, stop and report; do not reset or overwrite concurrent work.

## Scope

Correct only the four findings:

### C1 — R47-R01: preserve DL-045 across all terminal states

R47 currently limits its replay branch to `FAILED` and `ABORTED`, while leaving `SUCCEEDED` as Owner-reserved. Reconcile the draft with the exact accepted DL-045 wording: after normal fence/authority checks, an attempt already in the requested terminal state with exactly matching recorded/requested reason is a successful idempotent replay; same terminal state with a different reason is a reason mismatch; a different terminal target is an illegal transition.

Apply the accepted predicate consistently to terminal states, including `SUCCEEDED`. The R47 contract says the F3 success transition records no reason, so assess the `SUCCEEDED` replay with `p_reason = NULL` and the mismatched-reason case accordingly. Do **not** add `RUNNING → SUCCEEDED` to F4's write-edge set; F3/F3R remain the only internal success writers, and F3R remains excluded under DL-044. Remove O-4 as an unresolved Owner choice unless a direct contradiction in the accepted decision text is demonstrated and precisely reported. Keep the exact replay-success API token/name unresolved as DL-045 requires.

Update every affected place consistently: taxonomy, D-4/D-5 check order, scenario matrix, unambiguity argument, O-2/O-3/O-4 and any summary/cross-reference. Do not merely add a note while leaving contradictory rows.

### C2 — R47-R02: define a feasible slot/attempt lock sequence

R47 D-2 says “Lock slot, locate the attempt”, but F4 receives an attempt ID and the slot key must be obtained from that attempt. Trace the relevant R46 logical schema, immutability rules and global lock order.

Specify a safe sequence that does not lock the attempt before the slot. At minimum assess:
1. a non-locking lookup of the attempt's immutable slot/key reference;
2. lock the slot;
3. lock and re-read the attempt under the slot lock;
4. revalidate the attempt-to-slot relationship before fence/state checks.

Do not assert that the lookup key is immutable unless the existing contract proves it. If the current contract does not establish a safe immutable lookup reference or equivalent, identify that exact gap and present the smallest documentary resolution without inventing a new schema mechanism or deciding an Owner-reserved matter. Keep unknown-attempt and all rejection branches no-write.

### C3 — R47-R03: make source-search evidence reproducible

The original draft claims no implemented F4 caller, wrapper, producer or consumer exists, but does not preserve a reproducible search record.

Add a concise evidence subsection to the corrected draft and report:
- exact commands/search terms actually run;
- repository commit/HEAD searched;
- tracked path/file classes included (including Python, SQL, shell and service/config source where present);
- relevant exclusions or limitations;
- exact no-match/match counts or output summary;
- clear distinction between executable source hits and Markdown/design-only references.

Search the actual repository, not just the original R47 document. Do not invent commands, output, callers or producers. No external retrieval.

### C4 — R47-R04: reconcile post-report check evidence

The original Channel B report says the privacy scan of the report, staged-diff check, exactly-two-path check and pre-commit hook were NOT YET RUN when it was written. The Owner subsequently reported that the privacy checks were clean and the pre-commit hook passed without bypass.

Check whether the actual outputs/results from that original execution are available in the prior execution record or repository evidence. If available, record the exact checks and actual outcomes, with the correct temporal qualification (after the original report was written). If not available, retain them as NOT VERIFIED / NOT RUN as appropriate and explicitly distinguish the Owner's later status statement from independently preserved command evidence. Do not claim a check passed without evidence. Do not rerun checks merely to recreate evidence that already exists; if a necessary check truly was not run and must now be run for this correction's acceptance, state that it is a new run and record the actual command/output summary.

## Restrictions

- Preserve DL-044, DL-045 and DL-046 exactly. No new Owner decision and no silent policy choice.
- Keep ordinary F4 state edges, grant, fence/authority checks, lock/transaction boundaries and schema unchanged.
- Keep F5 internal `CONFLICT_HOLD_OPENED` outside the caller-supplied ordinary F4 allow-list; keep it in the stored reason set as supported by the existing design.
- Keep P-36 `REPLACEMENT_TARGET_LOST` and all replacement/target-loss closure behavior deferred/inactive under DL-044.
- Keep the ordinary reason proposal bounded and clearly PROPOSED — NOT APPROVED. Do not invent fine-grained reason codes without a producer.
- Do not modify the original R47 draft/report, R46 or earlier historical drafts/reviews, the independent review, task file, or decision log.
- Documentation/evidence only. No SQL parsing/linting/execution, database connection/activity, source-code implementation, tests, Lab/host/runtime activity, guarded-data access, external retrieval, deployment or Production action.
- Do not change `main` or `development/v3-build`; do not open a PR.

## Expected deliverables

Exactly two new files relative to the execution-start HEAD:
1. `reviews/V3-RESEARCH-ARCH-001-R47-C1-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-CORRECTED-DRAFT.md`
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C1-REPORT.md`

The corrected draft must be complete and self-contained as the R47-C1 successor, not a short errata that requires readers to combine contradictory versions. Preserve the original R47 files unchanged.

## Acceptance criteria

- DL-045's exact state+reason replay rule is consistently applied to all terminal states, including `SUCCEEDED`, without adding F4 success write edges.
- The exact replay-success token remains unprescribed; same-state/different-reason and different-terminal-target cases remain distinct.
- D-2 describes a feasible, globally lock-order-safe lookup/lock/re-read sequence, or explicitly identifies the missing contract guarantee without inventing one.
- Source-search claims are reproducible from exact commands and observed output; implemented and design-only references are distinguished.
- Report evidence accurately reconciles original report timing with later check claims; no unsupported PASS is stated.
- All R47 policy boundaries, DL-044 restrictions, grants, ordinary F4 edges and transaction boundaries remain unchanged.
- All Owner-reserved matters still genuinely open are stated with alternatives and consequences; no Owner decision is inferred.
- Original R47 and R46 historical files remain unchanged.
- GitHub compare from the exact execution-start HEAD shows exactly the two deliverables and no other paths.
- ChatGPT can independently review the corrected draft and report without needing Claude to explain undocumented assumptions.

## Required verification

Report actual results only:
- Confirm execution-start HEAD and final commit SHA.
- Confirm exact two changed paths by Git diff and GitHub compare from the start HEAD.
- Confirm original R47 draft/report and R46 files are unchanged.
- Recheck DL-044–DL-046 references and F4/F5/F3 reason-writer distinctions in the corrected draft.
- Record exact source-search commands and results.
- Record any privacy scan, staged-diff review and pre-commit hook only if actually performed or supported by retained output; disclose bypass status.
- SQL, DB, tests, Lab, runtime and Production remain NOT RUN / NOT ACCESSED.
- Provide changed paths, commit(s), actual checks, limitations and recommended next action in the Channel B report. Do not mark COMPLETE if any acceptance criterion is unmet or unverified.
