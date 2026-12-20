# REPO-IMPORT-001 — Independent Review of the First Chat Source

**Review date:** 2026-12-20
**Source:** Owner-identified `New Text Document.md`
**Source SHA-256:** `7a0e55a79188d0386e3958e755ee2cb9589d4748b6f9c27e6fd2b8e4812daa86`
**Source size:** 1,031,075 bytes
**Review status:** COMPLETE — selective V3 relevance assessed; no source material imported or adopted.

## 1. Method and integrity

The mounted source was read without modification. Its SHA-256 and byte size were computed and matched the excluded-source entry in `history/PROVENANCE_REGISTER.md`. The text contains 15,439 lines. The full text was loaded for structural and lexical review; section headings, all occurrences of collector-related terms, V2/V3 references and selected surrounding passages were inspected. This was a targeted relevance review, not a line-by-line editorial review.

Integrity result: **MATCH** against the historical register. No source copy was written into the repository.

## 2. What the conversation establishes

The opening exchange identifies the original project intent: build Pi Shadow V3 as a new laboratory rather than continue or refactor V2. The early proposal explicitly rejects V2 compatibility, inherited schemas, queues/lifecycle, DSL implementation, Factory, strategy/N5 implementation, candidate pipeline and dashboard/API as things to copy automatically. It says even successful V2 solutions must be evaluated anew.

The initial V3 backbone proposal groups the system into nine functional areas, beginning with Market Data and its collectors/data quality responsibilities. Its initial logical collector catalogue includes:
- D01 — Market Collector: OHLCV and market streams.
- D02 — Derivatives Collector: open interest, funding and long/short.
- D03 — Liquidity Collector: liquidations, trades and whale activity.
- D04 — Data Quality Monitor: gaps, duplicates and freshness.

These are historical logical proposals, not evidence that these exact workers, services or implementations were approved or implemented.

Later passages discuss historical V2 services and distinguish them from V3 repository components. They mention V2 collector services and, separately, V3 collector paths. These are assertions made in the conversation at that time; they do not prove the current source, integrity, runtime status or migration suitability of any collector.

The conversation also raises useful data-acquisition and evidence questions:
- distinguish event time, exchange time, received time and availability time;
- do not assume an event timestamp proves when data became available to research;
- record actual coverage, gaps, freshness, completeness and lineage;
- distinguish measured execution-cost data from assumed values;
- treat collector output and research evidence as separate concerns.

The later historical read-only audit discussion reports limitations in timestamp and availability evidence for several old data sources. Those findings are dated historical observations, not current-state evidence and must not be reused as present facts without fresh verification.

## 3. Selective V3 relevance under current decisions

**Potentially reusable knowledge (principles only):**
1. Market-data acquisition is a distinct responsibility from downstream research and economic selection.
2. Collector outputs require explicit source/time semantics, coverage and quality evidence.
3. Event time must not be silently treated as received or availability time.
4. Gaps, duplicates, freshness and completeness should be observable.
5. Data lineage and measured-versus-assumed distinctions must be preserved.

These principles are consistent with the current V3 evidence discipline, but this review does not create or amend architecture or policy decisions.

**Not eligible for carry-forward from this source:**
- V2 worker/process topology, queues, database schema, DSL, Factory, strategy/N5, candidate pipeline or dashboard/API.
- V2 readers, feature-store readers, downstream workers or other runtime components.
- Any old service ownership, systemd arrangement, permissions, broker, ledger or access-control implementation described in the conversation.
- Any collector implementation merely named or discussed here, absent direct source and behaviour evidence.

Under [DL-020](../DECISION_LOG.md), only a V2-derived collector may be considered for selective migration after its exact source is located, reviewed, adapted to V3 and independently verified. This conversation alone does not identify a source-code artifact with sufficient provenance to qualify any collector for migration.

## 4. Decision

The first-chat source is useful as historical context for the original V3 intent and data-collection concerns. It is **not** an architecture specification, implementation record, approval, or evidence of current Lab state.

No code, worker, service, schema, process, policy or historical decision is adopted from it. The only carry-forward is the bounded set of general data-collection and data-quality considerations above, subject to current V3 decisions and direct evidence.

**Disposition:** REVIEWED — retain as historical source; no import, migration or architecture change.

## 5. Remaining work in NEXT_ACTIONS item #7

This review closes only the first-chat review subpart. The four ZIP packages, ten conflict entries across five manifests, two missing references, Owner-held computer-copy stage if needed, and DL-024 bounded security/publication review remain pending. See [REPO-IMPORT-001-RECOVERY-01](../handoffs/chatgpt_to_claude/REPO-IMPORT-001-RECOVERY-01_2026-12-20_historical-source-and-manifest-evidence-recovery.md) for the authorized Lab-first read-only task.
