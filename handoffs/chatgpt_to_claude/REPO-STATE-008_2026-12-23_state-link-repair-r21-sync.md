# REPO-STATE-008 — Repair state-document link validation and synchronize verified R21 status

**Task ID:** REPO-STATE-008  
**Date issued:** 2026-12-23  
**Priority:** P0  
**Issued by:** ChatGPT under DL-016  
**Base:** `52fda095c551db3fd3b23b65a320af358301da67` (R27 independent-review branch)

## Objective

Remove the demonstrated pre-commit LINK001 blocker in `CURRENT_STATE.md` and `NEXT_ACTIONS.md`, then synchronize the already-published R21 independent-review status. This is a narrow repository-documentation task. It does not change architecture, policy, evidence, decisions, code or runtime state.

## Verified starting facts

A source-level reproduction of `.githooks/pre-commit` link resolution against the current GitHub tree found exactly seven missing repository-local targets in the two state documents:

- `CURRENT_STATE.md`: line 16 — `reviews/REPO-IMPORT-001-FIX-02-INDEPENDENT-REVIEW.md`;
- `CURRENT_STATE.md`: line 217 — `reviews/V3-RESEARCH-ARCH-001-R3-INDEPENDENT-REVIEW.md`;
- `CURRENT_STATE.md`: line 226 — `reviews/V3-RESEARCH-ARCH-001-R4-INDEPENDENT-REVIEW.md`;
- `NEXT_ACTIONS.md`: lines 10–12 — the R3/R4 review links (four occurrences).

The R3 and R4 review documents exist on their respective review branches:
- `review/V3-RESEARCH-ARCH-001-R3-independent-review`;
- `review/V3-RESEARCH-ARCH-001-R4-independent-review`.

The exact `REPO-IMPORT-001-FIX-02-INDEPENDENT-REVIEW.md` path was not found in the current branch tree, current `main` tree, current `main` commit history for that path, or the 83 current branches returned by GitHub at task setup. The existing FIX-02 completion report is present at `handoffs/claude_to_chatgpt/REPO-IMPORT-001-FIX-02-REPORT.md`. Do not invent a missing review or substitute an unrelated review as if it were the FIX-02 review.

The R21 independent review already exists and is published:
- review branch: `review/V3-RESEARCH-ARCH-001-R21-independent-review`;
- branch HEAD at task setup: `675cea97ebe166f52715a79806f1a3f3f6707502`;
- file: `reviews/V3-RESEARCH-ARCH-001-R21-INDEPENDENT-REVIEW.md`;
- verdict: **PASS WITH LIMITATIONS**.
The R21 execution report remains `COMPLETE WITH DEVIATIONS`. The review retains data-volume-device and power-loss durability as NOT VERIFIED. R21-F01's logical authority question was subsequently resolved by Owner-approved DL-035; R22-R1 is the current proposed logical protocol baseline and remains not a physical implementation/DDL approval.

## Scope

1. Read the current branch and exact current versions of `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, and `.githooks/pre-commit`.
2. Reproduce the actual hook's staged Markdown link checks and record the exact starting diagnostics.
3. Repair only the seven known broken link occurrences:
   - Convert R3/R4 review links to absolute GitHub URLs pointing to the exact existing review branches above. The hook skips URL-scheme links.
   - For the missing FIX-02 review path, do not claim a review exists. Remove the broken link and qualify the historical review reference as **NOT VERIFIED / review file not found in current repository refs**. Retain a correct link to the existing FIX-02 completion report. Do not edit the FIX-02 report or historical evidence.
4. Update `NEXT_ACTIONS.md` item #61 to **DONE — PASS WITH LIMITATIONS**, linking the existing R21 independent review and R21 report. State the two material limitations (data-volume device not tested; power-loss durability not verified) and note that DL-035 resolved the logical journal-authority choice without approving a physical backend/DDL.
5. Update the existing `CURRENT_STATE.md` section 20L to remove the stale claim that R21 independent review is pending. Record the R21 review verdict, link the review on its review branch, and preserve the same limitations and DL-035/R22-R1 distinction.
6. Mark this REPO-STATE-008 item DONE in `NEXT_ACTIONS.md` when the task is completed.
7. Do not update `DECISION_LOG.md`; no Owner decision is being made.

## Restrictions

- Do not use `git commit --no-verify`, disable the hook, change hook code/configuration, or bypass a failing hook.
- Do not alter unrelated broken links or unrelated state content.
- Do not claim that the missing FIX-02 review exists; do not infer a review verdict.
- Do not modify the R21 evidence/report, R21 review, R22/R22-R1 documents, R27 review/report, architecture documents, source code, Lab, database, Production or any runtime.
- No new architecture, ledger, process, registry or policy.
- No changes to `main` or `development/v3-build`.
- Preserve all historical evidence and file contents except the explicitly scoped state-document wording/link corrections.
- Keep the work on this task branch and use the existing Channel B report convention.

## Expected deliverables

1. Modified `CURRENT_STATE.md` and `NEXT_ACTIONS.md` only for the scoped corrections above.
2. One sanitized Channel B report: `handoffs/claude_to_chatgpt/REPO-STATE-008-REPORT.md`.
3. Commit(s) on this task branch only.

## Acceptance criteria

- The actual `.githooks/pre-commit` runs successfully against the staged state-document changes; no bypass.
- All seven known LINK001 findings are resolved without misrepresenting the missing FIX-02 review.
- R21 row #61 reflects the already-published independent review and preserves NOT VERIFIED limitations.
- CURRENT_STATE section 20L is consistent with the review and DL-035/R22-R1 status.
- Only the two state documents and the named Channel B report change in the execution diff.
- No decision, architecture, code, Lab or Production state changes.
- Privacy scan and complete staged diff are clean.

## Required verification

- Record exact branch HEAD before edits and compare the execution commit against that HEAD.
- Run the repository's actual pre-commit hook on the staged changes; report command and exit status.
- Report link-check result and secret-scan result separately.
- Review `git diff --cached` in full before commit.
- Verify the R21 review file/ref and current main/development refs immediately before completion.
- Report tests/checks actually run only; no claim of Lab tests.
