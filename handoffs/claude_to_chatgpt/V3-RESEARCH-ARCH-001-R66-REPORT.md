# V3-RESEARCH-ARCH-001-R66 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R66 (trusted publication boundary and artifact-kind format-contract design)
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-31

Deviations: (1) commit authors and dates for the three pinned external commits could not be retrieved (UNKNOWN in the report); (2) external pages were read through a fetch tool that returns summaries, so external statements are NOT VERIFIED against raw text, and some pages were read through the raw-content host at the same pinned commit because the primary host was rate-limited; (3) the Iceberg spec page was truncated at 100000 of 322373 characters.

## Interpretation notes
- **Start HEAD.** Remote task-branch tip at start: `2b699fbae941929c19e3f38610079ce8c60d7299`, parent `561b32db7fe3f6955f2e29ed1f2e6707d4e07920`, the base named in the task (the task file is the added commit).
- **State documents.** The task forbids editing the decision log, CURRENT_STATE and NEXT_ACTIONS; none was edited.
- **Recommendation scope.** The design recommends one path and lists seven Owner decisions (D-1 to D-7). Nothing in it is presented as accepted, and O-2 is not marked closed.

## Changes made
1. New design/evidence document `reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md`: executive finding, internal traceability matrix (11 rows), reproducible search table (11 searches), external evidence table (9 sources, classified), comparison matrix of four options with data-flow diagrams, recommended minimal design with answers to the task's required questions, threat analysis, Owner decision list, NOT VERIFIED list.
2. This report.

Finding in one line: no adapter, caller, trusted identity, format authority or production producer of kind-contract rows exists in the repository, so O-2 stays BLOCKED; the smallest design that could meet DL-073 is an extended kind contract, an evaluable F2 format check, and a privilege-enforced sole-caller adapter, all reserved to the Owner.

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
| External fetches (summaries) | lakeFS proposal and validator example, delta-rs metadata update and logstore, Iceberg spec (partial), REST protocol, reliability, issue 15001, PR 15002: all retrieved at least once; issue and PR authors, dates and states recorded |
| Repository-API metadata for the pinned commits | NOT RUN to completion: access was not enabled; authors/dates UNKNOWN |
| Privacy scan of the design document (private paths, addresses, host names) | no match |
| Staged-diff privacy scan and pre-commit hook | run at commit; result in the Owner message |
| Not run | SQL parsing, tests, PostgreSQL, Lab, runtime, any link checker beyond the pre-commit hook |

No prohibited execution occurred.

## Evidence
Internal claims cite exact paths, line ranges and sections in the design document. The fixture is the source for table shapes and the immutability list; the repository contains no installed-schema source beyond the fixtures and Lab harness.

## Discovered defects
- No production path creates kind-contract rows, so F1 cannot be used with a real kind today without a fixture-style insert (design document I-4).
- `NEXT_ACTIONS.md` item 135 remains stale (unrelated pre-commit link block; untouched by this task).

## Outstanding risks
- O-2 BLOCKED; the design is PROPOSED only and not independently reviewed.
- Owner decisions D-1 to D-7 are open; D-3 (sole-caller privilege) and D-6 (adapter identity) have no counterpart in the repository.
- External evidence is summary-based; see NOT VERIFIED list in the design document section 10.
- Actual-host no-replace publication and fsync behavior is not tested anywhere (R20 section 18.1 requirement).

## Recommended next step
Independent review of the design document, then Owner decisions D-1 to D-6; after that one bounded documentation task to revise the F2 contract text and record the sole-caller boundary. No implementation before that.
