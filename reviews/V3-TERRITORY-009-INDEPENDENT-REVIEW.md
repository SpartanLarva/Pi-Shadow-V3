# V3-TERRITORY-009 — Independent review

**Review status: CORRECTION REQUIRED — task remains OPEN**  
**Reviewed report commit:** `3ab8295f05729bdfdbdc333095e51589809a5b64`  
**Working ref:** `development/v3-build`  
**Starting commit:** `434651d390010c13d40d20ff1edf3b552a4b0bce`  
**Scope:** evidence-only review of the collector/archive-discovery and diagnostic-audit inventory. No runtime, Lab, Production, exchange endpoint or raw market data was accessed.

## 1. Repository and publication verification

GitHub compare from the stated starting commit to `development/v3-build` reports exactly one commit ahead, zero behind, and exactly one changed path: the added `handoffs/claude_to_chatgpt/V3-TERRITORY-009-REPORT.md` (112 additions, no deletions). This verifies that the report is the only change on the development branch since the recorded start. The comparison does not independently query the live `main` ref; the report's statement that `main` was not changed is therefore not independently verified here.

## 2. Findings supported by repository evidence

1. **No V2 collector source is proven in the repository.** The report appropriately separates baseline documents that name V2 units from actual source code. The listed V2 collector implementations are not present in the inspected repository paths. A single import commit per inspected file establishes that repository history contains no earlier tracked origin; it does not prove the files never had an external or pre-import V2 origin. The correct status is NOT VERIFIED, not “V2-derived”. No migration candidate can be accepted from this evidence.
2. **The three S5/S6-feeding audits are correctly not labelled diagnostic-only.** `universe_checks_20261206.py` produces the input consumed by `build_classification.py`, which creates S5 classification/`family_v1` and joins it into S6. `vision_vs_raw_compare.py` and `vision_rest_arbiter.py` produce the verification inputs read by `build_symbol_month_contract.py` for S6. S6 is then read by protocol code; for example `protocols/abs_h2_placebo_count.py` reads `family_v1` from S6 to select its symbol set. These are territory-basis/data-contract producers, not merely isolated diagnostic outputs.
3. **The other listed one-off audit outputs have no in-repository Python consumer in the inspected search.** The report correctly limits this conclusion to repository evidence; external/manual consumers remain NOT VERIFIED.
4. **The acquisition/observation boundary is correctly identified.** The 5m, funding and premium acquisition paths write to directories later read through the central loader. The loader's territory check, not the act of downloading, is the admission boundary for protocol observations. This does not establish that every collector is safe or that all observation paths are covered.
5. **The code-level request-discipline findings are useful and appropriately bounded.** The report does not claim that a measured request count alone proves an exchange-ban risk. No live request was made during this review and no rate-limit behavior was tested against an endpoint.

## 3. Material report inconsistency — correction required

The report gives mutually inconsistent accounts of the `vision_inventory.py` output path:

- The source writes to the hard-coded `/tmp/vision/inventory.json`.
- `vision_5m_download.py` reads `OUT + "/inventory_20261205.json"`.
- `vision_1d_download.py` reads `<DATA_ROOT>/vision_5m/inventory_20261205.json`.
- No in-repository script in the inspected paths moves or renames `/tmp/vision/inventory.json` to either downloader input path.

The report's section 2.1 and path table describe the inventory output as consumed by both downloaders, while its defect section says the paths do not match and no move exists. These statements cannot both describe a verified in-repository data flow. The report must be corrected by an append-only Channel B follow-up (do not overwrite the original report): state that no direct in-repository producer→consumer path is demonstrated for the generated `/tmp/vision/inventory.json`; distinguish the separate downloader input file(s); and mark any manual/external transfer as NOT VERIFIED. Reassess the claim that this script defines the actual acquisition population in the current repository workflow.

## 4. DL-021 boundary — classification still requires Owner clarification

The three S5/S6 producer audits are not diagnostic-only. Their outputs influence:
- the selected global territory basis (S5, under DL-019); and
- S6 contract metadata that protocol scripts consume for symbol/family/month selection.

The repository proves this dependency. It does **not** by itself settle whether DL-021's phrase “feeds protocol observations” includes upstream territory-basis and protocol-selection metadata, as distinct from the raw market-data observations themselves. Do not silently classify these producers as eligible for the broad diagnostic exception, and do not impose a new restriction or alter the accepted S5/S6 evidence lineage on the basis of an assumed interpretation. Preserve the existing basis and contract artefacts. This precise boundary should be put to the Owner after the factual report correction, if it remains material to the next task.

## 5. Disposition

The report contains substantial useful evidence and correctly avoids inventing V2 provenance or claiming external consumers are absent. However, the `vision_inventory.py` producer/consumer contradiction affects a core data-flow acceptance criterion. **V3-TERRITORY-009 is not closed yet.** Claude should issue a follow-up report under the existing Channel B naming rule that corrects the path/data-flow account; no source or historical artefact should be changed.

No tests were needed or run for this evidence-only review. The review was performed from repository source and report content only. No live exchange, Lab, Production, raw/holdout data or runtime was accessed.
