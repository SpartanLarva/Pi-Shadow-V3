# V3-RESEARCH-ARCH-001-R69 — Correct the first OHLCV L2 profile and strict lexical test

**Task ID:** V3-RESEARCH-ARCH-001-R69  
**Date issued:** 2027-01-01  
**Priority:** P1  
**Issued by:** ChatGPT (within the existing Owner authorization and DL-016)

## Objective

Close the two bounded L2 findings carried by NEXT_ACTIONS item 139 and the R67 independent review:

1. Make the offline L2 test helper reject the raw JSON number token `-0` before conversion, and test that exact token without modifying the input.
2. Make the first OHLCV L2 definition state unambiguously that `open_time` is an integer Unix-epoch-millisecond instant in UTC.

Preserve the accepted L2-CANON-1 profile and immutable kind-contract lineage. This is a bounded non-production synthetic correction, not an adapter or Production task.

## Verified starting context

- Execution base: `7b8db4ae47a7e589f6dd4b6dad79ae97ccf0749d`, the current tip of `review/V3-RESEARCH-ARCH-001-R68-independent-review` when this task was issued.
- The R67 independent review is `reviews/V3-RESEARCH-ARCH-001-R67-INDEPENDENT-REVIEW.md`, verdict PARTIAL — NOT ACCEPTED. Its L2 findings are IR-02 and IR-03.
- Current definition: `data_contract/l2/ohlcv_bars.l2.json`; current semantic format version `ohlcv.bars.records / 1.0.0`.
- Current canonicalization is RFC 8785 JCS under `L2-CANON-1`; accepted restrictions are recorded in DL-084.
- DL-079 (iii) requires a semantic change to create a new logical contract version and digest. Kind-contract rows are immutable under DL-079 (i). The existing version-1.0.0 row must not be updated or replaced.
- DL-086 authorizes bounded implementation and synthetic verification in the isolated V3-only non-production Lab. All standing exclusions remain in force.

## Scope

### A. Raw number lexeme validation in the offline test helper

In `sql/test_rss_register_finalize_generation.py`:

1. Change `_load_strict()` to supply a `parse_int` callback that receives and validates the original number lexeme before calling `int()`.
2. Reject exactly the lexical forms prohibited by DL-084/D-2: `-0`, fractions, exponent notation, and integers outside ±(2^53−1). Fractions and exponents must continue to be rejected by the existing parse-float path.
3. Preserve the existing duplicate-key and non-finite-constant rejection behavior.
4. Replace the broken test input `'{"a":-0}'.replace('-0', '1.5')` with the unchanged literal `'{"a":-0}'`. Add direct boundary tests for both accepted integer endpoints and rejection immediately outside them.
5. Keep the claim precise: this is an offline source/definition verification helper, not a production parser or runtime validator.

### B. Explicit OHLCV instant value representation

1. Inspect the existing L2 definition, its canonical bytes/digest, kind-contract registration path, fixtures, and the actual R67 persisted kind-contract row/key before editing.
2. Add the smallest clear semantic declaration that fixes `open_time` as an integer epoch-millisecond value, with UTC already specified by the existing `time` object. The declaration must be part of the hashed `semantic` value, not `non_semantic`.
3. Keep the existing `instant_columns` set and other OHLCV semantics unchanged unless direct source evidence shows a necessary correction. Do not add calendar/session identifiers: the R67 review found none are needed for this first slice.
4. Treat the added type/encoding declaration as a semantic change. Advance the format contract version from `1.0.0` to the next patch version `1.0.1`, and register a **new immutable logical kind-contract row** under the next patch logical contract version for the same kind key, following the actual repository conventions. Confirm the exact row-key/version relationship from source before writing.
5. Recompute and commit the canonical bytes and SHA-256 digest from the semantic value using the existing L2-CANON-1 profile. Register the new digest and format pair through the existing controlled writer only.
6. Preserve the existing 1.0.0 definition, canonical bytes, digest and kind-contract row unchanged. No UPDATE, DELETE, backfill, replacement or mutation of the old row. If the required new row cannot be registered safely, stop before writes and report the exact blocker.

### C. Verification and evidence

- Run the focused offline test file and the full relevant `sql/` offline suite.
- Run the existing synthetic Lab verification needed to prove that the new immutable kind-contract row is registered and that F2 accepts the new format pair while the prior row remains unchanged. Reuse existing harness patterns and the already authorized V3-only Lab. No new runner, registry, persistence layer or service.
- Capture before/after evidence for the relevant kind-contract rows and verify the old row's values remain byte-for-byte unchanged. Preserve existing Lab databases, roles, rows and evidence; no cleanup.
- Independently recompute the new canonical bytes and digest using the existing independent methods already used for L2 evidence. Record exact commands and actual results.
- Do not claim that a database constraint recomputes the digest; it remains a reviewed evidence comparison unless the existing implementation already proves otherwise.

## Restrictions

- No changes to F1, F2 or F3 function behavior, signatures, result codes, lock/check order, grants or accepted contracts.
- No changes to DL-079 or DL-084; no new decision-log entry. Do not revise or silently accept proposal C1 as a whole.
- No adapter, broker, worker, pipeline, real/guarded/market data, V2, Production, rollout, deployment, host configuration, package installation, service registration, TCP listener, sudo/root or privileged workaround.
- No new canonicalizer dependency or generic parser/canonicalizer subsystem.
- No destructive cleanup, history rewrite, force push, or publication to `main` / `development/v3-build`.
- Preserve all historical evidence and lineage. Do not expose private host, account, filesystem or credential details in the public repository.
- If the actual version mapping, row identity, or immutable-writer behavior differs from the assumptions above, stop only the affected write and report the exact source evidence and safe alternatives; do not guess.

## Acceptance criteria

1. The raw `-0` token is rejected before numeric conversion; the exact unchanged test case proves it. Fractions, exponent notation and out-of-range integers are rejected; both safe-integer endpoints are accepted.
2. The OHLCV semantic section explicitly states that `open_time` is an integer epoch-millisecond instant, and UTC remains explicit.
3. The semantic change has a new format contract version, new logical kind-contract version and new digest, with the old version and immutable row preserved unchanged.
4. The new digest is reproducible from the committed L2 file under L2-CANON-1 and matches the new persisted kind-contract row.
5. Offline tests and relevant synthetic Lab checks pass; any NOT EXERCISED case is explicitly identified and not reported as passed.
6. F1/F2/F3 SQL function sources and accepted API/locking/result semantics are unchanged.
7. The full staged diff is read before each commit; project hook, privacy scan and `git diff --cached --check` are run on the exact staged state. Report actual results only.
8. Channel B report records exact changed paths, commit SHAs, tests, Lab evidence hashes/locations, deviations, defects and residual risks.

## Deliverables

- Minimal correction to the offline L2 strict parser helper and tests.
- New immutable OHLCV L2 semantic version with canonical bytes and digest; old version preserved.
- Synthetic Lab registration and focused verification evidence.
- Channel B report using the existing report template.

This task does not close item 139 by itself. Closure follows independent review of the changes and evidence.
