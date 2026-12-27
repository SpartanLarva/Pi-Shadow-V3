# V3-RESEARCH-ARCH-001-R50-C1 — Carry forward the accepted F1 corrections into the DL-053 successor

**Task ID:** V3-RESEARCH-ARCH-001-R50-C1
**Date issued:** 2026-12-27
**Issued by:** ChatGPT (architectural integrator; within existing documentation authority)
**Priority:** P0

## Objective

Produce an append-only corrected successor to the published R50 F4 contract draft. Preserve DL-053 and all R50 bootstrap changes, while carrying forward the four already-reviewed R47-C2-F1 corrections R01–R04. The current R50 draft is not accepted: it explicitly omits those corrections and therefore reintroduces known defects in the F4 contract text.

## Verified starting point

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Branch: `task/V3-RESEARCH-ARCH-001-R50-C1-carry-forward-F1-corrections`.
- Exact task base / execution-start HEAD: `148d2d1b44cfc7ed6dc48a5531b5f332e855011b` (published R50 Channel B report commit).
- R50 draft: `reviews/V3-RESEARCH-ARCH-001-R47-C2-D1-F4-WRITER-CONTEXT-BOOTSTRAP-PREREQUISITE.md`, blob `1788aaba24c7ac8cdd1e991d9a6874a9f69ef317`.
- R50 report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R50-REPORT.md`, blob `41e2cc1aabf60138e79781e6efdbc9f0923b7450`.
- F1 corrected basis: `reviews/V3-RESEARCH-ARCH-001-R47-C2-F1-FINAL-CORRECTED-DRAFT.md`, blob `3eaef3288c6e0e18230dc20d9f1c93eeff028d49`.
- F1 corrections R01–R04 were independently checked as PASS in the F1 draft review. The later F1 independent-review failure concerned only report/evidence reconciliation, not the corrected policy draft; subsequent R1-C1 review is PASS WITH LIMITATIONS. See `CURRENT_STATE.md` §§20BT, 20BU and 20BV on the R50 base ancestry for the recorded findings and dispositions.
- Owner decision DL-053 remains accepted and is recorded in `DECISION_LOG.md`.
- The R50 branch publication itself is verified: two commits ahead of its start HEAD, zero behind, exactly the R50 draft and report added. No project implementation or SQL source was changed.

## Findings requiring correction

R50 was deliberately based on the older R47-C2 draft rather than its reviewed F1 successor. That choice carries four known defects back into the new successor. F1 R01–R04 were wording/evidence-consistency corrections and do not change policy semantics, result names, reason values, check order, F4 edges, grants, locks, transaction boundaries, schema objects or Owner decisions.

1. **R01 — read-first status.** Replace the carried-forward statement that all result names and reason values are PROPOSED / Owner-reserved. State accurately that the ordinary F4 result names (DL-048), caller reason rules (DL-047, DL-052), and policy choices DL-049–DL-051 are Owner-accepted, while the overall design document remains PROPOSED — NOT APPROVED and NOT EXECUTED. Correct the predecessor references and clearly label any retained R47-C2 wording as historical.
2. **R02 — decision evidence class.** In §7.9a A, the DECISION class must identify DL-044 through DL-053 and the role of each decision relevant to the current text. Do not leave the evidence class limited to DL-044–DL-046.
3. **R03 — future reason-extension criterion.** Replace the narrowed “Owner decision plus a named producer” criterion with the F1-corrected criterion: an identified producer or consumer need together with a separate Owner decision (DL-047). Do not broaden the current allow-list.
4. **R04 — matrix row 18.** State explicitly that row 18 is `CREATED → RUNNING` with `p_reason IS NULL` and slot in `CONFLICT_HOLD` → R8. Keep row 18a as the non-NULL reason case → R7 because D-6 precedes D-7. The rows must be mutually exclusive and consistent with DL-050 and DL-052.

## Scope

1. Read the complete R50 draft, complete F1 corrected draft, DL-044–DL-053, the R50 report, and the relevant R49 report/review passages supporting DL-053.
2. Produce exactly one append-only successor draft under `reviews/`. Do not edit or replace the published R50 draft, R47-C2, F1, R48 SQL, or any prior report/review.
3. Preserve the R50 bootstrap addition exactly:
   - `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;`
   - executed by bootstrap superuser after `rss_owner` exists;
   - cluster-level, once per applicable cluster, before the first applicable SECURITY DEFINER writer function is created;
   - then create/replace that function as `rss_owner`;
   - no `ALTER SYSTEM`, `WITH GRANT OPTION`, `PUBLIC`, or `rss_writer` privilege;
   - GUC is not an authentication secret; security boundary remains SECURITY DEFINER ownership and absence of direct table DML for the caller.
4. Carry forward R01–R04 exactly in substance, adapted to R50 section numbering. Add a new top-level change map for this correction and relabel the carried-forward R50 map as historical; do not silently rewrite history.
5. Inspect the inherited §12.B item 11 statement that a test cluster is NOT AUTHORIZED. Determine from the R49 authorization/task records whether it remains accurate as a statement of current authorization. Do not infer ongoing authorization from the completed R49 task. If the wording is stale or ambiguous, make the smallest accurate clarification and map it; if it remains accurate, state why in the report.
6. Keep the document labelled PROPOSED — NOT APPROVED; NOT EXECUTED. This task grants no approval of the F4 design and no authority for SQL execution, Lab, database, runtime, rollout or Production work.
7. Do not change any F4 semantics, DL-044–DL-053, R48 SQL, grants, ownership boundaries, function signatures, schema objects, locks, fences, transaction boundaries or result/reason policies.
8. Produce one Channel B report with exact changed paths, commit(s), parent/base, findings disposition, checks actually run, full-diff review evidence, deviations and limitations.

## Restrictions

- Documentation/design correction only. No SQL parsing or execution, no `psql`, Lab, database connection, package installation, deployment or Production activity.
- No `sudo` or privilege escalation. If any unexpected step appears to require sudo, stop and report the exact command and intended effect for the Owner to run; do not execute it or seek an alternate privileged route.
- Do not update `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ChatGPT will independently review and synchronize state.
- Do not modify `main` or `development/v3-build`, open a PR, or merge.
- Preserve historical evidence and Channel A/Channel B never-overwrite rules.
- Before each commit, review the complete staged diff without truncation. If output must be chunked, cover every line and state the exact ranges reviewed. Do not describe a delta/set comparison as a literal full staged-diff reading.

## Required verification

1. Immediately before work, verify this branch HEAD is exactly `148d2d1b44cfc7ed6dc48a5531b5f332e855011b`; stop if it differs.
2. Compare the new successor against both R50 and F1. Identify all changed current normative statements and confirm every change is one of R01–R04, the DL-053 preservation, or the bounded §12.B clarification if justified.
3. Verify R01–R04 individually against F1 and the Owner decisions.
4. Verify the exact DL-053 grant, executor, cluster scope and installation order; verify no privilege expansion.
5. Verify the R48 SQL blob remains `2871feffccf6280d11dfaaa935e536977d56e62b` and no SQL/test file changed.
6. Run focused textual consistency and public-repository privacy checks; report exact commands and observed results. Do not claim SQL parsing, Lab execution or tests.
7. Review the complete staged diff before each commit and report the exact review coverage.
8. Push only this task branch by normal fast-forward, conditional on its remote ref still being the expected parent. Never force-push. Do not touch `main` or `development/v3-build`.

## Expected deliverables

1. One append-only corrected successor draft under `reviews/`.
2. One Channel B report under `handoffs/claude_to_chatgpt/`.
3. Commits on this R50-C1 task branch only.
