# V3-RESEARCH-ARCH-001-R47-C1 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R47-C1
**Execution status:** COMPLETE
**Date:** 2026-12-26

## Interpretation notes

- Bounded documentation / evidence correction of the R47 draft for independent-review findings R47-R01 to R47-R04. DL-044, DL-045 and DL-046 are preserved; no Owner decision was made or inferred; every result name and reason value stays PROPOSED — NOT APPROVED.
- Execution-start HEAD, read from the remote task branch immediately before work: `c7250c4eaf26b91092c606b2a0187161db67bf79`. The task-branch creation base `83a4871db90079f4591270a23dcd67f8b5f7d4e6` is a different commit and is not the compare base. The remote ref did not change during the work (it was read again before the push; result in the Owner message).
- R47-R01 was applied literally: DL-045 names "the requested terminal state", so the replay/mismatch/illegal-transition predicate applies to `SUCCEEDED`, `FAILED` and `ABORTED`. No contradiction in the DL-045 text was found, so O-4 was withdrawn rather than reported as a contradiction.

## Changes made

New corrected draft `reviews/V3-RESEARCH-ARCH-001-R47-C1-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-CORRECTED-DRAFT.md`: a complete, self-contained copy of the R47 draft (2240 lines; R47-C1: 2301) with these changes only:

1. **R47-R01.** R4, R5, R6, the unambiguity argument, D-4, D-5, E.5, matrix rows 11 / 11a / 11b, O-2 (one phrase), O-3 and O-4 were changed together. For `SUCCEEDED` the recorded reason is NULL (F3 writes none): a repeat with `p_reason` NULL is the replay (R4), with a non-NULL reason a reason mismatch (R5); a request to move a `SUCCEEDED` attempt to another terminal state is an illegal edge (R6). F4's first-write edge set is unchanged and `RUNNING → SUCCEEDED` is not added. The replay-success token is still unprescribed (O-2). O-3 is restated: the alternative order would narrow DL-045. The §7.9 notes (d) and (e) and the step (4) annotation were aligned.
2. **R47-R02.** D-2 is now a four-part sequence: non-locking read of the attempt's `artifact_key` (no row → R2); lock the slot; lock and re-read the attempt under the slot lock; revalidate that the keys match. A new "D-2 analysis" shows it respects the fixed lock order slot → attempt → generations ascending → barrier (§2, P-05), cites why the reference is immutable as drafted (NOT NULL foreign key, `guard_projection` allowing only `is_current` true→false, deleted/truncate denied, table class), states the limitation that this is CANDIDATE text, NOT PARSED, NOT EXECUTED, and records that F2 and F3 have the same unstated-lookup gap (not changed). Every rejection stays no-write.
3. **R47-R03.** New §7.9a B.R: exact `git grep` commands, searched commit, file classes, exclusions and limitations, and observed counts (below).
4. **R47-R04.** Handled in this report (section "Check-evidence reconciliation"), plus a one-line pointer in §14k.
5. New §0 change map (the R47 map relabelled §0j, with a supersession note), supersession note at the top of §14j, new §14k.

Not changed: any signature, grant, ordinary state edge, fence/authority rule, lock, transaction boundary, schema object, index, trigger or accepted decision; the F5 `CONFLICT_HOLD_OPENED` separation; the exclusion of `REPLACEMENT_TARGET_LOST` and all replacement/target-loss closure behavior. The R47 draft, R47 report, R46 draft, the independent review, the task file and the decision log are untouched.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R47-C1-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-CORRECTED-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C1-REPORT.md
```

## Commit SHA

A report cannot contain the SHA of the commit that contains it. Both files are in one commit; its SHA is given in the Owner message that accompanies this report.

## Source-search record (R47-R03; actually run in this session)

Method: `git grep` over the tracked files at `c7250c4eaf26b91092c606b2a0187161db67bf79`, run from the repository root; `-I` skips binary files; no external retrieval. Commands and observed output are in §7.9a B.R of the corrected draft; summary:

| Command (abbreviated) | Observed |
|---|---|
| `git ls-files \| wc -l` | 939 tracked files |
| `git ls-files -- ':!*.md' \| wc -l` | 300 tracked non-Markdown files (105 Python; 1 service and 1 timer unit; no `.sql`, no `.sh`) |
| `git grep -n -I -E '<F4, op_result, attempt table, reason_code terms>' -- ':!*.md' \| wc -l` | 0 |
| `git grep -n -I -E '<reason values and result names>' -- ':!*.md' \| wc -l` | 0 |
| `git grep -n -I -E '\brss\b\|CREATE SCHEMA' -- ':!*.md' \| wc -l` | 0 |
| `git grep -l -I -E 'psycopg\|sqlalchemy\|asyncpg\|psql' -- '*.py' '*.sh' '*.service' '*.timer' \| wc -l` | 0 |
| same F4 terms over `'*.md'`, `-l` | 23 Markdown files (design, task, report, review, state) |

Result: **0** executable-class matches; **23** Markdown design-only references. Limitations: tracked files at that commit only; literal-term content search (dynamic name construction would not match, mitigated by the `rss` and driver searches); no untracked files, other branches or runtime artifacts.

## Check-evidence reconciliation (R47-R04)

The original R47 report (committed at `eb78d7ed2563d9dad7797ba5ca995251cdc3d6fa`) said that the report privacy scan, staged-diff check, exactly-two-path check and pre-commit hook were NOT YET RUN when it was written. What is actually known:

| Check in the original R47 execution | Evidence available | Status stated here |
|---|---|---|
| Privacy scan of the R47 draft | Output `PRIV_CLEAN` (no match) was displayed in the original session, **before** the report was written | VERIFIED by displayed output; the output is in the session record only, not in the repository |
| Privacy scan of the R47 report | Output `REPORT_PRIV_CLEAN` (no match) was displayed in the original session, **after** the report was written, in the same shell call that staged and committed | VERIFIED by displayed output; session record only |
| Staged diff, exactly two paths | `git diff --cached --name-status` displayed two `A` entries (the two deliverables) after staging; `git diff --name-status <start HEAD> HEAD` displayed the same two entries after the commit | VERIFIED by displayed output for the **path list**; session record only |
| Full content review of `git diff --cached` | **Not performed** in the original run: only `--name-status` was displayed; the draft content was checked by a line diff against R46, a GRANT comparison, a heading check and the privacy scan | NOT RUN as a content review (a deviation from the CLAUDE.md rule to review the full staged diff) |
| Pre-commit hook | The commit ran without `--no-verify`; `core.hooksPath` is `.githooks` (checked now) and the hook prints diagnostics only on findings; the commit succeeded. Hook output was not displayed (`git commit -q`) and was not retained | **INFERRED** (configured, commit succeeded, no bypass); not directly evidenced |
| Remote ref and `main` / `development/v3-build` after push | `git ls-remote` output displayed in the original session | VERIFIED by displayed output; session record only |
| The Owner's later status statement (privacy checks clean, hook passed without bypass) | A message from the Owner, not a retained command output | **Not counted as command evidence**; consistent with the above, and no contradiction was found |

None of the original outputs is stored in the repository, so ChatGPT cannot re-read them there. The original report was committed as written and is not edited. Nothing was re-run to recreate the original evidence. The checks below are **new runs for this correction**.

## Tests and their actual results

Paper checks only. SQL, database, Lab, tests and Production were NOT RUN / NOT ACCESSED.

| Check | Result |
|---|---|
| Execution-start HEAD read from the remote branch and checked out | `c7250c4eaf26b91092c606b2a0187161db67bf79` |
| Read of the task file, the independent review, DL-044 to DL-046 (exact text), the R47 draft sections cited (F4, F5, F3, §6.2, §7.1, §9.1, §2, §14), R18 §13.2 and R20 §4.1 as already cited | Done |
| Line diff R47 → R47-C1 | PASS: 2240 → 2301 lines; 23 lines replaced, 84 added; every changed line is listed in §14k scope |
| `GRANT` / `REVOKE` statements compared with the R47 draft | PASS: identical |
| Heading order | PASS: §0, §0j, §0i, §0h, §0g, §0f, §0a to §0e; §14, §14b to §14k |
| Consistency search for `SUCCEEDED`, terminal repeat, O-4, "closing state" in current §7.9a text | PASS: no remaining row limits replay to `FAILED` / `ABORTED`; remaining "O-1 to O-7" and O-4 mentions are in the R47 historical records, each with a supersession note |
| F4 / F5 / F3 reason-writer distinctions re-read in the corrected draft (E.1, E.2) | PASS: unchanged; F5 `CONFLICT_HOLD_OPENED` outside the caller allow-list, in the stored set; F3 and F1 write no reason; `REPLACEMENT_TARGET_LOST` excluded |
| DL-044, DL-045, DL-046 wording re-read against the draft | PASS: DL-045 predicate applied to all terminal states, token unprescribed; DL-046 vocabulary not approved; DL-044 deferrals unchanged |
| R47 draft, R47 report and R46 draft unchanged | PASS: `git diff --name-only eb78d7ed2563d9dad7797ba5ca995251cdc3d6fa HEAD` over those three paths lists nothing |
| Privacy scan of the corrected draft | PASS: no forbidden literal |
| Review of the draft delta against the R47 draft before staging | Done: the full `diff` of the two drafts (107 changed lines) was read |
| Privacy scan of this report, `git diff --cached` review, exactly-two-paths check, pre-commit hook, GitHub compare | NOT YET RUN when this report was written; results are given in the Owner message |

## Evidence

- Start HEAD and remote task ref at task discovery: `c7250c4eaf26b91092c606b2a0187161db67bf79`.
- R47 commit reviewed: `eb78d7ed2563d9dad7797ba5ca995251cdc3d6fa`.
- `main` `44d82124b77f7e29da50e5b936c2f664dfe47c6e` and `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` were last recorded after the R47 push; their state after this push is given in the Owner message.

## Discovered defects

- R47 narrowed DL-045 for `SUCCEEDED` (R47-R01); corrected.
- The D-2 lock/lookup sequence of R47 was not implementable; corrected. The same unstated attempt-id lookup exists in F2 and F3 text (not changed; recorded in D-2 analysis item 4).
- The original R47 run did not review the full staged diff (disclosed above).

## Outstanding risks

- Open Owner-reserved choices: O-1 (reason values, pairing), O-2 (result vocabulary including both success tokens), O-3 (order of replay versus reason validation; the alternative would narrow DL-045), O-5 (`CREATED→RUNNING` in `CONFLICT_HOLD`), O-6 (enforcement location), O-7 (reason on `→RUNNING`). O-4 is withdrawn.
- Immutability of `artifact_key` rests on CANDIDATE guard text that is NOT PARSED and NOT EXECUTED.
- The allow-list has no implemented producer or consumer; it is contract-derived only.
- The draft is PROPOSED — NOT APPROVED; NOT EXECUTED.

## Recommended next step

Independent review of the corrected draft against R47-R01 to R47-R04, then an Owner decision on O-1, O-2 and O-3 (the others follow from them) before any F4 implementation task; a separate review of the F2 / F3 attempt-id lookup text.
