# V3-RESEARCH-ARCH-001-R35 — Independent review

**Review date:** 2026-12-24  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R35-coordinated-checkpoint-restore`  
**Execution-start HEAD:** `2c797cfbc2652e758e6436b99fb1ff18b5411257`  
**Execution/report HEAD:** `61cfe79580ee5edcb9bd8c20dbac1d14f02e300b`  
**Owner authorization:** `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R35-2026-12-24-owner-execution-authorization.md`  
**Review base:** `61cfe79580ee5edcb9bd8c20dbac1d14f02e300b`

## Verdict

**PASS WITH LIMITATIONS.**

R35 provides a coherent, bounded proof of the coordinated PostgreSQL/artifact checkpoint and restore contract on the actual R33/R32 data-volume target. The report describes a successful restore to the named PostgreSQL recovery point, exact equality between the restored finalized-reference set and the immutable manifest, verification of all 21 artifact objects, exclusion of the two post-anchor references, journal independence from PostgreSQL PITR, and fail-closed rejection of incomplete or inconsistent states.

The disclosed harness defects were contained within the disposable cluster and do not invalidate the reported successful checkpoint/restore result. Two documentation/task-definition qualifications are recorded below. This verdict accepts R35 as evidence for the tested single-host, synthetic, process-level profile only; it does not approve a production backend, journal format, DDL, adapter, power-loss guarantee or deployment.

## 1. Independent repository verification

Compared the execution-start HEAD `2c797cfbc2652e758e6436b99fb1ff18b5411257` with execution HEAD `61cfe79580ee5edcb9bd8c20dbac1d14f02e300b`.

Exactly one path was added:
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R35-REPORT.md`

No other execution path changed. The task branch still identifies the explicit Owner authorization. The reported `main` ref is `44d82124b77f7e29da50e5b936c2f664dfe47c6e`; `development/v3-build` is `53e63f9bfcfd5bea0061885a1238e953abba37ad`. Neither is the execution target and neither was changed by R35.

The report was read from the published GitHub branch. Lab operations, raw harness output and the disposable workspace were not independently reproduced by this review. Execution measurements and host-side observations are therefore assessed as Claude-reported evidence, cross-checked for internal consistency against the governing repository contracts.

## 2. Acceptance assessment

| Requirement | Review result | Basis |
|---|---|---|
| Owner authorization and exact execution-start HEAD | PASS | Exact authorization handoff and HEAD are identified. |
| Target-root and tool preconditions | PASS WITH LIMITATIONS | Report records root identity/permissions/emptiness, filesystem identity and PostgreSQL 18.7 tool inventory before writes. Not independently re-run. |
| Single isolated workspace and cleanup | PASS WITH LIMITATIONS | Report records all persistent test layout under one workspace, both clusters stopped, no remaining R35 processes, workspace removed and root empty. Outside-write check is explicitly limited to timestamp counts in two searched locations, not proof of absence of every possible external write. |
| Consistent cut and PostgreSQL recovery anchor | PASS | Named restore point `r35_cp_0001`, LSN and archived WAL segment are identified; the later restore log reports recovery stopping at that named point. |
| Backup verification | PASS WITH LIMITATIONS | `pg_basebackup` and `pg_verifybackup` are reported successful. The original stage output was lost; the verification was rerun and reconstructed from persisted state. The report does not preserve a separate direct `pg_waldump` output, but the successful restore to the exact named restore point provides corroborating evidence that the required WAL was usable. |
| Manifest and artifact backup | PASS | 21 synthetic finalized references, manifest and artifact backup are bound; all 21 objects are reported to match digest and byte length after restore. |
| Four-event journal and bindings | PASS | Required four events occur in the accepted order, bind the same checkpoint/epoch/fence/anchor/manifest/database-backup/artifact-backup identities, and RECOVERABLE is the only positive selector. |
| Idempotency, fencing and head commitment | PASS WITH LIMITATIONS | Same-operation/same-payload is idempotent; changed payload, stale fence, epoch mismatch and stale/truncated head cases fail closed. Journal/head fixtures share one workspace and filesystem as explicitly allowed; no independent failure domain is proven. |
| Incomplete/mismatched-state selector | PASS WITH LIMITATIONS | Each enumerated fixture is reported rejected, and a valid control is selected. There is a count discrepancy recorded as R35-R01 below. |
| Exact restore and post-anchor exclusion | PASS | Restored database contains exactly the 21 manifest references; references 22 and 23 are absent; all artifact digests/lengths match. |
| Negative-control quarantine | PASS | In the separate negative-control restore, only synthetic references 3 and 7 are quarantined; 19 remain FINALIZED; pristine backup and journal remain unchanged. |
| Restrictions / no Production impact | PASS AS REPORTED | Report states no sudo, network, existing service/database, research data, package, configuration or Production access. This is bounded by the disclosed workspace and timestamp checks, not an independently observed host audit. |
| Required deliverable and report | PASS WITH LIMITATIONS | Exactly one Channel B file was added and the report discloses deviations, limitations and cleanup. |

## 3. Findings

### R35-R01 — LOW: failure-case total is off by one

The report says “26 of 26” non-control states were rejected. Counting the individually enumerated cases gives **27**:
- D1a and D1b: 2;
- D2–D5: 4;
- D6a–D6j: 10;
- D7a–D7e: 5;
- D8a–D8f: 6.

Total: 27. The table reports a fail-closed result for every listed case, so this is a summary-count/documentation error, not evidence of a failed selector case. Correct the count append-only if the report is revised; do not rerun the tests solely for this correction.

### R35-R02 — LOW: restore-cluster count ambiguity originated in the task

The task's approved-scope paragraph described one disposable restore cluster, while its detailed workspace layout and separate negative-control restore requirement named `pgdata_restore1` and `pgdata_restore2`. The report used two restore clusters, consistent with the detailed layout and the need to keep the pristine restore separate from the negative-control restore. Both were disposable and inside the single workspace. This is a task-wording inconsistency, not an execution scope expansion. Future task definitions should use consistent counts.

### R35-R03 — MEDIUM: one stage's original harness output was lost and reconstructed

The barrier harness killed its client while the server-side session retained the table lock. The report correctly does not rely on the precomputed `barrier_released` flag. It records termination of the stuck backend only in the disposable cluster, a lock-timeout control insert, a read-only check of zero remaining exclusive locks, 23 final rows, and the expected two post-anchor references. It also reran `pg_verifybackup` and reconciled the persisted journal/state/log evidence. The successful restore to the exact anchor and the 21-object manifest equality are strong downstream checks.

This deviation is contained and transparently disclosed. However, the lost stage JSON is not original-run evidence, and the reconstructed pg_waldump check is indirect. The report must not describe those lost outputs as preserved original output. Its current wording does not do so.

### R35-R04 — LOW: hard-coded order flag correctly excluded

The `two_verified_orders_both_ok` field was hard-coded and is not accepted as test evidence. The report separately states that the reversed order of the two side-verification events was exercised with a scratch fixture and accepted. This distinction is correct; the hard-coded flag must not be cited as a passing test in later documentation.

### R35-R05 — LOW: PREPARING timing is disclosed and consistent with the accepted cut contract

The harness appended PREPARING after the cut, anchor, manifest and artifact-backup copy existed. R22-R1 §4 requires the anchor and complete manifest to be bound by PREPARING before the finalization barrier is released; it does not prohibit the artifact backup copy from already existing. The report states that the barrier remained held through the backup, anchor, manifest and artifact copy, and that post-anchor references were added only after the barrier ended. The journal's four logical events remain in the DL-037 order. No contradiction with the accepted ordering is established by the report.

## 4. Governing-contract cross-check

- **DL-035:** the external journal is authoritative outside the PostgreSQL PITR boundary. R35's journal and head commitment are outside PGDATA/PITR; PostgreSQL restore did not erase them. The journal/head remain same-workspace/same-device fixtures, which DL-035 permits as a logical test and explicitly does not treat as a second failure domain.
- **DL-036 / R20 §§6, 15, 18.2:** the barrier, exact recovery anchor, immutable manifest, final recoverability publication and post-restore quarantine disposition are represented in the test. The negative control quarantines only missing/corrupt synthetic references.
- **DL-037:** the four required events, either order for the two verification events, idempotent same-operation append, changed-payload conflict, strictly increasing sequence and local latest-head commitment are represented. The test does not select a physical journal format or Candidate C.
- **R22-R1:** the report's selector rejects incomplete, mismatched, truncated, stale-head and corrupt-object cases. R22-R1 remains PROPOSED as a full protocol; R35 does not convert it into an approved schema or implementation.

## 5. Residual limitations — not closed by R35

1. No power-loss, device-cache, reboot, kernel-crash or hardware-fault evidence.
2. Journal and latest-head commitment share one filesystem/workspace; whole-device loss or joint rollback remains unprotected.
3. No production journal format, backend, path, schema, DDL, adapter, journal writer or runtime integration is selected or approved.
4. The journal-ahead-of-head crash window is designed to fail closed but was not crash-injected; repair/retry semantics remain unresolved.
5. The test covers one checkpoint, 21 pre-anchor references, two post-anchor references and small synthetic objects; it gives no scale, performance, retention, RPO or RTO result.
6. The barrier is a bounded table-lock/single-writer test; concurrent finalization straddling the cut and production workload impact remain unverified.
7. D1's ATTEMPT relationship cardinality/schema and D2's journal schema remain open at schema level. DL-037 settles the logical separation of research-execution and artifact-production ATTEMPT identities, not their schema cardinality. The D3 journal-ahead-of-head repair window remains open despite DL-037's initial retry/epoch policy.

## 6. Disposition and next gate

R35 is accepted as **COMPLETE WITH DEVIATIONS — PASS WITH LIMITATIONS**. R35-R01 is a documentation count correction only; R35-R02 is a task wording inconsistency; R35-R03 through R35-R05 are bounded and disclosed. No further Lab run is required solely for these findings.

Before DDL or adapter implementation, the next design task should reconcile the remaining schema-level questions against DL-035–DL-037 and R22-R1, without assuming that a proposed schema is already approved. In particular:
- specify the journal event/identity fields and immutable append model;
- define the crash window where an event is durable but the latest-head commitment is not;
- map the accepted logical ATTEMPT separation to explicit references without inventing a 1:1 relationship;
- keep the journal physical failure domain, power-loss guarantee, backup product, retention and operational recovery policy explicitly unresolved unless the Owner decides otherwise.

No changes to `DECISION_LOG.md` are warranted: this review records evidence and does not make a new Owner decision.

## 7. Review scope and non-actions

This review used the published task branch, the R35 task and authorization, R35 report, DL-035–DL-039, R20 §§6/15/18.2, R21 evidence and R22-R1. No Lab access, database connection, backup/restore, scripts, tests, production access or external retrieval were used. No execution result is claimed as independently reproduced.

**Final verdict: PASS WITH LIMITATIONS.**
