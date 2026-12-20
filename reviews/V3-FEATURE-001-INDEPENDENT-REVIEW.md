# V3-FEATURE-001 — Independent review

**Review date:** 2026-12-20  
**Reviewed report:** `handoffs/claude_to_chatgpt/V3-FEATURE-001-REPORT.md`  
**Report commit:** `87521ec13a0f2c80c7c7c67cf3b8fed4e8d6fe6f`  
**Source ref reported by Claude:** `cd6662b2851959911b77e704fecf9877047b0ade`  
**Review scope:** report, source paths cited by the report, commit diff and branch refs. No real-data execution.

## Verdict

**ACCEPTED — PASS WITH LIMITATIONS.**

The report satisfies the evidence-inventory task. It traces the material calculations, classifies their roles, compares the duplicated event-building paths, records temporal semantics and test gaps, and recommends a narrowly bounded next step. It does not claim that a Feature Engine architecture has been approved.

## Independently verified

1. GitHub confirms the report commit adds only `handoffs/claude_to_chatgpt/V3-FEATURE-001-REPORT.md`.
2. At review time, `development/v3-build` points exactly to the report commit `87521ec13a0f2c80c7c7c67cf3b8fed4e8d6fe6f`; no later branch changes were present.
3. `main` remains at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.
4. Source inspection confirms the repeated True Range and ATR expressions in `exp0001_g_selection.py`, `exp0001_events.py` and `exp0001_power_table.py`. The first close is used as its own previous close; ATR is the first n outputs of a 14-element convolution kernel, so the first 13 outputs are divided by 14 despite having fewer than 14 observations.
5. The same hour/weekend regressors, slot-window masks, rolling OLS construction and accepted-event condition ordering are present in the event and power-table implementations. The event builder additionally sorts residuals for percentile output and computes forward labels; the power table aggregates counts/exclusions.
6. `exp0001_g_selection.py` contains the single `derive` definition, imported by the other two scripts.
7. `test_exp0001_common.py` tests the data-access wrapper and territory/loader behavior, not the True Range, ATR, gate, OLS residual or event-admission calculations.
8. The proposed C1+C2 extraction can be isolated as a pure helper with synthetic parity tests without changing the registered EXP-0001 scripts or their outputs.

## Limitations and qualifications

- Aggregate equality of event counts, event-day/symbol-day counts and runinfo rows is **not row-level proof** that the event builder and power table contain the identical accepted event set. The report acknowledges that its evidence is aggregate; do not upgrade this to exact set parity.
- The report's artifact-to-source identity is correctly marked **NOT VERIFIED**. The artifacts date from 2026-12-05, while the repository source is a later sanitized import; no real-data replay was authorized or performed.
- Whether upstream data preserves all 5-minute slots, how trading-period exclusions are applied, and whether grid holes alter row-based ATR semantics remain UNKNOWN / NOT VERIFIED.
- Live-stream parity is NOT VERIFIED because the repository inventory found no live-stream implementation.
- Claude's arithmetic and synthetic checks are reported as performed, but this independent review did not rerun them. No tests or real-data scripts were run in this review.

## Next bounded step

Proceed with a separate, minimal implementation task for a pure True Range + ATR14 helper and synthetic bit-for-bit parity tests. Keep all three existing EXP-0001 scripts unchanged and do not route any caller through the helper in this task. Preserve the existing first-13-row deflation exactly. This is a local code-reuse correction, **not** approval of a Feature Engine, shared feature architecture, or migration of protocol code.

The implementation must be tested against a verbatim reference expression using `numpy.array_equal` on deterministic synthetic fixtures, including lengths 1, below 14, exactly 14, flat/zero-range rows and a seeded series of at least 10,000 rows. The task must report the exact test command and results. Any later rewiring of the frozen EXP-0001 scripts requires a separate explicit Owner decision.

## Changed paths and safety

- Review path: `reviews/V3-FEATURE-001-INDEPENDENT-REVIEW.md`.
- No source code, tests, protocol, data, result, registry, manifest, configuration, Lab, runtime, host, systemd, database or Production state was changed or accessed by this review.
- No V2 readers, workers or downstream runtime were inspected or migrated.
- No architecture or policy decision was made.
