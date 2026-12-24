# V3-RESEARCH-ARCH-001-R33 — Provision the approved artifact root on the data volume

**Task ID:** V3-RESEARCH-ARCH-001-R33  
**Date issued:** 2026-12-24  
**Issued by:** ChatGPT (within explicit Owner approval)  
**Priority:** P0  
**Execution base:** `e05bcbf046400c17b0fec45198f2bbd6eb75660c`

## Objective

Provision exactly one new, empty, isolated directory on the Owner-approved data volume for the V3 immutable artifact store, with ownership and permissions that allow the unprivileged Lab account to use it. Verify the directory is on the data volume identified in R32, is empty, and is accessible to the Lab account.

This is a narrowly authorized non-production host write. It does not authorize filesystem tests, artifact writes, database activity or any implementation work.

## Owner authorization

On 2026-12-24 the Owner explicitly approved:
- the existing separate data volume (the second local NVMe/ext4 volume identified in R32) as the target filesystem for V3 artifacts; and
- preparation of a new empty isolated directory with permissions for the unprivileged Lab user.

This approval is recorded as DL-038. It supersedes only the previously open target-volume question. It does not establish POSIX durability, power-loss protection, backup/restore correctness or a production backend.

## Context

- R32 report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R32-REPORT.md`.
- R32 independent review: `reviews/V3-RESEARCH-ARCH-001-R32-INDEPENDENT-REVIEW.md`.
- R32 identified two separate local NVMe/ext4 filesystems. The intended artifact directory was then NOT VERIFIED.
- The data-volume mount root was not writable by the Lab account; other existing directories were deliberately not inspected.
- R20 §§13, 15 and 18 require target-filesystem evidence before relying on POSIX publication semantics.
- Do not use the OS volume or an existing research-data directory as a substitute.

## Scope

1. Re-identify the R32 data volume using read-only mount/device metadata. Confirm it remains the same separate local ext4 filesystem and is mounted read-write. Do not publish mount paths, device paths, filesystem UUIDs, hostnames or account names.
2. Use exactly one new top-level directory beneath that data-volume mount, with the fixed logical directory name `pi-shadow-v3-artifacts`.
3. Before creation, check only whether that exact target path already exists. Do not list or inspect sibling directories or existing data.
4. If the exact target does not exist, create it and set:
   - owner: the existing unprivileged Lab account;
   - group: that account's primary group;
   - mode: `0700` (owner-only access).
5. If the Lab account cannot create the directory because the mount root is not writable, the task explicitly authorizes narrowly scoped privilege use solely for creating this one directory and assigning its owner, primary group and mode. Use the least-privileged available mechanism. Do not change permissions, ownership or mount settings on the parent or any other path.
6. Verify after creation:
   - the directory resolves to the R32 data-volume filesystem (same filesystem identity/device as the data-volume mount);
   - owner and group are the Lab account and its primary group;
   - mode is exactly `0700`;
   - the directory is empty;
   - the Lab account can traverse, create and remove a uniquely named disposable probe *inside this new directory only*, then verify the probe is absent and the directory is empty again. The probe must not be a real artifact and must be removed by the same task.
7. Report sanitized command names/invocations, exit statuses and concise outputs. Do not include private paths, device identifiers, UUIDs, usernames, group names, hostnames or raw environment output in the public report. Use neutral labels such as `<DATA_VOLUME_MOUNT>/pi-shadow-v3-artifacts` and `<LAB_USER>`.

## Restrictions

- Only the one new directory and one disposable probe inside it may be created; remove the probe before finishing. The final directory must remain empty.
- Do not inspect/list existing research-data contents or sibling directories. Do not reuse, rename, delete, move or change any existing directory.
- If the exact target path already exists, stop without inspecting its contents or changing it; report BLOCKED and request a new Owner decision.
- If the data volume is not the same R32 volume, is not mounted read-write, or cannot be unambiguously identified, stop without writing.
- If the parent directory lacks the Lab account's search/traverse permission, stop. Do not change parent permissions.
- Privilege use is authorized only for the exact mkdir/chown/chmod operation on this one new directory. No general root shell, broad recursive chown/chmod, package installation, service operation or configuration change.
- No write anywhere else on Lab or the data volume.
- No database connection, cluster, backup, journal, POSIX publication test, fsync/crash test, benchmark, power-loss test or backup/restore test.
- No code, DDL, schema, adapter, journal writer, runtime integration, V2 migration or Production action.
- Do not publish private infrastructure identifiers or paths in this public repository.
- Do not edit historical reports or reviews.

## Expected deliverables

Exactly one new Channel B report:

`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R33-REPORT.md`

The report must state the actual result, sanitized path alias, filesystem identity comparison result, owner/group/mode, emptiness and Lab-account probe result, exact commands and exit statuses, privilege mechanism used (if any), changed host paths in sanitized form, and all limitations.

No repository files other than the Channel B report are to be changed by Claude's execution.

## Acceptance criteria

1. The target is confirmed to be the same data volume identified in R32, not the OS volume.
2. Exactly one new directory with the fixed name is created; no existing data is inspected or changed.
3. Directory owner/group are the Lab account and its primary group; mode is exactly `0700`.
4. The Lab account successfully creates and removes a disposable probe inside the new directory; the final directory is empty.
5. The public report is sanitized and records commands, exit statuses and actual verification evidence.
6. Exactly one Channel B report is added relative to the execution-start HEAD.
7. No database, package, service, configuration, code, DDL, runtime or Production activity occurs.

## Required verification

- Record read-only pre-checks before the single directory creation.
- Verify the created directory's filesystem identity against the R32 data-volume identity without publishing identifiers.
- Verify owner, group, mode and empty state.
- Perform the Lab-user probe only inside the new directory and verify cleanup.
- Run a privacy scan and inspect the complete staged diff before committing.
- If any precondition fails, stop without improvising; report the exact sanitized blocker.
- Claude must not mark the task COMPLETE unless every acceptance criterion is met.
