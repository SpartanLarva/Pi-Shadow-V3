# V3-RESEARCH-ARCH-001-R45 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R45 (clarify §7.9 F4 / P-36 initial-profile boundary)
**Execution status:** COMPLETE
**Date:** 2026-12-25

R44-R01 is addressed, and only that. The R45 draft is PROPOSED — NOT APPROVED; NOT EXECUTED. No function signature, ordinary transition, grant, algorithm, lock, transaction, schema, state edge or decision was changed, and no replacement rule or terminal-replay behavior was chosen.

## Interpretation notes

- Execution-start HEAD: `13d98f5b30b77fa6352935543fa75d02e984811c` on branch `task/V3-RESEARCH-ARCH-001-R45-f4-p36-contract-boundary`, read immediately before work began. Task setup base `982e59a273eb496d0ae1d9820c8f5c77ca83a7b6` is not the execution-start base.
- Base design: R44 draft at commit `31c90dd5e260b0218fc1e9706539537fee19e2b9` (independent review: PASS WITH LIMITATIONS). R37 to R44 drafts, reviews and reports were not edited.
- **Classification of the other check-order steps.** Only step (3) is labelled as a P-36 proposal element, because §11 lists the F4 terminal-replay rule as one of P-36's three proposals. Steps (1), (2), (4) and (5) are carried forward unchanged and explicitly **not** reclassified, so that nothing is inferred about their status.
- **Heading numbering.** R45 adds a new §0, so the R44 change map moved to §0g, as R43's moved to §0f in R44. §0a to §0f keep their positions.

## Changes made (R45 draft)

- **§7.9 F4 bullet (R45-A).**
  - The ordinary transitions, the fence and edge checks, and the closing-edge sentence are unchanged.
  - Check-order step (3) is labelled "NOT DECIDED for the initial profile; P-36 proposal element; historical/proposal text only, not an adopted F4 rule". The heading of the check order now says step (3) is a P-36 element.
  - The sentence calling `REPLACEMENT_TARGET_LOST` an allow-listed reason used to close a replacement attempt is removed from the contract flow and quoted in a new R45 boundary note as earlier wording.
  - The boundary note has three parts: (a) ordinary F4 unchanged; (b) step (3) NOT DECIDED, with no alternative replay rule or rejection behavior chosen; (c) the reason and the replacement closure are deferred/inactive with P-36, unavailable in the initial profile, not available for ordinary attempts, and no reason allow-list is defined or decided.
- **§1a item 1:** "The text is unchanged" is updated to say §7.9 now labels the step.
- **§14g:** one cross-reference line added at its top saying the "current and consistent" classification was not correct. The rest of §14g is preserved.
- **New §14h:** the R45 static review, including the precise residual distinction.
- **Housekeeping:** header and read-first, new §0 (R45 change map), R44 map relabelled §0g, §14 heading references §14h.

## Preserved unchanged

- F4's ordinary transitions and the `GRANT EXECUTE` statements: the set of `GRANT EXECUTE` lines is identical to R44, line by line (checked).
- §7.8b, §7.5R, §7.8, §7.8a, §8, §8.1, §9.2, §11 and §12.A: not edited. They were read and found consistent with the new §7.9 wording.
- DL-044, P-19, P-26, P-29, and the deferred/proposal statuses of P-33, P-35, P-36 and P-37.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R45-POSTGRES-DDL-F4-P36-CONTRACT-BOUNDARY-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R45-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report.

## Diff summary against R44

Of 1998 R44 lines, 10 differ or are replaced and 42 are added (2030 lines in R45). The differing lines are the header block, the read-first sentence, the R44 map heading, the §1a item 1 sentence, the §7.9 F4 bullet and the §14 heading. The added lines are the R45 change map, the §7.9 boundary note, the §14g cross-reference and §14h. (Counts of differing lines, not a semantic claim.)

## Checks performed (actually run)

| Check | Result |
|---|---|
| Read of the task, the R44 independent review, the R44 §7.9 F4 bullet, the P-36 rows, §8, §8.1, §9.2 and §14g | PERFORMED |
| Full line diff R44 → R45, every differing line inspected | PERFORMED |
| Comparison of every `GRANT EXECUTE` line between R44 and R45 | PERFORMED: identical |
| Consistency search for terminal replay, `ALREADY_TRANSITIONED`, `REPLACEMENT_TARGET_LOST`, `transition_artifact_attempt`, "allow-listed" and closure; classification recorded in §14h | PERFORMED |
| Heading order check (§0, §0g, §0f, §0a to §0e; §14 to §14h) | PERFORMED |
| Privacy scan of the R45 draft | PERFORMED: clean |
| Privacy scan of this report, staged diff review, exactly two added paths, pre-commit hook | NOT YET RUN when this report was written; results are given in the Owner message |
| SQL parsing, linting or execution, database, Lab, host, runtime, tests, guarded data, external retrieval, deployment, Production | NOT RUN |

`uuid_send` behavior remains NOT VERIFIED.

## Restrictions observed

Documentation only. No Owner intent was inferred. No terminal-replay rule, rejection behavior, reason allow-list, recovery, override, lease, takeover or replacement behavior was chosen or designed. `REPLACEMENT_TARGET_LOST` was not made available for ordinary attempts.

## Remaining limitations

- What an F4 call does when the latest state already equals the requested state, any F4 rejection behavior, and any ordinary reason allow-list remain **NOT DECIDED**.
- The draft's wording leaves F4 without a stated behavior for that repeat-call case in the initial profile. That is the honest state of the decision, not a defect fixed here; an implementation task would need it decided first.
- The closing-edge sentence (a hold never strands an attempt) is carried forward unchanged and not reclassified.
- §14c and §14d, and the R43 map text in §0f, still contain the historical wording noted in R44. They stay append-only.
- No SQL was parsed or run; every enforcement path remains CONTRACT ONLY — NOT IMPLEMENTED.

## Recommended next step

ChatGPT independent review of the R45 draft. An Owner decision on the F4 repeat-call behavior is needed before any F4 implementation task; none is made here. No implementation, SQL or database work is authorized.
