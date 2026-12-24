# V3-RESEARCH-ARCH-001-R34 — Target-volume POSIX publication evidence

**Task ID:** V3-RESEARCH-ARCH-001-R34  
**Date issued:** 2026-12-24  
**Issued by:** ChatGPT, within explicit Owner authorization recorded as DL-039  
**Priority:** P0  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R34-target-volume-posix-tests`  
**Execution base:** record the exact task-branch HEAD at the start of Claude's execution; do not substitute the earlier setup base.

## Objective

Run a bounded, synthetic, non-production test of the actual R33 artifact-root filesystem to establish evidence for same-filesystem staging/final visibility, Linux no-overwrite publication, concurrent-writer conflict behavior, digest/length read-back, file/directory fsync ordering, and controlled process interruption/restart.

This task is an evidence experiment only. It does not select a storage backend, journal format, adapter, implementation, schema or deployment design.

## Owner authorization

On 2026-12-24 the Owner explicitly authorized the bounded R34 target-volume POSIX test described in NEXT_ACTIONS item 73. DL-039 records this exact authorization.

The authorization permits synthetic test writes only inside one temporary test workspace created beneath the already-provisioned R33 artifact root on the Owner-selected R32 data volume. The workspace and all generated files must be removed before completion, leaving the artifact root empty.

No privilege escalation is authorized or needed. Execute as the existing unprivileged Lab account only.

## Governing context

- R33 independent review: `reviews/V3-RESEARCH-ARCH-001-R33-independent-review.md`.
- R33 follow-up report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R33-REPORT-1.md`.
- R33 task: `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R33_2026-12-24_provision-approved-artifact-root.md`.
- R20 §§13, 18.1: `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md`.
- R21 POSIX evidence (OS-volume tests only; not evidence for the R32 data-volume device): `reviews/V3-RESEARCH-ARCH-001-R21-POSIX-AND-CHECKPOINT-EVIDENCE.md`.
- DL-038 selects the R32 data volume and provisions the artifact root; it did not itself authorize tests.
- DL-039 authorizes only this bounded R34 test. R20's no-overwrite and durability requirements remain the acceptance reference.

## Scope

### A. Preconditions — read-only

1. Re-identify the exact R33 artifact root using the existing R33 task/report and host state. Do not guess or reconstruct its private host path from public placeholders.
2. As the Lab account, verify:
   - the path exists as a real directory, not a symlink;
   - it is still on the same data-volume filesystem identified by R32/R33, not the OS volume;
   - owner/group are the Lab account and its primary group;
   - mode is exactly `0700`;
   - the artifact root is empty before the test.
3. Record filesystem type, relevant mount options, kernel/OS and required tool versions in sanitized form.
4. Confirm the test tools already exist. In particular, check for `gcc` and `strace`. Do not install packages or alter configuration.
5. If the root identity, filesystem identity, owner/group/mode or empty state is not as expected, stop before any write. Do not list or inspect sibling directories or any existing research data. Do not delete unexpected content.

### B. Isolated test workspace

1. Create exactly one uniquely named temporary workspace directory directly beneath the R33 artifact root, mode `0700`.
2. All scripts, binaries, staging objects, final objects, traces and test output must remain inside this workspace. Set temporary-file environment variables to workspace-local locations where applicable.
3. Use synthetic deterministic payloads only. Do not read, copy, reference or modify research artifacts, market data, credentials, guarded data or existing files.
4. No writes are permitted outside this workspace and the workspace's parent artifact root. Do not write to home, `/tmp`, the OS volume, existing research-data directories or any other location.
5. Do not create a database, connect to PostgreSQL, or interact with any existing service.

### C. POSIX publication and concurrency tests

Use Linux `renameat2(..., RENAME_NOREPLACE)` as the primary candidate, consistent with R20 §18.1.

1. Verify staging and final locations are beneath the same test workspace and report their device/filesystem identity match.
2. Verify a successful publication makes the complete object visible at the final name, with no intermediate partial final object observed by concurrent readers.
3. Verify no-overwrite behavior when the destination already exists: the second publisher must receive an explicit `EEXIST`/conflict result and must not replace the first publisher's bytes.
4. Run a bounded concurrency test of **100 rounds × 8 competing writers** targeting the same final name per round. Each writer must use a distinct staging object and distinct synthetic payload.
   - Exactly one writer succeeds per round.
   - Every other writer receives the expected already-exists/conflict result.
   - The final object matches the winning writer's complete digest and byte length.
   - No losing writer changes or replaces the winner's bytes.
   - Preserve and report all unexpected errors; do not count them as conflicts.
5. Run concurrent-reader visibility checks during publication. A reader may observe no final object or a complete valid object; it must never accept partial bytes or a digest/length mismatch.
6. Do not use ordinary overwriting `rename(2)` as a fallback. If `renameat2(RENAME_NOREPLACE)` is unsupported or does not behave as required, stop that test path, report the exact result, and do not silently substitute another primitive. Do not select or implement the hard-link fallback in this task.
7. Do not claim that a passing syscall test alone selects a production backend or proves all POSIX semantics.

### D. File/directory fsync ordering and read-back

1. Exercise the sequence: create/write staging file → `fsync` staging file → no-replace publication → `fsync` containing directory → read back final object → verify digest and byte length.
2. Capture actual syscall ordering with the already-installed `strace` if available. Keep trace output inside the test workspace.
3. Record syscall return statuses and verify the observed order, not merely the intended source-code order.
4. If `strace` is unavailable or cannot capture the required sequence, do not install or substitute tools; mark the ordering evidence NOT VERIFIED and disclose the limitation.
5. Verify final read-back bytes, digest and length for every completed test case.

### E. Controlled process interruption/restart

Use process-level `SIGKILL` only, at bounded, explicitly named boundaries:
- after staging-file fsync but before publication;
- after publication but before containing-directory fsync;
- after containing-directory fsync.

After each kill, start a separate verifier process and record whether the final object is absent or present. If present, verify it is complete and matches the expected digest/length. For the pre-directory-fsync boundary, absence or presence may be observed; do not claim power-loss durability from either outcome. After the directory-fsync boundary, verify the final object remains visible and complete to the restarted process.

A process restart is not a host reboot, kernel crash, device reset or power-loss test. Do not reboot, crash the host/kernel, detach/reset devices or manipulate device caches.

### F. Cleanup

1. Stop and reap every test process.
2. Remove only files and directories created by this R34 run, using the exact workspace path and known generated names. Do not use broad recursive cleanup against any parent or other path.
3. Verify the workspace is removed and the R33 artifact root is empty again.
4. If cleanup cannot be completed safely, stop and report the exact remaining R34-owned paths; do not delete anything whose ownership by this run is uncertain.

## Explicit exclusions

This task does NOT authorize:
- power-loss, device-cache, host reboot, kernel crash, device reset or hardware fault-injection tests;
- PostgreSQL connection, database, backup, PITR, restore or coordinated checkpoint tests;
- package installation, service operation, configuration changes, sudo or other privilege escalation;
- writes outside the one temporary workspace beneath the R33 artifact root;
- reading or writing existing research artifacts, market/guarded data, credentials or secrets;
- DDL, schema, adapter, journal writer, runtime integration, V2 migration, deployment or Production activity;
- selection of a backend, publication fallback, journal physical location, retention, RPO/RTO or any new architecture/policy.

A passing process-kill test must not be described as proof of power-loss durability. A passing test on this actual volume is evidence only for the tested host, kernel, filesystem, mount configuration, syscall path and test conditions.

## Expected deliverables

Exactly one new Channel B report:

`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R34-REPORT.md`

The report must include:
- actual execution-start HEAD and report commit;
- sanitized OS/kernel/filesystem/mount/tool observations;
- precondition results and confirmation that no existing content was inspected;
- exact sanitized command invocations, exit statuses and concise outputs;
- syscall primitive and error results;
- concurrency totals (successes, conflicts, unexpected errors) across all 100 × 8 attempts;
- reader visibility observations and digest/length verification results;
- observed file-fsync → publication → directory-fsync syscall order, or NOT VERIFIED;
- each process-kill boundary, post-restart state and verification result;
- exact cleanup result and confirmation that the artifact root is empty;
- privacy scan and hook outcomes;
- deviations, limitations and any unexpected findings.

No other repository file is to be changed by Claude's execution. Preserve the task branch setup files and do not edit prior reports/reviews.

## Acceptance criteria

1. All preconditions pass before the first write; the target is the exact R33 root on the R32 data volume.
2. All test writes remain inside one temporary workspace beneath that root.
3. Same-filesystem staging/final identity is demonstrated.
4. The 100 × 8 concurrency test has exactly one successful no-replace publisher per round, with explicit conflict results for all losers and unchanged winner bytes.
5. Concurrent readers observe only absence or complete digest-valid final objects.
6. File fsync, no-replace publication and directory fsync are observed in the required order, or the limitation is explicitly marked NOT VERIFIED.
7. Process-kill/restart results are reported separately from power-loss durability.
8. All R34-owned temporary files/processes are cleaned up; the artifact root is empty at completion.
9. Exactly one Channel B report is added relative to Claude's actual execution-start HEAD.
10. No excluded activity occurs.

## Required verification and stop conditions

- Before writing, confirm the task branch HEAD and record it as execution base.
- If any precondition fails, stop before creating the workspace.
- If the no-replace primitive is unavailable or produces unexpected semantics, stop that test path; no overwrite fallback.
- Do not improvise around missing tools or permissions; mark the relevant evidence NOT VERIFIED.
- Review the complete staged diff, run the repository privacy scan and required hook without bypass, and verify only the Channel B report is added by Claude.
- Report actual results, not intended behavior. Tests must be reported as run only if they were actually executed.
- ChatGPT will independently review the report, branch diff and evidence. R34 does not authorize implementation work.
