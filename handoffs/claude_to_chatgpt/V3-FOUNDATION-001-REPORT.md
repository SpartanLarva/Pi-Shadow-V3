# V3-FOUNDATION-001 — Completion report

**Task ID:** V3-FOUNDATION-001
**Execution status:** COMPLETE WITH DEVIATIONS (deviations listed under Interpretation notes; no acceptance criterion left unverified)
**Date:** 2026-12-19

## Interpretation notes

- Inspection ran 2026-12-19, roughly 15:47 UTC to 15:49 UTC (Lab clock, first and last observation). Environment: one Linux host (kernel 7.x, 6 CPU cores, 31 GiB RAM), identified only generically as "Lab". No hostnames, addresses, account names or absolute paths appear here; `<DATA_ROOT>` is the research data volume and `<V3_REPO>` is the Lab-local V3 working directory.
- Task base is `main` at `33539df`; the branch tip when read was `5f138c2` (the task-issuing commit). Work was committed on top of it on `development/v3-build` (no new branch).
- Deviation 1: all Lab access used the project's Lab bridge as the non-privileged Lab user. No sudo was used and none is needed for what is reported here.
- Deviation 2: one trivial read query (`select 1`) was run against the V2 PostgreSQL database to learn whether it is reachable without sudo (it is). No table was read. Table-level inspection of the V2 database was NOT done; it is outside the V3-relevant scope as read.
- Deviation 3: scope item 6 (tests) is reported as NOT RUN, see below.
- Deviation 4: file counts and sizes were measured with `find`/`du`/`ls` metadata only; no row counts inside Parquet/Feather files were read. Row counts are therefore NOT VERIFIED.

## Changes made

Documentation only: this report. Nothing was changed on Lab (no file, service, process, schedule, database or setting) and nothing in `main` or `history/`.

## Changed file paths

A `handoffs/claude_to_chatgpt/V3-FOUNDATION-001-REPORT.md`

## Commit SHA

Report commit SHA is given in the task response (a report cannot contain its own commit SHA). The report is the only change in that commit.

## Methods and read-only commands used

`date`, `uname`, `nproc`, `free`, `df`, version queries (`python3`, `psql`, `pytest`, and a `pandas`/`pyarrow`/`numpy` import to print versions), `ls`, `find`, `du`, `wc`, `grep -rl`, `sed -n`, `systemctl show / is-active / list-units`, `journalctl -n`, `ps`, `git log / status / diff --stat / branch / remote` in the Lab V3 directory, and `select 1` (see Deviation 2). No command wrote anything; Python imports were version prints only.

## Component / status matrix

Statuses: EXISTS, RUNNING, PRODUCING, CONSUMED, NOT IMPLEMENTED, UNKNOWN / NOT VERIFIED. "Owner" is classification only, not a decision on dependency.

| # | Component | Owner | EXISTS | RUNNING | PRODUCING | CONSUMED | Evidence / bounds |
|---|---|---|---|---|---|---|---|
| 1 | V3 exchangeInfo daily snapshot (systemd timer + oneshot service + script) | V3-native | yes | timer active (waiting); service is oneshot, inactive between runs (expected) | yes | NOT VERIFIED as a running pipeline step; read by one-off V3 audit/protocol scripts (see 12) | Last run 2026-12-19 00:11:20 UTC, result success, exit 0; journal shows OK with file name and raw SHA-256; `index.jsonl` has 15 lines (2026-12-05 to 2026-12-19, one per day); next trigger 2026-12-20 00:10 UTC. Second observation: `is-active` timer = active, service = inactive. |
| 2 | V3 data contract code (`access_policy`, `registry_contract`, `loader`, `build_*`) | V3-native | yes | no (library code) | NOT VERIFIED | NOT VERIFIED | Committed on the Lab V3 repo; last commit 2026-12-08. No V3 process is running (0 processes matching the V3 directory). |
| 3 | V3 Registry/Ledger (Phase 1B: `ledger_v3`, `ledger_store`, `strict_json`) | V3-native | yes, but UNCOMMITTED on Lab (untracked files) | no | no evidence | no evidence | Docs file says "implemented, tested, NOT committed, awaiting independent review". Old `registry/*.jsonl` last written 2026-12-06 (hypotheses, 7 lines) and 2026-12-08 (access log, 32,845 lines). The new ledger store has produced no observed artifact. |
| 4 | V3 protocol/experiment scripts and result files (`protocols/`, `audits/`) | V3-native (research) | yes (many `.py`, specs, result text/CSV/NPZ) | no | historical outputs exist, dated 2026-11-25 to 2026-12-08 | n/a | These are completed analyses, not a live pipeline. Their results were not re-verified here. |
| 5 | V3 backbone / architecture drafts on Lab (`docs/`) | V3-native | yes (5 docs, 2026-12-05 to 2026-12-09) | n/a | n/a | n/a | Proposal documents; the V3 backbone spec draft states nothing is built. |
| 6 | V3 workers from the 30-worker proposal | n/a | NOT IMPLEMENTED (within the inspected V3 directory: no worker, queue, scheduler or service other than #1) | no | no | no | Bounded: only the Lab V3 directory, its systemd units named `*v3*`, and a process-list match were searched. |
| 7 | V2 REST collector (ohlcv/OI/funding/mark-index/long-short/whale) | V2-only, shared infrastructure candidate | yes | yes (service active, process uptime about 7.4 days) | yes (newest files 2026-12-19 15:25 to 15:47 UTC, from file mtime) | CONSUMED by V2 feature builder (V2 service, not verified here); no V3 consumer found | See data table. |
| 8 | V2 5-minute OHLCV collector | V2-only, shared infrastructure candidate | yes | yes | yes (newest 15:47 UTC) | no V3 consumer found | |
| 9 | V2 liquidations WebSocket | V2-only | yes | yes | yes (newest 15:45 UTC) | no V3 consumer found | |
| 10 | V2 quotes WebSocket (1-minute quotes) | V2-only | yes | yes | yes (newest 15:47 UTC) | no V3 consumer found | Coverage only 19 symbols in the latest month. |
| 11 | V2 shadow collector, observation, discovery, dashboard, feature-builder timer | V2-only | yes | yes (feature-builder service was "activating (start)" at observation) | NOT VERIFIED (outputs not inspected) | n/a | Not V3; listed for the resource picture. |
| 12 | Historical Binance Vision download tree (1d, 5m, funding, premium) | shared data on disk; fetched by V3 collector scripts (`vision_*_download.py` exist in `collectors/`) | yes | no | static; newest file 2026-12-05 to 2026-12-07 | read by V3 protocol/audit scripts (grep shows consumers); not a live pipeline | Month coverage listed below. |
| 13 | V2 PostgreSQL | V2-only | yes | yes (cluster active) | NOT VERIFIED (not queried beyond reachability) | n/a | Reachable without sudo; contents not inspected. |
| 14 | V3-to-V2 code coupling | n/a | none found | n/a | n/a | n/a | No Python file under the V3 directory references the V2 platform path or V2 database name or imports a PostgreSQL driver (grep count 0 each). V3 reads shared data files on disk only. |

## Data-source and data-availability summary

All values below are from file-system metadata (`<DATA_ROOT>/raw/...`). Freshness is the newest file modification time per primitive, not a content timestamp; content-level freshness (last candle time inside the file) is NOT VERIFIED.

| Primitive | Months present | Files | Size | Symbols in newest month | Newest file mtime (UTC) |
|---|---|---|---|---|---|
| ohlcv_5m | 2026-01 to 2026-12 | 4,509 | 1.9 GB | 350 | 2026-12-19 15:47 |
| funding | 2025-01 to 2026-12 | 9,493 | 66 MB | 350 | 2026-12-19 15:31 |
| open_interest | 2025-01 to 2026-12 | 11,940 | 751 MB | 350 | 2026-12-19 15:34 |
| long_short | 2025-01 to 2026-12 | 26,117 | 3.0 GB | 350 | 2026-12-19 15:43 |
| mark_index | 2025-01 to 2026-12 | 18,810 | 2.9 GB | 350 | 2026-12-19 15:47 |
| whale | 2025-01 to 2026-12 | 4,689 | 93 MB | 113 | 2026-12-19 15:25 |
| liquidations | 2026-07 to 2026-12 | 2,110 | 39 MB | 350 | 2026-12-19 15:45 |
| quotes_1m | 2026-11 to 2026-12 | 3,548 | 1.1 GB | 19 | 2026-12-19 15:47 |
| exchange_info (V3) | snapshots 2026-12-05 to 2026-12-19 | 15 snapshots + index | about 1.2 MB raw each, about 51 KB gzipped | n/a | 2026-12-19 00:11 |

Other data on the volume (sizes by `du`, content not inspected):
- Binance Vision trees: `vision_1d` (16,729 files, 70 MB), `vision_5m` (16,730 files, 2.2 GB), `vision_funding` (6,487 files, 26 MB), `vision_premium` (6,574 files, 423 MB); newest files 2026-12-05 to 2026-12-07. The month listing was imprecise for some trees (manifest files in the path); the first month is 2026-01, the last month for `vision_premium` is 2026-06. Month completeness is NOT VERIFIED.
- V2 feature stores: `feature_store` 17 GB, `feature_store_v2` 5.4 GB, plus many dated backup and pilot directories; all V2-only. The 15-minute Feather files named in V2 documentation are not at the top level of `feature_store_v2` (glob matched 0), so the V2 feature-store layout has changed or the files sit elsewhere; NOT VERIFIED.
- A universe manifest (436 lines) and a universe status table (91 lines) exist; V2 or shared, ownership NOT VERIFIED.
- Raw data starts 2025-01 for the REST primitives and 2026-01 for 5-minute OHLCV; liquidations start 2026-07 and quotes 2026-11, so the usable depth differs strongly by primitive.
- Not found on the volume: a top-level raw 15-minute OHLCV directory (the V2 `ohlcv` primitive path does not exist in `raw/`; only `ohlcv_5m` does).

## Actual producer / consumer evidence

- exchangeInfo snapshot: producer verified (timer fired 2026-12-19 00:11:20 UTC; journal OK line with a raw SHA-256 and byte counts; index lines continue daily). Consumer: V3 scripts that reference the snapshot directory exist (`build_classification.py`, several `audits/*.py`, `protocols/volpkg_run.py`, `protocols/funding_extra_checks.py`), found by `grep -l`. This proves reference in code, not that any pipeline currently executes them; CONSUMED by a live component is therefore NOT VERIFIED.
- V2 collectors: producers verified by services active and recent file mtimes. No V3 component reads their output on a schedule; V3 research scripts may read the raw tree ad hoc (not verified file by file).
- V3 ledger: no producer observed.

## Tests and checks actually run

- Test suites: NOT RUN. Test files exist (`data_contract/test_access_policy.py`, `data_contract/test_ledger_v3.py`, `registry/test_loader_guard.py`), `pytest` 9.1.1 is installed. I could not establish that running them is free of writes (cache directories, temporary files, registry files), so per the task's rule they were not run. Whether they pass is UNKNOWN.
- Reachability and liveness checks listed above were actually run; outputs are summarised in the matrix.

## Resource constraints relevant to the first slice

- 6 CPU cores, 31 GiB RAM (about 25 GiB available at observation, much of it page cache), shared with the running V2 services.
- System volume 233 GB with 101 GB free; data volume 1.8 TB with 1.5 TB free.
- Python 3.14.4, pandas 3.0.5, pyarrow 25.0.1, numpy 2.5.2, pytest 9.1.1, PostgreSQL 18.7 (V2 cluster only; V3 has no database).
- The V2 stack (several collectors, WebSocket clients, discovery, dashboard) is running on the same host.

## Gaps, uncertainties, defects

1. The Phase 1B ledger code and docs exist only as untracked or modified files on Lab, with no remote on the Lab V3 repository, so they are not backed up in GitHub and not yet reviewed. Risk: loss; also the repository's documentation does not yet contain the code it describes.
2. One modified tracked file exists on Lab (an incident record, 17 added lines) and several untracked result files, uncommitted.
3. The V3 directory is the only place the V3 data contract code lives; there is no evidence in this inspection that a V3 component loads data end to end.
4. Content-level data quality (gaps, row counts, last candle time) is NOT VERIFIED.
5. No V3 worker, scheduler or queue exists beyond the daily snapshot. The 30-worker proposal is a proposal.
6. Ownership of the universe manifest and the data volume's shared directories is not documented in what was read.
7. Sudo: none needed. If the Owner wants table-level facts about V2 data (candidate counts, evidence tables), the exact read-only command would be `sudo -u postgres psql -d <V2 database> -c "<SELECT ...>"`, which would establish V2 DB content; it is not required for the first slice.

## Evidence kept off the public repository

- The Lab path names, addresses and account names seen in service output and the Lab V3 git state were excluded (CLAUDE.md §3).
- The continuity-package files found under the Lab temporary directory were not opened or copied.
- No raw data, no credentials and no file contents beyond the first lines of the repo's own documentation were copied.

## Recommendation: smallest safe first V3 implementation slice (proposal only; not implemented, not an Owner decision)

1. Preparatory, non-code: bring the Lab-local V3 sources (data contract, ledger Phase 1B, collectors, the exchangeInfo snapshot unit) under version control that ChatGPT can review, via an Owner-approved import path (this touches Owner-reserved source-of-truth questions, so it needs an explicit decision).
2. First implementation slice, as the Owner's thin end-to-end idea: one frozen, read-only input set from data that is already produced and fresh: `ohlcv_5m` plus `funding` for a few symbols over a bounded month range, read through the existing V3 data-contract loader, feeding one synthetic candidate record through ingest, a validation stub, an economic-evaluation stub, and an evidence write to a V3-owned append-only store. No V2 code, no V2 database, no production path. Success criteria would be a reproducible run with recorded input hashes and a negative control that fails.
3. The exchangeInfo snapshots can serve as the instrument-metadata input from day one because they are V3-native and verified as produced daily.

Recommended next step: ChatGPT reviews this inventory, and the Owner decides on the source import (point 1) before any code is written.
