# V3-RESEARCH-ARCH-001-R33 — Follow-up completion report (REPORT-1)

**Task ID:** V3-RESEARCH-ARCH-001-R33
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-24
**Supersedes (does not overwrite):** `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R33-REPORT.md` (status BLOCKED, unchanged)
**Execution base for this follow-up:** `533cc644e3488946295661705fe9941dcc6fe78a` (HEAD of the task branch after the BLOCKED report). The follow-up report commit SHA is given in the Owner message, not here.

## Deviations (stated first)

1. **The privileged operation was performed by the Owner, not by me.** My earlier attempt found no non-interactive privilege route (see the BLOCKED report). The Owner then stated that privileged commands are to be given to them and run directly on the host. I supplied one command line (create with mode `0700` without parent creation, so it fails if the path exists, then set the owner and primary group of that one directory), and the Owner ran it with interactive privilege and pasted the output. I did not use any privilege, and no password passed through me. The Owner-run command touched only the one new directory; its pasted output shows only the final `stat` line and the authentication prompt.
2. **Two Channel B reports exist for this task** (the BLOCKED report and this follow-up), against the task's "exactly one report". The never-overwrite rule makes a follow-up the only compliant way to record the changed outcome.
3. The Owner-run command was not executed by me, so its exit statuses are evidenced only by the Owner's pasted output and by my independent verification below.

## Result

The directory `<DATA_VOLUME_MOUNT>/pi-shadow-v3-artifacts` now exists, and I verified it independently as the unprivileged `<LAB_USER>` account. Every verification item of the task passed.

## Verification performed (read-only plus one in-directory probe)

| Check | Observation | Status |
|---|---|---|
| Filesystem identity | The new directory has the same device number and the same filesystem identifier as the data-volume mount, and both match the R32 values (compared; values not published) | PASS |
| Same data volume as R32, not the OS volume | Identity matches the R32 data volume, whose device and filesystem identifiers differ from the OS volume (R32) | PASS |
| Object type | Regular directory, not a symlink | PASS |
| Owner and group | Owner is `<LAB_USER>` (uid matches the unprivileged account); group is that account's primary group | PASS |
| Mode | Exactly `0700` | PASS |
| Empty before probe | Zero entries | PASS |
| Probe | As `<LAB_USER>`, a uniquely named disposable file was created inside the new directory (exit status 0), observed, and removed (exit status 0). It was not an artifact and no content was written | PASS |
| Empty after probe | Zero entries; the probe path no longer exists | PASS |
| Parent unchanged | The mount root still has mode `0755` and is not owned by the Lab account (R32 values) | PASS (observed; the Owner command did not touch the parent) |

Before creation (BLOCKED report): the exact target did not exist; the mount was read-write (`rw,relatime`); the parent was searchable by the account.

## Commands

Executed by the Owner on the host (interactive privilege, one line): `mkdir -m 0700` of the exact target path, then `chown` of that one directory to the Lab account and its primary group, then `stat`. The pasted `stat` line showed the account and its primary group as owner and group, mode `700`.

Executed by me remotely as the unprivileged account (observational, plus the probe): `stat` and `stat -f` on the mount and the target (device number, filesystem identifier), `stat` for type, owner, group and mode, a symlink test, `find` (limited to the target, depth one) counted for emptiness, `touch`-equivalent file creation and `rm` of one uniquely named probe inside the target only, and a `stat` of the parent mount root. All exit statuses were 0.

## Changed host paths (sanitized)

- `<DATA_VOLUME_MOUNT>/pi-shadow-v3-artifacts` — created (Owner-run), empty, mode `0700`, owned by `<LAB_USER>` and its primary group.
- A disposable probe inside it was created and removed; the directory is empty.
- No other host path was created or changed by this task.

## Limitations

- This establishes only that the directory exists with the required identity, ownership, mode and a working create/remove path for the account. It does not establish POSIX no-overwrite, atomic-rename, fsync, power-loss, device-cache durability, backup/restore correctness or any production backend (DL-038 states the same limits).
- Device power-loss protection and ext4 journal/data-mode settings remain NOT VERIFIED (R32).
- Free space is large but shared with existing research data; no quota or reservation exists for this directory.
- Nothing was listed or inspected in sibling directories or existing research data.

## Statement of what did not happen

No database connection or activity, package, service or configuration change, code, DDL, schema, adapter, journal writer, runtime integration, V2 migration or Production action. No filesystem, fsync, crash, power-loss, benchmark or backup/restore test. No artifact, journal or scratch content was written. No privilege was used by me.

## Acceptance criteria

| # | Criterion | Result |
|---|---|---|
| 1 | Target is the R32 data volume | PASS |
| 2 | Exactly one new directory with the fixed name; no existing data inspected or changed | PASS |
| 3 | Owner, group and mode `0700` | PASS |
| 4 | Probe created and removed; directory empty | PASS |
| 5 | Sanitized report with commands and evidence | PASS |
| 6 | Exactly one Channel B report | NOT MET literally (two reports; see deviation 2) |
| 7 | No database, package, service, configuration, code, DDL, runtime or Production activity | PASS |

## Changes made

One new Channel B file (this follow-up). The BLOCKED report is unchanged.

## Changed file paths

- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R33-REPORT-1.md` (added)

## Commit SHA

Execution base `533cc644e3488946295661705fe9941dcc6fe78a`. The follow-up report commit contains this file; its SHA is given in the Owner message, not here.

## Tests and their actual results

None beyond the verification above; no filesystem or durability tests were run or permitted.

## Discovered defects

None new.

## Outstanding risks

Subsequent target-volume tests need their own task and Owner authorization; this directory is only the empty, access-controlled location for them.

## Recommended next step

Independent ChatGPT review. The Owner may then authorize a target-volume POSIX test task that uses this directory.
