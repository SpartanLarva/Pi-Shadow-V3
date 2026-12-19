# V3-TERRITORY-003 — Independent Review

**Review date:** 2026-12-19  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Reviewed branch:** `development/v3-build`  
**Reviewed commit:** `427f85a6e7d22737089116243893497a2debc830`  
**Base stated by the task/report:** `2e376fdc9646da5179accd99bcb320c49420f2f1`  
**Disposition:** **PASS WITH LIMITATIONS** — evidence inventory and reported set calculations are accepted as a useful repository-level inventory; the M1 recommendation is not accepted as an established global observation territory, and the enforcement design is not ready to implement without resolving the limitations below.

## 1. Scope and independent verification

This review covers the V3-TERRITORY-003 task, its Channel B report and both appendices, the cited repository membership sources, the loader and the named direct-reader examples. It does not access Lab, raw market data, holdout data, external/private trees, services, databases or Production. No code or tests were run or changed.

GitHub verification:

- `development/v3-build` is exactly at `427f85a6e7d22737089116243893497a2debc830`; it is one commit ahead of the task's stated pre-report head `2e376fdc9646da5179accd99bcb320c49420f2f1`, zero behind.
- The report commit adds exactly three files: the main report, Appendix A and Appendix B. No code, tests, configuration, manifest or state file changed in that commit.
- `main` remains at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`; the reviewed development commit is 23 commits ahead and zero behind `main`. No `main` update is part of this review.

## 2. Evidence and calculations independently checked

The report's source counts and principal set comparisons were checked directly against the committed GitHub files. Results:

| Source | Rows / entries | Distinct symbols | Review note |
|---|---:|---:|---|
| S1 A1.0 frozen list | 373 | 373 | No duplicate or blank entries; `BASE_USDT` |
| S2 EXEC-2 D2 list | 32 | 32 | No duplicate or blank entries; no trailing newline |
| S3 universe-by-symbol | 910 | 910 | No duplicate symbol rows |
| S4a current-manifest coverage projection | 383 | 383 | No duplicate symbol rows |
| S4b 2026-10-13 coverage projection | 377 | 377 | No duplicate symbol rows |
| S5 classification | 910 | 910 | No duplicate symbol rows |
| S5f `family_v1=True` | 910 source rows | 655 | 655 distinct members |
| S6 symbol-month contract | 8,364 | 910 | Repeated symbols are expected across months; 7,031 `family_v1=True` rows represent 655 symbols |
| S7 EXP-0001 gate | 85,390 | 672 | Repeated symbols are expected across days |
| S8 funding inventory | 7,205 | 655 | Repeated symbols are expected across months |

The following reported comparisons reproduce from the committed sources:

- S1 \\ S5f = `PAXGUSDT`, `USDCUSDT` (2).
- S2 \\ S5f = `PAXGUSDT`, `USDCUSDT`, `XAUTUSDT` (3).
- S4a \\ S5f = `MDTUSDT`, `PAXGUSDT`, `USDCUSDT`, `XAUTUSDT` (4).
- S5f \\ S1 = 284; S2 \\ S1 = 2.
- S3 and S5 have identical 910-symbol sets.
- The S6 family projection, S8 and S5f have identical 655-symbol sets.
- S7 ∩ S5f = 565; S7 \\ S5f = 107; S5f \\ S7 = 90.
- The union of the listed sources is 910.

Appendix A contains 96 unique Python paths. Its category counts total 96: 26 loader/guard callers, 26 direct market-data readers, 7 network/metadata paths, 16 derived-result readers and 21 files with no market-data read. The per-file table and blob SHAs are useful evidence.

## 3. Findings and limitations

### MAJOR-01 — `family_v1` is a hypothesis family, not yet proven to be the global observation territory

The report's strongest candidate, M1 / S5f (655 symbols), is explicitly defined in `data_contract/build_classification.py` as the **crypto family used for the main V3 hypotheses (multiple-testing family)**. That is not semantically equivalent to the global observation territory in DL-018.

The same classification source contains 910 symbols, including 255 classified outside `family_v1` (TradFi, premarket, index and three name-excluded crypto instruments). Those symbols may be outside the main hypothesis-testing family while still being within the set of instruments V3 observes or may legitimately inspect for other purposes. Eleven protocols referring to `family_v1` demonstrates a common statistical/protocol subset; it does not, by itself, prove that the global data-access boundary must equal that subset.

Therefore M1 is a candidate only if the Owner intends the global observation territory itself to be restricted to the main crypto multiple-testing family. That premise is not established by the current evidence. D1 remains unresolved. Do not populate the manifest with 655 members on the strength of the present recommendation alone.

A further lineage limitation: `build_classification.py` reads an exchangeInfo snapshot from the data volume and records its filename in the CSV, but the snapshot itself is not present in the repository and its content hash is not recorded there. The committed classification CSV is usable as a persisted V3 evidence artefact; its full derivation is not independently reproducible from the permitted repository evidence.

### MAJOR-02 — the proposed historical bypass allowlist does not itself enforce DL-018

The report identifies 26 direct market-data bypass files and 7 network/metadata paths. It proposes freezing already-executed scripts by blob SHA and rejecting new or changed bypasses. That is useful for lineage and regression detection, but it does not prevent an already-allowlisted script from being run and reading symbols outside the global territory.

Before implementation, each bypass needs an explicit operational classification: (a) retired/non-runtime historical evidence reader, or (b) an active observation-aware reader that must be routed through or checked against the sole authority. An allowlist alone cannot be treated as proof of the invariant. This is especially important for `exp0001_common.py`, feature-store readers, direct quote/funding readers and collectors that discover symbols.

### MAJOR-03 — M1's stated 371/29 consequences must not be implemented as silent intersections

The report proposes that invalid protocol scopes raise rather than being silently intersected. Under that correct rule, S1 (373) does not automatically become a valid 371-member protocol subset when M1 is selected; it is an invalid existing subset until a separately versioned/approved subset or a historical-only classification is defined. Similarly, S2 (32) is a historical derived result; a future territory-constrained EXEC-2 run would need to produce a new result artefact rather than rewrite the existing 32-symbol evidence.

Preserve the historical files and results. The numbers 371 and 29 are set-intersection consequences, not permission to mutate the frozen S1 or historical S2 artefact.

### MAJOR-04 — D5 is already constrained by DL-018 and should not be left as an open Owner choice

DL-018 says no protocol-specific file, caller, directory listing or reader may add symbols outside the global manifest. This necessarily applies to symbol-bearing quote, funding and premium reads as well as candle reads. Accordingly, `load_quotes(symbols=None)` cannot continue to mean all symbols found in files; once the authority exists, it must mean all symbols within the global territory. The same territory boundary applies to funding and premium symbol reads. D5's proposed yes/yes semantics follow from the already-approved decision; they should be treated as design requirements, not a fresh membership-policy decision.

### MINOR-01 — Appendix A's categories need a small clarification

`data_contract/loader.py` is classified as a derived-result reader, but the file is the market-data loader implementation and reads Vision, funding, premium and quote data. It should be identified separately as the loader implementation/infrastructure, not as a derived-result reader. Also, `funding_contract.py` and `prem_contract.py` call month/holdout guards; those calls do not provide symbol-territory enforcement. The report explains this limitation in prose, but the category label `GUARDED-LOADER` can be misread as territory-safe. Prefer a label such as `LOADER/GUARD API CALLER — MONTH/HOLDOUT ONLY`.

### MINOR-02 — reproducibility is partial rather than complete in the supplied command

The command in section 8 recomputes S1, S2, S5, S5f and S4a. It does not reproduce every comparison stated in section 2 (notably S3=S5, S6f=S8=S5f and the S7 intersections), and the AST scan is described but its actual script/complete query is not included. The persisted files and exact results were independently checked for this review, so this is not evidence that the numbers are wrong; it is a limitation on reproducing the entire report from its stated command alone. A follow-up should preserve the same method and show all source projections, duplicate/blank/format checks and set comparisons.

## 4. Decision boundary

- **D1 — global membership semantics:** Owner decision required. Decide whether the global territory is intentionally the 655-symbol `family_v1` hypothesis family, the broader 910-symbol S5 classified universe, or another explicitly justified set. Do not treat the statistical family as the global boundary by default.
- **D2 — completed results:** preserve existing result artefacts unchanged and retain their actual historical input scope. If the eventual territory differs, record the mismatch in new provenance/state documentation; do not rewrite or retroactively reinterpret the old results.
- **D3 — exclusions:** resolve together with D1. PAXG, USDC, XAUT and MDT are not independent decisions from the chosen membership rule.
- **D4 — canonical symbol format:** `BASEUSDT` is supported as the natural canonical format by the loader and classification data. Legacy `BASE_USDT` sources need one explicit, tested boundary conversion; no ad-hoc conversion at individual readers.
- **D5 — quotes/funding/premium:** constrained by DL-018 as described in MAJOR-04; not an open Owner decision.
- **D6 — feature-store readers:** Owner decision required on whether the V2-era feature-store data path is part of active V3 observation, or whether these scripts are retired historical readers. No access to the data volume was made and its contents/ownership remain NOT VERIFIED.
- **D7 — manifest and API details:** the manifest belongs under the existing `data_contract` authority boundary; the exact file path/schema/pin placement can be specified in the next implementation design. The required public authority name is `get_observation_territory()`, consistent with the project invariant; it is not an independent choice to rename that authority.

## 5. Disposition and next step

**PASS WITH LIMITATIONS** for the evidence inventory and repository-level set calculations. The report correctly makes no manifest or code change, and its main findings about the current loader and direct-reader bypasses are important.

**Not accepted as a final membership decision or implementation-ready enforcement design.** Before manifest creation or code changes, the Owner must resolve D1 and D6. The follow-up design must also close MAJOR-02/03 and treat D5 as already governed by DL-018. Preserve all existing historical scripts and result artefacts unless a separately authorized task defines a versioned successor.

This review makes no code, test, configuration or manifest changes and grants no Production authorization. DL-017's existing non-production authorization remains bounded by its stated scope.
