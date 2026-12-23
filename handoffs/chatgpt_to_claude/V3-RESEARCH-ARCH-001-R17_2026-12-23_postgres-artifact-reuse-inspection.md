# V3-RESEARCH-ARCH-001-R17 — V2 PostgreSQL and reusable artifact flow inspection

**Task ID:** V3-RESEARCH-ARCH-001-R17  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT (within Owner-approved non-production/read-only scope)  
**Priority:** P0

## Objective

Inspect the existing V2/Lab PostgreSQL and file-artifact workflow in read-only mode to establish how research state, computed intermediate outputs and reusable files were persisted and consumed across stages. Produce an evidence-backed migration/reuse map for the V3 Research State Store and artifact references, without migrating V2 readers, workers or downstream runtime components.

## Context

- Canonical V3 repository: `SpartanLarva/Pi-Shadow-V3`.
- DL-020 excludes V2-era feature-store readers and downstream/runtime components from V3; only reviewed/adapted collectors are eligible for migration.
- DL-027 defers collector migration until a concrete V3 dependency exists.
- DL-032 establishes a separate Research State Store for scientific cycle lineage; Ledger v3 remains the access/claim ledger.
- The Owner has now confirmed PostgreSQL as the intended concrete database direction, specifically because the previous design combined PostgreSQL with reusable file artifacts so later stages could consume existing computations without recalculating them.
- R16's SQLite recommendation is superseded by this Owner direction. This task validates the prior V2 pattern and identifies what should be reproduced conceptually in V3; it does not restore V2 architecture.
- The canonical V3 GitHub repository does not contain the V2 runtime/database implementation. Lab is the relevant evidence source for the read-only inspection. Do not treat GitHub documentation or memory as proof of current Lab state.

## Scope

Read-only inspection only:

1. Identify the V2 PostgreSQL databases/schemas/tables and their logical responsibilities, focusing on research metadata, feature/derived results, run state, artifact catalog/metadata and links between stages.
2. Identify file-based intermediate artifact formats and the logical storage/lookup mechanism used by downstream stages (for example, Feather/Parquet or other formats where actually present).
3. Trace at least one representative producer → persisted artifact → downstream consumer path, showing how the consumer reuses the existing output rather than recomputing it.
4. Identify how artifact identity, input/config version, code version, time range, completeness/status and content hash were represented, if present.
5. Distinguish PostgreSQL metadata/state from bulk file artifacts. Determine whether PostgreSQL stores file contents, paths/URIs, manifests, hashes or only metadata.
6. Identify the minimum reusable design principles for V3:
   - PostgreSQL as Research State Store for CYCLE/CELL/SPEC/ATTEMPT/OUTCOME and artifact metadata/lineage where justified;
   - files as immutable or versioned derived artifacts, referenced by stable identity and hash;
   - explicit compatibility/invalidation rules to prevent stale or semantically incompatible artifact reuse;
   - downstream consumers read an existing artifact when its full identity matches, otherwise recompute once and persist once.
7. Map which V2 components are excluded by DL-020 and must not be migrated, and which isolated concepts or collectors may be considered later under DL-027.
8. Compare observed V2 behavior with the current V3 R16 logical contract. Identify gaps and risks without designing new layers or expanding scope.

## Restrictions

- No writes to Lab, PostgreSQL, filesystem, services, queues, caches or runtime state. No schema changes, DDL, DML, migrations, restarts or configuration changes.
- Do not read raw market data, trade/position/account data, credentials, tokens, private keys or other secrets. Do not export table contents or large datasets.
- Database inspection must be metadata-only: catalog/schema definitions, column/index/constraint metadata, sanitized row counts only if already cheaply available and explicitly safe. No SELECT of business/market rows.
- File inspection must be metadata-only or inspect small sanitized manifests. Do not copy or publish actual V2 data/artifacts.
- Do not publish hostnames, account names, internal addresses, absolute/private paths, credentials, database connection strings or sensitive operational identifiers in the public repository. Use logical component names and sanitized relative labels. If a fact cannot be documented safely, report it as withheld and provide a safe evidence reference.
- Do not run collectors, workers, research jobs, backfills, replays, benchmarks or expensive scans.
- Do not migrate V2 feature-store readers, downstream readers, workers, runtime services or architecture into V3. V2 is evidence/lessons only, except reviewed/adapted collectors when a concrete V3 need exists.
- Do not modify the current V3 loader, territory authority, Ledger v3, registry/access policy, research source code or Production.
- Do not implement PostgreSQL schema, artifact catalog, storage client or any code.
- Do not infer a feature is reusable merely because a file exists. Verify producer and consumer, identity and compatibility semantics.
- Do not change DL-020, DL-027, DL-032 or any other Owner decision.

## Expected deliverables

1. `reviews/V3-RESEARCH-ARCH-001-R17-V2-POSTGRES-ARTIFACT-REUSE.md` — sanitized evidence report and V2-to-V3 reuse map.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R17-REPORT.md` — Channel B completion report using the existing template.

## Acceptance criteria

1. Report identifies the actual V2 PostgreSQL responsibilities from read-only evidence, or explicitly states which parts could not be verified.
2. Report distinguishes database metadata/state from file artifact contents and explains how references/identity are represented.
3. At least one real producer → artifact → consumer path is traced from source or safe runtime metadata, or the absence of such a verifiable path is stated.
4. Reuse semantics are explicit: what makes an artifact compatible, when it is reused, and what invalidates it. Do not invent missing semantics.
5. V2 readers/workers/downstream runtime components are not proposed for migration; DL-020 and DL-027 are preserved.
6. The V3 recommendation remains separate Research State Store (PostgreSQL direction) + separately managed derived artifacts, with Ledger v3 unchanged.
7. All public documentation is sanitized under PISHADOW_V3.md §6 and CLAUDE.md.
8. No Lab/DB/filesystem/runtime writes or prohibited data access occur.
9. Tests are NOT RUN unless a read-only metadata check is genuinely a test; report only commands and results actually performed.

## Required verification

- Record which V2 code locations and metadata surfaces were inspected, without publishing private paths or connection details.
- Identify the actual database engine/version only if safe and directly verified.
- Capture schema/table/column/index/constraint names only where safe to publish; otherwise use stable sanitized logical labels and explain the redaction.
- Trace a producer and consumer by exact code symbols or sanitized component identifiers.
- Verify artifact formats, file identity/version/hash fields, and lookup/reuse behavior from actual code/metadata.
- Confirm no write-capable operation was executed; list the read-only commands used.
- Compare findings with DL-020, DL-027, DL-032 and R16.
- State all unknowns and limitations.
- Recommend the next single V3 design action. Do not implement.
