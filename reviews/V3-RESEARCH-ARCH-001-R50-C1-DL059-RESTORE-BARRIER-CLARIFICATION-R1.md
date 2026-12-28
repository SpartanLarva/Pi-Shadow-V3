# V3-RESEARCH-ARCH-001-R50-C1 — DL-059 restore-barrier clarification (F4), correction R1

**Status: PROPOSED SUCCESSOR CLARIFICATION — NOT YET APPROVED AS A REPLACEMENT FOR THE DL-058-PINNED BASELINE.**

**Successor of (append-only; not edited):** `reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION.md` (R55-C2 proposal, blob `b5406767971d1904bb250fbddfa40e4aaa238166`), kept as historical evidence. The R55-C2 independent review (ref `review/V3-RESEARCH-ARCH-001-R55-C2-independent-review`, commit `a627b4ad1f0c1bf5e757fbe5bca72524aa0d2631`) returned FAIL — CORRECTION REQUIRED with findings R55-C2-01 (major) and R55-C2-02 (minor). This R1 document corrects only those two findings: sections 6.1 and 6.2 and traceability row 8 (new row 9 added). Everything else is carried over from the original.

DL-059 is OWNER-ACCEPTED. The exact text of this document is PROPOSED: it awaits independent review and any required Owner acceptance. It does not edit, replace or supersede the pinned baseline, and nothing here is merged into it. It authorizes no SQL, database, Lab, runtime, rollout, deployment or Production activity.

**Task:** V3-RESEARCH-ARCH-001-R55-C2-R1 (contract documentation only)
**Date:** 2026-12-28
**Scope:** the ordinary initial-profile F4 writer `rss.transition_artifact_attempt` only.

## 1. Baseline and decisions

| Item | Identity |
|---|---|
| Baseline (DL-058, OWNER-ACCEPTED 2026-12-28) | `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`; preserved unchanged |
| Decision clarified | DL-059 (OWNER-ACCEPTED 2026-12-28): restore-barrier alternative A for F4 |
| Original R55-C2 proposal | `reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION.md`, blob `b5406767971d1904bb250fbddfa40e4aaa238166`; not edited |
| Origin of the question | R55 report section 4.4 (alternatives A, B, C) and R55 independent review finding R55-F4 |

All baseline line numbers below refer to blob `1f02e388…` as read for this task; they are not stable if the document changes.

## 2. The F4 rule exactly as DL-059 states it

1. `rss.barrier_open()` is a start-of-call gate, checked first in the common prologue and F4 step D-1, before any slot or attempt lock.
2. There is no second barrier check under the slot lock.
3. If the barrier is open, R1 (`REJECTED_RESTORE_BARRIER`) takes precedence, including for an unknown attempt id.
4. The required in-flight exclusion is procedural: stop admission of new application-writer operations; wait for every already-started writer transaction to complete (commit or rollback); only then open the barrier; keep application writers stopped until `RECONCILIATION_CLOSED`; then re-enable them.
5. The concrete mechanism is NOT SELECTED and NOT VERIFIED.

DL-059 itself states that it resolves only the F4 restore-barrier ordering choice, that it does not add a second check, change F4 SQL, change the slot and attempt lock order, or establish that a database check serializes with the barrier.

## 3. The statements involved

| Where (baseline line) | Statement (verbatim or exact paraphrase) | Role |
|---|---|---|
| §7.4 P0 item 1 (1383) | "`rss.barrier_open()` must be false, else return `REJECTED_RESTORE_BARRIER` (reads only; no mutation). Restore functions F9 are the sole exception." | The common prologue's existing pre-lock check; listed before item 2 (acquire locks, line 1384) |
| §7.9a D-1 (1871) | "P0: restore barrier closed → R1; Existing common prologue; reads only" | Governing F4 wording; first step before D-2 |
| §7.9a matrix row 1 (1936) | "any; restore barrier open → R1; first step that decides D-1" | Confirms R1 precedence for any attempt id |
| §6.6 "Limits of database enforcement" (1002) | "The barrier blocks writers only because every writer function checks `barrier_open()` under the slot lock. That cannot stop a writer already in flight …" | Contrary statement as it purports to describe F4 |
| §8.1 last row (2133) | "Restore barrier opened with a writer in flight: Not preventable by the database; handled by the procedural writer-stop step (§6.6); every function checks `barrier_open()` under the slot lock." | Contrary statement as it purports to describe F4 |

## 4. Three things that must stay distinct

1. **The common prologue's existing §7.4 pre-lock check.** It is part of the accepted baseline text and is unchanged in meaning.
2. **DL-059's explicit Owner decision for F4.** It confirms that for F4 this pre-lock check is the only barrier check, and that D-1 stays first.
3. **The contrary "under the slot lock / every function" wording in §§6.6 and 8.1,** insofar as it purports to describe F4. DL-059 supersedes it for F4 (its recorded effect). It is not inferred to be correct or incorrect for any other writer.

This addendum makes no ordering decision for other writers. §7.4 P0 is worded for every artifact-side function and every research writer that mutates artifact-visible state; this addendum neither confirms nor changes that for any function other than F4.

## 5. Operational sequence (procedural; outside the database barrier check)

For a restore, the contract's required sequence is:

a. stop admission of new application-writer operations;
b. wait until every already-started application-writer transaction has committed or rolled back;
c. only then open the restore barrier;
d. keep application writers stopped throughout restore and reconciliation;
e. after `RECONCILIATION_CLOSED`, re-enable application writers.

This sequence is a procedural control. It is not performed or proven by `rss.barrier_open()`, by the slot lock, or by any second read. The database barrier check, wherever it is placed, cannot stop a writer already in flight (the existing statement of §6.6 and §8.1, which remains true) and observes only committed rows. Barrier consistency with a writer therefore depends entirely on steps a and b having been completed before step c.

**NOT SELECTED / NOT VERIFIED:** the concrete mechanism that stops admission, how the drain is proven, the observability of both, timeout and failure handling when a transaction does not drain, who or what enforces the order, and how and by whom writers are re-enabled. No service manager, queue control, lock protocol, maintenance switch, deployment process or automation is proposed here. This is not implemented, and no evidence exists that any enforcement is in place.

## 6. Proposed replacement text (proposed only; NOT merged into the pinned baseline)

### 6.1 Proposed §6.6, "Limits of database enforcement"

> **Limits of database enforcement.**
>
> **F4 (DL-059).** The restore barrier is a start-of-call gate: `barrier_open()` is read first, in the common prologue and F4 step D-1, before any slot or attempt lock, and F4 makes no second barrier check under the slot lock. For F4, DL-059 supersedes the under-slot-lock wording of this paragraph. That read cannot stop a writer already in flight, and a read is not writer-drain serialization.
>
> **Writers other than F4.** The existing §6.6 statement remains: the barrier blocks writers only because every writer function checks `barrier_open()` under the slot lock. This clarification makes no determination about the relationship of that statement to §7.4 common-prologue P0 (the pre-lock check) for non-F4 writers; that question remains OPEN for separate evidence and decision. This clarification does not say that either the §7.4 check or the under-slot-lock statement governs any non-F4 writer.
>
> **All writers (procedural, as in the existing paragraph).** The barrier cannot stop a writer already in flight, nor application code that bypasses the functions with a privileged role. The control design must therefore require, as an explicit **procedural** sequence, that new application-writer admission is stopped, every already-started writer transaction has committed or rolled back, and only then is the barrier opened; that application writers stay stopped until `RECONCILIATION_CLOSED`; and that they are then re-enabled. This procedure is an operational control outside the schema. The mechanism that stops admission, proves the drain and re-enables writers is NOT SELECTED, and its enforcement is NOT VERIFIED here.

### 6.2 Proposed §8.1, last row

> | Restore barrier opened with a writer in flight | Not preventable by the database. The in-flight exclusion is the procedural sequence of §6.6: stop writer admission, drain every started writer transaction, then open the barrier, keep writers stopped until `RECONCILIATION_CLOSED`, then re-enable; the mechanism is NOT SELECTED and NOT VERIFIED. **F4 (DL-059):** the barrier is read once, at the start of the call before any lock; there is no second check under the slot lock, and DL-059 supersedes the under-slot-lock wording for F4. **Writers other than F4:** the existing statement remains: every function checks `barrier_open()` under the slot lock; its relationship to §7.4 common-prologue P0 for those writers remains OPEN and is not decided here. |

### 6.3 Compatibility note for §7.4 and §7.9a

- §7.4 P0 item 1 and §7.9a D-1 keep their wording and meaning. The barrier read remains first, ahead of the locks; the D-1 to D-9 order, the R1 to R9 results and the matrix are unchanged, including matrix row 1 (R1 even for an unknown attempt id).
- The F4 lock order stays slot, then attempt (then generations ascending by id, then barrier rows).
- F4's result precedence stays R1 first, then R2, and so on.
- The R48 F4 source already performs the barrier read first and no second check, so the clarification matches the source as written. This is a statement about the source text only; it does not claim any behavior was tested beyond what R49 reports.
- The proposed text changes no executable SQL, predicate, lock, result code or writer implementation.

## 7. Traceability

| # | Clarification | DL-059 element | Baseline source |
|---|---|---|---|
| 1 | F4 barrier read is a start-of-call gate, before any slot or attempt lock | "start-of-call gate, checked first in the common prologue / F4 D-1 before slot or attempt locks" | §7.4 P0 item 1 (line 1383); §7.9a D-1 (line 1871) |
| 2 | No second barrier check under the slot lock in F4 | "there is no second barrier check under the slot lock" | contrary text at §6.6 (line 1002) and §8.1 (line 2133) |
| 3 | R1 precedence, including for an unknown attempt id | "R1 takes precedence even for an unknown attempt ID" | §7.9a matrix row 1 (line 1936); D-1 before D-2 |
| 4 | Operational sequence a to e | "stop admission … wait for every already-started writer transaction … only then open the barrier; keep application writers stopped until `RECONCILIATION_CLOSED`, then re-enable" | §6.6 procedural step (line 1002); §7.13 step 1 "Open" (line 2080) |
| 5 | Sequence is procedural; a database check or slot lock does not provide drain | "the database barrier check does not serialize with an already-running writer"; "does not … establish that a database check itself serializes with the barrier" | §6.6 (line 1002); §8.1 (line 2133) |
| 6 | Mechanism NOT SELECTED / NOT VERIFIED | "no mechanism is selected here"; real enforcement "remains NOT VERIFIED" | §6.6 (line 1002: "NOT VERIFIED here") |
| 7 | Slot then attempt lock order, D-1 to D-9 and R1 to R9 preserved | "does not … change the slot/attempt lock order"; preserves "the accepted D-1–D-9 order, R1–R9 result precedence" | §7.4 P0 item 2 (line 1384); §7.9a |
| 8 | Scope limited to F4 | "resolves only the F4 restore-barrier ordering choice" (DL-059 scope paragraph) | `DECISION_LOG.md` DL-059, scope paragraph; baseline §7.9a (F4 contract: D-1, matrix row 1, line 1871 and line 1936); R55 report section 4.4 (originating context) |
| 9 | Original under-slot-lock statement retained for non-F4 writers; its relation to §7.4 P0 OPEN | DL-059 scope paragraph: the decision "resolves only the F4 restore-barrier ordering choice" (it records no decision for other writers) | baseline §6.6 (line 1002), §8.1 final row (line 2133), §7.4 P0 item 1 (line 1383); R55-C2 review R55-C2-01 |

Line 2080 is the reconciliation step "Open" ("after the database restore and before any application writer is enabled (procedural control, §6.6)"); I cite it as adjacent text and propose no change to it.

## 8. What this document does not do

- It does not modify the pinned baseline, `DECISION_LOG.md`, `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, any SQL, test, schema, task, report or review file.
- It makes no decision for F1 to F3, F5 to F8, F9 restore functions, `record_outcome` or any research-lifecycle writer. Their existing contract provisions remain as written; for example, the baseline's `record_outcome` check list places P0 after locking the evidence slots (R6, line 2046), and this addendum neither relies on nor alters that. Any reconciliation of the "under the slot lock / every function" wording for those writers needs separate evidence and a separate decision (OPEN).
- It selects no operational mechanism and claims no enforcement.
- It does not claim the proposed text is approved as a replacement.

## 9. Limitations

- This is document reasoning only. No SQL was parsed or run, and no database, Lab or runtime activity took place.
- R49 tested the barrier only inside rolled-back transactions on a reduced fixture and did not test a barrier opened while F4 waits for the slot lock (R55 review finding R55-F4). Nothing here changes that evidence limit.
- Whether the procedural sequence can be enforced in a real installation is NOT VERIFIED.
