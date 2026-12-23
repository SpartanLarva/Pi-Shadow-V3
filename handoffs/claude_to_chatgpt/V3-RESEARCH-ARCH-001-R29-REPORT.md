# V3-RESEARCH-ARCH-001-R29 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R29
**Execution status:** COMPLETE
**Date:** 2026-12-23
**Execution base:** `703ca9585a3add06c76c4037281083c0a6ec6b7d` (HEAD of `task/V3-RESEARCH-ARCH-001-R29-contract-consistency-mapping` when work started). A report cannot contain the SHA of the commit that contains it; the containing commit is stated in the Owner message.

## Interpretation notes

- Read-only documentary analysis of the repository. No Lab, runtime, database, filesystem outside the clone, market data, credentials, web retrieval, code, test or simulation was used. No source contract, decision record or state document was edited.
- Status labels: **ACCEPTED** = OWNER-ACCEPTED decision or contract (DL-032..DL-036; R18 via DL-034; R20 §§2–6 and §§11–18 via DL-036). **PROPOSED** = R16, R22-R1, Draft 09 (PROPOSAL), and R20 outside the DL-036 range. **NOT SPECIFIED** = no source states it. Line numbers refer to the files at the execution base.
- Nothing here chooses an ATTEMPT data model, journal schema, event vocabulary, retry policy or persistence engine. Section 6 lists what remains Owner-reserved. Section 7 is a proposal list only and is separate from the accepted facts.

## 1. ATTEMPT — identity and scope (Part A)

### 1.1 Side-by-side comparison

| Aspect | R16 §3.4 (lines 86–100), §4 item 2 | Draft 09 §3, §5.1, §5.4 (PROPOSAL) | R18 §13.2 (lines 187–210) with R20 §§2–4 |
|---|---|---|---|
| What it represents | "One record per execution attempt against a frozen SPEC" | One confirmatory run per spec (S4/S5, §3 diagram; `attempt_fp` = fingerprint of the *confirmatory* run header) | An execution that produces an artifact for a publication slot; "attempt execution state and artifact publication state are separate" |
| Parent | Exactly one SPEC and its cycle (`spec_id`, §4 item 2) | Exactly one spec (§5.1 table) | Not stated in R18. R20 §4 steps 3–5 (lines 85–87) attach an ATTEMPT to the active publication slot of an `artifact_key` (one active attempt per slot) |
| Trigger | Execution against a frozen SPEC; purpose/stage may be discovery diagnostic, calibration, confirmation "etc." | Single confirmatory run after spec freeze; retry only for an infrastructure failure that emitted no statistic (I-3, line 348) | Reservation of a slot when the slot is OPEN and no active attempt exists (R20 §4 step 4); recompute after invalidation (R18 §7, line 111) |
| Identity | `attempt_id` | `attempt_no` (sequential per spec) plus `attempt_fp` | New identifier per retry, linked to the prior attempt (R18 §13.2, line 195) |
| Status vocabulary | "Execution status" (values not given) | `STARTED / FINISHED / FAILED`; flag `statistic_computed` | `CREATED → RUNNING → SUCCEEDED`; alternatives `FAILED`, `ABORTED`; `SUCCEEDED` does not mean the artifact is reusable |
| Outputs / artifacts | "Output artifact references and hashes" | Confirmatory input manifest; OUTCOME names the "deciding attempt"; no artifact reference field | Artifact record carries a "producing ATTEMPT reference" (R18 §4, line 59); a generation is created DRAFT and finalized under the current fence; adoption finalizes a *new* generation under the adopting attempt (R20 §2.2) |
| Retry rule | "Retries are new attempts" | New `attempt_no` under I-3 only | Retry is a new ATTEMPT linked to the prior one |

### 1.2 What the text does and does not support

Textual signals for a single shared entity:
- DL-032 (ACCEPTED) lists ATTEMPT once among five families. R18 §9 (line 129) lists "ATTEMPT/OUTCOME links" among the Research State Store metadata of an artifact, using the same family names. R20 line 17 refers to "R18's ATTEMPT … state machines" without qualification.

Textual signals against identifying them without qualification (all are readings, labelled INFERENCE):
- **Parent rule.** R16 requires an ATTEMPT to have a SPEC parent. Draft 09 §3 records CELL at S1 and ATTEMPT only at S4/S5. No source says how artifacts needed before any SPEC exists (S1 scan statistics; discovery input manifest, Draft 09 §5.2) are produced under an ATTEMPT.
- **Cardinality.** R20 §4 allows one active publication attempt per slot (`artifact_key`). Draft 09 and R16 tie OUTCOME to one deciding ATTEMPT per spec. The number of artifact keys touched by one research execution is NOT SPECIFIED; if it is more than one, a slot-level attempt and a spec-level attempt cannot be the same row without changing one of the two rules.
- **Reuse and adoption.** Under R18 §5 an execution may consume a generation produced under a different attempt, and under R20 §2.2 a generation may be finalized by an attempt that did not compute its bytes. "Produces" and "references" are therefore different edges.
- **Vocabulary.** The three-state and five-state lists differ, and R16's stage list (discovery diagnostic, calibration, confirmation) is broader than Draft 09's confirmatory-only ATTEMPT.

R18 (ACCEPTED) never defines ATTEMPT as a research record, and R16/Draft 09 (PROPOSED) never mention fencing or publication slots. The sources do not state the relationship.

### 1.3 Alternatives and consequences (no choice made)

| Option | Meaning | Consequences if chosen |
|---|---|---|
| 1. One shared ATTEMPT entity, two descriptions | Same record is the research execution and the artifact-production execution | R16 parent rule (SPEC) must be generalized or S1/cycle-level production explained; one status vocabulary must replace the two; the per-slot and per-spec cardinalities must be reconciled. Touches R16 and Draft 09 (PROPOSED) and possibly the accepted R18 wording |
| 2. Containment | A research ATTEMPT contains or triggers 0..n artifact-production ATTEMPTs | R18 and R20 wording remains valid; an explicit link from a production attempt to its research attempt must be defined; production attempts with no SPEC (S1, cycle level) need another parent, so containment is not total |
| 3. Two linked distinct identities | Research execution and artifact production are separate records linked by reference | R18 and R20 unchanged; the link and its cardinality (likely many-to-many through reuse and adoption) must be specified; a research record can reference generations it did not produce |
| 4. Evidence insufficient | Current state | Documents must label which sense of ATTEMPT they use until a choice is made |

Assessment: the existing text is insufficient to choose among options 1–3. It weakly argues against an unqualified 1:1 identification (the parent, cardinality and vocabulary points above). Option 2 is a special case of option 3 with a containment constraint. This is **OWNER-RESERVED** (section 6, D1). No option is selected.

### 1.4 Lineage and cardinality map (stated versus unstated edges)

```
CYCLE 1 ──< CELL            R16 §4 item 2: a CELL belongs to one CYCLE (stated)
CELL  >──< SPEC             R16 §4 item 2: "source CELL(s)"; Draft 09 §5.1: exactly one CELL (sources differ)
SPEC  1 ──< research exec.  R16 §3.4 / Draft 09: retries are new attempts (count per SPEC NOT SPECIFIED)
research exec. ──?── artifact-production ATTEMPT(s)      NOT SPECIFIED (options 1–3)
publication slot (artifact_key) 1 ──< production ATTEMPT  R20 §4: at most one active attempt per slot
production ATTEMPT ──> artifact generation(s)             R18 §4/§13.2: producing ATTEMPT reference on the generation; per-attempt count NOT SPECIFIED
generation ──> parent generations (inputs)                R18 §3, §13.1: parent artifact_key and content digest inside the key (a DAG, not a tree)
generation ──> adopted source generation                  R20 §2.2, §11.1: adopted_payload_from reference
OUTCOME >── 1 research ATTEMPT (same SPEC)                R16 §4 item 2 (stated); Draft 09: one OUTCOME per spec
ATTEMPT / OUTCOME ──> generation references              R16 §3.4, §3.5: "output / evidence references and hashes" (cardinality NOT SPECIFIED)
```

No edge is assumed to be one-to-one. The only edges with a stated parent are CELL→CYCLE, SPEC→CELL, ATTEMPT→SPEC (R16 sense) and OUTCOME→ATTEMPT.

## 2. R16 SQLite wording (Part B)

Statements in `reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md` that name SQLite or imply the engine is open:
- Line 6, header result: "SQLITE IS THE LEADING CANDIDATE, BUT STORAGE ENGINE AND DEPLOYMENT REMAIN UNSELECTED".
- §6 Option B (lines 156–164): SQLite described as "leading candidate for a first bounded Research State Store".
- §6 Option C (line 172): "unless a concrete requirement rules out SQLite".
- §7 (lines 182–197): "Recommend SQLite"; "one SQLite database file"; "WAL or another journal mode chosen only after target-filesystem testing"; "This is a recommendation, not an implementation decision".
- §8 (lines 199–205): "Approve SQLite as the live Research State Store engine … or direct a different option".
- §9 (lines 210–212): no SQLite use found; no SQLite prototype run (a statement of what was inspected at that time).

Comparison with DL-033 (ACCEPTED): DL-033 selects PostgreSQL as the engine and states "SQLite is no longer the selected recommendation". It is the Owner's answer to the §8 question ("direct a different option"). R16's own scope (§1, line 12) says it "does not implement a store, select a production/runtime location"; its status line (5) is "PROPOSED, NOT IMPLEMENTED". Other repository text already records the supersession (`CURRENT_STATE.md` line 400; R17 report line 107; R17 task line 19), but R16 itself carries no notice.

Disposition: the SQLite-specific recommendation, the Option B assessment, the §8 Owner question and the header's "storage engine … unselected" are **stale documentary text superseded by DL-033**. No genuine unresolved engine choice remains. Two residuals are not engine questions: (a) R16 §3–§5 and the engine-neutral §7 bullets (append-only immutable payloads, constraints and idempotency keys, a serialized writer boundary, private storage outside the public tree, integrity and backup/restore checks, no raw market-data duplication) stay PROPOSED logical requirements and were not separately accepted by DL-033; (b) the "one SQLite database file" and "WAL or another journal mode" bullets are SQLite-specific and have no PostgreSQL counterpart in R16. DL-033 states that schema, transaction protocol and deployment are not approved.

Smallest correction (proposal, not applied): an appended dated addendum to R16 (there is precedent: R20 §§19–20 were appended), without rewriting existing text. Suggested wording is in section 7, C2.

## 3. Checkpoint lifecycle granularity (Part C)

### 3.1 Source status

- R20 §15 (lines 258–270) and §18.2 (lines 313–325): within DL-036's accepted range (§§11–18), so ACCEPTED as design rules. DL-036 does not select journal storage, RPO/RTO or retention and accepts neither schema nor implementation.
- DL-035 (ACCEPTED): selects the journal as the authority for "preparation and recoverability"; requires the final RECOVERABLE record to bind the PostgreSQL anchor and artifact manifest/backup identity "and all required sides independently verify". R20 §19 records it (outside the DL-036 range). DL-035 does not enumerate event types.
- R22-R1 §§4–7 (lines 38–101): PROPOSED, "not a complete physical implementation approval". The four event names are PROPOSED.

### 3.2 Phases versus events

| Logical phase | R20 §15 / §18.2 | R22-R1 | Journal event? |
|---|---|---|---|
| Barrier and consistent cut | §18.2 step 1 (documented snapshot/barrier protocol) | §4 steps 1–3 (barrier epoch, drain in-flight finalizations, PostgreSQL anchor) | Not named as an event in either |
| Inventory and verification | step 2 | §4 step 4 | No |
| Immutable manifest persisted | step 3 | §4 step 5 | No (manifest is a separate object) |
| Preparation binding | step 4: checkpoint record created as `PREPARING`, non-recoverable | §4 step 6 / §6 event 1 `CHECKPOINT_PREPARING` | Yes (both: preparation record/event) |
| Barrier release | not stated | §4 step 7: only after PREPARING is durably committed | Not named as an event |
| Database backup completion and verification | step 5 and §15: "completion status of both database and artifact snapshots"; step 6: "both snapshot completion states … are recorded" | §6 event 2 `DATABASE_BACKUP_VERIFIED`; §5 binds "database backup completion and verification identity" | R20: recorded, form unspecified. R22-R1: separate event (PROPOSED) |
| Artifact backup completion and verification | same | §6 event 3 `ARTIFACT_BACKUP_VERIFIED` | Same |
| Cross-store reconciliation | step 6; §15 "restore verification report … same checkpoint" | §6 event 4 precondition ("cross-store reconciliation passes") | Precondition of the final event |
| Final recoverability selector | step 6: "in a final transaction mark the checkpoint `RECOVERABLE`" | §6 event 4 `CHECKPOINT_RECOVERABLE`, "the sole positive selector event" | Yes (both) |
| Failure/abandonment | §18.2: crash before step 4 leaves no bound record; after step 4 and before step 6 leaves a non-recoverable PREPARING checkpoint | §6: ABORTED/QUARANTINED given as examples; vocabulary and retry policy open | Optional, not defined |

### 3.3 Refinement or conflict?

Findings:
- The ordering and the selector semantics agree. In both, PREPARING is not selectable, a manifest or one backup side alone is not sufficient, and a single final append-only/auditable step is the only positive selector (R20 §18.2 last paragraph; R22-R1 §6).
- R22-R1 is more specific in four respects: it names the two side-completion states as separate events; it adds the barrier-release rule; it adds the epoch and fencing bindings (§5, §7); and it gives failure events as examples. None of these contradicts an R20 statement.
- R20's wording predates DL-035 in two places: "checkpoint record" and "final transaction" read as database rows. DL-035 moved the authority to the journal, so the record is the journal and the final transaction is the final journal append. The difference is wording inherited from before DL-035, not a conflict.
- Open ambiguity (not resolved by either): whether "independently verified as capable of restoring" (R22-R1 §6) or the "restore verification report" (R20 §15) requires an actual test restore before the final event. Neither source states the method.

Conclusion: R22-R1's four events are a PROPOSED refinement consistent with R20 §§15/18.2 and DL-035/DL-036, not a material conflict. They are not an ACCEPTED event schema; the Owner has accepted the logical authority model and the R20 sequence only.

Is a further Owner decision necessary? Not to establish consistency. An Owner decision becomes necessary only when the journal event schema or vocabulary is frozen for implementation, which already sits under the open physical items in R22-R1 §14 and DL-035 (format, serialization, retry, retention). That is OWNER-RESERVED later and is not decided here.

### 3.4 Minimum wording alignment (proposal, not applied)

See C3 in section 7. It adds no event type and selects no technology.

## 4. R28-R01 retry wording (Part D)

Two different things, kept apart:
1. **Idempotent re-append of an already-committed event:** the same operation identity with an identical canonical payload returns or references the existing committed event and creates no second logical transition (R22-R1 §7, lines 90–92). A different payload under the same identity is a conflict that fails closed.
2. **Retry of a failed or abandoned checkpoint:** whether it reuses the checkpoint ID, how many events it appends and in what sequence are NOT SPECIFIED; "the final event vocabulary and retry policy remain open" (R22-R1 §6, line 86).

R28 report line 31 reads: "Same-operation retries add zero events: the same operation identity and identical payload return the already-committed event (§7)." Replacement sentence:

> A repeated append of an already-committed event operation, with the same operation identity and identical canonical payload, returns or references the existing event and adds no second logical event (R22-R1 §7); this does not describe retrying a failed or abandoned checkpoint, whose checkpoint-ID reuse, event count and event sequence are NOT SPECIFIED (R22-R1 §6).

The same issue appears at R28 report line 96, assumption A3, "no retried checkpoint contributes events". Replacement:

> A3: the equivalent workload contains no failed or abandoned checkpoints, no optional failure or abandonment events and no epoch/recovery events (`E_x = 0`); retries of failed or abandoned checkpoints are therefore not part of this conditional arithmetic.

Neither replacement defines a retry policy. The R28 report itself is not edited; a correction must be a new handoff or review note (never-overwrite rule).

## 5. Accepted facts versus proposals (summary)

| Item | Status |
|---|---|
| Separate Research State Store with CYCLE/CELL/SPEC/ATTEMPT/OUTCOME | ACCEPTED (DL-032); field-level definitions in R16 are PROPOSED |
| PostgreSQL engine; "SQLite is no longer the selected recommendation" | ACCEPTED (DL-033) |
| R18 artifact identity, ATTEMPT and generation state machines, fencing | ACCEPTED (DL-034) |
| External append-only checkpoint journal as logical authority | ACCEPTED (DL-035) |
| R20 §§2–6 and §§11–18 including §15 and §18.2 | ACCEPTED (DL-036) with stated limits |
| R22-R1 four named events, barrier/epoch/fencing detail | PROPOSED |
| Relationship between R16/Draft 09 ATTEMPT and R18 ATTEMPT | NOT SPECIFIED |
| Draft 09 record and status fields | PROPOSAL |

## 6. Owner-reserved decisions (stated, not decided)

- **D1 — ATTEMPT relationship.** Choose among options 1, 2 and 3 in section 1.3 (or direct a different model). The choice determines whether R16/Draft 09 wording, the status vocabulary, the SPEC parent rule for pre-SPEC artifacts and the per-slot versus per-spec cardinality must change. It is not resolvable from DL-032 or DL-034 text.
- **D2 — Journal event schema.** Freezing the event vocabulary and count (including whether the two verification states are separate events and the failure events) belongs to the later physical journal approval, together with the already-open items of R22-R1 §14. Not needed to confirm consistency now.
- **D3 — Failed-checkpoint retry policy** (checkpoint-ID reuse, event sequence). Already open in R22-R1 §6; unchanged.
- No Owner decision is required for the SQLite wording (DL-033 already answers it).

## 7. Minimal proposed correction list (proposals only; nothing applied)

- **C1 — R28 wording.** Use the two replacement sentences of section 4 in a new correction note; do not edit the R28 report.
- **C2 — R16 addendum (append-only, dated).** Suggested text: "Status addendum after DL-033: the Owner selected PostgreSQL as the Research State Store engine; SQLite is no longer the selected recommendation (DL-033). The SQLite-specific statements in the header result, §6 Option B, §7 and §8 are superseded as an engine recommendation and as an Owner question. The engine-neutral logical requirements remain PROPOSED and unchanged in status. The bullets about a single SQLite database file and a WAL journal mode do not apply."
- **C3 — R20/R22-R1 alignment note (location to be chosen by ChatGPT).** Suggested text: "Under DL-035 the checkpoint record of R20 §18.2 is the external journal, and the final transaction is the final journal append. The completion states of the two backup sides recorded before it are given, in R22-R1 §6 (PROPOSED), as the events DATABASE_BACKUP_VERIFIED and ARTIFACT_BACKUP_VERIFIED. The event names and count remain PROPOSED until the journal event schema is approved. No event type is added by this note."
- **C4 — ATTEMPT labelling note.** Until D1 is decided, state in new documents which sense is meant, citing the source section (for example "ATTEMPT (R16 §3.4 sense)" or "ATTEMPT (R18 §13.2 sense)"), without asserting whether they are the same record.
- **C5 — additional inconsistencies found (reported only).** R16 §4 item 2 says SPEC references "source CELL(s)"; Draft 09 §5.1 says exactly one CELL. R16 ATTEMPT purposes include discovery diagnostic and calibration; Draft 09 ATTEMPT is confirmatory only (§5.1, §5.4, line 512).

## Changes made

One new Channel B file (this report). No other file was created or modified. `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, `DECISION_LOG.md`, R16, R18, R20, R22-R1 and Draft 09 were not edited.

## Changed file paths

- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R29-REPORT.md` (added)

## Commit SHA

Execution base: `703ca9585a3add06c76c4037281083c0a6ec6b7d`. The report commit follows the base and contains this file; its SHA is given in the Owner message, not here.

## Tests and their actual results

None run; none permitted. Verification performed (read-only): sources read at the execution base, line citations checked against the files, DL-032..DL-036 text read. The branch-versus-base comparison, diff review and privacy scan are recorded in the Owner message after the commit.

## Evidence

Sources read: R28 independent review (§§3–5); R28 report; R16 (full); R18 §§3–9, 13.2, 14; R20 §§2–4, 11, 15, 18, 19, 20; R22-R1 §§1–7, 14; Draft 09 §§3, 5.1–5.4, 4.5 I-3, 5.2; DL-032..DL-036; `CURRENT_STATE.md` lines 389–400 and R17 text for the supersession record (read only).

## Discovered defects

- ATTEMPT is used in two senses with different parents, states and cardinalities (section 1).
- R16 has no supersession notice for its SQLite recommendation (section 2).
- R20 §18.2 wording ("checkpoint record", "final transaction") predates DL-035 (section 3).
- R28 report lines 31 and 96 overstate retry idempotency (section 4).
- R16 versus Draft 09: SPEC-to-CELL cardinality and ATTEMPT purpose scope differ (C5).

## Outstanding risks

- Implementation work that treats the R16 or R18 ATTEMPT as the other would fix a cardinality and a state machine that no source has decided (D1).
- Treating the four PROPOSED event names as an accepted schema would exceed DL-035/DL-036.
- Owner-reserved items in NEXT_ACTIONS item 63 are untouched.

## Recommended next step

Independent ChatGPT review. If accepted, ChatGPT may issue the C1–C4 wording as append-only documentation tasks and present D1 to the Owner. No design, schema or policy decision is proposed here.
