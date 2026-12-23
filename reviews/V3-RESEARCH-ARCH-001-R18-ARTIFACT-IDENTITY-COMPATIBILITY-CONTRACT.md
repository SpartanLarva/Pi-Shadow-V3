# V3-RESEARCH-ARCH-001-R18 — logical artifact identity and compatibility contract

**Date:** 2026-12-23  
**Status:** PROPOSED — NOT APPROVED  
**Scope:** logical contract only; no physical schema, storage layout, file format or code.

## 1. Purpose and governing decisions

This contract defines when a derived research artifact may be reused by a downstream stage and when it must be recomputed. It operationalizes **Compute once, persist once, reuse downstream** without copying V2's time-only watermark or path-based reference behavior.

Governing boundaries:
- DL-032: a separate Research State Store owns scientific cycle lineage; Ledger v3 remains the access/claim ledger.
- DL-033: PostgreSQL is the selected database-engine direction for Research State Store metadata; derived intermediate outputs remain separately managed file artifacts referenced by stable identity and lineage.
- DL-020: V2-era readers, workers, feature-store readers and downstream/runtime components are excluded from V3. V2 is evidence only, not a migration source for those components.
- DL-027: collectors may be considered only when a concrete V3 dependency exists and after review/adaptation.
- DL-018: `get_observation_territory()` remains the sole authority for observation territory.
- DL-030/DL-031: this contract makes no statistical validity claim and does not change the P1 confirmatory direction.

## 2. Three identities that must not be conflated

### 2.1 Artifact request identity (`artifact_key`)

An `artifact_key` identifies the *semantic computation requested*: a specific artifact kind produced from exact inputs under an exact specification and producer contract. It is derived from a canonical representation of the required identity fields in §3. It is stable across retries of the same request.

It does not identify a physical path, file name, database row, execution attempt or output bytes. A locator may change while the artifact identity remains the same.

### 2.2 Artifact content identity (`content_digest`)

A `content_digest` identifies the exact persisted output bytes (cryptographic hash algorithm and encoding to be selected in the physical design). It is computed after the artifact is finalized and verified when the artifact is read.

It is not a substitute for `artifact_key`: two different computations may coincidentally produce identical bytes, and the same semantic request producing different bytes is a conflict/anomaly that must be surfaced, not silently overwritten.

### 2.3 Artifact record identity (`artifact_id`)

An opaque stable identifier links the Research State Store record to the artifact's metadata, lineage and current locator. It is not a path and does not grant access. A record may point to a specific immutable artifact generation; it must never be silently retargeted to different content.

## 3. Minimum semantic identity fields

The exact field set is conditional on artifact kind, but no required dimension may be omitted merely because the current V2 implementation did not record it. Fields that do not apply must be explicitly marked not-applicable under the artifact-kind contract, not silently absent.

| Identity dimension | Required logical information | Why it matters |
|---|---|---|
| Artifact kind and contract | Stable artifact-kind identifier; logical payload/schema contract version; declared semantic meaning and units | Prevents reuse across different output meanings or incompatible structure |
| Producer identity | Producer component identifier; immutable code identity (commit/tree or source digest); producer semantic/build contract version; relevant dependency versions | Detects code or dependency changes that may alter output semantics |
| Specification | Canonical SPEC identity and digest; canonical parameters/configuration digest; feature/grammar/transform definition versions | Binds output to the exact frozen research specification |
| Inputs | Ordered or canonically sorted parent artifact IDs and content digests; source dataset identity/version or immutable snapshot/manifest identity; declared input coverage | Detects changed or replaced upstream data and parent artifacts |
| Scope | Symbol/instrument set; primitive/timeframe; exact start/end boundaries and inclusivity; timezone/calendar/session convention; any partition dimensions | Prevents accidental reuse across different data territories or windows |
| Observation territory | Observation-territory manifest identity/version/hash where observation-aware | Prevents artifacts built under a different allowed observation universe from being treated as equivalent |
| Execution semantics | Determinism-relevant settings such as random seed, algorithm mode, numeric precision/backend, parallel reduction mode, and relevant environment/library contract where they can affect values | Makes reproducibility-affecting execution differences visible |
| Completeness contract | Expected partitions/range, completion criteria, and whether the artifact is full, incremental segment, partial or failed | Prevents incomplete output from masquerading as reusable complete output |

Canonicalization must be deterministic and versioned. It must define field ordering, number representation, string encoding, null/not-applicable handling, time normalization, set ordering and treatment of defaults. Changing canonicalization rules changes the identity-contract version and therefore cannot silently preserve old keys.

## 4. Representation metadata (not semantic request identity)

The following describe a stored representation and must be recorded, but do not by themselves define the semantic request:
- `content_digest` and digest algorithm identifier;
- byte length and physical format/codec/version;
- artifact creation/finalization time and producing ATTEMPT reference;
- immutable locator/reference and storage generation/version;
- integrity-verification result and last verification time;
- optional row/record/partition counts as descriptive metadata, never as proof of completeness or identity.

Changing compression or physical encoding may produce a different content digest while preserving the same semantic artifact request. Whether a format change remains readable is a compatibility check, not an excuse to drop the physical representation metadata.

## 5. Exact-match reuse predicate

A consumer may reuse an existing artifact only if **all** of the following hold:

1. The requested artifact kind and logical contract version match.
2. The canonical `artifact_key` computed for the requested operation exactly matches the stored key.
3. Every parent/input identity and content digest matches the requested input lineage; source snapshot/manifest identity and coverage match.
4. Producer code identity, producer semantic contract, dependency versions and deterministic execution settings match the request.
5. SPEC identity, parameters, transformation definitions, scope, time boundaries and territory identity match exactly.
6. The stored artifact is finalized and satisfies the artifact-kind completeness contract; it is not partial, failed, quarantined, superseded or invalidated.
7. The actual stored bytes are available and their verified digest equals the recorded `content_digest`.
8. The artifact's physical format can be decoded by the consumer's declared reader contract without changing semantic interpretation.
9. The consumer is independently authorized to access the artifact and all its required inputs. Artifact existence or a Research State Store record is never an access grant.

If any required identity field is unknown, missing, incomparable or mismatched, reuse is **not established**. The consumer must not fall back to filename, path, last timestamp, row count, column-name equality or a best-effort guess. It must recompute from authorized inputs or stop with an explicit unavailable/blocked status if recomputation is not possible.

An exact match is necessary, not sufficient, if the consumer requests a stronger validation state than the artifact has. For example, a discovery diagnostic cannot be reused as an independent confirmation outcome merely because bytes and parameters match.

## 6. Incremental computation and composition

Incremental processing is allowed only when the artifact-kind contract explicitly defines composable segments and the parent lineage is complete.

- Each immutable segment has its own exact scope and identity, including boundaries and parent/input identities.
- A new segment is a new artifact; it does not mutate an earlier finalized artifact in place.
- A composed artifact records the exact ordered set of segment IDs and content digests, composition algorithm/version and resulting scope.
- Overlap, gaps, duplicate boundaries and late-arriving/corrected source data must be checked under the artifact-kind contract. A timestamp watermark alone is not enough.
- If an upstream historical interval changes, every downstream artifact whose input lineage depends on that interval is invalidated or marked for compatibility re-evaluation.
- Reuse of an unchanged prefix is permitted only if the prefix's own exact identity and completeness remain valid; it does not validate the changed suffix or composed output automatically.

This preserves the useful incremental-computation concept seen in V2 while avoiding the V2 weakness where a time watermark could miss rewritten history.

## 7. Invalidation and supersession rules

An artifact must be marked invalid for reuse (without deleting its evidence) when any of these occur:

1. An input source snapshot, manifest, parent artifact or source content digest changes, is corrected or is withdrawn.
2. Producer code identity, producer semantic version, dependency contract or deterministic execution setting changes in a way covered by the artifact-kind identity.
3. SPEC, parameters, feature/grammar definition, transformation, statistic or other semantic configuration changes.
4. Scope, symbol set, observation territory, time boundaries, calendar/session convention or input coverage changes.
5. The logical output contract/schema or units/meaning changes.
6. Integrity verification fails, the artifact is missing/truncated/unreadable, or its content digest differs from the recorded digest.
7. The artifact fails its declared completeness/quality contract or was only partially produced.
8. A required upstream artifact is invalidated, superseded or no longer accessible.
9. A consumer's requested inferential/validation stage is stronger or semantically different from the stage represented by the artifact.

Invalidation is a state/lineage event, not destructive cleanup. Preserve the prior artifact and its record. Recompute creates a new ATTEMPT and a new immutable artifact generation/record; the new record may explicitly supersede the old one. Consumers must resolve the currently eligible generation by identity and status, not by choosing the newest filename or directory.

Changes that are purely operational and provably do not affect semantic values need not invalidate an artifact, but that exemption must be declared in the artifact-kind contract and supported by evidence. Unknown impact defaults to incompatible, not compatible.

## 8. Conflicts, nondeterminism and idempotency

- Same idempotency key + same canonical request payload: return/reference the existing operation and do not duplicate work.
- Same idempotency key + different request payload: hard conflict; do not overwrite.
- Same `artifact_key` + same `content_digest`: idempotent duplicate/republication of the same content may reference the existing immutable artifact record, subject to lineage checks.
- Same `artifact_key` + different `content_digest`: do not overwrite or silently choose one. Preserve both attempt/evidence records, mark a reproducibility conflict, and investigate nondeterminism, hidden inputs, environment differences or an incomplete identity definition.
- A changed identity field produces a different `artifact_key`; it is a new computation, not a mutation of the old artifact.

Hash equality establishes byte identity under the chosen digest algorithm; it does not establish correctness, scientific validity, independence, economic value or production suitability.

## 9. PostgreSQL and file-artifact responsibility boundary

Under DL-032/DL-033, the logical responsibility split is:

**PostgreSQL Research State Store metadata** records artifact identity, content digest, semantic identity fields or their canonical digest, producer/spec/input lineage, completeness and validity status, ATTEMPT/OUTCOME links, supersession/invalidation events and an opaque locator reference.

**Separately managed artifact storage** holds the actual derived file payloads. Its concrete technology, format, directory/object layout, replication, retention and backup are not selected here.

**Ledger v3** remains unchanged and owns access/claim authorization and exposure lineage. It is not the artifact catalog and does not become the Research State Store.

**Raw source data** remains in its existing authorized source systems. The artifact store must not become an uncontrolled duplicate raw-data repository. Derived artifacts are persisted once and reused by downstream consumers where the exact-match predicate holds.

Locators must be opaque logical references in public/project metadata. Do not persist private absolute paths or host-specific addresses as artifact identity. Resolving a locator is a storage concern; identity and authorization remain separate. Access-role, principal and purpose provenance, where required, is recorded separately as access/audit lineage. It is not part of semantic artifact identity unless a documented transformation explicitly makes it affect the produced values. Authorization is re-evaluated independently at read time and is never inferred from artifact identity or existence.

## 10. Explicit non-goals and unresolved physical design

This logical contract does not decide:
- PostgreSQL schema, tables, columns, indexes, extensions or transaction implementation;
- artifact storage engine, filesystem/object store, directory layout, file format or compression;
- digest algorithm choice, canonical serialization implementation or signing/tamper-evidence mechanism;
- deployment, host, credentials, networking, access broker or guarded confirmation authorization;
- retention, archival, deletion, replication, backup/restore or operational monitoring policy;
- numerical thresholds, scheduling, cache eviction or performance policy;
- any V2 reader, worker, feature-store or downstream runtime migration;
- scientific validity of any p-value, calibration or confirmatory method.

These are subsequent design questions. The logical identity rules must be agreed before a physical schema or implementation is written.

## 11. Proposed acceptance criteria for a future implementation

A later implementation should demonstrate, with controlled non-production fixtures:
1. Exact identity match reuses the same immutable artifact without recomputation.
2. A change to each semantic identity dimension causes a cache miss/invalidation.
3. Missing identity metadata fails closed to recompute/blocked, never best-effort reuse.
4. Corrupted, truncated, partial or digest-mismatched artifacts are rejected.
5. Same key/different content creates a visible conflict and preserves both records.
6. Incremental segments detect gaps, overlaps and changed historical inputs.
7. Reuse preserves full parent lineage and cannot cross territory or access boundaries.
8. A discovery artifact cannot be silently promoted to confirmation evidence.
9. Repeated requests are idempotent and concurrent writers cannot create ambiguous current generations.
10. No raw/guarded data, secrets or private runtime paths are exposed in public project records.

These are proposed future test objectives, not tests run or implementation commitments.

## 12. Recommendation and next step

Adopt this logical contract as the design basis for the V3 artifact catalog and reuse protocol, subject to Owner review. The next design step, after acceptance, is a physical design comparison for the PostgreSQL metadata contract and artifact-storage interface, still without runtime deployment or migration. Only after that should a bounded non-production implementation task be defined.

**Current status:** PROPOSED — NOT APPROVED. No schema, code, tests, database or artifact storage were created or accessed by this design.