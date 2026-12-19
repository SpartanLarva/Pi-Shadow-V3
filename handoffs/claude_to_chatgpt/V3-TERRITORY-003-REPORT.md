# V3-TERRITORY-003 — Completion report

**Task ID:** V3-TERRITORY-003
**Execution status:** COMPLETE (evidence and design only; no code, test, configuration or manifest change). One open Owner decision set is listed in section 7; the initial membership is deliberately not chosen.
**Date:** 2026-12-19

## Interpretation notes

1. **Branch head.** The task says the branch was based on `2668059602112fe4f47779bf33a8de2e329ddbd4` at issuance. When I began, the remote head of `development/v3-build` was `2e376fdc9646da5179accd99bcb320c49420f2f1` (four task/state documentation commits above that base: `8d2153c`, `48312e4`, `d0d9e94`, `2e376fd`). I checked that these are documentation-only and continued; the head was unchanged when I finished the analysis. All blob SHAs below are for that head.
2. **Evidence surface.** Only files in the published repository at that head were read (outside `history/`). Nothing on Lab, no raw or guarded data, no V2 source, no access logs. Where a source says it was built from files that live on the data volume (manifests, feature store, inventory JSON), those files are NOT in the repository and their content is NOT VERIFIED.
3. **Symbol formats.** The repository uses two textual formats for the same kind of symbol: `BASE_USDT` and `BASEUSDT`. Cross-format comparisons use exactly one transformation, replacing the suffix `_USDT` by `USDT`; nothing else was normalised, filtered or de-duplicated. Raw, un-mapped, the two families do not intersect at all (0 common strings).
4. **Companion files.** Two appendices carry the full tables so this report stays readable: Appendix A (read-path classification of all 96 Python files with blob SHAs) and Appendix B (exact membership differences). Both are in the same directory and are part of this report.

## 1. Membership sources inventoried

"Frozen universe file": the only file that is both named a frozen universe in its protocol and consumed by code is `protocols/A1_0_universe.txt`. Every other repository-defined membership source that code or a protocol specification consumes is listed with it. Counts are entries / distinct symbols / duplicates / blank lines. No source contains duplicate or blank entries (S6, S7, S8 are multi-row tables, listed by distinct symbol). Five non-ASCII tickers exist in the data and are real exchange symbols, not invalid entries.

| ID | Path | Blob SHA | Entries / distinct | Format | Intended scope (from adjacent protocol or script) | Consumers (actual) |
|---|---|---|---|---|---|---|
| S1 | `protocols/A1_0_universe.txt` | `aae60de97bf70808afc4ae083918bfd147ed63a6` | 373 / 373 | `BASE_USDT` | A1.0 protocol: frozen list, "373 symbols without BTC as of 2026-11-25", rule on bar counts only; produced by `protocols/a1_0_freeze_universe.py` from the feature-store files on the data volume | `protocols/a1_0_measure.py`, `protocols/a1_2_measure.py`, two `audits/rs_bottom_*` scripts |
| S2 | `protocols/results/EXEC2_D2_symbols_20261208.txt` | `7d3b4225f803ed5973295f5941af3e7afa8b1561` | 32 / 32 (no trailing newline) | `BASE_USDT` | EXEC-2 "D2" subset: low spread and high size, written by `protocols/exec2.py` from quote data | `protocols/overlap1.py` (written by `exec2.py` itself) |
| S3 | `audits/universe_by_symbol_20261206.csv` | `7d521bcb0e5a78af234082131014cbf3a350d302` | 910 / 910 | `BASEUSDT` | Every symbol with Vision 5m archives, with exchangeInfo status; descriptive table | `data_contract/build_classification.py`, `audits/universe_checks_20261206.py` |
| S4 | `audits/universe_coverage_by_symbol_20261205.csv` | `b7d674b5417c5f875e66e53d7e8b01b310f21c92` | 383 / 383; S4a (`in_manifest_now=Y`) 383; S4b (`in_manifest_2026-10-13=Y`) 377 | `BASE_USDT` | Coverage report of the data-volume universe manifests (current and 2026-10-13), which are not in the repository | documentary (output of `audits/universe_coverage_report.py`) |
| S5 | `data_contract/symbol_classification_20261206.csv` | `0769a811999064836c016b6973a770dd09ddc975` | 910 / 910; S5f (`family_v1=True`) 655 | `BASEUSDT` | Data contract v1.1: classification decided before any lead-lag analysis; `family_v1` = crypto perpetuals, name-based exclusions of PAXG, XAUT and USDC; written by `data_contract/build_classification.py` | indirectly everywhere (S6) |
| S6 | `data_contract/vision_symbol_month_contract_v1_1_20261206.csv` | `81df309584e7f62fcd201c6ce8505df948d4d689` | 8,364 symbol-month rows / 910 symbols; `family_v1=True` rows 7,031 / 655 symbols | `BASEUSDT` | Per symbol-month availability plus the S5 class; the V3 data contract table | `protocols/abs_h2_placebo_count.py` (as `B.C`, `B.FAM`) and, through that module, many of the protocol entrypoints; `protocols/funding_vision_inventory.py`; `protocols/prem_check.py` |
| S7 | `protocols/results/EXP_0001_gate_by_symbol_day.csv` | `3fe4eedbe147f68c7253be3caffdc8efdb83edd1` | 85,390 rows / 672 symbols | `BASEUSDT` | Gate days from EXP-0001 (a result artefact, not a universe) | `abs_h2_placebo_count.py` (`B.GD`), `funding_cs1.py` (family ∩ `GD`) |
| S8 | `protocols/results/FUNDING_vision_inventory_20261207.csv` | `6468acfeabef146dfb0bd765fec73998d67503da` | 7,205 rows / 655 symbols | `BASEUSDT` | Funding-archive inventory for `family_v1` symbols | `funding_contract.py`, `prem_contract.py`, `prem_check.py` |

Not repository-defined and NOT VERIFIED: the data-volume manifest named in several audit scripts, the inventory JSON read by the Vision downloaders, and the feature-store file set behind S1. They are referenced by code but not present.

Other non-membership symbol lists exist (for example hard-coded `BTCUSDT` references in 11 scripts and a hard-coded symbol triple in `data_contract/build_classification.py`, which are the name-based exclusions). They are single-symbol references, not universes.

## 2. Set comparison (exact results)

Reproducible with the commands in section 8. Sizes: S1 373, S2 32, S4a 383, S5f 655, S5 910, S7 672.

| Relation | Result |
|---|---|
| S1 ⊆ S5 | yes. S1 ⊆ S4a: yes |
| S1 ⊆ S5f | **no**: S1 \ S5f = {`PAXGUSDT`, `USDCUSDT`} (excluded from `family_v1` by name on 2026-12-06, after S1 was frozen on 2026-11-25) |
| S2 ⊆ S4a, S2 ⊆ S5 | yes. S2 ⊆ S5f: **no**: S2 \ S5f = {`PAXGUSDT`, `USDCUSDT`, `XAUTUSDT`}; S2 \ S1 = {`BTCUSDT`, `XAUTUSDT`} |
| S4a ⊆ S5 | yes. S4a ⊆ S5f: **no**: S4a \ S5f = {`MDTUSDT`, `PAXGUSDT`, `USDCUSDT`, `XAUTUSDT`} (reason for `MDTUSDT` not examined) |
| S4a \ S1 | 10: `BTCUSDT`, `DGBUSDT`, `FTTUSDT`, `GLMRUSDT`, `MDTUSDT`, `RADUSDT`, `RAYUSDT`, `SCUSDT`, `STRAXUSDT`, `XAUTUSDT` |
| S4b ⊆ S4a | yes; S4a \ S4b = 6 (the `1000…` renamed contracts: `1000BONK`, `1000FLOKI`, `1000LUNC`, `1000PEPE`, `1000SHIB`, `1000XEC`) |
| S5f \ S1 | 284 (Appendix B). S5f ⊄ S1 |
| S5 \ S5f | 255 (244 TradFi, 5 premarket, 3 index, 3 crypto excluded by name) |
| S3 = S5 | identical symbol sets (910) |
| S6f = S8 = S5f | identical symbol sets (655) |
| S7 vs S5f | S7 ∩ S5f = 565 (the "565" in the FUNDING-CS-1 spec); S7 \ S5f = 107 (equities, ETFs, metals, PAXG, USDC, …; the spec says they are not used); S5f \ S7 = 90 |
| `BTCUSDT` | in S2, S4a, S5f, S7, S8; **not** in S1 (A1.0 reads it as a reference outside its own list) |
| S1 ∩ S2 ∩ S5f ∩ S4a | 28 |
| Union S5f ∪ S1 ∪ S2 | 658 (S5f plus `PAXGUSDT`, `USDCUSDT`, `XAUTUSDT`) |
| Union S5f ∪ S1 ∪ S2 ∪ S4a | 659 (adds `MDTUSDT`) |
| Union of all listed sources | 910 (= S3 = S5) |

Reading of the structure (evidence, not decision): there is one *primary* V3 universe, `family_v1` (S5f, 655), referenced by name in eleven protocol specifications (ABS-H2, CLUSTERING-1, EXP-0002-H1, EXT-1, EXT-2, FUNDING-1, FUNDING-CS-1, FUNDING-CS-2, FUNDING-GAP, FUNDING-SIGNAL, VOLPKG-1). The two older frozen lists (S1, S2) are almost subsets of it; their only elements outside it are the name-excluded gold/stable symbols (and `XAUTUSDT` for S2). S4 and S1 come from the V2-era 15-minute manifest lineage (the downloaders' own docstrings say so) and are not V3-owned authorities.

## 3. Symbol-selection and data-read paths

All 96 tracked Python files outside `history/` were parsed with `ast`; only real call expressions count (imports, comments and docstrings do not). Per-file results with blob SHAs are in Appendix A. Summary:

| Class | Files | Meaning |
|---|---:|---|
| GUARDED-LOADER | 26 | call a `data_contract/loader.py` function (`load`, `load_funding`, `load_premium`, `load_quotes`, or a `check_*_months` guard). 1 more file (`protocols/exp0002_power_table.py`) imports the loader but never calls it |
| DIRECT-READ BYPASS (market data) | 26 | read feature-store files, raw quote/funding files, Vision archives or archive directory listings without the loader |
| DIRECT-READ BYPASS (network / metadata) | 7 | list or download Vision archives or exchangeInfo without the loader |
| DERIVED-RESULT READER | 16 | read only `protocols/results` artefacts or reference tables |
| NO MARKET-DATA READ | 21 | ledger, registry, test and pure-computation code |

Key observations, each with its evidence:

1. **The loader never checks symbols.** `data_contract/loader.py` `_check` and `_qcheck` look at months/days and the holdout rules only. The 26 guarded callers therefore choose symbols themselves; most take them from `family_v1` through S6 (`B.C[B.C.family_v1]`, optionally intersected with `GD` or `FAM`), `prem_check.py` from S8 intersected with `family_v1`, and several use `BTCUSDT` as a hard-coded reference. I did not trace every one of the 26 individually to its symbol list; Appendix A records the symbol-source markers found by scan.
2. **`load_quotes(symbols=None)` means all symbols.** `protocols/exec2.py` calls it with no `symbols` argument, so the loader returns every symbol present in the quote files (the loader logs `symbols='all'`). The D2 list S2 is written by the same script from quote data, so a symbol-level territory gate would change EXEC-2 inputs (S2 contains three symbols outside `family_v1`).
3. **`protocols/exp0001_common.py` is a second, unguarded loader.** It reads Vision 5m zip files directly, defines `MONTHS` as 2026-01 … 2026-11, and `symbols()` builds the symbol set from a directory glob of all archives. Four EXP-0001 scripts use it (`exp0001_events`, `exp0001_g_selection`, `exp0001_power_table`, `exp0001_independent_check`). Their calls pass only the first six months, but the helper itself contains no month or symbol guard. This is the "directory listing as territory" pattern DL-018 forbids.
4. **Other directory-glob symbol discovery:** `data_contract/build_symbol_month_contract.py` (symbol set from a glob of all archives; this produced S6), `collectors/vision_inventory.py` (all symbols in the remote archive listing), the downloaders (every symbol in an inventory JSON that is not in the repository), `protocols/a2_0_*` (all `*.feather` files in the feature store, dynamic dollar-volume universe), and `protocols/a1_0_freeze_universe.py` (feature-store glob; wrote S1).
5. **Feature-store readers.** `a1_0_measure.py`, `a1_2_measure.py`, `a2_0_*.py` and four audits read `BASE_USDT.feather` files from a feature-store directory on the data volume. That store uses the `BASE_USDT` naming and is described by A1.2 as produced by a feature builder version numbered v2.5. Its ownership is NOT VERIFIED from the repository; it is a data-source decision for the Owner (section 7, D6).
6. **Raw quote and funding readers outside the loader:** `exec1.py`, `exec1_report.py`, `a1_2_measure.py`, `a1_2_loader_equivalence.py`, `volpkg_report.py` (one funding block), several audits. The loader's own docstring says direct reads "are not allowed in V3 code"; the repository contains these scripts as historical, already-executed work.
7. **Format conversion points.** At least `volpkg_report.py` converts `BASEUSDT` to `BASE_USDT` by slicing (`s[:-4]+'_USDT'`) to reach funding files, and the audits join the two formats by hand. A single mapping point does not exist.
8. **Downloads and metadata** (`funding_contract.py`, `prem_contract.py`) call only the month guards; `funding_vision_completeness.py` and `funding_extra_checks.py` call no guard at all.

Historical results exist for most of these scripts, and result records carry `script_sha256` of the executed script (see V3-FOUNDATION-003). Editing an already-executed script changes that lineage, which matters for the plan below.

## 4. Proposed manifest contract (design only)

- **One file, one authority.** A single repository file, for example `data_contract/observation_territory_v1.json` (name and location are an Owner/ChatGPT decision), is the only definition of the territory. No second list, registry or cache.
- **Content.** `manifest_version` (integer), `symbol_format` (`BASEUSDT`, the native exchange format used by the loader and the data contract), `derivation` (the rule text and the blob SHAs of the evidence files it was computed from), `symbols` (sorted, unique, ASCII or UTF-8 as published, no blanks). Provenance stays inside the file; no new ledger.
- **Integrity.** The authority API pins the SHA-256 of the canonical bytes of the file in code (or in the Decision Log), so that an unreviewed edit fails loudly. Changing membership requires a new version, a Decision Log entry and a new pin; the old version stays in git history.
- **Single authority API** (module owned by `data_contract`, name per the Owner's decision on the V3 spelling of `get_observation_territory()`): returns the symbol set; `effective_scope(protocol_subset)` returns `protocol_subset` and raises if it is not a subset of the territory (never silently intersects); `require_in_territory(symbols)` raises an explicit error naming the offending symbols; one function maps `BASE_USDT` to `BASEUSDT` and back.
- **Protocol subsets.** A protocol states its subset as a list file or a rule; the loader receives the declared scope and rejects any symbol outside it, and the scope itself is validated against the territory. A protocol file can restrict but never add: `scope ⊆ territory` is checked before any file is opened.
- **Enforcement point.** Every symbol-consuming function of `loader.py` (`load`, `load_funding`, `load_premium`, `load_quotes`, including the `symbols=None` case, which must resolve to the territory, not to "all") checks the territory first, before the holdout check and before any file open. Denials are logged through the existing access log mechanism with the existing denial path, not a new store.
- **Time.** The manifest is a symbol set only. Which months exist per symbol remains the job of the existing symbol-month data contract (S6); the manifest does not duplicate it.

## 5. Initial-membership options (no choice made)

All figures are exact (section 2).

| Option | Rule | Size | Consequence |
|---|---|---:|---|
| M1 | `family_v1` of the V3 data contract (S5f) | 655 | The only set with V3 evidence behind it: classification fixed before analysis, referenced by name in eleven specifications, `BTCUSDT` included. A1.0/A1.2 effective sets become 371 (lose `PAXGUSDT`, `USDCUSDT`); EXEC-2 D2 becomes 29 (loses `PAXGUSDT`, `USDCUSDT`, `XAUTUSDT`); results already produced stay as they are and must be labelled as computed on a wider set |
| M2 | S5f ∪ S1 ∪ S2 | 658 | Keeps every symbol any V3 protocol actually used; admits three symbols the data contract excluded by name (gold-pegged and stable assets) |
| M3 | M2 ∪ S4a | 659 | Adds `MDTUSDT`; S4 comes from the V2-era manifest lineage |
| M4 | S5 (all symbols with archives) | 910 | Admits 255 symbols the contract classified out of the crypto family (244 TradFi underlyings): the widest expansion; not supported as an initial territory by any V3 specification |
| M5 | S4a (data-volume manifest) | 383 | Depends on a V2-era manifest not in the repository; rejected by DL-018's no-V2-dependency rule unless re-derived |

I recommend M1 as the initial membership because it is the narrowest set that existing V3 evidence defines and that the guarded V3 protocols I traced use; the three name-excluded symbols are the only places where older V3 work reads outside it. This is a recommendation, not a decision: the effect on A1.0, A1.2 and EXEC-2 needs an Owner call (D1, D2).

## 6. Minimal implementation sequence and measurable tests

Sequence (each step a separate, reviewed task; nothing here is authorised by this report):

1. Owner decisions D1–D7 (section 7) recorded in the Decision Log.
2. Data-only commit: the manifest file with derivation and evidence blob SHAs; a reproducibility command; the SHA-256 pin. No code.
3. Territory module with unit tests on `SYNTHETIC_TEST_FIXTURE` data only (no market data).
4. Wire the loader (`load`, `load_funding`, `load_premium`, `load_quotes`; make `symbols=None` resolve to the territory). Tests run against a temporary registry directory, as the existing guard tests do.
5. Route `exp0001_common` and the symbol discovery in new V3 code through the authority; do not edit already-executed historical scripts (their hashes are recorded in results). Instead freeze them by blob SHA in an allowlist and fail on any new or changed script that bypasses the loader.
6. Resolve D6 (feature-store readers) and the collectors/downloaders according to the Owner's decision.

Measurable checks (all runnable without market data; none run in this task):

| ID | Check | Expected result |
|---|---|---|
| T1 | manifest parses; SHA-256 of canonical bytes equals the pin; sorted; no duplicates; no blanks; every symbol matches the declared format | pass; any edit fails |
| T2 | for each of S1, S2, S5f: count of members outside the manifest | with M1: 2, 3, 0 — recorded, not hidden |
| T3 | out-of-territory symbol passed to each of `load`, `load_funding`, `load_premium`, `load_quotes` | explicit error naming the symbol; no file opened (open/glob calls monkeypatched to fail); one denial row in a temporary access log |
| T4 | `load_quotes(days)` with `symbols=None` on a synthetic quote file containing in- and out-of-territory symbols | only territory symbols returned |
| T5 | protocol scope that is not a subset of the territory | error before any read; subset scope passes |
| T6 | property test over random synthetic symbol lists: every successful load satisfies `loaded_symbols ⊆ territory` | holds for all generated cases |
| T7 | static AST scan of the repository (the one used here): count of non-allowlisted direct reads and unknown glob-based symbol discovery | baseline today: 26 market-data bypass files + 7 network/metadata files; target: 0 outside the frozen allowlist |
| T8 | every protocol subset file present in the repository is a subset of the manifest | pass, with the known exceptions from T2 explicitly listed |
| T9 | before/after of T7 and T2 on the same commit tree | identical method, reported side by side |

## 7. Ambiguities requiring an Owner decision

- **D1.** Is the initial territory `family_v1` (M1), or a wider rule (M2–M4)? This decides whether PAXG, USDC and XAUT are inside.
- **D2.** What happens to completed A1.0, A1.2 and EXEC-2 results that used symbols outside the chosen territory: left as historical evidence with a note, or re-labelled? (They are not to be re-run or edited by this thread without a decision.)
- **D3.** Symbols the data contract excluded by name, and `MDTUSDT` (S4a only): confirm exclusion or inclusion explicitly.
- **D4.** Canonical symbol format: `BASEUSDT` is proposed (loader and data-contract native); confirm.
- **D5.** Does the territory also bound quote, funding and premium files (proposed: yes, all primitives), and is the `symbols=None` meaning "whole territory" acceptable?
- **D6.** The feature-store feather readers (A1.0, A1.2, A2.0 and audits) read V2-era files in `BASE_USDT` naming: bring under the manifest by format mapping, declare them retired historical readers, or treat that data source as out of V3 scope?
- **D7.** Manifest file location, name and pin location (file, Decision Log, or both), and the V3 spelling of the authority function.

## Changes made

None to code, tests, configuration, manifests or state documents. Added: this report and its two appendices.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-TERRITORY-003-REPORT.md
A  handoffs/claude_to_chatgpt/V3-TERRITORY-003-REPORT-appendix-A-read-paths.md
A  handoffs/claude_to_chatgpt/V3-TERRITORY-003-REPORT-appendix-B-membership-diffs.md
```

## Commit SHA

No work commit (no implementation). The three files are committed together on top of `2e376fdc9646da5179accd99bcb320c49420f2f1`; a report cannot contain its own commit SHA.

## Tests and their actual results

NOT RUN — evidence/design-only task. The analysis scripts below were run read-only on a checkout; they are the reproducible measurements, not tests.

## 8. Reproducible commands

On a checkout of the head above (symbol sets; `blob` = `git rev-parse HEAD:<path>`):

```
git rev-parse HEAD:protocols/A1_0_universe.txt        # aae60de9...
python3 -I - <<'EOF'
import csv
def txt(p): return [l for l in open(p,encoding='utf8').read().split('\n') if l.strip()]
def col(p,c,f=lambda r:True): return [r[c] for r in csv.DictReader(open(p,encoding='utf8')) if f(r)]
toC=lambda s: s.replace('_USDT','USDT') if s.endswith('_USDT') else s
S1={toC(s) for s in txt('protocols/A1_0_universe.txt')}
S2={toC(s) for s in txt('protocols/results/EXEC2_D2_symbols_20261208.txt')}
S5=set(col('data_contract/symbol_classification_20261206.csv','symbol'))
S5f=set(col('data_contract/symbol_classification_20261206.csv','symbol',lambda r:r['family_v1']=='True'))
S4a={toC(s) for s in col('audits/universe_coverage_by_symbol_20261205.csv','symbol',lambda r:r['in_manifest_now']=='Y')}
print(len(S1),len(S2),len(S5),len(S5f),len(S4a))
print(sorted(S1-S5f), sorted(S2-S5f), sorted(S4a-S5f))
print(len(S5f|S1|S2), len(S5f|S1|S2|S4a), len(S1&S2&S5f&S4a))
EOF
```

Read-path scan: `ast.parse` every file from `git ls-files '*.py'` excluding `history/`; count `Call` nodes whose callee is `loader.<load|load_funding|load_premium|load_quotes|check_*>`, and read calls (`ZipFile`, `read_parquet`, `read_feather`, `read_csv`, `read_table`, `glob`, `listdir`, `urlopen`); then review the read targets by hand. Output: 96 files, 26 loader callers, 1 import-only; classification in Appendix A.

## Evidence

- Branch head `2e376fdc9646da5179accd99bcb320c49420f2f1`; `main` `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.
- Source blob SHAs: table in section 1 and Appendix A.
- Exact set differences: Appendix B.

## Discovered defects and observations

1. S2 has no trailing newline (32 entries, 31 newline characters); harmless but a reader using line counts will report 31.
2. A1.0 reads `BTC_USDT` outside its own frozen list; the list's protocol text says it excludes BTC, so the reference read is a deliberate exception that is not recorded in the list.
3. The loader docstring forbids direct reads, but 33 repository scripts perform them (historical).
4. `exp0001_common.MONTHS` includes the guarded months; only its callers restrict to six months.
5. FUNDING-CS-1 states 565 and 107; the repository files reproduce both numbers exactly.

## Outstanding risks

- Initial membership is undecided; M1 changes the effective sets of three completed protocols.
- Unreviewed scripts that were never in the repository (and the data-volume manifests) may define other symbol sets; NOT VERIFIED.
- No claim is made about Lab, runtime or raw-data state; for example whether any symbol file exists for a symbol listed above is UNKNOWN.

## Recommended next step

Owner decisions D1–D7, recorded in the Decision Log; then the data-only manifest task (step 2). Stopping for independent review.
