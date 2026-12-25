# V3-RESEARCH-ARCH-001-R42 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R42
**Execution status:** COMPLETE
**Date:** 2026-12-25

All acceptance criteria that can be met by a documentation-only change are met. Every SQL, database, Lab, runtime and Production check is NOT RUN, as the task requires. There are no deviations.

## Base

- Execution-start HEAD: `00a6334caa6f358ee9fd84e372ed8290a3deac04` (branch `task/V3-RESEARCH-ARCH-001-R42-summary-order-consistency`).
- Governing R41 commit (an ancestor of the start HEAD, checked): `8a2dfd352202452d8a8dd9b068372a8f3e5b6c42`.
- The R41 independent review commit `cdca42cdd746615bd5ab112c61c6fb0ef96dacad` is named in the task; its text was not needed beyond the task description.

## Changes made

Added a complete R41-based corrected draft. Changed sections:

- **Header, new §0 (R42 change map).** Title, task, start HEAD, "Corrects", "Driven by" and the "Read this first" sentence now refer to R42 and R41. The map has exactly the two summary corrections and the consistency-search result. Status stays PROPOSED — NOT APPROVED; NOT EXECUTED. The `uuid_send` NOT VERIFIED disclosure and the NOT RUN statements are kept.
- **Change-map headings renamed to keep them unique:** R41 map is now §0b, R40 §0c, R39 §0d, R38 §0e. The text under them is unchanged.
- **R42-A, §7.0 F5 bullet.** Only the F1R call-site reference changed, from step 3 to step 6b. Exact updated sentence: `Called inline by F1 (step 7), F1R (step 6b), F2 (step 8) and F3 (step 3); callable directly by rss_writer.`
- **R42-B, §8 transaction table, row "Reserve replacement".** Exact updated row:

  `| Reserve replacement | F1R | **T1R**, short, in this order: slot lock and canonical-byte comparison (step 3; a mismatch is only recorded) → requester validation (step 6) → conditional F5 IDENTITY_CONFLICT hold (step 6b; only for a recorded byte mismatch and only after the requester passed) → ROR build and idempotency lookup (step 7) → allow-list / target / current-attempt checks (steps 8–10) → attach to the active replacement attempt or reserve a new one (replacement attempt + CREATED + fence + idempotency row, step 11). Commit before any file I/O. |`

  (In the draft, `IDENTITY_CONFLICT` is in code formatting.)
- **§14 heading** now lists the R42 items in §14e; new **§14e** records the review. No other line differs from R41 (a full line diff against the R41 draft was reviewed).

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R42-POSTGRES-DDL-SUMMARY-ORDER-CORRECTED-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R42-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report.

## Consistency search (every F1R step reference and F1R-order description in the R42 draft)

Method: `grep` of the complete R42 draft for lines naming F1R together with a step, a step range, §7.5R, "order", or T1R; each hit was read in context.

| Location | What it says | Classification |
|---|---|---|
| §0 R42 map; §0b R41 map rows (R40-R01, R40-R02, P-37 mention) | R41 order and corrections | current, correct |
| §0c R40 map row R40-R01 (R39 map, R38 map rows) | R40-era descriptions, including R40 step numbers | historical, not rewritten |
| §6.2 / §7.0 / §9 pointers to §7.5R; F1R grant rows | "no grant until P-26 is decided" | current, correct |
| §7.5R steps 3, 5, 6, 6b, 7, 9, 11; lock-order paragraph; §7.5R.1 field trace | the normative algorithm | current, correct, byte-identical to R41 |
| §7.5R.2 matrix and the "ordering consequence" paragraph | steps 6 and 7 | current, correct |
| §7.8a state table and replay rows (S1 at step 11; step 9 target check; replay at step 7; invalid requester at step 6) | R41 order | current, correct |
| §7.0 F5 bullet | F1R step 6b | current, **corrected by R42-A** |
| §8 transaction row "Reserve replacement" | R41 order | current, **corrected by R42-B** |
| §8 sentence "T1R (F1R), T2 (F4), …" | names the transaction only | current, correct |
| §8.1 row "Replacement key replayed by a nonexistent, terminal or SPEC-mismatched requester" | F1R step 6 | current, correct |
| §11 P-37 | requester validation precedes the idempotency lookup | current, correct |
| §14 R38 carried-forward items ("Lock order re-read": slot → requester read → target) | order-neutral and consistent | current, correct |
| §14b (R39 record) | no F1R step numbers that conflict | historical, not rewritten |
| §14c (R40 review, "Ordering trace" and related) | R40 order, already marked "Historical R40 record… §14d governs" | historical, not rewritten |
| §14d (R41 review) | R41 order | current, correct |
| §14e (new) | records this search | current, correct |

No current (non-historical) text still describes the pre-R41 order.

## Checks and their actual results

| Check | Result |
|---|---|
| Full line diff of the R42 draft against the R41 draft | PERFORMED; only the header lines, the new §0, the four heading renames, the F5 sentence, the T1R row, the §14 heading and the new §14e differ |
| §7.5R section compared with R41 | PERFORMED; identical (empty diff) |
| Consistency search of F1R step references (table above) | PERFORMED |
| Privacy scan of the draft for internal-address, host, account, path and device-name patterns | PERFORMED; clean |
| Privacy scan of this report, staged diff review, restriction to exactly two added paths, pre-commit hook | NOT YET RUN when this report was written; results are given in the Owner message |
| SQL syntax check, `psql`, any PostgreSQL server, DDL or function execution, test cluster, migration, Lab, runtime, services, Production | NOT RUN (forbidden) |
| `uuid_send` behavior | NOT VERIFIED (unchanged from R41) |

## Confirmation of unchanged matters

- The R41 F1R algorithm (§7.5R), the schema, grants (F1R and F3R granted to no role), locks, transaction boundaries and all accepted decisions are unchanged.
- P-19, P-26, P-29, P-33 and P-36 remain OWNER DECISION REQUIRED / Owner-reserved; P-37 remains a PROPOSAL only. Nothing was decided and no mechanism, schema object, audit ledger or process was added.
- R16, R18, R20, R36, DL-032 to DL-042, R37 to R41 and their reports and reviews, `main` and `development/v3-build` were not modified.

## Discovered defects

None new. The two stale summaries named by the task were the only ones found by the search.

## Outstanding risks

- All R41 risks carry over: nothing has been parsed or run; `uuid_send` NOT VERIFIED; the replacement path remains blocked on Owner decisions P-26 and P-33; P-29, P-19 and P-36 are undecided; implementation blockers IB-01 to IB-17 remain.

## Recommended next step

ChatGPT independent review of R42, limited to §0, the §7.0 F5 bullet, the §8 T1R row, §14 heading and §14e, plus confirmation that the diff against R41 is limited to those places.
