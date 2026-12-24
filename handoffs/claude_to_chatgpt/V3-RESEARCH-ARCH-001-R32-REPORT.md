# V3-RESEARCH-ARCH-001-R32 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R32
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-24
**Execution base:** `ae62e4ad24b6d8821f962a2d3d0101c70fd69550` (HEAD of `task/V3-RESEARCH-ARCH-001-R32-owner-decisions-and-target-discovery` when work started). The task names `eaef26b083c9edecf45c2e3b8130ae321c94dad2` as base; the branch HEAD adds the task-setup commits on top of it, so the HEAD at start is used for the one-path comparison. The report commit SHA is given in the Owner message, not here.

## Interpretation notes

- Read-only discovery on the research host through the project's remote shell bridge (unprivileged user). Two observational command batches were run. No sudo or other privilege use, no write of any kind, no package, service or configuration change, no network access, no database or service connection.
- Placeholders: **OS volume** = the root filesystem; **data volume** = the second, separately mounted filesystem; `<DATA_VOLUME_MOUNT>` = its mount point. Device names, mount paths, filesystem identifiers, account and host names are deliberately not published.
- Deviation: the task asks to stop if the intended artifact location cannot be unambiguously identified (Phase 0 item 6). It cannot (section 2). I stopped Phase 0 at that point as required and still ran the independent Phase 1 inventory, which does not depend on the target; I interpret "stop" as applying to Phase 0.

## 1. Host and filesystem facts (sanitized)

| Item | Observation | Status |
|---|---|---|
| OS release | Ubuntu 26.04 (from OS release metadata) | PASS |
| Kernel | 7.0.0-44-generic | PASS |
| Mounted real filesystems | Three: OS volume (ext4), boot partition (vfat), data volume (ext4). No network, FUSE, overlay-backed or other non-block storage among the real filesystems listed | PASS |
| OS volume | Local NVMe partition, ext4, mount options `rw,relatime`; about 233 GiB total, about 102 GiB available (55% used) | PASS (facts) |
| Data volume | Separate local NVMe disk and partition, ext4, mount options `rw,relatime`; about 1.8 TiB total, about 1.4 TiB available (18% used); 4 KiB blocks; about 122 million inodes with about 121.6 million free | PASS (facts) |
| Volume identity | The two ext4 volumes have different device numbers and different filesystem identifiers (compared; values not published) | PASS |
| Block device queue | Both NVMe devices report a non-rotational device, write cache mode "write back" and FUA support | PASS (facts) |
| Power-loss protection of the devices | Not determinable: no NVMe or SMART tooling is installed and no privileged read was made | NOT VERIFIED |
| ext4 data mode, journal and barrier settings | Mount output shows only `rw,relatime`; superblock features, data mode and journal parameters were not read (the tools exist but need device access, which was not used) | NOT VERIFIED |

## 2. Is the data volume the intended artifact target?

**NOT VERIFIED.** The repository does not designate an artifact directory: `CURRENT_STATE.md` (line 572) lists "the actual artifact directory/filesystem/mount" as not selected or authorized; R20 §15 (lines 293–300) says the filesystem must be identified from the real artifact directory and not assumed; the R21 review records that its scratch was placed on the OS volume because the only writable data-volume location was an existing research-data directory. No source states which directory the V3 immutable artifact files will use, so the data volume (the larger, secondary volume that already holds research data) is a candidate by circumstance, not by evidence. The OS volume was not substituted for it. Ambiguity, stated precisely: the V3 artifact directory is undefined, and two local ext4 volumes exist, so a specific mount cannot be tied to the intended target without an Owner designation.

## 3. Same-filesystem staging and final publication

- **Structural feasibility: PASS in principle.** Both candidate volumes are single local ext4 filesystems, so a staging directory and a final directory placed beneath the same mount (with no mount point between them) would share one filesystem and device number, which the no-overwrite and atomic-rename rules of R20 §3 require.
- **For a specific path: NOT VERIFIED.** No artifact path is designated, and checking that no nested mount, bind mount or overlay sits between two chosen directories requires the actual paths. Not assessed.

## 4. Isolated scratch directory feasibility (metadata and permission assessment only; nothing created)

| Location | Result | Status |
|---|---|---|
| Data volume mount root | A directory owned by another account, mode `rwxr-xr-x`; the unprivileged Lab account has search permission but no write permission (access check) | BLOCKED for creating a new scratch directory by this account |
| Elsewhere on the data volume | Not assessed: it would require listing or inspecting existing directories, which the task forbids. R21 independently found that the only writable data-volume location was an existing research-data directory | NOT VERIFIED |
| OS volume mount root | Owned by another account, not writable by the Lab account (home-directory scratch on this volume was usable in R21, but that is the tested OS-volume case, not the target) | Not the target |

Conclusion: a safe, new, isolated scratch directory on the data volume **cannot be created later by the unprivileged Lab account without an Owner-arranged writable location** (for example an empty directory the Owner designates and assigns to the account). I did not improvise or use an existing directory. Whether such a directory should be on the data volume at all depends on the undecided artifact target.

## 5. Installed backup, PITR and test tooling (versions; nothing invoked against data)

| Tool | Result | Status |
|---|---|---|
| PostgreSQL server and client packages | Server 18.7 (Ubuntu build 18.7-0ubuntu0.26.04.1), client 18.7, JIT 18.7, common packages installed | PASS |
| `psql`, `pg_basebackup`, `pg_receivewal`, `pg_dump`, `pg_restore` | On the default path, version 18.7 (client versions checked with the version flag only) | PASS |
| `pg_waldump`, `pg_verifybackup`, `pg_combinebackup`, `initdb`, `pg_ctl`, `pg_controldata`, server binary | Present in the version 18 binary directory, 18.7, not on the default path | PASS |
| `pg_resetwal` | Not on the default path; not checked in the version directory | NOT VERIFIED |
| Third-party backup products (pgBackRest, Barman, WAL-G) | Not installed | Absent (no product selected) |
| `rsync` | Present | PASS |
| Filesystem and diagnostic tools | `strace` 6.19, `filefrag`, `fallocate`, `sync`, `dd`, `stat`, `findmnt`, `lsblk`, `timeout`, `kill`, `ionice`, `setpriv`, `unshare`, `systemd-run`, `gcc` 15.2.0, Python 3.14.4 (with `renameat2` exposed by the C library) | PASS |
| Not installed | `fio`, `gdb`, `blktrace`, `smartctl`, `nvme`, a standalone `fsync` utility | Absent |
| Present but needing privileges not authorized here | `dumpe2fs`, `tune2fs`, `e2fsck`, `debugfs`, `losetup`, `dmsetup`, `hdparm` | Not run |

Sufficiency assessment (inventory only, nothing run): the installed PostgreSQL 18.7 tools (`initdb`, `pg_ctl`, `pg_basebackup`, `pg_verifybackup`, `pg_receivewal`, `pg_waldump`, `pg_combinebackup`) plus file-copy tools appear sufficient in principle for a disposable PostgreSQL plus artifact backup/restore proof of concept using a new throwaway cluster, and `strace`, `kill`, `timeout` and a compiler for controlled process interruption of POSIX publication tests. Not sufficient by inventory alone: device-level fault injection, power-loss behavior, and any claim about durability (that needs privileges or hardware not authorized here). This is an appearance of sufficiency, **not a PASS of any backup, restore, POSIX or durability property**.

## 6. Verification result per item

| Item | Status |
|---|---|
| OS and kernel identified | PASS |
| Filesystem type, mount options, device class, capacity, local block storage | PASS |
| Actual intended artifact target identified | NOT VERIFIED |
| System volume not substituted for the data volume | PASS |
| Same-filesystem staging and final (structural) | PASS in principle |
| Same-filesystem staging and final (specific path) | NOT VERIFIED |
| New scratch directory creatable on data volume by the unprivileged account | BLOCKED |
| Data-volume device behavior (power loss, device cache durability) | NOT VERIFIED |
| Backup and PITR tools inventoried | PASS |
| Disposable coordinated backup/restore proof of concept possible with installed tools | Appears sufficient; NOT VERIFIED (not run) |

## 7. Statement of what did not happen

No file, directory, scratch area, cluster, backup, snapshot or journal was created. No write to the data volume or any project or data directory. No connection to, or inspection of, any PostgreSQL database or service; the PostgreSQL binaries were only asked for their version. No sudo or privilege use, no package, service or configuration change, no network access. No POSIX publication, fsync, crash, power-loss or backup/restore test was run. The two remote command batches used only metadata queries (`stat`, mount and block-device listings, sysfs reads, package queries, version flags); each call is logged by the bridge. Command output was not stored in the repository.

## Changes made

One new Channel B file (this report).

## Changed file paths

- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R32-REPORT.md` (added)

## Commit SHA

Execution base `ae62e4ad24b6d8821f962a2d3d0101c70fd69550`. The report commit follows and contains this file; its SHA is given in the Owner message, not here.

## Tests and their actual results

None run; none permitted.

## Discovered defects

None in the repository. Host observation: neither ext4 volume's journal or data-mode settings were readable without privileges.

## Outstanding risks

- The artifact target is undefined; any later data-volume test needs an Owner designation of the directory and an Owner-arranged writable empty location.
- Device write-cache and power-loss behavior remain NOT VERIFIED; the inventory shows write-back caching with FUA and no way to determine power-loss protection with installed tools.
- Backup product, RPO/RTO, journal placement and head-anchor target remain unselected (R22-R1 §14).

## Recommended next step

Independent ChatGPT review. Owner decision needed before any later scratch test: which directory is the artifact target, and whether an empty writable location on that volume will be provided to the test account.
