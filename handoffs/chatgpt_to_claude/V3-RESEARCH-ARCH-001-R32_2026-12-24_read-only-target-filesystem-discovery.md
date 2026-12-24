# V3-RESEARCH-ARCH-001-R32 — Read-only target filesystem and backup-tooling discovery

**Task ID:** V3-RESEARCH-ARCH-001-R32  
**Date issued:** 2026-12-24  
**Issued by:** ChatGPT (within Owner-approved project scope)  
**Priority:** P0  
**Execution base:** `eaef26b083c9edecf45c2e3b8130ae321c94dad2`

## Objective

Establish read-only facts about the actual Ubuntu 26.04 LTS research host's intended artifact data filesystem and the backup/PITR tooling already available. Determine whether a fresh isolated scratch directory could safely be created on the actual target filesystem for a later Owner-authorized test; do not create it or write anything in this task.

## Context

- Canonical repository: `SpartanLarva/Pi-Shadow-V3`.
- Owner-approved topology: one computer hosts the research system; bots run on a separate computer.
- PostgreSQL is the selected Research State Store engine (DL-033); immutable derived artifacts are separately managed files.
- R18 is Owner-accepted (DL-034); R20 physical rules are Owner-accepted with conditions (DL-036).
- DL-035 selects the external append-only checkpoint journal as the logical authority outside PostgreSQL PITR.
- DL-037 records the Owner's approval of the ATTEMPT, four-event checkpoint, retry, orphan, fairness and local head-anchor policy package.
- R21 tested POSIX publication on the system volume, not the artifact data-volume device. Data-volume device behavior remains NOT VERIFIED.
- R22-R1 §14 keeps exact physical journal placement, independent head-anchor/backup target, PostgreSQL backup/PITR tooling and the target-volume evidence as open implementation gates.
- Claude has Lab access. This task is strictly read-only; prior scratch-test permissions do not authorize writes under this task.

## Scope

### Phase 0 — identify the actual target filesystem (read-only)

1. Confirm the Lab host OS release and kernel version from direct system metadata.
2. Identify the actual mounted filesystem intended for the Research State Store's immutable artifact files. Do not assume the intended data volume from earlier reports.
3. Record sanitized facts only: filesystem type, mount options, source/device class, filesystem/device identity sufficient to compare staging and final placement, capacity/free-space figures, and whether the candidate location is a local block filesystem or another storage type.
4. Establish whether staging and final publication paths could reside on the same filesystem.
5. Inspect only directory metadata and access permissions needed to determine whether a new isolated scratch directory could be created safely by the unprivileged Lab user. Do not list or inspect existing data contents.
6. If the intended artifact location cannot be unambiguously identified, report the exact ambiguity in sanitized terms and stop. Do not infer the target from the system volume.

### Phase 1 — installed backup/PITR and test-tool inventory (read-only)

1. Inventory already-installed PostgreSQL server/client and backup/recovery tools relevant to the selected PostgreSQL version, including available equivalents for base backup, WAL archiving/inspection and backup verification.
2. Record tool versions and availability. Do not connect to any existing database or service.
3. Inventory already-installed filesystem and diagnostic tools relevant to no-overwrite publication, fsync, mount/device inspection and controlled process interruption.
4. Identify whether the existing toolset appears sufficient for a disposable coordinated PostgreSQL + artifact backup/restore proof of concept, without running it.
5. Do not install packages, start services, create clusters, invoke backup commands against existing data, or alter configuration.

## Restrictions

- **Read-only task. No writes of any kind to Lab.**
- Do not create a scratch directory, test file, temporary cluster, backup, snapshot or journal.
- Do not write to the artifact data volume or any existing data/project directory.
- Do not connect to, inspect or modify an existing PostgreSQL database/service.
- No sudo/root, package installation, service start/stop, configuration change or network access.
- No POSIX publication test, fsync test, crash test, power-loss test or backup/restore test in this task.
- No DDL, schema, adapter, journal writer, runtime integration, V2 migration or Production action.
- Do not expose private hostnames, usernames, internal addresses, mount source paths, device paths, private directory paths, credentials or raw environment dumps in the public report. Use neutral placeholders and sanitized device/filesystem descriptions.
- Do not select the physical journal format, storage backend, retention period, backup product, RPO/RTO or deployment profile.
- If a safe target-volume scratch location is unavailable or uncertain, report that plainly. Do not improvise or use an existing directory.

## Expected deliverable

Exactly one new Channel B report:

`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R32-REPORT.md`

The report must include:
- actual OS/kernel and sanitized target filesystem facts;
- evidence that the identified filesystem is the intended artifact target, or an explicit NOT VERIFIED result;
- same-filesystem staging/final feasibility;
- whether an isolated scratch directory can safely be created later without overwriting existing data (metadata/permission assessment only);
- installed backup/PITR and filesystem-test tools with versions;
- PASS / NOT VERIFIED / BLOCKED per item;
- a clear statement that no writes, tests, DB connections, package changes or service operations occurred.

Do not publish raw command output containing private infrastructure identifiers.

## Acceptance criteria

1. The actual intended artifact filesystem is identified from direct read-only evidence, or its identity is explicitly marked NOT VERIFIED.
2. The system volume is not substituted for the data volume.
3. Filesystem type, mount semantics and same-filesystem staging/final feasibility are reported without exposing private paths or device identifiers.
4. Scratch-directory feasibility is assessed without creating the directory.
5. Backup/PITR and relevant test-tool availability is inventoried without invoking tools against existing data.
6. Exactly one sanitized Channel B report is added; no other path is changed by Claude's execution.
7. No Lab writes, DB connections, package/service/configuration changes, or Production activity occur.

## Required verification

- Record read-only commands, tool versions, exit status and concise sanitized observations.
- Verify that all executed commands are observational and do not create or modify files.
- Run a privacy scan on the report and inspect the complete staged diff.
- Report all NOT VERIFIED/BLOCKED items explicitly; do not claim POSIX or backup/restore guarantees from inventory alone.
