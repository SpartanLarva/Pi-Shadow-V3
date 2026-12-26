# V3-RESEARCH-ARCH-001-R47-C2 — Independent review

**Review status: FAIL — CORRECTION REQUIRED**
**Review date:** 2026-12-26
**Reviewed commit:** `c77f1dc166986b32cf9914cbcb1f94f9f68ce398`
**Task branch:** `task/V3-RESEARCH-ARCH-001-R47-C2-owner-decisions`
**Execution-start / parent commit:** `a5de3039d97d9fcead7fb06eb57156c3c99a5d88`
**Review branch:** `review/V3-RESEARCH-ARCH-001-R47-C2-independent-review`

## 1. Recovery receipt and review scope

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Active task: V3-RESEARCH-ARCH-001-R47-C2, documentation-only incorporation of DL-047–DL-052.
- Next action: correct the remaining current-text contradictions and report the unmet pre-commit full-diff-review criterion; then submit a bounded successor for independent review.
- No blocker to the documentary correction. No implementation or SQL/DDL work is authorized.

Reviewed:
- R47-C2 successor draft and Channel B report at the reviewed commit.
- R47-C1 corrected draft as the predecessor.
- Owner decisions DL-047–DL-052 in `DECISION_LOG.md`.
- The R47-C1 independent-review limitations carried forward by the task.
- Relevant F4 check order, result taxonomy, reason rules, matrix, F5 separation, grant text and current task state.

## 2. Repository and scope verification

GitHub evidence:
- The task branch points to `c77f1dc166986b32cf9914cbcb1f94f9f68ce398`.
- The reviewed commit has exactly one parent: `a5de3039d97d9fcead7fb06eb57156c3c99a5d88`, matching the reported execution-start HEAD.
- Compare reports one commit ahead, zero behind, exactly two added files and no modified/deleted files:
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C2-REPORT.md` (+100 lines)
  - `reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md` (+2346 lines)
- `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`.
- `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.
- Independently extracted `GRANT` / `REVOKE` lines from R47-C1 and R47-C2: 8 lines in each; exact line sequences are identical.

These checks support the reported branch isolation and two-file scope. They do not establish that Claude reviewed the complete staged diff before committing.

## 3. Decision reconciliation — substantive policy

The core policy incorporation is substantially correct:

1. **DL-047:** `FAILED` accepts only `EXECUTION_FAILED`; `ABORTED` accepts only `EXECUTION_ABORTED`; NULL is rejected for both; `CREATED→RUNNING` carries no reason.
2. **DL-048:** R1–R9 use the accepted tokens; R4 `REPLAYED_TERMINAL_STATE` and R9 `TRANSITION_APPLIED` remain distinct.
3. **DL-049:** after the ordinary fence/authority checks, exact DL-045 terminal replay is evaluated before ordinary caller-reason validation. Exact F5 `CONFLICT_HOLD_OPENED` replay remains R4 but the value is not caller-valid for a new transition.
4. **DL-050:** `CREATED→RUNNING` during `CONFLICT_HOLD` returns R8 without a write; closing transitions remain permitted; F6 remains the release path.
5. **DL-051:** caller allow-list validation is inside F4; no reference table or storage CHECK is added; F5's separate internal write remains distinct.
6. **DL-052:** `CREATED→RUNNING` requires NULL; non-NULL returns R7 without mutation.

Matrix row 15a is logically correct: a new caller-supplied `CONFLICT_HOLD_OPENED` reason is outside the ordinary F4 caller allow-list and returns R7. Matrix row 18a is also correct: D-6 reason validation precedes D-7 hold validation, so non-NULL `p_reason` returns R7 even when the slot is in `CONFLICT_HOLD`. With NULL reason, the hold check returns R8.

The F4 first-write edge set, F5 reason separation, P-36 exclusion, D-2 lookup/lock/re-read sequence, and all eight GRANT/REVOKE lines are unchanged in the reviewed text.

## 4. Findings

### R47-C2-R01 — MAJOR: read-first paragraph contradicts the accepted decisions

**Location:** successor draft line 11, `Read this first`.

The paragraph says: **“every proposed result name and reason value is PROPOSED and Owner-reserved”**. That is false for the ordinary F4 policy now incorporated:
- the nine result names are OWNER-ACCEPTED by DL-048;
- the ordinary caller reason values and pairing are OWNER-ACCEPTED by DL-047;
- the NULL-only `CREATED→RUNNING` rule is OWNER-ACCEPTED by DL-052.

This directly contradicts the header's own `Driven by` statement, the new §0, §7.9 and §7.9a C/E/G. It misstates the decision status to every reader using the read-first summary.

**Required correction:** replace the sentence with wording that distinguishes the accepted F4 names/reason rules (DL-047, DL-048, DL-052) from the still-unapproved overall design draft. Do not imply that the whole draft is approved.

### R47-C2-R02 — MAJOR: evidence-class table omits the six new accepted decisions

**Location:** §7.9a A, line 1697.

The `DECISION` class is defined as an Owner-accepted entry in the decision log “(DL-044, DL-045, DL-046)”. In R47-C2, the governing accepted choices also include DL-047 through DL-052. The current classification is incomplete and inconsistent with the rest of the section.

**Required correction:** update the listed decision range to include DL-047–DL-052, or define the class generically and list all decisions relevant to this policy section.

### R47-C2-R03 — MINOR: future reason-extension criterion narrows DL-047

**Location:** §7.9a B, “Consequence for the proposal”, line 1730.

The sentence says every allow-list enlargement needs an Owner decision plus **“a named producer”**. DL-047 instead permits a future finer-grained proposal when supported by an **identified producer/consumer need** and a separate Owner decision. Requiring a producer alone is narrower than the accepted decision and excludes a consumer-need case.

**Required correction:** use the DL-047 criterion faithfully: an identified producer or consumer need, with a separate Owner decision. Do not create a stricter requirement.

### R47-C2-R04 — MINOR: matrix row 18 omits the NULL reason precondition

**Location:** §7.9a F, row 18, adjacent to row 18a.

Row 18 currently reads `CREATED; →RUNNING, slot in CONFLICT_HOLD` → R8. Row 18a correctly states that a non-NULL reason in the same hold condition returns R7 because D-6 precedes D-7. To make the matrix's scenarios mutually exclusive and the row 18 R8 result explicit, row 18 must state `p_reason NULL`.

**Required correction:** change row 18 to specify `p_reason NULL`; retain row 18a as the non-NULL/R7 case.

### R47-C2-R05 — MAJOR: required complete staged-diff review was not performed/evidenced

**Location:** Channel B report, “Tests and their actual results”; Owner's execution note.

The task explicitly required review of the complete staged diff (`git diff --cached`) before commit and required the report to record that review. The report states that this check was NOT YET RUN when it was written. The Owner's execution note confirms that the line diff was read but long lines were displayed truncated; the commit message therefore correctly does not claim a complete review.

This is an unmet task verification criterion. The report currently labels execution status `COMPLETE`, which overstates completion against the task's acceptance criteria.

**Required correction:** in the next report revision, mark the execution status `COMPLETE WITH DEVIATIONS` and state plainly that the complete staged diff was not reviewed before commit. A full post-commit independent comparison may reduce residual uncertainty but cannot retroactively make the pre-commit check have occurred. Do not claim a pre-commit review or hook output that was not observed.

## 5. R47-C1 limitations carried forward

The successor correctly retains the following limitations:
- `artifact_key` immutability depends on CANDIDATE guard text that is NOT PARSED / NOT EXECUTED.
- B.R search evidence is carried forward from the earlier execution-start commit and was not re-run for R47-C2.
- Raw terminal transcripts of earlier local checks are not retained.
- SQL parsing/execution, database, Lab, runtime, tests, guarded-data and Production activity are NOT RUN / NOT ACCESSED.

The Owner reports that privacy grep on both new files returned no matches. I did not independently rerun that local scan or the pre-commit hook. The report appropriately distinguishes the hook's unobserved output from an observed pass.

## 6. Verdict

**FAIL — CORRECTION REQUIRED.**

The six accepted policy decisions are substantially and correctly incorporated, and the two highlighted matrix consequences (15a and 18a) are correct. However, the current read-first paragraph and evidence-class table contradict or omit accepted decision status; the future reason-extension criterion is too narrow; row 18 needs an explicit NULL precondition; and a required pre-commit verification was not performed/evidenced while the report says COMPLETE.

Do not authorize F4 implementation from this result. The successor remains **PROPOSED — NOT APPROVED**. No SQL/DDL, implementation, database/Lab/runtime access, tests, deployment or Production action is authorized.

## 7. Next action

Issue a bounded documentation-only correction task for R47-C2-R01 through R47-C2-R05. Preserve the R47-C2 files as history; create a uniquely named successor draft/report or follow-up report under the existing never-overwrite rules. Then independently review the exact corrected result. No new Owner policy decision is required for these corrections because they reconcile the draft/report to DL-047–DL-052 and the already-issued task's verification criteria.
