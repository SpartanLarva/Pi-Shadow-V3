# V3-RESEARCH-ARCH-001-R47 — define ordinary F4 rejection taxonomy and reason allow-list

**Task status:** OPEN  
**Date:** 2026-12-26  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R47-f4-rejection-reason-policy`  
**Task setup base:** `6381ff17755b80a1117d89eb2635974b6de18631`  
**Claude execution-start HEAD:** read the current task-branch HEAD immediately before beginning work and report that exact SHA.  
**Governing decisions:** DL-044, DL-045, DL-046  
**R46 independent review:** `reviews/V3-RESEARCH-ARCH-001-R46-INDEPENDENT-REVIEW.md`  
**Current design:** `reviews/V3-RESEARCH-ARCH-001-R46-POSTGRES-DDL-F4-TERMINAL-REPEAT-BOUNDARY-DRAFT.md`

## 1. Objective

Produce a bounded, evidence-backed successor design that defines the exact ordinary initial-profile F4 rejection taxonomy and the bounded allow-list of reason codes accepted for ordinary F4 transitions, as required by Owner decision DL-046.

This is a contract/design task, not implementation. Do not treat the Owner's acceptance of the two requirements as approval of any particular result token, reason vocabulary, schema change or algorithm.

## 2. Required source tracing

Inspect the current repository state and trace the relevant producers, callers and consumers before proposing values. At minimum:

1. Read DL-044, DL-045 and DL-046, R46 §7.9 and its surrounding F4 grant/transaction context (§§7.0, 7.4, 8, 9.2, 11 and 12), plus the governing R16/R18/R20 contracts where relevant.
2. Inspect the complete `rss.op_result` contract, `rss.reason_code` domain, attempt transition/history constraints, F4 check order, and all current references to F4 result codes and reason codes.
3. Search actual repository source and documentation for F4 callers, wrappers, producers of transition reasons, and consumers that branch on or display F4 results/reasons. Distinguish implemented call sites from proposed/design-only references. If no implementation call sites exist, state that explicitly; do not manufacture callers.
4. Trace the F5 internal `CONFLICT_HOLD_OPENED` attempt-abort write separately from a caller-supplied `p_reason` to F4. Decide whether it belongs in the F4 public allow-list; explain the evidence and keep internal writer semantics distinct.
5. Keep P-36 `REPLACEMENT_TARGET_LOST` and the replacement-target-loss closure excluded from ordinary initial-profile F4. Do not activate or repurpose that reason.
6. Reconcile DL-045 exactly: exact terminal state + exact recorded reason is a successful idempotent replay after normal fence/authority checks; same terminal state with a different reason is rejected without mutation; a different terminal target is rejected as illegal. Do not replace or weaken that semantic decision. Identify which result tokens, if any, are required to express these outcomes, without inventing a token where the accepted decision intentionally left the exact API name open.

## 3. Required proposal

Provide:

- A complete, mutually distinguishable rejection taxonomy for ordinary F4, with each proposed result's triggering condition, check-order position, mutation/no-mutation behavior, retry/inspection implication, and whether it is already present in the R46 contract or is a proposed clarification.
- A bounded reason allow-list for caller-supplied ordinary F4 transitions, with each value mapped to the transition/use case and its producer/caller evidence. State which reasons are required, which are excluded, and why.
- An explicit distinction between caller-supplied ordinary F4 reasons for CREATED/RUNNING → FAILED/ABORTED transitions; F5's internal `CONFLICT_HOLD_OPENED` transition write; F3/F3R's internal success transition; and deferred P-36 `REPLACEMENT_TARGET_LOST`.
- A check-order and result-consistency table that demonstrates no ambiguous overlap between stale-fence, illegal-edge, reason-validation, terminal-repeat, and other precondition failures.
- A list of any unresolved semantic/API choices that still require the Owner. Do not silently decide them.

## 4. Restrictions

- Preserve DL-044, DL-045 and DL-046. DL-046 requires both policy elements but does not approve their exact vocabulary.
- Do not change ordinary F4 state edges, fence/authority checks, grants, transaction boundaries, schema, functions, indexes, triggers or other accepted decisions.
- Do not broaden F4 into P-36 replacement closure; `REPLACEMENT_TARGET_LOST` remains deferred/inactive and unavailable in the initial profile.
- Do not assume the F5 internal `CONFLICT_HOLD_OPENED` write is a caller-supplied F4 invocation.
- Do not invent actual source callers or claim implementation evidence where only a design reference exists.
- Design/documentation only. No SQL parsing/linting/execution, database connection/activity, source-code implementation, tests, Lab/host/runtime activity, guarded-data access, external retrieval, deployment or Production action.
- Do not alter R37–R46 historical drafts/reviews. Produce a complete append-only R47 successor.

## 5. Deliverables and acceptance

Exactly two new deliverable files relative to the actual Claude execution-start HEAD:

1. `reviews/V3-RESEARCH-ARCH-001-R47-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-DRAFT.md`
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-REPORT.md`

Acceptance:

- The proposal is grounded in the actual repository and clearly separates implemented evidence from design-only contracts.
- Every proposed rejection result has one unambiguous meaning and an explicit no-write/write consequence.
- Every allowed ordinary F4 reason is evidence-mapped to a concrete ordinary F4 use case; unsupported values are not invented.
- F5 internal `CONFLICT_HOLD_OPENED` and P-36 `REPLACEMENT_TARGET_LOST` are correctly separated from ordinary caller-supplied F4 reasons.
- DL-045 semantics are preserved without prescribing an unapproved exact API token.
- DL-044 restrictions and all current grants, ordinary state edges, authority/fence rules and transaction boundaries remain unchanged.
- Any unresolved Owner-reserved matter is listed precisely, with alternatives and consequences; no intent is inferred.
- R46 and all earlier historical drafts/reviews remain unchanged.
- GitHub compare from the actual execution-start HEAD shows exactly the two deliverables above and no other paths.

The report must state the actual execution-start SHA, commit SHA, exact changed paths, concise diff summary, source-tracing evidence, checks actually run, restrictions observed and remaining limitations. ChatGPT will independently review the complete result before any implementation task is considered.