# V3-RESEARCH-ARCH-001-R22 — Independent review

**Review date:** 2026-12-23  
**Reviewed branch:** `review/V3-RESEARCH-ARCH-001-R21-independent-review`  
**Reviewed R22 document:** `reviews/V3-RESEARCH-ARCH-001-R22-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md`  
**Governing decision:** DL-035  
**Review type:** independent architectural/documentary review; no Lab access, code, DDL, backup operation or test execution.

## 1. Verdict

**PASS WITH LIMITATIONS — accepted as a sound direction draft, NOT READY as an implementation contract.**

R22 correctly interprets DL-035: the checkpoint journal is external to the PostgreSQL PITR recovery boundary, not necessarily external to the host or physical disk. It correctly avoids imposing a second database, server or disk; separates the PostgreSQL recovery object, artifact backup object and journal; requires append-only lifecycle evidence; and makes RECOVERABLE the only positive checkpoint selector signal.

However, several properties are stated more strongly than the protocol currently defines. They must be corrected before R22 can serve as a DDL/adapter acceptance contract.

## 2. Findings

### R22-R01 — Consistent checkpoint cut and barrier lifetime are underspecified (MATERIAL)

Sections 4, 5 and 7 refer to a consistency epoch/barrier identity, a PostgreSQL recovery anchor and an artifact manifest. They do not specify the exact linearization procedure that makes these three things describe the same logical state while finalizations may continue.

R20 §18.2 already requires a documented snapshot/barrier protocol to prevent ambiguity from concurrent finalizations. R21's PoC reportedly used a barrier that blocked concurrent finalizers while the finalized set and anchor were captured. R22 should preserve that evidence rather than reducing the barrier to an identity field.

The corrected protocol must state at least:
1. how new finalizations are fenced while the checkpoint cut is established;
2. how in-flight finalizations are drained or classified;
3. which committed PostgreSQL snapshot/LSN is the cut;
4. how the complete artifact-generation inventory is derived from exactly that snapshot;
5. the precise point at which the barrier may be released without allowing a database reference to fall on one side of the cut while its artifact falls on the other;
6. how later finalizations are excluded from this checkpoint but remain eligible for a later one.

Do not assume the barrier must remain held for the entire duration of a potentially long backup. The protocol may establish and durably bind a stable snapshot/anchor plus complete manifest under the barrier, then release it, provided the backup method can later reproduce that exact recovery boundary. This must be explicit and testable.

### R22-R02 — Hash-chain wording overclaims tail-truncation detection (MATERIAL)

Section 6 says that binding each event to the previous event makes truncation detectable. A hash chain detects deletion, reordering or substitution in the middle when later committed links remain. It does **not**, by itself, detect truncation of the valid tail: the shortened journal is still a valid prefix.

The protocol must distinguish:
- internal chain integrity;
- detection of a missing/torn trailing partial record;
- detection of rollback/truncation to an earlier valid event boundary.

The third property requires an independently retained latest-head commitment/high-water mark, replica/backup comparison, or another monotonic anchor outside the journal copy being checked. If that independent anchor is unavailable, the journal cannot claim that valid-prefix truncation is detectable; recovery must fail closed or report the limitation explicitly.

This does not require choosing a second disk now. The independent-anchor mechanism and its failure domain remain a physical-design question.

### R22-R03 — Fencing and idempotency after journal rollback/recovery need a rule (MATERIAL)

Section 6 requires monotonic fencing epochs, unique checkpoint IDs and idempotent retry identity, but does not define how those guarantees survive restoring an older journal copy.

A sequence number or fence token stored only in a journal that is itself rolled back can also roll back. A stale writer could otherwise resume with a token that appears current in the restored prefix.

The protocol must require:
- a journal recovery epoch distinct from ordinary event sequence;
- no writer resumes after journal restore until the recovered journal head is reconciled with its independent head anchor/replica or an explicitly authorized recovery procedure establishes a new epoch;
- stale pre-recovery writers/tokens are rejected after that epoch transition;
- an idempotent retry with the same operation identity and identical canonical payload returns the prior committed event, while the same identity with a different payload is a conflict and fails closed.

The exact mechanism (database lock, OS lock, single-writer service, replica quorum or operator-controlled recovery) remains open.

### R22-R04 — Meaning of RECOVERABLE must name its failure domain (MATERIAL)

Sections 8 and 9 correctly leave the journal's own backup/replication strategy open and permit co-location. But the document does not distinguish a checkpoint that is recoverable from a PostgreSQL PITR mistake from one that survives loss of the physical host/device.

A journal on the same host/device can be independent of PostgreSQL's PITR timeline while still being lost with the entire device. The protocol must not imply that one status covers both failure models.

Define the recoverability claim as scoped to an explicit failure domain. At minimum distinguish:
- **database/artifact recovery within an available host/journal failure domain**; and
- **host/device-loss recovery**, which additionally requires an independently recoverable copy of the journal and the corresponding backup objects.

DL-035 does not mandate a second disk or external service. If the second failure domain is not provisioned, state that host/device-loss recovery is not provided by this checkpoint profile. This is a risk statement, not a reason to block the lower-cost profile.

### R22-R05 — Restore selector must verify journal freshness against an independent head (MEDIUM)

Section 7 selects the latest complete RECOVERABLE event after checking the event chain. Until R22-R02 is fixed, a stale but internally valid journal prefix could omit a newer checkpoint or terminal incident. The selector must verify the journal's current head/high-water mark against the independent anchor before treating the journal as authoritative. If that comparison cannot be made, it must not silently treat the last locally present event as the latest truth.

## 3. Accepted content

The following parts are sound and should be retained:
- external means outside the PostgreSQL PITR recovery boundary, not necessarily a separate physical medium;
- compact journal metadata, not artifact payload duplication;
- unique checkpoint binding across database anchor and artifact manifest/backup;
- PREPARING and side-verification events are non-selectable;
- RECOVERABLE is the only positive selector event;
- append-only failure/abandonment evidence;
- fail-closed restore and artifact reconciliation;
- no automatic reconstruction of journal authority from the PITR-restored database;
- no selection yet of journal format, storage backend, cryptography, replication, retention, RPO/RTO, DDL or adapter.

## 4. Required correction

Prepare an append-only corrected revision (R22-R1) that resolves R22-R01 through R22-R05. Preserve the Owner decision DL-035 exactly. Do not select a physical placement, require extra hardware, authorize Lab changes, or draft DDL/implementation. Keep power-loss durability and data-volume device-specific behavior as NOT VERIFIED.

## 5. Final disposition

- Owner-approved logical authority direction (DL-035): **ACCEPTED**.
- R22 as explanatory direction: **PASS WITH LIMITATIONS**.
- R22 as DDL/adapter implementation contract: **NOT READY**.
- R22-R1 correction: **NEXT ACTION**.
- Physical journal location/technology and failure-domain provisioning: **OPEN**.
- DDL, adapter, deployment and Production: **NOT AUTHORIZED**.
