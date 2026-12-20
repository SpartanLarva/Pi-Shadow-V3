# V3-TERRITORY-005 — Independent Review

**Review date:** 2026-12-20  
**Repository:** `SpartanLarva/Pi-Shadow-V3`  
**Reviewed branch:** `development/v3-build`  
**Source commit:** `65e27d3dfcbec19e3cd43b4842d3f98c01d1b292`  
**Completion-report commit:** `f73735b47af489e225c094a80b877d6a712a1b7a`  
**Base before implementation:** `c239381491c910058324a737237a4e9263c242d4`  
**Disposition:** **PASS WITH LIMITATIONS** — the membership-only manifest, authority and central-loader enforcement are accepted as a bounded implementation milestone. The global observation-territory invariant is **NOT FULLY ENFORCED** because active V3 direct readers remain outside the central loader.

## 1. Scope and GitHub verification

This review covers the V3-TERRITORY-005 task and completion report, the complete five-file task diff, the manifest and authority implementation, the central loader changes, the new synthetic tests, the S5/S6 membership sources, and the highest-impact direct-reader path identified by V3-TERRITORY-003. No Lab, Production, raw/holdout data, feature-store volume, service, database or external/private tree was accessed. No tests were run by this reviewer.

GitHub verification:

- The development branch is two commits ahead of `c239381491c910058324a737237a4e9263c242d4`, zero behind.
- The implementation commit `65e27d3dfcbec19e3cd43b4842d3f98c01d1b292` is followed by the separate report commit `f73735b47af489e225c094a80b877d6a712a1b7a`.
- The compare contains exactly five changed paths: `data_contract/loader.py`, `data_contract/observation_territory.py`, `data_contract/observation_territory_v1.json`, `data_contract/test_observation_territory.py`, and the Channel B report. No historical result or prior evidence file is changed by this task diff.
- Comparing `main` to `development/v3-build` reports the development branch ahead by 39 commits and zero behind, with `main` at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`. The reviewed work is not published to or merged into `main`.

## 2. Membership and authority verification

I fetched and compared the committed manifest with the exact source blobs named in the task:

| Source | Rows | Distinct symbols |
|---|---:|---:|
| S5 `symbol_classification_20261206.csv` | 910 | 910 |
| S6 `vision_symbol_month_contract_v1_1_20261206.csv` | 8,364 | 910 |
| New manifest | 910 | 910 |

The manifest symbol set equals the S5 set and the S6 distinct-symbol set: zero omissions and zero extras in either comparison. The manifest's `symbol_count` is 910. The source blobs match the S5/S6 blob SHAs required by the task. The authority's `PINNED_SYMBOLS_SHA256` literal matches the manifest's `symbols_sha256` literal.

The new authority implementation:

- returns a cached `frozenset`;
- rejects duplicate JSON keys, non-finite JSON constants, missing/unreadable or invalid UTF-8 manifests, wrong format, non-canonical entries, unsorted or duplicate symbols, wrong count, mismatched content hash and a hash different from the code pin;
- has no directory-listing or alternate-source fallback;
- confines legacy `BASE_USDT` conversion to the explicit `allow_legacy=True` call path;
- rejects out-of-territory symbols rather than silently intersecting requests.

The manifest contains membership and provenance metadata only. It preserves the frozen 2026-01…2026-11 archive-presence population and does not use class, status or `family_v1` as membership criteria. The 655-member `family_v1` remains a statistical/protocol subset, not the global boundary.

## 3. Central-loader review

The diff adds territory checks to `load`, `load_funding` and `load_premium` before holdout checks and data-file access. These calls accept only canonical spellings. `load_quotes` applies the existing purpose/day guard, then validates the explicit symbol request or resolves `symbols=None` to the immutable territory before opening quote files.

For quote requests:

- explicit requests are validated in full; malformed and non-member requests are denied;
- legacy `BASE_USDT` is accepted only at this loader boundary;
- `symbols=None` filters returned rows to the territory rather than returning all disk symbols;
- rows excluded from quote files are counted in `rows_outside_territory`;
- the on-disk symbol spelling is retained in returned rows.

The existing holdout/registration/hash/allowed-month checks, quote purpose/day restrictions and logging path are retained in the reviewed diff. The new tests explicitly exercise these behaviours, including denial before file access and manifest-failure fail-closed behaviour.

## 4. Tests and verification limits

The completion report records:

- new synthetic suite: **38 passed**;
- mutation check with the three symbol checks removed: **12 failed, 26 passed**;
- `data_contract/test_access_policy.py`: 31 passed, 1 failed on the published placeholder registry path;
- `registry/test_loader_guard.py`: NOT RUN because its published paths/fixtures are placeholders.

I inspected the new test source and its coverage, but did not independently execute the test commands. The reported results therefore remain implementer-reported, not reviewer-run. The 38-test suite covers membership equality against S5/S6, immutability, manifest tampering, canonicalization, all four loader paths, quote filtering, holdout guards and logging. The pre-existing placeholder-dependent test failure is not evidence of a territory regression; the unrun legacy loader test remains an explicit verification limitation.

## 5. Findings and limitations

### MAJOR-01 — EXP-0001 retains a direct Vision reader that bypasses the new authority

I inspected `protocols/exp0001_common.py` and its four consumers:

- `protocols/exp0001_events.py`
- `protocols/exp0001_g_selection.py`
- `protocols/exp0001_power_table.py`
- `protocols/exp0001_independent_check.py`

`exp0001_common.symbols()` discovers symbols by globbing every `*-5m-*.zip` under the Vision month directories. `exp0001_common.load()` opens those ZIP files directly with `zipfile.ZipFile` and does not call `data_contract.loader` or `get_observation_territory()`. The four consumers import and use this common module. This is a concrete, current-code bypass of DL-018: if an out-of-territory archive is present, the direct reader can discover and load it. Whether these scripts are currently executed in a live runtime is **NOT VERIFIED**; their committed call relationships are verified.

This path should be the next focused implementation task. Route its symbol discovery through the sole authority and its data reads through the existing central loader, preserving the existing output semantics and historical result files.

### MAJOR-02 — Other direct readers remain outside this review's implementation scope

The completion report carries forward the remaining direct-reader inventory from V3-TERRITORY-003 Appendix A, including direct quote readers, raw funding readers, month-guard-only callers, archive discovery/downloaders, network/metadata scripts and V2-era feature-store readers. These were not modified by V3-TERRITORY-005. Their runtime activity is not established by repository presence alone.

Owner decision #19 on whether the V2-era feature-store readers are active V3 observation paths or retired historical readers remains **WAITING FOR OWNER**. This review does not resolve it.

### MINOR-01 — Loader hash references in persisted results remain NOT VERIFIED

The loader changed from SHA-256 `ecaeccbdf5d84a0cabf2ca1b5801fa523efd317b7287e7afe962db162e54f469` to `d01e8d64333186d09ae0431406a9a9a5d568e4ed470ce66bae3229bb9f74ca60`.

I spot-checked selected persisted run metadata, including the EXP-0001 event-builder `.runinfo` and two other runinfo records. Those samples record timing/row counts or caller-script hashes, not the loader hash. This is not a repository-wide search of all persisted results and provenance records. Whether any recorded result references either loader hash remains **NOT VERIFIED**; do not infer that no references exist.

### MAJOR-03 — Upstream provenance limitations remain unchanged

The content/hash of the 2026-12-06 exchangeInfo snapshot remains **NOT VERIFIED**. S6 records published checksum sidecar values; archive-byte SHA-256 values were not independently recomputed from repository-held archive bytes. These limitations do not invalidate the accepted membership-only comparison, but must remain visible in provenance.

## 6. Disposition and next step

**PASS WITH LIMITATIONS** for the membership-only manifest, sole authority and central-loader enforcement delivered by V3-TERRITORY-005. The exact 910-symbol membership is verified against S5 and S6. The reported 38 synthetic tests provide focused coverage, although they were not rerun by this reviewer.

This disposition does **not** mean the global invariant is fully enforced. The direct EXP-0001 reader is confirmed as a bypass, other direct readers remain, and the V2-era reader status remains an Owner decision. The next task should close the EXP-0001 direct-reader path and check the loader-hash provenance question without rewriting historical results.

No code, tests, configuration, historical results, Lab or Production were changed in this review. No Production authorization is granted.
