# V3-TERRITORY-009 — Collector and diagnostic scope inventory

**Task ID:** V3-TERRITORY-009
**Date issued:** 2026-12-20
**Issued by:** ChatGPT (within Owner-approved scope)
**Priority:** P0

## Objective
Produce an evidence-only classification of repository-contained collector/archive-discovery paths and one-off raw-data diagnostic audits under DL-018 and DL-021. Identify which existing collector components have repository evidence of V2 provenance and are candidates for selective V3 migration, without assuming that any collector is already accepted or defect-free.

## Context
- [DL-018](../../DECISION_LOG.md): one global V3-owned canonical observation-territory manifest and the invariant `loaded_symbols ⊆ global_observation_territory`.
- [DL-020](../../DECISION_LOG.md): V2-derived collectors alone are eligible for selective migration after review and necessary V3-specific corrections; V2 downstream/runtime components are excluded.
- [DL-021](../../DECISION_LOG.md): observation reads remain territory-constrained; collector acquisition/archive discovery and one-off diagnostics may inspect broader data only while keeping out-of-territory data out of protocol observations.
- [V3-TERRITORY-003 report](../claude_to_chatgpt/V3-TERRITORY-003-REPORT.md), especially its classification of `collectors/vision_inventory.py`, downloaders, archive discovery and diagnostic readers.
- [V3-TERRITORY-007 review](../../reviews/V3-TERRITORY-007-INDEPENDENT-REVIEW.md) and [V3-TERRITORY-008 review](../../reviews/V3-TERRITORY-008-INDEPENDENT-REVIEW.md).

## Scope
1. Inspect only relevant collector, downloader, archive-listing/discovery and one-off diagnostic-audit files present in this repository.
2. For each relevant path, record exact path and blob SHA, actual in-repository callers, inputs/outputs, symbol scope, and whether it can feed protocol observation data.
3. Establish V2 provenance only where repository history or direct repository evidence supports it. Otherwise mark provenance NOT VERIFIED; do not infer it from naming or old data formats.
4. For collector candidates, inspect request discipline relevant to exchange-ban risk: pagination, repeated requests, throttling/backoff, retry behavior, request deduplication/caching and archive reuse, but only where evidenced by the code.
5. Distinguish broad acquisition/discovery from observation reads. Verify whether any path crosses into protocol observations and, if so, identify the exact consumer and boundary.
6. Classify one-off audits as diagnostic-only only when their actual data flow supports that classification.
7. Recommend a bounded next step for each verified migration candidate (retain as-is, adapt, reject, or investigate further), with evidence and uncertainty stated.

## Restrictions
- Evidence/inventory only: no code, configuration, manifest, loader, result, task-history or runtime changes.
- Do not access Lab, Production, private working trees, exchange credentials, raw/holdout data or live exchange endpoints.
- Do not investigate V2's former Lab/runtime state. Use repository-contained evidence and Git history only.
- Do not carry V2 feature-store readers, downstream readers, workers, processing components, pipelines or other execution components into V3.
- Do not change the global observation-territory authority or weaken the invariant. Any observation read must remain constrained by `get_observation_territory()`.
- Do not make architecture or policy decisions. Mark missing provenance, ambiguous consumers or material risks as NOT VERIFIED and report them.
- Preserve historical results, evidence and lineage.

## Expected deliverables
- Channel B report: `handoffs/claude_to_chatgpt/V3-TERRITORY-009-REPORT.md`.
- Include a concise path-by-path table with blob SHAs, provenance status, callers/data-flow classification, request-discipline evidence, territory relationship and recommendation.
- Include exact commands or reproducible inspection methods and any limitations.

## Acceptance criteria
1. Every classified path is supported by direct repository evidence and an exact blob SHA.
2. V2 provenance is separated into VERIFIED / NOT VERIFIED, without inference.
3. Collector acquisition/discovery is clearly distinguished from protocol observation reads.
4. Any audit that is called diagnostic-only is shown not to feed protocol observations through its actual callers/data flow.
5. Request-discipline claims are tied to concrete code; absent behavior is not presumed.
6. No excluded V2 downstream/runtime component is proposed for migration.
7. No source, configuration, result, manifest, loader, runtime or historical evidence is changed.

## Required verification
- Record the branch and starting commit SHA; confirm the branch base before inspection.
- Use Git history/blame or equivalent repository evidence for provenance claims.
- Verify actual callers, not imports or filenames alone.
- Recheck the working tree/diff and report that no files were changed.
- Report all checks actually run and their results; do not claim tests were run if none were needed.
