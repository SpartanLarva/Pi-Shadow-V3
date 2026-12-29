# V3-RESEARCH-ARCH-001-R58-R1 — Same-cluster F4 harness evidence re-verification

**Task ID:** V3-RESEARCH-ARCH-001-R58-R1  
**Date issued:** 2026-12-29  
**Issued by:** ChatGPT (within DL-062 Owner authorization)  
**Priority:** P0  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R58-R1-harness-evidence-reverification`  
**Task-issuance HEAD:** `b6415c4ff60ac4f9bd971527588e02ae98a1c0eb`

## Objective

Close the specific evidence-provenance gap identified by the independent R58 review. Re-run the existing, unchanged R56 synthetic F4 harness against the **same already-created persistent V3-only PostgreSQL cluster and database**. Capture this invocation's actual stdout, stderr, exit status and results JSON as newly generated, run-bound evidence.

This is evidence re-verification only. It is not a second integration or a new cluster build.

## Owner authorization and governing boundaries

DL-062 authorizes the first V3-only F4 Lab integration and synthetic behavioral/guard/concurrency verification. This task is strictly within that same authorized F4 slice and uses the same existing persistent cluster. It does not expand the authorization.

Governing artifacts:
- Original R58 task: `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R58_2026-12-29_v3-only-postgres-f4-lab-integration.md`
- Original R58 report and evidence, preserved unchanged:
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-REPORT.md` (historical BLOCKED report)
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-REPORT-1.md`
  - `evidence/R58/R58_environment_and_load.txt`
  - `evidence/R58/R58_harness_stdout.txt`
- Independent review: `reviews/V3-RESEARCH-ARCH-001-R58-INDEPENDENT-REVIEW.md`, carried into this branch unchanged.
- Exact harness: `sql/r56_f4_pg_lab_harness.py`, blob `7b91370585cf6b332db6275839308f58cff06926`.
- Exact helper: `sql/r56_f4_fixture_3_helpers.sql`, blob `7b7bb18d19bd2a28168ee2248b85a4fdbbd0c6b2`.
- Exact catalog-check SQL: `sql/r56c2_catalog_checks.sql`, blob `a5a651f2a6fe658c7a3e5585b9ef34aafda9e301`.
- Original R58 follow-up report claims a persistent cluster at the dedicated V3 data-volume path, database `pi_shadow_v3_f4_lab`, PostgreSQL 18.7, Unix socket port 55433. Confirm these exact facts read-only before acting; do not assume them if host state differs.

## Independent-review finding to correct

The R58 published stdout file has blob SHA `8c73ae5bd3e7d488be015d60ba4bb2fc88665886`, exactly the same as the prior R56 stdout file. The R58 report says its published copy was copied from the R56 stored file after a hash comparison. Therefore the published file does not independently establish that the R58 invocation produced the displayed output. The R58 report also records the results JSON only by hash, not as a run-bound published artifact.

Do not reuse, copy, rename or cite the prior R56 or R58 stdout file as output from this new run.

## Scope and procedure

### A. Read-only preflight

1. Record the actual execution-start branch HEAD before host action.
2. Verify the three pinned blobs above from the task branch.
3. On the Lab host, inspect only the exact existing R58 PGDATA/socket paths and the exact database/cluster identity needed to establish that this is the same persistent V3 cluster:
   - verify PGDATA exists and is not a symlink;
   - verify its owner/mode and that it is on the dedicated V3 data volume, separate from the artifact root;
   - verify `PG_VERSION` is 18;
   - verify the cluster is stopped before start;
   - verify the expected socket path/port is not occupied by another process.
4. Do not list unrelated directories, inspect or contact the host's separate PostgreSQL service, or inspect/use any V2 resource.
5. If the existing PGDATA is missing, ambiguous, not on the expected data volume, unexpectedly active, or cannot be safely identified, stop and report. Do not initialize a replacement cluster or use a different path.

### B. Start only the existing cluster

1. Start the same cluster manually using its existing PGDATA, Unix socket directory and port 55433.
2. Preserve socket-only isolation: `listen_addresses=''`, socket permissions 0700, zero TCP listeners.
3. Do not run `initdb`, create a database, reload any DDL, change any schema/role/grant/function, alter server configuration, register a service, or change any other host setting.

### C. Fresh, run-bound capture

1. Verify the harness/helper/catalog SQL blobs match the pins above. Run the existing harness unchanged with `python3 -I` against `pi_shadow_v3_f4_lab`.
2. Before execution, create a **new, previously nonexistent** R58-R1 output directory/files in the existing Lab account's work area. Never use a prior R56/R58 output file as an input or template.
3. Capture directly from the actual process:
   - exact command and sanitized environment (no private paths, host/account identifiers or secrets);
   - UTC start and end timestamps;
   - stdout redirected directly from this invocation to a new raw file;
   - stderr redirected directly from this invocation to a new raw file;
   - exact process exit status;
   - the results JSON produced by this invocation via the harness's `R56_OUT` parameter.
4. Immediately compute and record SHA-256 for each raw file. Keep the raw host files in the new R58-R1 output directory. Do not normalize, trim or transform the raw files before hashing.
5. If raw stdout happens to be byte-identical to R56/R58 prior stdout, preserve it as a new raw capture and explain the identical result. The run-bound command/timestamp/exit-status record and new JSON file must still independently establish that the process ran. Do not copy the old file.
6. Verify JSON parses, has the same number of entries as the harness summary, and count actual passed/failed results. Record the exact totals; do not assume 88.
7. Do not clean up synthetic rows. The harness is designed to seed additional synthetic rows; preserve all existing evidence and database state.

### D. Catalog re-verification and stop

1. Run `sql/r56c2_catalog_checks.sql` read-only, with independent checked exit status. Capture stdout/stderr directly to new R58-R1 files and hash them.
2. Record function owner, SECURITY DEFINER, exact `proconfig`, EXECUTE privileges, rss_writer table privileges, role flags, and parameter ACL. Do not infer the origin of the two pre-existing `bsu` ACL rows.
3. Verify zero TCP listeners.
4. Stop only the same R58 cluster with `pg_ctl stop -m fast -w`; capture output, stderr and exit status. Verify its postmaster is gone and the same PGDATA remains present with `PG_VERSION`.
5. Do not stop or contact any other service.

## Restrictions

- No new cluster, database, PGDATA directory, socket directory, DDL load, schema change, role/grant/function change, source edit, harness edit or helper edit.
- No R56/R58 old output copied, reused or relabeled as R58-R1 output.
- No sudo/root, packages, systemd, host configuration, TCP listener or privileged workaround.
- No V2 resource, existing PostgreSQL service, guarded/raw/market data or unrelated path may be touched.
- No cleanup/drop/truncate of synthetic data or evidence.
- No deployment, Production action, production configuration or Human Approval action.
- Do not modify the original R58 files, R58 branch, `main`, `development/v3-build`, `NEXT_ACTIONS.md`, `CURRENT_STATE.md` or `DECISION_LOG.md`. ChatGPT owns independent review and state synchronization.
- If a command fails, preserve the failure output and stop safely. Do not silently retry with a new cluster or path.

## Deliverables

Add only:
- `evidence/R58-R1/` sanitized run-bound transcript/summary and hashes for each raw host capture;
- one append-only Channel B report `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-R1-REPORT.md`.

Keep the raw files and results JSON on the Lab host. The public evidence must distinguish raw process captures from any sanitized or hand-assembled summary. Include the exact command, timestamps, exit status, raw hashes, JSON counts, catalog results, stop/persistence result and limitations.

Before commit, inspect the complete staged diff without truncation. Run the public-repository/privacy check and record the actual result. Do not claim a hook passed without observable evidence. Push this task branch for independent review.

## Acceptance criteria

1. The same existing R58 cluster/database is unambiguously identified and used; no replacement or new cluster.
2. The exact pinned harness/helper/catalog SQL are unchanged and verified.
3. The harness is executed afresh against the persistent F4 database, with the actual stdout, stderr, exit status and JSON captured from this invocation.
4. The JSON is parsed and reconciled with the harness summary; actual pass/fail counts are reported.
5. Read-only catalog checks succeed with checked exit status and expected access boundaries.
6. The same cluster is stopped; PGDATA remains persistent; no other service or V2 resource is touched.
7. New raw evidence hashes and run-bound metadata establish provenance. No prior output is copied or reused.
8. The task delta contains only the new evidence directory and one report; all source, database schema and state docs remain unchanged.

