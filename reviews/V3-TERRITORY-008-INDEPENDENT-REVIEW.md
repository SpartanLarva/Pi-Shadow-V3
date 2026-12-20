# V3-TERRITORY-008 — Independent review

**Disposition: PASS WITH LIMITATIONS**  
**Reviewed source commit:** `ffff106a6cfc54f58ed80326501f930904b0a08b`  
**Completion report commit:** `ce350ea860f552bf798e6e286de8b51f91e1a38f`  
**Working ref:** `development/v3-build`  
**Scope:** two EXEC-1 quote readers, loader call wiring, synthetic tests and preservation of historical results. No real raw data, Lab, Production or runtime access.

## 1. Recovery and publication verification

Repository: `SpartanLarva/Pi-Shadow-V3`; working ref: `development/v3-build`.

The source commit is a direct child of the stated starting commit `0f95861101e1730125b939d0b009a7bc0bd3dbe7`. GitHub compare reports exactly three changed paths:
- modified `protocols/exec1.py`;
- modified `protocols/exec1_report.py`;
- added `protocols/test_exec1_quotes.py`.

The separate report commit adds only `handoffs/claude_to_chatgpt/V3-TERRITORY-008-REPORT.md`. The current `development/v3-build` ref compares identical to the report commit (0 ahead, 0 behind). The reviewed source/report sequence is therefore published on the intended development branch. The report states that `main` was not changed; this review did not independently query the live `main` ref.

## 2. Findings — accepted implementation

1. **Both raw quote bypasses are removed from the named scripts.** The source diff replaces the quote-directory glob and per-file parquet reads in both EXEC-1 scripts with `loader.load_quotes`. Neither script retains a raw quote path, glob import or direct quote-file read.
2. **The requested day interval and columns are preserved.** Both scripts request the 24 days from 2026-11-11 through 2026-12-04. `exec1.py` requests `timestamp, symbol, spr_bps_med, bid_usd_med, ask_usd_med, mid_last`; `exec1_report.py` requests `symbol, spr_bps_med, bid_usd_med, ask_usd_med`.
3. **The sole territory authority is used correctly.** Neither call supplies `symbols`; the existing loader contract interprets `symbols=None` as the complete observation territory, filters outside-territory quote rows, preserves stored legacy symbol spelling and records the dropped-row count. No local symbol list or second authority is introduced.
4. **Holdout protection remains centralized.** The requested interval ends before `QUOTES_HOLDOUT_FROM='2026-12-05'`; the existing assertion remains. The loader independently rejects any requested quote day on or after the holdout boundary and logs denials.
5. **The report's derived-result input is preserved.** `exec1_report.py` still reads `protocols/results/EXEC1_placements_20261208.parquet` before the quote-loader call. It is not a raw quote read and was correctly exempted from the direct-reader removal criterion.
6. **No historical result or central authority files are in the source diff.** The exact three-path compare excludes `protocols/results/`, `data_contract/loader.py`, the manifest and the territory authority.
7. **The synthetic test design exercises the actual script wiring.** The new tests use `runpy` on both script files, intercept the actual `loader.load_quotes` call, invoke the real loader against temporary parquet fixtures, and stop before downstream analysis/result writing. The suite also checks static call shape, selected columns, day interval, synthetic parity, legacy symbol spelling, outside-territory filtering/logging, holdout/purpose denials, and historical result-tree hash preservation. This is materially stronger than testing a copied helper.
8. **DL-020 exclusions remain intact.** No V2 downstream/runtime component is proposed for migration. The report correctly leaves the remaining audits, V2-labelled archive report, territory-basis builder and acquisition/discovery scripts unmodified and does not claim complete global enforcement.

## 3. Limitations and minor corrections

### L1 — Purpose wording is explicit but slightly contradictory

The `exec1.py` purpose identifies “post-fill mid-price markout measurement”, which correctly discloses that the read includes price direction. However, it then appends “descriptive, no signal”. The central loader's docstring says a purpose that reads quote mid-price direction must not be “descriptive”. The purpose is not merely generic descriptive work, so the objective is substantially met, but the wording is needlessly ambiguous. In a later bounded cleanup, remove the word “descriptive” and retain the explicit markout/price-direction description and “no signal” qualification. Do not change the loader to accommodate the wording.

### L2 — Empty quote input still fails, with a different exception

The central loader returns `None` if no quote files are found in the requested days. Both scripts immediately index the returned value, producing a `TypeError`. The former direct-reader path failed on an empty file set with `ValueError` from `pd.concat([])`. Both paths fail closed rather than silently proceeding, but the exception type/message changes and is less diagnostic. This edge case is not covered by the new tests. It is not a territory bypass and does not invalidate the bounded reader migration; consider an explicit script-level no-data error only if this failure mode is in scope for a later task. Do not modify the central loader as part of this review.

### L3 — No real-data or end-to-end equivalence evidence

The 74 passing tests and the mutation result (12 failures, 5 passes against the old readers) are reported by Claude. I inspected the test source and commit diff but did not independently execute pytest. The tests stop immediately after each quote read, so they verify loader wiring and synthetic returned frames, not the downstream EXEC-1 calculations or regenerated output. No real quote data was accessed. Whether real files contain non-member symbols, and how excluding them changes the historical EXEC-1 population/results, remains **NOT VERIFIED**. The report correctly preserves the published result artefacts rather than regenerating them without real-data authorization.

### L4 — Console output metadata changes

The scripts now print `days 24` instead of the previous count of discovered files. This is a truthful measure of the requested interval, but it is not the same metric. The change is limited to console reporting and does not alter analysis inputs. Accepted as a documented deviation.

## 4. Territory and production status

The two EXEC-1 raw quote reads now pass through the existing central territory and holdout boundary. This closes the two repository-evidenced EXEC-1 quote bypasses only. It does **not** establish complete global-territory enforcement. The remaining audit and acquisition/discovery categories require a separate policy clarification; no assumption is made that observation-territory membership necessarily constrains what collectors may acquire or what diagnostic audits may inspect.

No raw/holdout data, Lab, Production, external volumes, services or databases were accessed. No production action was taken or authorized.

## 5. Disposition and next action

**PASS WITH LIMITATIONS.** The V3-TERRITORY-008 implementation meets its bounded acceptance criteria. The deviations and unverified claims above remain explicit; they do not justify widening this task or changing the loader/authority.

Close V3-TERRITORY-008. The next step is an Owner policy clarification on the scope of DL-018 for (a) collector acquisition/discovery and (b) one-off audit scripts that inspect raw data but do not feed protocol observations. Until that boundary is decided, do not issue another enforcement implementation task for those categories. The minor purpose-wording cleanup and empty-input diagnostic may be considered later, without reopening the accepted territory/loader design.
