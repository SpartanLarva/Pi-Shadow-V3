# V3-RESEARCH-ARCH-001-R44 — clarify F4/P-36 initial-profile summaries

**Task status:** OPEN  
**Date:** 2026-12-25  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R44-f4-p36-summary-clarification`  
**Task setup base:** `c0991bae88cd8bbb6721283128a2ea1c15eb48d0`  
**Claude execution-start HEAD:** read the current branch HEAD immediately before beginning work and report that exact SHA; setup commits are not the execution-start base.  
**Governing decision:** [DL-044](../../DECISION_LOG.md)  
**R43 independent review:** [R43 review](../../reviews/V3-RESEARCH-ARCH-001-R43-INDEPENDENT-REVIEW.md)  
**R43 design:** [R43 initial-profile draft](../../reviews/V3-RESEARCH-ARCH-001-R43-POSTGRES-DDL-INITIAL-PROFILE-DRAFT.md)

## 1. Objective

Resolve only R43-R01 and R43-R02 from the independent review. Produce a complete append-only R44 successor draft and a Channel B report. This is a documentation-only clarification; no algorithm, schema, grant, policy or implementation behavior is to change.

## 2. Required corrections

### R44-A — §9.2 F4 grant comment (R43-R01, MEDIUM)

The current §9.2 comment says that `rss.transition_artifact_attempt` is granted to `rss_writer` and is the closure path of §7.8b. That wording can imply that the replacement-target-loss closure is available in the initial profile, even though §7.8b/P-36 is deferred.

Clarify that:
- `rss.transition_artifact_attempt` remains granted for ordinary artifact-attempt transitions in the initial profile.
- The specific `REPLACEMENT_TARGET_LOST` closure path in §7.8b is deferred/inactive with P-36 and is not an initial-profile behavior.
- Do not remove or narrow the ordinary F4 grant.
- Do not decide the generic F4 terminal-replay rule. It remains open as R43 §1a item 1 states.

### R44-B — §7.0 aggregate writer inventory (R43-R02, LOW)

The aggregate row currently groups F1R and F3R with initial-profile writers under IB-01 to IB-10, before separate rows correctly mark them excluded.

Clarify the aggregate row by removing F1R/F3R from the undifferentiated active-writer inventory or explicitly marking them excluded/future-option only. Preserve the dedicated F1R/F3R excluded rows and their existing blocker references.

## 3. Restrictions

- Documentation only. No source code, SQL parsing/linting/execution, database connection/activity, tests, Lab/host/runtime activity, guarded data, external retrieval, deployment or Production action.
- Do not change any function signature, algorithm, grant, lock, transaction boundary, schema object, index, trigger, state edge or accepted decision.
- Do not decide whether the generic F4 terminal-replay rule belongs in the initial profile. Do not design any override, recovery, lease, takeover or replacement mechanism.
- Do not alter DL-044, P-19/P-26/P-29, or the deferred/proposal statuses of P-33/P-35/P-36/P-37.
- Preserve the full R43 and earlier R37–R42 historical records. Do not overwrite any historical draft or review.
- Keep the R44 draft PROPOSED — NOT APPROVED; NOT EXECUTED.

## 4. Deliverables and acceptance

Exactly two new deliverable files relative to the actual Claude execution-start HEAD:

1. `reviews/V3-RESEARCH-ARCH-001-R44-POSTGRES-DDL-F4-P36-CLARIFICATION-DRAFT.md`
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R44-REPORT.md`

Acceptance:
- §9.2 makes the ordinary F4 grant and deferred replacement-only P-36 closure unambiguous.
- §7.0 no longer groups excluded F1R/F3R as undifferentiated initial-profile writers.
- No generic F4 terminal-replay decision is inferred.
- No schema, grant, algorithm, policy, source, test or runtime change is made.
- R43 and R37–R42 remain unchanged.
- GitHub compare from the actual execution-start HEAD shows exactly the two deliverables above and no other paths.

The report must state the actual execution-start SHA, commit SHA, exact changed paths, concise diff summary, checks actually run, restrictions observed and remaining limitations. ChatGPT will independently review the complete result.
