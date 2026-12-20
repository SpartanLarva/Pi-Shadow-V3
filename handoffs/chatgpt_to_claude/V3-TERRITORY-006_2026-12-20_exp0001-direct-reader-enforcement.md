# V3-TERRITORY-006 — Route the EXP-0001 direct reader through the global territory authority

**Task ID:** V3-TERRITORY-006  
**Date issued:** 2026-12-20  
**Priority:** P0  
**Authorization:** DL-017 and DL-018, with the verified 910-member basis under DL-019 and V3-TERRITORY-004. Non-production `development/v3-build` only.

## Objective

Remove the confirmed EXP-0001 direct Vision-archive bypass by making `protocols/exp0001_common.py` obtain its symbol scope from `get_observation_territory()` and read market data through the existing `data_contract/loader.py` boundary. Preserve the existing EXP-0001 data-frame semantics and all historical result artefacts.

## Verified context

The independent V3-TERRITORY-005 review confirmed:

- `protocols/exp0001_common.py` currently discovers symbols by globbing Vision ZIP files and reads them directly with `zipfile.ZipFile`.
- It is imported by `exp0001_events.py`, `exp0001_g_selection.py`, `exp0001_power_table.py` and `exp0001_independent_check.py`.
- The module does not use the global territory authority or central loader.
- V3-TERRITORY-005 established `data_contract.observation_territory.get_observation_territory()` as the sole membership authority and added symbol checks to the central loader.
- The existing EXP-0001 code uses the same Vision 5m data-root placeholder as the central loader. Its persisted historical results must remain unchanged.

## Required work

1. Recheck the live `development/v3-build` HEAD and the exact source blobs before writing. Stop if the branch moved unexpectedly or concurrent changes affect the target paths.
2. Inspect `exp0001_common.py` and all four callers listed above, including their imports, symbol enumeration and expected returned DataFrame columns/order/derived fields.
3. Replace `symbols()` directory discovery with a deterministic view of the sole authority (for example, a sorted list derived from `get_observation_territory()`). Do not copy or hard-code the 910-symbol set.
4. Replace direct ZIP/file reads in `exp0001_common.load()` with calls to the existing central loader. Preserve the current public wrapper interface and all observable semantics required by its callers, including:
   - accepted symbol/month arguments;
   - sorted, de-duplicated `open_time` rows;
   - the existing selected columns and `source='vision'` field;
   - `None` behaviour when no rows are available.
5. Keep the existing loader's holdout, registration, hash, allowed-month, logging and territory guards. Do not duplicate those checks in a second authority.
6. Add focused synthetic tests using temporary directories only. Tests must prove:
   - `symbols()` returns exactly the authority's members in deterministic order and never derives membership from disk;
   - an out-of-territory symbol is rejected before market-data file access;
   - a member is loaded through the central loader and the wrapper's expected DataFrame semantics are preserved;
   - the wrapper does not bypass the central holdout guard.
7. Perform a bounded provenance search for the old and new `loader.py` SHA-256 values recorded in V3-TERRITORY-005:
   - before: `ecaeccbdf5d84a0cabf2ca1b5801fa523efd317b7287e7afe962db162e54f469`
   - after: `d01e8d64333186d09ae0431406a9a9a5d568e4ed470ce66bae3229bb9f74ca60`
   
   Search the committed repository's persisted result metadata and relevant provenance/runinfo records without opening raw market data, holdout data or external volumes. State the exact paths/scope searched and the result. If the search cannot be exhaustive from published repository evidence, say **NOT VERIFIED**; do not claim no references based on a partial search.
8. Review the complete diff for scope and public-repository compliance. Do not rewrite or regenerate any historical result, protocol outcome, report or evidence file.

## Restrictions

- Work only in `development/v3-build`, non-production.
- Do not access Lab, Production, raw/holdout data, feature-store volumes, services, databases, private/external trees or V2 source.
- Do not modify the 910-symbol manifest, the authority implementation or central loader unless a concrete defect blocks this task; if one is found, stop and report it rather than expanding scope.
- Do not change any historical `protocols/results/` artefact.
- Do not change the V2-era feature-store readers or decide Owner decision #19.
- Do not claim complete global-territory enforcement; other direct readers remain outside this task.
- No deployment or production-affecting action.

## Expected deliverables

- Minimal change to `protocols/exp0001_common.py` routing both symbol scope and market-data reads through the existing authority/loader.
- Focused synthetic tests and actual test output.
- Channel B report `handoffs/claude_to_chatgpt/V3-TERRITORY-006-REPORT.md` containing changed paths, commit, tests actually run, exact provenance-search scope/results, remaining direct readers and risks.
- Preserve all historical result artefacts and the unresolved Owner decision #19.

## Acceptance criteria

1. EXP-0001 symbol discovery is derived only from `get_observation_territory()`; no directory glob can expand its symbol set.
2. EXP-0001 market-data reads go through the existing central loader; no direct Vision ZIP read remains in `exp0001_common.py`.
3. Existing wrapper behaviour expected by all four callers is preserved and covered by synthetic tests.
4. Out-of-territory and holdout restrictions are enforced by the central loader before data reads.
5. No historical results or other evidence artefacts are modified.
6. The loader-hash provenance search is documented with an explicit scope; unverified coverage remains marked **NOT VERIFIED**.
7. Other direct readers and Owner decision #19 remain open; no claim of full global-invariant enforcement is made.
8. The complete diff passes public-repository and scope review.
