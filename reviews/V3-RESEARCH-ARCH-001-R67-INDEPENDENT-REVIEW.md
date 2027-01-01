# V3-RESEARCH-ARCH-001-R67 — Independent review

**Review status:** PARTIAL — NOT ACCEPTED (F2/F3 source review PASS WITH LIMITATIONS; overall R67 acceptance remains open)
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R67-F2-F3-IMPLEMENTATION`
**Reviewed tip:** `fbbabcf874e63226064af5b79da2723645f889f2`
**Substantive commit:** `0afc57f036a3aff611f093f3c07d0a7059198a9a`
**Harness correction:** `e0a5f7b483073637efa378f5ed2e6783ec883c86`
**Evidence/state commit:** `34057cbde1a45c97cd4b11c61e390f57a87faf40`
**Report commit:** `fbbabcf874e63226064af5b79da2723645f889f2`
**Base:** `01a1974d938223d75391a6a064154ca5ae5cc801`

## 1. Scope and repository comparison

The task branch was compared directly with its stated execution base. It is **5 commits ahead, 0 behind**. The comparison reports 22 changed paths: state/decision records, the L2 OHLCV definition and canonical bytes/digest, four evidence files, CONTRACT-7, the F2/F3 SQL and schema/writer/grant files, the Lab harness/probe and offline tests, plus the Channel B report. The task branch is not published to `main` or `development/v3-build`.

The exact branch tip and all changed paths were read from GitHub. CONTRACT-7 is a full successor copy of CONTRACT-6 with the stated F2-R-11d correction; CONTRACT-6 itself is unchanged.

## 2. Owner decisions and L2 definition

### IR-01 — DL-084 / DL-085 recording

**PASS.** DL-084 accurately records the Owner's D-1, D-2, D-4 and first-artifact direction without rewriting DL-079. DL-085 records the additional V3-only non-production Lab authorization for R67 and preserves the restrictions. The original DL-062 text is unchanged.

### IR-02 — canonicalization profile test does not reject lexical `-0`

**PASS WITH CORRECTION REQUIRED (L2 verification gap; not an F2/F3 runtime defect).** The committed helper `_load_strict()` uses Python's default `parse_int`, which converts the JSON number lexeme `-0` to integer zero before `_validate_semantic()` sees it. Therefore the helper does not implement the accepted D-2 requirement to inspect raw integer lexemes and reject `-0`. The test intended to cover this case also does not: `'{"a":-0}'.replace('-0', '1.5')` tests a fraction instead of the original `-0` lexeme.

The current OHLCV semantic value contains no `-0`, and the committed canonical bytes/digest are consistent with the displayed restricted value. This gap does not invalidate the current digest or F2/F3 runtime tests, but the strict-profile test is not a valid proof of the `-0` rule. Before this helper is relied on for additional L2 definitions, add a raw-lexeme `parse_int` validator and a direct unchanged `{"a":-0}` rejection case.

### IR-03 — OHLCV instant representation needs one explicit grammar clarification

**LIMITATION.** The semantic section identifies `open_time` as an instant and specifies UTC / `EPOCH_MILLISECONDS`, consistent with the intended UTC epoch representation. It does not explicitly state that the field value is an integer rather than a decimal or text value. By contrast, the decimal columns have an explicit `decimal_encoding`. Add an explicit integer-epoch encoding/member grammar before the definition is used by a validator or adapter. No calendar/session fields are needed for this first slice. This remains within the still-open L2 definition work (NEXT_ACTIONS item 139); it does not block the F2/F3 database implementation.

## 3. F2/F3 implementation review

### IR-04 — F2/F3 control flow and contract conformance

**PASS WITH LIMITATIONS.** Source inspection found the implementation consistent with the accepted F2/F3 clauses and the Owner decisions for:
- P0 barrier-first behavior and named F2 argument checks;
- F2 slot → attempt → ascending generation lock order, re-reads, fence checks and exact replay before attempt/slot/completeness/format checks;
- F2 parent identity/finalization checks, format-pair comparison after F2-6, recovery-link rules, DL-074 differing-digest reference selection, and F5 conflict-hold path;
- the narrow F2 sentinel handler for the nested F5 barrier refusal, with no generic handler and unrelated SQL errors propagated;
- F3 slot → attempt → candidate/parent generation locking, replay ordering, parent-finalization checks, eligibility, first-finalization writes and F5 conflict path;
- ordinary refusal/result-field mappings and `detail_code = NULL`.

CONTRACT-7 corrects F2-R-11d without changing F2-6 semantics or the format-pair comparison order. F1/F4/F5/F6 SQL sources are unchanged from the execution base, as the report and changed-path comparison state.

### IR-05 — kind-contract schema and controlled writer

**PASS WITH LIMITATIONS.** The four requested columns are present; the all-or-none constraint, 32-octet digest check and `L2-CANON-1` identifier check are present. The table's existing immutability guard is retained. The new `SECURITY DEFINER` writer validates required arguments, serializes same-key writes, compares an existing immutable row for replay/conflict, and is the only non-owner runtime EXECUTE path introduced for kind registration. The registrar has no direct table DML privilege in the reported Lab catalog.

The columns are nullable to preserve pre-existing immutable legacy rows; the all-or-none constraint and F2 fail-closed comparison prevent a missing pair from passing F2. New rows through the controlled writer require all four values. This is an explicitly reported transitional limitation, not a silent claim that every legacy row has been migrated.

The database checks digest length and canonicalization identifier, not that the digest equals the file's canonical bytes. The independent file-to-digest comparison is reported and tested as evidence; it is not an enforced database invariant. O-2 adapter-side validation remains BLOCKED, as required, and is not claimed complete.

### IR-06 — implementation choices not specified by CONTRACT-7

**LIMITATION, fail-closed behavior.** The kind-writer result codes and its named 22023 cases are implementation choices, not Owner-accepted F2/F3 contract clauses. They are confined to the new administrative writer and do not alter F2/F3's accepted result mapping. F2's handling of an unexpected nested F5 result is also not specified by CONTRACT-7 §13.2 item 3; the implementation raises a class-23 integrity error so the candidate sub-operation cannot commit without a hold. This branch is reported NOT EXERCISED. The behavior is fail-closed, but it must not be represented as a new accepted public contract. F5's current source/contract provides only the expected CONFLICT_HOLD or REJECTED_RESTORE_BARRIER outcomes in this call path.

## 4. Lab and test evidence

The report records:
- 30 R67 offline source-level tests; 141 tests across `sql/`;
- 28/28 source mutations caught after correcting the initial mutation survivors;
- R67 Lab harness: 170 entries, 168 PASS, 0 FAIL, 2 NOT EXERCISED (F2-I-01 and F3-D-03);
- unchanged R63 harness: 179 entries, 174 PASS, 1 FAIL (Y09), 1 NOT EXERCISED and 3 OBSERVED;
- the combined F1 → F4 → F2 → F3 path passes in the R67 harness;
- pre-existing `pi_shadow_v3_f4_lab` catalog digest and row counts reported identical before/after; no TCP listener, sudo/root, package install or service registration;
- five development-iteration databases and two NOLOGIN roles remain in the V3 Lab cluster.

**Evidence qualification.** I reviewed the committed source, contract, tests, harness, report, evidence transcriptions and run record. I did not independently execute pytest or the Lab harness, and I do not have direct shell/SSH access to the Lab in this review. Raw Lab captures and the full result JSON remain host-only; their hashes and sanitized transcriptions are committed. Consequently the numeric Lab/offline results and final host state remain Claude-reported evidence, not independently reproduced measurements. The two NOT EXERCISED cases are explicitly justified and are not counted as passes.

## 5. Blocking acceptance finding

### IR-07 — F1 first-reservation concurrency case Y09 fails

**FAIL — R67 acceptance criterion 6 is not met.** The unchanged R63 harness expects six concurrent callers for one new request to return one `RESERVED` and five `ATTACHED_TO_ACTIVE` results. In the canonical R67 Lab run, Y09 fails: some callers receive native SQLSTATE 23505 on `artifact_publication_slot_artifact_key_spec_binding_key` instead of attaching. The separate probe observed the same outcome in 4 of 8 repetitions, including with a 1.5-second hold. The R63 report for the previously accepted F1 run recorded Y09 as PASS, so this is not an accepted limitation in the recorded baseline.

The F1 source is byte-identical to the R67 execution base, but that does **not** prove the race was introduced by R67; no pre-R67 build was probed under the same stress. The precise conclusion is: the current F1 implementation violates the existing Y09 behavior under a reproducible concurrent schedule, and the defect's introduction time is unknown.

The source shows an `INSERT ... ON CONFLICT (artifact_key) DO NOTHING` while the slot table also has unique constraints on `(artifact_key, spec_binding)` and `(artifact_key, spec_id)`. The reported 23505 is on the former secondary unique constraint, not the conflict target. This is a strong diagnostic lead, not a final root-cause proof. The correction task must establish the exact PostgreSQL conflict behavior and preserve identity-conflict, idempotency, parent, hold and lock semantics. Do not silently accept the raw 23505 as the Y09 outcome.

**Disposition:** classify Y09 as an F1 contract/implementation defect, not an accepted limitation. R67's F2/F3 source work may be retained for non-production development, but the combined F1–F3 slice is not fully accepted and must not be published to `main` as a completed vertical slice until Y09 is corrected and the unchanged R63 harness passes.

## 6. Verdict

**PARTIAL — NOT ACCEPTED (F2/F3 source review PASS WITH LIMITATIONS).**

- The R67 F2/F3 implementation and its reported synthetic Lab verification are a useful, bounded implementation result.
- R67 as a whole does not meet its acceptance criteria because the required unchanged F1 regression fails Y09.
- The L2 profile test has a specific `-0` lexical-validation gap; the current digest itself is not disputed. The OHLCV instant representation should be made explicit before validator/adapter use.
- No Production action, adapter integration or O-2 closure is implied. Human Approval and `approve.py` remain the only Production gate.
- No cleanup/deletion of the five iteration databases or the cluster roles is authorized by this review. Preserve them until an explicit, safe cleanup scope exists.

## 7. Recommended next action

Issue one focused F1 correction task for Y09: reproduce the exact unique-index race, identify the smallest safe correction consistent with the existing F1 contract and lock order, add deterministic concurrency coverage, and rerun the unchanged R63 harness in the authorized isolated V3 Lab. Keep F2/F3 unchanged unless the F1 correction proves an actual dependency. Correct the L2 `-0` test helper and explicit instant encoding in the existing L2 definition work, without reopening unrelated architecture.
