# V3-RESEARCH-ARCH-001-R21 — Independent review of POSIX and checkpoint evidence

**Review date:** 2026-12-23  
**Reviewer:** ChatGPT (independent architectural review)  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R21-physical-backend-tests`  
**Execution commit:** `7b4a6b2983fb42e60bc4c13fd49f185ac93efa95`  
**Execution base:** `7cd4833969c4aec8885674989deb06264aef295d`  
**Review base:** R21 execution commit above.

## 1. Verdict

**PASS WITH LIMITATIONS — evidence package accepted as a bounded non-production test report.**

R21's published evidence is internally consistent with its stated scope and explicitly distinguishes verified process/filesystem behavior from unverified power-loss durability and the untested data-volume device. The two deliverables are the only paths added relative to the execution HEAD. No evidence supports treating the remaining limitations as passed.

This is a documentary/evidence review of the published report and sanitized evidence. The reviewer did not access Lab, reproduce the commands, inspect the retained local scripts/raw JSON, or independently observe the host. Host and test outcomes are therefore accepted as Claude's reported direct observations, not independently re-measured facts.

R21 does **not** approve DDL, an artifact adapter, a production filesystem/backend, a backup product, WAL/PITR architecture, RPO/RTO, a schema, deployment or any Production action. R20 remains PROPOSED — NOT APPROVED pending Owner review and closure of the remaining design gates.

## 2. Scope and repository verification

Compared the R21 execution branch from its stated execution HEAD `7cd4833969c4aec8885674989deb06264aef295d` to commit `7b4a6b2983fb42e60bc4c13fd49f185ac93efa95`.

Exactly two paths were added:
- `reviews/V3-RESEARCH-ARCH-001-R21-POSIX-AND-CHECKPOINT-EVIDENCE.md`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R21-REPORT.md`

No existing file was changed by the R21 execution commit. The task branch HEAD resolves to the reported commit. At review time, `main` was `895eed68b3d69eebfd0769af6507bb5e9f4e1db9` and `development/v3-build` was `53e63f9bfcfd5bea0061885a1238e953abba37ad`; neither was changed by R21.

The report declares the pre-commit hook blocked updates to `CURRENT_STATE.md` and `NEXT_ACTIONS.md` because of seven pre-existing cross-branch relative-link failures. The state documents therefore still say R21 has not run. The report's appendix is proposed text, not committed project state. Do not silently treat that appendix as an authoritative state update.

## 3. Phase 0 — host and filesystem identification

**Accepted with a scope qualification.**

The evidence reports direct identification of Ubuntu 26.04 LTS, Linux 7.0, bare metal, local NVMe devices, and ext4 mounts with `rw,relatime` and effective `data=ordered` options. This matches the Owner-confirmed target OS and single-host topology.

The test scratch was not placed on the data-volume device. It was created on the OS-volume device because the only writable location on the data volume was an existing research-data directory, which the task expressly prohibited writing into. The two mounts were reported to have the same ext4 type and effective mount options, but they are different devices.

Therefore:
- host/OS identification: **PASS (reported direct evidence)**;
- ext4 behavior on the OS-volume device: **PASS (reported test evidence)**;
- behavior on the actual data-volume device: **NOT VERIFIED**.

The decision not to write into the existing data directory was correct. Similar filesystem type/options do not prove identical device firmware/cache behavior, controller path, or device-specific durability.

## 4. Phase 1 — POSIX publication and durability

**Accepted with limitations.**

The reported test design directly exercises the required no-overwrite primitive and the publication sequence:
- `renameat2(RENAME_NOREPLACE)` returned `EEXIST` for a competing destination and preserved winner bytes;
- ordinary `rename(2)` was explicitly shown to overwrite and is correctly rejected as the no-overwrite primitive;
- 300 rounds with eight concurrent publishers reported exactly one winner per round, explicit `EEXIST` for losers, and unchanged winner bytes;
- concurrent readers reported 16,101 absent observations and 17,782 complete valid observations, with zero partial/wrong observations; the negative control detected partial files;
- syscall tracing reported the sequence write → file `fsync` → `renameat2` → directory `fsync` → read-back;
- controlled `SIGKILL` boundaries and fresh-process digest/length checks were reported.

The arithmetic of the reader totals is consistent: 16,101 + 17,782 = 33,883 observations. The stated zero-partial result and positive negative-control result support the test's ability to detect the targeted partial-visibility failure mode.

**Limitations retained:**
1. These tests ran on the OS-volume device, not the data-volume device.
2. `SIGKILL` is process interruption, not power-loss testing. It does not discard kernel page cache or simulate loss of device/controller volatile caches. Power-loss durability is **NOT VERIFIED**.
3. No remount/reboot/device-cache flush was performed; `posix_fadvise(DONTNEED)` is not a power-loss substitute.
4. Cross-device behavior, other filesystems/mounts, other kernels, scale and latency remain untested.
5. The scripts and full machine-readable results are retained locally and are not in the repository. The public evidence supplies pseudocode and only SHA-256 prefixes for the scripts. This is adequate as a sanitized report, but it limits independent replay from repository contents.

The test evidence supports selecting `renameat2(RENAME_NOREPLACE)` as the **tested candidate primitive for this host's tested ext4 configuration**, not yet as an unconditional production adapter guarantee. The adapter must fail closed if the actual deployment mount or runtime environment does not support the tested semantics.

## 5. Phase 2 — PostgreSQL/artifact checkpoint proof of concept

**Accepted as a bounded proof of concept, with one material design finding.**

The evidence reports:
- a disposable PostgreSQL 18.7 cluster, TCP disabled, private Unix socket/port, and synthetic-only data;
- a base backup and WAL archive, a named restore point, and a barrier that blocks concurrent finalizations while the finalized set and anchor are captured;
- immutable artifact manifest creation and verification before the `PREPARING` register entry;
- database and artifact completion markers followed by `RECOVERABLE` as the last register entry;
- five failure injections that left no checkpoint selectable;
- successful restore to the named restore point, 21 references reconciled, and two post-checkpoint artifacts correctly absent from the restored database;
- missing/corrupt restored objects quarantined in the disposable restored database.

The described restore and reconciliation results are internally consistent with the checkpoint inventory semantics. The report also correctly limits the claim: this is one small synthetic proof of concept, not a selection of a backup product, WAL/PITR design, retention, RPO/RTO or final operational protocol. The harness killed the orchestrating process, not PostgreSQL itself; PostgreSQL crash recovery was not tested.

### R21-F01 — checkpoint register authority is unresolved against R20 §18.2 (MATERIAL)

R21 found that `PREPARING` and `RECOVERABLE` are written after the PostgreSQL restore point. A database restored to that earlier point cannot contain those later rows. The PoC therefore kept its append-only checkpoint register outside the PITR-recovered database.

This is a valid and important finding. It exposes a contract ambiguity in R20:
- §18.2 step 4 describes creating a checkpoint record after the recovery anchor and manifest are established;
- §18.2 step 6 says the `RECOVERABLE` transition occurs “in a final transaction”;
- if that record/state is stored only in the PostgreSQL database being restored to the earlier anchor, the recovered database will not contain the post-anchor `PREPARING` / `RECOVERABLE` records;
- the PoC instead uses an external append-only register, which has different atomicity, durability, authority and reconciliation requirements from a PostgreSQL transaction.

R20 must not leave the reader to infer which system owns the authoritative checkpoint register. A follow-up design must explicitly choose and specify one coherent model, for example:
1. an external append-only checkpoint journal with its own immutable identity, durability, fencing, and recovery/reconciliation contract; or
2. a database-owned checkpoint registry whose records are deliberately included in a recovery boundary that can be restored and verified without circularly depending on the state being certified; or
3. a derived recoverability decision computed from independently durable manifest and backup-side completion evidence, with a precise authoritative selector rule and audit trail.

These are design alternatives, not a reviewer decision. The final model must preserve the principle that a partial or skewed recovery set is never selectable. Do not simply move the record or weaken the restore barrier without proving the consistency relationship.

### R21-F02 — checkpoint barrier duration and concurrency policy remain open (LOW/MEDIUM)

The PoC observed a concurrent finalizer waiting behind the barrier lock, and reports roughly one second of intentional lock duration. This demonstrates the barrier works in the small test, not that its production duration is acceptable. No workload, contention, timeout, deadlock, crash recovery or throughput study was performed. The allowable barrier and any alternative snapshot protocol remain open.

### R21-F03 — staging leftovers remain an adapter lifecycle obligation (MEDIUM)

The POSIX interruption tests found staging files after interruption before publication. This is consistent with the R20 orphan/adoption discussion. The test did not implement cleanup/adoption and should not be read as resolving it. The adapter/reconciler must apply the accepted R18/R20 state and fencing rules; no unverified staging file may be promoted or silently deleted.

## 6. Governance and safety review

The reported test boundary is consistent with R21:
- writes were confined to newly created scratch material and disposable PostgreSQL clusters;
- the pre-existing PostgreSQL service was not connected to;
- no root/sudo, package installation, configuration change, V2, market/guarded data or Production activity is reported;
- bulk scratch material was removed; a small test-script/result directory remains on Lab;
- public output uses placeholders rather than private paths/device identifiers.

These are Claude's execution declarations and published evidence, not independently observed Lab facts. The retained ~44 KB directory should be tracked as a known task-created local artifact until its location/retention is handled under the normal Lab process; it must not be deleted blindly because it contains the only retained scripts/results.

No change to `DECISION_LOG.md` is justified by R21. The tests do not select a storage backend, power-loss risk acceptance, backup architecture or a new checkpoint authority.

## 7. Required next work

1. **R22 — reconcile checkpoint-register authority and recovery semantics.** Produce a narrow, non-binding correction to R20 §15/§18.2 and a testable protocol statement resolving R21-F01. Explicitly model where the authoritative register/decision lives relative to the PostgreSQL restore point and artifact manifest, how it is durably published, and how recovery proves that both backup sides belong to the same checkpoint. Do not draft DDL or implement an adapter.
2. **Data-volume device test — Owner decision required.** The current evidence is not device-specific. If the Owner wants that proof, a dedicated empty scratch directory must be made available on the data-volume device, with explicit authorization for temporary test writes there. Do not write to the existing research-data directory.
3. **Power-loss test — separate risk decision.** Power-loss/device-cache durability remains NOT VERIFIED. Decide separately whether to accept this residual risk for the next design stage or authorize a controlled hardware-level test with a safe recovery plan. Do not simulate a power cut on the working system casually.
4. Resolve the pre-existing state-document link/hook issue in a separately scoped task before updating `CURRENT_STATE.md` / `NEXT_ACTIONS.md`; do not bypass the hook.

R21 may be marked execution-reviewed with limitations. It does not close the entire R20 DDL/adapter gate.

## 8. Final disposition

- R21 execution: **PASS WITH LIMITATIONS**.
- Host/OS match: **PASS (reported direct evidence)**.
- POSIX no-overwrite and atomic-visibility tests on OS-volume ext4: **PASS (reported evidence)**.
- Data-volume device-specific behavior: **NOT VERIFIED**.
- Power-loss durability: **NOT VERIFIED**.
- PostgreSQL/artifact checkpoint proof of concept: **PASS WITH LIMITATIONS**.
- Checkpoint-register authority relative to PITR restore point: **OPEN — requires R22 design correction**.
- R20 physical architecture: **PROPOSED — NOT APPROVED**.
- DDL/adapter implementation and Production: **NOT AUTHORIZED by this review**.

## 9. Subsequent Owner decision — R21-F01 logical direction resolved

After this review, the Owner explicitly accepted Option A: an external append-only checkpoint journal outside the PostgreSQL PITR recovery boundary. This decision is recorded as DL-035 in DECISION_LOG.md. It resolves the Owner-choice portion of R21-F01; it does not mean the physical journal protocol is implemented or fully approved.

R22 now proposes the journal lifecycle, checkpoint binding, fencing, append integrity, restore selection and independent journal-recovery requirements: [R22 External Checkpoint Journal Protocol](V3-RESEARCH-ARCH-001-R22-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md). R22 remains PROPOSED. Journal storage/placement, durability, independent backup, integrity mechanism, retention and operational policy remain open.

R21 execution verdict remains PASS WITH LIMITATIONS. Data-volume device-specific behavior and power-loss durability remain NOT VERIFIED. No DDL, adapter, journal implementation or Production action is authorized.