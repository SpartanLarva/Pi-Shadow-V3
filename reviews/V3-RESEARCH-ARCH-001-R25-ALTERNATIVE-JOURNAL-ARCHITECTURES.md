# V3-RESEARCH-ARCH-001-R25 — Alternative and hybrid checkpoint-journal architecture comparison

**Date:** 2026-12-23  
**Author:** ChatGPT — architectural analysis  
**Baseline:** DL-035; R22-R1; R23 independent review; R24 report and independent review  
**Status:** ANALYSIS / PROPOSAL — NOT OWNER-APPROVED  
**Scope:** Logical/physical-design comparison only. No Lab access, code, tests, DDL, adapter, storage changes or Production activity.

## 1. Executive conclusion

There is no reason to force a binary choice between R24 candidates A and B. They are two low-level event-representation patterns, not an exhaustive architecture set. A layered design can use immutable payload/event objects (B's strength), a compact commit-order structure (A's strength), and a rebuildable read index without creating a second source of truth.

The most promising next candidate to investigate is:

> **Candidate C — immutable event candidates + a committed-head chain + a rebuildable derived index.**

A useful second candidate is:

> **Candidate E — immutable event payloads + a compact append-only commit manifest, with a rebuildable index.**

Candidate D, a segmented append-only journal, remains a valid option if future measured event volume or directory/file-system behavior justifies segmentation. It should not be selected merely to reduce a test's 302 files.

The previous conversational labels C and E partly overlapped: "B plus a rebuildable index" and "immutable events with a rebuildable index/snapshot" are the same broad family unless the authoritative commit representation is defined differently. This note separates them precisely and avoids counting the same idea twice.

No candidate is selected. R24 does not justify choosing A or B, and this analysis does not authorize implementation.

## 2. Fixed invariants from DL-035 and R22-R1

All candidates must preserve these requirements:

1. The checkpoint journal is authoritative for PREPARING/RECOVERABLE lifecycle state outside the PostgreSQL Research State Store PITR boundary.
2. A checkpoint is selectable only when a final RECOVERABLE transition binds the exact PostgreSQL recovery anchor and complete immutable artifact inventory/backup identity, and every required side independently verifies.
3. Event identity and ordering are explicit, with durable publication, integrity verification, concurrency/fencing, idempotency and recovery semantics.
4. A committed state must have one unambiguous predicate. A record or payload merely present on disk is not automatically committed.
5. The journal must fail closed on missing, malformed, mismatched or unverifiable committed data.
6. No same-device file arrangement may be described as protection against loss or rollback of the whole device.
7. No power-loss durability claim follows from SIGKILL tests.
8. No silent deletion, truncation, reassignment or adoption of an orphan is permitted without a defined, auditable disposition rule.
9. The physical anchor failure domain, storage location, format, retention, cryptographic mechanism and implementation remain unselected under DL-035.

## 3. What R24 actually tells us

R24 reported 57/57 test cases passing for both A and B on one Ubuntu 26.04/ext4 system-volume scratch filesystem. Results are accepted as reported by the R24 independent review, not independently rerun.

- A: one framed append-only journal file; 3 files in the 300-event setup; 7.25 ms single-run commit time; without the lock, 8 writers could append duplicate sequence records and the journal failed closed.
- B: immutable per-event files with no-overwrite publication; 302 files in the 300-event setup; 15.32 ms single-run commit time; the same-slot no-lock race produced one winner and seven EEXIST results.
- Both: the tested temp-write/fsync/rename/directory-fsync head update had no partial-head observations under the process-kill/concurrent-reader tests; both rejected stale head/epoch tokens in the tested scenarios; both detected event-prefix rollback when a sibling head copy was retained.
- Both: an orphan from a killed writer could be adopted by a retry with the same operation/payload; a different operation was blocked. No orphan-disposition policy was tested.
- B's valid-JSON-but-altered-content corruption path was not separately tested.
- Power-loss, page-cache loss, whole-device rollback, independent anchor, long-duration/large-scale behavior and multi-host fencing remain unverified.

The 7.25 ms and 15.32 ms numbers are one run and not a selection-grade benchmark. The 302 files are a file-count observation, not evidence of a storage-capacity problem. Actual checkpoint-event volume and retention horizon have not been established here.

## 4. Candidate definitions

### A — single framed append-only journal (R24 baseline)

- One active append-only file with framed records.
- Serialize the complete append/commit cycle with a lock or another proven single-writer/CAS mechanism.
- Maintain a separate head record binding the last committed record identity, sequence and digest.
- Torn-tail detection and explicit recovery are required.

**Strength:** compact file layout and best measured latency in R24.  
**Weakness:** append serialization is essential; torn-tail recovery and orphan ordering are more complex.

### B — immutable per-event files (R24 baseline)

- Each event is a separate immutable file, published without overwrite.
- A head record selects the committed chain tip.
- The chain binds sequence, operation identity, event digest and previous committed event.

**Strength:** no-overwrite event publication; no partially published final event; straightforward per-event verification.  
**Weakness:** more directory entries; no-overwrite does not itself provide sequence allocation, fencing, idempotency or head CAS.

### C — immutable event candidates + committed-head chain + rebuildable index

This is a refined B, not simply B with another authoritative ledger.

- Publish an immutable event candidate under a unique event/operation identity, not under a globally reserved next-sequence filename.
- Candidate includes canonical payload digest, operation identity, journal epoch and the expected parent head identity. It is not committed merely because the file exists.
- Under a single-host serialization mechanism, validate the current head and publish/advance the head to the candidate. The committed head binds exact candidate identity, digest, epoch and parent.
- Only candidates reachable from the verified committed head chain are committed.
- A local index mapping operation IDs/sequences to committed event objects is derived from the verified chain and is rebuildable. It is a cache, not a second authority.
- Orphan candidates not referenced by the head remain immutable and uncommitted. A different operation can publish a different candidate from the current head; it need not reuse the same sequence filename or delete the earlier orphan.
- Same-operation/same-payload retry may adopt an orphan only if its parent head and epoch still match the current head. If they do not, the retry creates a new candidate linked to the current head. A same-operation/different-payload request is a conflict.
- If an orphan is no longer adoptable, it remains auditable but does not block the journal. Any later garbage collection is a separate retention decision, not part of commit correctness.

**Important:** this reduces the specific R24 orphan-blocking problem by making uncommitted candidates non-sequence-reserving objects. It does not remove the need for head serialization/fencing or define retention for orphan bytes. The event/head crash gap still exists and is resolved by the commit predicate: only a durable head reference commits the candidate.

### D — segmented append-only journal

- Append framed records to one active segment under serialization.
- When a segment reaches a configured size/record threshold or is explicitly sealed, fsync it, compute a digest, and publish its immutable sealed identity.
- A compact segment manifest/head binds the ordered sealed segments and the active segment's committed offset/digest.
- A derived index may map event IDs to segment/offset for faster lookup.
- Recovery validates the sealed-segment chain and active-segment tail; a torn active tail requires explicit recovery.

**Strength:** fewer files than B for high event counts; immutable sealed history; bounded active-file size.  
**Weakness:** segment rotation, partial active-tail recovery and segment/head coordination add states and crash boundaries. A sealed segment must never be treated as committed until its manifest/head binding is durable.

This is not automatically better for the current workload. If checkpoint lifecycle events are infrequent, a segmented log may add complexity without a measurable benefit.

### E — immutable payload objects + compact append-only commit manifest + rebuildable index

This is the explicit hybrid of A and B.

- Publish the immutable event payload/object first, identified by operation identity and canonical payload digest. Payload existence alone does not commit it.
- A compact framed commit manifest records the authoritative order of committed transitions. Each commit entry binds the payload object ID/digest, operation ID, journal epoch, sequence and previous committed entry digest.
- A separate head binds the last committed manifest entry identity, sequence, offset and digest.
- The manifest is the ordered commit history; payload objects are immutable content. A rebuildable index maps operation IDs/event IDs to manifest positions and payload locators.
- If payload publication succeeds but the manifest/head does not, the payload is an orphan object. It does not occupy a manifest sequence and need not block a different operation.
- If a complete manifest record is durable but the head has not advanced, that record is an uncommitted manifest tail. Recovery must either adopt the exact same operation under the still-current parent/epoch or append an explicit auditable disposition before later commits can pass it. Do not silently skip a complete record.
- A partial manifest tail is detected and requires an explicit recovery path. The manifest/head update remains a crash-consistency problem that must be tested.

**Strength:** immutable payload publication and compact ordered commit history; index can be rebuilt; different-operation payload orphans need not block.  
**Weakness:** two durable representations (payload and manifest), plus head, create more reconciliation states. The manifest tail still needs a precise orphan/disposition rule. This is more complex than C and should be justified by demonstrated read/scale needs.

## 5. Candidate comparison

| Criterion | A | B | C | D | E |
|---|---|---|---|---|---|
| Immutable payload/event | Record framing only | Yes | Yes | Sealed segments only | Yes |
| Compact ordered commit history | Same file | Event chain | Head-linked event chain | Segmented log | Separate manifest |
| Rebuildable index | Optional | Yes | Yes | Yes | Yes |
| Per-event no-overwrite publication | No | Yes | Yes | No for active segment | Yes for payload |
| Partial active append/torn-tail handling | Yes | No event-file append | No event-file append | Yes | Yes, manifest only |
| Different-operation orphan can avoid blocking | Not by default | Not with sequence-slot naming | Yes, if candidates are identity-named and head-linked | Requires explicit disposition | Payload orphan yes; manifest tail still needs disposition |
| Number of moving parts | Low | Low-medium | Medium | Medium-high | High |
| Main extra complexity | Lock + torn tail | File count + head | Head-chain/fencing/index | Rotation + tail + manifest | Payload/manifest/head reconciliation |
| Most natural use | Very small local log | Simple immutable event set | Immutable events with low/medium volume | Large sequential history | Payload-heavy events / higher read scale |

No universal winner follows from this table. It identifies what each pattern buys and what new state transitions it introduces.

## 6. The key design improvement: separate payload identity from commit order

R24's orphan blockage is partly a consequence of assigning a global sequence slot to a candidate before it becomes committed. If an event candidate is named by a next-sequence slot, an orphan can occupy the slot that the next writer wants.

A cleaner model separates:
- **candidate identity:** operation ID + canonical payload digest (or a collision-resistant event ID);
- **commit order:** assigned only when the candidate is accepted under the current head;
- **committed truth:** the verified head-linked chain, not directory enumeration or file presence;
- **derived lookup:** rebuildable index from the committed chain.

This permits multiple immutable candidate objects to exist without making every candidate a sequence reservation. The head transition is the only operation that moves committed truth forward. The lock/CAS/fencing mechanism must ensure only one writer can advance from a given expected head.

This is the strongest reason to test C next. It directly targets R24's orphan-blocking weakness without adding a separate append-only manifest and all of E's extra recovery states.

## 7. Orphan disposition: separate cases, not one generic cleanup

The protocol should distinguish at least:

1. **Payload orphan:** immutable candidate exists but no committed head references it. A different operation may proceed. The candidate remains uncommitted and auditable.
2. **Adoptable retry:** same operation ID and same payload digest; current parent head and epoch still match. The existing candidate may be adopted.
3. **Stale candidate:** same operation but parent head/epoch has advanced. It cannot be adopted into the old position; a new candidate may be created against the current head if the operation is still valid.
4. **Operation conflict:** same operation ID with different payload digest. Fail closed and record a conflict; do not overwrite.
5. **Committed event:** reachable from the verified head chain. It is immutable and cannot be silently removed or reassigned.
6. **Corrupt candidate:** digest/identity mismatch. Quarantine or retain as invalid evidence; it must never be promoted.

The lifecycle and retention of abandoned candidates still need a defined policy. The minimum correctness rule is that they do not affect committed order and are never silently deleted or promoted. The exact quarantine/retention action is not selected here.

For E, an additional case exists: a complete manifest record beyond the committed head. It is not the same as an uncommitted payload object and requires an explicit manifest-tail disposition.

## 8. Head anchor and failure domains remain orthogonal

All candidate formats still need a latest-head authority. A local head file can protect against isolated event/manifest corruption only while it remains intact and trusted. If both journal and head are restored to the same older snapshot, the system cannot infer that newer history existed.

Possible failure-domain profiles to evaluate later, without selecting one now:
- same-device local head: lowest resource cost; protects only against selected single-file failures when the head survives;
- independent local medium/device: can survive loss/rollback of the journal device, but adds hardware and operational burden;
- remote durable anchor/replica: can survive local-device loss, but adds network, service, authorization, availability and recovery dependencies;
- periodically exported signed/hashed checkpoint receipt to another controlled system: potentially lower continuous-write cost, but its detection window and rollback guarantees must be quantified.

A periodic anchor cannot claim detection of rollback newer than its last successful external receipt. A synchronous external anchor may impose latency and availability coupling. The Owner must choose acceptable failure domain and risk after cost/benefit evidence; no option is selected in this note.

The bot computer is a separate downstream execution plane, not automatically a research journal replica. Reusing it as an anchor would require a separately designed and authorized interface, trust boundary and failure-domain analysis; no shared folder or implicit access is assumed.

## 9. What should be tested next

A bounded follow-up experiment should test C first and only test E/D if a concrete requirement justifies their extra complexity.

### C-focused tests

1. Two or more immutable candidates created against the same parent head; only one becomes reachable/committed.
2. A killed writer leaves an orphan candidate; a different operation commits successfully without deleting or reusing the orphan.
3. Same operation/same payload retry adopts a still-current orphan.
4. Same operation/same payload retry after the head advances creates or resolves to a new valid candidate without duplicate committed operations.
5. Same operation/different payload conflicts.
6. Stale head/epoch candidate cannot advance the head.
7. Rebuild the derived index from the committed head chain and compare it bit-for-bit/logically with the online index.
8. Corrupt a valid JSON field while preserving parseability; digest/chain/head verification must reject it.
9. Missing candidate, duplicate operation, sequence gap, wrong parent, wrong epoch and wrong digest fail closed.
10. Crash at candidate publication and head-update boundaries; committed predicate remains unambiguous.

### D-focused tests, only if justified

- Active segment torn tail, seal/rotation at every boundary, immutable sealed segment publication, segment manifest/head update, crash during rotation, index rebuild, and recovery with a missing/mismatched segment.
- Measure segment count, directory operations, write amplification, latency and recovery time at a realistic synthetic scale.

### E-focused tests, only if justified

- Payload published but no manifest record: different operation proceeds; retry/idempotency behavior.
- Complete manifest record durable but head not advanced: same-operation adoption and explicit different-operation disposition.
- Partial manifest tail and head mismatch.
- Index rebuild from manifest plus payload verification.
- Crash matrix across payload, manifest and head durability boundaries.

Do not repeat R24's A/B test matrix without a new question. Reuse its results as baseline.

## 10. Decision and implementation gates

Before any adapter/DDL implementation, the design must have:
- one exact commit predicate and one authority for committed order;
- explicit operation identity/idempotency and concurrency/fencing semantics;
- an orphan policy covering payload orphans and (if applicable) manifest tails;
- tested head replacement and recovery semantics for the chosen host/filesystem;
- valid-JSON corruption detection and full digest verification;
- a declared head-anchor failure domain and explicit accepted risk;
- backup/restore reconciliation compatible with DL-035;
- measured event-volume and retention assumptions.

A/B/C/D/E remain design candidates, not Owner decisions. No DDL, adapter, production journal writer, backup implementation or deployment is authorized by this analysis.

## 11. Recommendation

**Investigate C first.** It appears to be the smallest meaningful improvement over B: keep immutable event candidates, stop assigning a global sequence filename before commit, make committed order a head-linked chain, and keep the index derived/rebuildable. It directly targets R24's orphan-blocking weakness while avoiding E's extra manifest-tail state.

Keep D as the low-file-count alternative if future event-volume evidence shows B/C file count or directory behavior is a real problem. Keep E as a hybrid option if measurements show a need for a compact sequential commit manifest or faster ordered scans. Do not build E merely because combining A and B sounds comprehensive; every additional authoritative representation increases reconciliation complexity.

This recommendation is for the next experiment only, not for final architecture selection.

## 12. Status

- R24 results: accepted as reported with the limitations in the R24 independent review.
- A/B: neither selected.
- C: recommended next experiment candidate, not selected.
- D/E: retained as conditional alternatives.
- Orphan disposition: partially decomposed; final policy not selected.
- Head-anchor failure domain: open / Owner-reserved.
- Power-loss durability: NOT VERIFIED.
- Whole-device rollback/loss protection: NOT PROVIDED by R24's same-device profile.
- DDL, adapter, Lab tests and Production: not performed or authorized by this design note.
