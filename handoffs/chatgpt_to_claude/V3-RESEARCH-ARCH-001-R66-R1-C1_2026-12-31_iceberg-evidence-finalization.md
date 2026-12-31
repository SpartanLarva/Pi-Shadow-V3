# V3-RESEARCH-ARCH-001-R66-R1-C1 — Finalize independently verified Iceberg evidence

**Task ID:** V3-RESEARCH-ARCH-001-R66-R1-C1
**Date issued:** 2026-12-31
**Priority:** P1
**Base:** `task/V3-RESEARCH-ARCH-001-R66-R1-evidence-corrections` at `bbe505a519bbc5fef2b4b0fb17a9b05a9a6ed334`

## Objective

Make the small remaining documentation corrections identified by the independent review of R66-R1. This is a documentation-only evidence finalization task. It does not reopen the design, change the recommendation, answer Owner decisions, or close O-2.

## Verified evidence to record

The independent review directly retrieved these public GitHub API records and exact source files:

1. Iceberg issue #15001:
   - `https://api.github.com/repos/apache/iceberg/issues/15001`
   - `state: closed`
   - `closed_at: 2026-07-29T23:12:33Z`
   - `closed_by: agnes-xinyi-lu`
   - `state_reason: completed`
   - The issue's four comments include maintainer `rdblue` on 2026-01-22 and author `agnes-xinyi-lu` on 2026-01-23 linking PR #15126.
2. Iceberg pinned commit `f7ea01160a741f49f429ecc1e3a88f702d302562`:
   - API author: FNU Aditya Ranjan
   - author timestamp: `2026-12-30T09:18:43Z`
   - login: `adiranjan25`
3. Iceberg PR #15126:
   - API: `https://api.github.com/repos/apache/iceberg/pulls/15126`
   - merged at `2026-03-10T16:00:11Z`
   - merge commit: `1d6c685c1391df604d59f3335a1fba7a1af2c25f`
   - five changed paths:
     - `core/src/main/java/org/apache/iceberg/RetryableValidationException.java`
     - `core/src/main/java/org/apache/iceberg/TableMetadata.java`
     - `core/src/main/java/org/apache/iceberg/rest/CatalogHandlers.java`
     - `core/src/test/java/org/apache/iceberg/TestTableMetadata.java`
     - `core/src/test/java/org/apache/iceberg/rest/TestRESTCatalog.java`
   - Exact source/test reads at the merge SHA confirmed:
     - `RetryableValidationException` is a `ValidationException` subclass for stale values resolvable by retry with refreshed metadata, explicitly not a conflict.
     - `TableMetadata.Builder.addSnapshot` uses it for stale sequence-number and first-row-id-behind-next-row-id validation.
     - `CatalogHandlers.commit` catches it and wraps it as `CommitFailedException` for client retry; server retry with the same stale request is skipped.
     - `TestTableMetadata.java` tests both stale sequence number and stale first-row-id.
     - `TestRESTCatalog.java` contains `testSequenceNumberConflictThrowsCommitFailed`.
4. PR #15002 remains closed without merge (`merged: false`); do not present its assertion-based approach as adopted.

## Required changes

1. In E-8 and the NOT VERIFIED list, replace the stale claim that issue #15001's state/closure could not be independently read with the verified state, closure timestamp, closer and state reason above. Keep the issue classified as an issue report, not a normative decision. Do not infer more about the closure than the API supports.
2. In E-5, mark the pinned commit's display author name and timestamp as VERIFIED from the commit API; keep proposal/spec authorship separate and UNKNOWN.
3. In E-10, update the test-source limitation: the two test files and the named test cases have now been directly opened/read at the merge SHA. Retain the exact source paths and commit reference.
4. Correct the comparison-table heading from Iceberg E-5…E-9 to E-5…E-10.
5. Update the Channel B report's deviation/verification rows so they no longer claim these items remain unread/unverified. Distinguish what Claude verified during R1 from what was independently verified during review if necessary; do not claim Claude ran checks that it did not run.
6. Re-read all affected sections for internal consistency. Keep E-9 unmerged and E-10 merged; preserve the distinction between an issue report, an unmerged proposal and the adopted implementation.

## Restrictions

- Documentation only; edit only the existing R66 design and Channel B report in place.
- No code, SQL, DDL, database, Lab, runtime, tests, real/guarded/private data or payload bytes.
- No changes to signatures, result codes, accepted decisions, role/grant, schema, adapter, registry, persistence, configuration or external repositories.
- Do not edit `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`.
- Do not change the R66 recommendation from PROPOSED, D-1…D-7 from Owner-reserved, or O-2 from BLOCKED.
- No PR, merge, or changes to main/development.
- Preserve the existing R66 history and use current blob SHAs.

## Acceptance criteria

- The issue #15001 state/closure fields and E-5 commit author/date are accurately marked verified.
- E-10 test paths and test behavior are supported by the exact source at the merge SHA.
- No stale NOT VERIFIED statement contradicts evidence available in this review.
- E-9 remains unmerged; E-10 remains the merged implementation.
- The report distinguishes implementer checks from independent-review checks.
- Only the two expected documentation files change in this task commit.
- Documentation/privacy checks and repository pre-commit hook run successfully; do not bypass the hook.
- Complete diff is reviewed and reported, with commit, parent, exact changed paths and actual checks.

