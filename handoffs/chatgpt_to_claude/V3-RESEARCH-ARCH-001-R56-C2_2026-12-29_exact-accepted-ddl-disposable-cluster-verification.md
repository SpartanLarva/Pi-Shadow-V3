# V3-RESEARCH-ARCH-001-R56-C2 — Exact accepted F4 DDL verification on one disposable PostgreSQL cluster

**Task ID:** V3-RESEARCH-ARCH-001-R56-C2
**Date issued:** 2026-12-29
**Issued by:** ChatGPT (within the Owner's explicit approval in the 2026-12-29 conversation: “добре нека направим тази проверка”)
**Priority:** P0

## Objective

Verify that the exact Owner-accepted composite F4 specification DDL loads successfully on exactly one fresh, isolated, disposable PostgreSQL 18.7 cluster. Apply only the two DL-061 errata to the pinned R50-C1 DDL, preserve the DL-060 clarification and DL-053 bootstrap sequence, and retain verbatim load output and reproducible evidence.

This is a DDL installation/load verification only. It is not a behavior matrix, full project integration test, or Production-readiness assessment.

## Recovery receipt and authoritative inputs

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Execution branch: `task/V3-RESEARCH-ARCH-001-R56-C2-exact-accepted-ddl-lab-verification`; ChatGPT created it from the state-synchronized R56-C1 branch tip `373a9d47fdfe771c233e7e89bd2461e492c6352e`. Verify the actual remote branch HEAD before work.
- Owner-accepted F4 baseline: R50-C1 specification blob `1f02e3888dd561fd379340296e2847f59d50dd1d`, approved by DL-058.
- Owner-accepted restore-barrier clarification: R55-C2-R1 blob `aa18e0b0ead23dc5264064fef6c0684be90bf619`, accepted by DL-060. It remains part of the composite contract; it does not authorize or require additional DDL edits beyond the pinned baseline and DL-061 errata.
- Exact Owner-accepted erratum: `reviews/V3-RESEARCH-ARCH-001-R56-C1-F4-SPEC-DDL-ERRATUM-PROPOSAL.md`, blob `7c601dc4570cbf35a7ed01d72b0acbc0cbee8d70`, accepted by DL-061.
- DL-053 exact bootstrap prerequisite: after the NOLOGIN `rss_owner` role exists and before the F4 SECURITY DEFINER writer is created as `rss_owner`, bootstrap superuser executes exactly `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;`.
- F4 writer source to install unchanged: `sql/rss_transition_artifact_attempt.sql`, expected blob `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c` (R57 source used by R56). Verify the actual blob before execution; stop if it differs.
- R56 report/review provide the prior fixture and environment approach. R56 used a broader whole-fence reorder; this task must not repeat that reorder.

## Scope

1. **Preflight before cluster creation.**
   - Verify the task branch/start HEAD and exact blobs above.
   - Read the accepted proposal and the pinned baseline directly from GitHub/repository.
   - Use the R56 fixture builder and generated schema only as reference material. Do not modify or overwrite any R56 file.
   - Confirm the exact corrected fixture can be derived from the pinned baseline with only the two DL-061 changes described below, plus the separately executed DL-053 bootstrap grant. If any dependency, source blob or accepted text is ambiguous, stop before creating the cluster and report the exact issue.

2. **Construct a test-only corrected DDL fixture from the pinned baseline.**
   - F01: keep `research_outcome` and `outcome_review` in the §5.4 fence. Move only the complete `outcome_evidence` comment/table/index unit (the exact unit shown in R56-C1 §2.3) to immediately after the final `artifact_generation` index in §6.3. Preserve the unit byte-for-byte; do not move the whole §5.4 fence.
   - F02: in `rss.check_slot_state`, parenthesize only the CASE expression exactly as shown in R56-C1 §3. Preserve its branches, comparison and all other function text.
   - Demonstrate by deterministic source comparison that no other normative DDL line changed. Account separately for the DL-053 GRANT, which is an installation/bootstrap step and not an edit to the pinned DDL.
   - Keep the generated fixture and any builder clearly named for R56-C2. Do not alter the pinned baseline, accepted R56-C1 proposal, R55-C2-R1 clarification, R56 files, R57 SQL or its offline test.

3. **Create and use exactly one fresh disposable PostgreSQL 18.7 cluster.**
   - Use only an already-installed PostgreSQL 18.7 binary. If it is unavailable, stop; do not install packages or alter services.
   - Use a private Unix socket, disable TCP listening, and use only synthetic/test-only data. Do not connect to, inspect for test use, modify or reuse any existing PostgreSQL service/database.
   - Initialize one new cluster in a task-owned temporary workspace. Confirm the target data/socket paths do not already exist before creation. Do not delete or overwrite any pre-existing path.
   - Capture `postgres --version` and `SELECT version()` from this new cluster. Record the isolation settings without publishing private paths or host/account details.

4. **Install the accepted contract in the approved order.**
   - Create the test-only NOLOGIN `rss_owner` role and the required schema prerequisites.
   - As bootstrap superuser, execute exactly `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` in its own session after the role exists.
   - Load the corrected schema fixture.
   - Install the unchanged R57 F4 SQL source as `rss_owner`, preserving its SECURITY DEFINER ownership, `search_path`, `rss.writer_ctx` function configuration and the contract's caller privilege boundary.
   - Do not invoke the F4 function or run the R1–R9 behavior matrix. The acceptance target is successful creation/load of the exact corrected DDL and F4 writer, not behavior verification.

5. **Retain evidence and clean up.**
   - Retain the exact commands and untruncated stdout/stderr for cluster initialization/start, role/bootstrap grant, schema load, F4 function creation, version queries and cluster stop.
   - Retain generated fixture, deterministic comparison output, source/blob hashes, function-definition/owner/configuration verification queries and results, environment facts, and cleanup evidence.
   - Keep logs safe for this public repository: no secrets, credentials, internal addresses, host/account names or private absolute paths. Prefer relative task-local paths and output that does not reveal private paths. Do not fabricate or silently truncate raw output; if an output contains a prohibited private detail, preserve it locally and report the publication limitation rather than publishing it.
   - Stop the one disposable cluster, verify its postmaster is gone, and remove only the task-owned data/socket/log workspace. Do not touch any other path or service.

## Restrictions

- Exactly one newly initialized disposable PostgreSQL 18.7 cluster. No second cluster, existing DB/service, guarded data, market data, credentials, production configuration or Production access/action.
- No `sudo`, root, package installation, service configuration, host-wide change or network listener. If any step unexpectedly requires privilege escalation, STOP and give the exact command and intended effect to the Owner; do not execute it or work around it.
- Do not modify the R57 F4 SQL source or its existing offline test; do not invoke F4; do not run the behavioral matrix, concurrency tests or other writers.
- Do not modify R50-C1, the accepted R55-C2-R1 clarification, the accepted R56-C1 proposal, R56 files, DECISION_LOG policy, production code/configuration or any prior evidence.
- Do not add a further DDL correction, reorder another object/fence, or weaken a failed load criterion. If the exact two-change fixture fails, preserve the failure and stop.
- No F1–F3/F5–F9 integration claims, complete-schema claim beyond the exact fixture loaded, restore-drain enforcement claim, deployment or Production-readiness conclusion.
- Do not infer or decide additional `op_result` API semantics.
- Do not publish private environment details or authentication material.
- Use only this task branch and existing Channel B conventions. Do not push to `main` or `development/v3-build`. Preserve all prior evidence and history.

## Expected deliverables

1. R56-C2-specific builder and generated corrected DDL fixture, plus a small execution wrapper if needed to preserve the DL-053 order. Add only the files needed for this bounded verification.
2. Safe evidence under `evidence/R56-C2/`: deterministic source comparison; exact, untruncated safe command/output records; version and configuration facts; source hashes; read-only function owner/attribute/configuration query results; and cleanup evidence.
3. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-C2-REPORT.md` based on `handoffs/templates/REPORT_TEMPLATE.md`, recording exact scope, all commands/results, deviations, defects, limitations and the actual cleanup outcome.

## Acceptance criteria

- Preflight confirms the exact baseline, DL-060 clarification, DL-061 proposal and R57 SQL blobs; mismatch causes a stop.
- The corrected fixture differs from the pinned normative DDL only by the exact narrow F01 move and exact F02 parentheses. No whole-fence move or other semantic/text change is present.
- Exactly one new disposable PostgreSQL 18.7 cluster is initialized and used; TCP is disabled and the test uses a private Unix socket. No existing service/database is accessed.
- The DL-053 grant is applied exactly once, after `rss_owner` exists and before the F4 writer is created as `rss_owner`.
- The corrected schema fixture and unchanged R57 F4 function load/create successfully. Function owner, SECURITY DEFINER flag, pinned `search_path`, `rss.writer_ctx=controlled` and caller privilege boundary are verified read-only.
- No F4 invocation, behavior matrix, concurrency test or other writer occurs.
- Exact safe command/output evidence, hashes, deterministic comparison and cleanup evidence are retained. Any privacy-sensitive output is not published; the limitation is explicit.
- The complete staged diff is read without truncation before every commit. Privacy checks are recorded accurately; no hook success is claimed unless its actual result is observed.
- No existing file/evidence is overwritten, no scope restriction is breached, and the Channel B report accurately distinguishes Claude-reported execution from independently retained evidence.
- ChatGPT independently reviews the complete diff, report and evidence before marking the task complete. A report alone is not completion.

## Required verification

- Verify task branch and exact source blobs before any local execution.
- Reconstruct the corrected fixture from the pinned source and compare it deterministically against the exact two accepted transformations.
- Verify PostgreSQL 18.7 version from both binary and the new cluster.
- Verify socket-only configuration and no TCP listener for the disposable cluster.
- Capture the bootstrap role and exact DL-053 grant sequence.
- Capture successful schema-load and F4 function-creation output without truncation.
- Run read-only catalog queries for function owner, SECURITY DEFINER, `proconfig`, and relevant EXECUTE/table privileges.
- Stop and verify only the disposable cluster; preserve cleanup output.
- If preflight or execution fails, stop at the narrowest safe point, preserve the evidence, and report PARTIAL or BLOCKED. Do not add unapproved DDL edits or weaken acceptance criteria.
