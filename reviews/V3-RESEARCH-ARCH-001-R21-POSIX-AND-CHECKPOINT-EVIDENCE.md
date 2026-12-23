# V3-RESEARCH-ARCH-001-R21 — Sanitized evidence: Ubuntu POSIX publication/durability and coordinated checkpoint tests

**Date:** 2026-12-23
**Status:** test evidence only. It selects no backend, no backup product, no WAL/PITR architecture, no RPO/RTO, no schema. No Owner decision is changed.
**Scope respected:** isolated, newly created scratch material and a disposable local PostgreSQL cluster only. Placeholders: `<SCRATCH>` = a new directory created for this task; `<DATA_VOLUME>` = the volume that holds the V2/research data area.

## 1. Phase 0 — target identification (read-only, direct OS evidence)

| Item | Observed |
|---|---|
| OS | Ubuntu 26.04 LTS (`VERSION_ID` 26.04) — **matches the Owner-confirmed target OS** |
| Kernel / libc | Linux 7.0.0 generic, x86_64; GNU libc 2.43 (exposes `renameat2`) |
| Virtualization | none reported (`systemd-detect-virt`) — bare-metal host |
| Storage layer | two local NVMe devices, partitions mounted directly (no LVM/RAID/network layer in `lsblk`) |
| `<DATA_VOLUME>` | ext4, `rw,relatime`; effective ext4 options include `data=ordered`, `barrier`, `journal_checksum`, `delalloc`, `auto_da_alloc`, `commit=5` |
| OS volume (where tests ran) | ext4, `rw,relatime`, identical effective options |
| temporary-files mount | tmpfs — **not** used (not representative) |
| Tools | Python 3.14, gcc 15, strace, PostgreSQL 18.7 server/client binaries (`initdb`, `pg_ctl`, `pg_basebackup`, `pg_verifybackup` present) |
| Existing PostgreSQL service | one local service was already running; it was **not** connected to, inspected or changed |

**Deviation on the test location (stated, not hidden).** The only directory writable by the test user on `<DATA_VOLUME>` is the existing research data directory, and the task forbids writing into an existing data directory. The test scratch was therefore created in a new directory under the test user's home on the **OS volume**, which is a different device but the same filesystem type with identical mount and effective ext4 options. **Therefore the results are evidence for ext4 `rw,relatime`, `data=ordered` on this host and kernel; they are NOT a test on the `<DATA_VOLUME>` device itself.** Staging and final directories were siblings under one scratch parent (same device, verified in T1).

## 2. Phase 1 — POSIX publication and durability (all executed, one process tree, 15 checks)

Method summary (pseudocode; exact script identity at §5):
- *noreplace(src,dst)* = `renameat2(AT_FDCWD, src, AT_FDCWD, dst, RENAME_NOREPLACE)` via libc; `OSError(errno)` is raised unchanged; there is **no fallback** to ordinary `rename(2)` in the tested publish path.
- *publish* = create staging file with `O_CREAT|O_EXCL`, write all bytes, `fsync(file)`, *noreplace*, `fsync(directory)`, read back and compare length and SHA-256.

| ID | Test | Result | Observation |
|---|---|---|---|
| T1 | staging and final on the same device | PASS | equal `st_dev`; fstype ext2/ext3-family magic (the ext4 driver reports this value) |
| T2 | `renameat2(RENAME_NOREPLACE)` onto an existing name | PASS | second publish returned `EEXIST`; winner bytes unchanged; loser staging file intact |
| T2c | control: ordinary `rename(2)` | PASS (control) | silently replaced the destination — confirms it cannot be accepted as no-overwrite |
| T2d | `link()` + `unlink()` fallback | PASS (informational) | second `link` returned `EEXIST`; fallback is supported on this mount but was not needed |
| T2e | directory `fsync` supported | PASS | `fsync` on a directory descriptor succeeded |
| T3 | 300 rounds × 8 concurrent publishers (separate processes, barrier-released), 4 MiB payload each, same final name | PASS | 0 rounds without exactly one winner; 0 rounds where a loser got a result other than `EEXIST`; 0 rounds where the winner's bytes differed from the winner's own digest |
| T4 | 3 concurrent readers per round polling the final name during publication | PASS | 16,101 reads saw no final object; 17,782 reads saw a complete object with correct length and a known digest; **0 partial or wrong reads** |
| T4c | negative control: non-atomic direct write to the final name | PASS (control) | 59,816 partial-size observations by the same style of check — shows the visibility check can detect partial publication |
| T5 | syscall ordering under `strace` for one publish | PASS | observed order: open staging → write bytes → `fsync` (file) → `renameat2` → `fsync` (directory) → open final for read-back |
| T6-A | `SIGKILL` before file fsync | PASS | final absent; staging present with correct length/digest |
| T6-B | `SIGKILL` after file fsync, before publication | PASS | final absent; staging present, correct |
| T6-C | `SIGKILL` after publication, before directory fsync | PASS | final present, correct; staging gone |
| T6-D | `SIGKILL` after directory fsync | PASS | final present, correct; staging gone |
| T7 / T7b | digest and length in a fresh process (with a clean-page eviction hint) for the four crash objects and a sample of three T3 winners | PASS | objects present are correct; objects absent are absent (as expected for T6-A/B finals) |

**Honest limits of Phase 1.**
- **T6 is process interruption, not power-loss testing.** `SIGKILL` leaves kernel page-cache contents intact, so the post-kill state of T6-A (a complete staging file) says nothing about what survives a power cut. **Power-loss durability of the `fsync` ordering is NOT VERIFIED.** What was verified is the *syscall order actually issued* (T5) and the logical state machine at each boundary.
- A leftover staging file after an interruption was observed at A and B; an adapter must define their cleanup/adoption (R20 §2). Not designed here.
- T7 used a fresh process and `posix_fadvise(DONTNEED)`; no remount, reboot or device cache flush was performed.
- Cross-device `renameat2` behavior (EXDEV) was not tested because only one device was used.
- The tests ran as one unprivileged user, one machine, one kernel; no `fsync`-latency or throughput claim is made.

## 3. Phase 2 — disposable PostgreSQL + artifact coordinated checkpoint (test-only harness, synthetic data)

**Method.** A throw-away PostgreSQL 18.7 cluster created with `initdb` inside `<SCRATCH>`, TCP disabled, a private unix socket and port, WAL archiving to a scratch directory with a no-overwrite archive command; a second disposable cluster for restore on another port/socket. Test-only table `poc_artifact(artifact_key, generation, locator, digest, length, state)` with 21–26 synthetic artifacts of 100–500 KB, files published with the Phase 1 primitive. **No schema or code here is a proposal for the Research State Store.**

Harness protocol (follows R20 §18.2):
1. `pg_basebackup` (stream mode, SHA-256 backup manifest) taken earlier as the base for recovery.
2. Barrier: in one transaction take a table lock that blocks finalizations, read the finalized set, and create a named restore point (`pg_create_restore_point`) — the recovery anchor; commit.
3. Verify each referenced object exists and matches digest/length; build the manifest (canonical JSON); publish it immutably (fsync, no-replace, directory fsync); its SHA-256 is the manifest identity.
4. **Only then** append `PREPARING` (anchor + manifest digest) to an append-only fsynced checkpoint register.
5. Complete the two sides: DB side (force a WAL switch, wait for the archived segment, verify the base backup with `pg_verifybackup`) and artifact side (copy every manifest object, verify digests); each writes a completion marker.
6. Cross-check bindings, then append `RECOVERABLE` as the last step.
The selector returns a checkpoint only if its last register state is `RECOVERABLE`, the manifest file exists with the recorded digest, and both side markers exist.

| ID | Case | Result | Observation |
|---|---|---|---|
| P2-iso | disposable cluster | PASS | PostgreSQL 18.7; TCP listening disabled; separate port and socket; existing service untouched |
| P2-base | base backup | PASS | stream-mode backup with SHA-256 manifest created |
| c1 | kill before manifest is complete | PASS | register empty; manifest only as a staging leftover; **not selectable** |
| c2 | kill after `PREPARING` | PASS | register shows only `PREPARING`; **not selectable** |
| c3 | kill after DB side only | PASS | `PREPARING` + one marker; **not selectable** |
| c4 | kill after artifact side only (opposite order) | PASS | `PREPARING` + one marker; **not selectable** |
| c5 | kill before `RECOVERABLE` (both sides done) | PASS | both markers present but register still `PREPARING`; **not selectable** |
| P2-none | after all injections | PASS | no selectable checkpoint |
| c6 | complete checkpoint | PASS | `PREPARING` → `RECOVERABLE`; 21 manifest entries; a concurrent finalizer insert was observed **waiting on the barrier lock** |
| restore-DB | restore to the checkpoint's named restore point (base backup + archived WAL) | PASS | restored finalized set (21) equals the manifest set exactly; the two artifacts finalized **after** the checkpoint are absent from the restored database |
| restore-art | restore artifact side to a fresh location and resolve all references | PASS | 21 references: 0 missing, 0 digest/length mismatches |
| reconcile | remove one restored object and corrupt another, then reconcile | PASS | exactly 2 references moved to `QUARANTINED` (in the disposable restored database only); nothing auto-invalidated |

**Limits and findings of Phase 2 (design-relevant, not decisions).**
1. **The checkpoint register cannot live only inside the PITR-recovered database.** `PREPARING`/`RECOVERABLE` are written *after* the restore point, so a database recovered to that point cannot contain them. The PoC kept the register in an append-only fsynced file outside the recovered state. A final design must place the register (or re-derive recoverability from manifest + side markers) outside the state it certifies. Finding only; no design selected.
2. **Barrier cost.** The anchor/lock approach blocks finalizations for the barrier duration (here about one second by an intentional sleep). A real design must decide the acceptable barrier or an alternative snapshot protocol.
3. This PoC proves the **ordering and selection logic and a working restore** for one method (base backup + WAL archive + named restore point). It does not select that method, a backup tool, retention, RPO/RTO, scale, or cross-host operation.
4. Crash injection was by `SIGKILL` of the harness process, not by killing PostgreSQL or powering off; PostgreSQL's own crash recovery was not exercised here.
5. Small synthetic data only; no performance or large-artifact claim.

## 4. Unchanged or unaffected state (as checked)

- The pre-existing PostgreSQL service was reported accepting connections before and after; it was never connected to by the harness.
- No processes of this task remained and the two test ports were not listening after the run.
- All test files were created inside new scratch directories; bulk payload directories (about 2 GB) were removed after the run; a small retained directory holds the two scripts and two result JSON files (see §5).

## 5. Reproduction (placeholders)

```
# preconditions: new empty <SCRATCH> on the target filesystem; PostgreSQL 18 server binaries available; no privileges
python3 -I posix_tests.py <SCRATCH>/p1     # Phase 1 (300 rounds x 8 publishers, 3 readers, 4 MiB payloads); creates staging/ and final/
python3 -I checkpoint_poc.py <SCRATCH>/p2   # Phase 2; creates its own cluster, registers, backups, restore clusters
```
Script identities (SHA-256 prefix): `posix_tests.py` `234a20d3def10a72`, `checkpoint_poc.py` `eb6f1a37ae0930ed`. The scripts are test-only, not production code, and are retained on the test host (not published). Two bugs found while developing the tests were fixed before the reported runs (Python 3.14's default `forkserver` start method; the harness's database role name); an earlier aborted attempt left only its own scratch material, which was removed. Pseudocode of each test is in §§2–3.

## 6. Overall statement

For ext4 (`rw,relatime`, `data=ordered`) on Ubuntu 26.04 LTS / kernel 7.0 on this host: `renameat2(RENAME_NOREPLACE)` provides no-overwrite publication with explicit `EEXIST` conflicts and atomic visibility under the tested concurrency; the intended write → file fsync → no-replace publish → directory fsync → read-back ordering was executed and observed; process-interruption states at each boundary are consistent. **Not proven:** power-loss durability, the `<DATA_VOLUME>` device itself, other filesystems/mounts, cross-device behavior, scale.
