# V3-RESEARCH-ARCH-001-R16 — Research State Store logical contract and persistence options

**Date:** 2026-12-23  
**Author:** ChatGPT  
**Status:** DESIGN REVIEW — PROPOSED, NOT IMPLEMENTED  
**Result:** **LOGICAL CONTRACT DEFINED; SQLITE IS THE LEADING CANDIDATE, BUT STORAGE ENGINE AND DEPLOYMENT REMAIN UNSELECTED**

## 1. Governing decision and scope

Owner-approved [DL-032](../DECISION_LOG.md) establishes a separate Research State Store as the source-of-truth boundary for scientific research-cycle state and lineage. Ledger v3 remains dedicated to access/claim authorization and exposure lineage.

R16 defines the minimum logical contract and compares persistence options. It does not implement a store, select a production/runtime location, connect access control, open guarded data, or choose an inferential method.

Constraints:
- DL-017 permits non-production implementation only within the approved scope; it does not authorize Production, Lab, or unapproved access changes.
- DL-018 remains the sole authority for observation territory.
- DL-030 / DL-031 remain in force; no p-value object or validity claim is made here.
- The public repository rules in PISHADOW_V3.md §6 remain binding. Raw market data, trading positions, account balances, credentials, private paths and sensitive runtime details must not be committed.
- Compute once, persist once, reuse downstream. Research state must not become a parallel source for raw market observations.

## 2. Logical boundary

The Research State Store owns the scientific lifecycle and provenance of research decisions. It does not own access grants or the raw observation universe.

| Concern | Authoritative owner |
|---|---|
| Raw market observations and their permitted loading | Existing data sources and guarded V3 loader |
| Symbol eligibility for protocol observations | `get_observation_territory()` |
| Access claims, role grants, launches, exposures and access-control lineage | Ledger v3, unchanged |
| Research cycle, candidate enumeration, promotion decisions, frozen specification, attempts and scientific outcomes | Separate Research State Store |
| Code, protocol and design decisions | Git repository, with public-repository restrictions |
| Production approval | Human Approval / `approve.py` only |

The store must never grant data access merely because a research record exists. It must not bypass the loader or territory authority. A research-state record is not an authorization token.

## 3. Minimum logical record contract

The five record families are logical requirements, not a finalized physical schema.

### 3.1 CYCLE

One record per research cycle, created before candidate evaluation.

Required content:
- stable `cycle_id`;
- workflow/grammar version and research objective identifier;
- discovery-period boundary and data-contract identity;
- code commit/tree and environment identity sufficient to reproduce the calculation;
- the complete pre-cycle history reference/hash used by the cycle;
- predeclared candidate-generation and promotion rule identifiers/versions;
- start/close status and timestamps;
- reference to the pre-confirmation alpha allocation when the cycle reaches a confirmatory stage (the allocation is not chosen by this R16 task).

Invariant: cycle-defining fields are immutable after the first candidate is evaluated. Later state is represented by linked events/transitions, not by silently rewriting the cycle header.

### 3.2 CELL

One record per candidate cell in the enumerated candidate universe, including candidates that are not promoted.

Required content:
- stable `cell_id` and parent `cycle_id`;
- canonical candidate/grammar coordinates and parameterization;
- evidence/data-window identity and relevant feature/statistic references;
- descriptive results and sufficiency/quality status;
- promotion disposition, reason code and the exact predeclared rule version;
- provenance references for all derived values.

Invariant: the recorded cell set must permit reconstruction of the complete enumerated family, not only winners. Missing or failed cells must have explicit statuses; absence must never be interpreted as a negative result.

### 3.3 SPEC

One immutable, content-addressed specification for each promoted hypothesis/variant.

Required content:
- stable `spec_id = SHA-256(canonical specification bytes)`;
- parent cycle and source cell references;
- formal hypothesis/null, estimand, statistic and candidate family identity;
- all selected features, parameters, windows and transformations;
- data/source/territory contract identity and period boundaries;
- code/protocol/environment identity;
- selection rule and complete pre-confirmation history reference;
- explicit status of unresolved assumptions and inferential validity.

Invariant: any change to a field affecting the tested hypothesis, statistic, family, data boundary or inference creates a new SPEC identity. A prior SPEC is never edited in place. Git commit identity alone is not a substitute for complete spec identity.

### 3.4 ATTEMPT

One record per execution attempt against a frozen SPEC.

Required content:
- stable `attempt_id`, parent `spec_id` and cycle;
- attempt purpose/stage (discovery diagnostic, calibration, confirmation, etc.);
- exact protocol/code/environment identity;
- requested data interval and role reference;
- start/end and execution status;
- reproducibility inputs/seeds where applicable;
- output artifact references and hashes;
- failure/abort reason where applicable.

Invariant: retries are new attempts. A failed or partial attempt is not overwritten by a successful retry. Attempt type must not be used to relabel discovery/calibration output as confirmation.

### 3.5 OUTCOME

One record per finalized result for an ATTEMPT/SPEC.

Required content:
- stable `outcome_id`, parent `attempt_id` and `spec_id`;
- outcome type and status (valid, invalid, inconclusive, failed, etc.);
- result values and uncertainty summaries with explicit units;
- inferential method/version and family-adjustment reference, where applicable;
- validity status and assumptions, separating diagnostics from proofs;
- immutable output/evidence references and hashes;
- reviewer/acceptance state if independently reviewed.

Invariant: an OUTCOME cannot be changed in place. A correction or re-analysis creates a new outcome with a supersession link and preserves the earlier record. “Accepted”, “validated”, “economically viable” and “production approved” are distinct states and must never be collapsed.

## 4. Cross-record invariants

1. **Append-only scientific history.** No destructive update or deletion of cycle, cell, spec, attempt or outcome evidence. Corrections use superseding records.
2. **Parent integrity.** CELL belongs to one CYCLE; SPEC references its source CELL(s) and CYCLE; ATTEMPT references one SPEC; OUTCOME references one ATTEMPT and the same SPEC.
3. **Content identity.** Canonical serialization and cryptographic hashes bind immutable SPEC and evidence payloads. Hashes identify content; they do not prove scientific validity.
4. **Idempotency.** Every create operation has a stable caller-supplied operation/idempotency key. A retry with the same key and same payload returns the existing result; same key with different payload is a hard conflict.
5. **Atomicity.** A logical record and all required indexes/parent links become visible together or not at all. No half-written record may appear as committed.
6. **Concurrency.** The store has a clearly defined single-writer or serialized transaction boundary. Concurrent writers cannot allocate duplicate IDs or create conflicting parent transitions.
7. **Explicit lifecycle.** Incomplete, failed, aborted and invalid records remain visible with explicit status. Missing output is never silently treated as a negative finding.
8. **Lineage completeness.** The full candidate universe, all selection decisions, all prior-cycle outcomes and all information used by a later cycle must be reconstructible as the pre-confirmation history H_k required by DL-030/031.
9. **Evidence separation.** Derived summaries must reference their primary inputs and must not be presented as primary observations. Compute once, persist once, reuse downstream.
10. **No access authority.** No record in this store grants a role, authorizes a data read or replaces Ledger v3 / the approved access mechanism.
11. **No territory authority.** Store contents cannot expand the global observation territory or admit a symbol into protocol observations.
12. **No automatic promotion to Production.** Research outcome state cannot trigger deployment. Human Approval remains the only production gate.

## 5. Data and privacy boundary

The store should persist research metadata, lineage, compact derived results and references/hashes needed for reproducibility. It should not duplicate raw market-data files or persist exchange credentials, positions, balances, private infrastructure paths or other prohibited content.

Because the canonical GitHub repository is public:
- the live Research State Store and its runtime records must not be placed in the public repository by default;
- public Git may contain schemas, code, sanitized examples and approved documentation only;
- a result may be published only after checking it against PISHADOW_V3.md §6 and the applicable publication decision;
- no concrete filesystem path, host, account or private deployment detail is specified in this document.

A storage backup is not a second authority. Backups must be recoverable copies of the same store, with explicit integrity/restore checks; no independent mutable replica may become an alternate source of truth.

## 6. Persistence options

### Option A — canonical append-only JSONL with hash chain

**Evidence/reuse:** Ledger v3 already demonstrates canonical JSON, hash-chained envelopes, strict parsing, append-only writes, exclusive `flock`, fsync, durable intent markers, replay, and degraded-state refusal.

**Strengths:** transparent record history; simple audit and replay; strong existing in-repository implementation precedent; no third-party dependency.

**Weaknesses:** relational parent/uniqueness constraints and multi-record atomicity require additional custom logic; indexes become derived state that must be rebuilt or separately maintained; concurrent readers/writers and query performance need explicit design; copying the Ledger implementation risks duplicating a complex persistence mechanism.

**Assessment:** viable for a small append-only event stream, but the Research State Store has linked record families and transactional invariants. Reusing the existing ledger code as a second generic framework would be unnecessary duplication. Do not fork Ledger v3.

### Option B — SQLite transactional database

**Evidence/reuse:** SQLite is available through Python's standard-library `sqlite3`; no current Research State Store or SQLite runtime use was found in the tracked tree. This is a general platform capability, not a repository-tested capability.

**Strengths:** transactional multi-record commits; uniqueness, foreign-key and check constraints; indexed queries across CYCLE/CELL/SPEC/ATTEMPT/OUTCOME; local embedded operation without a separate database service; schema versioning can be explicit; WAL mode can support concurrent readers with a serialized writer.

**Weaknesses:** concurrency and durability settings must be specified and measured on the actual target filesystem; schema migrations and backup/restore need tests; a database file is mutable and does not provide an append-only audit history automatically; integrity hashes and immutable transition rules still need to be implemented at the application layer.

**Assessment:** leading candidate for a first bounded Research State Store because its transactional relational model matches the linked records and lineage queries. Require append-only application semantics, immutable SPEC payloads, explicit migrations, integrity checks and tested backup/restore. Do not assume that choosing SQLite automatically supplies scientific lineage or tamper evidence.

### Option C — one file per immutable record / content-addressed directory

**Strengths:** natural immutability; each record can be content-addressed; simple evidence export; no central database engine.

**Weaknesses:** cross-record atomicity, unique ID allocation, concurrent writes, indexes and lifecycle queries become custom responsibilities. Directory enumeration is not a transaction boundary. Crash-safe publication and orphan handling require a carefully designed protocol.

**Assessment:** suitable as an export/archive representation, but not the leading live source of truth for a multi-record workflow unless a concrete requirement rules out SQLite.

### Option D — Git-tracked records

**Strengths:** version history and review are built in.

**Weaknesses:** the repository is public; runtime scientific records may contain non-public derived information; Git commits are not a transactional runtime store; concurrent runtime updates and query/index semantics are poor fits; public history is practically permanent.

**Assessment:** not suitable as the live Research State Store. Use Git for reviewed source, schema, sanitized fixtures and approved reports, not the live mutable research state.

## 7. Recommended direction (not yet Owner-approved as a concrete engine)

**Recommend SQLite for the live Research State Store, with a separate append-only logical record model.**

Minimum implementation shape, if the Owner approves the concrete engine:
- one SQLite database file in a private runtime data area, outside the public Git working tree;
- five logical record families (CYCLE, CELL, SPEC, ATTEMPT, OUTCOME) plus schema-version metadata;
- immutable record payloads and explicit supersession links;
- relational foreign keys, uniqueness constraints and idempotency keys;
- a single serialized writer boundary and transactional commits;
- WAL or another journal mode chosen only after target-filesystem testing;
- explicit schema migration and read-only snapshot/query interfaces;
- integrity check and backup/restore procedures;
- no raw market-data duplication and no authorization role in the store.

This is a recommendation, not an implementation decision. No code or test has been run for SQLite in this project. The exact runtime location, filesystem, journal/durability settings and operational backup policy are not verified.

## 8. Owner decision still required

DL-032 already approves the separate Research State Store and separation from Ledger v3. The remaining concrete architecture choice is:

**Approve SQLite as the live Research State Store engine under the constraints in §7, or direct a different option.**

If SQLite is approved, implementation can proceed as a non-production, research-only component within the DL-017 / DL-032 boundary. This does not approve any access-policy wiring, guarded confirmation read, Lab/Production change, or deployment.

## 9. Verification status

- Repository tree and the existing Ledger v3 source/documentation were inspected at the R16 branch base.
- No current Research State Store implementation or SQLite use was found in the tracked repository tree.
- No runtime database, private registry, Lab or Production state was accessed.
- No tests, benchmarks, crash simulations or SQLite prototypes were run.
- No code, data, existing ledger, territory manifest or historical evidence was modified.

## 10. Status addendum after DL-033 (appended 2026-12-24; task V3-RESEARCH-ARCH-001-R30)

This addendum is append-only. No text above this heading was edited, deleted or reordered; the earlier sections remain as the historical record of what R16 recommended and asked at the time.

1. **Engine selection superseded.** DL-033 (OWNER-ACCEPTED) selected PostgreSQL as the concrete database engine for the separate Research State Store and states that SQLite is no longer the selected recommendation.
2. **Superseded as engine-selection guidance:** the header result naming SQLite as the leading candidate; §6 Option B; §6 Option C, including its condition "unless a concrete requirement rules out SQLite", which is no longer an open route to select SQLite under the current decision; the §7 recommendation of SQLite; and the §8 question asking the Owner to approve SQLite or direct a different option. DL-033 is the Owner's answer to that question.
3. **Not applicable to the selected direction:** the §7 suggestions of one SQLite database file and of a WAL or other journal mode.
4. **Status of the remaining proposals.** The engine-neutral logical requirements in §§2–5 and §7 remain PROPOSED. This addendum does not promote them to accepted status, and DL-033 did not accept them separately.
5. **Historical evidence preserved.** The statements in §9 about what was or was not inspected, found or run when R16 was written remain historical evidence and are not rewritten.
6. **No approval is implied.** This addendum does not modify DL-033 and does not approve any PostgreSQL schema or DDL, deployment, transaction protocol, backup design, runtime integration or artifact-storage detail; DL-033 itself states those are not approved.
