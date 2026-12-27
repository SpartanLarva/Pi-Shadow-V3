# V3-RESEARCH-ARCH-001-R51 — Addendum 01 (fixture retrieval and role reset)

**Applies to:** V3-RESEARCH-ARCH-001-R51  
**Date:** 2026-12-27  
**Purpose:** Clarify two execution details in the original Channel A task. This addendum does not change or expand the approved scope.

## 1. Retrieve the exact R49 fixtures

The placeholder <path> in the original task means each exact path below. From the repository checkout, verify and retrieve them with:

\`\`\`sh
test "$(git rev-parse b48f088425a039bff22684f0908ae82332997b45:sql/r49_f4_fixture_1_schema.sql)" = "838ff80842b6eb66f73ee8a8e95edca6bb5a7e5a"
test "$(git rev-parse b48f088425a039bff22684f0908ae82332997b45:sql/r49_f4_fixture_2_guards.sql)" = "5cb05330a2426fdf1eb7467b800e84ab8c8e3441"
git show b48f088425a039bff22684f0908ae82332997b45:sql/r49_f4_fixture_1_schema.sql > "$SCRATCH/r49_f4_fixture_1_schema.sql"
git show b48f088425a039bff22684f0908ae82332997b45:sql/r49_f4_fixture_2_guards.sql > "$SCRATCH/r49_f4_fixture_2_guards.sql"
\`\`\`

Use the files unchanged. Keep the retrieved copies inside the new task-created scratch directory. Do not commit them or alter the R49 branch.

## 2. Reset to the bootstrap-superuser role before the grant

Both R49 fixture files contain SET ROLE rss_owner. If both fixtures are run in the same psql session, the effective role at the end is rss_owner. Therefore, after applying both fixtures and before the DL-053 grant, execute:

\`\`\`sql
RESET ROLE;
GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;
\`\`\`

The RESET ROLE must restore the bootstrap-superuser role for the grant. Then, in the function-creation session, execute SET ROLE rss_owner before loading the unchanged R48 F4 SQL. Do not execute the grant while rss_owner is the effective role.

If separate psql sessions are used for the fixture files, still ensure the grant session is the bootstrap-superuser session and document the exact commands establishing that order.

## 3. All other task requirements remain unchanged

The cluster must be new and disposable, TCP listening disabled, and the task must not use sudo/root, access any existing database/service, invoke F4, or perform any behavior/concurrency testing. The two read-only verification queries remain exactly those in R50-C1 §7.4a.
