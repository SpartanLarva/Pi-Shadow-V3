# V3-TERRITORY-004 — Independent Review

**Review date:** 2026-12-20  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Reviewed branch:** `development/v3-build`  
**Reviewed commit:** `4576235609fa56fd49ba5aa7d115726c7d889952`  
**Base before report:** `194bf3db3f69775b239280c0796c18dde8c3a243`  
**Disposition:** **PASS WITH LIMITATIONS** — the report's 910/655/255 evidence and complete appendix are accepted. I recommend the 910-symbol set as the initial global-territory membership, provided the manifest freezes the exact historical population rule and does not treat classification or primitive availability as membership. The missing exchangeInfo snapshot is a classification-lineage limitation, not a blocker for membership-only territory.

## 1. Scope and independent verification

This review covers the V3-TERRITORY-004 task, Channel B report and 255-row appendix, the classification builder, S3/S5/S6 source files, the inventory and contract builders, and the cited protocol specifications. Only published repository files on `development/v3-build` were used. No Lab, raw/holdout data, feature-store volume, service, database, Production, V2 source or external web source was accessed. No code or tests were run or changed.

GitHub verification:

- The branch is at `4576235609fa56fd49ba5aa7d115726c7d889952`; the report commit is one commit after `194bf3db3f69775b239280c0796c18dde8c3a243`, zero behind.
- The report commit adds exactly two files: `V3-TERRITORY-004-REPORT.md` and `V3-TERRITORY-004-REPORT-appendix-non-family-255.md`. No code, tests, configuration, manifest or state file changed in that commit.
- `main` remains at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`; no `main` publication occurred.

## 2. Independent recomputation

I independently parsed the committed CSV sources and recomputed the relevant projections and appendix coverage.

| Check | Independently verified result |
|---|---:|
| S5 classification rows / unique symbols | 910 / 910 |
| S3 universe rows / unique symbols | 910 / 910 |
| S3 and S5 symbol sets | Identical |
| S5 `family_v1=True` | 655 |
| S5 `family_v1=False` | 255 |
| S6 symbol-month contract rows / unique symbols | 8,364 / 910 |
| Duplicate S5 symbols | 0 |
| Blank, whitespace-padded or non-USDT S5 symbols | 0 |
| Builder-rule re-derivation mismatches (class and family flag) | 0 |
| Appendix rows / unique symbols | 255 / 255 |
| Appendix omissions / extras against the 255 source rows | 0 / 0 |

The 255-member category totals reproduce:

| Category | Count |
|---|---:|
| TradFi | 244 |
| Premarket | 5 |
| Index | 3 |
| Crypto instruments excluded by name (PAXG, XAUT, USDC) | 3 |
| **Total** | **255** |

The 244 TradFi rows decompose to 208 EQUITY, 17 HK_EQUITY, 8 COMMODITY, 8 KR_EQUITY, 2 CN_EQUITY and 1 FX. Premarket comprises four `TRADIFI_PERPETUAL` and one `PERPETUAL`; index comprises three `PERPETUAL`. The 3 crypto exclusions are PAXGUSDT, XAUTUSDT and USDCUSDT.

I also recomputed the 255-member Vision-month histogram from S6: 1 month=14, 2=22, 3=33, 4=30, 5=39, 6=51, 7=28, 8=12, 9=8, 10=7, 11=11. Thus only 11 of the 255 have all 11 months. Across all 910 members, 625 have all 11 months. The report's figures are correct.

The 107 non-family symbols in the EXP-0001 gate and zero in the funding inventory are consistent with the cited persisted artefacts. This supports the report's warning that territory membership is not a guarantee of data availability for every primitive.

## 3. Findings and limitations

### MAJOR-01 — Freeze the exact population semantics; do not describe 910 as all possible V3 instruments

The evidence establishes what the 910 set is: the symbols with at least one Vision USD-M monthly 5m archive in the 2026-01 through 2026-11 window, quoted in USDT, in the archive listing used for the 2026-12-05 inventory. The classification is stamped 2026-12-06. This is a historical, archive-backed population.

It is **not** evidence that the set contains every instrument V3 could ever observe. By construction it excludes symbols without a 5m archive in that window, non-USDT quote populations and dated contracts. The report correctly calls this limitation out. The manifest and its documentation must preserve the exact scope and date; they must not call the set an unrestricted exchange-wide universe.

This does not invalidate the Owner-selected 910 candidate. It defines what is being accepted: the initial global territory is the frozen archive-backed V3 population, not an assertion about all conceivable future data sources or instruments.

### MAJOR-02 — The missing exchangeInfo snapshot affects classification lineage, not the 910 membership set

The report correctly distinguishes S5 membership from classification attributes:

- `vision_inventory.py` discovers symbols with monthly Vision 5m archives.
- `build_symbol_month_contract.py` builds S6 from the archive files and their published `.CHECKSUM` sidecars.
- `universe_checks_20261206.py` derives the S3 symbol rows from S6's symbol population and joins exchangeInfo attributes for symbols that are present in that snapshot.
- `build_classification.py` reads S3 and writes the classification labels. Its `exchangeinfo_snapshot` field is a latest-file name stamp, not proof that this exact snapshot was the input used to produce S3.

The 2026-12-06 snapshot content and hash are not in the repository and must remain **NOT VERIFIED**. S3 and S5 agree because S5 is built from S3; they are not independent confirmations of exchangeInfo.

The membership set itself is independent of the missing snapshot: it comes from the archive-backed S6 population. Therefore the missing snapshot does not block a **membership-only** 910 manifest. Do not copy class/status values into the manifest as authoritative membership fields.

### MAJOR-03 — Published archive checksums are not independently verified by the committed builder

`build_symbol_month_contract.py` reads the text of each archive's `.CHECKSUM` sidecar into `sha256_published`; it does not calculate SHA-256 over the ZIP bytes and compare the result. The builder does read the ZIPs to construct candle-level contract measurements, but the committed S6 rows alone do not prove that the ZIP bytes match the published checksum.

This is not a reason to discard the historical symbol population, but the manifest's provenance note must say **published checksum recorded; archive-byte hash not independently reverified from the repository**. Do not describe the S6 hashes as independently verified file-integrity checks. Reverification would require the original archive bytes and is outside this review's permitted scope.

### MINOR-01 — Classification defaults are not a complete exchange vocabulary validator

The builder maps every `TRADIFI_PERPETUAL` other than `underlying_type=PREMARKET` to `tradfi`. The current ambiguous CN_EQUITY (2) and FX (1) rows are correctly identified, but the branch also acts as a default for any future or unknown underlying type. This is a classification robustness issue, not a membership defect, provided classification remains metadata and never gates the global territory.

### MINOR-02 — The missing snapshot's significance should remain bounded

The report identifies two protocol scripts that open the exact snapshot by filename without a recorded content hash. That is a genuine lineage weakness for their onboard/delivery-date calculations. It does not change the membership-only recommendation, but it must not be silently treated as resolved by the 910 manifest. The separate V2-era feature-store reader status remains an Owner-reserved question and is not answered by this review.

## 4. Membership recommendation and required manifest semantics

**Accept all 910 symbols as the initial global V3 observation territory**, under the already Owner-approved 910-global / 655-family direction in DL-019, with these exact semantics:

1. Membership is the 910-symbol S5 set derived from the Vision 5m USDT USD-M archive population for 2026-01…2026-11, as inventoried for 2026-12-05 and classified on 2026-12-06. The manifest is a dated, frozen snapshot.
2. The manifest contains membership only. Do not use `underlying_class`, `underlying_type`, `contract_type`, `status_today` or `family_v1` to decide global membership.
3. `family_v1` remains the 655-symbol statistical/multiple-testing family and protocol subset; verify `family_v1 ⊆ global_observation_territory`. The 3 name-excluded crypto instruments remain in the global territory but outside that family.
4. Keep all 910 by the same archive-presence rule, including the 4 manually classified delisted symbols and the 137 symbols marked SETTLING in the 2026-12-06 snapshot. Do not silently drop them based on current status or family classification.
5. New listings, later status changes, newly available months or other quote populations do not change this frozen membership automatically. Any successor membership snapshot must be explicit, versioned and preserve the prior set and lineage.
6. State plainly that territory membership does not guarantee availability of candles, quotes, funding, premium or any other primitive. Each primitive retains its own data-sufficiency checks.
7. Record S5 and S6 blob SHAs as source references. Record the missing 2026-12-06 exchangeInfo snapshot content/hash as **NOT VERIFIED**. Record that S6 stores published checksum sidecar values, not independently recomputed archive-byte hashes.
8. Keep the existing DL-018 invariant: every loaded symbol must be a member of the global territory; protocol scopes may only narrow it. `symbols=None` must resolve to the territory, not all symbols found on disk.

The missing snapshot and the CN_EQUITY/FX classification ambiguity do not block membership-only acceptance because classification is not the membership rule. The separate Owner decision on whether V2-era feature-store readers are active or retired remains open; it must be resolved before classifying or migrating those readers as active observation paths.

## 5. Disposition and next step

**PASS WITH LIMITATIONS.** The 910/655/255 results and the 255-row appendix are accepted. The 910-symbol set is recommended as the initial global territory, but only with the historical population definition and provenance limitations above. The evidence does not justify describing it as every instrument V3 could ever observe.

The next task may define and implement the minimal membership-only manifest within the existing `data_contract` authority boundary, with no new registry or parallel source of truth. It must preserve the evidence lineage above and use the existing sole authority `get_observation_territory()`. Enforcement across active direct readers remains subject to the separate Owner decision on V2-era feature-store readers.

No code, tests, configuration, manifest, Lab or Production changes were made in this review. Tests: **NOT RUN — independent evidence review only**. DL-017's existing non-production authorization remains bounded; no Production authorization is granted.
