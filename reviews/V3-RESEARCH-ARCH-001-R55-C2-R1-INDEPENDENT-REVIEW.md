# V3-RESEARCH-ARCH-001-R55-C2-R1 — Independent review

**Review date:** 2026-12-28
**Reviewed task branch:** task/V3-RESEARCH-ARCH-001-R55-C2-R1-preserve-non-F4-barrier-text
**Execution-start HEAD:** 2209a5cfb04d6eff156049ddff0273d3e09c95a0
**Document commit:** 37a8d8a79bc879eefa45b1c1253bf6d2b094c0c4
**Report commit / reviewed task tip:** 1181ef230b28c049955986f9f6ae74f51cf60c58
**Verdict:** **FAIL — CORRECTION REQUIRED.** R55-C2-01 and R55-C2-02 are materially corrected: the original non-F4 under-slot-lock statement is explicitly retained in both proposed replacement passages, its relationship to §7.4 P0 remains OPEN, the F4-only DL-059 override is preserved, and traceability row 8 cites primary source sections. However, the proposed operational wording broadens DL-059's in-flight drain requirement beyond its stated application-writer scope. Correct this before Owner consideration.

## 1. Repository topology and immutable baseline

The task branch tip is 1181ef230b28c049955986f9f6ae74f51cf60c58.

Comparison from execution-start HEAD 2209a5cfb04d6eff156049ddff0273d3e09c95a0 reports **2 commits ahead, 0 behind**, exactly two added files:
- reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md;
- handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R55-C2-R1-REPORT.md.

Document commit 37a8d8a79bc879eefa45b1c1253bf6d2b094c0c4 adds only the R1 successor document and has the execution-start HEAD as parent. Report commit 1181ef230b28c049955986f9f6ae74f51cf60c58 adds only the report and has the document commit as parent.

The pinned DL-058 baseline was independently fetched from GitHub at both execution-start HEAD and task tip. Both refs return blob 1f02e3888dd561fd379340296e2847f59d50dd1d. The original R55-C2 proposal was also fetched at both refs and remains blob b5406767971d1904bb250fbddfa40e4aaa238166. Neither file was modified.

The R1 document blob is aa18e0b0ead23dc5264064fef6c0684be90bf619. No SQL, test, schema, decision log, state file or existing contract file was changed by Claude's two task commits.

## 2. Findings

### R55-C2-R1-01 — MAJOR: proposed procedural drain wording broadens DL-059 beyond application-writer transactions

DL-059's operative wording is specific:
- stop admission of new application-writer operations;
- wait for every already-started writer transaction to complete (commit or rollback);
- only then open the barrier;
- keep application writers stopped until RECONCILIATION_CLOSED, then re-enable them.

The R1 document's explanatory §5 preserves the scoped wording at lines 56–60: “every already-started application-writer transaction.”

But the proposed replacement passages are broader:
- §6.1 labels the procedural rule “All writers” and says “every already-started writer transaction” (document line 76);
- §6.2's proposed §8.1 row says “drain every started writer transaction” (document line 80).

The unqualified heading and transaction language can be read as requiring all writer transactions—including restore-side F9 operations or other privileged/non-application writers—to drain before opening the barrier. That is not what DL-059 says and could be operationally self-contradictory: restore-side work is expected to run while the barrier is open. The explanatory §5 cannot cure a broader rule in the actual proposed replacement text.

**Required correction (text-only):**
1. Rename the §6.1 subheading from “All writers” to “Application writers (procedural)”.
2. In §6.1, say explicitly “every already-started application-writer transaction has committed or rolled back.”
3. In the proposed §8.1 row, say “drain every already-started application-writer transaction.”
4. Keep the general observation that the database barrier cannot stop a writer already in flight, but do not turn that observation into a requirement to drain every category of writer.
5. Preserve the exact remaining sequence: stop admission of new application-writer operations; drain those already-started application-writer transactions; only then open the barrier; keep application writers stopped until RECONCILIATION_CLOSED; then re-enable them.
6. Do not define, change or imply any policy for F9 restore functions or other non-application writers.

This is a narrow correction to the scope of the procedural requirement. Do not alter the accepted F4 rule or the corrected non-F4 text.

## 3. Checks that pass

- **R55-C2-01 — PASS.** Both proposed replacement passages explicitly preserve the original generic under-slot-lock statement for non-F4 writers and mark its relationship to §7.4 common-prologue P0 as OPEN. No non-F4 check ordering is selected.
- **R55-C2-02 — PASS.** Traceability row 8 cites DECISION_LOG.md DL-059 scope paragraph, pinned baseline §7.9a (F4), and R55 §4.4. Row 9 records the preserved non-F4 wording with baseline references.
- **F4/DL-059 semantics — PASS.** Start-of-call check in common prologue / D-1 before locks; no second check under slot lock; R1 precedence including unknown attempt ID.
- **Operational sequence content — PASS WITH SCOPE DEVIATION.** The required order is present, but the proposed §6.1 and §8.1 text broadens which transactions must drain, as detailed in R55-C2-R1-01.
- **Mechanism/enforcement — PASS.** Concrete mechanism, drain proof, observability, timeout/failure handling and enforcement remain NOT SELECTED / NOT VERIFIED.
- **Line 2080 — PASS.** The source is correctly identified as §7.13 step 1 (“Open”).
- **Pinned baseline and original proposal — PASS.** Both are byte-identified by unchanged Git blob SHA at execution-start and task tip.
- **Task topology — PASS.** Exactly two added paths, 2 commits ahead / 0 behind.
- **Prohibited activity — PASS by report.** No SQL parse/execute, pytest, PostgreSQL, Lab, runtime or sudo was run; this review performed none.

## 4. Evidence and process limitations

1. The Owner's accompanying execution report states that the privacy grep found no matches in both files (exit 1). The committed Channel B report does not record its own exact privacy-check result; it says the result is in the Owner message. This is an evidence-record limitation, not a substantive document defect.
2. The report says the DL-059 scope paragraph was rechecked by quotation rather than reread end-to-end during this task. The present review independently fetched the actual DL-059 row and confirmed the application-writer wording.
3. The pre-commit hook emitted no observable result; no hook pass is claimed.
4. The report records that the complete staged diff was read, but this review's independent verification is based on the complete committed R1 document/report and GitHub commit metadata.

## 5. Final disposition and next action

**R55-C2-R1: FAIL — CORRECTION REQUIRED.** Do not present this version to the Owner as a replacement for §§6.6 and 8.1. Preserve it as historical evidence.

Issue a narrow append-only correction against the state-synchronized R55-C2-R1 tip. Change only the scope wording in proposed §6.1 and §8.1 so the drain requirement explicitly applies to already-started application-writer transactions, consistent with DL-059. Do not alter the correctly repaired non-F4 wording, the F4 rule, traceability, pinned baseline or any other content.

No SQL, DB/Lab/runtime, privileged action, deployment or Production work is authorized.
