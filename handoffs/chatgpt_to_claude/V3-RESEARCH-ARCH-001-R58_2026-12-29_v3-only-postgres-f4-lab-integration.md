# V3-RESEARCH-ARCH-001-R58 — First persistent V3-only PostgreSQL/F4 Lab integration

**Task ID:** V3-RESEARCH-ARCH-001-R58  
**Date issued:** 2026-12-29  
**Issued by:** ChatGPT (within the Owner's explicit integration authorization, recorded as DL-062)  
**Priority:** P0  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R58-v3-lab-f4-integration`  
**Task-issuance branch HEAD:** `549537b4d0630c14b2856d0ff0de4157ce69f72b`. Claude must verify and record the actual remote execution-start HEAD immediately before any host action.

## Objective

Move the accepted F4 vertical slice from disposable-fixture verification into a persistent, isolated, V3-only PostgreSQL 18.7 Lab cluster on the dedicated V3 data volume. Install the exact accepted F4 DDL and current R57-corrected F4 source, then run the existing synthetic R56 behavior/guard/concurrency harness against that exact installation.

This is the first V3 Lab integration slice, not a claim that the full Research State Store or V3 system is integrated.

## Owner authorization and governing boundaries

The Owner explicitly authorized V3-only integration on 2026-12-29 (“да разрешавам интеграцията”). DL-062 records this bounded first slice.

Governing sources:
- DL-053: exact cluster-level bootstrap grant and creation order.
- DL-058: Owner-approved R50-C1 F4 specification baseline, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`.
- DL-060: accepted R55-C2-R1 clarification, blob `aa18e0b0ead23dc5264064fef6c0684be90bf619`.
- DL-061: accepted R56-C1 DDL errata, proposal blob `7c601dc4570cbf35a7ed01d72b0acbc0cbee8d70`.
- R57 current F4 source: `sql/rss_transition_artifact_attempt.sql`, blob `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c`.
- R57 offline test: `sql/test_rss_transition_artifact_attempt.py`, blob `547b5d9d5a60b6e41da056b916ff20c8f2ce03a2`.
- Exact corrected DDL fixture from R56-C2:
  - `sql/r56c2_f4_fixture_a_roles_schema.sql`, blob `c3f833d2489752a9c295fcb55e1591ccbe42c0ec`
  - `sql/r56c2_f4_fixture_b_tables_functions.sql`, blob `39d43406e6f38e826327f1badd3184533402f286`
  - `sql/r56c2_f4_fixture_c_grants.sql`, blob `68e4d234a213699701327270c081d47151d0515e`
- Existing synthetic helpers and behavior harness:
  - `sql/r56_f4_fixture_3_helpers.sql`, blob `7b7bb18d19bd2a28168ee2248b85a4fdbbd0c6b2`
  - `sql/r56_f4_pg_lab_harness.py`, blob `7b91370585cf6b332db6275839308f58cff06926`
- R56-C2 installation report/review and R57 independent review are in the state-synchronized branch.

## Scope

### A. Read-only preflight — before any host write

1. Verify the dedicated V3 data-volume mount by read-only metadata and compare its device/filesystem identity with the R32/R33/R34/R35 evidence. Do not publish the real mount path, device IDs, filesystem IDs, host or account names.
2. Use a new PGDATA parent directory named `pi-shadow-v3-postgres` at the root of that dedicated data volume. It must be separate from the existing `pi-shadow-v3-artifacts` root. Do not use the artifact root as PGDATA.
3. Before creating anything, check only the exact proposed directory path:
   - If it already exists, do not reuse, inspect its contents or alter it. Stop and report.
   - If the parent/mount is not the expected data volume, stop and report.
   - If the unprivileged Lab account cannot create the new directory, stop before writes and provide the exact command and intended effect to the Owner through the conversation. **Do not run sudo/root, request privilege escalation, or use another location as a workaround.**
4. Verify PostgreSQL 18.7 binaries already installed. No packages, service files, systemd units, host configuration, or existing PostgreSQL service may be changed or contacted.
5. Check the chosen Unix-socket port is not already in use. Use a socket-only cluster with `listen_addresses=''`, socket directory mode `0700`, and no TCP listener.

### B. Create the persistent V3-only cluster

Proceed only if all preflight conditions pass.

1. Create the new `pi-shadow-v3-postgres` parent as the unprivileged Lab account, mode `0700`. Use a child `pgdata` directory for PGDATA and a separate `socket` directory, both mode `0700`.
2. Initialize exactly one new PostgreSQL 18.7 cluster there. Do not connect to, inspect, stop, reconfigure or otherwise touch the existing PostgreSQL service.
3. Start it manually with `pg_ctl` only; no systemd service or autostart. Disable TCP listening. Use a unique local socket port and explicit socket path on every client call.
4. Create one V3-only database named `pi_shadow_v3_f4_lab`. If that database name or any target resource unexpectedly exists in the new cluster, stop and report rather than overwrite.
5. Keep the PGDATA persistent. At task end, stop only this new cluster and verify its postmaster is gone. Do not delete the cluster or its directory.

### C. Install only the accepted F4 vertical slice

1. Verify the exact fixture/source blobs listed above before use.
2. Load in the DL-053 order:
   - fixture A: roles, schema, domains and result type; it creates `rss_owner` and other NOLOGIN roles and establishes schema ownership;
   - as bootstrap superuser, in its own session and after `rss_owner` exists, execute exactly once:
     `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;`
   - fixture B as `rss_owner`;
   - current R57 F4 function source as `rss_owner`;
   - fixture C grants.
3. Load the R56 test-only helper file into the dedicated test database. It creates only the `r56t` synthetic helper schema and uses synthetic values.
4. Do not load any R37–R39 proposed full Research State Store DDL. Do not add F1–F3/F5 or any other writer, journal, adapter, broker, worker, pipeline, runtime component or additional schema. The three fixture files plus this F4 function and the `r56t` test helper are the entire authorized database scope.
5. Do not use `sql/r56c2_run.sh` unchanged: it creates and removes a disposable cluster and does not propagate a catalog-check failure. Run the required steps explicitly with failure propagation (`ON_ERROR_STOP` and checked exit statuses), or use a local ephemeral wrapper that is not committed. Do not modify the existing R56 harness or DDL fixtures.

### D. Verify the integrated F4 slice

1. Run the read-only catalog checks from `sql/r56c2_catalog_checks.sql` and independently check each command's exit status. Confirm:
   - PostgreSQL 18.7 and socket-only configuration;
   - function owner `rss_owner`, SECURITY DEFINER, exact `search_path` and `rss.writer_ctx=controlled`;
   - EXECUTE for `rss_writer`, none for PUBLIC;
   - no direct table privileges for `rss_writer`;
   - role login/superuser flags and the exact DL-053 parameter ACL.
2. Run the existing `sql/r56_f4_pg_lab_harness.py` against this database with the existing `r56t` helpers. It is synthetic-only and exercises the R1–R9 matrix, privilege boundaries, guards/deferred constraints and concurrency/lock-ordering cases. Expected baseline is 88 checks; record the actual total and every failure. Do not claim 88/88 unless the harness itself reports it and exits 0.
3. Capture stdout, stderr, per-command exit statuses and the harness JSON output. Retain the raw host outputs locally with SHA-256 hashes; commit only a sanitized evidence record that obeys the public-repository restrictions. Do not label a transcription “verbatim”. Never publish internal paths, host/account names, addresses or secrets.
4. The harness leaves synthetic test rows in the dedicated `pi_shadow_v3_f4_lab` database. This is acceptable: the database is explicitly test-only and contains no real/guarded/market data. Do not run broad cleanup or drop/truncate tables. Preserve any failure state and evidence.
5. The harness contains a historical comment about the former absence of an `is_current` re-read. Do not alter the harness in this task; report the stale comment as non-functional documentation if still present.

## Restrictions

- No V2 resource, code, database, service, directory or data may be read, written, stopped, changed or used.
- No connection to or modification of the existing PostgreSQL service.
- No sudo/root, packages, systemd/service registration, host configuration, TCP listener or privileged workaround.
- No raw market data, guarded data, credentials, private paths or internal host/account names in public GitHub artifacts.
- No unapproved R37–R39 schema, other writer, journal, adapter, broker, worker, pipeline or broader runtime integration.
- No deployment, Production action, production configuration or Human Approval action.
- Do not delete or recreate pre-existing resources. Do not delete the new persistent cluster. If the task fails after creating it, preserve the failed state and evidence; do not silently rebuild.
- Do not change `main` or `development/v3-build`, open a PR, or update state documents. ChatGPT owns independent review and state synchronization.
- Preserve the full failure evidence. Report only tests actually run and observed.

## Required verification and evidence

1. Record execution-start HEAD and verify all pinned source blobs.
2. Record preflight facts and explicit no-touch boundaries.
3. Record the exact PGDATA/socket setup, PostgreSQL version, database name, startup options and per-command exit statuses (sanitized for public publication).
4. Record the exact DDL load sequence and catalog results.
5. Record the R56 harness output, total/passed/failed checks, exit status, and raw-output SHA-256 values.
6. Verify only the newly created V3 cluster was stopped; verify PGDATA remains present and persistent; verify the existing PostgreSQL service remained untouched.
7. Compare the complete task delta with execution-start HEAD. The only expected repository additions are one Channel B report and sanitized evidence files for R58; no source or existing fixture modifications.
8. Inspect the complete staged diff before each commit; run the applicable public-repository/privacy check and record exact results. Do not claim an unobservable hook passed.

## Expected deliverables

- A persistent V3-only PostgreSQL 18.7 cluster and database containing only the accepted F4 vertical slice and synthetic test helpers, left stopped at task end.
- Sanitized R58 evidence files under `evidence/R58/` with raw-output hashes and no private paths/identifiers.
- One append-only Channel B report at `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-REPORT.md`.
- Push this task branch for independent review.
- No state-document or decision-log edits by Claude.

## Acceptance criteria

1. The new PGDATA directory is on the dedicated V3 data volume, separate from the artifact root, and is owned by the unprivileged Lab account with mode `0700`.
2. Exactly one new PostgreSQL 18.7 cluster is initialized and used; the existing PostgreSQL service and all V2 resources remain untouched.
3. The exact DL-058/DL-060/DL-061 F4 DDL and R57 source load in DL-053 order without additional DDL edits.
4. Read-only catalog checks establish the approved owner/definer/configuration/grant boundaries.
5. The existing R56 harness executes against this exact installed source and reports its actual result (target 88/88); failures are preserved and disclosed.
6. The persistent cluster is stopped at task end but its PGDATA remains intact.
7. No unapproved schema/writer/runtime/Production work or privileged operation occurs.
8. The task delta, evidence hashes, full diff, privacy check and limitations are independently reviewable.

## Stop conditions

Stop before the first write if the target path is not unambiguously the dedicated V3 data volume, the proposed PGDATA parent already exists, the unprivileged Lab account lacks permission to create it, PostgreSQL 18.7 binaries are unavailable, or socket-only isolation cannot be guaranteed. Do not use sudo/root or a different storage location to work around a blocker. If any source blob differs, stop before loading and report the discrepancy.

