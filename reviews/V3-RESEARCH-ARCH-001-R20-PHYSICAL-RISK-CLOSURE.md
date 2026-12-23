# V3-RESEARCH-ARCH-001-R20 — physical publication, idempotency, verification and restore risk closure

**Date:** 2026-12-23  
**Author:** ChatGPT  
**Status:** PROPOSED — NOT APPROVED  
**Relationship:** R20 is a focused addendum to R19. It does not replace the R18 logical contract or select an unverified storage backend.

## 1. Purpose and governing baseline

R20 resolves five physical-design ambiguities identified during Owner review of R19:
1. orphaned immutable bytes after Phase B but before PostgreSQL FINALIZED;
2. repeated same-`artifact_key` / different-`content_digest` conflicts;
3. distinct idempotency keys targeting the same artifact request;
4. repeated full-content verification cost;
5. PostgreSQL/artifact backup-restore skew.

Binding baseline: DL-032 and DL-033; accepted R18 / DL-034; Ledger v3 remains separate. R18's ATTEMPT and artifact-generation state machines, immutable terminal dispositions, exact-match reuse predicate, parent lineage and redaction rules remain unchanged. R20 adds physical coordination rules only.

## 2. Phase B → C orphan race: preserve bytes, reject stale publication, permit tightly bounded adoption

### 2.1 Distinguish payload validity from publication authority

An immutable object may contain complete, digest-valid bytes while its original publisher has lost the right to finalize because a newer attempt advanced the publication-slot fencing token. These are separate facts:
- payload integrity: whether the exact immutable object is complete and matches its recorded digest/length;
- publication authority: whether the attempt's fencing token is still current;
- artifact eligibility: whether a current attempt has finalized the object under the exact R18 identity and lineage.

Valid bytes do not grant a stale attempt publication authority. A stale attempt can never finalize, even if its upload succeeded.

### 2.2 Adoption rule

A newer current-fence attempt MAY adopt an already-published immutable payload instead of recomputing it, but only when all of the following are verified:
1. exact `artifact_key` and exact canonical request identity match;
2. parent artifact identities and content digests match exactly and in the declared order/roles;
3. producer, semantic contract, dependencies, environment and deterministic settings match the R18 identity dimensions;
4. exact `content_digest`, byte length, artifact kind, representation/format contract and completeness metadata match;
5. the immutable object generation/version is addressable and independently re-verified from stored bytes;
6. the current attempt holds the current fencing token at the finalization transaction;
7. no `CONFLICT_HOLD`, invalidation, quarantine or other incompatibility exists for the slot/generation. A `QUARANTINED` source is never eligible for adoption, including when quarantine originated from a storage/restore incident and the bytes appear readable; terminal quarantine is not bypassed by a later digest check.

If any field is unknown or differs, adoption is refused and the current attempt must recompute from authorized inputs or remain blocked.

### 2.3 Provenance treatment

Adoption does not revive or finalize the old ATTEMPT or old DRAFT generation. The old attempt remains in its actual terminal/incomplete state; its stale publication is rejected and its evidence is retained. The current attempt records an explicit `adopted_payload_from` reference to the immutable object generation and the source attempt. A new artifact-generation record is finalized under the current attempt and current fence, referencing those already-verified immutable bytes. The old DRAFT generation is not silently rewritten.

An orphan that fails verification, has incomplete identity/lineage, or cannot be safely adopted remains non-reusable and is quarantined. No filename, timestamp or 'newest object' heuristic is permitted.

**Decision recommendation:** permit exact-identity, exact-digest adoption by a newer fenced attempt. This preserves compute-once/reuse intent without weakening the fence or provenance model.

## 3. Same-key / different-digest: slot-level CONFLICT_HOLD

R18 already requires both attempt/evidence records to be preserved and a reproducibility conflict to be surfaced. R20 proposes that this conflict also affects the publication slot, not only the individual generation.

### 3.1 Proposed slot state

The publication slot gains a physical operational state separate from the R18 artifact-generation state machine:
- `OPEN`: new attempt reservation is permitted subject to identity and concurrency rules;
- `CONFLICT_HOLD`: no new attempt may reserve or finalize for this `artifact_key` until an explicit resolution is recorded.

On observing the same `artifact_key` with different verified content digests:
1. preserve both ATTEMPT records and immutable payload generations;
2. quarantine the conflicting generation(s) as required by R18;
3. atomically set the publication slot to `CONFLICT_HOLD` and append a sanitized conflict incident reference;
4. reject subsequent reservation, retry, adoption and finalization attempts for that key;
5. require an explicit operator disposition after investigation (for example identity defect corrected by a new key, deterministic execution cause resolved, or an explicitly documented exceptional resolution).

Retries must not clear the hold. A resolution action must be audited and must not rewrite prior records. A changed semantic identity produces a new `artifact_key`; it is not a way to silently clear the old conflict.

The exact operator role/workflow for releasing a hold is not selected by R20. The hold is a fail-closed gate, not a new data-access grant or a production approval mechanism.

**Decision recommendation:** use slot-level `CONFLICT_HOLD`, not advisory-only quarantine. It prevents infinite retry loops and makes the reproducibility failure visible at the identity boundary.

## 4. Distinct idempotency keys targeting the same `artifact_key`

Idempotency and artifact identity answer different questions:
- idempotency key: is this caller retrying the same operation request?
- `artifact_key`: is this the same semantic artifact request?

### 4.1 Precedence rule

For two or more different idempotency keys targeting the same `artifact_key`:
1. PostgreSQL first compares the full canonical request identity, not only the hash value. A hash collision or same-key/different-request mismatch is a hard identity conflict and places the slot on `CONFLICT_HOLD`.
2. If the canonical request identity is identical and a FINALIZED eligible generation exists, all idempotency records resolve to that generation after normal authorization and integrity checks.
3. If an active DRAFT exists under the current fence, the new idempotency key attaches to that active ATTEMPT; it does not create a competing ATTEMPT or advance the fence.
4. If no active attempt exists and the slot is OPEN, one transaction reserves a new fence and creates the ATTEMPT. A database uniqueness/locking rule ensures only one active publication attempt for the slot.
5. If the prior attempt is stale/failed/aborted, a new attempt may reserve a newer fence. It may use the §2 adoption rule for a verified orphan payload.
6. If the slot is in `CONFLICT_HOLD`, every idempotency key is rejected with the same safe conflict class until explicit resolution.

Each caller's idempotency key is retained as a distinct idempotency record pointing to the shared ATTEMPT or finalized generation. Reusing one idempotency key with a different canonical payload remains a hard conflict under R18.

**Decision recommendation:** deduplicate concurrent same-request operations by `artifact_key` to one active DRAFT/current fence. Do not allow competing same-key attempts merely because callers supplied different idempotency keys.

## 5. Read-time integrity verification cost

Full digest verification remains the correctness baseline, but repeating a full-file hash on every read from an immutable object can dominate I/O.

### 5.1 Safe initial optimization

Permit a bounded storage-adapter verification cache keyed by the exact immutable storage generation identity, including:
- opaque locator plus backend generation/version identifier;
- expected `content_digest` and byte length;
- artifact representation/format contract version;
- verification algorithm/version.

On a cache miss, the adapter reads and verifies the complete stored payload before marking that exact generation verified. On a cache hit, the adapter may rely on the cached verification only if the backend guarantees that the addressed generation is immutable and cannot resolve to different bytes. Authorization is still checked independently on every consumer request; a verification cache is never an authorization cache.

Initial cache scope should be process-local/in-memory and bounded. Restart loses the cache and causes re-verification. Do not persist a verified marker as an independent source of truth or add a new database table solely for this optimization.

If the backend cannot guarantee immutable generation addressing, cache reuse is disabled and the full digest is checked for each read.

### 5.2 Future large-artifact optimization

Chunked or manifest/Merkle verification is a possible future optimization for partial reads or very large artifacts. It is not required for the initial design and is not selected now. It would require an explicit versioned manifest contract, chunk identity/order/length, root digest, completeness semantics and consumer compatibility rules. It must not be introduced as an undocumented shortcut around R18's full content identity.

**Decision recommendation:** full verification once per immutable generation per process/host, with a bounded adapter-local cache only where immutability is guaranteed. Defer chunked/Merkle manifests until measured evidence demonstrates a material need.

## 6. PostgreSQL and artifact-store backup/restore skew

PostgreSQL WAL/PITR and artifact snapshots may represent different instants. A restored database may contain FINALIZED references to objects absent from the restored artifact snapshot, or the storage snapshot may contain objects whose metadata was rolled back.

### 6.1 Restore barrier

After a restore, the Research State Store remains in a recovery/degraded mode until BOTH of these are complete:
1. PostgreSQL recovery/PITR is complete and its restore point/epoch is recorded;
2. the artifact backend restore is complete and its inventory/restore manifest is declared complete for the corresponding recovery operation.

No consumer may treat unresolved artifact references as reusable while the restore barrier is open. Do not classify missing objects while the storage restore is still incomplete.

### 6.2 Reconciliation after the barrier

After both restore sides are declared complete:
- every FINALIZED metadata reference is checked against the exact immutable object generation, digest and length;
- an object missing after the completed restore is marked unavailable and the associated FINALIZED generation transitions to `QUARANTINED`, preserving all metadata and lineage;
- a digest/length mismatch also causes `QUARANTINED`;
- a storage object with no matching restored metadata is an orphan; it is retained for investigation and is not adopted automatically;
- no missing/corrupt object is automatically marked `INVALIDATED`, because the evidence indicates a storage/recovery integrity problem, not necessarily a semantic input change.

Because R18 terminal dispositions are irreversible, later recovery of the original bytes does not reverse QUARANTINED. A new artifact generation must be created and verified, with an explicit recovery/supersession link. This preserves the history of the failed restore state.

### 6.3 Backup consistency objective

R20 does not select WAL archive technology, snapshot product, RPO/RTO, retention or orchestration. The later deployment profile must define a recoverable checkpoint protocol that binds a PostgreSQL restore point to the artifact inventory/manifest, and demonstrate it with restore tests. Merely taking two periodic backups and hoping their timestamps align is insufficient.

**Decision recommendation:** after the restore barrier and complete inventory, missing finalized objects transition to `QUARANTINED`, never auto-invalidated or silently recomputed. Until the barrier closes, keep the store unavailable for artifact reuse.

## 7. Initial non-production backend profile — evidence gate

R19 compared private POSIX storage, object storage, shared/network filesystems and database payload storage. Owner clarified the deployment topology on 2026-12-23: the Pi Shadow research system runs on one computer; bots run on a different computer. Therefore the Research State Store and its artifact backend are a **single-host research profile**. The bot computer is a separate downstream execution plane, not a second Research State Store node or a distributed research worker. The exact target filesystem/provider and its durability semantics still require verification.

Backend selection must therefore follow this gate:
- **Single-host profile:** private POSIX filesystem may be selected only if V3's first non-production execution is explicitly single-host and the target filesystem supports the required create-without-overwrite, atomic publication, file fsync, directory fsync and crash-recovery semantics verified by tests.
- **Multi-host profile:** evaluate object storage first, using a specific provider only after verifying immutable generation/version addressing, conditional create, multipart completion, read-after-write behavior, checksum semantics and restore inventory behavior.
- **Shared/network filesystem:** do not select by assumption; require direct tests of lock, rename, fsync, cache-coherence and failure semantics on the exact implementation.

No actual backend can be safely picked from the current evidence alone. This is a genuine Owner/deployment-context gate, not a reason to guess. Choosing a backend also does not authorize deployment or runtime integration.

## 8. Proposed DDL gate checklist

DDL/schema work should not start until these are resolved:

- [ ] Owner accepts or revises the §2 exact-identity orphan-adoption rule.
- [ ] Owner accepts or revises slot-level `CONFLICT_HOLD` and its explicit operator-gated resolution.
- [ ] Owner accepts or revises same-`artifact_key` idempotency precedence and one-active-DRAFT rule.
- [ ] Owner accepts or revises the process-local immutable-generation verification cache; chunked/Merkle manifests remain deferred.
- [ ] Owner accepts or revises the restore barrier and post-restore QUARANTINED disposition.
- [ ] Owner identifies the intended first non-production topology: single-host or multi-host. The backend is then selected against that topology and tested semantics.
- [ ] The chosen backend's publication, immutable-generation, verification and recovery guarantees are supported by primary provider/filesystem documentation and targeted tests.
- [ ] The backup/restore checkpoint and artifact-inventory consistency protocol is specified for the chosen backend.

Passing this gate permits a bounded PostgreSQL schema/storage-adapter design task. It does not itself authorize DDL execution, runtime integration, Lab/Production activity, V2 reader/worker migration or deployment.

## 9. Explicit non-decisions and safety

R20 does not select exact SQL schema, table/column names, indexes, partitioning, digest algorithm, canonical serialization, file format, cache persistence, chunk size, object-store provider, filesystem path/layout, retention, deletion, garbage collection, backup product, RPO/RTO, service topology, credentials, access broker or runtime deployment.

Ledger v3 remains unchanged. Research State Store records and artifact locators do not grant data access. `get_observation_territory()` remains the sole authority for observation territory. No raw/guarded market data, Lab, database, runtime or Production resource was accessed. No code, DDL, tests, benchmark, crash simulation or restore test was run for R20.

## 10. Recommendation

Accept the five recommended physical rules in §§2–6 as the proposed R20 risk closure. Keep the backend profile open until the Owner identifies the initial non-production topology and the actual target filesystem/provider can be evaluated. Only after these points are accepted should the project proceed to a minimal DDL and storage-adapter design.

**Current status: PROPOSED — NOT APPROVED.**

## 11. Additional DDL constraints identified during Owner review

These constraints refine the future schema design; they do not authorize DDL or implementation.

### 11.1 Explicit provenance edge for orphan-payload adoption

The artifact-generation record (or a dedicated append-only lineage edge) must include a nullable reference such as `adopted_payload_from_generation_id`, self-referencing the source artifact generation. It is populated only when the current ATTEMPT adopts an orphan immutable payload under §2.2.

The schema and transaction protocol must enforce all of the following:

**Enforcement recommendation:** use an append-only generation lifecycle-event table as the historical authority and a controlled PostgreSQL transition/adoption function (with row locking on the source generation) as the only permitted writer. At adoption creation/finalization, the function checks that no `FINALIZED` event has ever existed for the source generation and that no `QUARANTINED` event exists; the same transaction inserts the adoption edge and event. Database privileges/triggers must prevent bypass through direct event or generation-state writes. A derived `ever_finalized` flag may be maintained only by this same append-only event writer as an optimization, never as an independently mutable truth. A plain CHECK constraint or foreign key alone is insufficient.

- The source generation was **never FINALIZED**. This must be verifiable from immutable lifecycle history, not inferred only from its current status.
- The source generation is not `QUARANTINED`, and its publication slot is not in `CONFLICT_HOLD`.
- The source reference identifies the exact immutable payload generation whose bytes were independently verified for adoption.
- The adopting generation is finalized under the new ATTEMPT and its current fencing token; the source ATTEMPT/DRAFT is not revived, rewritten or marked FINALIZED.
- The adoption edge is not the ordinary R18 parent-input/reuse edge. Normal reuse continues to reference an already-FINALIZED eligible artifact through the standard parent lineage. The dedicated adoption reference exists only to preserve the provenance of a pre-finalization orphan payload.

The DDL design must choose a representation that can enforce these rules transactionally (including lifecycle-history checks that cannot be expressed as a simple foreign key alone). If the required source history is incomplete or ambiguous, adoption is refused.

### 11.2 Append-only CONFLICT_HOLD release audit

A `CONFLICT_HOLD` release must be represented by an append-only resolution event referencing the original sanitized incident ID and the relevant internal slot identity. A bare mutable operation such as `UPDATE publication_slot SET state = 'OPEN'` is not an acceptable source of truth.

The event must record, at minimum, the resolution event identity, incident reference, controlled resolution reason, actor/authority reference, timestamp and resulting disposition. Sensitive internal details remain in private runtime records; public/project summaries follow R18 redaction.

The slot's current operational state may be maintained as a transactionally updated projection/cache, but it is derived from the append-only incident and resolution history. In one PostgreSQL transaction, the system must append the authorized resolution event and update the projection. If the event cannot be appended, the hold remains effective. Repeated or conflicting release events must be idempotently rejected or explicitly represented; they must never erase the original incident.

The exact operator role and resolution workflow remain unselected and require the appropriate Owner decision. This event is an audit/control record, not a production approval or access grant.

These two requirements are additional DDL acceptance criteria and must be carried into any later schema proposal.


## 12. Owner-confirmed deployment topology (2026-12-23)

The Owner confirmed: “системата работи на един компютър на друг се пускат ботовете” — the research system operates on one computer; bots are run on another.

Architecture interpretation:

- The V3 research engine, PostgreSQL Research State Store and private artifact storage form a single-host research deployment profile.
- The bot machine is a separate downstream execution plane. It is not a second research host, shared Research State Store node, or reason by itself to choose object storage.
- Initial artifact backend recommendation: private local POSIX filesystem, accessed only through the storage adapter. Locking this choice remains conditional on verifying the actual target filesystem's durability and crash semantics.
- Do not expose PostgreSQL or the research artifact directory directly to the bot machine by default. A future bot-delivery mechanism must transfer only the specifically authorized downstream outputs, with its own integrity, authorization and audit contract. No such mechanism is selected here.
- This topology clarification does not constitute Owner acceptance of the five R20 risk rules, approval of a physical schema, DDL, implementation, deployment or any Production action.

## 13. POSIX durability proof required before adapter/DDL implementation

The single-host topology makes a private local POSIX filesystem the preferred initial backend candidate, but it is not yet a proven backend. Before any DDL/storage-adapter implementation is based on POSIX semantics, run a small targeted test on the **actual intended host OS and target filesystem** covering:

1. atomic same-filesystem rename/publication visibility (consumers see either no final object or the complete final object, never a partial final object);
2. file fsync followed by directory fsync ordering and durability after process/host interruption to the extent testable in the target environment;
3. no-overwrite creation/publication under concurrent attempts (the losing writer must receive an explicit conflict and must not replace bytes);
4. staging and final locations are on the same filesystem where atomic rename is relied upon;
5. read-back digest/length verification after publication and after a controlled restart.

Record OS, filesystem type/mount options, test method, observed results and limitations in a sanitized evidence report. Do not claim that a process-kill test proves power-loss durability; distinguish what was actually tested. No test has yet been run because the actual target host/filesystem has not been inspected in this task. If any required guarantee fails or is unknown, do not implement against assumed POSIX semantics; reassess the backend.

## 14. Bot-plane export boundary (separate from research storage)

The bot computer is a separate downstream execution plane. It must not mount the Research State Store artifact directory or connect directly to the research PostgreSQL database as an ad hoc shortcut.

Any future delivery mechanism must be an explicit export/import boundary with at least:

- a versioned export manifest identifying the authorized output package, artifact kind/contract version, source artifact identity, content digest, byte length and completeness;
- a sender-side check that the output is eligible for downstream use under the applicable scientific/economic/human approval gates; the export itself does not create approval;
- a separate authorization decision for the specific export/recipient/purpose, independent of artifact existence or possession of a locator;
- transfer of a self-contained export package through a controlled channel, not a shared-folder mount;
- receiver-side digest/length verification and manifest/schema compatibility checks before a bot can consume it;
- an auditable receipt/result linking the received package to the source artifact and export manifest;
- fail-closed handling for missing, altered, duplicate, stale or unauthorized packages.

This is a boundary contract only. R20 does not select a transport, credentials, API, file format, signing mechanism, bot orchestration, network topology or production workflow. Ledger v3 and existing access controls remain unchanged. No bot delivery interface is authorized or implemented by this document.

## 15. Backup/restore checkpoint protocol requirement

The restore barrier in §6 needs a concrete checkpoint identity before a deployment-specific backup implementation can be designed. The future protocol must create a coordinated recovery checkpoint that binds:

- a PostgreSQL recovery anchor (for example a recorded WAL/PITR LSN or equivalent database restore identifier);
- an artifact inventory/manifest covering every immutable generation referenced by finalized metadata at that checkpoint, with locator generation, digest and byte length;
- the completion status of both database and artifact snapshots;
- a unique checkpoint ID and declared consistency epoch;
- a restore verification report confirming that the restored PostgreSQL state and restored artifact inventory correspond to the same checkpoint.

The checkpoint protocol must prevent declaring a backup set recoverable until both sides are complete and reconciled. A backup taken on one side without the corresponding other side is an incomplete recovery set. After restore, keep the store unavailable for reuse until the §6 restore barrier and full reference reconciliation finish; missing/corrupt finalized objects become QUARANTINED, not automatically invalidated or silently recomputed.

The exact WAL archiving/PITR tool, snapshot mechanism, manifest storage, RPO/RTO, retention and operational runbook remain open. No backup/restore test or actual backup operation has been performed for R20.

## 16. Updated gate status

**Resolved by text/topology:**
- single-host research engine with a separate bot execution computer;
- adoption provenance reference and append-only CONFLICT_HOLD resolution audit;
- historical non-finalization enforcement direction;
- explicit rule that no QUARANTINED generation is eligible for orphan adoption;
- bot-plane export/import boundary requirements;
- required PostgreSQL/artifact coordinated checkpoint contents.

**Still pending before DDL/adapter implementation:**
- Owner sign-off on R20 §§2–6 and §11–15, including orphan adoption, slot hold, idempotency precedence, verification cache, restore handling and the new boundary requirements;
- actual-host POSIX durability test and reviewed evidence report;
- selection of the exact backup/restore mechanisms and a tested coordinated checkpoint/recovery procedure;
- definition and separate approval of the concrete bot export interface if/when bot delivery becomes an active task.

The topology is resolved, but POSIX backend semantics are not yet proven. Textual specification is not a substitute for the host-level durability test.
## 17. Confirmed target operating system (2026-12-23)

The Owner confirmed that the single-host V3 research computer will run **Ubuntu 26.04 LTS**.

This fixes the target OS for the initial POSIX durability evaluation, but it does not identify the actual filesystem or its mount/durability configuration. Do not assume ext4 or any other filesystem from the OS choice alone. Before the test, identify the filesystem backing the intended artifact directory and record at least:

- filesystem type and source device/volume;
- mount point and mount options;
- whether staging and final publication paths are on the same filesystem;
- relevant storage/virtualization layer where known (for example local disk, RAID, LVM, virtual disk, network-backed volume).

Use read-only host inspection for identification (for example `findmnt -T <artifact-directory> -o TARGET,SOURCE,FSTYPE,OPTIONS`, `stat -f -c %T <artifact-directory>`, and `lsblk -f`). The target artifact directory has not yet been selected/verified in this review, and no host inspection or POSIX durability test has been performed.

The targeted test in §13 must run on that actual Ubuntu 26.04 LTS host and actual target filesystem. OS identification alone is not evidence that rename/fsync/no-overwrite/crash guarantees pass.
## 18. Two additional implementation-gate clarifications

### 18.1 Atomic no-overwrite publication is not ordinary POSIX rename

R20 §13.3 must not treat standard `rename(2)` as a no-overwrite primitive: on POSIX/Linux it normally replaces an existing destination. The adapter must use and test a specific no-replace publication idiom on the actual Ubuntu 26.04 LTS kernel and target filesystem.

Preferred Linux candidate: `renameat2(..., RENAME_NOREPLACE)`, but only if the syscall and target filesystem support the required semantics. A possible fallback for regular files is `link(staging, final)` followed by `unlink(staging)`, handling `EEXIST` as a publication conflict; this requires same-filesystem hard-link support and must be tested on the actual mount. It must not be assumed to work on every filesystem, network/virtualized mount or storage layer.

The adapter must never silently fall back to ordinary overwriting `rename(2)`. If the selected no-replace primitive is unsupported or its guarantees cannot be demonstrated, publication fails closed and the backend profile must be reassessed. Tests must include concurrent publishers targeting the same final name, verify that exactly one succeeds, verify the losing writer receives an explicit already-exists/conflict result, and verify that the winner's bytes remain unchanged. Durability ordering still requires the appropriate file and containing-directory fsync operations after publication.

### 18.2 Checkpoint manifest and recoverability publication order

The checkpoint protocol in §15 must use an explicit non-recoverable preparation phase and a final recoverability commit. The required order is:

1. Establish a consistent PostgreSQL checkpoint boundary/recovery anchor and define the database snapshot whose finalized artifact references are in scope. Prevent ambiguity from concurrent finalizations by using a documented snapshot/barrier protocol.
2. Capture the complete immutable artifact-generation set referenced by that database boundary, including each immutable locator generation, digest and byte length. Verify that every referenced object exists and matches the inventory before the inventory is declared complete.
3. Persist and durably complete the immutable artifact inventory/manifest, with its own identity/digest.
4. Only **after** the inventory is complete, create the checkpoint record binding the PostgreSQL recovery anchor to that exact manifest identity/digest and checkpoint ID. The checkpoint record is initially `PREPARING` / not recoverable.
5. Complete and verify the corresponding PostgreSQL and artifact snapshots/backup products, preserving the bound checkpoint identity.
6. In a final transaction, mark the checkpoint `RECOVERABLE` only after both snapshot completion states and the cross-store consistency verification are recorded and pass.

A crash before step 4 leaves no bound checkpoint record; a crash after step 4 but before step 6 leaves a non-recoverable `PREPARING` checkpoint. Neither state may be advertised or selected as a valid recovery set. The recoverability transition is the final publication point and must be append-only/auditable; it must not be inferred from the presence of a partial manifest or one completed backup side.

The implementation must prove that the database recovery anchor and artifact inventory refer to the same logical checkpoint boundary. If the chosen PostgreSQL backup method or artifact snapshot mechanism cannot establish that relationship, the checkpoint is not recoverable and the protocol must be redesigned before implementation.
## 19. Owner decision — external append-only checkpoint journal (DL-035)

The Owner has accepted Option A: an **external append-only checkpoint journal** is the authoritative record of checkpoint preparation and recoverability, outside the PITR recovery boundary of the PostgreSQL Research State Store. See DL-035.

Here, **external** is a logical/recovery-boundary distinction. It means the journal's authoritative history must not exist solely inside the PostgreSQL database that may be restored to an earlier PITR point. It does **not** require a second physical disk, server, database engine or storage product. No additional hardware or storage capacity is implied by this decision.

The journal is a small control/audit record, not a second copy of the research artifacts. It binds a checkpoint ID to the exact PostgreSQL recovery anchor/backup identity and the complete immutable artifact inventory/backup identity. It records append-only lifecycle evidence, including preparation and the final recoverability decision.

At minimum, the physical protocol must ensure:

1. a unique checkpoint ID and monotonic/fenced journal sequence;
2. a PREPARING entry binds the already durable artifact-manifest identity/digest and the intended PostgreSQL recovery anchor/backup identity;
3. database and artifact backup products are independently completed and verified against that binding;
4. a final append-only RECOVERABLE entry is published only after both sides and their cross-store consistency verify;
5. journal append publication is durable and integrity-verifiable, and concurrent/retried writers cannot reorder, overwrite or equivocate about checkpoint state;
6. after restore, the journal is consulted independently of the PITR-restored database, and the selected checkpoint is accepted only if its journal record, PostgreSQL recovery result, artifact inventory and restored objects all reconcile;
7. the journal itself has an explicit backup/recovery/reconciliation plan. Loss, truncation, corruption or an unavailable journal must fail closed; it must never be reconstructed by trusting the PITR-restored database alone.

The exact journal storage location, file/database format, publication primitive, replication or backup target, cryptographic mechanism, retention, RPO/RTO and implementation remain OPEN. The journal may be placed on the existing host/storage if its durability and recovery contract are proven; this decision does not assert that co-location protects against physical device loss. No extra storage purchase is currently required or authorized by DL-035.

R21's disposable proof of concept provides initial evidence for this logical model, but does not prove a production journal implementation. R22 should now refine the journal lifecycle, fencing, durable append, backup/recovery and checkpoint-selection protocol without drafting DDL or implementing an adapter. Power-loss durability and data-volume device-specific behavior remain NOT VERIFIED.
## 20. R21 evidence and subsequent Owner resolution of checkpoint authority

R21 execution evidence and its independent review are recorded in:
- [R21 POSIX and checkpoint evidence](V3-RESEARCH-ARCH-001-R21-POSIX-AND-CHECKPOINT-EVIDENCE.md) on the R21 task branch;
- [R21 independent review](V3-RESEARCH-ARCH-001-R21-INDEPENDENT-REVIEW.md) on the R21 review branch.

R21 is **PASS WITH LIMITATIONS**. The tested Ubuntu 26.04 LTS / ext4 OS-volume results support the tested no-overwrite publication and atomic-visibility behavior. The data-volume device remains NOT VERIFIED; power-loss/device-cache durability remains NOT VERIFIED. The PostgreSQL/artifact checkpoint proof of concept passed with limitations and exposed the checkpoint-register/PITR boundary issue.

The Owner subsequently resolved the logical authority choice by accepting an external append-only checkpoint journal under **DL-035**. R20 §19 records the scope and limits of that decision. The proposed protocol clarification is in [R22](V3-RESEARCH-ARCH-001-R22-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md).

This resolves the **logical authority direction** for R21-F01, but does not prove or select the journal's physical backend, placement, append primitive, replication/backup mechanism, retention or RPO/RTO. Those remain open. R20 remains PROPOSED — NOT APPROVED as a complete physical design; no DDL or adapter implementation is authorized.