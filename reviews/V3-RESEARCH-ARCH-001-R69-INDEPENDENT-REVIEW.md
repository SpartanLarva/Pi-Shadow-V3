# V3-RESEARCH-ARCH-001-R69 — Independent review

**Reviewed task:** `V3-RESEARCH-ARCH-001-R69`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R69-L2-OHLCV-PROFILE-CORRECTION`  
**Reviewed tip:** `ecb517029671879a13368b19e9cc0adff6916093`  
**Execution base:** `7b8db4ae47a7e589f6dd4b6dad79ae97ccf0749d`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R69-independent-review`  
**Date:** 2027-01-01  
**Reviewer:** ChatGPT

## 1. Verdict

**FAIL — CORRECTION REQUIRED. R69 IS NOT ACCEPTED.**

R69 makes the two intended changes: the exact raw `-0` token is rejected by the offline helper, and the new OHLCV definition adds an integer instant-encoding declaration. The old 1.0.0 files are byte-identical to the execution base, and the reported Lab harness exercises immutable registration and F2 format-pair behavior.

However, the resulting definition and helper do not fully conform to the accepted L2-CANON-1 profile described by DL-084 and the relevant C1 rules. These are source-level findings, not failures of the reported Lab run.

## 2. Scope and method

Reviewed directly from GitHub:
- R69 Channel A task and Channel B report;
- complete R69 changed-file list and commit comparison against the execution base;
- new 1.0.1 definition, canonical bytes and digest file;
- the unchanged 1.0.0 definition, canonical bytes and digest file;
- `sql/test_rss_register_finalize_generation.py`;
- `sql/r69_l2_101_pg_lab_harness.py`;
- R69 evidence transcriptions;
- DL-079, DL-084, and C1 §§3–5, 7–8 as relevant to the findings.

The source review was performed independently. The offline pytest suite, mutation tests, PostgreSQL Lab run, host isolation, hooks and privacy scan were **not independently rerun**; those results remain Claude-reported evidence. No Lab shell/SSH access was used.

## 3. Findings

### R69-IR-01 — Blocking: format-pair metadata remains inside the hashed semantic value

**Evidence**

The new `data_contract/l2/ohlcv_bars.1.0.1.l2.json` retains:

- `semantic.format.contract_id = "ohlcv.bars.records"`
- `semantic.format.contract_version = "1.0.1"`

Both are consequently included in the 1.0.1 canonical bytes and digest. The test `test_l2_definition_conforms_and_digest_reproduces` explicitly requires this object to be present in the semantic value, and `test_l2_100_is_preserved_and_101_declares_integer_instant_encoding` treats the format-version change as one of the semantic differences.

This conflicts with the separation described in C1 §§3.2–3.3: `format_contract_id` and `format_contract_version` are representation metadata stored in the immutable kind-contract row, not members of the hashed semantic value. DL-079 (i) establishes those row columns; DL-079 (iii) separates semantic conformance identity from non-semantic release/representation identity. DL-084 accepted D-1, D-2 and D-4 and the D-3 first-artifact direction; it expressly did **not** accept all remaining C1 proposal text. The exact member list was to be settled in the first concrete artifact. R69 does not explain why it retains the duplicated format pair in the hashed semantic value or reconcile that choice with the C1 separation.

**Impact**

The 1.0.1 digest changes for two reasons at once: the new `time.instant_encoding` declaration and the change to `format.contract_version`. Thus the digest does not isolate the semantic conformance change. The row already stores the format pair, so this duplicates identity metadata in the digest-bound semantic section and couples the digest to the row's representation version.

**Required correction**

In a successor, keep the 1.0.0 and 1.0.1 files, canonical bytes, digests and persisted rows unchanged. Define a new corrected version that follows the semantic/representation separation: keep the format pair in the kind-contract row and outside the hashed semantic value. Because the 1.0.1 row has already been registered and is immutable, do not update it; use a new logical/format version and digest for the corrected definition. Preserve the full lineage and explicitly mark 1.0.1 as an intermediate superseded version. If source evidence is produced showing that the Owner intended the format pair to remain inside the hashed semantic value, present that exact evidence and rationale before changing this recommendation.

### R69-IR-02 — Blocking: lexical restrictions are applied to the entire envelope, not only to `semantic`

**Evidence**

`_load_strict()` calls `json.loads()` with `parse_float=no_float` and `parse_int=strict_int` for the whole L2 document. Those callbacks therefore reject fractions, exponent notation, `-0` and out-of-range integers wherever they occur, including under `non_semantic`.

C1 §4.2 L-2/L-3 applies these lexical restrictions to number lexemes **inside the semantic value only**. C1 §4.2 L-4 and §4.1 E-5 explicitly allow `non_semantic` to contain null, fractions, exponents and numbers outside the semantic integer range because that section is not hashed. DL-084 says non-semantic content does not affect the digest. The helper currently rejects otherwise valid envelope content that the profile permits.

In addition, `strict_int()` converts the raw token with `int(s)` before checking the range. Python's arbitrary-precision integer conversion does not round this value, so the present result is not shown to be numerically unsafe; nevertheless, C1 L-3 requires checking the digit string against the permitted range before conversion, and the current implementation does not follow that specified order.

**Impact**

The offline helper is not an exact implementation of the accepted profile boundary. It can reject a valid L2 file because of a non-semantic value, and its range check does not demonstrate the required pre-conversion lexical check.

**Required correction**

Use a parsing/lexeme-preservation approach that can validate number tokens in the `semantic` subtree according to L2-CANON-1 while allowing well-formed JSON number forms in `non_semantic`. Check the raw integer digit string against ±(2^53−1) before converting it. Add explicit tests proving that non-semantic null/fraction/exponent/large-integer/negative-zero values do not change the semantic digest and are not rejected by semantic-only lexical rules, while the same prohibited lexemes under `semantic` are rejected.

## 4. Correctly completed portions

1. **Raw `-0` test:** the test now passes the unchanged literal `{"a":-0}` and checks for the negative-zero lexeme rejection. The implementation receives the original integer lexeme through `parse_int`.
2. **Integer boundaries:** tests cover acceptance of both ±(2^53−1) endpoints and rejection outside them.
3. **Instant encoding:** `time.instant_encoding = "INTEGER"` is in the hashed semantic value, and `record.instant_columns = ["open_time"]`; the accompanying non-semantic explanation states the intended UTC epoch-millisecond meaning. This is directionally consistent with DL-084's D-3 direction. The exact profile should retain an unambiguous semantic definition of the epoch origin and the rule that the encoding applies to each member of `instant_columns`.
4. **Historical 1.0.0 preservation:** independently compared Git blob SHAs for the 1.0.0 JSON, canonical JSON and SHA file at the execution base and R69 tip; all three are identical.
5. **Change scope:** GitHub comparison from the execution base shows the expected R69 task, report, state/evidence, new 1.0.1 definition, harness and test-helper paths. F1/F2/F3 SQL function source files are not changed in the compare.
6. **Branch separation:** `main` remains `3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281`; `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`. Neither branch contains the R69 task commits.

## 5. Evidence and limitations

Claude reports:
- focused offline test file: 34 passed;
- full `sql/` suite: 146 passed;
- 3/3 offline mutants caught;
- R69 synthetic Lab harness: 20 PASS, 0 FAIL, 0 NOT EXERCISED;
- unchanged R63 harness: 175 PASS, 0 FAIL, 1 NOT EXERCISED, 3 OBSERVED;
- unchanged R67 harness: 168 PASS, 0 FAIL, 2 NOT EXERCISED;
- new 1.0.1 kind-contract row registered through the controlled writer; exact replay and conflicting-content behavior exercised; 1.0.0 row unchanged; F2 accepts matching format pairs and rejects crossed pairs;
- hook, privacy scan and staged whitespace checks passed on the reported staged states.

These measurements and environment/isolation claims were not independently reproduced. The committed sanitized evidence transcriptions and raw-output SHA-256 values preserve the reported lineage, but raw Lab outputs remain host-only. This is a limitation on the strength of the independent review, not evidence that the reported results are false.

The validator `semantic_version` remains `1.0.0`. DL-079 (iii) says validator semantic version changes only when validator verdict semantics change. R69 provides no evidence that an implemented validator's verdicts changed; no version bump is required by this review absent such evidence. Keep this distinction explicit in the correction report rather than automatically advancing the validator version.

## 6. Disposition and next step

- R69 is **not accepted** and does not close NEXT_ACTIONS item 139.
- Preserve all R69 commits, files, evidence, and the registered 1.0.1 row. Do not rewrite history or mutate either immutable row.
- A bounded successor correction should create a new corrected L2 version and immutable row, repair the semantic-only lexical-validation helper, and rerun the focused offline and existing synthetic Lab checks while preserving 1.0.0 and 1.0.1.
- After that successor, perform another independent review. Item 139 remains open until the corrected semantic definition, profile helper and lineage are accepted.

No production, adapter, runtime, real-data or guarded-data action is implied or authorized.
