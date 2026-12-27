# V3-RESEARCH-ARCH-001-R51 — DL-053 installation-sequence Lab verification

**Task ID:** V3-RESEARCH-ARCH-001-R51  
**Date issued:** 2026-12-27  
**Issued by:** ChatGPT (within the Owner's explicit authorization in the current conversation)  
**Priority:** P0

## Objective

Verify the DL-053 installation sequence on one newly initialized, disposable PostgreSQL cluster in Lab: create the test-only role/schema prerequisites, apply the exact parameter SET grant as the bootstrap superuser after rss_owner exists, create the unchanged R48 F4 writer function as rss_owner, and run the two read-only privilege/ACL queries specified in R50-C1 §7.4a.

This is a narrowly scoped installation-sequence verification, not a repeat of R49's behavioral matrix or concurrency testing.

## Context and authority

- Canonical repository: SpartanLarva/Pi-Shadow-V3.
- Task branch base: 6db3dc88aa28327fb1a2211b4b60d60347ce8f04, the verified HEAD of task/V3-RESEARCH-ARCH-001-R50-C1-carry-forward-F1-corrections immediately before this task branch was created.
- Owner authorization: explicit approval in the 2026-12-27 ChatGPT conversation for this separate, bounded disposable-cluster Lab check.
- Governing decision: DL-053 in DECISION_LOG.md. It authorizes only the statement below at cluster scope, once per applicable cluster, after the role exists and before rss_owner creates SECURITY DEFINER writer functions carrying SET rss.writer_ctx = 'controlled'.
- Exact grant:
  GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;
- Normative installation sequence: reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md, especially §§4, 7.4a, 9.2a, 10 and 12.B.
- Exact SQL under test: sql/rss_transition_artifact_attempt.sql, blob 2871feffccf6280d11dfaaa935e536977d56e62b. It must remain byte-for-byte unchanged.
- The two exact read-only queries are in R50-C1 §7.4a:
  SELECT pg_catalog.has_parameter_privilege('rss_owner', 'rss.writer_ctx', 'SET');
  SELECT parname, paracl FROM pg_catalog.pg_parameter_acl WHERE parname = 'rss.writer_ctx';
- R49 precedent: task branch task/V3-RESEARCH-ARCH-001-R49-f4-postgresql-lab-verification, report commit b48f088425a039bff22684f0908ae82332997b45. Its unchanged test-only fixtures are available at that commit:
  - sql/r49_f4_fixture_1_schema.sql, blob 838ff80842b6eb66f73ee8a8e95edca6bb5a7e5a;
  - sql/r49_f4_fixture_2_guards.sql, blob 5cb05330a2426fdf1eb7467b800e84ab8c8e3441.
  Reuse these files unchanged where needed; obtain them with git show b48f088425a039bff22684f0908ae82332997b45:<path>. Do not copy their contents into new committed files. R49 report §§3–5 and 10 describe their derivation and the previously observed pre-grant failure.
- R49's disposable-cluster authorization ended with R49. This R51 task is the new, separate authorization; it does not extend to any other cluster or work.

## Scope

1. Perform a read-only preflight to establish that the Lab environment and already-installed PostgreSQL tools are available.
2. Create exactly one fresh disposable PostgreSQL cluster in a newly created, uniquely named scratch directory owned by the current Lab user. Use a private Unix socket directory and disable TCP listening.
3. Build only the test fixture required for the exact F4 function DDL. Prefer the two unchanged R49 fixture files cited above; do not invent or silently simplify contract objects.
4. Execute the installation sequence in this exact order:
   1. Create the disposable database and apply the test-only role/schema fixture so that rss_owner exists as NOLOGIN, non-superuser.
   2. As the cluster bootstrap superuser, execute exactly:
      GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;
      Do this after rss_owner exists and before the F4 function is created. Do not apply a second parameter grant or any other parameter privilege.
   3. In a session where SET ROLE rss_owner has taken effect, execute the committed sql/rss_transition_artifact_attempt.sql unchanged. The only writer function created in this task is this F4 function.
   4. Return to the bootstrap-superuser role and execute the two read-only queries above, recording their exact sanitized outputs.
5. Stop and clean up only the cluster and scratch directory created by this task, after proving the task-created processes and sockets are gone and that the directory contains no pre-existing material.

## Restrictions

- No connection to, inspection of, enumeration of, stop/restart of, or modification to any existing database, PostgreSQL service, cluster, socket or data directory. Use only the fresh cluster created by this task.
- No existing project database, guarded data, market data, user data, V2 data, credentials or private data.
- No package installation, binary download, system configuration change, persistent service, TCP listening or network exposure.
- **No sudo, root execution, privilege escalation or workaround.** If any step unexpectedly requires sudo, stop before executing it and report the exact command and its intended effect for the Owner to run. Resume only after the Owner reports the command result. This instruction is mandatory and is not waived by the task authorization.
- No changes to R48 SQL, R47-C2/R50-C1 design text, DECISION_LOG.md, accepted decisions, existing database grants, main or development/v3-build.
- No schema/bootstrap/migration of the real Research State Store. All DDL is disposable test fixture only.
- No execution of the F4 function, repeat of the R49 R1–R9 behavior matrix, concurrency tests, creation of F1–F3 or F5–F9 writers, or testing of any other writer. These are outside this task.
- No additional grants to PUBLIC, rss_writer or any other role; no ALTER SYSTEM, WITH GRANT OPTION, or privilege on any other parameter.
- No overwriting earlier handoffs or reports. Do not modify state documents; ChatGPT will independently review the report and synchronize state.
- If Lab is unavailable, the scratch path cannot be proven new and user-writable, required binaries are absent, the fixture cannot be derived faithfully, or any step requires an unapproved assumption, stop and report BLOCKED / NOT VERIFIED. Do not substitute another environment.

## Expected deliverables

1. One Channel B report: handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R51-REPORT.md.
2. Exact parent/base and task-branch commit evidence; changed paths; complete staged-diff review and public-repository privacy check.
3. Sanitized evidence of the actual order: role/schema fixture completion; bootstrap-superuser grant execution; F4 function creation while rss_owner is the effective role; and both query outputs.
4. PostgreSQL version, exact cluster initialization/start/stop commands, command exit statuses, all failures/aborted runs, and cleanup result.
5. Explicit statement that no F4 function invocation, behavior matrix, concurrency test, existing DB/service access, sudo/root, Production action or source/decision change occurred.
6. If blocked, a precise blocker and the next action needed to unblock it. Do not claim completion or infer results.

## Acceptance criteria

- The target is a genuinely new disposable cluster, isolated by a new scratch directory, private Unix socket and disabled TCP listening.
- rss_owner exists before the grant and is NOLOGIN/non-superuser.
- The exact DL-053 grant is executed by the bootstrap superuser after role creation and before F4 function creation.
- The exact committed R48 F4 SQL is created successfully with rss_owner as the effective role; its source blob remains unchanged.
- Query 1 returns true.
- Query 2 returns the rss.writer_ctx ACL row, and its actual ACL output is consistent with the DL-053 boundary: only rss_owner has SET, with no grant option, granted by the bootstrap superuser. Report the literal sanitized output; do not infer unreturned values for PUBLIC or rss_writer.
- No other writer function is created and the F4 function is not invoked.
- The disposable cluster is stopped and task-created processes/sockets are absent; scratch cleanup or retention is evidenced.
- All restrictions above are observed and every check is reported with its actual result.

## Required verification

- Immediately before execution, verify the R51 task branch base and current HEAD; stop if unexpected concurrent changes are present.
- Verify the two R49 fixture blobs against the exact cited hashes before reusing them.
- Record the effective role context used for the grant and the function DDL through the actual commands and their results.
- Run the two read-only SQL queries exactly as written, without changing their predicates or adding assumptions about roles not returned by the query.
- Preserve all failed attempts in the report. Review the complete staged diff and run the repository privacy checks before every commit.
- Commit and push only this R51 task branch. Do not open a PR, merge, or publish to main or development/v3-build. Never force-push.
