# V3-RESEARCH-ARCH-001-R35 — Coordinated PostgreSQL/artifact checkpoint and restore proof

**Task ID:** V3-RESEARCH-ARCH-001-R35  
**Date issued:** 2026-12-24  
**Issued by:** ChatGPT (prepared for explicit Owner authorization; NOT YET AUTHORIZED FOR EXECUTION)  
**Priority:** P0  
**Proposed execution branch:** `task/V3-RESEARCH-ARCH-001-R35-coordinated-checkpoint-restore`  
**Proposal base:** `9b20eb2a558c9edb82e84fdfff14e2a993081499`

## Authorization status — mandatory stop

This is a bounded task proposal only. **Claude MUST NOT begin Lab writes, initialize/connect to a disposable PostgreSQL cluster, create backups, perform restores or run any database command until the Owner explicitly approves this exact R35 scope.** DL-016 does not override this task-specific gate. Approval of R34/DL-039 does not authorize R35.

After explicit Owner approval, record the exact branch HEAD at execution start and proceed only within this task. If the Owner revises the scope, stop and obtain a revised task.

## Objective

Demonstrate on the actual R33 artifact-root filesystem that one synthetic PostgreSQL recovery anchor, one complete immutable artifact manifest/backup, and the DL-035 external append-only checkpoint-journal evidence can be bound to the same checkpoint; verify that incomplete or inconsistent states are never selectable, and restore/reconcile the complete checkpoint successfully.

This is an evidence-only proof of concept. It must build on R21's existing disposable checkpoint PoC and R34's target-volume publication evidence, testing only the material delta needed for the accepted DL-035/DL-037 and proposed R22-R1 contract. Do not repeat unrelated POSIX tests or build production infrastructure.

## Governing context

- Owner decisions: DL-033 (PostgreSQL direction), DL-035 (external append-only checkpoint journal is authoritative outside the PostgreSQL PITR boundary), DL-036 (coordinated recovery contract), DL-037 (four successful-checkpoint events, same-checkpoint retry identity, local latest-head anchor policy), DL-038 (R32 data volume and R33 artifact root).
- R20: §§6, 15, 18.2 — restore barrier, coordinated checkpoint binding and recoverability publication order.
- R22-R1: §§3–8, 10–11, 14 — three bound objects, consistent cut, event sequence, fencing, integrity, restore selection and remaining physical decisions. R22-R1 remains PROPOSED, not a complete physical implementation approval.
- R21 evidence: `reviews/V3-RESEARCH-ARCH-001-R21-POSIX-AND-CHECKPOINT-EVIDENCE.md`, especially §3 Phase 2. It already demonstrated a disposable PostgreSQL/artifact checkpoint and restore on the OS-volume scratch. R35 must run on the actual R33/R32 data-volume target and must test the external-journal authority and binding against DL-035/DL-037; do not claim R21's OS-volume run as data-volume evidence.
- R34 report/review: target-volume `renameat2(RENAME_NOREPLACE)`, fsync ordering and process-kill evidence are accepted with limitations. Reuse that evidence; do not rerun R34.
- R32 inventory: PostgreSQL 18.7 and the required PostgreSQL backup/restore binaries were reported present. Recheck exact tool presence/version read-only before any write; inventory alone is not test evidence.

## Owner-approved scope requested

After approval, the task permits exactly one isolated, synthetic, non-production proof of concept on the actual R33 artifact root:

- one uniquely named workspace beneath the root, mode `0700`;
- one disposable PostgreSQL 18 cluster and one disposable restore cluster, both wholly inside the workspace;
- one synthetic artifact set and its immutable manifest/backup;
- one test-only external journal fixture and one separate local latest-head commitment fixture, both outside PostgreSQL's data/PITR directory but inside the workspace;
- bounded failure-state checks and one complete restore/reconciliation run;
- cleanup leaving the artifact root empty.

The journal and anchor fixtures are **test harness representations only**. They do not select a production journal file format, storage backend, path, physical failure domain, cryptographic mechanism or implementation. "External" means outside the disposable PostgreSQL cluster/PITR restore boundary; it does not imply a second disk or host. The test does not claim host/device-loss protection.

## Preconditions — read-only, before the first write

1. Re-identify the exact R33 artifact root from the existing R33 task/report and host state; do not publish or reconstruct its private host path in repository text.
2. As the unprivileged Lab account, verify the root is a real directory, not a symlink; owner/group are the Lab account and primary group; mode is exactly `0700`; it is empty; and device/filesystem identity matches the R32 data volume and R33 report.
3. Record sanitized OS/kernel, filesystem/mount options and exact versions/availability of PostgreSQL 18.7 tools required for the proposed run: `initdb`, `pg_ctl`, `psql`, `pg_basebackup`, `pg_verifybackup`, `pg_controldata`, and any WAL inspection/archive tools actually used.
4. Confirm the test will use only a private Unix socket located inside the workspace, with PostgreSQL TCP listening disabled. Do not connect to, inspect or stop the pre-existing PostgreSQL service. Do not use a default `psql` connection target.
5. If any root identity, permissions, emptiness, tool or isolation precondition fails, stop before the first write. Do not inspect sibling directories or existing research data.

## Test design and required evidence

### A. Isolated disposable PostgreSQL and synthetic artifacts

1. Create exactly one workspace beneath the R33 root. Keep PGDATA, WAL archive, base backup, restore PGDATA, sockets, logs, scripts, manifests, journal fixtures, artifact payloads and backup copies inside it.
2. Initialize a new disposable PostgreSQL 18 cluster. Disable TCP listening; use a private Unix socket and unique test-only database/role. All DDL and SQL objects must exist only in this disposable cluster. Do not connect to any pre-existing database/service.
3. Create a small deterministic synthetic artifact set (suggested: 21 pre-checkpoint finalized references and 2 post-anchor references, to make the before/after cut observable). No market, guarded, credential, account or existing research data.
4. Store artifact identity, immutable generation, locator, digest and byte length in a test-only finalized-reference table. This is not a proposed Research State Store schema.
5. Verify every referenced object and produce a canonical test manifest containing the exact reference set, object identity, digest and length.

### B. Consistent checkpoint cut and database recovery anchor

1. Use a test-only barrier/lock that blocks finalization while the finalized-reference set and PostgreSQL recovery anchor are established. Drain/resolve in-flight writes; for this bounded test, no concurrent finalization may straddle the cut.
2. Establish and record an actual PostgreSQL recovery anchor/restore point that the disposable base-backup plus WAL archive can restore to. Record the exact backup-set identity and anchor/restore-point identity; do not substitute a wall-clock timestamp.
3. Ensure the manifest represents exactly the finalized-reference set at that anchor. After the barrier is released, add the two post-anchor synthetic references. They must not appear in the database restored to the checkpoint anchor.
4. Verify the PostgreSQL base backup using `pg_verifybackup` and verify the required WAL/archive material is present and usable for recovery to the named anchor.

### C. External checkpoint-journal fixture — test-only

1. Keep the fixture outside PGDATA and outside the PostgreSQL PITR backup/restore boundary, but inside the R35 workspace.
2. Exercise the minimum successful sequence from DL-037/R22-R1 §6:
   - `CHECKPOINT_PREPARING`;
   - `DATABASE_BACKUP_VERIFIED`;
   - `ARTIFACT_BACKUP_VERIFIED`;
   - `CHECKPOINT_RECOVERABLE`.
   The two side-verification events may occur in either order. The final event is the sole positive selector.
3. Bind every event to the same checkpoint ID, journal recovery epoch, fencing epoch, PostgreSQL cluster/backup identity and exact recovery anchor, artifact manifest identity/digest, artifact backup identity, and previous event/sequence identity as applicable.
4. Exercise same-operation/same-payload idempotent re-append and same operation identity with changed payload (must fail closed). Sequence must be strictly increasing in the test epoch.
5. Maintain a separate local latest-head commitment fixture, distinct from the journal file being checked, consistent with DL-037. Demonstrate that a journal prefix truncated behind that commitment is rejected. This is a same-workspace test of the accepted logical check, not an independent physical failure domain.
6. Do not infer a production journal layout or select Candidate C. Do not implement a reusable journal library, service, registry, adapter or persistent project mechanism.

### D. Incomplete and inconsistent checkpoint states

The selector must return **no recoverable checkpoint** for each of these bounded states:

1. manifest exists but PREPARING is absent;
2. PREPARING exists but neither backup side is verified;
3. only DATABASE_BACKUP_VERIFIED exists;
4. only ARTIFACT_BACKUP_VERIFIED exists;
5. both sides are verified but CHECKPOINT_RECOVERABLE is absent;
6. event bindings disagree on checkpoint ID, epoch/fence, anchor, manifest identity/digest or backup identity;
7. the journal is truncated or its head does not match the separate local head commitment;
8. the manifest or a required artifact is missing, truncated or digest/length-invalid.

Preserve each injected state and actual selector result in the report. Do not invent failure-event vocabulary; absence of the positive selector must remain sufficient to reject the checkpoint.

### E. Complete restore and reconciliation

1. Only after both backup sides are independently complete/verified and all bindings reconcile, append the final `CHECKPOINT_RECOVERABLE` event.
2. Select the checkpoint from the external journal fixture, not from a PostgreSQL row or artifact presence alone.
3. Restore the disposable PostgreSQL backup to the exact named recovery anchor using its WAL/archive material. Restore the artifact backup into a fresh workspace-local location.
4. Verify the restored database's finalized-reference set equals the manifest set exactly; post-anchor references must be absent.
5. Verify every manifest object exists in the restored artifact location and matches its digest and byte length. Verify that database backup identity, anchor, manifest and artifact backup identity all match the selected journal binding.
6. In a separate negative-control restore/reconciliation case, remove one synthetic object and corrupt another. Confirm only those affected references are marked `QUARANTINED` in the disposable restored database; no automatic invalidation, silent recomputation or modification of any project/live data.
7. Demonstrate that restoring PostgreSQL does not erase the external journal fixture and that the selector still requires journal-head/anchor verification before recovery is accepted.

## Restrictions

- No execution until explicit Owner approval of this exact R35 scope.
- Unprivileged Lab account only; no sudo, privilege escalation, package installation, service/configuration change or network access.
- All persistent test writes, generated files, backup products, scripts, traces and logs must remain inside the single R35 workspace beneath the R33 root. PostgreSQL may use ordinary kernel-managed ephemeral shared-memory resources; do not create persistent files outside the workspace. Keep sockets/logs/TMPDIR workspace-local. If PostgreSQL requires an uncontrolled persistent path outside the workspace, stop and report rather than improvise.
- No connection to or modification of the pre-existing PostgreSQL service or any existing database.
- No existing research data, market data, guarded data, credentials, secrets or production resources may be read or written.
- No DDL/schema change in the project Research State Store; disposable test-only DDL is permitted only inside the newly initialized throwaway cluster.
- No journal writer, adapter, production code, runtime integration, V2 migration, deployment or Production activity.
- No power-loss, host reboot, kernel crash, device reset, device-cache manipulation or hardware fault injection.
- No backup product, journal physical backend, physical journal placement, second failure domain, retention, RPO/RTO, schedule, operational policy or architecture is selected by this test.
- Do not claim that a process crash, successful `fsync`, `pg_verifybackup` or one disposable restore proves power-loss durability or production recoverability.

## Cleanup

1. Stop and reap only the two R35-owned PostgreSQL clusters and every R35 process.
2. Remove only the exact R35 workspace and its known generated names; no broad recursive deletion against any parent.
3. Verify both disposable clusters are stopped, no R35 process remains, the workspace is removed, and the R33 artifact root is empty with owner/group/mode unchanged.
4. If cleanup cannot be completed safely, stop and report exact R35-owned paths. Do not remove anything whose ownership by this run is uncertain.

## Expected deliverables

Exactly one new Channel B report:

`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R35-REPORT.md`

The report must include:
- explicit Owner authorization reference and exact execution-start HEAD;
- sanitized preconditions, target-volume identity comparison and tool versions;
- exact test-only cluster/backup/restore layout without private host paths;
- checkpoint cut, exact recovery anchor and backup-set identities;
- manifest identity/digest and artifact inventory count;
- journal event sequence, bindings, head-commitment checks and idempotency/fencing results;
- each injected incomplete/mismatched state and selector result;
- `pg_verifybackup`, WAL/archive and restore command outcomes;
- exact restored reference-set comparison and artifact digest/length verification;
- negative-control quarantine result;
- cleanup result, privacy scan and hook outcome;
- deviations, limitations, unexpected errors and remaining risks.

No other repository file is to be changed by Claude's execution. Do not commit the harness, test schema, journal fixture, artifacts, backup files or raw host outputs.

## Acceptance criteria

1. All target-root/tool/isolation preconditions pass before the first write.
2. Exactly one workspace is used; all persistent test data stays within it; cleanup leaves the R33 root empty.
3. A specific PostgreSQL recovery anchor is proven restorable from the disposable base backup and WAL/archive material.
4. The artifact manifest exactly represents the finalized-reference set at that anchor, with verified immutable object digests and lengths.
5. The external journal fixture is outside PGDATA/PITR and binds the exact checkpoint, anchor, manifest, database backup and artifact backup.
6. The four required events occur in the accepted order; RECOVERABLE is the only positive selector and is appended only after both sides and reconciliation pass.
7. Every incomplete/mismatched/truncated/corrupt state in section D is rejected fail-closed.
8. The complete restore reproduces the exact checkpoint reference set and all artifact bytes; post-anchor references are absent.
9. The missing/corrupt negative control quarantines only the affected synthetic references in the disposable restored database.
10. No existing service/database, research data, code, configuration, Lab installation or Production resource is changed.
11. Exactly one Channel B report is added relative to Claude's actual execution-start HEAD.
12. The report states actual results and records privacy scan/hook outcomes; no power-loss or production guarantee is claimed.

## Stop conditions

- Any explicit authorization gap, unexpected target-root state, tool gap, isolation leak, port/socket collision, failed backup verification, ambiguous anchor, journal binding mismatch, unexpected write outside the workspace or unsafe cleanup: stop the affected path, preserve evidence and report. Do not substitute an unapproved mechanism.
- If the exact PostgreSQL anchor cannot be restored or the manifest cannot be tied to the restored finalized-reference set, do not append/select CHECKPOINT_RECOVERABLE; report NOT VERIFIED/FAIL for that criterion.
- If any required check would need access beyond this task, stop and request a separately scoped Owner decision.

## Required verification

Before reporting completion, inspect the complete staged diff, run the repository privacy scan and required pre-commit hook without bypass, verify the exact one-file execution diff and re-read the final report from GitHub. ChatGPT will independently review the branch, report and evidence.

**Current disposition:** PROPOSED — WAITING FOR EXPLICIT OWNER AUTHORIZATION. No Lab/database/backup/restore action is authorized by publication of this proposal.
