# V3-RESEARCH-ARCH-001-R45 — clarify §7.9 F4 / P-36 initial-profile boundary

**Task status:** OPEN  
**Date:** 2026-12-25  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R45-f4-p36-contract-boundary`  
**Task setup base:** `982e59a273eb496d0ae1d9820c8f5c77ca83a7b6`  
**Claude execution-start HEAD:** read the current branch HEAD immediately before beginning work and report that exact SHA.  
**Governing decision:** DL-044  
**R44 independent review:** `reviews/V3-RESEARCH-ARCH-001-R44-INDEPENDENT-REVIEW.md`  
**R44 draft:** `reviews/V3-RESEARCH-ARCH-001-R44-POSTGRES-DDL-F4-P36-CLARIFICATION-DRAFT.md`

## 1. Objective

Resolve only R44-R01 from the independent review. Produce a complete append-only R45 successor draft and Channel B report. The issue is a documentation-boundary ambiguity inherited from R43 and not introduced by R44.

## 2. Required clarification

R44 §7.9 currently:
- presents the generic F4 terminal-replay behavior as a numbered check-order step, although R44 §1a item 1 and §9.2 say whether that rule belongs in the initial profile is NOT DECIDED;
- describes `REPLACEMENT_TARGET_LOST` as an allow-listed F4 reason used to close a replacement attempt, although the specific closure is deferred/inactive with P-36 under DL-044.

Clarify §7.9 so the current initial-profile contract and deferred/proposal-only text cannot be confused.

Required outcome:
1. Preserve the ordinary initial-profile F4 transitions and the existing `rss_writer` grant exactly.
2. Mark the `REPLACEMENT_TARGET_LOST` reason and replacement-attempt closure as deferred/inactive with P-36 and unavailable in the initial profile.
3. Mark the generic terminal-replay behavior as **NOT DECIDED for the initial profile**. Keep the historical/proposal description if useful, but do not present it as an adopted F4 rule.
4. Do not choose an alternative terminal-replay rule, rejection behavior, reason allow-list, or recovery behavior. Do not infer Owner intent.
5. Align any directly affected current summary/commentary in the draft and correct §14g's claim that §7.9 was already current/consistent.

## 3. Restrictions

- Documentation only. No source code, SQL parsing/linting/execution, database connection/activity, tests, Lab/host/runtime activity, guarded data, external retrieval, deployment or Production action.
- Do not change any function signature, grant, algorithm, lock, transaction boundary, schema object, index, trigger, state edge or accepted decision.
- Do not decide the generic F4 terminal-replay rule or invent an alternative. Do not decide a general reason allow-list.
- Do not make `REPLACEMENT_TARGET_LOST` available for ordinary attempts. Do not design override, recovery, lease, takeover or replacement behavior.
- Preserve the ordinary F4 grant and ordinary F4 state transitions.
- Preserve the complete R44 and R37–R43 historical records. Do not overwrite any historical draft or review.
- Keep the R45 draft **PROPOSED — NOT APPROVED; NOT EXECUTED**.

## 4. Deliverables and acceptance

Exactly two new deliverable files relative to the actual Claude execution-start HEAD:

1. `reviews/V3-RESEARCH-ARCH-001-R45-POSTGRES-DDL-F4-P36-CONTRACT-BOUNDARY-DRAFT.md`
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R45-REPORT.md`

Acceptance:
- §7.9 clearly separates ordinary F4 initial-profile contract from P-36-specific target-loss closure.
- The generic terminal-replay step is explicitly NOT DECIDED for the initial profile, not silently adopted and not replaced by a newly invented behavior.
- The existing ordinary F4 grant is byte-for-byte unchanged.
- No function signature, ordinary transition, algorithm, schema, grant, lock, transaction, state edge or Owner decision changes.
- §8/§8.1 and §9.2 remain consistent with §7.9.
- §14h records the static review and accurately describes the residual issue; §14g is preserved as the R44 historical record, except any strictly necessary current cross-reference/heading metadata.
- R44 and R37–R43 source documents/reviews remain unchanged.
- GitHub compare from the actual execution-start HEAD shows exactly the two deliverables above and no other paths.

The report must state the actual execution-start SHA, commit SHA, exact changed paths, concise diff summary, checks actually run, restrictions observed and remaining limitations. ChatGPT will independently review the complete result.
