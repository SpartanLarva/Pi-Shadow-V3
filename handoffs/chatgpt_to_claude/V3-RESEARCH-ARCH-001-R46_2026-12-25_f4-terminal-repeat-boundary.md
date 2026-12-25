# V3-RESEARCH-ARCH-001-R46 — clarify F4 terminal-repeat boundary

**Task status:** OPEN  
**Date:** 2026-12-25  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R46-f4-terminal-repeat-boundary`  
**Task setup base:** `07bb90534f4cdcecdeb8480758b87ec05f58534e`  
**Claude execution-start HEAD:** read the current branch HEAD immediately before beginning work and report that exact SHA.  
**Governing decision:** DL-044  
**R45 independent review:** `reviews/V3-RESEARCH-ARCH-001-R45-INDEPENDENT-REVIEW.md`  
**R45 draft:** `reviews/V3-RESEARCH-ARCH-001-R45-POSTGRES-DDL-F4-P36-CONTRACT-BOUNDARY-DRAFT.md`

## 1. Objective

Resolve only R45-R01 from the independent review. Produce a complete append-only R46 successor draft and Channel B report. The issue is that R45 marks F4 check-order step (3) as NOT DECIDED, but step (4) still returns `REJECTED_ILLEGAL_EDGE` for disallowed edges and says terminal states have no outgoing edges. Read literally, if step (3) is not adopted, an exact repeat call can fall through to step (4) and receive a rejection, contradicting R45's statement that this case has no selected result.

## 2. Required clarification

Clarify the F4 contract so it does not imply a result for the unresolved terminal-repeat case.

Required outcome:
1. Preserve the ordinary initial-profile F4 transitions, grant, fence checks, and invalid-edge behavior for cases outside the unresolved terminal-repeat case.
2. Keep the P-36 terminal-replay proposal (step (3)) **NOT DECIDED for the initial profile**. Do not adopt `ALREADY_TRANSITIONED`.
3. Clarify that step (4)'s `REJECTED_ILLEGAL_EDGE` result does not decide the outcome when the attempt's latest state is already terminal and equals the requested `p_to_state`, while step (3) remains unresolved.
4. Do not select `REJECTED_ILLEGAL_EDGE`, `ALREADY_TRANSITIONED`, another result, or a fallback for that terminal-repeat case. Do not infer Owner intent.
5. Preserve the fact that the P-36 replay proposal's historical match predicate also compares the recorded reason with `p_reason`; do not turn this into a new reason-mismatch policy.
6. State that an Owner decision is required before F4 implementation can define the terminal-repeat behavior.
7. Correct the R45 consistency-review claim in a new §14i, while preserving §14h as the R45 historical review record. Keep the R45 draft and all earlier historical drafts/reviews unchanged.

## 3. Restrictions

- Documentation only. No source code, SQL parsing/linting/execution, database connection/activity, tests, Lab/host/runtime activity, guarded data, external retrieval, deployment or Production action.
- Do not change any function signature, grant, algorithm, ordinary transition, lock, transaction boundary, schema object, index, trigger, state edge or accepted decision.
- Do not decide the terminal-repeat behavior or any general F4 rejection policy.
- Do not define an ordinary F4 reason allow-list.
- Do not reclassify the ordinary non-terminal invalid-edge behavior beyond the precise boundary needed to keep the terminal-repeat case undecided.
- Preserve DL-044 and all Owner-reserved matters.
- Keep the R46 draft **PROPOSED — NOT APPROVED; NOT EXECUTED**.

## 4. Deliverables and acceptance

Exactly two new deliverable files relative to the actual Claude execution-start HEAD:

1. `reviews/V3-RESEARCH-ARCH-001-R46-POSTGRES-DDL-F4-TERMINAL-REPEAT-BOUNDARY-DRAFT.md`
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R46-REPORT.md`

Acceptance:
- §7.9 makes it impossible to read step (4) as having selected a result for the unresolved terminal-repeat case.
- Ordinary non-terminal edge validation and all ordinary F4 transitions/grants remain unchanged.
- Step (3) remains NOT DECIDED; no result for the terminal-repeat case is selected.
- No function signature, algorithm, grant, schema, lock, transaction, state edge or Owner decision changes.
- P-36 target-loss closure remains deferred/inactive and unavailable in the initial profile.
- §14i records the R46 static review and accurately lists all current F4 references; §14h is preserved as the R45 historical record.
- R45 and R37–R44 source documents/reviews remain unchanged.
- GitHub compare from the actual execution-start HEAD shows exactly the two deliverables above and no other paths.

The report must state the actual execution-start SHA, commit SHA, exact changed paths, concise diff summary, checks actually run, restrictions observed and remaining limitations. ChatGPT will independently review the complete result.
