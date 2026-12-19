# V3-VERTICAL-002 — Independent Review

**Review date:** 2026-12-19  
**Reviewer:** ChatGPT (independent architectural review)  
**Review result:** PASS WITH LIMITATIONS — BLOCKED disposition is justified; no implementation accepted or attempted.

## Scope and evidence examined

Reviewed:

- Task: `handoffs/chatgpt_to_claude/V3-VERTICAL-002_2026-12-19_territory-safe-data-access-continuation.md`
- Claude report: `handoffs/claude_to_chatgpt/V3-VERTICAL-002-REPORT.md` (blob SHA `98f029c8e8232b32ecd9045f846ac5cffe0828b8`; report commit `9709d98f1eaa56aafdb1f92cdf85a190368f2851`)
- `data_contract/loader.py` (blob SHA `7c1a40b4969b6e0cb67fd024f4b3b2a383bcc5b0`)
- `protocols/exp0001_common.py` (blob SHA `5ea01562ca7ee242afa7f599395c95596093d1ba`)
- `PISHADOW_V3.md` (blob SHA `9aa0ae251be349c6f910d2c930bb3fb0a4a455e1`)
- `NEXT_ACTIONS.md` and `CURRENT_STATE.md` on `development/v3-build`.

The remote branch was verified at `9709d98f1eaa56aafdb1f92cdf85a190368f2851` before this review write. No Lab, runtime, raw market data, holdout data, services, databases or Production were accessed.

## Findings

### 1. Stop decision and no-code disposition — PASS

The task explicitly prohibited creating a substitute authority and required stopping if `get_observation_territory()` was absent or ambiguous. The report states that no V3 implementation exists and that no code or tests were changed. This is the correct response to the task's stop condition; implementing a new authority or silently borrowing V2 would have exceeded scope.

The report's status `BLOCKED` is appropriate. No test was run, and the report correctly does not claim a behavioural baseline or a before/after measurement.

### 2. V3 loader has no symbol-territory enforcement — VERIFIED from published source

Independent inspection of `data_contract/loader.py` confirms:

- `load`, `load_funding` and `load_premium` accept caller-supplied symbols and enforce month/hypothesis holdout rules; no observation-territory authority or symbol-scope check appears in this module.
- `load_quotes` accepts an optional symbol list (or all symbols) and enforces a separate quote-day/purpose guard; it also has no observation-territory check.

**Accuracy correction to Claude's report:** the statement that all loader paths check only month-level holdout access is too broad. `load_quotes` uses a day-based holdout boundary and a required purpose. This does not change the finding that no symbol-territory check exists.

### 3. Direct-read bypass in the common protocol helper — VERIFIED from published source

Independent inspection of `protocols/exp0001_common.py` confirms that `symbols()` discovers symbols by globbing archive filenames, and `load(sym, months)` opens the archive ZIP files directly rather than using `data_contract/loader.py`. This is a concrete path outside the loader guard. It reinforces that a loader-only change would not, by itself, prove the invariant for all V3 reads.

### 4. Absence of the V3 authority and Lab/V2 findings — PASS WITH LIMITATIONS

The report's V3 and Lab searches support the conclusion that the required named authority was not found. The GitHub V3 source inspection is consistent with that conclusion. However, ChatGPT cannot independently reproduce the Lab V3 and Lab V2 searches from repository content; those findings remain executor-reported evidence. The report also gives search descriptions rather than exact command lines and raw outputs, so the exact search execution is not fully reproducible from the report alone.

The V2 implementation details and its two definitions were not independently inspected in this review. They must not be treated as an approved or verified V3 dependency.

### 5. Options A/B/C — clarification required

- **A (reuse V2 authority): NOT RECOMMENDED as currently phrased.** The report itself identifies a different data layer and manifest relationship. Reuse would create cross-system coupling and requires explicit Owner approval of source-of-truth ownership and semantics. It is not a minimal implementation fix.
- **B (define a V3 authority): the only direction that can directly resolve the missing V3 authority, but not yet a complete decision.** The Owner must define the semantics and canonical source of V3 observation territory. Frozen per-protocol universe files are candidates, not automatically a single authoritative territory; their scope and relationship to each other must be explicit. The authority must be singular and must govern every relevant read path, including direct readers such as `exp0001_common.py`.
- **C (add a caller-supplied scope parameter while leaving the source undefined): INSUFFICIENT to satisfy the invariant.** A parameter is only an enforcement seam. Without a defined, trusted territory source and a sole authority, the system cannot prove `loaded_symbols ⊆ observation_territory`. C may be useful later as a narrow implementation detail after the authority is decided, but it does not resolve G-08 or unblock the invariant on its own.

No architecture option is selected by this review. The choice of territory semantics/source remains Owner-reserved under `PISHADOW_V3.md` §§2–3, 5.

### 6. Scope and repository safety — PASS

The report says only the Channel B report was added; no code, tests, configuration, state documents or history were changed. GitHub compare confirms that the only commit after the task-issuing commit adds `V3-VERTICAL-002-REPORT.md`. The report records `main` unchanged. No production or Lab write is reported.

## Conclusion

The BLOCKED result is justified and should be accepted as the terminal result of V3-VERTICAL-002. There is no safe in-scope implementation until V3's observation-territory authority and semantics are defined. The next step is an Owner architecture decision, not a loader patch and not an attempt to adapt V2 by assumption.

**Disposition: PASS WITH LIMITATIONS — report accepted as an accurate blocked handoff, subject to the corrections and evidence limitations above.** This review does not approve an architecture, select A/B/C, authorize implementation beyond DL-017, or authorize Production/Lab changes.
