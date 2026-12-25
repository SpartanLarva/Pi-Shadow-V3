# V3-RESEARCH-ARCH-001-R46 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R46
**Execution status:** COMPLETE
**Date:** 2026-12-25

## Interpretation notes

- The task is a documentation-only clarification driven by finding R45-R01 (MEDIUM). The reading taken: step (4) of the §7.9 F4 check order must not be readable as having selected a result for the terminal-repeat case, while step (3) stays NOT DECIDED. No result was selected for that case.
- Execution-start HEAD: `f72dabfbab35b9654be33a8aaace8ee6e002478c`. The task setup base `07bb90534f4cdcecdeb8480758b87ec05f58534e` is a different commit and is not the start HEAD.
- The terminal-repeat case is defined in the draft as: an F4 call that passes the step (2) fence check while the attempt's latest state is already terminal and equals the requested `p_to_state`.

## Changes made

New draft `reviews/V3-RESEARCH-ARCH-001-R46-POSTGRES-DDL-F4-TERMINAL-REPEAT-BOUNDARY-DRAFT.md`, a complete append-only copy of the R45 draft (2030 lines) with these changes only (R46 draft: 2064 lines):

1. Header and read-first sentence updated to R46. The R45 change map is relabelled §0h; the R44 map (§0g) and R43 map (§0f) keep their positions.
2. New §0 (R46 change map): items R46-A and R46-B, a "Checked and unchanged" paragraph and a "Not decided" paragraph.
3. §7.9 F4 bullet: step (4) is kept and carries a scoping annotation: its ordinary invalid-edge validation applies to every case outside the terminal-repeat case and does not settle that case. Two boundary notes are added after the R45 notes (a) to (c):
   - (d) defines the terminal-repeat case; states that neither `ALREADY_TRANSITIONED`, nor `REJECTED_ILLEGAL_EDGE`, nor another result or fallback is selected; keeps step (4) unchanged for a terminal attempt with a different `p_to_state` and for non-terminal edges; preserves the fact that the historical P-36 match predicate also compares the recorded reason with `p_reason`, without creating a reason-mismatch policy.
   - (e) states that an Owner decision is required before an F4 implementation can define the terminal-repeat behavior, and records no recommendation and no inferred Owner intent.
4. §1a item 1: one sentence extended to cross-reference the step (4) scoping.
5. §14 heading lists the R46 items in §14i. §14h gets one cross-reference line at its top; the rest of §14h is the preserved R45 record.
6. New §14i (R46 static review): corrects the R45 consistency claim, lists and classifies every current F4 reference, and records the residual open question.

Not changed: any function signature, grant, algorithm, ordinary transition, lock, transaction boundary, schema object, index, trigger, state edge, policy or accepted decision. DL-044 and all Owner-reserved matters are untouched. P-36 target-loss closure stays DEFERRED / inactive. R37 to R45 files are untouched.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R46-POSTGRES-DDL-F4-TERMINAL-REPEAT-BOUNDARY-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R46-REPORT.md
```

## Commit SHA

A report cannot contain the SHA of the commit that contains it. Both files are in one commit; its SHA is given in the Owner message that accompanies this report.

## Tests and their actual results

Paper checks only. SQL, database, Lab, tests and Production were NOT RUN.

| Check | Result |
|---|---|
| Line diff R45 → R46 | PASS: 2030 → 2064 lines; the diff shows the changes listed above and no others |
| `GRANT` / `REVOKE` statements compared with R45 | PASS: identical (6 `GRANT` statements) |
| Consistency search for `REJECTED_ILLEGAL_EDGE`, `ALREADY_TRANSITIONED`, "terminal states have none", `transition_artifact_attempt` and every `F4` mention | PASS: every reference classified in §14i; none in current initial-profile text selects a result for the terminal-repeat case. A first draft of the §14i classification mislabelled two mentions inside excluded replacement-path text; it was corrected before commit |
| Heading order | PASS: §0, §0h, §0g, §0f, §0a to §0e; §14, §14b to §14i |
| Privacy scan of the R46 draft | PASS: no forbidden literal |
| Privacy scan of this report, staged diff, "exactly two paths" check, pre-commit hook | NOT YET RUN when this report was written |

## Evidence

- Start HEAD and remote task ref at task discovery: `f72dabfbab35b9654be33a8aaace8ee6e002478c`.
- R45 commit corrected: `de496e935cdc9b17e3f3d6109694cd4b8cd6d46d`.
- `main` `44d82124b77f7e29da50e5b936c2f664dfe47c6e` and `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` at task start; re-check after the push is reported in the Owner message.

## Discovered defects

- R45-R01 (step (4) implied a rejection for the terminal-repeat case) is addressed by this draft. The R45 §14h claim that all F4 references were consistent was not correct; corrected in §14i, with §14h preserved.

## Outstanding risks

- The terminal-repeat behavior, the role of the recorded reason, any general F4 rejection policy and any ordinary F4 reason allow-list are NOT DECIDED. An Owner decision is required before F4 implementation.
- All SQL in the draft is NOT RUN; the draft stays PROPOSED — NOT APPROVED; NOT EXECUTED.

## Recommended next step

Independent review of the R46 draft against R45-R01. Separately, an Owner decision on the terminal-repeat behavior, before any F4 implementation task.
