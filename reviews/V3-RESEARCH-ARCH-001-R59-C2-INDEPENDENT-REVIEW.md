# V3-RESEARCH-ARCH-001-R59-C2 — Independent review

**Verdict: PASS WITH LIMITATIONS**

**Review basis**
- Repository: `SpartanLarva/Pi-Shadow-V3`
- Reviewed task branch: `task/V3-RESEARCH-ARCH-001-R59-C2-f5-active-hold-precedence`
- Reviewed tip: `3f84cc787c11e7a3153d48d6a2891340872f281f`
- Execution-start tip reported and verified in the task lineage: `1f0a78e7bc02663656d44e31f814676e1fbfa5c9`
- Source commit: `c56ac129bf363333f2e38a35dbd089b628234cda`
- Harness correction: `6e045a9dd629017667a5376401ef8a660db65712`
- Evidence/report commit: `3f84cc787c11e7a3153d48d6a2891340872f281f`
- Comparison from execution-start tip to reviewed tip: 3 commits ahead, 0 behind. Exactly seven changed paths: F5 SQL, two F5 offline test files, F5 Lab harness, two R59-C2 evidence files and the Channel B report. No helper, F4 source/test, DDL, state or decision-log file changed in Claude's task delta.

## 1. Scope and governing decisions

Reviewed the R59-C2 Channel A task, the Owner-accepted DL-066/DL-067 clarification, the F5 SQL and tests, the complete source/harness commit patches, the harness correction, the report and the published run record.

The implementation is within the approved F5-only scope:
- DL-066: 22023 is used only for the three named F5 invocation-argument rules, whose invalidity is independent of persisted state.
- DL-067: P0 first; slot lock; hold decision under the slot lock; skip F5 incident-only semantic validation on a valid active hold; still validate and, where eligible, close the optional attempt in either path.
- DL-065: missing slot, missing attempt, foreign-slot attempt, missing attempt history and inconsistent hold/event state remain integrity errors.
- No new result code, table, column, index, trigger, role, grant or persistence mechanism was introduced.

## 2. Source review — PASS

The F5 function body was reviewed in full.

1. `rss.barrier_open()` is the first executable statement and returns the existing P0 result before locks, validation or writes. There is one barrier check.
2. The slot is locked before the latest event is read and before the active-hold decision. Missing slot raises `integrity_constraint_violation`.
3. With `slot_state = 'CONFLICT_HOLD'`, the latest event must exist and be `CONFLICT_HOLD_ENTERED`; otherwise the function raises the integrity condition. The existing incident ID is reused.
4. The three F5 semantic argument checks occur only in the no-active-hold branch, after the slot lock and before the optional attempt lock. They retain the three accepted `22023` cases.
5. The optional attempt is locked after the slot, checked for existence, same-slot ownership and transition history in both hold branches. CREATED/RUNNING attempts are closed to ABORTED with `CONFLICT_HOLD_OPENED` and `is_current=false`; terminal attempts are unchanged.
6. First-hold incident/event/projection writes are guarded by `IF NOT v_hold_active` and occur only after argument and optional-attempt validation. The active-hold path does not add an incident/event or update the slot projection.
7. No generation table is read or written by F5. The existing immediate generation foreign keys continue to enforce that CONTENT_DIGEST_MISMATCH references existing same-slot generations.
8. No catch-all handler or unclassified RAISE was introduced. The function retains the existing result vocabulary and transaction boundary.

The SQL diff is limited to the intended F5 ordering and branch restructuring. The test diffs correctly replace the former argument-before-slot assertions with the DL-067 ordering and add active-hold/attempt coverage. The F4 SQL body and F4 test file were not changed.

## 3. Offline tests and mutation checks — PASS AS REPORTED

Claude reports the combined F5, C1 and F4 suite passed 53 tests and four source mutations were detected. The mutation set targets argument-before-lock, argument validation under an active hold, writes in the active-hold branch and skipped attempt validation. The source-level tests explicitly disclaim PL/pgSQL/runtime proof; that distinction is correct.

The independent reviewer did not execute pytest in this environment. Therefore the 53-pass and mutation results are accepted as task-reported evidence, not claimed as independently rerun.

## 4. Lab behavior and security evidence — PASS WITH EVIDENCE LIMITATION

The harness source was reviewed, including:
- explicit PostgreSQL verbose error output and extraction/comparison of actual five-character SQLSTATE values;
- first-hold and repeated-hold behavior;
- unsupported and mismatched incident arguments on active and no-hold paths;
- missing/foreign/history-less optional attempts;
- attempt closure and terminal-attempt preservation;
- inconsistent projection/event rejection;
- same-slot lock-wait/concurrency cases;
- role/ACL and read-only catalog checks.

The run record reports a first run of 97/99 due to a harness snapshot being taken before attempt seeding. The failure was retained. The one-line harness correction moves the snapshot after seeding. The second run on the same persistent V3-only PostgreSQL 18.7 cluster/database reports 99/99, exit 0, with actual SQLSTATE values recorded in a JSON results file. The report also records F4 body MD5 unchanged, F5 ownership/SECURITY DEFINER/configuration, expected EXECUTE ACL, no PUBLIC EXECUTE, no writer table privileges, zero TCP listeners, cluster stopped and PGDATA retained. Earlier synthetic rows were not deleted.

**Limitation:** the per-check JSON and raw stdout/stderr remain on the Lab host. The repository contains a hand-assembled stdout transcription and a sanitized run record with hashes, not the byte-exact raw JSON or raw stdout. The hashes and run metadata are useful lineage, but this reviewer cannot independently inspect the raw per-check SQLSTATE records or reproduce the run from the repository alone. No Lab run was independently repeated as part of this review. The 99/99 result is therefore accepted as Claude-reported Lab evidence, not independently reproduced evidence.

The run-1 harness defect is disclosed rather than hidden. No evidence of an F5 source defect was identified in the retained run-1 report; the final accepted run is the corrected run 2.

## 5. Contract boundary requiring Owner clarification — OPEN, non-blocking to this scoped code review

DL-067 says the active hold skips validation of the new incident-only arguments. The F5 function does skip its own semantic checks for `p_reason`, generation-ID combinations and evidence-reference storage/lookup once execution has entered the function body.

However, PostgreSQL resolves and coerces typed function arguments before entering the PL/pgSQL body. The signature uses domain types `rss.reason_code` and `rss.opaque_ref`, and UUID parameters. A value that fails the input/domain conversion or domain CHECK cannot reach the active-hold branch and therefore cannot be ignored by this function. The Lab tests exercise domain-valid but F5-unsupported values (for example `EXECUTION_FAILED`) and valid UUIDs, not values rejected by parameter coercion.

This is not a defect in the current body and should not be “fixed” by changing the signature or domain definitions under this task. The Owner should confirm that DL-067's “ignore” means **skip F5-level semantic validation after successful PostgreSQL argument coercion**, while normal type/domain input validation still applies before function entry. If that is the intended reading, record a narrow clarification in the existing F5 clarification/decision record; do not broaden the task to schema changes.

## 6. Deviations and remaining limitations

- Execution-start SHA in the original task was corrected by an addendum; Claude used the actual live remote tip.
- Run 1 failed 2 harness checks due to snapshot timing; the defect was fixed in a separate commit and the failed run retained.
- The stdout transcription is hand-assembled. Raw output and JSON are host-only.
- No independent runtime rerun or pytest rerun was performed by this reviewer.
- This review covers the R59-C2 delta and its evidence. It does not approve the whole R50-C1 design, other F writers, overall system readiness, rollout, deployment or Production.

## 7. Conclusion

No blocking source or harness defect was identified in the reviewed R59-C2 change. The source order matches the accepted DL-066/DL-067 contract, and the reported offline and same-cluster Lab results cover the key active-hold and optional-attempt cases.

**PASS WITH LIMITATIONS** is appropriate. R59-C2's implementation and verification work may be treated as independently reviewed within its scope, but F5 should not be marked globally accepted until the Owner resolves the typed-argument coercion boundary and the project acceptance record reflects the remaining evidence limitation. No merge to `main`, change to `development/v3-build`, rollout or Production authorization is implied.
