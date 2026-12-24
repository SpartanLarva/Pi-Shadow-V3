# V3-RESEARCH-ARCH-001-R34 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R34
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-24
**Execution-start HEAD (execution base):** `ff0195561fdc6f5cce68090d51267b188e121787` (task branch `task/V3-RESEARCH-ARCH-001-R34-target-volume-posix-tests`). The report commit SHA is given in the Owner message, not here.

## Deviations (stated first)

1. **First concurrency attempt aborted on my harness bug.** I passed the reader-count argument as a string, so the first `conc` run raised an exception in round 0, after the eight writers had staged their files. That run is **not counted**. The eight leftover files (staging objects of that round) were removed by their exact known names, the directory contents were verified to be empty, and the harness was patched (reader count converted to an integer; the child's error report wrapped so a broken pipe cannot mask the original error). The full 100 × 8 test was then rerun from round 0. All totals below are from the complete rerun only.
2. **The harness is Python 3.14.4 with the C library's `renameat2`, not C.** `gcc` was confirmed present (precondition) but was not needed. The syscall issued is the real Linux `renameat2` with `RENAME_NOREPLACE`, as the strace evidence shows. No tool was installed.
3. The harness script was written inside the workspace and removed during cleanup; its source is not retained in the repository (only this report is added). Section 9 describes it precisely enough to reproduce.

## 1. Preconditions (read-only, before the first write)

| Item | Result |
|---|---|
| OS / kernel | Ubuntu 26.04, kernel 7.0.0-44-generic |
| Filesystem | ext4, mounted `rw,relatime` (the data volume) |
| Artifact root | Real directory (not a symlink), owner and group are the Lab account and its primary group, mode exactly `0700` |
| Identity | Device number and filesystem identifier of the root equal both the data-volume mount and the R32 values (compared; values not published) |
| Empty | 0 entries in the root before the test |
| Tools | `strace` 6.19, `gcc` 15.2.0, Python 3.14.4 (all pre-installed) |

All preconditions passed before any write. No sibling directory or existing research data was listed or inspected. The artifact root contents were counted only (it is the directory provisioned in R33).

## 2. Workspace

Exactly one workspace `<ARTIFACT_ROOT>/<R34_WORKSPACE>` (mode `0700`) with four internal directories (`tmp`, `staging`, `final`; plus the workspace itself). Scripts, staging objects, final objects and trace files stayed inside it. The temporary-directory environment variable was pointed at the workspace. Payloads were synthetic and deterministic (SHA-256 counter stream seeded by a test tag). No write occurred anywhere else (the Python runs used isolated mode with bytecode writing disabled).

## 3. Same-filesystem staging and final (test C1)

| Check | Result |
|---|---|
| Device number: staging directory = final directory | true |
| Device number: workspace = artifact root = final directory | true |
| Filesystem identifier: staging = final = artifact root | true |

## 4. Basic publication and conflict (tests C2 and C3.1–3.3)

| Step | Result |
|---|---|
| Publish A (staging write + fsync, `renameat2` no-replace) | errno 0 (success) |
| Final directory fsync, read back | digest and byte length match payload A; staging name gone |
| Publish B to the same final name | errno 17 (`EEXIST`) |
| Winner bytes after the conflict | unchanged (digest and length of A) |
| Loser staging object | intact, retained until exact-name cleanup |
| Detector self-check | A single flipped byte and a truncated copy are rejected by the digest/length check |

The no-replace primitive is supported on this filesystem and returned the expected semantics. No overwriting `rename` and no hard-link fallback was used or tested.

## 5. Concurrency: 100 rounds × 8 competing writers (final full run)

Each writer used a distinct staging object and a distinct synthetic payload (about 256 KiB to 285 KiB, distinct lengths), written in 4 KiB writes and file-fsynced **before** a start gate, so contention was concentrated on the no-replace publication. All eight writers were released together; the winner then fsynced the final directory.

| Metric | Result |
|---|---|
| Attempts | 800 |
| Successes | 100 (exactly one per round in every round) |
| Conflicts (`EEXIST`, errno 17) | 700 (exactly seven per round) |
| Unexpected errors | 0 |
| Rounds with any problem (bad counts, winner digest/length mismatch, winner staging left behind, loser staging changed) | 0 of 100 |
| Wall time | about 9 s |

After each round the final object matched the winning writer's complete digest and byte length, the winner's staging name was absent, and every loser's staging object was unchanged. Objects were then removed by exact generated name.

**Concurrent readers.** Two reader processes per round polled the final name from the gate release until all writers finished, opening, fully reading and checking each observation against the eight candidate digests and lengths:

| Observation | Count |
|---|---|
| Final name absent | 4,030 |
| Complete valid object (digest and length match one candidate) | 1,277 |
| Partial or digest/length-mismatched object | **0** |

Readers saw only absence or a complete valid object. This does not exclude a partial observation that the polling never happened to sample; it is evidence consistent with atomic visibility, not proof.

## 6. File fsync → no-replace publication → directory fsync ordering (strace)

A separate single-publisher run (not during the 100 × 8 test) under `strace` (follow forks, file-descriptor path decoding, filtered to open, write, fsync, rename and close calls). Observed order by trace line (the harness's own checker; paths sanitized to `<WS>`):

| Order | Syscall (sanitized) | Return |
|---|---|---|
| 1 | `openat(<WS>/staging/obj.stg, O_WRONLY|O_CREAT|O_EXCL|O_CLOEXEC, 0600)` | fd |
| 2 | 16 × `write(fd, ..., 4096)` (all returned 4096) | 4096 each |
| 3 | `fsync(fd of the staging file)` | 0 |
| 4 | `renameat2(<WS>/staging/obj.stg → <WS>/final/obj, RENAME_NOREPLACE)` | 0 |
| 5 | `openat(<WS>/final, O_RDONLY|O_CLOEXEC|O_DIRECTORY)` | fd |
| 6 | `fsync(fd of the final directory)` | 0 |

The checker confirmed strictly increasing trace order for open → first write → last write → file fsync → no-replace rename → directory open → directory fsync; the final read-back verified digest and length. The loser run (final name present) showed `renameat2(... RENAME_NOREPLACE) = -1 EEXIST (File exists)`. **Limitation:** the trace shows the order in which the syscalls were issued and returned; it does not show that data reached the storage device.

## 7. Process interruption with SIGKILL (20 iterations per boundary, 60 total)

For each iteration a child staged and fsynced an object, ran to the named boundary, signalled readiness and blocked; the parent sent SIGKILL (confirmed by wait status) and a **separate** verifier process then inspected the final name.

| Boundary | SIGKILLed | Final object after kill | Staging file left | Extra check |
|---|---|---|---|---|
| B1: after staging fsync, before publication | 20/20 | absent 20/20 | 20/20 (orphans, later removed by exact name) | A restarted publisher published the same final name successfully in 20/20 (digest and length verified) |
| B2: after publication, before directory fsync | 20/20 | present, complete and digest-valid 20/20 | 0/20 | — |
| B3: after directory fsync | 20/20 | present, complete and digest-valid 20/20 | 0/20 | — |

No boundary was missed and no partial final object was observed. These results are **process-crash evidence only**: the kernel page cache stayed intact, no host reboot, kernel crash, device reset or cache manipulation occurred, and B2's presence reflects page-cache visibility, not durability. **No power-loss or device-cache durability is claimed.**

## 8. Cleanup

Test processes: 0 remaining (checked). The workspace was verified to contain only expected names (script, two trace files, and the empty `tmp`, `staging`, `final` directories; a non-matching entry would have aborted the cleanup), files were unlinked and the directories removed by exact names without recursive deletion of any parent. The workspace no longer exists and the artifact root has 0 entries; its owner, group and mode are unchanged (Lab account, its primary group, `0700`). Nothing else was written outside the workspace.

## 9. Commands (sanitized) and harness description

Host commands, all as the unprivileged Lab account (exit statuses 0 unless stated): one remote batch for preconditions (read-only `stat`, `findmnt`, `find` count, version flags), workspace creation (`mkdir -m 0700` ×4 including the workspace) and script creation inside the workspace; `basic`; `conc 100 8 2` (first attempt exit 1, harness bug, not counted; rerun exit 0); an exact-name cleanup of the aborted run's 8 files and an in-workspace script patch; `strace`-wrapped `pub` runs; the in-workspace `trace` checker; `kill 20`; `clean`. The Python subcommands were `pub`, `verify`, `basic`, `conc`, `kill`, `trace` and `clean`; all file creation used `O_CREAT|O_EXCL` with a 4 KiB write loop and `fsync` before publication; publication used `renameat2(AT_FDCWD, src, AT_FDCWD, dst, RENAME_NOREPLACE)` through the C library; cleanup was an allow-list check with `unlink`/`rmdir`.

## Acceptance criteria

| # | Criterion | Result |
|---|---|---|
| 1 | Preconditions passed before the first write; exact R33 root on the R32 volume | PASS |
| 2 | All test writes inside one workspace beneath the root | PASS |
| 3 | Same-filesystem identity demonstrated | PASS |
| 4 | 100 × 8: exactly one success per round, explicit `EEXIST` for all losers, unchanged winner bytes | PASS (100 / 700 / 0 unexpected) |
| 5 | Readers observe only absence or complete digest-valid objects | PASS (0 invalid in 5,307 observations) |
| 6 | File fsync, no-replace publication, directory fsync order observed | PASS (strace) |
| 7 | Process-kill results reported separately from power-loss durability | PASS |
| 8 | R34-owned files and processes cleaned up; root empty | PASS |
| 9 | Exactly one Channel B report added | PASS (this file) |
| 10 | No excluded activity | PASS |

## Limitations

- Evidence applies only to this host, kernel, ext4 mount configuration, syscall path and the stated test conditions. It does not establish power-loss durability, device write-cache behavior (the devices use write-back caching, R32), ext4 data-mode or journal settings, behavior under host or device faults, or all POSIX semantics, and it does not select a backend, journal format or publication primitive.
- Kill boundaries were deterministic (child blocked at the boundary), not random-timing crashes. Twenty iterations per boundary is a bounded sample.
- The 100 × 8 test contends on the rename only (writers had staged and fsynced before the gate); it does not test contention during staging.
- Reader checks are sampling by polling; 0 invalid observations is not proof that none could occur.
- `strace` timing perturbation was avoided in the concurrency test; ordering was traced in a separate single-writer run.
- The hard-link fallback and an overwriting rename were deliberately not tested.

## Changes made

One new Channel B file (this report). No other repository file was changed.

## Changed file paths

- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R34-REPORT.md` (added)

## Commit SHA

Execution-start HEAD: `ff0195561fdc6f5cce68090d51267b188e121787`. The report commit follows and contains this file; its SHA is given in the Owner message, not here.

## Tests and their actual results

As reported in sections 3–7. No database, power-loss, reboot, device or backup/restore test was run.

## Discovered defects

My harness bug (deviation 1), fixed and rerun from scratch. No defect in the tested filesystem behavior.

## Outstanding risks

Power-loss durability, device cache behavior, ext4 data mode and backup/restore on the data volume remain NOT VERIFIED. Backend, journal placement, head-anchor target and retention remain unselected.

## Recommended next step

Independent ChatGPT review. Further target-volume work (durability, backup/restore) needs its own Owner authorization.
