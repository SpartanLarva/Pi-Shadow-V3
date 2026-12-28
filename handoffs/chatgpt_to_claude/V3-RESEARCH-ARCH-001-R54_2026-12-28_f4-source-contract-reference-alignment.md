# V3-RESEARCH-ARCH-001-R54 — F4 source and offline-test contract reference alignment

**Task ID:** V3-RESEARCH-ARCH-001-R54  
**Date issued:** 2026-12-28  
**Issued by:** ChatGPT  
**Priority:** P0  
**Execution branch:** task/V3-RESEARCH-ARCH-001-R54-f4-source-contract-reference-alignment  
**Base / execution-start HEAD:** to be resolved from the R53 task branch immediately before execution.

## Objective

Align the existing R48 F4 SQL source traceability comment and its offline source-test contract path with the current Owner-approved R50-C1 specification under DL-058. This is a reference-only, non-behavioral correction; it must not change the F4 SQL function body or its semantics.

## Context

R53 readiness assessment: reviews/V3-RESEARCH-ARCH-001-R53-F4-IMPLEMENTATION-READINESS.md.

Current normative specification:
- reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md
- current blob at task issuance: 1f02e3888dd561fd379340296e2847f59d50dd1d
- approved by DL-058.

Existing R48 files:
- sql/rss_transition_artifact_attempt.sql (blob 2871feffccf6280d11dfaaa935e536977d56e62b)
- sql/test_rss_transition_artifact_attempt.py (blob 02518470239f2118b9b81a52f16b755a4e7ad146)

Both files currently refer to the superseded R47-C2 document. The current R50-C1 specification and the historical R47-C2 document were compared for the F4 signature and R1–R9 result tokens; those extracted values match. That fact does not make the old draft the current authority.

## Scope

Modify exactly these two existing files:
1. sql/rss_transition_artifact_attempt.sql — update only the leading source-contract traceability comment to identify the current R50-C1 specification and DL-044–DL-053.
2. sql/test_rss_transition_artifact_attempt.py — update CONTRACT_PATH to the current R50-C1 specification path.

No other file may be added, modified or deleted.

## Restrictions

- Do not change any executable SQL text, including function signature, attributes, body, result mapping, locks, predicates, exception behavior or writes.
- Do not change test assertions, test count, test semantics or test execution environment.
- Do not add a new layer, parser, schema, fixture, registry, persistence mechanism or test file.
- No SQL parse/execute, database connection, PostgreSQL cluster, Lab, runtime service, guarded data, real registry, market data, deployment or Production activity.
- No sudo or privileged command. If unexpectedly required, stop and report the exact command and intended effect; do not execute it or seek a workaround.
- Preserve the unconditional observation-territory invariant; this task must not touch observation-aware code.
- Do not update CURRENT_STATE.md or NEXT_ACTIONS.md; ChatGPT will independently review and synchronize state after the report.

## Acceptance criteria

1. The SQL source comment points to the exact current R50-C1 specification path and identifies DL-044–DL-053 as governing decisions.
2. The offline test CONTRACT_PATH points to the same current R50-C1 specification path.
3. The complete executable SQL function text, from CREATE OR REPLACE FUNCTION through the final dollar-quote terminator, is byte-identical before and after.
4. No test assertion or test count changes; only CONTRACT_PATH may change in the Python test file.
5. The complete Git diff contains exactly the two permitted modified paths and no additions/deletions.
6. Run the exact existing baseline command from the repository root:
   python3 -m pytest -q -p no:cacheprovider sql/test_rss_transition_artifact_attempt.py
   Report exact output and exit status. Expected count is 19; if it differs, stop and report rather than changing tests.
7. Record before/after blob hashes, exact changed line ranges, SQL-body identity proof, test command/output and complete diff scope in Channel B.

## Required verification

Before editing:
- Verify execution-start HEAD equals the task's actual base.
- Fetch/record both starting blob hashes.
- Establish that the current R50-C1 file exists at the specified path.
- Record the 19-test baseline by running the exact command.

After editing:
- Run the same command again.
- Prove SQL executable body byte identity; do not rely only on a visual diff.
- Prove Python test changes are limited to CONTRACT_PATH.
- Inspect the complete staged diff before commit and the complete committed diff after commit.
- Verify no other path changed.

## Expected deliverable

One Channel B report:
handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R54-REPORT.md

The report must include the actual execution-start HEAD, final commit, before/after blob hashes, exact commands and outputs, SQL body identity evidence, complete changed-path list, test results, deviations and limitations.

## Authorization boundary

This task is authorized as a routine, non-behavioral source-reference/test-oracle alignment under DL-016. It is not F4 implementation, SQL execution or runtime verification. DL-058 approves the specification only. A future PostgreSQL behavioral-verification task requires a separate explicit Owner authorization; R49 and R51 authorizations have ended and cannot be reused.
