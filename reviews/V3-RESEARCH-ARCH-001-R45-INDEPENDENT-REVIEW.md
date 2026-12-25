# V3-RESEARCH-ARCH-001-R45 — Independent review

**Review status:** FAIL — REVISION REQUIRED  
**Review date:** 2026-12-25  
**Reviewed commit:** `de496e935cdc9b17e3f3d6109694cd4b8cd6d46d`  
**Execution-start HEAD:** `13d98f5b30b77fa6352935543fa75d02e984811c`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R45-independent-review`

## 1. Executive result

R45 makes the requested documentation correction to the P-36 terminal-replay step and the `REPLACEMENT_TARGET_LOST` closure. The R44 finding is substantially addressed:

- §7.9 step (3) is explicitly labelled **NOT DECIDED for the initial profile**, retained only as historical/proposal text and not adopted as an F4 rule.
- The P-36 `REPLACEMENT_TARGET_LOST` reason and replacement closure are explicitly deferred/inactive, unavailable in the initial profile and not available for ordinary attempts.
- The ordinary F4 transitions and the F4 grant are preserved.
- The §14g historical record is not rewritten; the R45 cross-reference and §14h are added.

However, **R45-R01 (MEDIUM)** remains: §7.9 step (4) still says that if an edge is not allowed from the latest state, terminal states having no outgoing edges, the result is `REJECTED_ILLEGAL_EDGE`. If step (3) is not adopted, an F4 call whose requested state and reason already equal the terminal attempt's latest state falls through to step (4) and is rejected. That is an implied answer to the very repeat-call case which the R45 boundary note, §0 and report say remains NOT DECIDED and for which no rejection behavior has been chosen.

The document therefore does not yet consistently leave that case open. This is a specification ambiguity, not a request to choose either `ALREADY_TRANSITIONED` or `REJECTED_ILLEGAL_EDGE`.

**Verdict: FAIL — REVISION REQUIRED.** R46 is opened for a documentation-only clarification of the terminal-state branch of step (4). No Owner decision is inferred.

## 2. Independently verified repository facts

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- R45 branch: `task/V3-RESEARCH-ARCH-001-R45-f4-p36-contract-boundary`.
- R45 commit: `de496e935cdc9b17e3f3d6109694cd4b8cd6d46d`.
- Actual execution-start HEAD: `13d98f5b30b77fa6352935543fa75d02e984811c`.
- GitHub compare from the exact execution-start HEAD reports one commit ahead, zero behind, and exactly two added files:
  - `reviews/V3-RESEARCH-ARCH-001-R45-POSTGRES-DDL-F4-P36-CONTRACT-BOUNDARY-DRAFT.md`
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R45-REPORT.md`
- The R45 branch HEAD is the reported commit.
- At review time, `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`; `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.
- R45 and R44 draft statuses remain **PROPOSED — NOT APPROVED; NOT EXECUTED**.
- R45 source line comparison against R44 independently confirms the scoped changes: header/read-first metadata, new R45 change map, R44 map relabelled §0g, §1a cross-reference, §7.9 F4 bullet/boundary note, §14 heading, §14g cross-reference and new §14h. The source-draft comparison is 10 deleted/replaced lines and 42 added lines.
- Every `GRANT EXECUTE` line in R44 and R45 is byte-for-byte identical.
- The GitHub compare shows no edits to R37–R44, task/state/decision records or source code.
- DL-044 was read from the canonical decision log. It defers P-36 target-loss closure with the replacement path and does not decide the generic F4 terminal-replay behavior.

## 3. Scoped findings — accepted

### R45-A — P-36 terminal-replay status

**PASS.** §7.9 step (3) is labelled NOT DECIDED for the initial profile and as historical/proposal text only. The boundary note says it is not adopted as an F4 rule and does not select another behavior for a call whose requested state equals the latest state.

### R45-B — `REPLACEMENT_TARGET_LOST` and closure

**PASS.** The earlier “allow-listed reason” wording is moved out of the active contract and quoted as historical wording. The reason and replacement closure are marked deferred/inactive with P-36, unavailable in the initial profile and unavailable for ordinary attempts. No ordinary F4 reason allow-list is defined.

### R45-C — ordinary F4 grant and transitions

**PASS.** The ordinary F4 transitions remain textually unchanged. The complete set of `GRANT EXECUTE` lines is identical between R44 and R45. No grant, function signature, schema object, algorithm, lock, transaction boundary or accepted decision was changed.

### R45-D — append-only records and scope

**PASS.** R44's §14g is preserved as a historical record with one R45 cross-reference. The R44 change map is carried forward as §0g; prior maps retain their positions. R37–R44 source files are unchanged.

## 4. R45-R01 — step (4) still implies a rejection for the undecided terminal repeat-call

**Severity: MEDIUM — initial-profile F4 contract ambiguity**

The R45 §7.9 F4 bullet retains this rule as step (4):

> the edge must be allowed from the latest state (terminal states have none), else `REJECTED_ILLEGAL_EDGE`

Step (3), immediately before it, is now explicitly NOT DECIDED and not adopted as an initial-profile F4 rule. The retained order therefore leaves a concrete interpretive problem:

1. An attempt is already terminal.
2. The caller supplies the same `p_to_state` and the same recorded `p_reason`.
3. If step (3) is not part of the initial-profile behavior, execution proceeds to step (4).
4. Terminal states have no outgoing edge, so step (4) returns `REJECTED_ILLEGAL_EDGE`.

That is a defined rejection outcome for the exact repeat-call case. It conflicts with R45's statements that the repeat-call behavior and rejection behavior are not decided and that no alternative behavior has been selected.

The issue is not that `REJECTED_ILLEGAL_EDGE` is inherently wrong. It may ultimately be the Owner's choice. The issue is that the current text appears to select it by preserving step (4) immediately after marking step (3) unadopted.

**Required R46 clarification (documentation only):**
- Preserve step (4)'s ordinary invalid-edge check for cases outside the unresolved terminal-repeat case.
- Explicitly state that step (4) does not settle the outcome of a call whose latest state is already the requested terminal state while the step (3) decision remains open.
- Do not select `ALREADY_TRANSITIONED`, `REJECTED_ILLEGAL_EDGE`, another result, or any fallback behavior for that unresolved case.
- Do not change ordinary non-terminal edge validation, transitions, grant, function signature, schema, locks, transaction boundaries or accepted decisions.
- Correct §14h's claim that all current F4 references are consistent after R45; preserve §14h as the R45 historical review record and append a new §14i review note.
- State clearly that an Owner decision is required before an F4 implementation can define this repeat-call behavior.

No SQL or runtime behavior was tested or changed.

## 5. Evidence and limits

- Independently inspected R44 and R45 complete draft text, the R45 report, the R45 task, relevant §1a, §7.9, §8/§8.1 and §14g/§14h content, and DL-044.
- Independently compared R44 and R45 source text and compared the full `GRANT EXECUTE` line sets.
- The report's privacy scans, staged-diff check and pre-commit hook results were reported by the Owner; they were not independently rerun in this review.
- No SQL parsing/linting/execution, database, Lab, runtime, tests, guarded data, external retrieval, deployment or Production activity occurred.
- No source code, schema, grant, decision, main or development branch was changed.

## 6. Conclusion and next action

R45 correctly removes the P-36-specific closure and terminal-replay proposal from the adopted initial-profile contract, but the unchanged step (4) still implies a rejection for the same terminal repeat-call case. That leaves a contradiction between the step sequence and the explicit NOT DECIDED boundary.

**Final verdict: FAIL — REVISION REQUIRED.** R46 is opened for the bounded documentation clarification above. The Owner's choice among possible repeat-call outcomes remains reserved; no such choice is made by this review.
