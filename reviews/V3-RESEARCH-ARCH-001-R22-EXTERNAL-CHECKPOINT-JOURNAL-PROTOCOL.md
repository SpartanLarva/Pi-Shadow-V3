# V3-RESEARCH-ARCH-001-R22 — External checkpoint journal protocol clarification

**Date:** 2026-12-23  
**Status:** PROPOSED — NOT APPROVED AS A COMPLETE PHYSICAL IMPLEMENTATION  
**Governing Owner decision:** DL-035  
**Evidence input:** R21 execution report and R21 independent review  
**Scope:** Logical/physical-protocol clarification only. No DDL, adapter, journal implementation, storage product, deployment or Production action.

## 1. Purpose

R21 exposed a recovery-boundary mismatch: PostgreSQL PREPARING and RECOVERABLE records written after a PITR recovery anchor are absent when the Research State Store is restored to that earlier anchor. R21's disposable proof of concept therefore kept the checkpoint register outside the PITR-restored database.

The Owner selected an external append-only checkpoint journal in DL-035. This document turns that decision into a testable protocol direction without selecting a storage technology.

## 2. Meaning of external

The journal is external to the **PostgreSQL PITR recovery boundary**, not necessarily external to the physical host or storage device.

Consequences:

- The journal's authoritative checkpoint lifecycle cannot be sourced solely from rows in the Research State Store database being restored.
- No second database server, physical disk, cloud service or additional storage purchase is implied.
- The journal contains compact control/audit metadata, not copies of research artifacts.
- Co-location on the existing host is permitted as a candidate, but it does not protect against loss of that host/device. The journal's own durability and recovery plan must state that residual risk.
- The journal must be readable and verifiable independently of the PITR-restored PostgreSQL database.

## 3. Authorities and data objects

There are three distinct objects:

1. **PostgreSQL recovery object** — the exact backup/recovery anchor and resulting restored database state.
2. **Artifact backup object** — the immutable artifact inventory/manifest and the corresponding backed-up immutable generations.
3. **Checkpoint journal** — the authoritative append-only control history that binds the two objects and records whether the checkpoint is selectable.

The journal is not a replacement for either backup side. It records their identities and verified relationship.

## 4. Required checkpoint binding

Every checkpoint has a globally unique checkpoint_id and binds at least:

- journal sequence and fencing epoch/token;
- PostgreSQL system/cluster identity (non-secret stable identifier), backup-set identity and exact recovery anchor (for example PITR target/LSN plus the backup identity needed to interpret it);
- immutable artifact manifest identity, digest and declared completeness;
- artifact backup/snapshot identity and verification result;
- database backup completion/verification identity and result;
- consistency epoch/barrier identity that establishes which finalized artifact references belong to the database recovery boundary;
- journal event sequence and integrity linkage to the preceding event.

The exact serialization, canonicalization, hash-chain format and cryptographic/signing mechanism remain open.

## 5. Append-only lifecycle

The journal records events; it does not update a mutable row in place.

Minimum logical event sequence:

1. CHECKPOINT_PREPARING — appended only after the artifact inventory/manifest is complete and durable, and the PostgreSQL recovery anchor and intended database backup identity are established. It binds the checkpoint ID, anchor and manifest identity/digest.
2. DATABASE_BACKUP_VERIFIED — appended only after the database backup product is complete and independently verified against the bound anchor.
3. ARTIFACT_BACKUP_VERIFIED — appended only after the artifact backup/snapshot is complete and every manifest object is verified against the bound identity/digest/length.
4. CHECKPOINT_RECOVERABLE — appended only after both verification events exist for the same checkpoint ID, same fencing epoch and same bound identities, and cross-store reconciliation passes.

The two side-verification events may be appended in either order. The final CHECKPOINT_RECOVERABLE event is the sole positive selector signal. A PREPARING entry, a manifest by itself, one completed backup side, a database row, or an unverified journal tail is never sufficient.

Failure/abandonment may be recorded through append-only events such as CHECKPOINT_ABORTED or CHECKPOINT_QUARANTINED; exact terminal-event vocabulary and retry policy remain to be finalized. No failure event may rewrite or erase prior events.

## 6. Append integrity, fencing and concurrency

The journal writer must provide the following logical guarantees:

- monotonically ordered sequence within the journal;
- unique checkpoint IDs and idempotent retry identity;
- a monotonic fencing epoch/token so a stale writer cannot append a valid completion after a newer owner has superseded it;
- append serialization or equivalent compare-and-append semantics;
- each event binds to the prior committed event identity, so truncation, reordering or substitution is detectable;
- an event is considered committed only after its complete record is durably published and read-back/integrity verified under the chosen backend's semantics;
- torn/incomplete trailing records are ignored as uncommitted and must never be interpreted as a valid state transition;
- conflicting records for the same checkpoint/fence fail closed and raise an auditable incident; they are not resolved by last-write-wins.

Exact locking, fencing storage, file framing, fsync/rename strategy and crash-tail recovery are implementation choices requiring a later design and actual-backend tests.

## 7. Checkpoint selection and restore protocol

After a restore:

1. Keep the Research State Store unavailable for reuse.
2. Read and integrity-verify the external checkpoint journal independently of the PITR-restored PostgreSQL database.
3. Select only a checkpoint with a complete, committed CHECKPOINT_RECOVERABLE event whose event chain and fencing history verify.
4. Restore PostgreSQL to the exact bound recovery anchor/backup identity.
5. Restore the exact artifact backup identity bound by the same checkpoint and verify the full manifest, digest and byte length of every referenced immutable generation.
6. Reconcile all finalized metadata references in the restored PostgreSQL state against the restored artifact generations.
7. Confirm that the restored database recovery identity and artifact inventory match the journal binding and consistency epoch.
8. Only then release the restore barrier and permit Research State Store reuse.

A later checkpoint event in the journal does not imply that an earlier PostgreSQL restore contains later database writes. The selected checkpoint must bind the exact recovery anchor actually restored. Objects finalized after that anchor must be absent from the restored database's finalized reference set; unreferenced later artifact bytes do not become valid inputs merely because they exist.

Missing, altered, truncated, ambiguous or unavailable journal data, an unrecognized event, mismatched backup identity, incomplete manifest or any reconciliation discrepancy causes fail-closed recovery. Referenced missing/corrupt finalized artifacts are quarantined under the accepted R18/R20 rules; they are not silently invalidated or recomputed.

## 8. Journal durability and its own recovery

The journal itself is a critical control-plane record. It requires its own explicit:

- durable append/publication semantics;
- integrity and truncation detection;
- backup/replication strategy and restore procedure;
- retention and checkpoint-history preservation;
- recovery/reconciliation procedure when the journal is missing, corrupt, stale or unavailable.

The journal's backup/recovery is independent of the PostgreSQL PITR timeline. It must not be reconstructed solely from the PITR-restored database. Whether the journal is mirrored to another directory, another device, another host or another service is NOT SELECTED by DL-035 or this proposal.

If the journal and its independent recovery evidence are lost or cannot be reconciled, no checkpoint is selectable until an explicitly authorized recovery procedure re-establishes trustworthy journal authority. No automatic inference from artifact presence or PostgreSQL rows is allowed.

## 9. Resource implications

The journal stores compact metadata/event records, not artifact payloads. DL-035 does not require a second physical disk or a separate database server.

However, no quantitative storage forecast is claimed. Journal growth depends on checkpoint frequency, event volume and retention. Its physical location and independent backup target must be selected against measured capacity and the required failure model. Placing it on the same device is a valid low-resource candidate for PITR-boundary independence, but does not protect against device loss.

## 10. What R21 proves and does not prove

R21 provides a disposable proof of concept that:
- kept checkpoint registration outside the PITR-restored PostgreSQL state;
- bound a manifest to a recovery anchor;
- withheld recoverability when failure was injected before final completion;
- restored a successful checkpoint and reconciled its synthetic artifact references.

R21 does NOT prove:
- a production journal implementation or its crash/torn-write semantics;
- journal power-loss durability;
- independent backup/recovery of the journal;
- data-volume device behavior;
- concurrency/scale/retention performance;
- final physical placement, format, cryptography, replication or operational policy.

## 11. Remaining decisions and implementation gates

Still open:

- exact journal storage/format/backend and physical placement;
- whether journal records are mirrored synchronously or backed up asynchronously, and the acceptable failure window;
- append serialization and fencing implementation;
- integrity-chain and optional authenticity/signature mechanism;
- journal retention, compaction/archive and recovery runbook;
- checkpoint barrier/concurrency duration policy;
- data-volume device-specific POSIX evidence;
- power-loss/device-cache durability evidence or explicit risk acceptance;
- backup product, PITR tooling, RPO/RTO and operational schedule.

No DDL, adapter code, journal writer, backup implementation, Lab modification or Production action is authorized by this proposal.

## 12. Recommendation

Accept the external append-only journal as the logical authority model under DL-035, and keep physical placement deliberately minimal until storage capacity and failure requirements are measured. Before DDL, convert the remaining open items into a concrete, testable physical protocol and verify the selected journal backend's append, fencing, integrity, crash recovery and independent backup behavior.

**Disposition:** R22 is a proposed clarification based on an Owner-approved direction. It does not itself close R20 or authorize implementation.
