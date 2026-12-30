# V3-RESEARCH-ARCH-001-R59-C1 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R59-C1
**Execution status:** COMPLETE
**Date:** 2026-12-30

## Interpretation notes
- Execution-start HEAD (remote tip of the task branch): 3ce74cb0b1983ab1c331125102a98cdc174ee5fe.
- The task allowed source changes only if needed. None was needed: the three invalid-argument paths of F5 already raise `invalid_parameter_value` (SQLSTATE 22023). The F5 source blob is unchanged (`91b5a4f3ec0cd9536b3eb296f7d7136cfe05d5f7`). No Lab run was needed and none was made.
- I read DL-064 literally: item (b) is permissive ("may raise") and limited to cases a writer's contract names. I added one narrowing to the proposed text and flagged it for review: the invalid-argument category is for values whose invalidity follows from the invocation arguments alone; a refusal that depends on persisted state is a business outcome. This is my reading of DL-064's "does not cover ordinary business conflicts", not a quoted rule.
- The original R59 source, tests, report and evidence were not edited. The new offline tests are in a new file.

## Changes made
- New successor clarification `reviews/V3-RESEARCH-ARCH-001-R59-C1-DL064-WRITER-ERROR-TAXONOMY-CLARIFICATION.md`, status PROPOSED. It gives replacement text for §7.4 P0 item 4 and for the comment above `rss.op_result`, defines the narrow 22023 category, separates integrity exceptions (class 23) from returned business outcomes, restates P0 barrier precedence, lists what it does not do, classifies each F5 RAISE, and traces F1–F8 for contradictions (none found).
- New `sql/test_rss_open_conflict_c1.py`: 14 offline source-level tests. They assert the exact SQLSTATE condition per RAISE (three argument rules → `invalid_parameter_value`; five persisted-state faults → `integrity_constraint_violation`), no use of 22023 for a state fault, no exception handler, no `WHEN OTHERS`, no numeric SQLSTATE literal, no other `USING` option, every RAISE with an explicit ERRCODE, business outcomes returned, P0 before every RAISE/lock/write, and the git blob identity of every file that must stay unchanged.
- No source, schema, role, grant, DL, state-document or earlier-evidence change.

## Changed file paths
A reviews/V3-RESEARCH-ARCH-001-R59-C1-DL064-WRITER-ERROR-TAXONOMY-CLARIFICATION.md
A sql/test_rss_open_conflict_c1.py
A handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R59-C1-REPORT.md

## Commit SHA
Work commit (clarification and tests): be316f80233e215215553df8275ba0152649ae10, parent 3ce74cb0b1983ab1c331125102a98cdc174ee5fe. This report is committed separately after it; a report cannot contain its own commit SHA, which is given in the Owner message.
Blob identities: clarification file and new test file are added by the work commit (`git rev-parse <commit>:<path>` gives them). Unchanged and re-checked by the new test: baseline `1f02e3888dd561fd379340296e2847f59d50dd1d`; DL-060 clarification `aa18e0b0ead23dc5264064fef6c0684be90bf619`; DL-061 proposal `7c601dc4570cbf35a7ed01d72b0acbc0cbee8d70`; F4 source `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c`; F4 test `547b5d9d5a60b6e41da056b916ff20c8f2ce03a2`; F5 source `91b5a4f3ec0cd9536b3eb296f7d7136cfe05d5f7`; F5 test `df0f31014f1b9398b70b47ffb3b6307e3f6d1ad0`.

## Tests and their actual results
All run with `python3 -m pytest -q -p no:cacheprovider <file>`:
- `sql/test_rss_open_conflict.py` → 18 passed, exit 0.
- `sql/test_rss_open_conflict_c1.py` → 14 passed, exit 0.
- `sql/test_rss_transition_artifact_attempt.py` (F4, unchanged) → 19 passed, exit 0.
- All three together → 51 passed, exit 0.
- Mutation check on a copy of the F5 source (restored afterwards; blob re-verified): argument RAISE changed to the integrity condition → 2 failed; persisted-state RAISE changed to `invalid_parameter_value` → 3 failed; `EXCEPTION WHEN OTHERS` added → 3 failed; barrier check moved after the argument rules → 2 failed.
- Standard repository privacy grep (internal path, address and device literals) over the new files: no match (exit 1).
- NOT RUN: any PostgreSQL execution. Runtime SQLSTATE of the 22023 paths was observed in R59 (checks B10a–B10f on the Lab database) and is not re-verified here.

## Evidence
- The clarification §5 table (nine F5 failure cases with class, SQLSTATE and conformity) and §6 table (F1–F8 trace).
- Staged-diff reading before the commit: the staged stat and the first 40 lines of the test diff were displayed; the remaining lines of the two new files were written in this session and were not displayed again before the commit. The commit message says so.

## Discovered defects
- R59-C1-O01 (OPEN): F5 raises `integrity_constraint_violation` (23000) when the slot, the attempt to close, or the slot ownership of that attempt does not match a persisted entity (clarification §5 rows 4–6). The baseline F5 text does not define these as integrity violations, and DL-064 does not decide them. Kept unchanged. Independent review should decide whether class 23 is acceptable or whether the Owner must decide, since a different answer would need a result code and that is outside this task.
- Baseline §7.4 item 4 and the `rss.op_result` comment still carry the former "only integrity violations RAISE" wording until the clarification is accepted into the composite contract.

## Outstanding risks
- The clarification is PROPOSED; independent review and any required Owner acceptance are NOT VERIFIED.
- R59-R02 (active-hold precedence) is OPEN and unchanged. F5 is NOT ACCEPTED and is not a settled dependency.
- The narrowing in "Interpretation notes" is mine and must be confirmed or removed by the reviewer.

## Recommended next step
Independent review of the clarification and of R59-C1-O01, then the Owner decision on R59-R02; do not start F1/F2/F3 against F5 before that.
