# V3-RESEARCH-ARCH-001-R31 — Independent review

**Execution branch:** `task/V3-RESEARCH-ARCH-001-R31-checkpoint-reference-clarification`  
**Declared setup base in task:** `5172d7d2626842694f27dce219b88fa088d58f56`  
**Actual execution start / working base:** `78c04d496d6102f47a83e1f18651366b380dfef4`  
**Work commit:** `ea6179a3d929f40eea0b1d5a33c03d24f76ecdfb`  
**Report commit / execution HEAD:** `f942dc07a7e624016dfaf42a828629109fe1e6b2`  
**Review date:** 2026-12-24  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Repository and execution-base verification

Compared the actual execution start `78c04d496d6102f47a83e1f18651366b380dfef4` with reported HEAD `f942dc07a7e624016dfaf42a828629109fe1e6b2`. GitHub reports two commits ahead, zero behind, and exactly two changed paths:

1. Modified `reviews/V3-RESEARCH-ARCH-001-R20-R22-R1-CHECKPOINT-ALIGNMENT-NOTE.md`: four insertions, zero deletions.
2. Added `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R31-REPORT.md`: 45 lines.

The work commit `ea6179a3d929f40eea0b1d5a33c03d24f76ecdfb` contains only the alignment-note addition. The report commit `f942dc07a7e624016dfaf42a828629109fe1e6b2` adds only the Channel B report.

### Disclosed base deviation

The task file names `5172d7d2626842694f27dce219b88fa088d58f56` as its execution base. The report explains that three setup commits were subsequently present on the task branch before implementation began. This is independently confirmed:

- Comparing `5172d7d...` to `78c04d4...` shows exactly three commits and three setup paths: `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, and the R31 task file.
- The report correctly uses `78c04d4...` as the actual working base, excluding those already-existing setup changes from the implementation diff.
- Comparing the named setup base directly to final HEAD would therefore include setup paths and would not measure only the two R31 deliverables.

**Disposition:** the deviation is accepted. It is disclosed, evidence-supported and does not conceal implementation changes. The two-path claim is valid relative to the actual start of implementation, not relative to the earlier setup commit named in the task text.

## 2. Acceptance review

### R31-A01 — append-only preservation

**PASS.** Independently fetched the alignment note at the working base and at final HEAD. The complete prior file is a byte-identical prefix of the updated file (`startsWith` comparison of fetched contents). The appended suffix is exactly the new §9 and its paragraph. The GitHub diff confirms four additions and zero deletions.

Sections 1–8 remain byte-for-byte unchanged.

### R31-A02 — reference separation

**PASS.** The new §9 makes the intended separation explicit:

- Failed/abandoned checkpoint retry details, including checkpoint-ID reuse, event count and sequence, remain NOT SPECIFIED under R22-R1 §6.
- Physical and operational journal questions are located in R22-R1 §14.
- NEXT_ACTIONS item 63 concerns the separate Candidate C policy decisions on orphan handling, retry fairness/liveness and head-anchor failure-domain / rollback-loss risk; it does not specify failed-checkpoint retry semantics.

This is consistent with the actual R22-R1 §6 and §14 text and with the unchanged item 63. It corrects the ambiguity without changing any underlying policy or status.

### R31-A03 — scope preservation

**PASS.** The base-to-HEAD comparison contains only the two expected deliverables. NEXT_ACTIONS item 63 is byte-for-byte unchanged between the working base and final HEAD. No decision-log or source-protocol change is present in the two-path diff. D1, D2 and D3 remain Owner-reserved and unresolved.

### R31-A04 — tests and operational boundaries

**PASS.** No tests were run, as required. No code, database, Lab, runtime, guarded-data or Production work is reported or visible in the diff.

## 3. Verification limits

The report states that the privacy scan was clean and the repository hook passed without bypass. These are implementer-reported results; this review did not rerun the repository's full privacy scanner or hook. A narrow independent content inspection of the appended paragraph and report found no obvious private path or internal address pattern. This is not a substitute for rerunning the repository checks.

No tests were required or permitted.

## 4. Disposition

R31 is accepted **PASS WITH LIMITATIONS**.

The disclosed execution-base deviation is justified by the branch history and accepted. The actual implementation diff contains exactly the two expected paths. The alignment note is strictly append-only, and the new paragraph accurately separates the three reference scopes. No further correction is identified.

The R31 task can be closed in the existing NEXT_ACTIONS record. No follow-up task is warranted by this review. D1, D2, D3 and NEXT_ACTIONS item 63 remain unchanged and Owner-reserved.
