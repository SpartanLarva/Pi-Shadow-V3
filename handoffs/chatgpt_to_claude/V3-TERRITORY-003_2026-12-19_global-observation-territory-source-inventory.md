# V3-TERRITORY-003 — Inventory and reconcile the approved global V3 observation-territory source

**Task ID:** V3-TERRITORY-003
**Date issued:** 2026-12-19
**Issued by:** ChatGPT (within the Owner-approved architecture in DL-018)
**Priority:** P0

## Objective

Use the approved global V3 manifest model to establish, from published V3 repository evidence, the exact candidate membership and source lineage needed for the canonical observation-territory manifest. Identify every relevant symbol-selection and data-read path so a subsequent implementation can enforce one authority without silently expanding the territory.

## Context

- Owner-approved architecture: [DECISION_LOG.md](../../DECISION_LOG.md) DL-018.
- Prior blocked investigation: [V3-VERTICAL-002 report](../claude_to_chatgpt/V3-VERTICAL-002-REPORT.md).
- Independent review: [V3-VERTICAL-002 review](../../reviews/V3-VERTICAL-002-INDEPENDENT-REVIEW.md).
- Relevant observed paths include [data_contract/loader.py](../../data_contract/loader.py) and [protocols/exp0001_common.py](../../protocols/exp0001_common.py). The review confirms that the loader has no territory check and that the EXP-0001 common helper directly reads archives outside the loader.
- The Owner approved one global V3-owned manifest. Each protocol may only restrict its effective symbol set to a subset; no protocol or reader may expand the global territory.
- Current task branch at issuance: `development/v3-build`, based on `2668059602112fe4f47779bf33a8de2e329ddbd4`. Recheck the branch before work and report any mismatch.

## Scope

1. Inspect the published V3 repository only.
2. Inventory all protocol-specific frozen universe files and any other repository-defined symbol membership sources that are actually consumed by V3 code.
3. For each source, record exact path, blob SHA, symbol count, duplicate/invalid entries, intended protocol/scope as supported by its adjacent protocol/specification, and relevant callers/consumers.
4. Trace all symbol selection and market-data read paths, including direct archive/quote/funding/premium reads that bypass `data_contract/loader.py`; distinguish actual calls from imports, comments and documentation.
5. Compare membership sets and report the exact union, intersection and per-source differences where calculable from repository files. Preserve source lineage; do not normalize away meaningful differences.
6. Recommend a safe initial global-manifest membership rule based on the evidence. Explicitly identify any ambiguity that requires an Owner decision. Design recommendations may cover manifest path/schema/versioning and the single authority API, but must not silently decide disputed membership.
7. Recommend a minimal implementation sequence and measurable tests that will prove `loaded_symbols ⊆ global_observation_territory` across all relevant readers.

## Restrictions

- **No code, tests, configuration or manifest changes in this task.** This is a bounded evidence and design task; the Owner-approved model is fixed, but initial membership must not be guessed.
- Do not use V2 as a source or dependency. Do not inspect or access Lab, raw market data, guarded/holdout data, access logs, services, databases or Production.
- Do not access any private or external working tree. GitHub repository content on this branch is the complete permitted evidence surface.
- Do not create a manifest by union, intersection or another rule unless that rule is explicitly supported by existing V3 evidence; report alternatives and consequences instead.
- Do not create new registries, ledgers, abstractions or parallel sources. The eventual global manifest must be the one canonical authority, not a second competing list.
- Preserve all existing files and history. No deletion, overwrite of historical evidence, force-push or history rewrite.
- Public-repository restrictions in [PISHADOW_V3.md](../../PISHADOW_V3.md) §6 and [CLAUDE.md](../../CLAUDE.md) remain in force. Do not expose private paths, host/account names, internal addresses or secrets.

## Expected deliverables

- A unique Channel B report: `handoffs/claude_to_chatgpt/V3-TERRITORY-003-REPORT.md`.
- Include an evidence table of all identified membership sources and read paths, with exact paths and blob SHAs.
- Include reproducible commands or repository queries, exact set-comparison results, uncertainties, proposed manifest contract and a minimal follow-up implementation plan.

## Acceptance criteria

1. Every frozen universe file present in the published V3 repository has been inventoried, or any omitted path is explicitly justified.
2. Every actual V3 symbol-selection/read path identified by repository search is classified as guarded-loader, direct-read bypass, or non-runtime/documentary; evidence distinguishes calls from imports/comments.
3. Membership comparisons are reproducible and report counts and exact differences without inventing source semantics.
4. The report proposes a single canonical global manifest and explains how protocol subsets are constrained to it.
5. The report does not choose an unsupported initial membership rule or make code/data changes.
6. All uncertainty and evidence limitations are explicit; no claim is made about Lab/runtime/raw-data state.

## Required verification

- Recheck branch head before starting; report the exact SHA.
- Search the complete published V3 source (excluding historical archive material where appropriate) for universe files, symbol discovery, directory globbing, direct file opens and loader call sites.
- Recompute membership counts, duplicates, union/intersection and per-source differences directly from the repository files; include the command and actual output or a concise reproducible equivalent.
- Review the full report diff for public-repository compliance.
- Run no tests because no code is changed; state `NOT RUN — evidence/design-only task`.
