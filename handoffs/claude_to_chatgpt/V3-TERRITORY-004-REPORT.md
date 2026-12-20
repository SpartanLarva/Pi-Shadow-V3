# V3-TERRITORY-004 — Completion report

**Task ID:** V3-TERRITORY-004
**Execution status:** COMPLETE (evidence and design only; no code, test, configuration, manifest or runtime change). One piece of provenance is NOT RECOVERABLE from permitted files and is stated as such in section 4.
**Date:** 2026-12-20

## Interpretation notes

1. **Branch head.** `development/v3-build` at the start and when this report was written: `194bf3db3f69775b239280c0796c18dde8c3a243` (the task commit `89f8d43` plus three documentation commits that record DL-019 and the task state).
2. **Evidence surface.** Only files of the published repository were read. No Lab, raw or holdout data, feature-store volume, access log, service, database, Production, V2 source or web source was used. Category meanings come from the repository's own builder and specifications; where the repository is silent I say so.
3. **Already reproduced.** The 910 / 655 / 255 projection and the earlier read paths from V3-TERRITORY-003 were not re-derived beyond the recomputation required here (section 2).
4. **Terms.** "S5" = `data_contract/symbol_classification_20261206.csv` (blob `0769a811999064836c016b6973a770dd09ddc975`); "S3" = `audits/universe_by_symbol_20261206.csv` (blob `7d521bcb0e5a78af234082131014cbf3a350d302`); "S6" = `data_contract/vision_symbol_month_contract_v1_1_20261206.csv`.

## 1. What S5 is, according to the repository

- **Population.** S5 has one row for every symbol in the V3 Vision 5m data contract. `collectors/vision_inventory.py` keeps remote-archive symbols whose names end in `USDT` and that have at least one monthly 5m archive in 2026-01…2026-11; `data_contract/build_symbol_month_contract.py` then writes one row per symbol and month with the archive file name and its published SHA-256. S6 holds 8,364 such rows for exactly 910 symbols; every one of the 910 has 1 to 11 months. The inventory JSON and the archives are on the data volume and not in the repository (NOT VERIFIED), but the per-month file names and published hashes in S6 are the in-repository evidence that each of the 910 symbols had archive files.
- **Not a documented territory.** `build_classification.py` describes itself as "Symbol classification for the V3 data contract (v1.1). Decided BEFORE any Lead-Lag analysis" and defines `family_v1` as "crypto family used for the main V3 hypotheses (multiple-testing family)". No repository document before DL-018/DL-019 states that S5 (or any list) is the V3 observation universe. S5 is therefore **documented as a complete classification inventory of the archive-available USDT-quoted USD-M symbols, not as an observation territory**; its use as one rests on the Owner's DL-019 selection (inference, not documented fact).
- **Time scope.** Archive window 2026-01…2026-11; classification stamped 2026-12-06; population as of the 2026-12-05 archive listing. It is a snapshot; it does not follow later listings.
- **Excluded by construction** (population rule, not by classification): USDC-quoted and dated contracts, and symbols with no 5m monthly archive in the window. No such symbol appears in the repository, so none can be evaluated; whether any would be wanted is UNKNOWN.

## 2. Recomputation of 910 / 655 / 255

Reproducible command (run from a checkout of the head above; reads only committed files):

```
python3 -I - <<'EOF'
import csv, re, collections
rd=lambda p: list(csv.DictReader(open(p,encoding='utf8')))
S5=rd('data_contract/symbol_classification_20261206.csv'); S3={r['symbol']:r for r in rd('audits/universe_by_symbol_20261206.csv')}
EXCL={'PAXGUSDT':'gold-pegged asset','XAUTUSDT':'gold-pegged asset','USDCUSDT':'stablecoin'}   # as in the builder
def derive(r):                                                                                      # builder rules, copied
    ct,ut=r['contract_type'],r['underlying_type']
    if ct=='not_in_today_exchangeInfo': c='crypto'
    elif ct=='TRADIFI_PERPETUAL': c='premarket' if ut=='PREMARKET' else 'tradfi'
    elif ut=='INDEX': c='index'
    elif ut=='PREMARKET': c='premarket'
    else: c='crypto'
    return c, c=='crypto' and r['symbol'] not in EXCL
syms=[r['symbol'] for r in S5]
print('rows',len(S5),'distinct',len(set(syms)),'blank symbol',sum(not s.strip() for s in syms),'not ending USDT',[s for s in syms if not s.endswith('USDT')])
print('family True',sum(r['family_v1']=='True' for r in S5),'False',sum(r['family_v1']=='False' for r in S5),'other',{r['family_v1'] for r in S5}-{'True','False'})
print('rederive mismatches',sum(derive(r)!=(r['underlying_class'],r['family_v1']=='True') for r in S5))
nf=[r for r in S5 if r['family_v1']=='False']
print(collections.Counter((r['underlying_class'],r['underlying_type'],r['contract_type'],r['exclusion_reason'][:24],r['status_today']) for r in nf))
print('S3 field mismatches',sum(any(S3[r['symbol']][a]!=r[b] for a,b in (('contract_type','contract_type'),('status','status_today'),('underlying_type','underlying_type'))) for r in S5))
EOF
```

Results (all exact):

| Check | Result |
|---|---|
| Rows / distinct symbols | 910 / 910; no duplicates; no blank symbol; none that does not end in `USDT`; no leading or trailing space |
| `family_v1` values | `True` 655, `False` 255; no other value |
| Non-family rows | 255, each exactly once (appendix lists all 255) |
| Non-ASCII symbols among the 255 | 0 (the 5 non-ASCII tickers of S5 are all in `family_v1`) |
| Builder rules re-applied to the recorded `contract_type` / `underlying_type` | 0 mismatches in 910 rows (class and `family_v1` both reproduced) |
| S5 vs S3 (`contract_type`, status, `underlying_type`) | 0 mismatches, identical 910-symbol sets |
| Blank fields | 4 blank `underlying_type` and 4 blank `status_today` — the 4 manually classified, delisted symbols (`AERGOUSDT`, `BDXNUSDT`, `BTCSTUSDT`, `SXPUSDT`), all in `family_v1`; none in the 255 |
| `exchangeinfo_snapshot`, `classified_utc` | one value each for all rows: `exchangeInfo_20261206T001030Z.json.gz`, `2026-12-06` |

## 3. The 255 non-family rows by source-defined category

Categories are the builder's `underlying_class` values plus its three name exclusions. The reason strings are the builder's own text. Totals add up to 255.

| Category (builder rule) | Contract type / underlying type | Count | Status today |
|---|---|---:|---|
| `tradfi` — "TradFi/closed-market underlying (flat candles likely outside market hours; not 24/7 crypto)" | `TRADIFI_PERPETUAL` / `EQUITY` | 208 | TRADING |
| | `TRADIFI_PERPETUAL` / `HK_EQUITY` | 17 | TRADING |
| | `TRADIFI_PERPETUAL` / `COMMODITY` | 8 | TRADING |
| | `TRADIFI_PERPETUAL` / `KR_EQUITY` | 8 | TRADING |
| | `TRADIFI_PERPETUAL` / `CN_EQUITY` | 2 | TRADING |
| | `TRADIFI_PERPETUAL` / `FX` | 1 | TRADING |
| **`tradfi` subtotal** | | **244** | |
| `premarket` (rule: underlying `PREMARKET`, which takes precedence over the TradFi rule) | `TRADIFI_PERPETUAL` / `PREMARKET` | 4 (3 TRADING, 1 SETTLING) | |
| | `PERPETUAL` / `PREMARKET` (reason "pre-market contract") | 1 | TRADING |
| **`premarket` subtotal** | | **5** | |
| `index` — "derived index product" | `PERPETUAL` / `INDEX` | 3 (2 TRADING, 1 SETTLING) | |
| name exclusion, `underlying_class=crypto`: gold-pegged asset | `PERPETUAL` / `COIN` (`PAXGUSDT`, `XAUTUSDT`) | 2 | TRADING |
| name exclusion, `underlying_class=crypto`: stablecoin | `PERPETUAL` / `COIN` (`USDCUSDT`) | 1 | TRADING |
| **Total** | | **255** | |

Every row is in the appendix, with its class, underlying type, contract type, status, recorded reason, number of Vision months present (from S3) and trading-end class (from `audits/trading_end_classification_20261206.csv`).

Documented facts about the 255:

- 252 of them are not crypto by the builder's `underlying_class`; 3 are crypto instruments excluded by name. The builder states that the name-based exclusions are made without data-based selection or correlation with BTC.
- Specifications that mention them: EXP-0002-H1 (`family_v1` is "ordinary crypto perpetuals, without TradFi, pre-market, indices; without PAXG, XAUT, USDC by name"), its amendment a1 ("TradFi/gold/stable remain classified for separate registrations"), and FUNDING-CS-1 (the 107 non-family symbols in the gate artefact are "equities, ETFs, metals, PAXG, USDC and others, and are not used"). This supports "kept apart from the main family" and "available for separate registrations"; it says nothing about observation scope.
- 107 of the 255 appear in the EXP-0001 gate-by-symbol-day artefact (this matches the FUNDING-CS-1 figure of 107). 0 of the 255 appear in the funding-archive inventory, which was built for `family_v1` symbols only.
- Archive history is short for most of them: only 11 of the 255 have all 11 months in the archive, against 625 of the 910 overall (months present, 255 rows: 1 → 14, 2 → 22, 3 → 33, 4 → 30, 5 → 39, 6 → 51, 7 → 28, 8 → 12, 9 → 8, 10 → 7, 11 → 11).
- Two of the 255 have `status_today=SETTLING` with a flat zero tail to the end of the data: `ANTHROPICUSDT` (premarket) and `DEFIUSDT` (index). The other 253 trade to the end of the data (trading-end class).

Ambiguous or unsupported members (none are malformed or duplicated):

- **A1.** `CN_EQUITY` (2) and `FX` (1) are classified `tradfi` only by the builder's default branch for `TRADIFI_PERPETUAL`; the repository does not list or define the exchange's `underlyingType` vocabulary, so the meaning of `COMMODITY`, `FX`, `CN_EQUITY`, `HK_EQUITY`, `KR_EQUITY` comes from the exchange field, not from a repository document.
- **A2.** The `premarket` class mixes two contract types (4 `TRADIFI_PERPETUAL`, 1 `PERPETUAL`) and is defined by precedence in code, not by a specification.
- **A3.** The reason text "flat candles likely outside market hours" is an expectation recorded by the builder; this task did not measure it.
- **A4.** Status values (`TRADING`, `SETTLING`) are as of the 2026-12-06 snapshot; they are not membership attributes and change with later snapshots.

## 4. Provenance of the classification input

Traced as far as the repository allows:

1. **S5 ← S3, not directly ← snapshot.** `build_classification.py` reads `audits/universe_by_symbol_20261206.csv` (S3) for `contract_type`, `underlying_type` and `status`; it reads the data-volume snapshot directory only to stamp a file name: `snap=sorted(glob(<DATA_ROOT>/exchange_info/*/*.json.gz))[-1]` is the *latest* snapshot at the time the builder ran, written into every row as `exchangeinfo_snapshot`, and `classified_utc` is the constant `2026-12-06`. The stamp therefore records which snapshot was newest when S5 was built; it is not a verified link to the snapshot S3 was computed from.
2. **S3 ← snapshot, read dynamically.** `audits/universe_checks_20261206.py` selects the snapshot with the same "latest file" expression at its own run time and reads `contractType`, `status`, `underlyingType` from it for each Vision symbol; absent symbols become `not_in_today_exchangeInfo`. S3 is the output of that run.
3. **Consistency.** S3 and S5 agree on all 910 rows (section 2); both are labelled 2026-12-06; the collector starts on 2026-12-05 and runs daily at 00:10 UTC, so a snapshot named `20261206T001030Z` is consistent with being the latest one on 2026-12-06. This is an inference from timestamps and naming.
4. **The snapshot itself.** The collector writes `<DATA_ROOT>/exchange_info/<YYYY-MM>/exchangeInfo_<UTC>.json.gz` plus an `index.jsonl` (which holds the raw SHA-256 and byte counts). No snapshot, no index line and no content hash for the 2026-12-06 file exist in the repository. Searches of all branches' history (`git log --all -S` on the file name), of `history/` (403 baseline files) and of the reports found: the file name in S5's own rows and in two protocol scripts that open that exact file by name (`protocols/volpkg_run.py`, onboard and delivery dates; `protocols/funding_extra_checks.py`, delivery dates), with no content hash recorded next to either use (the repository has no run-info file for either script), and the collector description; the only snapshot hash mentioned anywhere is the 2026-12-19 journal line recorded in V3-FOUNDATION-001, which is a different snapshot. **The content or SHA-256 of the 2026-12-06 snapshot is not recoverable from permitted files; the contents of that snapshot are not inferred here.**
   The two named uses show that the 2026-12-06 file was a deliberately pinned input of later V3 work (documented fact), which makes its loss from the repository more significant for lineage, not for membership.
5. **What the repository does preserve of the snapshot:** the three derived fields per symbol (S3/S5, 906 symbols) and the counts printed in `audits/universe_checks_result_20261206.txt` (contract types 658 / 248 / 4, status 769 / 137 / 4, and the `underlyingType` counts including `CN_EQUITY` 2 and `FX` 1). These agree with S5 and with each other; they are derived records of one source, not independent confirmations.
6. **Not in the repository:** the 2026-12-05 archive inventory JSON, the archives, the data-volume exchange-info directory and `index.jsonl`.

**V2-era feature-store lineage (distinguishing only, no decision).** S5 and S6 do not read the feature store: S5's inputs are S3 and the Vision archive contract, and S3's inputs are the Vision archives and the exchangeInfo snapshot. The feature store appears in the lineage of S1 (`A1_0_universe.txt`, 373 symbols), the 383-symbol "15m-derived manifest" (S4a) and the A1.0 / A1.2 / A2.0 readers; S1 and S4a are both subsets of S5 (V3-TERRITORY-003, Appendix B). Whether those readers are active or retired remains the Owner-reserved question and does not change the 910 membership.

## 5. Observation territory versus the statistical family

- `family_v1` (655) is defined by classification rules and by name exclusions, and is referenced by eleven protocol specifications as their statistical universe. It exists to control the multiple-testing family and stays the protocol subset.
- The 910-symbol S5 is, by construction, every archive-available USDT-quoted USD-M symbol with a recorded class. Membership in S5 depends only on archive presence (S6 rows); the class column is not needed to decide membership.
- Therefore the unrecoverable snapshot content affects only the *class* of a symbol (hence the 655 / 255 split), which protocols use; it does not affect whether a symbol belongs to the 910. A manifest that records membership only, and keeps classification as separate metadata, does not inherit the snapshot gap.
- What the global territory does not guarantee: availability of every primitive. The funding-archive inventory covers `family_v1` symbols only (0 of the 255), so territory membership must not be read as data availability.

## 6. Recommendation

**Recommend: accept all 910 as the initial global observation territory, conditionally** — a membership-only manifest, with the following conditions to be settled by the Owner/ChatGPT (I do not approve membership myself):

1. The manifest records symbol membership only; `family_v1` and the other classes stay in S5 as metadata, never used to gate territory. `family_v1` is declared the protocol subset of the manifest (subset check: 655 ⊆ 910 holds).
2. The manifest records its derivation as: S5 blob `0769a811…`, S6 blob `81df3095…`, and states plainly that the 2026-12-06 exchangeInfo snapshot content/hash is NOT VERIFIED and that class and status values are as stamped.
3. The manifest is a dated snapshot (population as of the 2026-12-05 archive listing, classification 2026-12-06). New listings and later status changes do not enter or leave automatically; a membership change is a versioned change with its own decision.
4. The 4 manually classified delisted symbols, the 3 name-excluded crypto symbols and the 137 `SETTLING` symbols stay members by the same rule (membership = archive presence); this is a consequence of the rule, so it should be explicitly acknowledged rather than inferred.
5. The manifest and its documentation state that membership is not a promise of data for any primitive.

Alternatives, if the Owner does not accept the 910:

- **Evidenced subset: the 658 `underlying_class=crypto` symbols** (655 `family_v1` + `PAXGUSDT`, `XAUTUSDT`, `USDCUSDT`). Exact membership is derivable from S5 by one rule (`underlying_class == crypto`), with the rationale "all crypto instruments, name-excluded ones included"; it drops the 252 TradFi, premarket and index symbols.
- **Keep membership blocked** only if the Owner requires the snapshot content: the exact missing artefact is the `exchangeInfo_20261206T001030Z.json.gz` file (or its `index.jsonl` line with the SHA-256) from the data volume. That requires Lab access, which this task excludes, and a separate task.

**Remaining blocker:** none for the membership-only 910 manifest; the snapshot content gap is recorded, not resolved. Owner decisions still open: acceptance of the 910 (or the 658 alternative), the conditions above, the manifest location/name/pin from V3-TERRITORY-003 (D7), and the separate feature-store question.

## Changes made

None to code, tests, configuration, manifests, state documents or historical files. Added: this report and one appendix.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-TERRITORY-004-REPORT.md
A  handoffs/claude_to_chatgpt/V3-TERRITORY-004-REPORT-appendix-non-family-255.md
```

## Commit SHA

No work commit (no implementation). The two files are committed together on top of `194bf3db3f69775b239280c0796c18dde8c3a243`; a report cannot contain its own commit SHA.

## Tests and their actual results

NOT RUN — evidence/design-only task. The recomputation in section 2 is a read-only measurement on committed files.

## Evidence

- Branch head `194bf3db3f69775b239280c0796c18dde8c3a243`; `main` unchanged (`33539df3df07e23677f595a26a7f7ab9a1d2b0b7`).
- Sources: S5 blob `0769a811999064836c016b6973a770dd09ddc975`; S3 blob `7d521bcb0e5a78af234082131014cbf3a350d302`; builder `data_contract/build_classification.py`; `audits/universe_checks_20261206.py` and its result file; `collectors/vision_inventory.py`, `collectors/README.md`; specification texts quoted in section 3.
- Public-repository review: the report and appendix were searched for private path prefixes, internal addresses, account and host names before commit; none were found. The appendix lists public exchange symbols only.

## Discovered defects and observations

1. `exchangeinfo_snapshot` in S5 is a "latest file at build time" stamp, not a recorded input of S3 (section 4). The builder's own docstring says "today's exchangeInfo snapshot".
2. Both builder and audit select the snapshot by `sorted(glob)[-1]`, which makes the source depend on what the directory contained at run time.
3. `classified_utc` is a hard-coded constant.
4. The builder and the audit write their outputs to the current working directory, so a rerun location is not recorded.
5. `CN_EQUITY` and `FX` fall into `tradfi` through the default branch only.

## Outstanding risks

- The 2026-12-06 snapshot content is not recoverable here; class and status attributes rest on derived records only.
- The population rule (USDT suffix, 5m archive in the window, 2026-12-05 listing) means that symbols outside it are not in the territory; whether this is intended is an Owner question.
- Accepting the 910 widens what the loader may read to 252 non-crypto symbols; month and holdout guards are unchanged.

## Recommended next step

Owner/ChatGPT decision on the recommendation in section 6, recorded in the Decision Log, then the data-only manifest task. Stopping for independent review.
