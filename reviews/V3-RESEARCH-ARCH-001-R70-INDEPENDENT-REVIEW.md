# V3-RESEARCH-ARCH-001-R70 — Independent review

**Reviewed task:** `V3-RESEARCH-ARCH-001-R70`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R70-L2-SEMANTIC-BOUNDARY-CORRECTION`  
**Reviewed tip:** `c203fc11064eb505757be8b7afcb64e5c6e29bfd`  
**Implementation commit:** `7aba4ed521424060c5ccf11e3344d640b620857c`  
**Evidence commit:** `383c281a175c7f1f04ff1e62032bacc0643fd825`  
**Report commit:** `b586fc40ea589e8585087e44f49c140713dfb4fb`  
**Addendum commit:** `c203fc11064eb505757be8b7afcb64e5c6e29bfd`  
**Execution base:** `46652089338ee97faae41c3e2d017fb89329c568`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R70-independent-review`  
**Date:** 2027-01-02  
**Reviewer:** ChatGPT

## 1. Verdict

**FAIL — CORRECTION REQUIRED. R70 IS NOT ACCEPTED.**

R70 corrects the two R69 findings at the format/semantic boundary and number-lexeme scope. The 1.0.2 semantic value has no format-pair fields; the helper preserves raw numeric lexemes, checks integer range before conversion, and applies the L2 number restrictions only to `semantic`. The new Lab harness exercises the three kind-contract versions and their matching/crossed F2 format pairs.

However, the helper still fails to enforce two string restrictions in the L2 profile: it does not reject lone surrogate code points anywhere in the envelope, and it does not reject Unicode noncharacters in semantic strings. These are source-level defects in the validation path and are not covered by the reported tests. In addition, acceptance criterion 9 is not fully demonstrated: the addendum correctly records that the full staged diff was not read before the report commit, and that a complete pre-commit read is not demonstrated for the substantive commit.

The corrected status **PARTIAL** in the addendum is appropriate. R70 must not be accepted or used to close NEXT_ACTIONS item 139.

## 2. Scope and method

Reviewed directly from GitHub at the reviewed tip:
- the complete R70 Channel A task, including its scope, restrictions and all ten acceptance criteria;
- the R70 Channel B completion report and append-only report addendum;
- the R70 implementation/evidence commit comparison against execution base `46652089…`;
- `data_contract/l2/ohlcv_bars.1.0.2.l2.json`, its canonical bytes and digest file;
- `sql/test_rss_register_finalize_generation.py` and `sql/r70_l2_102_pg_lab_harness.py`;
- all three R70 evidence transcriptions;
- `NEXT_ACTIONS.md`, `CURRENT_STATE.md`, `CLAUDE.md`, DL-079, DL-084, and C1 §§3–5.

The GitHub compare from the execution base to `7aba4ed5…` shows only the new 1.0.2 definition/canonical/digest, the R70 task, the new R70 Lab harness, and the offline test-helper change. No F1/F2/F3 function source file is in that change set. The exact canonical bytes fetched from GitHub are 568 bytes; their SHA-256 was independently recomputed as `e94110371a20665f207956250584ec686c9705ed21a92018bd5003362ca7c0d9`, matching the committed digest.

The offline pytest suite, mutation suite and PostgreSQL Lab run were **not independently rerun**. The Lab host's raw outputs were not available to this review; the sanitized transcriptions and raw-output hashes remain Claude-reported evidence. No claim is made that those tests or Lab steps were rerun by the reviewer.

## 3. Findings

### R70-IR-01 — Blocking: lone surrogate code points are not rejected at envelope validation

**Evidence**

C1 §4.1 E-3 requires strings in the entire L2 file to contain no lone surrogates. C1 §5.4 S-1 also defines semantic strings as Unicode scalar values. The R70 helper's `_parse_raw()` installs a duplicate-key hook and raw-number callbacks, but no string validation. Python's `json.loads()` accepts an escaped lone surrogate such as `"\\ud800"`. `_load_envelope()` returns the `non_semantic` subtree without any string walk, so a lone surrogate there is accepted. In the `semantic` subtree, `_validate_semantic()` checks NFC and control characters but does not explicitly reject surrogate code points; NFC normalization of a lone surrogate does not itself reject it.

**Impact**

The envelope helper accepts content that the C1 envelope profile declares invalid. A later UTF-8 encoding failure is not a substitute for rejecting invalid string data at the defined validation stage, and it does not protect the un-hashed `non_semantic` section.

**Required correction**

Add an explicit Unicode-scalar validation for all decoded JSON strings and member names across the complete envelope, including `non_semantic`, before returning the envelope. Reject lone surrogate code points, including escaped forms. Add tests for nested lone surrogates in both sections and for object member names. Keep the semantic-only number boundary unchanged.

### R70-IR-02 — Blocking: Unicode noncharacters are not rejected in semantic strings

**Evidence**

C1 §5.4 S-2 explicitly rejects Unicode noncharacters in semantic strings. The current `_validate_semantic()` checks NFC and the C0/C1 control ranges, but does not test the Unicode noncharacter ranges. For example, U+FDD0 is NFC-stable and is not matched by the control-character regular expression, so it passes the current string predicate. The R70 tests cover decomposed NFC text and control/type boundaries but do not cover noncharacters.

**Impact**

A semantic value containing a prohibited Unicode noncharacter can pass the helper's semantic string validation and be canonicalized, contrary to the profile rule.

**Required correction**

Extend semantic string validation to reject Unicode noncharacters (including U+FDD0–U+FDEF and the U+FFFE/U+FFFF code points in every plane), in addition to the existing NFC and control-character checks. Add positive/negative boundary tests. Do not apply this semantic-string restriction to `non_semantic` unless the envelope rule independently requires it.

## 4. Correctly completed portions

1. **Format/semantic separation:** the 1.0.2 hashed semantic object contains no `format`, `format_contract_id` or `format_contract_version`. The format pair is represented in the kind-contract row by the Lab harness. This addresses R69-IR-01 and follows DL-079 (i), (iii) and the accepted boundary in DL-084.
2. **Version lineage:** the report and helper preserve 1.0.0 and 1.0.1 as immutable historical versions; 1.0.2 equals the 1.0.1 semantic value with only the `format` object removed. The report/run record identify 1.0.1 as a superseded intermediate. No historical file or row mutation is claimed.
3. **Raw numeric lexemes:** `_parse_raw()` preserves integer and float tokens as text; `_semantic_value()` rejects `-0`, fractions and exponent forms only under `semantic`; `_check_int_lexeme()` checks the original decimal digits against ±(2^53−1) before `int()`. The test cases exercise semantic and non-semantic examples and duplicate keys in both sections. This addresses the two R69-IR-02 defects within the numeric boundary.
4. **Digest:** the fetched canonical file is 568 bytes and its SHA-256 matches the committed 1.0.2 digest. The semantic object keeps validator semantic version 1.0.0, UTC, integer epoch-millisecond encoding for `open_time`, and the existing OHLCV record declarations. Keeping validator semantic version 1.0.0 is consistent with DL-079 (iii) absent evidence of changed validator verdict semantics; the report correctly identifies the absence of a production validator as a limitation.
5. **Change scope:** the implementation comparison contains no F1/F2/F3 SQL function source changes. The only SQL-directory changes are the offline helper and the new R70 harness, as allowed by the task.
6. **Lab harness design:** the committed harness checks registration/replay/conflicting content, immutable rows, writer permissions, and matching/crossed F2 pairs for 1.0.0, 1.0.1 and 1.0.2. The grouped stdout transcription clearly identifies itself as a transcription rather than raw stdout.

## 5. Acceptance criteria and evidence limitations

- Criteria 1–3: source-level review supports the intended 1.0.2 semantic/row boundary and preservation of prior definitions. The reported Lab evidence supports row preservation, but raw Lab output was not independently inspected.
- Criteria 4–5: **not met** because R70-IR-01 and R70-IR-02 leave the string-validation profile incomplete.
- Criterion 6: Claude reports 35 focused tests, 147 full `sql/` tests and 8/8 mutants caught. Those results were not rerun by the reviewer, and the test suite does not cover the two findings above.
- Criterion 7: the sanitized Lab record and grouped harness transcription report the requested results. Raw outputs remain host-only and the Lab run was not independently reproduced.
- Criterion 8: the GitHub compare supports that F1/F2/F3 function sources were not changed.
- **Criterion 9: not fully satisfied / not verified.** The addendum correctly states that the complete staged diff of `383c281a…` was read by the Owner before that commit and explicitly approved. It also states that a full pre-commit read is not demonstrated for `7aba4ed5…`, and that the full report diff for `b586fc40…` was read only after that commit. The latter cannot be retroactively made a pre-commit read. The hooks, privacy scans and `git diff --cached --check` results are reported as passing, but they do not replace the required full-diff read.
- Criterion 10: the Channel B report and addendum provide paths, SHAs, reported tests, evidence hashes, deviations and residual risks. The report's original blanket claim that every criterion was met is properly withdrawn by the addendum.

The source-hash-list omission in the ephemeral Lab runner is documented, with the 1.0.2 file hashes subsequently checked against the Lab checkout and repository. The grouped harness stdout is also clearly labelled. These are disclosed evidence limitations, not additional source-level blockers found in this review.

## 6. Disposition and next step

- R70 is **not accepted**. Keep task status **PARTIAL**; do not close NEXT_ACTIONS item 139.
- Preserve all four R70 commits, the 1.0.0/1.0.1/1.0.2 files, evidence and Lab databases. Do not amend or rewrite history.
- Issue a bounded successor correction for the two string-validation findings, with tests for lone surrogates across the whole envelope and Unicode noncharacters in semantic strings. Keep the existing semantic-only number behavior and all immutable history unchanged.
- The criterion-9 process gap must remain explicitly disclosed. Do not claim retroactive satisfaction for the report commit. A future task/commit must follow the staged-diff review rule prospectively.
- No adapter/runtime integration, O-2 closure, Production readiness or deployment is implied. O-2 remains BLOCKED.

