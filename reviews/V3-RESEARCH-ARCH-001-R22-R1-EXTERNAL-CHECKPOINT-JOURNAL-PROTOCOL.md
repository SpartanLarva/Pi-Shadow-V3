# V3-RESEARCH-ARCH-001-R22-R1 — External checkpoint journal protocol (corrected revision)

**Date:** 2026-12-23  
**Status:** PROPOSED — logical protocol clarification; not a complete physical implementation approval  
**Governing Owner decision:** DL-035  
**Supersedes as current proposal:** R22 (preserved unchanged as review history)  
**Evidence:** R21 execution evidence and R21/R22 independent reviews  
**Scope:** Clarify checkpoint cut, journal integrity/fencing and recoverability failure domain. No DDL, adapter, journal writer, backup product, deployment or Production action.

## 1. Purpose and authority

R21 exposed a mismatch between PostgreSQL PITR recovery and checkpoint lifecycle records written after the selected database recovery anchor. A PostgreSQL restore to the earlier anchor cannot contain later PREPARING/RECOVERABLE rows.

The Owner resolved the authority choice in DL-035: an external append-only checkpoint journal is authoritative for checkpoint preparation and recoverability, outside the PITR recovery boundary of the Research State Store.

This revision does not ask the Owner to approve that choice again. It defines additional logical requirements needed to make the chosen model coherent. The exact journal technology, physical placement and implementation remain open.

## 2. Meaning and limits of “external”

“External” means **outside the PostgreSQL PITR recovery boundary**, not necessarily outside the research computer or physical storage device.

- The journal is not authoritative solely because a row exists in the PostgreSQL database being restored.
- It stores compact control/audit events and checkpoint bindings, not research artifact payloads.
- DL-035 does not require a second physical disk, server, database engine, cloud service or storage purchase.
- Co-location on the existing host/device is a permissible low-resource candidate for independence from PostgreSQL PITR.
- Co-location does not protect against loss of the host/device. The checkpoint's recoverability claim must name its failure domain; it must not imply protection that the selected placement does not provide.

## 3. Three bound objects

A checkpoint binds three distinct objects:

1. **PostgreSQL recovery object:** database/cluster identity, backup-set identity and exact recoverable PITR anchor/restore point.
2. **Artifact backup object:** immutable artifact manifest identity/digest and the corresponding backup/snapshot identity containing every generation referenced by finalized metadata at the checkpoint cut.
3. **Checkpoint journal object:** append-only lifecycle history and the final selector evidence binding objects 1 and 2.

The journal records the identity and verified relationship of the two backup sides. It does not replace either side.

## 4. Consistent checkpoint cut and barrier

The checkpoint cut is the logical instant at which the finalized metadata references and immutable artifact generations are defined. A consistency_epoch field alone is not proof of a consistent cut.

The protocol must establish the cut as follows:

1. Request a checkpoint barrier and acquire the current monotonic barrier/fencing epoch. The implementation must prevent new artifact-generation transitions to FINALIZED while the cut is being established.
2. Drain or explicitly resolve all finalization transactions already in flight before the barrier becomes effective. A transaction either commits before the cut and is included, or does not commit and is excluded. No ambiguous in-flight finalization may straddle the cut.
3. While the barrier is effective, establish a PostgreSQL-defined recoverable anchor/restore point and a transactionally consistent view of the finalized metadata reference set associated with that anchor. Record the exact backup/recovery identity needed to restore to that point; an arbitrary wall-clock timestamp or unbound LSN is insufficient.
4. Derive the complete artifact-generation inventory from that exact finalized reference set. Include immutable locator generation, artifact identity, content digest and byte length. Verify each referenced object before declaring the inventory complete.
5. Persist and durably complete the immutable manifest, including its identity and digest.
6. Append and durably commit CHECKPOINT_PREPARING to the external journal, binding the checkpoint ID, recovery anchor, manifest identity/digest and barrier epoch.
7. Only after the anchor and complete manifest are durably bound by the committed PREPARING event may the finalization barrier be released.

The barrier need not remain held throughout the potentially long database/artifact backup copy if the selected backup mechanism can reproduce the exact recorded database recovery anchor and the artifact snapshot is bound to the complete immutable manifest. Finalizations after barrier release belong to a later checkpoint and must not enter this checkpoint's restored finalized-reference set.

The implementation must prove that the PostgreSQL recovery anchor actually restores the same finalized-reference set used to create the manifest. If the chosen PostgreSQL backup/PITR mechanism cannot reproduce that boundary, the checkpoint is not recoverable.

The exact PostgreSQL snapshot/restore-point mechanism, barrier primitive, lock duration and handling of non-finalization metadata writes remain implementation details to be specified and tested later.

## 5. Checkpoint identity and required binding

Every checkpoint has a unique checkpoint_id and binds at least:

- journal identity and journal recovery epoch;
- event sequence and fencing/barrier epoch;
- PostgreSQL cluster identity, backup-set identity and exact recovery anchor/restore point;
- immutable artifact manifest identity, digest and completeness declaration;
- artifact backup/snapshot identity;
- database backup completion and verification identity;
- consistency-cut identity and the finalized-reference set represented by the manifest;
- event identity and link to the previous committed journal event.

Canonical serialization, digest algorithm/version and optional event authentication/signature remain open for the physical design. They must be versioned and unambiguous when selected.

## 6. Append-only checkpoint lifecycle

The journal records immutable events; it does not rewrite a historical event or erase a prior checkpoint state.

Minimum successful sequence:

1. CHECKPOINT_PREPARING — appended after §4 has durably bound the anchor and complete manifest.
2. DATABASE_BACKUP_VERIFIED — appended after the database backup is complete and independently verified as capable of restoring to the exact bound anchor.
3. ARTIFACT_BACKUP_VERIFIED — appended after the artifact backup is complete and every manifest generation is verified against its immutable identity, digest and byte length.
4. CHECKPOINT_RECOVERABLE — appended only after both verification events exist for the same checkpoint ID, journal recovery epoch, fencing epoch, anchor and manifest, and cross-store reconciliation passes.

The two side-verification events may occur in either order. CHECKPOINT_RECOVERABLE is the sole positive selector event. PREPARING, a manifest alone, one completed backup side, a PostgreSQL row or an unverified journal tail is never sufficient.

Failure/abandonment events may be appended, for example CHECKPOINT_ABORTED or CHECKPOINT_QUARANTINED. The final event vocabulary and retry policy remain open. No later event may rewrite or erase the earlier evidence.

## 7. Event identity, idempotency and fencing

Each append operation has a stable operation identity and canonical payload digest.

- Retry with the same operation identity and identical canonical payload returns/references the already committed event; it does not create a second logical transition.
- Reuse of the same operation identity with a different payload is a conflict and fails closed.
- Event sequence is strictly increasing within a journal recovery epoch.
- A monotonic fencing epoch prevents a stale writer from completing a checkpoint after it has been superseded.
- Append operations are serialized or use equivalent compare-and-append semantics. Last-write-wins is not permitted.
- A conflicting event for the same checkpoint/fence is an auditable incident, not an automatic winner selection.

A journal restore/rollback creates a special risk: the local sequence and fencing token may also roll back. Therefore no writer may resume after journal restore until the recovered journal head is reconciled against an independent head anchor/replica, or an explicitly authorized recovery procedure establishes a new journal recovery epoch and invalidates every pre-recovery writer token. If neither can be established, the journal remains read-only and checkpoint creation is blocked.

The exact lock, writer ownership, fencing-token storage and recovery-epoch mechanism remain open implementation choices.

## 8. Journal integrity: chain versus rollback/truncation

The journal must distinguish three properties:

1. **Record integrity:** each complete event has a verifiable digest/identity.
2. **Internal chain integrity:** each event links to the prior committed event, allowing detection of middle deletion, reordering or substitution when later links remain.
3. **Latest-head/rollback integrity:** detection that the journal has been truncated or rolled back to an earlier but internally valid prefix.

A hash chain alone provides properties 1 and 2; it does **not** prove property 3. A valid shortened prefix still forms a valid chain.

Property 3 requires comparison with an independently retained latest-head commitment/high-water mark, replica or backup anchor outside the journal copy being checked. The exact mechanism is not selected here. If no independent head anchor is available, the system must not claim valid-prefix truncation/rollback detection. It must report the limitation and fail closed whenever it cannot establish that the journal copy is current enough to authorize recovery or new writes.

A torn/incomplete trailing record is never a committed event. It may be ignored as an incomplete append only after the last committed head has been verified against the independent anchor; otherwise the journal is untrusted.

## 9. Recoverability claim and failure domain

CHECKPOINT_RECOVERABLE must carry or reference an explicit recovery profile/failure domain. At minimum distinguish:

- **Database/artifact recovery while the host and journal remain available:** the checkpoint can recover from a PostgreSQL PITR/restore problem and artifact-store inconsistency, provided the journal and required backup objects remain accessible and verify.
- **Host/device-loss recovery:** the checkpoint can recover after loss of the research host or storage device. This additionally requires independently recoverable copies of the journal and both backup sides, with a way to discover and verify those copies without relying on the lost device.

A journal stored on the same host/device can satisfy independence from PostgreSQL PITR but cannot, by itself, satisfy host/device-loss recovery. If no independent failure-domain copy is provisioned, the checkpoint must not claim host/device-loss protection. DL-035 does not require that extra copy or additional hardware; the risk profile must be explicit and separately evaluated.

The physical location and independent backup target of the journal remain open. The journal's own backup/recovery plan must specify how its latest committed head is found, verified and restored. It must not be reconstructed solely from the PITR-restored Research State Store database.

## 10. Restore and checkpoint selection

After a restore:

1. Keep the Research State Store unavailable for reuse.
2. Read and verify the external journal and its recovery epoch.
3. Verify the journal's latest head against the independent head anchor/replica when the selected profile claims rollback/truncation detection. If this cannot be done, do not silently treat the local last event as authoritative.
4. Select only a complete committed CHECKPOINT_RECOVERABLE event for the required failure domain.
5. Restore PostgreSQL to the exact bound backup identity and recovery anchor.
6. Restore the exact artifact backup identity bound by the same checkpoint.
7. Verify the full manifest and digest/length of every referenced immutable generation.
8. Reconcile all finalized metadata references in the restored database against the restored artifact generations and the recorded consistency epoch.
9. Confirm that the actual restored database recovery identity and artifact inventory match the journal binding.
10. Release the restore barrier and permit Research State Store reuse only after all checks pass.

A later journal event does not imply that an earlier PostgreSQL restore contains later database writes. Artifacts finalized after the selected anchor must be absent from the restored database's finalized-reference set; their mere presence in storage does not make them valid inputs.

Missing, altered, truncated, ambiguous or stale journal data; an unknown event; mismatched backup identity; incomplete manifest; missing/corrupt referenced object; or any reconciliation discrepancy causes fail-closed recovery. Referenced missing/corrupt finalized artifacts are quarantined under the accepted R18/R20 rules, not silently invalidated or recomputed.

## 11. Journal's own backup and recovery

The journal is a critical control-plane record and needs an explicit plan for:

- durable append/publication;
- integrity and latest-head verification;
- backup/replication and restore;
- retention and preservation of checkpoint history;
- journal recovery epoch/fencing after rollback;
- behavior when the journal or its independent head anchor is missing, corrupt, stale or unavailable.

The exact physical method is open. The method must be consistent with the declared failure domain. If the journal's only copy is on the same device as the database and artifact store, it can support the within-host recovery profile while that device remains available; it cannot protect against loss of that device.

No automatic reconstruction from PostgreSQL rows or artifact presence is allowed. If journal authority cannot be re-established, no checkpoint is selectable and no new checkpoint writer may proceed.

## 12. Resource implications

The journal stores compact event metadata, not copies of derived research artifacts. The accepted model does not itself require a second physical disk, server or database.

No storage-capacity forecast is claimed. Journal growth depends on checkpoint frequency, event volume and retention. Physical placement and any independent head/backup copy must be selected against measured capacity and the failure domain the Owner wants to cover. A low-resource same-host profile is permitted, with its host/device-loss limitation made explicit.

## 13. What R21 establishes and what remains unproven

R21 provides a disposable proof of concept for:
- keeping checkpoint registration outside the PITR-restored PostgreSQL state;
- binding a manifest to a recovery anchor;
- withholding recoverability at injected failure points before final completion;
- restoring a successful synthetic checkpoint and reconciling its artifact references.

R21 does not prove:
- a production journal implementation;
- barrier behavior under production-scale concurrent finalization;
- journal append/torn-write/rollback protection;
- independent journal backup/recovery;
- power-loss durability;
- data-volume device-specific behavior;
- concurrency/scale/retention performance;
- final journal location, format, cryptography, replication or operational policy.

The OS-volume ext4 results from R21 remain limited to the tested device and process-interruption conditions. Data-volume device behavior and power-loss durability remain NOT VERIFIED.

## 14. Remaining physical decisions and implementation gates

Still open:

- journal file/database format and physical placement;
- append serialization, fencing and recovery-epoch mechanism;
- independent latest-head anchor/replica and journal backup/restore target;
- whether the initial profile covers only within-host database/artifact recovery or also host/device loss;
- digest/canonicalization version and optional authenticity mechanism;
- retention, compaction/archive and recovery runbook;
- exact PostgreSQL backup/PITR tooling and the proof that the selected anchor restores the same finalized-reference cut;
- checkpoint barrier implementation and acceptable duration under representative workload;
- data-volume device-specific POSIX evidence;
- power-loss/device-cache evidence or explicit risk acceptance;
- backup schedule, RPO/RTO and operational policy.

No DDL, adapter, journal writer, backup implementation, Lab modification or Production action is authorized by this proposal.

## 15. Disposition

- External append-only checkpoint journal as the logical authority: **OWNER-ACCEPTED — DL-035**.
- R22 initial protocol draft: **PASS WITH LIMITATIONS; corrected by this append-only R1 revision**.
- R22-R1: **PROPOSED — ready for focused independent review; not a complete physical implementation approval**.
- Additional hardware or second physical disk: **NOT REQUIRED by DL-035**.
- Journal physical placement/failure-domain profile: **OPEN**.
- Data-volume device behavior and power-loss durability: **NOT VERIFIED**.
- DDL, adapter implementation, deployment and Production: **NOT AUTHORIZED**.
