# V3-RESEARCH-ARCH-001-R33 — Independent review

**Review date:** 2026-12-24  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R33-provision-artifact-root`  
**Task publication base:** `8d5fd777043c95c8584efe2d8ec5602d9d9fc2f7`  
**Initial BLOCKED report commit:** `533cc644e3488946295661705fe9941dcc6fe78a`  
**Follow-up report commit / execution branch HEAD:** `0c844aa1e637bed3fbb275a0b241585ca27a54e0`  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and evidence inspected

Read-only review of the R33 Channel A task, both Channel B reports, R32 independent review, R20 §§13, 15 and 18, R21 report, R23 independent review, DL-038, NEXT_ACTIONS items 71–72 and the relevant CURRENT_STATE entries.

GitHub refs and comparisons were checked. No Lab access, host command, filesystem write, database access, test, package operation or Production activity was performed by this review. Host state and command execution remain Owner-/Claude-reported evidence, not independently reproduced by ChatGPT.

## 2. Repository and deliverable verification

**PASS WITH A DOCUMENTED DEVIATION.**

The R33 task branch HEAD is `0c844aa1e637bed3fbb275a0b241585ca27a54e0`.

- Comparing the task publication checkpoint `8d5fd777043c95c8584efe2d8ec5602d9d9fc2f7` to the final report commit shows exactly two added paths: the original BLOCKED report (77 lines) and the follow-up report (96 lines). No other path changed during Claude's execution.
- Comparing the follow-up's stated execution base `533cc644e3488946295661705fe9941dcc6fe78a` to its report commit shows exactly one added path: `V3-RESEARCH-ARCH-001-R33-REPORT-1.md`.
- The first report remains unchanged. The follow-up does not overwrite or erase the earlier BLOCKED result.
- The two-report outcome is a literal deviation from the task's one-report criterion, but is the correct resolution under the repository's never-overwrite Channel B rule. The first report records the genuine blocked attempt; the follow-up records the later Owner-assisted completion. This deviation is accepted, not silently counted as literal compliance.
- At review time, `main` remained `44d82124b77f7e29da50e5b936c2f664dfe47c6e` and `development/v3-build` remained `53e63f9bfcfd5bea0061885a1238e953abba37ad`. Neither was changed.

## 3. Technical result

The follow-up report states that the target directory:

- resolves to the same data-volume filesystem identity/device recorded by R32 and not the OS volume;
- is a real directory, not a symlink;
- is owned by the unprivileged Lab account and its primary group;
- has mode `0700`;
- was empty before and after the probe;
- permitted the Lab account to create and remove one disposable probe within that directory;
- left the parent mount root unchanged.

The reported method is consistent with the narrow authorization in DL-038 and R33. The initial attempt correctly stopped when the available privilege mechanism required interactive authentication. The later privileged operation was run by the Owner, not Claude. DL-038 and R33 authorize the exact directory creation and ownership/mode operation; they do not require that the privilege be exercised by Claude personally. The report appropriately discloses who performed it and that no password passed through Claude.

**Evidence qualification:** the filesystem identity, owner/group/mode, emptiness, parent state and probe results are detailed in the follow-up report and in the Owner's message. They were not independently observed by this reviewer on the host. The verdict therefore accepts the reported result with this evidence limitation; it is not a claim of direct host verification.

## 4. Findings

### R33-R01 — Owner-run privileged command evidence is not fully reproducible (MEDIUM)

The task required sanitized command invocations and exit statuses. The follow-up identifies the operation as `mkdir -m 0700`, `chown` and `stat`, and reports that the Owner's pasted output showed the final `stat` line and authentication prompt. It does not record the complete sanitized argument forms or separate exit statuses for the create and ownership commands. The resulting directory attributes and the subsequent Lab-user probe are reported as verified, but the privileged command transcript is incomplete.

This is a documentation/evidence limitation, not evidence that the operation was incorrect. No additional host write is justified merely to improve the transcript. Preserve the limitation in the record.

### R33-R02 — Privacy-scan outcome is absent from the Channel B report (LOW)

R33 required a privacy scan and complete staged-diff inspection. The follow-up report does not state the privacy-scan result or explicitly record the staged-diff review outcome. This review found no obvious raw host, device, mount, account or private-path identifiers in the two published reports; that visual review is not a substitute for the required scan. The scan result remains NOT VERIFIED from repository evidence.

### R33-R03 — Two Channel B reports (accepted deviation)

The one-report criterion is not literally met relative to the task publication checkpoint. The first BLOCKED report is a valid historical execution result and must not be overwritten. The follow-up report is the correct append-only record of the subsequent Owner-assisted action. This deviation is accepted under the never-overwrite rule and does not invalidate the technical result.

## 5. Acceptance matrix

| Criterion | Result |
|---|---|
| Target is the same R32 data volume, not OS volume | PASS — as reported; not independently reproduced on host |
| Exactly one new directory; no existing data inspected/changed | PASS — as reported |
| Owner/group and mode `0700` | PASS — as reported |
| Lab-user create/remove probe; final directory empty | PASS — as reported |
| Sanitized report with commands, exit statuses and evidence | PASS WITH LIMITATIONS — R33-R01 |
| Exactly one Channel B report | DEVIATION — two append-only reports; rationale accepted |
| No database/package/service/configuration/code/DDL/runtime/Production activity | PASS — as reported |

The task's required privacy scan is not documented in the follow-up report (R33-R02).

## 6. Scope and safety

R33 establishes only the existence, filesystem identity, access mode and basic create/remove path of the dedicated artifact-root directory.

It does **not** establish or authorize:

- no-overwrite publication or atomic visibility;
- `renameat2(RENAME_NOREPLACE)` or hard-link fallback behavior;
- file/directory fsync ordering or restart durability;
- power-loss or device-cache durability;
- backup/restore or coordinated PostgreSQL/artifact checkpoint correctness;
- database DDL, storage adapter, journal writer, runtime integration or deployment;
- any Production action.

DL-038 remains the governing scope boundary. R20 §13 and §18.1 still require actual target-filesystem tests before relying on POSIX publication semantics. R20 §15 and §18.2 separately require coordinated backup/restore evidence. R33 does not close either gate.

## 7. Final disposition

- Directory provisioning: **ACCEPTED AS COMPLETE WITH DEVIATIONS**, based on the Owner-/Claude-reported host evidence.
- Repository scope: **VERIFIED** — two new Channel B reports only, with the second report alone added relative to its stated follow-up execution base.
- R33-R01: **MEDIUM**, command/exit-status detail incomplete.
- R33-R02: **LOW**, privacy-scan result not recorded in the report.
- R33-R03: **ACCEPTED DEVIATION**, preserving the original BLOCKED report.
- Actual target filesystem basic access: **REPORTED PASS; not independently reproduced by ChatGPT**.
- POSIX publication/fsync/restart durability: **NOT VERIFIED**.
- Power-loss durability: **NOT VERIFIED**.
- Coordinated backup/restore: **NOT VERIFIED**.
- DDL, adapter, journal writer, runtime integration and Production: **NOT AUTHORIZED**.

No tests were run in this independent review. No Lab or host changes were made.

## 8. Next justified action

The next technical evidence gate is a narrowly scoped test of POSIX publication semantics on the now-designated data volume and artifact root, following R20 §§13 and 18.1: same-filesystem staging/final visibility, no-overwrite publication under concurrency, digest/length read-back, file and directory fsync ordering, and controlled process interruption/restart. Power-loss testing must remain a separate claim and requires appropriate hardware-level conditions.

**This review does not authorize that test.** DL-038 explicitly withheld POSIX/backup tests. The next step is an Owner authorization decision defining the exact bounded test scope. Do not start a database or coordinated backup/restore proof of concept in the same task.
