# V3-RESEARCH-ARCH-001-R55-C2 — Independent review

**Review date:** 2026-12-28  
**Reviewed task branch:** task/V3-RESEARCH-ARCH-001-R55-C2-dl059-restore-barrier-contract-clarification  
**Execution-start HEAD:** 94d8321ef3d77b585f2c1716c4d1eed2c2f3f8ed  
**Document commit:** 0a953ae302ea446719ef4d89ca10f943e578c7c2  
**Report commit / reviewed task tip:** e3b3bbec36d9a2a09ec88016ac9417e84891223f  
**Verdict:** **FAIL — CORRECTION REQUIRED.** The F4/DL-059 rule and procedural sequence are accurately represented, the pinned baseline is unchanged, and the publication scope is exact. However, the proposed replacement passages for §6.6 and §8.1 do not actually preserve the existing non-F4 wording they claim remains unchanged. Adopting them verbatim would remove the baseline's generic “every writer function checks barrier_open() under the slot lock” statement for writers other than F4, thereby changing unresolved contract text outside DL-059's scope. Correct this before Owner consideration.

## 1. Repository topology and baseline preservation

GitHub task branch tip is e3b3bbec36d9a2a09ec88016ac9417e84891223f.

Comparison from execution-start HEAD 94d8321ef3d77b585f2c1716c4d1eed2c2f3f8ed reports **2 commits ahead, 0 behind**, exactly:
- added reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION.md;
- added handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R55-C2-REPORT.md.

Document commit 0a953ae302ea446719ef4d89ca10f943e578c7c2 adds only the proposed successor document. Report commit e3b3bbec36d9a2a09ec88016ac9417e84891223f adds only the Channel B report and has the document commit as its parent.

The DL-058-pinned baseline was independently fetched from GitHub at both the execution-start ref and the final task branch. Both return blob 1f02e3888dd561fd379340296e2847f59d50dd1d. The pinned specification is unchanged.

The new document blob is b5406767971d1904bb250fbddfa40e4aaa238166. No SQL, test, schema, decision log, state file or existing contract file was changed by Claude's task commits.

## 2. Findings

### R55-C2-01 — MAJOR: proposed replacement text drops the non-F4 baseline statement

The original pinned §6.6 line 1002 says:

> The barrier blocks writers only because every writer function checks barrier_open() under the slot lock.

The original §8.1 final row, line 2133, repeats:

> every function checks barrier_open() under the slot lock.

DL-059 supersedes this wording **for F4 only**. Its scope paragraph expressly says it resolves only the F4 ordering choice and does not make an ordering decision for other writers. The successor document itself correctly acknowledges this in §§4 and 8.

But the proposed replacement §6.1 says only:

> For writer functions other than F4, this clarification neither confirms nor changes the existing contract provisions, which remain as written pending separate evidence and decision.

That does not preserve the actual §6.6 statement when §6.6's paragraph is replaced: the generic under-slot-lock sentence disappears. The proposed §6.2 similarly replaces the §8.1 row and says “For writers other than F4 this row is not changed by this clarification,” while omitting the row's existing generic statement. Saying that a row is unchanged while supplying replacement text that deletes part of it is internally inconsistent.

This would silently change unresolved contract wording for F1–F3, F5–F9 and research-lifecycle writers, even though no decision for those writers was authorized.

**Required correction:** In both proposed replacements, explicitly preserve the original under-slot-lock statement for writers other than F4, clearly separated from the F4-specific DL-059 rule. Also state that the apparent relationship between that preserved non-F4 wording and §7.4's common-prologue P0 pre-lock check remains unresolved and is not decided by this addendum. Do not select either ordering for non-F4 writers. Preserve the F4-specific statement that DL-059 supersedes the under-slot-lock wording for F4.

The correction must be textual only. Do not alter the pinned baseline or make a new decision.

### R55-C2-02 — MINOR: traceability row 8 cites the addendum itself, not a source section

The final traceability row says the F4-only scope maps to “§4 above” in the baseline-source column. Section 4 is part of the new addendum, not the pinned baseline. The scope is grounded in DL-059's scope paragraph and the F4-specific contract in baseline §7.9a; R55 §4.4 is the originating review context.

**Required correction:** Replace the self-reference with exact source references, e.g. DECISION_LOG.md — DL-059 scope paragraph; baseline §7.9a (F4); R55 §4.4. Do not change the scope itself.

## 3. Checks that pass

- **F4/DL-059 semantics — PASS.** Start-of-call check, before slot/attempt locks; no second check under slot lock; R1 precedence including unknown attempt ID.
- **Operational sequence — PASS.** Stop new application-writer admission; drain every in-flight transaction to commit/rollback; only then open the barrier; keep writers stopped until RECONCILIATION_CLOSED; then re-enable.
- **Procedural boundary — PASS.** The document does not claim that barrier_open(), a slot lock or a second read performs the drain. The concrete mechanism, observability, timeout/failure handling and enforcement remain NOT SELECTED / NOT VERIFIED.
- **§7.4 / §7.9a compatibility — PASS.** Their meaning is preserved; D-1–D-9, R1–R9, R1 precedence and slot→attempt lock order remain unchanged.
- **Corrected source reference — PASS.** Pinned line 2080 is §7.13 step 1 (“Open”), not §6.8. The successor now cites §7.13 correctly.
- **Scope statement — PASS as narrative.** Sections 4 and 8 explicitly say no decision is made for other writers. The failure is limited to the actual proposed replacement text, which does not preserve that narrative promise.
- **Pinned baseline — PASS.** Exact blob 1f02e3888dd561fd379340296e2847f59d50dd1d at both execution-start and task tip.
- **Task topology — PASS.** Exactly two added paths, 2 commits ahead / 0 behind. No existing file changed.
- **Prohibited activity — PASS by report.** No SQL parse/execute, pytest, PostgreSQL, Lab, runtime or sudo was run; this review performed none.

## 4. Evidence and process limitations

1. The Channel B report says the privacy check on the report is run before commit but does not record its actual result. Do not infer a pass.
2. Claude read the R55 and R55-C1-R1 independent reviews by keyword rather than end-to-end. This is disclosed in the report. The present review independently inspected the relevant R55-F4 finding and the complete R55-C1-R1 review.
3. The pre-commit hook emitted no observable result; no hook pass is claimed.
4. Claude reports that the complete staged diff was read before commit. This review independently fetched and read the complete committed successor document and report; it did not reproduce Claude's local staged-diff procedure.

These are non-blocking evidence limitations, but the substantive R55-C2-01 defect blocks acceptance of the proposed replacement text.

## 5. Final disposition and next action

**R55-C2: FAIL — CORRECTION REQUIRED.** Do not ask the Owner to accept this version as a replacement for §§6.6 and 8.1. Preserve the current document and report as historical evidence. Issue a narrow R55-C2-R1 correction task against a new task branch from the independently reviewed/state-synchronized R55-C2 tip.

R55-C2-R1 must correct only:
1. the §6.1 proposed replacement so the old under-slot-lock statement remains explicitly in force for non-F4 writers, with its relationship to §7.4 marked unresolved;
2. the §6.2 proposed §8.1 row on the same basis;
3. traceability row 8 to cite DL-059 and exact source sections.

No change to the pinned baseline, F4 rule, operational sequence, mechanism status, SQL, database, Lab, runtime or Production is authorized.
