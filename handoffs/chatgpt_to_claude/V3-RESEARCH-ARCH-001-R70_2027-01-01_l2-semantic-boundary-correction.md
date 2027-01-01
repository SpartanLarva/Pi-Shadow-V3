# V3-RESEARCH-ARCH-001-R70 — Correct L2 semantic/representation boundary and lexical validation scope

**Task ID:** V3-RESEARCH-ARCH-001-R70  
**Date issued:** 2027-01-01  
**Priority:** P1  
**Issued by:** ChatGPT (bounded successor under DL-016 and DL-086)

## Objective

Correct the two blocking findings in the independent R69 review:

- R69-IR-01: keep the format-contract pair as kind-contract row metadata, outside the hashed L2 semantic value.
- R69-IR-02: apply L2-CANON-1 number-lexeme restrictions only inside the hashed `semantic` value, and check integer range from the raw lexeme before numeric conversion.

Preserve R69 and all prior evidence as immutable history. R70 must not rewrite or mutate the 1.0.0 or 1.0.1 definitions or their persisted kind-contract rows.

## Verified starting context

- Execution base: `46652089338ee97faae41c3e2d017fb89329c568`, the R69 independent-review commit.
- R69 task tip reviewed: `ecb517029671879a13368b19e9cc0adff6916093`.
- R69 independent review: `reviews/V3-RESEARCH-ARCH-001-R69-INDEPENDENT-REVIEW.md`, verdict FAIL — CORRECTION REQUIRED; findings R69-IR-01 and R69-IR-02.
- Accepted authorities: DL-079 (i), (iii); DL-084 D-1, D-2, D-4 and the D-3 first-artifact direction. Relevant profile detail is in C1 §§3–5; DL-084 does not accept all other C1 proposal text, so do not claim that it does.
- Existing versions 1.0.0 and 1.0.1 are immutable historical versions. R69's 1.0.1 row was registered in its retained synthetic Lab database; do not update or delete it.
- Lab scope: DL-086, isolated V3-only PostgreSQL 18.7, synthetic data only. Preserve all existing Lab databases, roles, rows and evidence.

## Scope

### A. New corrected OHLCV definition

1. Inspect the existing 1.0.0 and R69 1.0.1 definitions, canonical bytes, digest files, row registration, tests and reports before editing.
2. Add a new corrected version **1.0.2**. Do not edit, rename, delete, regenerate or replace any 1.0.0 or 1.0.1 file or evidence.
3. In the new definition, keep the format-contract pair `format_contract_id = ohlcv.bars.records` and `format_contract_version = 1.0.2` in the kind-contract row only. Do **not** put a `format` object or either format-pair field inside the hashed `semantic` value. The file name and non-semantic explanatory metadata may identify this as the 1.0.2 definition, but those labels are not authoritative.
4. The hashed semantic value must retain:
   - `canonicalization = L2-CANON-1`;
   - validator contract id and validator semantic version;
   - UTC timezone;
   - `instant_unit = EPOCH_MILLISECONDS`;
   - `instant_encoding = INTEGER`;
   - `instant_columns = ["open_time"]`;
   - all existing OHLCV record semantics unchanged.
5. Keep `validator.semantic_version = 1.0.0` unless direct evidence establishes that validator verdict semantics changed. The format-definition version and validator semantic version are distinct. Explain the decision in the report.
6. Recompute the canonical bytes and SHA-256 from the new semantic value under L2-CANON-1. Verify independently with the existing methods. Do not use the old 1.0.1 digest or row as a starting value.
7. Register a **new immutable logical kind-contract row** for `(ohlcv.bars, 1.0.2)`, with format pair `(ohlcv.bars.records, 1.0.2)`, the new digest and `L2-CANON-1`, using only `rss.register_kind_contract`.
8. Preserve the existing 1.0.0 and 1.0.1 rows exactly. The new row is additive. If actual source or writer behavior prevents safe registration, stop before the affected write and report the exact blocker.

### B. Semantic-only lexical validation

In `sql/test_rss_register_finalize_generation.py`:

1. Correct the offline helper so it can distinguish the `semantic` subtree from `non_semantic` while preserving raw JSON number lexemes until the applicable validation stage.
2. Apply L2-CANON-1 semantic number restrictions only to `semantic`: reject raw `-0`, fractions, exponent notation and integers outside ±(2^53−1).
3. Check an integer token's raw decimal digits against the permitted range **before** converting it to a Python numeric value. Do not rely on post-conversion range checking.
4. Continue to reject duplicate object member names at every depth, invalid JSON, non-finite constants, and invalid semantic types/strings under the existing profile.
5. Permit well-formed JSON values in `non_semantic` that C1 §4.1 E-5 and §4.2 L-4 exempt from semantic restrictions, including `null`, fractions, exponent notation, integers outside ±(2^53−1), and raw `-0`. These values must not enter the canonical semantic bytes or digest.
6. Add tests proving:
   - each prohibited number lexeme is rejected inside `semantic`;
   - non-semantic examples listed above are accepted as envelope content;
   - changing only `non_semantic` values does not change the semantic canonical bytes or digest;
   - both safe-integer endpoints are accepted in `semantic`, and the adjacent out-of-range values are rejected before conversion;
   - duplicate keys remain rejected in both sections.
7. Keep this helper explicitly described as an offline source/definition verification helper, not a production parser or validator. Do not create a generic parser subsystem or new dependency.

### C. Synthetic verification and evidence

1. Reuse the existing R69/R67 harness patterns; do not create a new runner, registry, persistence layer or service.
2. Use a fresh R70 database in the already authorized V3-only Lab. Do not reuse or alter the R69 database or any earlier Lab database.
3. Prove that the new 1.0.2 row is registered by the controlled writer and that exact replay/conflicting-content behavior remains fail-closed.
4. Prove that the 1.0.0 and 1.0.1 rows remain unchanged and that F2 accepts each matching pair for 1.0.0, 1.0.1 and 1.0.2 while refusing crossed format pairs. Preserve the exact prior row evidence.
5. Run the focused offline test file and full relevant `sql/` suite; run mutation checks for the semantic-only lexeme boundary and format-pair exclusion.
6. Recompute the 1.0.2 canonical bytes and digest independently using Python, `jq` and Node as appropriate for the restricted value. Record exact commands and results.
7. Preserve raw Lab outputs on the Lab host and commit sanitized transcriptions and SHA-256 hashes only. Do not claim that the database recomputes the digest.
8. Keep all F1/F2/F3 function source files, signatures, result codes, lock/check order and grants unchanged. The new Lab harness and offline test helper are the only permitted SQL-directory changes.

## Restrictions

- Do not modify or delete any 1.0.0 or 1.0.1 file, canonical bytes, digest, persisted row, report or evidence.
- Do not UPDATE, DELETE, TRUNCATE, backfill, replace or mutate any immutable kind-contract row.
- Do not modify DL-079, DL-084 or other decision-log entries; do not add a new decision.
- Do not alter F1/F2/F3 function behavior, signatures, result codes, lock/check order, grants or accepted contracts.
- No adapter, broker, worker, pipeline, real/guarded/market data, V2, Production, rollout, deployment, host configuration, package installation, service registration, TCP listener, sudo/root or privileged workaround.
- No destructive cleanup, history rewrite, force push, or publication to `main` / `development/v3-build`.
- Preserve all historical evidence and lineage. Do not expose private host, account, filesystem or credential details in the public repository.
- If the correct version mapping, semantic boundary or row identity cannot be established from source, stop the affected write and report the exact evidence and alternatives. Do not guess.

## Acceptance criteria

1. The new 1.0.2 hashed semantic value contains the OHLCV conformance and validator semantic definition, but no format-contract id/version pair.
2. The 1.0.2 kind-contract row carries format pair `ohlcv.bars.records / 1.0.2`, the reproducible digest and `L2-CANON-1`.
3. Existing 1.0.0 and 1.0.1 definitions, canonical bytes, digest files and immutable rows remain unchanged.
4. The helper applies raw number-lexeme restrictions only inside `semantic`; it checks range before conversion and permits the specified non-semantic JSON values.
5. Tests prove both acceptance and rejection boundaries, semantic-only digest behavior, duplicate-key rejection and the exact `-0` case.
6. The focused offline suite, full `sql/` suite and mutation checks pass; any NOT EXERCISED result is clearly identified.
7. Synthetic Lab evidence proves new-row registration, immutable history preservation and matching/crossed F2 format-pair behavior for all three versions.
8. F1/F2/F3 function sources and accepted API/locking/result semantics are unchanged.
9. Full staged diffs are read before each commit; project hook, privacy scan and `git diff --cached --check` run on the exact staged state. Report actual results only.
10. Channel B report records exact paths, commit SHAs, tests, Lab evidence hashes/locations, deviations, defects and residual risks.

## Deliverables

- New corrected OHLCV 1.0.2 definition, canonical bytes and digest.
- Semantic-only raw-lexeme validation helper and focused tests.
- R70 synthetic Lab harness/evidence, preserving all prior rows.
- Channel B report using the existing report template.

R70 does not close NEXT_ACTIONS item 139 by itself. Closure follows independent review of the corrected source and evidence.
