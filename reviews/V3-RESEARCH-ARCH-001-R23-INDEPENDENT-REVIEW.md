# V3-RESEARCH-ARCH-001-R23 — Independent review

**Review date:** 2026-12-23  
**Reviewed execution commit:** f0edd12ac45a8360fd9cfc9553677eb658633a88  
**Execution branch:** task/V3-RESEARCH-ARCH-001-R23-journal-implementation-evidence  
**Review branch:** review/V3-RESEARCH-ARCH-001-R23-independent-review  
**Governing decision:** DL-035  
**Protocol baseline:** R22-R1  
**Review scope:** R23 task/report, R22-R1 §§4–10, R21 published evidence and R21 report. No Lab access, script execution, database operation, DDL, or physical implementation.

## 1. Verdict

**PASS WITH LIMITATIONS — R23 is a useful and appropriately bounded evidence review. It establishes that the R21 proof of concept did not implement the journal integrity protocol described by R22-R1. Pattern B is a reasonable candidate for the next isolated experiment, but it is not selected and its claimed compare-and-append advantage is overstated.**

The report's scope discipline is accepted: one Channel B file was added, retained R21 artifacts were reported as read-only, no scripts were executed, no Lab writes were made, and no state documents or Owner decisions were changed. These execution details are Claude's declarations; they were not independently reproduced from Lab during this review.

## 2. Repository and deliverable verification

Compared the R23 branch with its stated source commit 502c96820ee1ed7170032c704b8718e7e79573eb.

- R23 execution commit: f0edd12ac45a8360fd9cfc9553677eb658633a88.
- Exactly one changed path: handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R23-REPORT.md.
- Change: one added file, 181 lines; no other path changed.
- The report records both computed SHA-256 values and the matching prefixes previously published for the two retained scripts.
- R23 explicitly records the partial line-by-line coverage of posix_tests.py lines 61–155. This limitation is disclosed and those lines concern the POSIX publication tests, not the checkpoint register. It does not invalidate the report's register analysis from checkpoint_poc.py, but the review does not treat the omitted POSIX lines as independently inspected.

The commit and diff are verified from GitHub. The retained files, their actual contents and hashes, the exact four-file Lab directory, and the absence of Lab writes remain **implementer-reported**, not independently verified by this review.

## 3. R21 implementation versus R22-R1 contract

R23's central conclusion is correct: R21 proved checkpoint lifecycle ordering in a disposable PoC, not the integrity/fencing/freshness model now required by R22-R1.

The reported PoC has:
- a JSONL register with PREPARING and RECOVERABLE lines;
- append via O_APPEND, file fsync and directory fsync;
- no event sequence, previous-event digest, operation identity, journal identity, fencing epoch, recovery epoch or separate committed-head anchor;
- backup-side marker files rather than journal verification events;
- a selector that does not fully cross-check the RECOVERABLE binding, marker contents, anchor or journal freshness;
- a barrier released before manifest publication and durable PREPARING;
- no tested torn append, sub-append crash, concurrent journal writer, stale writer, valid-prefix rollback or journal restore.

Those gaps are material against R22-R1 §§4–8 and §10. In particular, R21 must not be cited as proof that the journal integrity, fencing or head-freshness contract has already been implemented.

The R21 published evidence itself describes the register as an append-only fsynced file outside the PITR-restored database and reports the checkpoint lifecycle restore PoC. R23's additional source-level detail is grounded in the retained scripts according to Claude, but the private scripts were not made available in GitHub and were not re-executed here.

## 4. Findings

### R23-R01 — No-overwrite publication is not, by itself, compare-and-append or fencing (MATERIAL)

R23 recommends B partly because an immutable event filename published with no-overwrite gives sequence-slot compare-and-append "for free". This is only true for the narrow operation of claiming an already agreed, unique destination name.

No-overwrite publication proves that two writers cannot both create the same destination successfully. It does **not** by itself:
- allocate the next contiguous sequence;
- prove that the writer's sequence is current;
- prevent a stale writer from publishing a different sequence;
- prevent gaps or orphaned higher-sequence events;
- bind the writer to the current journal recovery epoch;
- atomically advance the authoritative head;
- serialize a checkpoint's multi-event state transitions.

The next protocol experiment must specify sequence allocation and head compare-and-swap/fencing. An EEXIST result is a conflict signal, not a complete concurrency protocol. A losing writer must re-read and validate the committed head and operation identity before deciding whether to retry, return an idempotent prior result, or fail closed.

### R23-R02 — The event-then-head protocol is a valid fail-closed ordering only with a precise commit predicate (MATERIAL)

R23 correctly observes that writing the immutable event first and advancing the head second makes an event beyond the committed head an orphan rather than a committed event. This can make the two-step update unambiguous, but only if every reader and writer defines **committed** as "the independently authoritative head durably covers this exact event identity, sequence and digest."

Required conditions:
1. Event payload and identity are canonical and immutable.
2. Event publication and its containing directory are durably completed before head advancement begins.
3. Head advancement is itself atomic and durable under the selected failure model.
4. The head binds the exact event sequence, identity and digest (not merely a sequence number).
5. No writer reports success or permits RECOVERABLE selection until the new head is durably authoritative.
6. On restart, an event beyond the verified head is pending/orphaned; the system must not auto-promote it without the defined retry/reconciliation rule.
7. A head that references a missing or mismatched event is corruption and fails closed.

This is a sound candidate protocol, not an already demonstrated property. R21 did not implement or test it.

### R23-R03 — Mutable head replacement is the central unproven primitive (MATERIAL)

R23 correctly distinguishes R21's no-overwrite publication from a mutable head update. The tested plain rename control overwrote an existing destination; it did not demonstrate a crash-safe atomic replacement protocol. The R21 evidence does not establish durable atomic replacement of a head file.

Before choosing B, an isolated experiment must demonstrate:
- atomic visibility to concurrent readers during head replacement;
- no loss of both old and new valid head after process interruption at every write/rename/fsync boundary;
- correct directory-entry durability behavior after restart;
- fail-closed behavior if the head is missing, malformed, stale or inconsistent with the event set.

Do not infer these properties from the successful no-overwrite publish test. A different append-only or immutable-generation design for head commitments may be evaluated, but it must not introduce an unbounded chain of mutable pointers or a new authority without analysis.

### R23-R04 — "Independent head" must be defined by the failure domain, not only by filename (MEDIUM)

A separate head file beside the event journal can detect isolated journal-file truncation or replacement if the head remains intact and trusted. It does not detect a snapshot rollback or loss that restores/removes both files together.

The report recognizes the whole-device limitation. Preserve that distinction:
- separate file, same device: may detect single-file damage;
- independent backup/anchor in another failure domain: can detect rollback/loss of the local device, subject to its own freshness and recovery properties.

No second disk, server, cloud target or other placement is selected here. The exact head-anchor failure domain remains Owner-reserved under DL-035.

### R23-R05 — "PITR rollback protection: yes by construction" needs its stated conditions attached (MEDIUM)

The claim is valid only when the journal and authoritative head remain available, are outside the PostgreSQL PITR boundary, and pass integrity/freshness verification. Merely storing a journal file outside PostgreSQL is not sufficient if it is stale, truncated, rolled back or missing its head anchor.

Use the conditional statement consistently: **the external journal can preserve checkpoint lifecycle authority across PostgreSQL PITR rollback, provided journal/head authority and freshness are independently verified.** R21 did not test journal backup/restore or freshness.

### R23-R06 — R22-R1 barrier correction and selector checks remain mandatory (MEDIUM)

R23 correctly identifies that the R21 PoC released the finalization barrier before manifest publication and PREPARING, contrary to R22-R1 §4. The next isolated experiment must hold the barrier until the complete manifest is durable and PREPARING is durably committed under the selected journal commit predicate.

Likewise, a selector must reconcile the full event binding: PREPARING and RECOVERABLE checkpoint ID, anchor, manifest identity/digest, journal recovery epoch and fencing epoch; both database/artifact verification evidence; the journal head and its freshness. Presence-only side markers are insufficient.

## 5. Assessment of A versus B

R23's recommendation of B is reasonable as an experiment candidate because R21 provides evidence for immutable no-overwrite publication of new names. It is not a decision.

- **A (framed append-only file):** may use fewer filesystem objects, but needs explicit framing, partial-write/torn-tail handling, event integrity and concurrent append serialization. O_APPEND plus one write does not by itself prove a complete durable logical record under every interruption.
- **B (immutable per-event records):** reuses the evidenced no-overwrite primitive for event objects and avoids in-place event mutation. It still requires sequence allocation, gap/orphan handling, idempotency, fencing, an authoritative head, and a tested durable head update. It has more directory entries and filesystem metadata.
- **Both:** need a separately defined latest-head commitment to detect valid-prefix rollback. A local head on the same physical device cannot protect against whole-device loss/rollback.

Neither format should be selected until the next isolated tests provide evidence for the commit point and recovery behavior. The owner-reserved physical failure-domain choice is separate from the event-file format choice.

## 6. Next justified work

A single bounded, isolated test task is justified before selecting a journal format or adapter. It should test the core logical mechanics, not implement production code:

1. Event publication followed by head advancement, with interruption before event durability, after event durability/before head, during head publication, and after head durability.
2. Head update atomic visibility and durability; test old/new/missing outcomes after controlled process interruption. Power-loss claims remain out of scope unless actual hardware-level conditions are authorized and available.
3. Same operation/same payload retry; same operation/different payload conflict; concurrent writers; sequence gaps; stale writer after recovery-epoch change.
4. Journal corruption, tail truncation and rollback to an earlier valid prefix against a separately retained head commitment; fail-closed behavior when the anchor cannot be checked.
5. Barrier held until manifest durability and PREPARING commit, including a finalization already in flight.
6. Selector binding checks across PREPARING, RECOVERABLE, database/artifact verification evidence and current head.

The experiment should compare only the minimal candidate mechanisms needed to answer these questions. Do not select physical placement, external replication, retention, RPO/RTO, cryptography, DDL or adapter architecture. No Lab write or test execution is authorized by this review; any new isolated test task must remain within the existing explicit authorization boundary and use a new scratch directory.

## 7. Scope and safety

- DL-035 remains unchanged and in force.
- R22-R1 remains the current proposed logical protocol baseline.
- R23 selects neither A nor B and does not resolve the physical head-anchor failure domain.
- No DDL, adapter, production journal writer, backup implementation, Lab modification, deployment or Production action is authorized.
- No tests were run in this independent review.
- No CURRENT_STATE.md, NEXT_ACTIONS.md or DECISION_LOG.md update is made here.

## 8. Final disposition

- R23 execution report and repository diff: **ACCEPTED**.
- R21 source-level register findings as reported: **CONSISTENT WITH THE DESCRIBED PoC; Lab contents not independently reverified**.
- R21 as evidence for R22-R1 journal integrity/fencing/head freshness: **INSUFFICIENT**.
- Pattern B: **RECOMMENDED EXPERIMENT CANDIDATE ONLY; NOT SELECTED**.
- Pattern A: **NOT EXCLUDED**.
- R23-R01 through R23-R06: **CARRY FORWARD AS REQUIRED DESIGN/TEST CONDITIONS**.
- Physical journal/head-anchor placement and failure domain: **OPEN / OWNER-RESERVED**.
- Data-volume device behavior and power-loss durability: **NOT VERIFIED**.
- DDL, adapter and Production: **NOT AUTHORIZED**.
