# V3-ACCESS-002 — Independent review

**Review date:** 2026-12-20  
**Reviewed source commit:** `10bf6b8b198f49813e2b18445195b88e9d08b0d0`  
**Completion report commit:** `3620988e525f5e520d17c52d96083e81cc11e761`  
**Reviewed branch head:** `development/v3-build` at `3620988e525f5e520d17c52d96083e81cc11e761`  
**Verdict:** **NOT ACCEPTED — ONE REQUIREMENT DEVIATION; BOUNDED CORRECTION REQUIRED**

## Scope and evidence inspected

- Read the V3-ACCESS-002 Channel A task and Channel B completion report.
- Inspected the complete source commit diff against its stated parent `a4db91d3329b6a21e393912151ca232b69895995`.
- Confirmed the source diff changes exactly `data_contract/loader.py` and `data_contract/test_loader_legacy_registry.py`.
- Inspected both complete changed files at the completion-report branch head.
- Confirmed `development/v3-build` points to the reported completion commit.
- Did not access real registry contents, real market/holdout data, Lab, runtime or Production.
- Tests were not independently executed in this review; execution results below are assessed as reported evidence, not independently reproduced results.

## Findings

### F-01 — Blank registry lines are silently skipped instead of denied

**Severity:** MAJOR  
**Disposition:** Correction required

In `data_contract/loader.py::_legacy_registry`, the implementation contains:

```python
if not l.strip(): continue
```

This silently ignores blank and whitespace-only lines. The previous loader attempted `json.loads(l)` for each line and raised a JSON parsing exception on such a line. The Channel A task requires malformed JSON lines and any unparseable/non-legacy line in the registry to produce a logged denial; it explicitly prohibits silently skipping an unknown/uninterpretable line.

The new test `test_blank_lines_hold_no_record_and_are_ignored` codifies the opposite behavior. The completion report acknowledges this as the one looser behavior change, but does not establish an approved exception to the task requirement.

A blank/whitespace-only line is not a JSON value and is not a valid JSON Lines record. Therefore the implementation does not fully satisfy the fail-closed requirement.

**Required correction:** treat a blank or whitespace-only line in the guarded registry parse as an invalid registry line and call the existing `_deny` path exactly once with a useful line-numbered reason. Replace the test that expects blank lines to be ignored with synthetic tests proving denial, one `allowed=false` log entry, and no data-file read. Preserve the existing early return for unguarded months so malformed/blank registry lines remain irrelevant to unguarded requests.

No broader parser, policy, schema or architecture changes are requested.

## Acceptance assessment

| Criterion | Review result | Basis |
|---|---|---|
| AC-01 — v2 registration denied/logged before data read | PASS at source/test-inspection level | Parser rejects objects containing `schema`; parameterized synthetic test covers the guarded loader entry points. Test execution is reported by Claude, not independently rerun. |
| AC-02 — v2 registration plus revocation | PASS at source/test-inspection level | Every non-legacy line is rejected; parameterized test covers the sequence. Execution is reported, not independently rerun. |
| AC-03 — v3 envelope and unguarded behavior | PASS with test-evidence limitation | Envelope lacks required legacy shape and is denied; early return remains before registry parsing. Synthetic tests are present and reported passing. |
| AC-04 — malformed/non-object records | **PARTIAL — F-01** | Non-JSON text and non-object JSON are denied. Blank/whitespace-only lines are silently skipped, contrary to the broader malformed/unparseable-line requirement. |
| AC-05 — territory and legacy regression | PASS as reported; not independently rerun | The territory code/order is unchanged in the diff. Claude reports 38 territory tests, the named legacy assertion and 36 consumer regression tests passing. |
| AC-06 — change scope | PASS | Exact source diff against the task parent contains only `data_contract/loader.py` and `data_contract/test_loader_legacy_registry.py`. |

## Positive findings

- The change is narrowly scoped to the existing legacy loader guard and one synthetic test file.
- Territory authority and the early unguarded-month return remain in place.
- The parser rejects v2/v3 and other non-legacy object shapes instead of reinterpreting them as legacy registrations.
- Existing last-matching-record selection, hash verification and `allowed_months` checks remain unchanged.
- The synthetic tests use temporary directories and include a data-read sentinel.
- No Phase 1A policy wiring, identity model, registry writer, schema, persistence or architecture decision was introduced.

## Limitations and unresolved risks

- The real `registry/hypotheses.jsonl` was not inspected and remains UNKNOWN. The new strict parser may deny all guarded requests if any real line is not in the accepted legacy shape. This must not be resolved by accessing real registry data under this task.
- The four Owner-reserved decisions from V3-ACCESS-001 remain open and untouched.
- The completion report's test results were not independently rerun in this review.
- This review does not authorize Production use, deployment, or any production-affecting action.

## Required next action

Complete the bounded correction under Channel A follow-up `V3-ACCESS-002-R1`: deny blank/whitespace-only registry lines through `_deny`, replace the permissive blank-line test with denial/log/no-data-read coverage, rerun the focused synthetic and required regression tests, and publish the result through Channel B. Then perform an independent review of the correction.

Until that correction is independently accepted, V3-ACCESS-002 remains **IN PROGRESS**, not DONE.
