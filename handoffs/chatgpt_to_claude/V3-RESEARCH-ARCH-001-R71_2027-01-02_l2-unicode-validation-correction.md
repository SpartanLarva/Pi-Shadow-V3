# V3-RESEARCH-ARCH-001-R71 — Correct L2 envelope Unicode validation

**Task ID:** V3-RESEARCH-ARCH-001-R71  
**Date issued:** 2027-01-02  
**Priority:** P1  
**Issued by:** ChatGPT (bounded successor under DL-016)

## Objective

Correct the two blocking findings in the independent R70 review:

- R70-IR-01: reject lone surrogate code points across the complete L2 JSON envelope, including `non_semantic` and object member names.
- R70-IR-02: reject Unicode noncharacters in semantic string values under the L2 profile.

Preserve R70, all previous L2 versions, reports, evidence and commit history. R71 is a bounded offline-helper/test correction; it must not change the 1.0.2 semantic value, canonical bytes, digest, kind-contract rows or F1/F2/F3 behavior.

## Verified starting context

- Execution base: `d0018d8bb71c6fe7cda84a641fa46b7911a53c7e`, the R70 task branch after recording the independent review outcome in `NEXT_ACTIONS.md` and `CURRENT_STATE.md`.
- R70 reviewed tip: `c203fc11064eb505757be8b7afcb64e5c6e29bfd`.
- R70 independent review: `reviews/V3-RESEARCH-ARCH-001-R70-INDEPENDENT-REVIEW.md` on `review/V3-RESEARCH-ARCH-001-R70-independent-review`, verdict **FAIL — CORRECTION REQUIRED**.
- R70 findings: R70-IR-01 and R70-IR-02. R70 remains **PARTIAL / NOT ACCEPTED**. Its criterion-9 historical process gap is not retroactively repairable and must remain disclosed.
- Accepted profile authorities: DL-079 (i), (iii); DL-084 D-1 and D-2; relevant C1 profile rules, especially §4.1 E-3 and §5.4 S-1/S-2. Do not treat every C1 proposal statement as Owner-accepted.
- Current 1.0.2 digest: `e94110371a20665f207956250584ec686c9705ed21a92018bd5003362ca7c0d9`. It must remain unchanged.
- Lab authorization is not needed for this task: the requested change is confined to the offline helper and its tests. Do not access or modify any Lab database.

## Scope

### A. Envelope-wide Unicode scalar validation

In `sql/test_rss_register_finalize_generation.py`:

1. Correct the existing raw/envelope helper so every decoded JSON string and object member name in the complete L2 document is checked for Unicode scalar validity.
2. Reject lone surrogate code points (U+D800–U+DFFF), including escaped JSON forms, at any depth and in either `semantic` or `non_semantic`.
3. Accept a valid escaped surrogate pair when the JSON decoder produces the corresponding Unicode scalar value.
4. Keep the existing duplicate-member-name rejection at every depth and the existing invalid-JSON/non-finite-constant rejection.
5. Do not apply semantic-only NFC, control-character or noncharacter restrictions to `non_semantic` unless an independently accepted envelope rule requires it.

### B. Semantic noncharacter validation

1. Extend semantic string validation to reject Unicode noncharacters, including U+FDD0–U+FDEF and code points ending in U+FFFE or U+FFFF in every Unicode plane.
2. Keep the existing NFC and C0/C1 control-character checks.
3. Apply this noncharacter restriction to semantic string values only; member names are already restricted to the ASCII profile.
4. Preserve all existing semantic type, raw-number-lexeme, safe-integer and envelope-boundary behavior from R70.

### C. Tests and verification

1. Add tests proving that lone surrogates are rejected in nested semantic and non-semantic string values and in object member names.
2. Add a test proving a valid escaped surrogate pair is accepted as a Unicode scalar value.
3. Add tests for noncharacter rejection in semantic strings at the relevant range boundaries, including U+FDD0, U+FDEF, U+FFFE, U+FFFF and supplementary-plane noncharacters.
4. Prove that a noncharacter in `non_semantic` is not rejected by the semantic-only noncharacter rule, while lone surrogates remain rejected envelope-wide.
5. Preserve and rerun the R70 numeric boundary tests: semantic `-0`, fractions, exponent notation and out-of-range integers rejected; non-semantic examples accepted and excluded from the digest; raw integer range checked before conversion; duplicate keys rejected.
6. Re-run the focused test file and full relevant `sql/` suite. Add mutation checks that demonstrate the new surrogate and noncharacter tests fail if their respective validation is removed.
7. Recompute the 1.0.2 digest from the unchanged committed definition and prove it remains exactly `e94110371a20665f207956250584ec686c9705ed21a92018bd5003362ca7c0d9`.
8. No Lab run is required or authorized by this task; do not access PostgreSQL or the Lab host.

## Restrictions

- Only `sql/test_rss_register_finalize_generation.py` may change in this task.
- Do not change any `data_contract/l2/` file, canonical bytes, digest, persisted kind-contract row, prior evidence or report.
- Do not change `sql/rss_*.sql`, F1/F2/F3 functions, signatures, grants, result codes, lock/check order or accepted contracts.
- Do not change DL-079, DL-084 or any other decision-log entry.
- No new dependency, parser subsystem, generic abstraction, registry, persistence, service or infrastructure.
- No Lab, PostgreSQL, real/guarded/market data, V2, adapter/runtime, Production, rollout or deployment activity.
- Preserve all historical commits and evidence. Do not amend, rebase, force-push, delete or rewrite history.
- R70 remains PARTIAL and not accepted. Do not claim that R71 retroactively satisfies R70 acceptance criterion 9 or changes the historical fact that the R70 report diff was not read before its commit.
- For every R71 commit, read the complete exact staged diff before committing; run the project hook, privacy scan and `git diff --cached --check` on that exact staged state. Report actual results only.

## Acceptance criteria

1. Every JSON string and member name in the complete L2 envelope is rejected if it contains a lone surrogate code point, including inside `non_semantic`.
2. Valid escaped surrogate pairs are accepted as valid Unicode scalar values.
3. Semantic strings reject the full Unicode noncharacter set; the tests cover BMP and supplementary-plane boundaries.
4. The semantic-only scope of noncharacter checks is preserved; non-semantic noncharacters do not affect semantic validation or digest.
5. All R70 number-lexeme, duplicate-key, envelope and semantic type/string behavior remains intact, except for the two specified corrections.
6. Focused and full offline suites pass; new mutation checks catch removal of both new validation rules.
7. The 1.0.2 definition, canonical bytes and digest remain byte-identical to R70; the digest remains the stated SHA-256.
8. No Lab, PostgreSQL, production, adapter/runtime, decision-log or out-of-scope change occurs.
9. Full staged diffs are read before each R71 commit; the project hook, privacy scan and `git diff --cached --check` run on each exact staged state.
10. Channel B report records exact paths, commit SHAs, tests and mutation results, checks, deviations, defects and residual risks.

## Deliverables

- Corrected offline envelope/semantic string validation in the existing helper.
- Focused tests for lone surrogates, valid surrogate pairs and Unicode noncharacters.
- Offline test and mutation evidence.
- Channel B report using the existing report template.

R71 does not itself close NEXT_ACTIONS item 139. Closure follows independent review of the corrected helper and evidence. R70 remains separately recorded as PARTIAL / NOT ACCEPTED.
