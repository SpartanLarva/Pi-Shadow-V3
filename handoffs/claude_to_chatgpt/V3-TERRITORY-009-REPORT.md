# V3-TERRITORY-009 — Completion report

**Task ID:** V3-TERRITORY-009
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-20

## Interpretation notes

- Evidence-only. The only change is this report. Branch `development/v3-build`, starting commit `434651d390010c13d40d20ff1edf3b552a4b0bce` (equal to the remote head at the start and again before commit; `main` is `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`; the V3-TERRITORY-008 review is included).
- Deviation: the task asks to identify collectors "with repository evidence of V2 provenance". **No such evidence exists in this repository for any file inspected**, so every provenance entry is NOT VERIFIED and no file can be listed as a verified migration candidate (section 1).
- Scope: 17 files + the systemd unit/timer + `collectors/README.md`, chosen from V3-TERRITORY-003 Appendix A (collector, downloader, archive-listing, one-off audit rows) and the 007 inventory. The set was not re-derived with a new scan.

## 1. V2 provenance (VERIFIED / NOT VERIFIED)

- **Git history:** each inspected file has exactly one commit, the import commits of 2026-12-19 (`a063418` V3-FOUNDATION-002, `3c38709` V3-FOUNDATION-003). History therefore shows no earlier origin. Command: `git log --follow --format='%h %ad %s' --date=short -- <path>`.
- **Direct file evidence:** `collectors/exchange_info_snapshot.py` describes itself as V3 (docstring, `User-Agent`, unit name, timer description). The two downloaders and the inventory script describe a new "one-off immutable copy" with lineage and refer to "our own 5m files" of a 383-symbol manifest as the thing they supplement — that is a reference to data, not code. No file in the collector set contains V2 source markers. The only "V2" text found in the set is `audits/rs_bottom_tier_net_exploratory.py` ("V2 style" metric), a V2-excluded audit.
- **The V2 collector code itself is not in the repository.** `history/v3-baseline/R10.13/…EXISTING_INFRASTRUCTURE_REUSE_*` documents name Lab units `pishadow-collector` (`workers/v2_collector/collector_runner.py`), `collector_5m_runner.py`, `liquidations-ws` and `quotes-ws`. Those are descriptions in baseline documents; their source and request behaviour cannot be assessed here, and I did not investigate the Lab/runtime state (restriction).
- Result: **VERIFIED V2-derived collector source in the repo: none.** All 17 entries: **NOT VERIFIED**. Nothing is proposed as a migration candidate from this repository; the V2 collectors named above would need their source supplied to the repository before review (**investigate further**).

## 2. Findings

### 2.1 Acquisition / discovery versus observation
Acquisition scripts do not call the loader to read. They write into directories the loader later reads: `vision_5m_download.py` → `loader.V`, `funding_contract.py` → `loader.VF`, `prem_contract.py` → `loader.VP`. The loader (TERRITORY-005) is therefore the boundary where downloaded out-of-territory data is kept out of observations; I verified this by reading `loader.py` only. `FUNDING_vision_inventory_20261207.csv` (655 symbols, 0 outside the territory, measured) is additionally used by `protocols/funding_gap.py` and `protocols/prem_check.py` (which call the guarded loader) to choose symbols; admission still happens at the loader. `vision_1d_download.py` writes `vision_1d`, which no loader function reads.

### 2.2 Audits that are NOT diagnostic-only by their actual data flow
- `audits/universe_checks_20261206.py` writes `audits/universe_by_symbol_20261206.csv`, which `data_contract/build_classification.py` reads to build `symbol_classification_20261206.csv` (S5: class and `family_v1`) and the S6 merge. Both files are the territory basis (DL-019) and S6 is read by many protocols for symbol selection.
- `audits/vision_vs_raw_compare.py` and `audits/vision_rest_arbiter.py` write CSVs that `data_contract/build_symbol_month_contract.py` reads for its verification columns (`raw_present`, `raw_nonmatch_candles`, `raw_only_excluded`, `rest_sample_verified`) in S6.
- `build_symbol_month_contract.py` also reads `vision_1d` (so the 1d downloader's output reaches S6).
These three audits feed the territory basis and the S6 contract, not an observation read directly. Whether that counts as "feeding protocol observations" under DL-021 is a classification for ChatGPT/Owner; I do not decide it. They must not be labelled diagnostic-only on the data-flow evidence.

### 2.3 Diagnostic-only supported
`audits/atr_tick_by_month.py`, `tick_heuristic_check.py`, `quote_data_audit.py`, `universe_coverage_report.py`, and the protocol-folder one-offs `funding_vision_completeness.py` and `funding_extra_checks.py`: `git grep` for their output names and module names found no reader in any Python file of the repository. Limit: this proves only the repository; external consumers are NOT VERIFIED. `universe_coverage_report.py` reads manifests outside the repository (NOT VERIFIED).

### 2.4 Request discipline (only what the code shows)
Everything is table-level below. Common facts: no path reads `Retry-After`, handles HTTP 418/429 or tracks request weight; retries are fixed counts; pagination exists only in `vision_inventory.py` (marker loop for the symbol list; per-symbol listings are single pages). Archive reuse exists in the two downloaders (local SHA-256 check, no request), `funding_contract.py` and `prem_contract.py` (existence check only). Not reused: `funding_vision_completeness.py` (full re-download each run), `vision_inventory.py`/`funding_vision_inventory.py` (full re-listing), `vision_1d_download.py` (missing files retried each run). Binance-API endpoints are used only by `exchange_info_snapshot.py` (1 request/run), `vision_rest_arbiter.py` (367 serial requests recorded) and `funding_extra_checks.py` (a few); the rest talk to the public Vision bucket. Which request rates actually risk a ban is not stated by the repository and is not asserted.

## 3. Path-by-path table

Blob = first 12 hex of `git rev-parse HEAD:<path>` at `434651d`.

| Path / blob | V2 provenance | In-repo callers | Inputs → outputs, symbol scope | Request discipline (code evidence) | Relation to observations / territory | Recommendation |
|---|---|---|---|---|---|---|
| `collectors/exchange_info_snapshot.py` `8f76364c1303` | NOT VERIFIED (self-described V3; no V2 source in repo) | systemd service → script (not Python callers); no importer | GET fapi `/fapi/v1/exchangeInfo` → raw gzip archive + `index.jsonl`; whole exchange response, all symbols | 1 request per run; retries 4, sleep 5·(i+1) s (also after the last failure); skips if a snapshot for the UTC day exists (`--force` overrides); timer daily 00:10 UTC, `Persistent=true`, `RandomizedDelaySec=60`; no `Retry-After`/HTTP 418/429 handling; no cache of the body | Consumed by `build_classification.py` (class/status → S5) and audits; metadata only, feeds territory-basis derivation, not an observation read | Candidate for retention as a V3 collector as-is; review of the missing 418/429 handling is a hardening point |
| `collectors/vision_inventory.py` `9079fe9b2094` | NOT VERIFIED | none in repo; output `inventory.json` consumed by both downloaders | S3 listing of `data.binance.vision` (not the Binance API): marker-paginated symbol list, then 1 listing request per USDT symbol (`max-keys=1000`, no truncation handling) → `/tmp/vision/inventory.json` (hard-coded path) | 4 immediate retries (no sleep), 8 workers, no cache; re-lists every symbol each run | Defines the discovered archive population (basis of S5/S6); not an observation read | Adapt (hard-coded output path, no backoff) if kept; population change must follow DL-019 successor rule |
| `collectors/vision_5m_download.py` `e749a8c94856` | NOT VERIFIED | none (entry point); output dir is `loader.V` | Downloads zip + `.CHECKSUM` for every inventory symbol-month → `<DATA_ROOT>/vision_5m` + `manifest.jsonl` | 5 tries, sleep 3·(i+1) s; 8 workers (`WORKERS` env); resumable: a present zip with matching local SHA-256 is skipped without any request; atomic `.tmp`+`os.replace` with fsync; only files with a published checksum are queued | **Crosses into observations by directory**: the loader reads this directory, so downloaded symbols become readable — but `loader.load` now denies non-members (TERRITORY-005) | Retain as-is for acquisition; boundary is the loader |
| `collectors/vision_1d_download.py` `ca98bd95479f` | NOT VERIFIED | none; output read by `build_symbol_month_contract.py` (`D1`) | Same as above for 1d klines (keys derived by string replacement from the 5m inventory) | Same retry/worker/skip logic. No existence listing: each missing 1d file costs 5 attempts (≈45 s of sleeps) and is retried again on every re-run (no negative cache). Docstring and layout comment still say 5m | Feeds S6 cross-check columns (contract builder), not protocol observations directly | Adapt: docstring defect, no negative caching |
| `protocols/funding_vision_inventory.py` `74be36243dbb` | NOT VERIFIED | output CSV read by 7 scripts (see 2.3) | S3 listing per `family_v1` symbol → `protocols/results/FUNDING_vision_inventory_20261207.csv` | 4 immediate retries (no sleep); 8 workers; one listing request per symbol, no cache; re-lists on each run | CSV (655 symbols, all ⊆ territory — measured) is the symbol/month selector of the funding/premium downloaders and of `funding_gap.py`, `prem_check.py` | Retain; note the selector is a derived list, admission still happens in the loader |
| `protocols/funding_vision_completeness.py` `1211084e899f` | NOT VERIFIED | none; diagnostic CSV has no in-repo reader | Downloads every funding zip for Jan–Jun in memory (no files kept) for inventory symbols | 3 immediate retries; 8 workers; **no cache or reuse: every run re-downloads all files** | Diagnostic-only: output `FUNDING_vision_completeness_JanJun_20261207.csv` is read by nothing in the repo | Candidate for a cache or retirement if re-run |
| `protocols/funding_extra_checks.py` `664f6482372e` | NOT VERIFIED | none | S3 premium listing (1 per symbol, 12 workers) and a few REST `fundingRate` calls (limit=3) for SETTLING symbols | No retry; 15 s timeout; errors swallowed | Diagnostic-only (prints); no output file | Retain as one-off |
| `protocols/funding_contract.py` `5b69487ef4f0` | NOT VERIFIED | none | Downloads funding zips + `.CHECKSUM` for inventory symbols (Jan–Jun) → `vision_funding` (`loader.VF`) | 3 immediate retries; 16 workers; reuses an existing file without re-download; local file not re-verified before reuse (hash recorded after); calls `loader.check_funding_months` (month guard only) | Crosses into observations by directory (loader `load_funding`, territory-checked) | Retain; 16 workers is the highest concurrency in the set |
| `protocols/prem_contract.py` `59885ab9ff15` | NOT VERIFIED | none | Same for `premiumIndexKlines` → `vision_premium` (`loader.VP`) | 3 immediate retries; 8 workers; reuse of existing file; `check_premium_months` | Crosses by directory; loader checks territory | Retain |
| `data_contract/build_symbol_month_contract.py` `745e7624fd13` | NOT VERIFIED | consumed by `build_classification.py` and many protocols | Reads Vision 5m/1d archives and audit CSVs → S6 | No network | **Feeds territory basis (S6) and protocol symbol selection (`family_v1`)**; reads outputs of the two audits below | Treat as basis producer; see 2.2 |
| `audits/universe_checks_20261206.py` `6e87de2764c5` | NOT VERIFIED | none (output CSV read by `build_classification.py`) | Direct Vision archive reads, exchangeInfo | No network | **NOT diagnostic-only by data flow**: `universe_by_symbol_20261206.csv` → `build_classification.py` → S5 (class, `family_v1`) and the S6 merge | Do not call diagnostic-only; Owner/ChatGPT classification needed |
| `audits/vision_vs_raw_compare.py` `44174bcca7c2` | NOT VERIFIED | none (outputs read by `build_symbol_month_contract.py`) | Vision 5m vs `raw/ohlcv_5m`, direct reads | No network | **Feeds S6** (`raw_present`, `raw_nonmatch_candles`, `raw_only_excluded`) | Same |
| `audits/vision_rest_arbiter.py` `59e4eef0b6f5` | NOT VERIFIED | none (output read by `build_symbol_month_contract.py`) | 1 Binance REST `klines` request per sample (limit=1) + local reads | Serial, `sleep(0.04)`, 15 s timeout, **no retry and no 429/418 handling** (failures become `rest_unavailable`); 367 requests recorded in its output CSV, 20 of them `rest_unavailable` | **Feeds S6** (`rest_sample_verified`) | Same; note live-endpoint use |
| `audits/atr_tick_by_month.py` `686602e22a13` | NOT VERIFIED | none; no in-repo reader of its outputs | raw 5m parquet + exchangeInfo | No network | Diagnostic-only supported (no consumer found in repo) | Retain as diagnostic |
| `audits/tick_heuristic_check.py` `2f279f3a73c0` | NOT VERIFIED | none | raw 5m parquet + exchangeInfo | No network | Diagnostic-only supported | Retain |
| `audits/quote_data_audit.py` `b1e9f11c97a3` | NOT VERIFIED | none | raw quote files (all in files) | No network | Diagnostic-only supported | Retain |
| `audits/universe_coverage_report.py` `d8bbd65515da` | NOT VERIFIED | none | manifests outside the repo, raw 5m, exchangeInfo | No network | Diagnostic-only supported (inputs outside repo NOT VERIFIED) | Retain |

## 4. Recommendations (bounded; evidence and uncertainty as stated)

- **Retain as-is (acquisition):** `exchange_info_snapshot.py`, `vision_5m_download.py` (the only scheduled/resumable pieces; hardening point: no 418/429 handling).
- **Adapt if kept:** `vision_inventory.py` (hard-coded `/tmp` output, immediate retries), `vision_1d_download.py` (docstring, negative caching), `funding_vision_completeness.py` (cache or retire).
- **Investigate further:** the V2 collectors named in baseline documents (`collector_runner`, `collector_5m_runner`, `liquidations-ws`, `quotes-ws`): source not in the repository, so provenance, request discipline and suitability are NOT VERIFIED; requires the Owner to supply the source for review (no Lab access was used here).
- **Needs classification before any label:** the three audits in 2.2 and `build_symbol_month_contract.py` (they derive the territory basis and S6). Any future rebuild of these is a versioned successor under DL-019.
- **Reject:** none proposed; V2 downstream/runtime components are not proposed for anything.

## Commands and methods used (reproducible)

```
git rev-parse HEAD ; git ls-remote origin refs/heads/development/v3-build refs/heads/main
git rev-parse HEAD:<path>                       # blob SHAs
git log --follow --format='%h %ad %s' --date=short -- <path>     # provenance (one import commit each)
git grep -n -I -iE "\bV2\b|v2_collector|Lab_V2|pishadow-collector" -- collectors audits protocols/funding_*.py protocols/prem_contract.py data_contract/build_symbol_month_contract.py
git grep -l -I -iE "v2_collector|pishadow-collector|collector adapter" -- history architecture reviews DECISION_LOG.md CURRENT_STATE.md
git grep -n -I "<output file name>" -- '*.py'   # consumers of each output (done for each CSV named above)
grep -nE "urlopen|requests\.|sleep|ThreadPool|exists\(|retries|range\(" <path>   # request discipline, then read the code around each hit
python3 -I (pandas) : count rows of audits/vision_rest_arbiter_20261205.csv = 367 ; symbols of FUNDING_vision_inventory CSV = 655, 0 outside get_observation_territory()
```

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-TERRITORY-009-REPORT.md
```

`git status` before the report was written: clean. No source, test, configuration, manifest, loader, result or historical file was changed; no network or exchange endpoint was contacted.

## Commit SHA

The report is committed by itself; its SHA is read from the branch (a report cannot contain its own).

## Tests and their actual results

None needed or run (evidence-only task). Measured repository facts are listed under "Commands".

## Discovered defects

- `vision_1d_download.py`: docstring and layout comment describe 5m files; the code downloads 1d files.
- `vision_inventory.py` writes to a hard-coded `/tmp/vision/inventory.json`, while the downloaders read `inventory_20261205.json` from the data directory; the move between them is not in any script.
- `vision_rest_arbiter.py` has no retry or rate-limit handling; 20 of 367 samples are `rest_unavailable`.

## Outstanding risks

- All provenance claims are NOT VERIFIED; migration review cannot start from this repository.
- "No consumer" claims are repository-bounded.
- The loader is the only enforcement at the acquisition→observation boundary; acquisition itself is not constrained (DL-021 permits this).

## Recommended next step

ChatGPT's independent review and an Owner decision on whether the three S5/S6-feeding audits are treated as part of the territory-basis producers; separately, supply the V2 collector source (if the Owner wants it reviewed) as a task-scoped repository import, since no review is possible without it.
