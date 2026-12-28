# R55-C2-R1 independent review — correction addendum

**Date:** 2026-12-28
**Supersedes:** the provisional verdict in R55-C2-R1-INDEPENDENT-REVIEW.md, commit 7d9590ef7a2d73e4bfb363a9ffaef2b84b690b8a.
**Corrected verdict:** **PASS WITH LIMITATIONS.**

## Correction to finding R55-C2-R1-01

The earlier review incorrectly treated the unqualified phrase “every already-started writer transaction” as a scope expansion beyond DL-059.

The primary decision text in DECISION_LOG.md is explicit:
- stop admission of new **application-writer operations**;
- wait for **every already-started writer transaction** to complete (commit or rollback);
- only then open the barrier;
- keep **application writers** stopped until RECONCILIATION_CLOSED, then re-enable them.

These are deliberately different scopes in the accepted decision: the admission/re-enable controls name application writers, while the drain clause says every already-started writer transaction. The R55-C2-R1 proposed §6.1 and §8.1 preserve that unqualified drain clause. The §6.1 “All writers (procedural)” heading is consistent with the decision's broad drain requirement. The explanatory §5 also records the exact application-writer admission and re-enable steps.

Therefore:
- R55-C2-R1-01 is **WITHDRAWN** as an invalid finding.
- No correction narrowing the drain to application-writer transactions is required or authorized by this review.
- The separate task R55-C2-R1-C1, which was issued based on that invalid finding, is unnecessary and must be marked **SUPERSEDED BEFORE EXECUTION**. Do not execute it.
- The earlier review's R55-C2-R1-01 claim that the text could include F9 restore-side work was an unsupported interpretation and is withdrawn.

## Remaining review results

The prior review's findings that R55-C2-01 and R55-C2-02 are resolved remain valid:
- both proposed replacement passages explicitly retain the original non-F4 under-slot-lock statement;
- the relationship to §7.4 common-prologue P0 remains OPEN; no non-F4 check ordering is selected;
- F4 uses the DL-059 start-of-call D-1 gate, no second check under the slot lock, and R1 precedence including unknown attempt ID;
- traceability row 8 cites DL-059 scope, baseline §7.9a and R55 §4.4; row 9 traces the retained non-F4 wording;
- the procedural sequence is retained with the distinct application-writer admission/re-enable and all-started-writer-transaction drain wording;
- mechanism, drain proof, observability, timeout/failure handling and enforcement remain NOT SELECTED / NOT VERIFIED;
- line 2080 correctly cites §7.13 step 1.

Repository topology, pinned baseline and original R55-C2 preservation checks from the prior review remain valid. The baseline blob is unchanged at 1f02e3888dd561fd379340296e2847f59d50dd1d; the original R55-C2 proposal remains b5406767971d1904bb250fbddfa40e4aaa238166. The R55-C2-R1 task delta remains exactly two new files.

## Limitations

1. The committed Channel B report does not record its own exact privacy-check result; the Owner's message reports no matches / exit 1 for both files.
2. Claude reports that the pre-commit hook emitted no observable result; no hook pass is claimed.
3. No SQL, tests, PostgreSQL, Lab, runtime or sudo activity was performed or authorized.

## Final disposition

**R55-C2-R1: PASS WITH LIMITATIONS.** The document is suitable for Owner consideration as a proposed successor clarification, but it is not itself an approved replacement. Owner acceptance remains required. No SQL, database, Lab, runtime, rollout, deployment or Production authorization is implied.
