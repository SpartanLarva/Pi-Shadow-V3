# V3-RESEARCH-ARCH-001-R57 — Independent review

**Review date:** 2026-12-29  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R57-d2c-is-current-reread`  
**Reviewed task tip:** `36bd623a3afd68b99f0b59c8c578348b756f2335`  
**Execution-start HEAD:** `a7a40a90a4a543f40e1cfc6160839c27a0e765e5`  
**Code commit:** `19dba9e31e2e059f1770b8113abeb4d28dbe0206`  
**Report commit:** `36bd623a3afd68b99f0b59c8c578348b756f2335`  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and method

Independently reviewed the task specification, the Owner-approved R50-C1 F4 specification (DL-058), the R55 independent-review finding concerning D-2(c), the exact code commit diff, the resulting SQL and Python source, the Channel B report, commit parentage, branch comparison and current protected-branch refs.

No local test rerun, SQL parse, PostgreSQL, DB, Lab, runtime or Production activity was performed by this reviewer. Test execution results below are attributed to Claude's report, not independently reproduced.

## 2. Findings

### R57-01 — D-2(c) source conformance: PASS

The approved R50-C1 §7.9a D-2 analysis requires the locked attempt re-read under the slot lock to include `artifact_key`, `fence_token`, `is_current` and the latest transition.

The code commit adds:
- `v_att_is_current boolean;` to the existing DECLARE block;
- `a.is_current` to the existing D-2(c) SELECT list;
- `v_att_is_current` to the corresponding INTO list.

The re-read remains against `rss.artifact_production_attempt`, by the same attempt primary-key predicate, with the same `FOR UPDATE`, in the same position after the slot lock. The selected fields now match the specification.

### R57-02 — No behavioral or ordering expansion: PASS

The exact code diff from execution-start HEAD contains only:
- the new declaration and D-2(c) SELECT/INTO extension in the SQL source;
- two assertions inside the existing D-2 Python test.

The new variable is not used in any predicate, branch, result construction or write. The D-2(d) relationship check, transition-history lookup, D-3–D-9 logic, signature, function attributes, slot→attempt lock order, and R1–R9 return logic are unchanged in the reviewed diff.

No extra files were changed by the code commit.

### R57-03 — Offline test assertion: PASS

The existing D-2 test now asserts the exact SELECT/INTO field list and declaration. Its existing assertion that the D-2(c) section contains the attempt table and `FOR UPDATE` remains. The test count is unchanged.

Claude reports the prescribed command:
`python3 -m pytest -q -p no:cacheprovider sql/test_rss_transition_artifact_attempt.py`

- Before edit: 19 passed, exit 0.
- After edit: 19 passed, exit 0.
- Additional negative sanity check: restoring the original SQL while retaining the new test caused the D-2 test to fail (reported 1 failed, 18 passed); restoring the edited SQL returned the suite to 19 passed.

These results are accepted as reported evidence only; this reviewer did not rerun them. They are offline source-level checks, not SQL syntax or runtime evidence.

### R57-04 — Git lineage and scope: PASS

Verified:
- Code commit `19dba9e31e2e059f1770b8113abeb4d28dbe0206` has the stated parent `a7a40a90a4a543f40e1cfc6160839c27a0e765e5`.
- Report commit `36bd623a3afd68b99f0b59c8c578348b756f2335` has the code commit as its parent.
- Compare from execution-start HEAD to the code commit is exactly one commit ahead, zero behind, with exactly two modified files:
  - `sql/rss_transition_artifact_attempt.sql`
  - `sql/test_rss_transition_artifact_attempt.py`
- The task branch tip is the report commit, with the Channel B report as the only additional path.
- Before/after blob IDs in the report match the retrieved GitHub file blobs:
  - SQL: `e23ac080133ea2aa3d36e22dfc4bf2c5a1167a21` → `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c`
  - Test: `fa24aab4405594386629ad897567bb2b1815d624` → `547b5d9d5a60b6e41da056b916ff20c8f2ce03a2`

### R57-05 — Evidence and verification limitations: LIMITATION

The Channel B report records that the complete code staged diff was read untruncated. Its report-commit message, however, says the 108-line report diff was displayed with long lines cut at 200 columns. Therefore the report's own complete staged diff was not demonstrated as fully visible/read before its commit. The report itself was retrieved and reviewed in full for this independent review; this does not retroactively satisfy the pre-commit review requirement.

The report says the privacy-check result for the report was stated in the accompanying Owner message rather than persisted in the report. The Owner subsequently reported that the report privacy grep was clean. This is Owner-reported evidence, not an independently reproduced check or a result retained in the Channel B report.

No pre-commit hook pass is claimed, appropriately, because the hook produced no observable result.

## 3. Remaining verification boundaries

- No SQL parse or execution was performed for R57.
- No PostgreSQL, DB, Lab, runtime, sudo or Production activity occurred.
- R49 and R51 evidence concerns the earlier SQL source and does not verify this changed blob. The new source remains without PostgreSQL/runtime verification.
- Complete schema and integration remain NOT VERIFIED.
- No behavioral conclusion is drawn from the fact that `v_att_is_current` is currently unused.

## 4. Branch refs observed during review

- Task branch `task/V3-RESEARCH-ARCH-001-R57-d2c-is-current-reread`: `36bd623a3afd68b99f0b59c8c578348b756f2335`.
- `main`: `3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281`.
- `development/v3-build`: `53e63f9bfcfd5bea0061885a1238e953abba37ad`.

No protected branch was modified as part of R57. The `main` ref matches the value observed at R57 execution start; the older value noted in earlier records is historical and was not investigated as part of this bounded review.

## 5. Conclusion

**PASS WITH LIMITATIONS.** The substantive R57 source and test correction is correct, minimal, and conforms to the Owner-approved D-2(c) contract. The two-file code scope, commit lineage and reported offline test results are consistent with the retrieved evidence.

The limitations concern verification provenance and the incomplete pre-commit display of the report diff, not a defect in the SQL correction. R57 may be recorded as complete with limitations after this independent review. This review does not authorize SQL execution, Lab/runtime verification, other writer changes, integration, deployment or Production activity.
