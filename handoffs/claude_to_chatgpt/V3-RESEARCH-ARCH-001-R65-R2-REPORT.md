# V3-RESEARCH-ARCH-001-R65-R2 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R65-R2 (O-1 reference selector and DL-059 barrier consistency)
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-31

Deviation: `NEXT_ACTIONS.md` item 135 was NOT updated. The task allows that only if the LINK001 blocker is safely resolved within a bounded scope. It is not: the repository pre-commit hook rejects any commit that stages that file because of 14 pre-existing dead Markdown links (lines 65, 67, 78, 116, 129, 132, 134, 135, 137, 139, 141, 142, 150, 174; targets absent from this branch). The hook was not bypassed and no unrelated link was changed. Item 135 therefore still shows its earlier status and is stale; the intended text is in the R65-R1 report.

## Interpretation notes
- **Start HEAD.** Remote task-branch tip at start: `5a652c4f298319f71e54c538c8ef173973db53b2`, parent `be3d60537e38432edc05a97c5f21458efdb71bc2`, which is the head named in the task text (the task file is the added commit).
- **Same-key scope.** "Other persisted generation of the same key" is read as excluding the candidate; no row for the candidate exists when the predicate is evaluated (F2-6).
- **Additional textual difference.** §12.5 (F3) contained the same phrase "barrier opened between P0 and the F5 call". It was reclassified in the same way (faulted or drain-violating state), because leaving it would keep the contradiction the review found. No F3 behavior changed.

## Changes made
1. New full append-only successor `reviews/V3-RESEARCH-ARCH-001-R65-R2-F2-F3-SUCCESSOR-CONTRACT-3.md`, a copy of the R65-R1 successor with an R65-R2 change record (the R65-R1 record is kept as history).
2. O-1 (DL-074): §11.2 defines the conflict predicate once (set D = other generations of the key, any state, with a different digest; non-empty D means hold). The reference is the smallest id in D only. Worked example g1=A, g2=B, candidate A gives reference g2. The "flagged reading" note is removed. F2-13, F2-14 and the cases use the same set.
3. §11.1: the second digest test and the "if the digests are equal, continue" branch are removed; the no-conflict path is F2-14 only.
4. §13.2: states the DL-059 drain and DL-063 P0 as the normal guarantee; no compliant schedule opens the barrier while F2 is in flight. The rollback boundary and exact `REJECTED_RESTORE_BARRIER` result (result_code only, no SQLSTATE, no OTHERS) are kept as a defensive fail-safe. Test case F2-D-03 is now a fault-injection test outside the drain protocol; F2-D-03a and F2-D-02c adjusted; F2-D-02f added.
5. Unchanged: both signatures, result codes, SQLSTATE rows, O-2 BLOCKED (§7.2), O-3 to O-8 and the field mapping Owner-pending, F3 behavior and decision tree, F4/F6 text. The only F3-related textual change is the §12.5 wording correction described in Interpretation notes (behavior unchanged). DL-059, DL-063 and the decision log are not touched.
6. `CURRENT_STATE.md`: section 20EI appended. This report.

## Changed file paths
```
M CURRENT_STATE.md
A handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R65-R2-REPORT.md
A reviews/V3-RESEARCH-ARCH-001-R65-R2-F2-F3-SUCCESSOR-CONTRACT-3.md
```

## Commit SHA
One commit holds these three paths. A report cannot contain its own commit's SHA; the SHA, parent (`5a652c4f298319f71e54c538c8ef173973db53b2`), ahead/behind counts and the remote-ref checks before and after the push are given in the Owner message.

## Tests and their actual results
No SQL, DDL, test, database, Lab, runtime or data step was run (forbidden).

| Check | Result |
|---|---|
| Original R65 contract and R65-R1 successor unchanged | `git hash-object`: `daac59d49493b1210ddf1f744f31e59c2dde41f1` and `96efb2118a2abeaff5e1ef9dec5d24badc30c154`, equal to the recorded blobs. PASS |
| Successor vs R65-R1 text | `git diff --no-index`: 25 hunks, reviewed in full; the differences are the items under Changes made. PASS |
| Search of the successor for the old wording (flagged reading, equal-digest continue, "opens between", two-session schedule) | no leftover use as a supported schedule; remaining mentions are in the change record and F2-D-03 as prohibited readings. PASS |
| Privacy scan of the successor | no match for private paths, addresses or host names. PASS |
| Staged-diff privacy scan and pre-commit hook | run at commit; the result is given in the Owner message |
| Not run | SQL parsing, tests, PostgreSQL, Lab, runtime, link checker beyond the pre-commit hook. NOT RUN |

## Evidence
Authority read for this task: DL-074, DL-073, DL-059 and DL-063 in `DECISION_LOG.md`, and the R65-R1 independent review sections 4 to 8. The successor text was checked against them by reading, not by execution.

## Discovered defects
- `NEXT_ACTIONS.md` has 14 dead links that block any commit staging it (pre-existing, not touched).

## Outstanding risks
- NOT VERIFIED: PL/pgSQL sub-block rollback semantics in this schema, lock and deferred-trigger effects, uniqueness of a sentinel SQLSTATE; the independent review notes the documentation basis only.
- O-2 BLOCKED (no trusted adapter or per-kind format source in the repository). O-3 to O-8 and the field mapping are Owner-pending.
- The successor is not independently reviewed and is not implementation-ready.

## Recommended next step
Independent review of CONTRACT-3, then Owner decisions on O-3 to O-8 and the field mapping; a separate bounded task to repair the dead links so `NEXT_ACTIONS.md` item 135 can be synchronized.
