# V3-TERRITORY-005 — Implement the membership-only global territory authority

**Task ID:** V3-TERRITORY-005  
**Date issued:** 2026-12-20  
**Priority:** P0  
**Authorization:** DL-017, DL-018 and DL-019, within their stated non-production boundaries.

## Objective

Create the minimal canonical V3 global observation-territory manifest from the independently reviewed 910-symbol membership set, expose it through the sole authority `get_observation_territory()`, and enforce membership at the existing central data-loader boundary without changing the research family or historical evidence.

## Accepted membership basis

Use exactly the 910 unique symbols in `data_contract/symbol_classification_20261206.csv` (blob `0769a811999064836c016b6973a770dd09ddc975`), cross-checked against the Vision symbol-month contract `data_contract/vision_symbol_month_contract_v1_1_20261206.csv` (blob `81df309584e7f62fcd201c6ce8505df948d4d689`).

The membership semantics are fixed:
- Historical population: USDT-quoted USD-M symbols with at least one Vision monthly 5m archive in 2026-01…2026-11, from the archive inventory used for 2026-12-05.
- Classification date: 2026-12-06.
- This is a dated, frozen archive-backed population, **not** a claim to include every instrument V3 could ever observe.
- Include all 910 by archive-presence rule, including the 4 manually classified delisted symbols, the 137 symbols marked SETTLING in the 2026-12-06 classification, and PAXGUSDT/XAUTUSDT/USDCUSDT.
- `family_v1` (655) remains a statistical/multiple-testing family and protocol subset only. It must not gate global membership.
- Membership does not guarantee availability of any specific primitive.

Provenance must state:
- S5 and S6 source blob SHAs above.
- The 2026-12-06 exchangeInfo snapshot content and hash are **NOT VERIFIED**; its filename in S5 is only a stamp.
- S6 records published `.CHECKSUM` sidecar values; archive-byte SHA-256 values were not independently recomputed from repository-held archive bytes.
- New listings, later status changes, later months and other quote populations do not change this frozen set automatically. Any successor membership must be a versioned set with preserved lineage.

## Required work

1. Recheck the target branch head and relevant source blobs before writing. Do not overwrite concurrent work.
2. Inspect existing `data_contract` conventions and choose the smallest appropriate manifest path/schema within that existing boundary. Do not add a new registry, service, layer or parallel source of truth.
3. Implement the manifest with exactly the 910 canonical `BASEUSDT` symbols, sorted deterministically, and the provenance/scope metadata above. Do not use class/status fields to decide membership.
4. Implement `get_observation_territory()` as the sole authority, returning an immutable membership set. Do not duplicate or hard-code the set in callers.
5. Enforce membership in the existing central loaders:
   - `load`, `load_funding`, and `load_premium`: reject a requested symbol outside the territory before reading data.
   - `load_quotes`: explicit symbol requests must be validated against the territory; `symbols=None` must mean all symbols in the territory, not all symbols found on disk.
   - Preserve the existing month/holdout, registration, purpose and logging behavior.
6. Canonicalize legacy quote symbol spelling (e.g. `BASE_USDT`) at one explicit loader boundary only. Reject malformed or unknown formats explicitly; do not silently drop out-of-territory symbols or silently intersect requested lists.
7. Add focused tests using temporary/synthetic fixtures only. Test membership inclusion/exclusion, immutable authority output, quote `symbols=None`, explicit quote requests, legacy symbol normalization, and preservation of existing holdout guards. Do not read real market data or holdout data.
8. Inspect direct readers identified by V3-TERRITORY-003. Do not assume a script is retired merely because it is historical. Do not change V2-era feature-store readers: their active/retired status remains Owner-reserved decision #19. Report which remaining direct readers prevent claiming complete territory enforcement.
9. Review the complete diff for scope, public-repository compliance, and preservation of historical files/results. No production, Lab or external data access.

## Restrictions

- Non-production V3 repository only, branch `development/v3-build`.
- No Lab, Production, raw/holdout data, feature-store volumes, services, databases, private/external trees or V2 source.
- No changes to historical universe/result files, protocol statistical membership, research outcomes or production configuration.
- No silent intersection, symbol expansion, normalization outside the single boundary, or fallback to filesystem-discovered symbols.
- No deployment or production-affecting action. Human Approval and `approve.py` remain the only production gate/approval component.

## Deliverables

- Manifest and `get_observation_territory()` implementation within the existing `data_contract` boundary.
- Focused synthetic tests and actual test output.
- Channel B report `handoffs/claude_to_chatgpt/V3-TERRITORY-005-REPORT.md` describing paths, exact membership count, enforcement points, remaining bypasses, tests, commit and risks.
- Preserve the V2-era reader question as unresolved; do not make that Owner decision.

## Acceptance criteria

1. Manifest contains exactly the reviewed 910 unique symbols and no other entries.
2. `family_v1` remains a subset of 655 and does not determine territory membership.
3. `get_observation_territory()` is the only membership authority.
4. Central loader requests cannot read symbols outside the territory; `symbols=None` cannot expand to all symbols on disk.
5. Existing holdout/registration/purpose/logging guards remain intact.
6. Unknown/malformed symbol formats and out-of-territory requests fail explicitly.
7. Tests use synthetic fixtures only and are actually run/reported.
8. Historical files/results remain unchanged; all residual direct-reader bypasses and the unresolved V2-era reader decision are explicitly reported.
9. Do not claim the entire global invariant is fully enforced while active direct readers remain unclassified or unconstrained.
