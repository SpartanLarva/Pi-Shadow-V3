# V3-RESEARCH-ARCH-001-R19 — PostgreSQL Research State Store and artifact-storage physical design

**Date:** 2026-12-23  
**Author:** ChatGPT  
**Status:** PROPOSED — NOT APPROVED  
**Scope:** bounded physical architecture proposal; no DDL, code, deployment or runtime integration.

## 1. Governing decisions and design objective

R19 translates the Owner-accepted logical contracts into a physical architecture proposal:
- DL-032: a separate Research State Store owns scientific research state and lineage; Ledger v3 remains the access/claim ledger.
- DL-033: PostgreSQL is the selected database engine for the Research State Store; derived intermediate outputs remain separately managed reusable file artifacts.
- DL-034 / R18: exact semantic identity, parent digests, output content digest, immutable lifecycle, fencing, incremental lineage, invalidation and public redaction are binding logical requirements.
- DL-017: non-production implementation is authorized only within the approved scope and safety invariants. It does not authorize Lab or Production changes, deployment, architecture expansion or new access policy.
- DL-018: `get_observation_territory()` remains the sole authority for observation territory.
- DL-020 / DL-027: no V2 readers, workers, feature-store readers or downstream runtime components are to be migrated; collector migration remains deferred until a concrete V3 dependency exists.

Design objective: PostgreSQL is the transactional source of truth for research state, artifact identity, lineage and lifecycle. A separate artifact-storage backend holds immutable derived payloads. The two are coordinated through a recoverable publication protocol; they are not treated as one atomic transaction.

## 2. Recommended responsibility split

### 2.1 PostgreSQL Research State Store

PostgreSQL owns:
- CYCLE, CELL, SPEC, ATTEMPT and OUTCOME records and their immutable lineage;
- artifact request identity (`artifact_key`), artifact record/generation identity (`artifact_id`), parent references and parent content digests;
- artifact content digest, byte length, logical payload contract version, physical representation metadata and opaque locator reference;
- draft/finalized/terminal artifact lifecycle state and append-only transition history;
- per-artifact-key publication slot and monotonic fencing counter;
- idempotency records, uniqueness/foreign-key constraints and safe machine-readable failure codes;
- reconciliation state needed to find unfinished publication attempts and unreferenced immutable objects.

PostgreSQL does not store bulk derived file contents, become a raw market-data store, or grant access to data/artifacts. The Research State Store is not Ledger v3.

### 2.2 Separate artifact storage

The artifact backend owns immutable payload bytes and, where supported, storage-native generation/version metadata. It must support the capabilities required by its selected deployment profile (see §7):
- private write/read access through an authorized service boundary;
- create-without-overwrite or equivalent immutable generation semantics;
- staging or multipart upload that is not visible as finalized content;
- durable completion acknowledgement and a stable opaque locator;
- read-back or equivalent integrity verification;
- explicit handling of missing, partial, duplicated and corrupt objects;
- enough listing/inspection capability for controlled reconciliation, or an explicit manifest/index that enables it.

The backend does not decide semantic compatibility. PostgreSQL metadata plus the R18 exact-match predicate does.

### 2.3 Ledger v3

Ledger v3 remains unchanged. It owns access/claim authorization and exposure lineage. Artifact existence, an artifact key, a PostgreSQL row or possession of a locator does not authorize a read. Authorization is checked independently at request time through the approved access path. No access-policy or broker integration is selected here.

## 3. Logical physical components (not a final schema)

The physical design should map the already accepted logical record families to relational records, without inventing a second authority:

| Logical responsibility | PostgreSQL representation concept | Key constraints |
|---|---|---|
| Research lifecycle | CYCLE / CELL / SPEC / ATTEMPT / OUTCOME records | Immutable identity; explicit parent foreign keys; idempotent creation |
| Artifact identity | Artifact record/generation metadata | Unique artifact identity; parent artifact identities and digests retained |
| Publication serialization | One publication-slot record per `artifact_key` | Atomic monotonic fence increment; one current fence value |
| Lifecycle history | Append-only transition records or an equivalent append-only event representation within the same store | No in-place deletion or erased prior state |
| Idempotency | Operation key bound to canonical request digest and result reference | Same key/same payload returns prior result; same key/different payload conflicts |
| Reconciliation | Draft/pending publication state and immutable locator references | No automatic destructive cleanup; every incomplete state remains inspectable |

This is a logical mapping, not approval of table names, columns, indexes, partitioning, extension use or SQL DDL. A later schema design must demonstrate that the mapping can be implemented with ordinary relational constraints and transactions before code is written.

## 4. Transaction and publication protocol

PostgreSQL transactions cannot atomically commit bytes in an independent filesystem/object store. The architecture must therefore use an explicit publication protocol with recoverable intermediate states. Do not hold a database transaction open during a large file write or network upload.

### Phase A — reserve and create a DRAFT

1. Validate the canonical artifact request and calculate `artifact_key` using the R18 identity contract. Parent content digests and semantically applicable research/inferential stage are included.
2. Begin a short PostgreSQL transaction.
3. Resolve/create the publication slot for that exact key and lock its row (`SELECT ... FOR UPDATE` or equivalent row-level serialization).
4. Allocate the next monotonically increasing fencing token in that transaction. The token allocation and slot update are atomic and durable.
5. Create the ATTEMPT and DRAFT artifact-generation record, binding the request digest, fence token, parent lineage and intended artifact kind. Enforce idempotency and unique constraints.
6. Commit. The attempt now owns a publication token, but the artifact is not reusable and no consumer may read it as finalized.

### Phase B — write and verify immutable bytes

1. Write to a private, attempt-scoped staging object. The staging locator is not a consumer-visible artifact locator.
2. Stream the output while calculating the selected content digest and byte length. The digest algorithm and canonicalization details remain a later physical decision.
3. Complete the staging write using the backend's durable completion operation. For a POSIX filesystem profile this requires write-all, file fsync, atomic same-filesystem publication and directory fsync; for an object-storage profile it requires the provider's documented completion and immutable-generation/conditional-create semantics.
4. Verify the finalized stored bytes against the computed digest (or use a backend integrity mechanism whose semantics are explicitly verified and sufficient for the selected digest).
5. Promote/create an immutable generation-specific object using no-overwrite semantics. Its opaque locator is bound to the artifact generation, not reused as semantic identity.

### Phase C — finalize metadata under the current fence

1. Begin a short PostgreSQL transaction and lock the publication slot.
2. Verify the attempt is still DRAFT and its fencing token equals the slot's current token. A stale token is rejected even if its computation completed later.
3. Verify that the required immutable object reference, content digest, byte length, completeness declaration and parent lineage are present.
4. In one transaction, append the FINALIZED transition, persist representation metadata and locator, bind the ATTEMPT output, and mark the generation eligible for R18 reuse. Enforce uniqueness so the same key cannot silently resolve to conflicting content.
5. Commit. Only after this commit may a consumer discover the generation as FINALIZED.

### Critical invariant

**The object must be durably present and verified before the PostgreSQL FINALIZED transition commits.** A database row must never advertise a finalized artifact whose bytes have not yet been published. Conversely, an uploaded object that never receives a successful FINALIZED metadata commit is an orphan/pending object, not a reusable artifact.

### Same-key/different-content

If an already-finalized artifact key is presented with a different content digest, do not overwrite or replace the existing generation. Preserve both ATTEMPT records, record a sanitized reproducibility conflict, quarantine the conflicting generation and require investigation of hidden inputs, nondeterminism or an incomplete identity definition. A new key is required only when the semantic request identity actually changes.

## 5. Fencing and concurrency

### 5.1 Preferred mechanism

Use a PostgreSQL publication-slot row keyed by `artifact_key` (or its internal digest) with a monotonically increasing fencing counter. Acquire the row lock and increment the counter in a short transaction. Every publisher carries the returned token through its attempt and must present it at finalization.

The finalization transaction locks the same slot and compares the attempt token with the current token. If they differ, finalization is rejected. This makes the database commit point the authority for which writer may publish the current generation.

Fencing tokens are not artifact identity, are not exposed as authorization credentials and do not enter `artifact_key`. They prevent stale writers from winning; they do not stop a stale process from consuming compute or uploading an unreferenced immutable object.

### 5.2 Why not rely on a process lock or lease alone

A process-local mutex does not coordinate multiple processes or hosts. A lease without fencing can expire while an old worker is paused, allowing that worker to resume and publish late. A filesystem lock may be useful for a single-host implementation but is not a substitute for the durable fencing check in PostgreSQL.

### 5.3 Transaction isolation

Prefer short transactions using row-level locks, unique constraints, foreign keys and conditional state transitions. Use stronger isolation (including SERIALIZABLE) only where a specific invariant cannot be protected by the identified row locks/constraints, and document retry behavior for serialization failures. Do not hold a global lock for the entire research pipeline.

Do not select advisory locks as the primary correctness mechanism. They may be considered later as an optimization only if the database row and fencing invariants remain authoritative.

## 6. Failure and recovery model

| Failure point | Durable state that may exist | Required behavior |
|---|---|---|
| Before DRAFT transaction commits | No committed attempt or fence ownership | Retry idempotently; no artifact is visible |
| After DRAFT, before staging write | DRAFT + current fence | Keep visible as incomplete; retry or abort through an explicit transition |
| During staging write | DRAFT + partial staging object | Never expose; preserve diagnostic evidence; retry under a new attempt or clean up only under a separately approved retention policy |
| After immutable object publication, before DB finalization | DRAFT + unreferenced immutable object | Reconciler detects it; verify fence and complete intent before any recovery finalization; otherwise quarantine/orphan it, never auto-select it |
| Fence changes before stale writer finalizes | Old DRAFT/object + newer fence | Reject stale finalization; record `STALE_FENCE_REJECTED`; preserve bytes for investigation/controlled cleanup |
| During finalization transaction | Either transaction committed fully or rolled back | Read PostgreSQL state after reconnect; do not infer commit from client timeout; idempotently resolve by attempt ID and operation key |
| After FINALIZED commit, object later missing/corrupt | FINALIZED metadata but failed storage read/integrity check | Refuse reuse, append QUARANTINED/INVALIDATED transition, preserve metadata and incident evidence; do not silently recompute under same identity |
| During consumer read | Finalized metadata, incomplete/unverified transfer | Do not deliver unverified bytes as a valid artifact; stage/verify complete content before making it available to the computation |

### 6.1 Reconciliation

A bounded reconciliation operation should compare PostgreSQL's pending/finalized references with the storage backend's immutable generations. It must:
- identify stale DRAFT attempts, incomplete uploads, unreferenced objects and missing finalized objects;
- verify metadata, digest, byte length and fence/attempt linkage before considering recovery;
- record sanitized findings and preserve the original private diagnostic evidence;
- never promote an orphan automatically unless the original attempt intent is complete, the same fence is still current, all identity/lineage checks pass and the recovery rule has been explicitly tested;
- never delete artifacts, rewrite lineage or choose a “newest” object by filename/time as a substitute for identity.

Automatic destructive cleanup is not part of R19. Retention and deletion require a separate policy and Owner decision.

## 7. Artifact storage backend options

The artifact backend is not selected by DL-033 or R18. The choice depends on the eventual V3 deployment topology and operational constraints, which are not established by this task.

| Option | Strengths | Risks / conditions | Current assessment |
|---|---|---|---|
| Private POSIX filesystem | Straightforward immutable files; atomic same-filesystem rename; file and directory fsync can provide a clear durability protocol; simple local development | Single-host or shared-filesystem assumptions; capacity/backup/restore are operator concerns; rename/fsync semantics must be tested on the actual filesystem; cross-host coordination is not supplied | Good candidate for a bounded single-host non-production slice if that is the actual deployment topology |
| Object storage | Natural immutable object generations/version IDs; conditional create; scalable multi-worker access; separates compute nodes from bulk artifacts | Provider-specific consistency, multipart completion, checksum semantics, IAM and lifecycle behavior; network failures and orphan multipart uploads; provider not selected | Strong candidate if V3 will run across multiple hosts or needs durable shared artifacts; must verify provider semantics before selection |
| Shared/network filesystem | Shared visibility to several workers with file-like access | Locking, atomic rename, fsync, cache coherence and failure semantics vary by implementation; can create false confidence if assumed POSIX-like | Do not select without direct tests against the actual target implementation |
| PostgreSQL large-object/bytea storage | One database transaction boundary and centralized backup semantics for payloads | Couples bulk scientific files to database storage, increases database/backup load and weakens the intended separation of metadata from derived files; large-object lifecycle and streaming complexity | Not recommended as the default artifact payload store; consider only for genuinely small bounded metadata payloads, not bulk artifacts |

**Recommendation:** define and implement a storage-neutral artifact interface first. Do not select POSIX vs object storage until the non-production deployment topology, backup boundary, multi-worker requirement and actual filesystem/provider are known. If the first vertical slice is demonstrably single-host, POSIX is the simplest initial backend; if multi-host execution is a requirement, evaluate object storage first. Do not infer either topology from V2.

## 8. Storage interface contract

The first interface should be intentionally small and capability-based, not a general storage framework:

| Operation | Required semantics |
|---|---|
| `begin_write(attempt_id, artifact_id)` | Creates a unique private staging target; never returns a consumer-visible finalized locator |
| `write/complete` | Accepts bytes/stream, records length and digest, and reports durable completion or an explicit failure |
| `publish_immutable(generation_id)` | Publishes without overwriting an existing immutable generation; returns an opaque locator and backend generation/version metadata |
| `open_read(locator)` | Opens only through an authorized caller path; does not itself confer authorization |
| `verify(locator, expected_digest, expected_length)` | Verifies the exact stored payload; mismatch is an integrity failure |
| `inspect(locator)` | Returns safe storage metadata needed for reconciliation without exposing private paths publicly |

Deletion, garbage collection, lifecycle expiration, replication policy and backend-specific administrative operations are deliberately excluded. Avoid adding list/scan APIs unless the selected backend's reconciliation design demonstrably needs them; a private inventory or manifest may be safer and more efficient.

## 9. Consumer read/reuse path

1. Consumer constructs the exact R18 artifact request and calculates the `artifact_key` from its semantic inputs, parent keys and parent content digests.
2. PostgreSQL lookup returns only FINALIZED generations eligible for that exact key and not superseded, invalidated or quarantined.
3. Consumer re-evaluates its authorization independently; a database hit is not a grant.
4. Consumer obtains the opaque locator and representation metadata, reads the immutable object and verifies the full content digest and expected length before treating it as valid input.
5. Consumer checks logical artifact-kind contract and reader compatibility. If any identity, integrity, completeness, stage or authorization check is unknown or fails, reuse is refused; recompute from authorized inputs or return an explicit blocked/unavailable state.
6. The consuming ATTEMPT records the exact parent `artifact_id`, `artifact_key` and `content_digest` it consumed. This creates a reproducible lineage edge.

Do not stream unverified bytes directly into a scientific computation unless a future chunk-verification contract provides equivalent integrity guarantees. The default is verify-before-consume.

## 10. Integrity, backup and recovery boundaries

- PostgreSQL backup protects metadata and lineage; artifact backup protects payload bytes. Both are required for a recoverable research state, but they are not automatically transactionally synchronized.
- A backup/restore point must preserve references: after restore, every FINALIZED metadata record must resolve to the exact content digest or be explicitly marked unavailable/quarantined.
- A PostgreSQL restore without the matching artifact generation set is incomplete; an artifact restore without its metadata/lineage is an orphan archive, not an authoritative Research State Store.
- Backup consistency, RPO/RTO, replication, retention and restore orchestration are not selected here. They require the actual deployment target and an Owner-approved risk posture.
- A content digest detects byte changes relative to the recorded digest; it does not prove scientific correctness, authenticity of the producer, or backup recoverability.

## 11. Security and public repository boundary

- Live PostgreSQL and artifact storage remain private runtime resources outside the public Git repository.
- Public/project records contain only sanitized logical IDs, controlled reason codes and reviewed metadata. No private absolute paths, hostnames, internal addresses, bucket names, connection strings, credentials, raw values, market data or unreviewed private digests.
- Private locators and exact operational errors remain behind the approved access boundary. Redaction occurs before logging/publication.
- Artifact reads must enforce the existing access authority. This R19 proposal does not add a new broker, role system or permission registry.
- The territory invariant remains independent: artifacts cannot add symbols to the observation territory or authorize loading outside `get_observation_territory()`.
- No automated research, validation, Factory, Shadow or recommendation flow can deploy to Production.

## 12. Reuse of existing V3 mechanisms — and non-reuse

The existing Ledger v3 file store demonstrates valuable engineering properties: canonical records, append-only evidence, exclusive writer serialization, fsync ordering, explicit uncertain-write handling, quarantine and fail-closed degraded state. These are useful design lessons.

However, Research State Store is a distinct relational and artifact-coordination workload. Do not fork `ledger_store.py`, place research records in Ledger v3, or change Ledger v3's record types/semantics. PostgreSQL transactions, relational constraints and the R18 artifact protocol should implement the research-state guarantees in their own boundary.

V2's incremental builder→Feather→consumer path is also evidence only. Do not migrate its readers/workers or copy its time-watermark-only compatibility behavior.

## 13. Decisions intentionally left open

R19 does not select:
- exact PostgreSQL schema, table/column names, indexes, partitioning, extensions or isolation level;
- actual artifact backend (POSIX filesystem, object store or other), provider, deployment topology or private locator format;
- artifact file format/codec or canonical serialization and digest algorithm implementation;
- upload chunk size, maximum artifact size, parallelism, cache policy or numeric performance thresholds;
- backup/restore technology, RPO/RTO, retention, replication, deletion or garbage collection;
- service topology, credentials, network boundary, access broker or runtime integration;
- migration of any V2 reader, worker, feature-store component or downstream runtime.

These are not gaps to fill by assumption. Each should be resolved only when the concrete deployment and data-flow requirements are known.

## 14. Proposed acceptance criteria for a later non-production implementation

A future implementation task should prove with controlled synthetic fixtures:
1. Two concurrent attempts for the same key cannot both finalize as the current generation; stale fencing tokens are rejected.
2. Same idempotency key and same request are idempotent; same key with different request is a hard conflict.
3. A DRAFT or partially uploaded object is never visible to consumers.
4. A finalized metadata row is committed only after immutable object publication and integrity verification.
5. Crash injection at every protocol boundary yields a recoverable DRAFT/orphan/finalized state without silent data loss or false publication.
6. Reconciliation detects missing, corrupt, partial, orphaned and stale-fence objects without destructive cleanup.
7. Same `artifact_key` with different content digest is quarantined and both attempts remain auditable.
8. Consumer lookup verifies exact R18 identity, full digest, completeness, lifecycle and independent authorization.
9. Backup/restore tests prove metadata and payload references remain consistent for the selected deployment profile.
10. Public logs/reports expose only allow-listed sanitized errors and never leak private paths, locators, raw values or secrets.
11. Territory and Ledger v3 invariants remain unchanged.

These are proposed test objectives; no code, tests, benchmarks, crash simulations or database operations were run for R19.

## 15. Recommendation and next step

Adopt the **PostgreSQL metadata + separate immutable artifact backend + recoverable fenced publication protocol** as the proposed physical architecture, subject to Owner review. The recommended correctness boundary is PostgreSQL's current-fence check and FINALIZED commit; the storage backend supplies immutable durable bytes before that commit. Recovery reconciles incomplete cross-system states without guessing or deleting evidence.

Next bounded design step after Owner acceptance: select the initial non-production deployment profile (single-host private filesystem versus multi-host object storage) from actual V3 runtime topology, then define the minimal PostgreSQL schema and storage adapter contract for a synthetic-data vertical slice. Do not access Lab or Production or migrate V2 readers/workers.

**Current status:** PROPOSED — NOT APPROVED. No schema, code, tests, database, artifact backend, runtime or deployment was created or accessed by this proposal.