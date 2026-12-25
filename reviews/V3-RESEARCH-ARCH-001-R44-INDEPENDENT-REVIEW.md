# V3-RESEARCH-ARCH-001-R44 — Independent review

**Review status:** PASS WITH LIMITATIONS  
**Review date:** 2026-12-25  
**Reviewed commit:** `31c90dd5e260b0218fc1e9706539537fee19e2b9`  
**Execution-start HEAD:** `22faf42a5c71e9f7c7676a1196d900bcf4574e41`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R44-independent-review`

## 1. Executive result

R44 correctly resolves both assigned findings from the R43 independent review:

- R44-A: the §9.2 comment now preserves the ordinary F4 grant while explicitly excluding the P-36 `REPLACEMENT_TARGET_LOST` closure from the initial profile. The GRANT statement is unchanged.
- R44-B: F1R and F3R are removed from the undifferentiated §7.0 initial-profile writer inventory; their dedicated excluded rows and blocker references remain.

**Verdict: PASS WITH LIMITATIONS.** The two scoped corrections pass. However, R44 §14g's consistency-search conclusion that the §7.9 F4 text is "current and consistent" is not supported. The unchanged §7.9 contract still states the P-36 terminal-replay rule as an F4 check-order rule and still describes `REPLACEMENT_TARGET_LOST` as an allow-listed F4 reason, while §1a and the new §9.2 comment say that the generic replay rule is undecided and the target-loss closure is deferred/inactive. §8 and §8.1 correctly label the replacement closure as deferred, but §7.9 itself does not make the same boundary clear. This is an inherited R43 ambiguity, not a change introduced by R44. A narrowly scoped R45 documentation clarification is opened.

No Owner decision is made about terminal replay, the F4 reason allow-list, or any replacement/takeover behavior.

## 2. Independently verified repository facts

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- R44 branch: `task/V3-RESEARCH-ARCH-001-R44-f4-p36-summary-clarification`.
- R44 commit: `31c90dd5e260b0218fc1e9706539537fee19e2b9`.
- Execution-start HEAD: `22faf42a5c71e9f7c7676a1196d900bcf4574e41`.
- GitHub compare from the exact execution-start HEAD reports one commit ahead, zero behind, and exactly two added files:
  - `reviews/V3-RESEARCH-ARCH-001-R44-POSTGRES-DDL-F4-P36-CLARIFICATION-DRAFT.md`
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R44-REPORT.md`
- The compare shows no modifications to R37–R43, state/task records, decisions or source code.
- At review time, `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`; `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.
- Draft remains **PROPOSED — NOT APPROVED; NOT EXECUTED**.
- R43 draft and R44 report were independently fetched from the cited commits. The reported privacy scan, staged diff check and pre-commit hook results were supplied by the Owner; they were not independently rerun in this review.

## 3. Scoped findings — accepted

### R44-A — §9.2 ordinary F4 grant vs deferred P-36 closure

**PASS.** The revised comment states that `rss.transition_artifact_attempt` remains granted to `rss_writer` for ordinary artifact-attempt transitions in the initial profile. It separately states that the specific `REPLACEMENT_TARGET_LOST` closure of §7.8b is deferred/inactive with P-36 and is not initial-profile behavior. It also explicitly leaves the generic F4 terminal-replay question undecided. The actual GRANT statement is unchanged.

### R44-B — §7.0 initial-profile writer inventory

**PASS.** The aggregate row lists F1–F9 as initial-profile writers and explicitly excludes F1R/F3R from that row. The dedicated F1R and F3R excluded rows, with their existing blocker references, remain intact.

### R44-C — append-only and numbering housekeeping

**PASS.** R44 adds §0, carries the R43 map forward as §0f, and leaves the earlier R42–R38 maps in their original positions. No earlier map or historical record was rewritten. The report's explanation of the numbering collision is consistent with the document structure.

## 4. R44-R01 — §7.9 still presents P-36 semantics as part of the current F4 contract

**Severity: MEDIUM — inherited initial-profile boundary ambiguity**

R44 §14g classifies the §7.9 F4 bullet as "current and consistent". That classification is not correct:

1. §1a item 1 says the generic F4 terminal-replay rule is part of deferred P-36 and whether it belongs in the initial profile is **NOT DECIDED**.
2. The new §9.2 comment repeats that the generic F4 terminal-replay rule is not decided.
3. But §7.9 still presents the terminal-replay behavior as a numbered F4 check-order step: matching terminal state and reason returns `ALREADY_TRANSITIONED`, also when a newer attempt exists. The heading labels the function CONTRACT ONLY — NOT IMPLEMENTED, but the step itself is not labelled as a deferred proposal or unresolved alternative.
4. The same §7.9 F4 bullet says `REPLACEMENT_TARGET_LOST` is an allow-listed reason used to close a replacement attempt. The reason is part of the deferred P-36 closure, yet this statement sits in the general F4 contract without an initial-profile exclusion.
5. The F4 writer remains in the §7.0 initial-profile inventory and the ordinary F4 grant remains in §9.2. The generic `rss.reason_code` domain validates token shape, not an enumerated allow-list. The document therefore needs to distinguish ordinary F4 behavior from the P-36-only reason and the undecided terminal-replay rule.

The R43/R44 §8 transaction table already labels the T2c target-loss closure as deferred, and §8.1 labels replacement-related rows as future-option material. Those labels do not resolve the unqualified wording in §7.9.

**Required R45 clarification (documentation only):**
- Preserve F4's ordinary initial-profile transitions and grant.
- Mark the `REPLACEMENT_TARGET_LOST` reason/closure as deferred and unavailable in the initial profile.
- Mark the generic terminal-replay step as **NOT DECIDED for the initial profile**, not as an adopted F4 rule. Retain its historical/proposal description without choosing whether it is included.
- Do not invent an alternative replay rule or reason allow-list; do not modify any function signature, grant, algorithm, schema, state edge or accepted decision.
- Correct §14g's claim that §7.9 was already consistent, and record the precise residual distinction.

This is a documentation-boundary issue. No SQL or runtime behavior was tested or changed.

## 5. Historical records and remaining limits

- The carried-forward §14c and §14d historical records still group F1R/F3R with other writers under IB-01…IB-17. This is correctly disclosed in R44 §0 and is not a new finding; those records should remain append-only.
- The generic F4 terminal-replay rule remains unresolved. No Owner decision is inferred.
- Inert replacement DDL, the question whether to omit it from a future initial DDL, P-17 recovery-link shape, content re-finalization and other R43 §1a matters remain open.
- No SQL parsing/linting/execution, database, Lab, runtime, tests, guarded data, external retrieval, deployment or Production activity occurred in this review.
- No source code, schema, grant, decision, main or development branch was changed.

## 6. Conclusion and next action

R44's two assigned corrections are correct and accepted. The remaining §7.9 wording predates R44 but contradicts the now-explicit initial-profile status of P-36 and the undecided status of generic terminal replay. It should be clarified before this draft is treated as a coherent initial-profile implementation reference.

**Final verdict: PASS WITH LIMITATIONS.** R45 is opened for the bounded §7.9 documentation clarification only. No Owner-reserved technical choice is made.
