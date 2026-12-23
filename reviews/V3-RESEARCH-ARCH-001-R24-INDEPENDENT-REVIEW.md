# V3-RESEARCH-ARCH-001-R24 — Independent review

**Review date:** 2026-12-23  
**Reviewed execution commit:** `cce4afc0b9da611e66a2125155fd47453adf742b`  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R24-journal-head-crash-tests`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R24-independent-review`  
**Governing decision:** DL-035  
**Protocol baseline:** R22-R1  
**Review scope:** R24 task and completion report; consistency with R22-R1 §§2, 7–11 and R23 independent review. No Lab access, test execution, harness inspection, database operation, DDL, or physical implementation.

## 1. Verdict

**PASS WITH LIMITATIONS — R24 is a useful, correctly bounded comparative experiment. The report supports the conclusion that both test-only candidates satisfied the stated process-crash commit predicate in the reported single-host experiment. It does not select A or B and does not establish power-loss durability, independent latest-head protection, whole-device rollback protection, or production readiness.**

The reported deviation is real: one helper pointer file was briefly written outside the authorized scratch directory and then removed. The report discloses it. On the evidence available, this is a bounded execution-scope deviation, not evidence that an existing file or service was touched. It must not be rewritten as full compliance with the scratch-only restriction.

## 2. Repository and deliverable verification

Compared the R24 execution branch with its stated source commit `64e770a45b55003556e0acdd3a0edcc12795625d`.

- R24 execution commit: `cce4afc0b9da611e66a2125155fd47453adf742b`.
- Exactly one changed path: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R24-REPORT.md`.
- Change: one added file, 136 lines; no other path changed.
- The report identifies the task source commit correctly.
- Current `main` ref checked during this review: `895eed68b3d69eebfd0769af6507bb5e9f4e1db9`.
- Current `development/v3-build` ref checked during this review: `53e63f9bfcfd5bea0061885a1238e953abba37ad`.

The commit, branch comparison and report contents are verified from GitHub. Lab execution, filesystem observations, test results, cleanup, privacy scan and the helper-file creation/removal are Claude's reported evidence; they were not independently reproduced on Lab. The test harness and raw results were intentionally not published under the task restrictions.

## 3. Protocol alignment

R24 is materially aligned with the R22-R1 requirements it set out to test:

- **Event/head commit predicate:** the report defines commitment as a verified head referencing the exact event sequence, identity and digest. Events beyond the head are treated as orphans; a head pointing to missing or mismatched event data fails closed.
- **Append/publication order:** A writes a framed append and fsyncs the journal; B fsyncs a staged event, publishes it with no-overwrite rename and fsyncs the event directory. Both update the head through temp-write, file fsync, rename and parent-directory fsync.
- **Serialization/fencing:** the measured normal path uses a whole-cycle `flock(LOCK_EX)` and checks the expected head/epoch token. This is a valid single-host experiment of one serialization approach, not proof of multi-host fencing or of a lock-free protocol.
- **Idempotency:** same operation/payload resolves to one logical event; same operation with a different payload is rejected as a conflict.
- **Rollback distinction:** the report correctly distinguishes event-file rollback while a sibling head copy is retained from restoring both events and head to the same older snapshot. The latter is not detected.
- **Failure domain:** the report does not claim the same-device sibling copy is an independent anchor and does not claim whole-device rollback/loss protection.

These conclusions are consistent with DL-035 and R22-R1 §§2, 7–11. In particular, R22-R1 §8 requires an independently retained latest-head commitment to claim journal-prefix rollback/truncation detection. R24's same-device test fixture demonstrates a limited detection mechanism only; it does not satisfy that physical implementation obligation.

## 4. Findings and limitations

### R24-R01 — Aggregate test count is not independently auditable (LOW)

The report states 57 cases, 57 PASS and 0 FAIL, and provides meaningful result tables. It does not provide a case inventory or a category-count breakdown that independently sums to 57. Because the harness and raw result file were not published by design, this review can verify the report's stated outcomes and internal narrative, but cannot independently reconcile the exact total or rerun the cases.

**Disposition:** accepted limitation. No request to publish the harness or raw Lab output; a future report can provide a sanitized category count if the exact test total matters.

### R24-R02 — B valid-JSON corruption path remains untested (MEDIUM)

The report explicitly says B event corruption was detected mainly as invalid JSON, and a corruption that preserves valid JSON but should be caught by chain/head digest was not separately tested. This leaves an important integrity branch unproven for B. It does not negate the reported invalid-JSON, digest-mismatch and head-binding tests, but it prevents treating B's full corruption-detection surface as demonstrated.

**Disposition:** accepted as an open evidence gap. Before selecting B for implementation, add a focused synthetic test that changes a valid JSON field while preserving parseability and verifies that the event identity/chain/head binding rejects it.

### R24-R03 — Orphan resolution remains a protocol gap (MEDIUM)

Both candidates can adopt an orphan when a retry presents the same operation and payload. A different operation is rejected while the orphan remains, and the report says no disposition policy was designed. This is a meaningful availability/recovery issue: an abandoned orphan can block future journal progress.

The experiment correctly did not invent an orphan policy. R22-R1 requires auditable idempotency, fencing and fail-closed handling, but the eventual physical design still needs a defined and authorized orphan disposition that preserves the original evidence.

**Disposition:** open. Do not resolve by silently deleting, truncating or reassigning an orphan. Define the allowed disposition and audit trail in a later design step before adapter implementation.

### R24-R04 — Same-device head copy is not an independent rollback anchor (HIGH, explicitly bounded)

The sibling head copy detects rollback of event data only while that copy remains untouched. It shares the same physical device and can be rolled back or lost with the journal. The report correctly demonstrates that restoring both event representation and head to an older snapshot is not detected.

**Disposition:** no defect in the experiment; the limitation is accurately stated. R22-R1 §8 remains open at physical level: no latest-head/valid-prefix rollback guarantee may be claimed until an independently retained anchor/replica or an explicitly authorized recovery procedure is designed and evidenced. This review does not recommend buying or adding a second device.

### R24-R05 — Scratch-only boundary was breached, then corrected (LOW)

The task prohibited writes outside the new scratch directory. The report discloses a one-line pointer file written in the home directory and removed by the next command. This is a deviation even though it was temporary. The report says no existing file was read, changed or deleted and that a final check found no leftover pointer.

**Disposition:** disclosed and bounded; no evidence in the report of lasting change or contact with existing data. Preserve the status **COMPLETE WITH DEVIATIONS**. Do not describe the execution as perfectly scratch-contained.

### R24-R06 — SIGKILL results do not prove power-loss durability (HIGH, explicitly bounded)

The tests use SIGKILL while the kernel and page cache remain running. In particular, observing the new head after rename but before directory fsync is an observation under process termination, not proof that the rename survives sudden power loss or device-cache loss.

**Disposition:** limitation correctly stated. Power-loss durability remains **NOT VERIFIED**. No physical durability claim follows from the reported crash matrix.

## 5. Comparative interpretation

The measured evidence supports only these bounded observations:

- **A:** fewer files and lower measured single-run commit time in this test; append concurrency without the lock produced duplicate sequence records and a fail-closed journal. A therefore depends strongly on correct serialization and explicit torn-tail recovery.
- **B:** no-overwrite event-slot publication produced one winner and seven `EEXIST` results in the reported no-lock slot race; it uses substantially more files and had a higher measured single-run commit time. This does not eliminate the need for serialization/fencing and idempotency control.
- **Both:** the tested head replacement produced no partial-head observations under the reported process-kill/concurrent-reader tests; both rejected stale head/epoch tokens in the tested scenarios; both detected event-prefix rollback when the head copy was retained.

The 7.25 ms versus 15.32 ms measurements are one run on one host with the experimental lock and fsync sequence. They are not a benchmark basis for selecting a format. File-count differences are real for the tested 300-event setup but are not a capacity forecast.

**No A/B selection is justified by R24 alone.** A and B have different tradeoffs, and both still depend on a physical head-anchor/failure-domain decision and an orphan-resolution rule.

## 6. Scope and safety

The report states that no existing Lab data, data-volume contents, databases, services, configuration, packages, V2, Production or bot host were accessed or changed; no sudo, network or database connection was used; and no R21 script was run. These remain implementer-reported, not independently reproduced.

No tests were run in this independent review. No Lab access, DDL, code, physical implementation, backup operation, architecture selection or Production action was performed.

## 7. Final disposition

- R24 report and one-file Git diff: **VERIFIED**.
- R24 experimental results: **ACCEPTED AS REPORTED; NOT INDEPENDENTLY RE-RUN**.
- R24 execution status: **COMPLETE WITH DEVIATIONS**, appropriately disclosed.
- Independent review: **PASS WITH LIMITATIONS**.
- A versus B: **NOT SELECTED**.
- Head-anchor placement and failure domain: **OPEN**.
- Orphan-resolution policy: **OPEN**.
- B valid-JSON corruption test: **NOT VERIFIED**.
- Power-loss durability: **NOT VERIFIED**.
- Whole-device rollback/loss protection: **NOT PROVIDED BY THIS TEST PROFILE**.
- DDL, adapter, journal implementation, deployment and Production: **NOT AUTHORIZED by R24**.

Next justified action: a bounded design comparison that carries forward R24's measured tradeoffs and closes the orphan-disposition rule and head-anchor/failure-domain options against DL-035/R22-R1. If B remains a candidate, include the focused valid-JSON corruption test in its implementation-readiness evidence. Do not start DDL or adapter implementation until the required Owner-reserved physical decisions are made.
