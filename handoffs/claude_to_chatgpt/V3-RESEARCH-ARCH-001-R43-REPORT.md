# V3-RESEARCH-ARCH-001-R43 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R43 (align the PostgreSQL Research State Store design with DL-044)
**Execution status:** COMPLETE
**Date:** 2026-12-25

The seven acceptance criteria are addressed by the R43 draft. The draft is PROPOSED — NOT APPROVED; NOT EXECUTED. DL-044 is treated as an initial-profile decision only; nothing here authorizes SQL/DDL, implementation, database/Lab/runtime access, deployment or Production action.

## Interpretation notes

- Execution-start HEAD: `f908f3cfde2220612b8ce92a8baa0e080694912b` on branch `task/V3-RESEARCH-ARCH-001-R43-initial-profile-decision-alignment` (read immediately before beginning work). The task setup base `a1ea10f0f2d2576be9ca2e0ee25aa00f381e29a9` is not the execution-start base.
- Base design: R42 draft at commit `d4c0ee26a5710213bab0d34a83ed2af28259c006`, independent review verdict PASS. R37 to R42 drafts, their reviews and reports were not edited.
- The R43 draft is a complete copy of R42 with the DL-044 alignment described below. R43 makes no schema change: the inert replacement columns, scope, foreign key and branches are kept and labelled inert, because deleting them would be a schema change the task does not authorize.

## Changed sections (R43 draft)

- **Header and read-first:** retitled, execution-start HEAD, driver DL-044, statement that DL-044 approves nothing beyond the initial-profile policy.
- **New §0 (R43 change map, R43-A to R43-G):** the old R42 map is renamed §0a and carried forward unchanged. A note classifies §0a to §0e and §14 to §14e as historical.
- **§1:** DL-044 row added to the governing-decisions table.
- **New §1a (initial-profile boundary):** one table separating what is preserved, excluded, deferred and a proposal, plus the consequences for the inert replacement text and the matters DL-044 leaves open.
- **§6.2 and §6.7:** notes that `replacement_*` columns and the `ARTIFACT_REPLACE_RESERVE` scope stay NULL / unused in the initial profile.
- **§7.0 and §7.4:** F1R and F3R rows now read "excluded from the initial profile (DL-044); unavailable; no grant"; the wording "not grantable until P-26 is decided" is gone.
- **§7.2 note:** the `FINALIZED → SUPERSEDED` edge and trigger text are inert (only F3R writes them).
- **§7.5 (F1):** step 10 states that ordinary R20 §4.1 reuse is preserved and that no replacement is reachable in the initial profile; step 11's replacement branch is marked inert; the closing "takeover not designed (P-19)" sentence now states the DL-044 position and that no override or recovery exists.
- **§7.5R, §7.8, §7.8a, §7.8b:** headings relabelled and a banner added: excluded from the initial profile; historical / future-option material only; ordinary reuse and the P-29 conflict hold are not part of the excluded material. The bodies of §7.5R, §7.8 and §7.8a are identical to R42 (checked line by line).
- **§7.6 step 8:** the conflict-branch note now says P-29 is decided for the initial profile (different digest stays a conflict, no recovery replacement, both pieces of evidence preserved).
- **§7.7 and §7.9 F8:** one clarifying parenthetical each (F3R unavailable, so the initial profile writes no SUPERSEDED transition).
- **§8, §8.1:** T1R, T4R, T2c rows and the replacement race rows are labelled excluded/deferred.
- **§9.2:** grant comments rewritten to the DL-044 reason.
- **§11:** P-19, P-26, P-29 decided for the initial profile; P-22, P-33, P-35, P-36 inactive/deferred; P-37 remains a proposal.
- **§12.A and §12.B:** IB-04, IB-16, IB-17 marked not part of the initial profile; items 2, 7 and 8 rewritten.
- **§13:** the two traceability rows relabelled.
- **§14 heading and new §14f:** R43 static review record.

## Preserved behavior

- Ordinary reuse of an already-finalized matching artifact (R20 §4.1, F1 step 10): unchanged.
- Same-key / different-digest conflict and the register-then-hold conflict path (F2 step 8 → F5, §6.4): unchanged.
- Append-only history, identity and digest checks, fencing, the R20 physical rules and all accepted decisions: unchanged.
- F1R and F3R remain granted to no role.
- No recovery, override, manual takeover, lease, retry, replacement, authorization or cleanup mechanism was designed.

## Unresolved matters (stated in §1a, none decided here)

1. Whether the generic F4 terminal-replay rule, which is part of the deferred P-36 proposal, belongs in the initial profile.
2. Any override or recovery procedure for a stalled attempt (DL-044 defines none).
3. The ordinary recovery link (F2 step 7, P-17), which is not F1R/F3R and is not addressed by DL-044.
4. Content re-finalization after target loss (§12.B item 13), unchanged.
5. Whether a future initial DDL should omit the inert replacement columns, scope and branches.
6. All other Owner-reserved items of R42 (for example P-06, P-07, P-08, P-11).

## Exact diff scope

Two new files relative to the execution-start HEAD, and no other path:

```
A  reviews/V3-RESEARCH-ARCH-001-R43-POSTGRES-DDL-INITIAL-PROFILE-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R43-REPORT.md
```

Against R42 the draft changes 45 lines and adds 124 lines, of 1894 R42 lines (1973 lines in R43). The size of this comparison is a count of differing lines, not a semantic claim.

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report.

## Checks performed (actually run)

| Check | Result |
|---|---|
| Read of the task, DL-044, the complete R42 independent review, and the R42 sections that mention P-19, P-26, P-29, P-33, P-35, P-36, P-37, F1R, F3R, replacement, supersession, takeover and lease | PERFORMED |
| Line comparison of §7.5R, §7.8 and §7.8a bodies against R42 (heading and banner excluded) | PERFORMED: identical |
| Line comparison of §7.8b against R42 | PERFORMED: one intentional difference, the "Stale-fence behavior" sentence, now cites DL-044 for P-19; the rest is identical |
| Consistency search of the complete draft (list in §14f) for the terms above and for "undecided", "unresolved", "OWNER DECISION REQUIRED", "not grantable until"; each remaining hit classified as aligned, banner-labelled, inert, historical or unaffected | PERFORMED |
| Privacy scan of the R43 draft | PERFORMED: clean |
| Privacy scan of this report, staged diff review, exactly two added paths, pre-commit hook | NOT YET RUN when this report was written; results are given in the Owner message |
| SQL parsing, linting or execution, database or PostgreSQL connection, tests, Lab, host, runtime, market or guarded data, external retrieval, deployment, Production | NOT RUN |

`uuid_send` behavior remains NOT VERIFIED.

## Restrictions observed

Documentation and design only. No source, test, configuration, decision-log, R37 to R42 or review file was changed. DL-044 and every other decision were left as they are. `main` and `development/v3-build` were not modified (checked after push).

## Discovered defects

None in the existing R42 text beyond the stale "undecided" labels this task corrects. Two items are worth the reviewer's attention: the F4 terminal-replay rule is bundled in P-36 but is generic F4 behavior; and the replacement columns remain in the DDL text as inert.

## Outstanding risks

- A reader of the retained F1R/F3R text could still mistake it for an available path; the banners and §1a are the mitigation, and the independent review should confirm they suffice.
- The inert replacement DDL stays in the draft until a separate decision.
- Everything implementation-related stays blocked: SQL bodies, tests and PostgreSQL behavior are unverified.

## Recommended next step

ChatGPT independent review of the complete R43 draft. No implementation, SQL or database work is authorized by DL-044 or by this task.
