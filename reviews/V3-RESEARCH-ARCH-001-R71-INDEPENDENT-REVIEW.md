# V3-RESEARCH-ARCH-001-R71 — Independent review

**Reviewed task:** `V3-RESEARCH-ARCH-001-R71`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R71-L2-UNICODE-VALIDATION-CORRECTION`  
**Reviewed tip:** `32c882d621549271e56da475ceb35430c5ad4f2c`  
**Implementation commit:** `5561e1169b974d9ce08afe5d0985d84703c41486`  
**Report commit:** `32c882d621549271e56da475ceb35430c5ad4f2c`  
**Execution base:** `9d394efcab44e263c789b11892bd5bc8ed475037`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R71-independent-review`  
**Date:** 2027-01-02  
**Reviewer:** ChatGPT

## 1. Verdict

**PASS WITH LIMITATIONS — R71 ACCEPTED within its bounded offline-helper and test scope.**

R71 corrects both blocking R70 findings. The implementation rejects lone surrogate code points throughout the parsed envelope, including nested values and object member names in both sections, while accepting valid escaped surrogate pairs as scalar values. Semantic string validation rejects the Unicode noncharacter set and keeps that restriction out of `non_semantic`. The R70 numeric-lexeme behavior and the 1.0.2 definition/digest remain unchanged.

No blocking source defect was found in the reviewed R71 change. The reported offline test and mutation results are credible and consistent with the source, but were not independently rerun in this review. The helper remains a source/definition conformance helper, not a production validator.

## 2. Scope and method

Reviewed directly from GitHub at the reviewed tip:
- the complete R71 Channel A task and its restrictions/acceptance criteria;
- the R71 Channel B report;
- the complete implementation commit diff against execution base `9d394efc…`;
- the changed helper and all six new R71 tests;
- the 1.0.2 definition/canonical/digest lineage as referenced by the helper and report;
- the R70 independent review and the R71 task's accepted authorities, including DL-079 and DL-084.

The GitHub compare from the R71 execution base to the implementation commit shows exactly one changed path: `sql/test_rss_register_finalize_generation.py` (145 additions, 2 deletions). The report is a separate commit and adds only `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R71-REPORT.md`. No L2 data file, SQL runtime function, decision-log entry, state document or Lab artifact is changed in the implementation commit.

The focused pytest suite (41 passed), full `sql/` suite (153 passed), and 20/20 mutation checks are Claude-reported. They were **not independently rerun** by this reviewer. Raw test/mutation output remains in the session workspace rather than the repository; the report records output hashes and the exact result summaries. No Lab, PostgreSQL, adapter/runtime or Production activity was performed or required.

## 3. Findings

### R71-IR-01 — PASS: envelope-wide Unicode scalar validation

**Evidence**

`_parse_raw()` now calls `_check_unicode_scalars()` immediately after JSON parsing. The recursive walk:
- checks every decoded string value;
- checks every object member name;
- descends through dictionaries and lists at arbitrary depth;
- applies to the complete parsed envelope before `_load_envelope()` separates `semantic` and `non_semantic`;
- rejects any code point in U+D800–U+DFFF.

The `_Lex` early return is correct: `_Lex` represents raw JSON number lexemes, not JSON string values. Ordinary decoded JSON strings and object member names are checked. Python's JSON decoder combines a valid escaped high/low surrogate pair into one supplementary-plane scalar; the tests assert that behavior and its UTF-8 canonical representation.

The new tests cover lone high/low surrogate boundaries, repeated/reversed/split pairs, nested string values, member names in both sections, Python-string input serialized with JSON escapes, valid pairs and the neighboring scalar boundaries.

**Disposition**

R70-IR-01 is resolved.

### R71-IR-02 — PASS: semantic-only Unicode noncharacter validation

**Evidence**

`_is_noncharacter()` returns true for U+FDD0–U+FDEF and code points ending in U+FFFE or U+FFFF through U+10FFFF. The committed test enumerates the complete Unicode scalar range and proves the predicate identifies exactly 66 code points: 32 in U+FDD0–U+FDEF and 34 plane-ending values across planes 0–16.

`_validate_semantic()` rejects any such code point in semantic string values. It does not apply the rule to `non_semantic`. The tests cover literal and escaped forms, nested semantic strings, BMP and supplementary-plane cases, neighboring accepted code points, non-semantic acceptance and digest independence.

**Disposition**

R70-IR-02 is resolved.

## 4. Correctly preserved behavior and scope

1. **R70 numeric behavior:** raw integer/float lexemes are still preserved by `_parse_raw()`; semantic-only number restrictions remain in `_semantic_value()`; `non_semantic` values remain outside those restrictions and outside the digest. The new scalar walk correctly skips the `_Lex` number-token wrapper.
2. **Existing string behavior:** NFC and C0/C1 control-character checks remain unchanged. Semantic member names continue to be governed by the existing ASCII member-name rule.
3. **Historical L2 versions:** the 1.0.0, 1.0.1 and 1.0.2 files are not changed. The new test pins the 1.0.2 canonical length at 568 bytes and digest at `e94110371a20665f207956250584ec686c9705ed21a92018bd5003362ca7c0d9`; the report says Python, `jq -cS` and Node agree. The R71 commit diff confirms that no data-contract file changed.
4. **No runtime scope expansion:** no F1/F2/F3 source, SQL function, grants, contract, database, Lab or Production path is changed.
5. **Commit discipline:** both commit messages record full staged-diff review and the hook, privacy scan and `git diff --cached --check` results. The Owner/implementer execution message also reports full reads before both commits. Criterion 9 is therefore accepted on the contemporaneous recorded evidence; this reviewer did not have access to the local staged state to reproduce those pre-commit actions.

## 5. Acceptance criteria and limitations

- Criteria 1–5: **PASS** by source and test review.
- Criterion 6: **PASS WITH LIMITATION** — the report records 41 focused tests, 153 full `sql/` tests and 20/20 mutants caught. These were not independently rerun; raw outputs are not committed, though their hashes and result summaries are recorded.
- Criterion 7: **PASS** — no L2 data file changed, and the unchanged digest is pinned by the new test and report.
- Criterion 8: **PASS** — the implementation compare confirms no Lab, PostgreSQL, runtime, decision-log or out-of-scope change.
- Criterion 9: **PASS ON REPORTED CONTEMPORANEOUS EVIDENCE** — both commit messages record full staged-diff reads and the exact staged-state checks. The reviewer cannot independently reproduce a local pre-commit read after the fact.
- Criterion 10: **PASS** — the Channel B report records changed paths, commit SHAs, tests, mutation results, checks, deviations and residual risks.

The report labels the execution status **COMPLETE WITH DEVIATIONS** because state documents were not updated. The task explicitly restricted the implementation change to the single helper/test file, so not changing `CURRENT_STATE.md` or `NEXT_ACTIONS.md` was compliant with scope rather than a task deviation. The report's label is therefore over-cautious; it does not affect the technical acceptance.

The remaining limitation is architectural, not a defect in R71: this helper is not a production validator. Any future production validator must implement the accepted profile and be checked against these conformance vectors. R71 does not authorize or claim such an implementation.

## 6. Disposition

- **R71: PASS WITH LIMITATIONS — ACCEPTED** for the bounded offline helper and test correction.
- **R70:** remains historically **PARTIAL / NOT ACCEPTED**; R71 resolves its two source findings but does not rewrite R70's historical criterion-9 gap.
- **NEXT_ACTIONS item 139:** the bounded L2 canonical semantic definition and offline conformance-helper corrections are now independently reviewed; close item 139 as **DONE — PASS WITH LIMITATIONS**, with the production-validator limitation explicitly retained.
- **O-2:** remains BLOCKED. No adapter/runtime evidence or closure is implied.
- Preserve all historical R70/R71 commits, definitions, digests and evidence. No history rewrite, merge to main/development, adapter/runtime integration or Production activity is implied.
