# V3-RESEARCH-ARCH-001-R34 — Independent review

**Review date:** 2026-12-24  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R34-target-volume-posix-tests`  
**Execution-start HEAD:** `ff0195561fdc6f5cce68090d51267b188e121787`  
**Report commit:** `bb7d4df23734a506786a3f5785e94c2a0b0e6ae8`  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and evidence inspected

Read-only independent review of the R34 Channel A task, R34 Channel B report, R33 independent review and follow-up report, R20 §§13, 15 and 18.1–18.2, R21 POSIX evidence, DL-038/DL-039, NEXT_ACTIONS items 73–74 and the relevant CURRENT_STATE entries.

GitHub branch refs, report content and the exact execution-base comparison were checked. No Lab access, host command, filesystem write, database access, test rerun, package operation or Production activity was performed by this reviewer. Host state and execution results remain Claude-reported evidence, not independently reproduced by ChatGPT.

## 2. Repository and deliverable verification

**PASS.**

Comparing execution-start HEAD `ff0195561fdc6f5cce68090d51267b188e121787` to report commit `bb7d4df23734a506786a3f5785e94c2a0b0e6ae8` shows exactly one path added:

- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R34-REPORT.md`

No other execution path changed. The task branch HEAD is the report commit. At review time:

- `main` = `44d82124b77f7e29da50e5b936c2f664dfe47c6e`
- `development/v3-build` = `53e63f9bfcfd5bea0061885a1238e953abba37ad`

Neither was changed by R34.

## 3. Technical result assessment

**The reported results are internally coherent and address the R34 acceptance criteria within their stated test conditions.**

### 3.1 Target and isolation

The report states that all read-only preconditions passed before the first write: the R33 root was a real directory, Lab-owned, mode `0700`, empty, and matched the R32 data-volume device/filesystem identity. It reports one temporary workspace directly under that root, synthetic payloads only, no inspection of sibling research data, and cleanup leaving the artifact root empty.

These are host-execution claims from the report; they were not independently observed by ChatGPT. The report's sanitized identity comparison is appropriate and avoids publishing private device identifiers.

### 3.2 No-overwrite publication and concurrency

The report identifies the actual primitive as Linux `renameat2(..., RENAME_NOREPLACE)`, invoked through the C library. It records a direct conflict check in which the second publication returned `EEXIST` and did not alter the winner.

The full 100 × 8 run reports:
- 800 attempts;
- 100 successful publications, exactly one per round;
- 700 `EEXIST` conflicts;
- zero unexpected errors;
- no winner digest/length mismatch and no loser modification.

This directly tests the no-overwrite concurrency requirement in R20 §18.1 on the designated target volume. It does not test the hard-link fallback, ordinary overwrite rename, other filesystems or other storage layers. No fallback was selected, consistent with the task.

### 3.3 Reader visibility and integrity

The 5,307 reported observations consist of 4,030 absent-final observations and 1,277 complete digest/length-valid observations, with zero invalid observations. The report correctly qualifies this as polling evidence rather than proof that no unobserved partial state could ever occur.

The digest/length self-check with a flipped byte and truncated copy is useful supporting evidence. The test is bounded to the generated synthetic payloads.

### 3.4 Durability ordering

The separate `strace` run reports the required observed order:

1. create/open staging file and write payload;
2. `fsync` staging file;
3. `renameat2(RENAME_NOREPLACE)`;
4. open final directory;
5. `fsync` final directory;
6. read back and verify digest/length.

Reported syscall return values are successful. This is the evidence R20 §13 and §18.1 require for the syscall ordering under this test. The report correctly distinguishes syscall order/return from data reaching nonvolatile device media.

### 3.5 Process interruption

The report records 20 SIGKILL iterations at each of three boundaries (60 total), followed by a separate verifier process. The pre-publication boundary left the final name absent; the two post-publication boundaries showed a complete digest-valid object.

The report explicitly does not equate this with host crash, kernel crash, device reset, cache loss or power-loss durability. That qualification is essential and correct. The B2 observation is page-cache visibility, not proof of persistence after power loss.

## 4. Findings and deviations

### R34-R01 — Required privacy-scan and hook outcomes are absent from the report (LOW)

The Channel A task explicitly required the Channel B report to include privacy-scan and hook outcomes. The report does not record either result. The Owner's completion message states that the privacy scan was clean and the hook passed without bypass, but those statements are not present in the published evidence artifact.

This is a documentation omission, not evidence that either check failed. The results remain Owner-reported and are not independently verifiable from the report. Do not rewrite the published report; preserve this limitation in the review/state record.

### R34-R02 — Harness and exact command transcript are not retained (LOW)

The report describes the Python 3.14.4 harness, subcommands, file creation flags, syscall invocation, cleanup strategy and outcomes, but the harness source was deleted and the report gives a summarized command sequence rather than exact sanitized command lines with separate exit statuses for every command.

The first concurrency attempt's harness error and exact-name cleanup are disclosed. The complete rerun's totals are clearly separated from the failed first attempt. No evidence in the report suggests that failed-run results were mixed into the final totals. Nevertheless, independent reproduction of the precise harness is not possible from the retained repository artifact alone.

This is accepted as an evidence/reproducibility limitation. No additional Lab write is justified solely to recreate the harness.

### R34-R03 — Report commit identity omitted inside report (LOW)

The report says the report commit SHA is supplied in the Owner message rather than recording it in the report. The SHA is independently available from the GitHub branch and is recorded in this review. This does not affect the test result or branch comparison, but the report itself does not fully satisfy the task's requested commit metadata.

### R34-R04 — Initial harness failure and rerun (accepted deviation)

The first concurrency attempt stopped in round 0 because the reader-count argument was a string. Eight staging files were reportedly removed by exact known names, the workspace was checked empty, and the full test reran from round 0. Only the complete rerun is counted. This is a properly disclosed deviation; it is not counted as a test pass or silently hidden.

### R34-R05 — Compiler availability without C harness (accepted deviation)

The task checked that `gcc` was installed but did not require a C implementation. Calling the real `renameat2` through the C library from Python is a valid way to exercise the syscall. The `strace` evidence supports that the intended primitive was called. This is not a semantic deviation in the tested operation.

## 5. Acceptance criteria disposition

| Criterion | Independent disposition |
|---|---|
| Correct R33/R32 target and preconditions | PASS — reported evidence accepted; not independently reproduced |
| All writes confined to one workspace | PASS — reported; cleanup and empty root stated |
| Same-filesystem staging/final | PASS — device and filesystem identity reported equal |
| 100 × 8 no-overwrite concurrency | PASS — 100 successes, 700 EEXIST, 0 unexpected errors |
| Reader visibility and digest/length | PASS WITH LIMITATION — 0 invalid among 5,307 sampled observations |
| File fsync → no-replace publish → directory fsync | PASS — order and successful returns reported from strace |
| Process-kill/restart | PASS — process-level evidence only |
| Cleanup and empty artifact root | PASS — reported |
| Exactly one Channel B report | PASS — exact one-path diff verified |
| No excluded activity | NO CONTRARY EVIDENCE; execution claims remain implementer-reported |

## 6. What R34 establishes — and does not establish

R34 provides the first reported POSIX publication evidence on the actual R32 data-volume filesystem, rather than relying on the earlier R21 OS-volume tests. It supports the tested behavior of `renameat2(RENAME_NOREPLACE)`, same-filesystem staging/final placement, the tested concurrent-writer conflict behavior, read-back integrity, and the observed file/directory fsync syscall order on this host and mount.

It does **not** establish:
- power-loss or device write-cache durability;
- behavior after host/kernel crash, device reset or hardware fault;
- ext4 data-mode or journal configuration guarantees beyond the reported mount observation;
- hard-link fallback semantics;
- behavior on other filesystems, mounts, devices or multi-host setups;
- a production backend selection, journal implementation, schema/DDL, adapter or runtime integration;
- coordinated PostgreSQL/artifact backup and restore correctness.

The R34 test does not close R20 §15 or §18.2. The coordinated checkpoint proof remains a separate prerequisite before DDL/adapter implementation.

## 7. Final disposition

**R34: PASS WITH LIMITATIONS.**

The technical test results are accepted as reported and the repository scope is verified. The disclosed harness failure/rerun and Python/C-library implementation are acceptable deviations. R34-R01 through R34-R03 are documentation/reproducibility limitations to retain in the record; they do not justify repeating the host test.

No backend is selected. No power-loss claim is made. No database, backup/restore, DDL, adapter, journal writer, runtime integration or Production action is authorized by this review.

## 8. Next justified action

The next evidence gate before DDL/adapter implementation is a separately scoped, disposable coordinated PostgreSQL/artifact checkpoint and restore proof of concept under R20 §§15 and 18.2. It must bind one PostgreSQL recovery anchor to one complete immutable artifact manifest, verify both backup sides, and demonstrate that only the fully reconciled checkpoint becomes recoverable. This requires a separate bounded task and explicit Owner authorization before any database or backup/restore activity. Do not combine it with R34 or infer that R34 authorized it.
