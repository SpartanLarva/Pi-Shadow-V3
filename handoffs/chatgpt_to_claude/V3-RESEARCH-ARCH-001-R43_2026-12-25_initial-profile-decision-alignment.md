# V3-RESEARCH-ARCH-001-R43 — align the PostgreSQL Research State Store design with DL-044

**Task status:** OPEN  
**Date:** 2026-12-25  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R43-initial-profile-decision-alignment`  
**Task setup base:** `a1ea10f0f2d2576be9ca2e0ee25aa00f381e29a9`  
**Claude execution-start HEAD:** read the current branch HEAD immediately before beginning implementation and report that exact SHA; the setup commits are not the execution-start base.  
**Owner decision:** [DL-044](../../DECISION_LOG.md)  
**Base design:** [R42 corrected PostgreSQL DDL design](../../reviews/V3-RESEARCH-ARCH-001-R42-POSTGRES-DDL-SUMMARY-ORDER-CORRECTED-DRAFT.md)  
**Independent review:** [R42 review](../../reviews/V3-RESEARCH-ARCH-001-R42-INDEPENDENT-REVIEW.md)

## 1. Objective

Prepare an append-only R43 successor to the R42 PostgreSQL Research State Store design draft. Reconcile every current normative/provisional/open-status reference with the Owner-approved initial-profile policy in DL-044. This is a documentation/design-alignment task only.

## 2. Binding Owner decisions to reflect

DL-044 is authoritative for this task:

1. **P-26 — replacement/supersession:** finalized-artifact replacement is not part of the initial implementation. F1R/F3R replacement capability is unavailable and receives no grant in the initial profile. Preserve ordinary R20 §4.1 reuse of an already-finalized matching artifact unchanged.
2. **P-29 — different digest:** for the same `artifact_key`, a different `content_digest` remains a fail-closed conflict; preserve the existing conflict-hold path and both candidate/prior evidence. No different-digest recovery replacement in the initial profile.
3. **P-19 — stalled attempt:** no automatic lease expiry, takeover or reassignment in the initial profile. If a holder disappears, preserve the current fail-closed state. DL-044 does not define an override/recovery procedure.
4. Replacement-only **P-33** authorization and **P-36** target-loss closure remain inactive/deferred with the replacement path. **P-37** remains a proposal and must not be promoted to a general rule.
5. This is an initial-profile decision, not a permanent prohibition. Any future replacement/takeover extension requires concrete need, evidence, independent review and a separate Owner decision.

## 3. Required work

- Read the complete R42 corrected design and R42 independent review, plus DL-032–DL-044 where relevant.
- Create a new complete R43 successor draft; do not edit or overwrite R42 or any earlier historical draft/review.
- Add a clear R43 change map identifying the DL-044-driven status and scope corrections.
- Reconcile all current references to P-19, P-26, P-29, P-33, P-36 and P-37 so the initial implementation boundary is unambiguous. This includes the provisional-choice table, open/Owner-reserved list, implementation blockers, function catalogue/grants, transaction descriptions, reachability statements, and any summary or claim that implies replacement or takeover is available in the initial profile.
- Explicitly distinguish:
  - ordinary finalized matching-artifact reuse under R20 §4.1 (preserved);
  - same-key/different-digest conflict and conflict hold (preserved);
  - replacement/supersession and automatic takeover (excluded from the initial profile);
  - any replacement design retained only as historical/future-option material, which must not be presented as an initial implementation path.
- Keep the existing fail-closed conflict mechanics and evidence lineage intact. Do not weaken append-only history, identity/digest checks, fencing, R20 physical rules, or accepted decisions.
- Add a Channel B report describing changed sections, preserved behavior, unresolved matters, exact diff scope, and checks performed.

## 4. Restrictions

- Documentation/design only. No source-code changes, SQL parsing/linting/execution, database connection/activity, Lab/host/runtime activity, tests, market/guarded data, external retrieval, deployment or Production action.
- Do not select or design a new recovery/override procedure for a stalled attempt.
- Do not invent a manual takeover, lease, retry, replacement, authorization or cleanup mechanism.
- Do not remove or rewrite historical R40–R42 findings/change maps; classify them as historical where needed.
- Do not change DL-044 or any other decision. Do not modify `main` or `development/v3-build`.
- Do not expand into a new schema/architecture proposal. The task is to align the existing design with the accepted initial-profile boundary, not to make it implementation-ready.

## 5. Deliverables and acceptance

Exactly two new deliverable files relative to the execution-start HEAD:

1. `reviews/V3-RESEARCH-ARCH-001-R43-POSTGRES-DDL-INITIAL-PROFILE-DRAFT.md`
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R43-REPORT.md`

The R43 draft must remain **PROPOSED — NOT APPROVED; NOT EXECUTED**. It must not imply that DL-044 authorizes implementation.

Acceptance requires:
- no current text contradicts DL-044;
- ordinary R20 §4.1 reuse and the P-29 conflict-hold path are explicitly preserved;
- replacement and automatic takeover are clearly excluded from the initial profile;
- P-33/P-36 remain deferred and P-37 remains a proposal;
- no unapproved recovery/override behavior is invented;
- historical evidence and prior drafts/reviews remain unchanged;
- the GitHub compare from the actual execution-start HEAD shows exactly the two deliverables above and no other paths.

Claude reports changed paths, commit SHA, execution-start SHA, diff summary, checks actually run, restrictions observed and remaining risks. ChatGPT will independently review the complete R43 result before any further design/implementation step.
