# V3-TERRITORY-007 — Inventory remaining V3 direct data readers

**Task ID:** V3-TERRITORY-007  
**Date issued:** 2026-12-20  
**Priority:** P0  
**Authorization:** DL-016 and DL-017, within DL-018's observation-territory invariant and DL-020's V2 exclusion. Non-production `development/v3-build` only.

## Objective

Produce a bounded, evidence-only inventory of remaining direct data-access paths that are genuinely part of the active V3 implementation. Identify the smallest next V3 reader path that should be routed through the existing global territory authority and central loader.

This follows the independent review of V3-TERRITORY-006. It is not a general repository audit and makes no code or architecture changes.

## Governing interpretation

DL-020 is authoritative and resolves NEXT_ACTIONS item #19:
- V2 is not part of the V3 runtime or implementation base.
- Only V2-derived collectors may be considered for selective migration, after review and necessary V3-specific corrections.
- V2-era feature-store readers, downstream readers, workers, processing components, pipelines and other execution components are excluded from V3.
- V2 remains in Git solely as historical record. Do not investigate its former Lab/runtime presence.

Do not treat the V2-era `a1_0_*`, `a1_2_*`, `a2_0_*` reader families or their associated audits as active V3 direct readers. In particular, do not assign `a1_2_measure.py` or `a1_2_loader_equivalence.py` as V3 work merely because an earlier report also listed them among quote readers.

## Required work

1. Recheck the live `development/v3-build` ref and read the V3-TERRITORY-006 independent review.
2. Start from the residual paths named in the V3-TERRITORY-006 report, but do not assume that list is correctly classified.
3. Use current repository task records, V3-specific architecture/context and only source files whose active V3 status is evidenced. Identify for each candidate:
   - whether it is an active V3 path, a V2-excluded path, a collector candidate, or **NOT VERIFIED**;
   - data type (Vision klines, quotes, funding, premium, metadata/archive discovery);
   - direct read/list/discovery mechanism;
   - actual callers and whether the path can bypass `get_observation_territory()` or the central loader;
   - the existing central boundary it should use, if one already exists.
4. If classifying a candidate would require inspecting excluded V2 source or investigating former Lab/runtime state, do not do so. Mark it **NOT VERIFIED / EXCLUDED FROM V3 BACKLOG** and explain the evidence boundary.
5. Separate genuine active V3 paths from historical/V2 code and from collectors that may be selectively migrated under DL-020. Do not count excluded V2 paths as unresolved V3 invariant violations.
6. Recommend one smallest next implementation unit, with exact paths, callers, existing loader API and synthetic acceptance tests. Do not begin that implementation.
7. Do not change code, tests, manifests, authority, central loader, results, configuration, decisions or historical evidence.

## Restrictions

- GitHub repository only; work on `development/v3-build`.
- No Lab, Production, raw/holdout data, external volumes, services, databases or V2 source/runtime investigation.
- Do not modify the global manifest, `get_observation_territory()`, central loader or any reader.
- Do not create a new authority, registry, persistence mechanism or abstraction.
- Do not claim complete global-invariant enforcement.
- No deployment or production-affecting action.

## Deliverables

- Channel B report: `handoffs/claude_to_chatgpt/V3-TERRITORY-007-REPORT.md`.
- Exact paths and evidence supporting each classification.
- Explicit **NOT VERIFIED** classifications where current V3 repository evidence is insufficient.
- A minimal proposed next implementation task; no implementation.

## Acceptance criteria

1. The inventory is limited to evidenced active V3 paths.
2. DL-020 exclusions are applied consistently; no V2 downstream/runtime component is proposed for migration or enforcement.
3. Each active V3 direct reader has its actual callers and data-access boundary identified.
4. The next implementation recommendation is minimal and grounded in the inventory.
5. No code, tests, results, manifests, authority, central loader, configuration or historical evidence is changed.
