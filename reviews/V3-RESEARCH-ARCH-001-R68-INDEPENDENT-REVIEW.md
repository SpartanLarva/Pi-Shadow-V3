# V3-RESEARCH-ARCH-001-R68 — Independent review

**Review status:** PASS WITH LIMITATIONS — R68 accepted for its bounded F1 Y09 correction; Lab execution figures remain Claude-reported and are not independently reproduced.
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R68-F1-Y09-CONCURRENCY-CORRECTION`
**Reviewed tip:** `c19aa38b70b2d8267469e65c9c4474a283577e2b`
**Task start HEAD:** `fbbabcf874e63226064af5b79da2723645f889f2`
**Implementation commit:** `a82986a62f1b6c38bc91ac78b1157ed9ca624569`
**Evidence/state commit:** `fb3623ea83a760b2a547db59bd1e0983f686ff28`
**Report commit:** `c19aa38b70b2d8267469e65c9c4474a283577e2b`
**Review branch:** `review/V3-RESEARCH-ARCH-001-R68-independent-review`

## 1. Scope and repository state

The task branch was compared with its stated start HEAD: **7 commits ahead, 0 behind**. The branch tip is exactly `c19aa38b70b2d8267469e65c9c4474a283577e2b`. The changed paths are limited to DL-086, the R68 task/report, two test-only probes, the F1 SQL source and offline tests, R68 evidence, and the existing state/next-action records.

The `main` ref is still exactly `3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281`; `development/v3-build` is still exactly `53e63f9bfcfd5bea0061885a1238e953abba37ad`. Neither contains the R68 task changes. No merge or publication to either branch occurred.

The Channel A task was read in full. Its objective and restrictions are consistent with the relevant project entry guide, DL-016, DL-086 and the standing non-production safety boundaries.

## 2. Source and correction review

### IR-01 — Baseline diagnosis and mechanism

**PASS (based on the committed source and reported controlled Lab probes).** The R67 F1 statement used `ON CONFLICT (artifact_key) DO NOTHING`. The slot table has a primary key on `artifact_key` and secondary unique constraints on `(artifact_key, spec_binding)` and `(artifact_key, spec_id)`. The report records controlled test-table variants: the restricted-target statement with both secondary unique constraints failed in 35/40 six-session trials; the no-target statement on the same table failed in 0/40; and the restricted-target statement on a primary-key-only table failed in 0/40. The unmodified F1 baseline also reproduced the secondary-constraint 23505 in the reported 50-repetition run.

This is adequate controlled evidence that the defect depends on the restricted conflict target in the presence of the secondary unique indexes. The exact internal PostgreSQL index-probe sequence was not traced and remains **NOT VERIFIED**; the review does not elevate that internal explanation to a proven fact. The single baseline 40P01 deadlock remains unexplained and its cause is **NOT PROVEN**.

### IR-02 — Minimal correction and semantic preservation

**PASS.** The substantive F1 diff is exactly the conflict clause change from `ON CONFLICT (artifact_key) DO NOTHING` to `ON CONFLICT DO NOTHING`, plus a comment. The current slot table's three unique indexes all have `artifact_key` as their leading column. Under that current schema, any unique conflict on the slot table is necessarily for the same artifact key, so the broader conflict target does not swallow a conflict for a different artifact key. The unique constraints are retained.

The function signature, result-code mapping, P0 barrier precedence, early rejections, identity comparison, parent handling, active-hold precedence, idempotency path, slot lock order, attempt/fence behavior and grants are unchanged in the diff. F2/F3/F4/F5/F6 source files are not changed. No new lock, handler, table, column, role or grant was introduced.

The correctness condition is schema-coupled: **every unique arbiter on `rss.artifact_publication_slot` must continue to be led by `artifact_key`**. The new offline test pins the repository DDL's primary key and two secondary unique constraints and checks for additional unique indexes/constraints in the other SQL sources it scans. Any future schema change that introduces a unique arbiter not led by `artifact_key` must revisit this statement and its test before adoption. The test cannot detect out-of-repository database drift; the report explicitly retains that limitation.

### IR-03 — Concurrency probe and idempotency evidence

**PASS WITH LIMITATION.** The committed stress probe uses a fresh request and calls `h.idem('s68')` separately for each caller; the helper increments its counter, so callers receive distinct idempotency keys, matching R63 Y09's scenario. It runs both ordinary simultaneous thread starts and a gated release, with 25 repetitions per mode. The post-fix report records 50/50 PASS and the unchanged R63 harness records Y09 PASS.

The probe emits the idempotency-row count, and the run record reports six idempotency rows in every fixed repetition. However, the probe's Boolean `ok` predicate does **not** include `idem_rows == 6`; it checks caller return codes/result codes, one attempt ID/row, and fence 1. Thus the probe exit status alone does not enforce the six-row part of the evidence claim. This is a non-blocking verification limitation for R68: the run record reports the observed row count, and the unchanged R63 Y09 oracle passes, but future use of this probe as a standing gate should include the idempotency-row count in its PASS predicate.

The evidence file labels catalog indexes as being in the order PostgreSQL probes them while defining that order as ascending index OID. Ascending OID is a catalog ordering; it does not by itself establish the executor's actual index-probe order. The report correctly says the internal order was not traced. Treat the run-record heading as an imprecise label, not as evidence of actual probe order.

### IR-04 — Regression and offline verification

**PASS WITH EVIDENCE LIMITATION.** The report records:
- unchanged R63 harness: baseline 174 PASS / 1 FAIL (Y09) / 1 NOT EXERCISED / 3 OBSERVED; fixed 175 PASS / 0 FAIL / 1 NOT EXERCISED / 3 OBSERVED;
- unchanged R67 harness: 168 PASS / 0 FAIL / 2 NOT EXERCISED in both runs;
- offline `sql/` suite: 142 passed;
- 7/7 source-level mutants caught.

The two R67 NOT EXERCISED cases and the R63 NOT EXERCISED/OBSERVED cases are retained as such, not counted as passes. The source-level tests are not runtime evidence. I inspected the committed test and evidence files, but did not independently execute pytest or either Lab harness.

### IR-05 — Lab isolation and evidence preservation

**PASS WITH LIMITATION.** The committed run record reports PostgreSQL 18.7, Unix-socket-only operation, no listener before/after, no privileged access or prohibited host changes, unchanged pre-existing `pi_shadow_v3_f4_lab` catalog digest and row counts, unchanged role list/membership, and preservation of the R67 databases/roles. The two R68 databases are retained as evidence. No cleanup is claimed.

The raw Lab output and runner remain host-only; only SHA-256 values and sanitized transcriptions are committed. I have no direct shell/SSH access to the Lab and have not independently reproduced its runtime measurements or host-state checks. Accordingly, all Lab figures and host-state assertions remain **Claude-reported**, not independently verified by this review. The one-off baseline 40P01 remains a residual observation with unknown cause; it did not recur in the reported 50 fixed repetitions, but absence in that sample is not proof that it cannot recur.

## 3. Verdict

**PASS WITH LIMITATIONS — R68 ACCEPTED for the bounded F1 Y09 correction.**

The correction is minimal, preserves the current schema's uniqueness constraints and the accepted F1 behavior, and addresses the demonstrated restricted-conflict-target race. The reported post-fix six-caller stress run and unchanged R63 harness meet the task's numerical acceptance targets. The R67 blocking review finding IR-07 is closed by this correction: the R63 Y09 harness is reported PASS after the fix.

The limitations are:
1. Lab execution, raw outputs and host isolation measurements are Claude-reported and not independently reproduced here.
2. The stress probe's exit predicate does not assert six idempotency rows, although the run record reports six for every fixed repetition.
3. The run-record description of index OID order as PostgreSQL probe order is not established; actual internal probe order remains NOT VERIFIED.
4. The guarantee depends on every unique index of the slot table remaining led by `artifact_key`; out-of-repository schema drift is not covered by the offline test.
5. The baseline 40P01 deadlock cause is NOT PROVEN; the race's introduction time remains NOT PROVEN; fan-in above six callers was not tested.

These limitations do not require reopening the bounded F1 correction. They should remain visible in future Lab/release-gate evidence. No Production readiness, adapter/runtime integration or O-2 closure is implied. Human Approval and `approve.py` remain the only Production gate.

## 4. R67 relationship and next action

R67's original execution record remains historically accurate: its unchanged R63 harness had Y09 FAIL. R68 closes that blocking acceptance gap with the F1 correction and post-fix regression evidence; this does not rewrite R67's historical measurements. The combined F1–F3 slice may now be treated as **PASS WITH LIMITATIONS at source/Lab-evidence level**, subject to the Lab evidence qualification above.

The next unblocked project item is the existing L2 definition/verification work in `NEXT_ACTIONS.md` item 139: correct the raw lexical `-0` validation test/helper and make the integer epoch-millisecond representation of `open_time` explicit before validator/adapter use. O-2 remains BLOCKED. Item 140 remains waiting for the Owner; this review makes no decision about installed Project Instructions or WP-4…WP-7 wording.
