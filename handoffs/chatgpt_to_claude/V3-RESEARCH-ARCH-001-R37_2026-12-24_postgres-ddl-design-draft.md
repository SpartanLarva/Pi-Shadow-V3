# V3-RESEARCH-ARCH-001-R37 — PostgreSQL Research State Store DDL draft

**Task ID:** V3-RESEARCH-ARCH-001-R37  
**Date issued:** 2026-12-24  
**Issued by:** ChatGPT (architectural integrator)  
**Priority:** P0

## Objective

Prepare a detailed, reviewable PostgreSQL 18 DDL design draft for the V3 Research State Store, translating the Owner-accepted logical contracts into candidate relations, exact SQL types, constraints, indexes, transition guards and transaction boundaries. This is a design artifact only: it must not be executed, connected to a database, deployed or treated as an approved migration.

## Context and governing sources

Read and apply only the source material needed for this task:

- `reviews/V3-RESEARCH-ARCH-001-R36-POSTGRES-JOURNAL-SCHEMA-DESIGN.md`, especially §§3–5, 8–12 and the Owner dispositions in §§13.7, 14.5 and 15.5.
- `reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md` — CYCLE/CELL/SPEC/ATTEMPT/OUTCOME records and cross-record invariants.
- `reviews/V3-RESEARCH-ARCH-001-R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md` — artifact identity, exact-match reuse, lifecycle, adoption, incremental seams, idempotency, conflict and redaction rules.
- `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md` — slot-level CONFLICT_HOLD, idempotency precedence, restore barrier, adoption provenance, conflict-release audit and single-host topology.
- `reviews/V3-RESEARCH-ARCH-001-R22-R1-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md` — external journal authority, checkpoint binding and recovery-selection boundary.
- `DECISION_LOG.md` DL-032 through DL-042, with particular attention to DL-033–DL-042.

Owner decisions now accepted:
- **DL-040 (D1):** cycle-bound research-execution ATTEMPT; nullable SPEC for pre-SPEC discovery and required SPEC for confirmation; one research execution may own zero or more artifact-production ATTEMPTs; each artifact-production ATTEMPT has exactly one research-execution parent; multi-input lineage uses `artifact_parent`; adoption provenance remains separate; each initial-slice SPEC has exactly one PROMOTED CELL parent, with at most one SPEC per PROMOTED CELL.
- **DL-041 (D2):** accepted logical event envelope and event-specific payload semantics for the four DL-037 successful-path journal events. Physical journal serialization/backend remains unselected.
- **DL-042 (D3):** fail-closed RECOVERY_HOLD, preserve journal and head unchanged, verified old-prefix recovery only, explicit audited new recovery epoch and stale-writer invalidation. Physical recovery-record representation remains unselected.

## Scope

1. Produce a relation map and a proposed PostgreSQL 18 DDL draft for the **Research State Store metadata only**.
2. Cover the research lifecycle:
   - CYCLE;
   - CELL;
   - SPEC;
   - research-execution ATTEMPT;
   - OUTCOME.
3. Cover artifact identity and publication:
   - artifact publication slot;
   - artifact-production ATTEMPT;
   - immutable artifact generation;
   - ordered/role-labelled `artifact_parent` lineage;
   - append-only generation transition history;
   - idempotency records;
   - conflict incident and append-only slot conflict/resolution history, including a release event that references the incident ID.
4. For every relation, specify candidate columns, PostgreSQL types, primary/foreign/unique/check constraints, indexes, nullability, and the invariants that cannot be enforced by declarative constraints alone.
5. Specify narrowly scoped trigger/function or transaction protocols where required for:
   - immutable records and append-only history;
   - terminal state transitions and fencing;
   - one active publication attempt/DRAFT per artifact key;
   - same-key/same-content idempotency and same-key/different-content CONFLICT_HOLD;
   - different idempotency keys converging on one active DRAFT or finalized generation;
   - orphan-payload adoption, proving the source generation was never FINALIZED and is neither QUARANTINED nor under CONFLICT_HOLD;
   - post-restore barrier and quarantine of missing/corrupt finalized references after both restore sides complete.
6. Include the short transaction boundaries for reserve, publish/finalize, conflict, adoption and restore reconciliation. No PostgreSQL transaction may remain open during external artifact file writes or backup operations.
7. Include an explicit traceability matrix mapping each proposed relation/constraint to its governing source section and decision.
8. Include a section listing all unresolved or provisional choices. Do not silently convert a candidate into an Owner-approved decision.

## Critical modelling constraints

- Keep research-execution ATTEMPT and artifact-production ATTEMPT as separate primary identities with the exact DL-040 cardinality. A research execution can have no SPEC for pre-SPEC discovery; confirmation requires a SPEC.
- Enforce one PROMOTED CELL per SPEC and at most one SPEC per PROMOTED CELL in the initial grammar. Preserve the same-cycle relationship.
- Keep computation origin, publication attempt, adoption source and multi-input artifact lineage distinct.
- Preserve the R18 artifact-generation state machine: DRAFT → FINALIZED, or pre-finalization QUARANTINED/INVALIDATED; a FINALIZED generation may receive exactly one irreversible terminal disposition: SUPERSEDED, INVALIDATED or QUARANTINED.
- Keep artifact publication-slot state separate: OPEN / CONFLICT_HOLD. A conflict release must be an append-only audited event referencing the incident ID; never model release as a bare unaudited state update.
- Store full canonical request identity as well as its digest so the R20 full-identity comparison is not reduced to hash-only equality. Keep output `content_digest` outside `artifact_key`; parent content digests are part of child identity.
- Preserve R18's versioned, per-artifact incremental seam/revision/tombstone contract. Do not invent a universal lookback or retention horizon.
- The exact external checkpoint journal remains outside PostgreSQL. Do **not** create PostgreSQL journal event tables or an authoritative checkpoint/recoverability projection. Do not make a PostgreSQL row sufficient for recovery selection.
- D2's logical journal envelope and D3's recovery-decision record are interface/authority contracts for the external journal. Their physical representation is not part of this PostgreSQL DDL draft.
- PostgreSQL stores metadata and references only; no bulk artifact payloads or raw market data.
- No access authority or observation-territory authority is added. Ledger v3 remains unchanged and `get_observation_territory()` remains the sole territory authority.
- Keep public-repository metadata sanitized: no credentials, private paths, host/account identifiers, raw values or secrets in error/conflict payloads. Use allow-listed codes and opaque references.
- Prefer the smallest schema that enforces the accepted contracts. Do not add generic registries, event frameworks, caches, partitioning, extensions or abstractions without a concrete requirement and explicit justification.

## Restrictions

- **Design only.** SQL may appear only inside the Markdown design document as a clearly labelled proposed draft. Do not create a standalone `.sql` migration or apply any SQL.
- No database connection, Lab access, test cluster, test data, runtime, services, packages, configuration changes, adapter, journal writer, migration, deployment or Production action.
- Do not inspect or use guarded/raw market data, credentials or private runtime records.
- Do not choose the external journal's physical format, location, backend, digest algorithm, canonical byte encoding, cryptographic mechanism, retention, backup product, RPO/RTO or independent failure domain.
- Do not claim power-loss durability or device behavior beyond R34 evidence.
- Do not modify R16, R18, R20, R22-R1, DECISION_LOG.md or accepted decisions.
- Do not change `main` or `development/v3-build`.
- Do not mark the draft approved or implementation-ready.

## Expected deliverables

1. `reviews/V3-RESEARCH-ARCH-001-R37-POSTGRES-DDL-DRAFT.md`
   - Complete relation map and proposed DDL blocks.
   - Constraint/function/transaction explanations.
   - Traceability matrix.
   - Explicit provisional choices, unresolved questions and non-goals.
   - Prominent status: **PROPOSED — NOT APPROVED; NOT EXECUTED**.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R37-REPORT.md`
   - Base and commit SHAs.
   - Exact changed paths.
   - Source sections used.
   - Checks actually performed and tests explicitly NOT RUN.
   - Any contradictions, gaps, deviations and remaining Owner decisions.

## Acceptance criteria

- The DDL draft is PostgreSQL 18-oriented and internally coherent at the relation, type, key, constraint, index and transaction levels.
- Every accepted DL-040/041/042 invariant is represented correctly or explicitly identified as outside the PostgreSQL store.
- R18/R20 artifact identity, lifecycle, adoption, idempotency, conflict-hold and restore-barrier rules are not weakened.
- The external journal remains authoritative for checkpoint recoverability; no duplicate authoritative journal schema is introduced in PostgreSQL.
- Complex historical invariants are not falsely claimed to be enforced by a simple FK/CHECK. The draft identifies the required controlled writer/function/locking boundary and its limits.
- All candidate decisions and unresolved physical details are clearly labelled; no Owner-reserved matter is silently decided.
- Exactly the two expected deliverable files are added relative to the execution-start HEAD.
- The complete diff is reviewed; privacy scan and repository pre-commit hook results are reported accurately. No hook bypass.

## Required verification

- Static source-to-schema traceability and internal consistency review.
- Review every proposed FK for correct parent type and same-cycle/SPEC consistency.
- Review uniqueness and partial-index predicates against the accepted state machines.
- Check that append-only and terminal-state claims match the proposed writer/privilege boundaries.
- Check that no journal event table, raw data, credentials or private deployment detail has been introduced.
- No SQL is executed and no tests/database connection/Lab activity is performed. Report **NOT RUN** rather than implying runtime validation.
