# V3-RESEARCH-ARCH-001-R66 — Completion report (revised by R66-R1)

**Revision R66-R1-C1 (2026-12-31).** Evidence finalization on the R66-R1-C1 task branch (base `bbe505a519bbc5fef2b4b0fb17a9b05a9a6ed334`): the items the independent review verified are recorded as such (issue #15001 closure, Iceberg pinned-commit author and timestamp, PR #15126 test sources), the comparison heading reads E-5…E-10, and the verification rows separate implementer checks from independent-review checks. No design, recommendation or decision change. The R66-R1-C1 commit, parent and push checks are given in the Owner message.

**Revision R66-R1 (2026-12-31).** Edited in place on the R66-R1 task branch (base `732fc22adf88a8c1ab4619c1f02f61c7f8562729`); the original R66 report is preserved in git history. This revision corrects the F2/F3 grant claim, separates the format allow-list from the format definition and the validator, corrects the Iceberg evidence and updates source metadata. Sections below describe the revised state. The R66-R1 commit, parent and push checks are given in the Owner message.

**Task ID:** V3-RESEARCH-ARCH-001-R66 (trusted publication boundary and artifact-kind format-contract design)
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-31

Deviations: (1) the implementer could not read the Iceberg issue #15001 record, the Iceberg pinned commit's display name and timestamp, the merge commit's own page/API entry or the PR #15126 test sources; the independent review of R66-R1 later retrieved the first, second and fourth directly and recorded them (task R66-R1-C1), and the design document now marks them as verified by the independent review, not by the implementer; (2) the implementer read external pages and API records through a fetch tool that returns summaries, so statements for E-1…E-7 stay NOT VERIFIED against raw text; (3) the Iceberg spec page was truncated at 100000 of 322373 characters.

## Interpretation notes
- **Start HEAD.** Remote task-branch tip at start: `2b699fbae941929c19e3f38610079ce8c60d7299`, parent `561b32db7fe3f6955f2e29ed1f2e6707d4e07920`, the base named in the task (the task file is the added commit).
- **State documents.** The task forbids editing the decision log, CURRENT_STATE and NEXT_ACTIONS; none was edited.
- **Recommendation scope.** The design recommends one path and lists seven Owner decisions (D-1 to D-7). Nothing in it is presented as accepted, and O-2 is not marked closed.

## Changes made
1. Design/evidence document `reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md` (original R66 content, revised by R66-R1): executive finding, internal traceability matrix, reproducible search table, external evidence table (10 sources, classified), comparison matrix, recommended minimal design, threat analysis, Owner decision list, NOT VERIFIED list.
   - **R66-R1 corrections.** (a) F2/F3 grants: the fixtures grant only F4 to `rss_writer`; F2/F3 grants appear only in superseded drafts R37–R39 and the reference-only R43 catalogue; CONTRACT-5 states an intention; DL-072 approved no F2/F3 role/grant; no dedicated adapter identity or enforceable sole-caller boundary exists. (b) New section 6A separates L1 allow-list, L2 immutable format definition, L3 validator identity/version, and says what F2 can check without payload I/O (membership of the pair, and resolution to one recorded definition only if the Owner persists it) and what only the adapter can prove; locations are alternatives, undecided. (c) Iceberg: issue #15001 is a report with a maintainer comment rejecting the assertion; PR #15002 closed without merge; PR #15126 merged (`1d6c685c…`) as the adopted implementation. (d) Pinned-commit metadata updated. (e) A prior statement that the Iceberg issue was open with no maintainer reply was wrong and is removed.
2. This report.

Revised finding in one line: no adapter, caller, trusted identity, format authority or production producer of kind-contract rows exists in the repository, so O-2 stays BLOCKED; the smallest design that could meet DL-073 is an extended kind contract (allow-list only), an evaluable F2 format-pair check, a separately decided pinning of the format definition and validator, and a privilege-enforced sole-caller adapter, all PROPOSED and reserved to the Owner.

## Changed file paths
```
A handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-REPORT.md
A reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md
```

## Commit SHA
A report cannot contain its own commit's SHA. The SHA, parent, ahead/behind counts and remote-ref checks before and after the push are given in the Owner message.

## Tests and their actual results
No code, SQL, DDL, test, database, Lab, runtime or data step was run. Checks actually run:

| Check | Result |
|---|---|
| Repository searches, `git grep -lF` over tracked files excluding the frozen baseline, code globs `*.py *.sh *.service *.json *.toml *.yaml *.yml *.cfg *.ini *.sql` and `*.md` | counts in the design document section 3.2: `register_generation` and `finalize_generation` 0 code/SQL files (26 `.md`); `artifact_kind_contract` 9 code/SQL files; `format_contract` 3; `renameat2`, `RENAME_NOREPLACE`, `publication adapter`, `storage adapter` 0 each |
| Grants naming the kind-contract table (extended-regexp `GRANT[^;]*artifact_kind_contract`, `.sql`/`.py`) | 0 matches |
| Insert sites for kind-contract rows | 3, all fixtures or harness, five columns, none with a format field |
| References to `rss.` in `.py`/`.sh` outside `sql/` | 0 files |
| Source reads | F1 source lines 80–95 and 186–193; schema fixture B kind-contract, slot and generation tables and the immutability list; fixture roles and grants; R20 sections 2.1, 2.2, 18.1; CONTRACT-5 sections 1, 7, 7.2, 8, 16 |
| External fetches (summaries) | implementer: lakeFS proposal and validator example, delta-rs metadata update and logstore, Iceberg spec (partial), REST protocol, reliability, issue 15001 page, PR 15002 page: retrieved; issue and PR authors, dates and states recorded where the pages and APIs showed them |
| Pinned-commit metadata (R66-R1) | lakeFS `d373230b…`: Yiğitcan Öztürk, 2026-12-27T16:45:29Z; delta-rs `1ac7f082…`: R. Tyler Croy, 2026-12-31T15:00:55Z (both VERIFIED via the commit API); Iceberg `f7ea0116…`: author login `adiranjan25` VERIFIED via the commit page, name and timestamp from the task text only |
| Iceberg lifecycle (R66-R1) | comments API for #15001 read (4 comments); PR #15002 and #15126 metadata read via the pull-request API; PR #15126 files list read; `RetryableValidationException.java`, `CatalogHandlers.java` and `TableMetadata.java` read at the merge SHA via the raw-content host; the implementer's reads of the issue record and the merge commit entry failed (client error / rate limit). **Independent-review checks, recorded here from task R66-R1-C1 and not run by the implementer:** issue #15001 state `closed`, `closed_at` 2026-07-29T23:12:33Z, `closed_by` `agnes-xinyi-lu`, `state_reason` `completed`; Iceberg pinned commit author FNU Aditya Ranjan, 2026-12-30T09:18:43Z; PR #15126 merge and changed paths; exact source and test reads at the merge SHA, including both test files and `testSequenceNumberConflictThrowsCommitFailed` |
| Grant claims (R66-R1) | `git grep` for `GRANT EXECUTE` in `sql/`: three hits, all F4 to `rss_writer`, plus one test assertion naming F6 to `rss_conflict_operator`; F1/F4/F5/F6 source headers and R37–R39, R43 and CONTRACT-5 text re-read |
| Privacy scan of the design document (private paths, addresses, host names) | no match |
| Staged-diff privacy scan and pre-commit hook | run at commit; result in the Owner message |
| Not run | SQL parsing, tests, PostgreSQL, Lab, runtime, any link checker beyond the pre-commit hook |

No prohibited execution occurred.

## Evidence
Internal claims cite exact paths, line ranges and sections in the design document. The fixture is the source for table shapes and the immutability list; the repository contains no installed-schema source beyond the fixtures and Lab harness.

## Discovered defects
- No production path creates kind-contract rows, so F1 cannot be used with a real kind today without a fixture-style insert (design document I-4).
- The original R66 text overstated the F2/F3 grant (corrected in R66-R1).
- `NEXT_ACTIONS.md` item 135 remains stale (unrelated pre-commit link block; untouched by this task).

## Outstanding risks
- O-2 BLOCKED; the design is PROPOSED only. It has received independent review by ChatGPT (R66-R1, R66-R1-C1); that review is not Owner acceptance and does not close O-2.
- Owner decisions D-1 to D-7 are open; D-3 (F2/F3 grant and sole-caller privilege) and D-6 (adapter identity) have no counterpart in the repository; D-1 now covers three separate pinning questions (allow-list, format definition, validator), of which the last two have no recommended location.
- External evidence is summary-based; see NOT VERIFIED list in the design document section 10.
- Actual-host no-replace publication and fsync behavior is not tested anywhere (R20 section 18.1 requirement).

## Recommended next step
Independent review of the design document has occurred (R66-R1, R66-R1-C1, R66-R1-C2). The next step is Owner decisions D-1 to D-6 and the D-7 closing standard; after that one bounded documentation task to revise the F2 contract text and record the sole-caller boundary. No implementation before that.
