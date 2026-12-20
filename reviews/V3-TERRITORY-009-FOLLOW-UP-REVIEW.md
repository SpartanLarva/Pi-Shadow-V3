# V3-TERRITORY-009 — Independent follow-up review after V3-TERRITORY-010

**Review status: PASS WITH LIMITATIONS — V3-TERRITORY-009 accepted; V3-TERRITORY-010 accepted**
**Review date:** 2026-12-20
**Working ref:** `development/v3-build`
**Reviewed correction commit:** `465f821753d68a2685b4b631b473d13ccfdbbf3f`
**Prior review:** [V3-TERRITORY-009-INDEPENDENT-REVIEW.md](V3-TERRITORY-009-INDEPENDENT-REVIEW.md)
**Scope:** Independent verification of the append-only correction to the `vision_inventory.py` producer/consumer account and final disposition of the evidence-only inventory.

## 1. Publication and preservation checks

GitHub compare from the prior development checkpoint `9ef7e2da4693f0acc89dfebaa4a4414170d0256e` to correction commit `465f821753d68a2685b4b631b473d13ccfdbbf3f` reports one commit ahead, zero behind, and exactly one changed path: added `handoffs/claude_to_chatgpt/V3-TERRITORY-010-REPORT.md` (76 additions, zero deletions). The existing V3-TERRITORY-009 report is unchanged.

The live `main` ref resolves to `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`, the common ancestor in the comparison. The correction commit is on `development/v3-build`; this task did not publish or modify `main`.

The development ref was re-compared after the correction and was identical to the supplied commit at review start. No concurrent branch movement was observed during review.

## 2. Producer/consumer correction — accepted

The current repository source confirms:

- `collectors/vision_inventory.py` writes to `/tmp/vision/inventory.json` (blob `9079fe9b209453f3ef685f539204528ad5fde520`).
- `collectors/vision_5m_download.py` opens `<DATA_ROOT>/vision_5m/inventory_20261205.json` (blob `e749a8c94856ab5a18a5fa034fc4af082d49c738`).
- `collectors/vision_1d_download.py` opens the same `<DATA_ROOT>/vision_5m/inventory_20261205.json` (blob `ca98bd95479f52f116265c2b9a13ce2a6aa89896`).
- The two downloader docstrings say “from vision_inventory.py”, but the actual paths and filenames do not match.

The follow-up report documents repository-wide tracked-file searches for the relevant filenames, producer path, transfer operations and tracked inventory JSON files. Its conclusion is appropriately bounded: no in-repository copy/move/rename/link step is present; a manual or external transfer is NOT VERIFIED, not asserted as fact.

The corrected population claim is also accepted. By code, each downloader's jobs are derived from the contents of the separate `inventory_20261205.json` input. That file is not committed in the repository. The 910-symbol S6 set derived by globbing downloaded 5m archives evidences the files present on the data volume when the contract was built; it does not prove the contents or provenance of the unseen inventory file. The report correctly distinguishes these facts.

No defect in the correction was found. The original report remains preserved; the append-only correction is the right disposition.

## 3. S5/S6 producers and DL-021 operational classification

The existing repository evidence remains:

- `audits/universe_checks_20261206.py` produces the universe input consumed by `data_contract/build_classification.py`, which creates S5 classification/`family_v1` and contributes to S6.
- `audits/vision_vs_raw_compare.py` and `audits/vision_rest_arbiter.py` produce verification inputs consumed by `data_contract/build_symbol_month_contract.py` for S6 fields.
- Protocol code reads S6-derived metadata. For example, `protocols/abs_h2_placebo_count.py` reads `family_v1` to construct its protocol symbol set.

Therefore these three audit-named scripts are not diagnostic-only in the actual repository data flow. They are upstream evidence/data-contract producers whose outputs influence territory classification or protocol symbol/contract selection. The remaining one-off audit outputs retain only the repository-bounded “no in-repository consumer found” status reported by Claude; external/manual consumers remain NOT VERIFIED.

This review makes no change to DL-021 and records no new Owner decision. Operationally, the three S5/S6 producers do not qualify for the broad exception reserved for one-off diagnostics that remain diagnostic and do not feed protocol observations. Their existing outputs and lineage are preserved. Any future rebuild that changes the accepted territory basis or contract metadata must be treated as a versioned successor under DL-019 and reviewed before use; this review authorizes no rebuild, source change or migration.

## 4. Remaining limitations

1. No V2-derived collector source is proven in this repository. The named historical V2 collector implementations are not present for review. Provenance, request discipline and migration suitability remain NOT VERIFIED; no migration candidate is accepted.
2. The contents of `inventory_20261205.json` and any manual/external transfer into the downloader input location remain NOT VERIFIED.
3. “No consumer” conclusions for diagnostic outputs are limited to tracked repository evidence; external/manual consumers are NOT VERIFIED.
4. Request-discipline findings are static code inspection only. No live endpoint, rate-limit response or exchange behaviour was tested.
5. No tests were required or run for these evidence/documentation-only tasks.

## 5. Final disposition

- **V3-TERRITORY-010:** ACCEPTED. Its exact-path correction and no-transfer conclusion satisfy the task acceptance criteria.
- **V3-TERRITORY-009:** PASS WITH LIMITATIONS. The material producer/consumer contradiction is corrected append-only; the remaining uncertainty is explicit and does not invalidate the other evidence inventory findings.
- **No code, tests, configuration, manifest, loader, result, historical evidence, Lab or Production state was changed or accessed.**
- **No decision-log amendment is made.** DL-018, DL-019, DL-020 and DL-021 remain unchanged.
