# V3-RESEARCH-ARCH-001 — R20 / R22-R1 checkpoint alignment note

**Task ID:** V3-RESEARCH-ARCH-001-R30 (part C)
**Date:** 2026-12-24
**Status:** PROPOSED — documentary alignment of wording; not a decision, not a schema approval
**Aligns, without editing:** `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md` §15 and §18.2; `reviews/V3-RESEARCH-ARCH-001-R22-R1-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md` §§4–7
**Basis:** DL-035 and DL-036 (OWNER-ACCEPTED); R28 independent review; R29 report §3 and R29 independent review

## 1. Purpose and limits

R20 §18.2 and R22-R1 §6 describe the same checkpoint sequence at different granularity. R29 found the four R22-R1 events to be a PROPOSED refinement of the R20 sequence and not a conflict. This note only aligns the wording.

It adds no event type, selects no journal technology, format or serialization, decides no retry policy, and specifies no restore-test mechanics. It changes no decision in DL-032 through DL-036 and does not approve or freeze a journal event schema.

## 2. Logical phases versus journal event names

- **Logical checkpoint phases** are the steps of the protocol: consistent cut and barrier, artifact inventory and verification, immutable manifest, preparation binding, side-completion and verification of the database and artifact backups, cross-store reconciliation, and final recoverability publication. R20 §18.2 (ACCEPTED under DL-036) states their required order.
- **Journal event names** are the PROPOSED durable records of selected phases in R22-R1 §6: `CHECKPOINT_PREPARING`, `DATABASE_BACKUP_VERIFIED`, `ARTIFACT_BACKUP_VERIFIED`, `CHECKPOINT_RECOVERABLE`.
- Not every phase has a named event. The barrier, inventory, manifest persistence and barrier release are protocol steps (R22-R1 §4), not named events in either source. Cross-store reconciliation is a precondition of the final event, not a separate event.

## 3. Interpretation of R20 wording under DL-035

R20 §18.2 was written before the journal became the authority. Under DL-035:
- the R20 "checkpoint record" is interpreted as the external journal record of the checkpoint (the logical model's journal), with `PREPARING` corresponding to the preparation record;
- the R20 final "transaction" that marks the checkpoint `RECOVERABLE` is interpreted as the final journal publication (append) in the logical model, not as a PostgreSQL transaction.

This is an interpretation of wording in the logical model. It does not choose where or how the journal is physically stored.

## 4. Mapping of the two backup-side states

| R20 §15 / §18.2 | R22-R1 §6 (PROPOSED) |
|---|---|
| Completion state of the PostgreSQL snapshot/backup product (step 5; "completion status of both database and artifact snapshots", §15) | `DATABASE_BACKUP_VERIFIED` |
| Completion state of the artifact snapshot/backup product (step 5; §15) | `ARTIFACT_BACKUP_VERIFIED` |
| Step 6: both completion states, and the cross-store consistency verification, recorded and passing before the final mark | `CHECKPOINT_RECOVERABLE`, appended only after both verification events exist for the same checkpoint ID, epochs, anchor and manifest, and reconciliation passes |

R20 says the completion states are "recorded" without fixing the form of that record. R22-R1 proposes one separate event per side; the two may occur in either order. The mapping is a correspondence of meaning. It is not an Owner-approved event schema.

## 5. Status of the four event names

The four names, their count and their order constraints are PROPOSED in R22-R1 §6 (PROPOSED, not a complete physical implementation approval). They are not an Owner-approved or frozen journal schema. R22-R1 states that the final event vocabulary and the retry policy remain open, and that failure or abandonment events (for example `CHECKPOINT_ABORTED`, `CHECKPOINT_QUARANTINED`) are only examples. Freezing the vocabulary belongs to a later journal-schema decision (OWNER-RESERVED).

## 6. Sole positive selector

Under the proposed sequence the final `RECOVERABLE` event or record remains the sole positive selector. Consistently in R20 §18.2 and R22-R1 §6: a `PREPARING` record or event, a manifest alone, one completed backup side, a PostgreSQL row or an unverified journal tail is never sufficient, and the final publication is append-only and auditable.

## 7. Retained open question

"Independently verified as capable of restoring" (R22-R1 §6, `DATABASE_BACKUP_VERIFIED`) and the "restore verification report" bound in R20 §15 do not state what evidence constitutes that verification, and neither source defines a specific test procedure. Whether it requires an actual test restore, and of what scope, is **unresolved** and is not decided by this note.

## 8. Other matters left open

Failed or abandoned checkpoint retry (checkpoint-ID reuse, event count and event sequence), journal format, serialization, physical backend, retention and orphan handling remain open exactly as in R22-R1 §14 and NEXT_ACTIONS item 63.

## 9. Reference clarification (appended 2026-12-24; R31)

Failed or abandoned checkpoint retry details, including checkpoint-ID reuse, event count and event sequence, remain NOT SPECIFIED under R22-R1 §6. The separate physical and operational journal questions (format, serialization, fencing/recovery, retention and recovery arrangements) are listed in R22-R1 §14. NEXT_ACTIONS item 63 concerns the distinct Candidate C policy decisions on orphan retention/quarantine/collection, retry fairness/liveness and head-anchor failure-domain / rollback-loss risk; it does not specify failed-checkpoint retry semantics. This clarification changes no status, policy or decision.

## 10. Status addendum after DL-037 (2026-12-24; R36)

DL-037 subsequently accepted the four successful-checkpoint event names and their logical order: `CHECKPOINT_PREPARING`, `DATABASE_BACKUP_VERIFIED`, `ARTIFACT_BACKUP_VERIFIED`, then `CHECKPOINT_RECOVERABLE`; the two backup-verification events may occur in either order, and RECOVERABLE remains the sole positive selector. Therefore §5's earlier statement that the event names/count/order are only proposed is superseded to that extent.

This acceptance does **not** freeze the event envelope, event-specific payload fields, binding schema, canonical serialization, hash algorithm, physical journal format/backend, failure-event vocabulary or journal recovery implementation. Those remain open under DL-035–DL-037. No historical text above is rewritten.
