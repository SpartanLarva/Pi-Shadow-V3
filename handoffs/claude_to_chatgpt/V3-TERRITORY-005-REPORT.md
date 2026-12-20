# V3-TERRITORY-005 — Completion report

**Task ID:** V3-TERRITORY-005
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-20

## Interpretation notes

- Deviation 1 (scope of "complete"): the territory is enforced at the central loader boundary only. Direct readers that do not use the loader remain (listed below). Full global-invariant enforcement is **NOT CLAIMED**.
- Deviation 2: the pre-existing tests `registry/test_loader_guard.py` and `data_contract/test_access_policy.py` cannot run as published (sanitized placeholder paths, missing `registry/hypotheses.jsonl` fixture). They were not changed. `test_access_policy.py` was run: 31 passed, 1 failed with `FileNotFoundError` on the placeholder `<V3_REPO>/registry/hypotheses.jsonl` (a failure that does not involve the territory code). `test_loader_guard.py` was **NOT RUN**.
- Reading taken: the module is named `observation_territory.py` (not `territory.py`) to avoid colliding with the V2 module of that name. The manifest path is `data_contract/observation_territory_v1.json`.
- Starting head: the branch head on the remote and locally was `c239381491c910058324a737237a4e9263c242d4` at the time of writing; source blobs matched the task (S5 `0769a811999064836c016b6973a770dd09ddc975`, S6 `81df309584e7f62fcd201c6ce8505df948d4d689`).

## Changes made

1. **Manifest** `data_contract/observation_territory_v1.json`: exactly the 910 `BASEUSDT` symbols, sorted (ascending code point), plus `symbol_count`, `symbols_sha256`, decision refs (DL-018, DL-019), membership rule (archive presence), population scope, the statement that `family_v1` (655) is a subset and does not gate membership, the availability note, classification date 2026-12-06, and provenance (S5 and S6 blob SHAs). Per-symbol class or status data is not stored.
2. **Authority** `data_contract/observation_territory.py`:
   - `get_observation_territory()` takes no parameters and no environment override. It returns a cached `frozenset` of 910 symbols.
   - The load is strict: duplicate JSON keys and NaN are rejected, and so are unsorted or duplicate symbols, non-canonical spellings, a wrong format tag, a wrong count, a hash mismatch, and a hash that differs from the constant pinned in code (`PINNED_SYMBOLS_SHA256`). A tampered manifest therefore fails explicitly; it cannot fall back.
   - `canonicalize(symbol, allow_legacy=False)` is the one spelling boundary. It accepts `BASEUSDT`; with `allow_legacy=True` it also maps the exact form `BASE_USDT` to `BASEUSDT`. It rejects everything else (non-str, empty, whitespace, `/`, missing `USDT`, double underscore, suffixes such as `_250328`, other quotes).
   - `require_in_territory(symbols)` raises `TerritoryError` naming every outside symbol. It never intersects or drops.
3. **Loader** `data_contract/loader.py`:
   - `load`, `load_funding`, `load_premium`: the territory check runs first, before the month/holdout check and before any file access. Canonical symbols only (legacy `BTC_USDT` is rejected there).
   - `load_quotes`: after the existing purpose/day guard, the territory check runs before any file access. `symbols=None` means the whole territory (not all symbols on disk). An explicit list is canonicalized (legacy `BASE_USDT` accepted here and only here) and must be wholly inside the territory. A bare string, an empty list or a non-iterable is rejected as malformed.
   - Rows of other symbols found inside the quote files are excluded and counted in the log field `rows_outside_territory`. Returned frames keep the on-disk symbol spelling. When `columns` omits `symbol`, it is read for filtering and dropped again.
   - Denials go through the existing `_deny` (logged with `allowed: false` and a `TERRITORY:` reason, then `SystemExit`). The holdout, registration, hash, allowed-month, purpose, quote-holdout and logging code is unchanged. The path constants `V`, `VF`, `VP`, `QUOTES` still hold their sanitized placeholders.
4. **Tests** `data_contract/test_observation_territory.py`: 38 synthetic tests using temporary directories only; no real market or holdout data, no network.

## Changed file paths

```
M  data_contract/loader.py
A  data_contract/observation_territory.py
A  data_contract/observation_territory_v1.json
A  data_contract/test_observation_territory.py
A  handoffs/claude_to_chatgpt/V3-TERRITORY-005-REPORT.md   (this report; separate commit)
```

No historical, result, `history/`, `registry/` or earlier handoff file was changed.

## Commit SHA

- Source commit: `65e27d3dfcbec19e3cd43b4842d3f98c01d1b292` (parent `c239381491c910058324a737237a4e9263c242d4`).
- This report is committed separately after the source commit, so it cannot contain its own commit SHA; read it from the branch.

## Tests and their actual results

| Command | Result |
|---|---|
| `python3 -m pytest -q -p no:cacheprovider data_contract/test_observation_territory.py` | `38 passed` |
| Same suite against a temporary copy of `data_contract/` with the three `_terr_symbol` calls removed from `load`/`load_funding`/`load_premium` (mutation check, copy deleted from the repo scope) | `12 failed, 26 passed` — the tests detect missing enforcement |
| `python3 -m pytest -q -p no:cacheprovider data_contract/test_access_policy.py` | `31 passed, 1 failed` (`FileNotFoundError`, placeholder `<V3_REPO>/registry/hypotheses.jsonl`; pre-existing, unrelated to territory) |
| `registry/test_loader_guard.py` | NOT RUN (placeholder paths) |

Coverage of the new suite:

- **Membership:** the manifest equals the S5 set and the S6 set (910 each); the pin matches; `family_v1` is 655 and a strict subset; all 255 non-family symbols are members; the 4 delisted, the 3 name-excluded and the 137 SETTLING symbols are members.
- **Immutability:** the output is a `frozenset`, `add` and `discard` raise, and the object is cached.
- **Integrity:** nine manifest tamper variants, a missing file, a non-UTF-8 file and a duplicate JSON key all fail with `TerritoryError`.
- **Canonicalization:** an accept/reject table, and legacy spelling accepted only with `allow_legacy=True`.
- **Loaders:**
  - members are read and logged;
  - out-of-territory and malformed symbols are denied before any file access, proven by monkeypatching file opening and globbing to fail;
  - a registered holdout hypothesis does not bypass the territory;
  - `symbols=None` returns only territory rows and counts the rest;
  - explicit canonical and legacy requests work, and bad requests are denied before reading;
  - a manifest failure denies and does not fall back.
- **Preserved guards:** holdout months without a hypothesis id, unregistered ids, allowed-month mismatch, file-hash mismatch, quote purpose, quote-holdout days, the month-only check functions, and the log fields (`ts`, `user`, `script_sha256`) are all exercised.

## Evidence

- Manifest `symbols_sha256` = `18f563d47cea424247c76f37ef38f83360c387bc32868501455d1f56f68f7b84` (SHA-256 of the sorted symbols joined by `\n` plus a trailing newline), the same value as the pin in code. `symbol_count` = 910.
- `loader.py` SHA-256: before `ecaeccbdf5d84a0cabf2ca1b5801fa523efd317b7287e7afe962db162e54f469`, after `d01e8d64333186d09ae0431406a9a9a5d568e4ed470ce66bae3229bb9f74ca60`.
- Diff scan (`git diff --cached`) for local paths, addresses, account names and secret-like strings: no match except unified-diff markers and the `@pytest` decorator. No protected path (`history/`, `handoffs/`, `registry/`) is in the source commit.

## Enforcement points

`loader.load`, `loader.load_funding`, `loader.load_premium` and `loader.load_quotes`, via `observation_territory.get_observation_territory()`. The legacy-spelling boundary is `loader.load_quotes` only.

## Remaining bypasses (full enforcement NOT CLAIMED)

Classification is from `V3-TERRITORY-003-REPORT-appendix-A-read-paths.md`. Nothing here was changed, and no script was inspected beyond that appendix in this task.

- **Raw quote readers outside the loader:** `exec1.py`, `exec1_report.py`, `a1_2_measure.py`, `a1_2_loader_equivalence.py` and several audits.
- **Direct Vision-archive reader and symbol discovery by globbing:** `protocols/exp0001_common.py` (used by `exp0001_events`, `exp0001_g_selection`, `exp0001_power_table`, `exp0001_independent_check`). It is a second unguarded loader.
- **Raw funding reader:** `volpkg_report.py`.
- **Month-guard-only callers:** `funding_contract.py` and `prem_contract.py` check months, not symbols.
- **Archive and symbol discovery and downloaders:** `build_symbol_month_contract.py`, `collectors/vision_inventory.py` and the downloaders. By nature they enumerate beyond the territory.
- **Network and metadata scripts without any guard:** `funding_vision_completeness.py`, `funding_extra_checks.py`.
- **V2-era feature-store readers:** `a1_0_*`, `a1_2_*`, `a2_0_*` and four audits. Whether these are active or retired remains **OPEN** (Owner-reserved decision #19) and is not decided here.
- **Lineage caution:** several of the scripts above were already executed, and their results record `script_sha256`. Editing them would change lineage, so they were left alone. Whether any recorded result references the sha of `loader.py` itself is **NOT VERIFIED** (the log records the caller script's hash); the loader file changed as shown above.

## Discovered defects

- The existing loader tests cannot run as published (placeholders, missing fixture); this predates the task and is unchanged.
- The module-level path constants in `loader.py` are placeholders, so the loader cannot read real data from this published copy without local configuration; tests therefore monkeypatch them.

## Outstanding risks

- The territory covers only the loader path. Any caller that reads data directly can still leave it (see above); a policy or a check that forbids those readers is a separate, Owner-reserved decision.
- **NOT VERIFIED:** the content and hash of the 2026-12-06 exchangeInfo snapshot (the name in S5 is only a stamp). The S6 values are the published `.CHECKSUM` sidecar values; archive bytes were not recomputed.
- The set is a dated, frozen population. New listings, status changes, later months and other quote populations do not enter it automatically; a successor must be a versioned set with preserved lineage.
- Membership does not guarantee that any primitive is available for a symbol.
- Dropping out-of-territory rows from quote files is logged only as a count (`rows_outside_territory`), not as a list.
- The manifest is public and its integrity relies on the in-code pin; changing the set requires changing both, which is visible in review.

## Recommended next step

ChatGPT's independent review of this change. After it, an Owner decision on how to deal with the remaining direct readers (starting with `protocols/exp0001_common.py` and decision #19 on the V2-era feature-store readers) is the highest-value follow-up; no implementation was started beyond this task.
