# V3-RESEARCH-ARCH-001-R36 — PostgreSQL Research State Store and checkpoint-journal schema design

**Date:** 2026-12-24  
**Author:** ChatGPT — architectural design  
**Status:** PROPOSED — NOT APPROVED; no DDL or implementation  
**Base:** `eaecf17493a3f14700d1d742e93f610c95b91544`  
**Scope:** schema-ready logical/relational design review after R35; no database connection, SQL execution, Lab, runtime, guarded-data or Production access.

## 1. Executive conclusion

R35 closes the bounded evidence gate for a coordinated PostgreSQL/artifact checkpoint on the approved data-volume target, with the limitations recorded in the R35 independent review. The next step is schema design, not implementation.

The evidence supports a compact relational Research State Store in PostgreSQL plus a separate authoritative checkpoint journal outside the PostgreSQL PITR recovery boundary. It does **not** justify putting the journal authority into PostgreSQL, selecting a journal physical format/backend, or claiming power-loss/device-loss durability.

The design has three parts:

1. **Research and artifact metadata in PostgreSQL:** CYCLE, CELL, SPEC, research-execution ATTEMPT, OUTCOME, artifact publication slots, artifact-production ATTEMPTs, immutable artifact generations, parent lineage, append-only transitions and idempotency records.
2. **Checkpoint journal outside PostgreSQL PITR:** four successful-checkpoint events, each with a common identity/binding envelope and append-only sequence/hash chain.
3. **Local latest-head commitment:** a separately retained commitment to the journal head, checked before selection or writing. It may share the same host/device under DL-037; it is not an independent failure domain.

**No SQL DDL is included.** The relational mapping is precise enough to review, while unresolved Owner choices remain explicit blockers to freezing the schema.

## 2. Authority and status matrix

| Requirement | Source/status | Consequence |
|---|---|---|
| Separate Research State Store; Ledger v3 remains access/claim ledger | DL-032 OWNER-ACCEPTED | Research state is not an access grant; Ledger v3 is unchanged. |
| PostgreSQL metadata plus separately managed reusable file artifacts | DL-033 OWNER-ACCEPTED | PostgreSQL owns metadata/lineage; artifact bytes remain outside the database. |
| R18 artifact identity, lifecycle, parent digests, fencing and exact-match reuse | DL-034 OWNER-ACCEPTED | Preserve distinct execution/publication states and immutable artifact generations. |
| External append-only checkpoint journal outside PostgreSQL PITR | DL-035 OWNER-ACCEPTED | The journal, not a row in the restored database, is authoritative for checkpoint selection. |
| R20 publication, conflict hold, idempotency precedence, restore barrier and topology | DL-036 OWNER-ACCEPTED for R20 §§2–6 and §§11–18 | Apply those invariants; do not infer an unselected physical backend or implementation. |
| Separate research-execution and artifact-production ATTEMPT identities; four event names/order; checkpoint retry identity; local head policy | DL-037 OWNER-ACCEPTED | Keep ATTEMPT identities distinct and linked; use the accepted four-event path; do not invent cardinality or schema. |
| Artifact filesystem target and R34/R35 bounded evidence | DL-038/DL-039 plus R33–R35 reports/reviews | Evidence is for target-volume tests only; it is not a power-loss guarantee or journal-location decision. |
| Exact relational schema, ATTEMPT link cardinality, journal envelope/schema and journal-ahead-of-head recovery procedure | OWNER-RESERVED / NOT SELECTED | This document proposes a reviewable mapping only; no DDL or writer may rely on an unapproved interpretation. |

### Status correction to earlier alignment wording

The R30/R31 checkpoint alignment note predates DL-037. Its §5 says the four event names/count/order are only proposed. DL-037 subsequently accepted the **four logical event names and their successful-checkpoint order**, with the two side-verification events allowed in either order. The full event payload schema, envelope, serialization, physical journal format and failure-event vocabulary remain unselected. An append-only clarification is recorded alongside this design; the historical note is not rewritten.

## 3. PostgreSQL responsibility boundary

PostgreSQL is the source of truth for research lifecycle, artifact identity and publication metadata. It is not the authoritative checkpoint journal.

The PostgreSQL schema must not:
- duplicate the external journal as an authoritative event table;
- make a PostgreSQL checkpoint row sufficient for recovery selection;
- store bulk derived artifact payloads;
- turn the Research State Store into a raw market-data store;
- grant access to data or artifacts;
- modify Ledger v3 or replace `get_observation_territory()`;
- collapse scientific validation, economic evaluation and production approval.

A non-authoritative operational projection of journal status is not needed for the initial design. Avoid it unless a demonstrated query/use case later requires one and its non-authoritative status is explicit.

## 4. Proposed PostgreSQL relation map

Names below are descriptive logical names, not frozen table names. The mapping follows R16/R18/R19/R20 and deliberately separates research execution from artifact publication.

### 4.1 Research lifecycle

| Logical relation | Key and principal references | Main constraints/invariants |
|---|---|---|
| `research_cycle` | PK `cycle_id` | One immutable cycle header; workflow/grammar version, objective, discovery boundary, code/environment identity, pre-cycle history reference and predeclared rules. Changes after evaluation require a new cycle or append-only transition, not header rewrite. |
| `candidate_cell` | PK `cell_id`; FK `cycle_id` → cycle | Every enumerated candidate remains represented, including rejected/failed/insufficient cells. Candidate coordinates and disposition are explicit; absence is not a negative result. |
| `research_spec` | PK/content identity `spec_id`; FK `cycle_id` → cycle | Immutable canonical specification identity; formal hypothesis, statistic, family, data/territory boundary, selected parameters/windows, code/protocol identity and validity status. A semantic change creates a new SPEC. |
| `spec_source_cell` (relationship, if approved) | FKs `spec_id`, `cell_id` | R16 says source CELL(s), while Draft 09 describes exactly one source CELL. Cardinality is unresolved; do not freeze uniqueness or mandatory-count constraints until this discrepancy is decided. |
| `research_execution_attempt` | PK `research_attempt_id`; proposed FK `spec_id` | A research computation/diagnostic/confirmatory execution. Keep immutable attempts and retries as new IDs. Purpose and status vocabulary need reconciliation between R16 and Draft 09 before DDL. |
| `research_outcome` | PK `outcome_id`; FK to research attempt and SPEC | Immutable outcome/evidence record; the referenced SPEC must agree with the SPEC of the parent research attempt. Corrections create a new outcome with a supersession link. |

**Research ATTEMPT qualification:** R16's proposed ATTEMPT has a SPEC parent and broad purposes (discovery diagnostic, calibration, confirmation, etc.). Draft 09 narrows its proposed ATTEMPT to a confirmatory run. R29 records that mismatch. Do not silently choose one scope. The logical relation is retained as a distinct research-execution identity under DL-037, but its final purpose vocabulary and parent/cardinality constraints need Owner review before DDL.

### 4.2 Artifact publication and reuse

| Logical relation | Key and principal references | Main constraints/invariants |
|---|---|---|
| `artifact_publication_slot` | PK `artifact_key` (or internal stable key digest); current fencing token; slot state | One serialization point per semantic artifact request. Slot state includes `OPEN` / `CONFLICT_HOLD` under R20. Fence advances atomically; stale token cannot finalize. |
| `artifact_publication_attempt` | PK `artifact_attempt_id`; FK to publication slot | Separate identity from research-execution attempt. Records execution/publication state according to R18: `CREATED → RUNNING → SUCCEEDED`, or terminal `FAILED`/`ABORTED`. A successful execution does not imply finalized/reusable bytes. |
| `artifact_generation` | PK `artifact_generation_id`; FK to slot and publication attempt | Immutable generation record: canonical request identity/digest, `artifact_key`, content digest/algorithm, byte length, format contract, opaque locator/generation, completeness, state and provenance. State transitions follow R18; terminal dispositions are irreversible. |
| `artifact_parent` | FKs child generation → parent generation | Ordered/role-labelled parent links; store parent semantic identity and content digest used by the child. No inferred parent from filename/time. |
| `artifact_transition` | PK transition ID; FK generation/slot/attempt as relevant | Append-only audit of DRAFT/FINALIZED and terminal disposition transitions; no in-place history rewrite. Slot CONFLICT_HOLD and its audited release are separate from an individual generation's lifecycle. |
| `artifact_idempotency` | Unique operation/idempotency key within its declared scope; canonical request digest; result reference | Same key + same canonical payload returns the prior operation/result; same key + changed payload is a hard conflict. Different idempotency keys for the same identical artifact request resolve to one eligible generation/one active DRAFT under R20 precedence. |

Additional representation fields must remain distinct from semantic request identity:
- output `content_digest`, byte length and digest algorithm;
- physical format/codec and reader contract version;
- opaque locator and storage generation;
- computing/payload-origin provenance and publication/finalization provenance;
- verification result and completeness metadata.

The output content digest is not part of the pre-computation `artifact_key`; parent content digests are part of child identity under R18. Private absolute paths/host addresses must not be stored in public project metadata.

### 4.3 ATTEMPT separation — do not encode an unapproved cardinality

DL-037 explicitly requires two distinct linked identities:
- research-execution ATTEMPT;
- artifact-production/publication ATTEMPT.

It explicitly does **not** decide a 1:1 relationship or exact relationship cardinality/schema. R29 also identifies pre-SPEC discovery artifacts, one research execution touching multiple artifact keys, adoption by a later attempt and differing state vocabularies.

The schema must therefore not:
- use one ATTEMPT primary key for both lifecycles;
- put a mandatory unique FK from each artifact attempt to exactly one research attempt;
- assume one research attempt creates exactly one artifact;
- assume every artifact attempt has a frozen SPEC parent;
- conflate payload computation origin with the attempt that adopts/finalizes an immutable object.

**Relationship alternatives requiring Owner disposition:**

| Alternative | Relational shape | Consequence |
|---|---|---|
| A — one research execution to many artifact attempts | Nullable FK on artifact attempt to research attempt | Simple when each artifact-production attempt has one originating research execution; does not naturally represent shared/multi-origin derivation without extra provenance. |
| B — explicit association relation | Separate link relation with relation kind/provenance; cardinality constraints selected explicitly | Can represent multiple inputs/outputs and adoption, but the permitted cardinality and link semantics must be chosen rather than assumed. |
| C — provenance-only references for the first slice | Keep both identities distinct; store only the already-defined provenance edges needed by concrete producers; defer a generalized link relation | Avoids inventing a universal relationship before actual producer/consumer paths justify it, but must still satisfy DL-037 traceability. |

**Recommendation:** do not freeze the ATTEMPT relationship DDL until the Owner selects/directs these semantics. Preserve separate primary identities in all options. Keep `computed_from`/payload-origin provenance distinct from the artifact attempt that publishes or adopts/finalizes the generation.

## 5. Relational constraints and transaction boundaries

The following are design requirements, not executable SQL:

1. **Primary/foreign keys:** enforce all stable identities and parent references relationally. A row must not refer to a parent of the wrong lifecycle or mismatched SPEC.
2. **Immutable records:** deny ordinary UPDATE/DELETE of immutable cycle/spec/attempt/outcome/artifact identity fields. Represent state changes through append-only transition rows and tightly scoped current-state projections where needed.
3. **One active publication attempt per artifact key:** enforce transactionally at the publication slot, consistent with R20. Use a partial unique constraint/index only if the selected state model requires it; the slot row remains the serialization authority.
4. **Fencing:** allocate/increment the slot fence in a short transaction. Finalization locks the same slot and compares the attempt's token to the current token in the same commit that makes the generation FINALIZED.
5. **Idempotency:** unique operation identity plus canonical request digest and result reference. A changed payload under the same operation identity must conflict, not overwrite.
6. **Artifact conflict:** same `artifact_key` with different verified output digest enters slot-level `CONFLICT_HOLD`; retries/adoption/finalization are blocked until an explicit audited resolution.
7. **Adoption:** a current fenced artifact attempt may create a new generation referencing exact verified immutable bytes from an earlier payload origin. It must not revive or rewrite the old attempt/generation. QUARANTINED sources are never adoptable.
8. **Append-only history:** artifact transition and conflict-resolution history is preserved. No destructive cleanup or automatic orphan collection is implied.
9. **Short transactions:** do not hold PostgreSQL transactions open during artifact writes or backup operations. External bytes are verified/published before FINALIZED commits.
10. **Research outcomes:** OUTCOME is immutable and references the research-execution ATTEMPT and same SPEC. A result cannot be relabelled as a stronger inferential stage.
11. **Authorization:** access is checked independently; existence of a record/locator is not permission. Territory remains exclusively governed by `get_observation_territory()`.

## 6. External checkpoint-journal event envelope

The four logical event names and their successful-path order are OWNER-ACCEPTED by DL-037. The following field model is a proposal for review, not an accepted schema, serialization or physical journal format.

### 6.1 Common event envelope

Each committed event should carry or cryptographically bind:

| Field | Purpose |
|---|---|
| `journal_id` | Stable identity of the journal stream. |
| `recovery_epoch` | Journal epoch; sequence and stale-writer fencing are scoped to this epoch. |
| `sequence` | Strictly increasing position within the epoch. |
| `event_id` | Unique immutable event identity. |
| `operation_id` | Stable append-operation identity for idempotent retry. |
| `event_type` | One of the accepted four successful-path event names, unless a future Owner decision adds a failure vocabulary. |
| `checkpoint_id` | Identity of the checkpoint lifecycle. |
| `fencing_epoch` | Monotonic writer/checkpoint fence; stale writers cannot append a valid later event. |
| `previous_event_hash` | Link to the prior committed event in the same epoch (genesis value explicitly defined by a future format). |
| `payload_schema_version` | Version of the event payload contract, distinct from physical serialization. |
| `canonical_payload_digest` / `event_hash` | Integrity binding over canonical envelope and payload; algorithm and canonicalization remain open. |
| `created_at` | Informational audit timestamp only; never used as sequence or recovery anchor. |
| `binding` | Shared database, anchor, consistency-cut, manifest and artifact-backup identity set. |

The binding should include, at minimum:
- PostgreSQL cluster/system identity;
- database backup-set identity;
- exact recovery anchor (restore-point name/identity, LSN and required timeline/WAL context);
- consistency-cut/barrier epoch;
- immutable artifact manifest identity and digest;
- artifact backup identity;
- explicit recovery profile/failure-domain label required by R22-R1 §9.

Use stable IDs and exact digests, not private absolute paths or host-specific addresses. R35's names/identities are test fixtures, not a production naming scheme.

### 6.2 Event-specific payload

| Event | Required event-specific facts |
|---|---|
| `CHECKPOINT_PREPARING` | Declares the bound checkpoint prepared only after the consistent cut, exact recovery anchor and complete immutable manifest are established. Carries the binding and fence. It is not selectable. |
| `DATABASE_BACKUP_VERIFIED` | References the same database backup identity and anchor; records verification outcome and an immutable/sanitized evidence reference or digest sufficient to audit what was verified. |
| `ARTIFACT_BACKUP_VERIFIED` | References the same artifact backup and manifest identities; records inventory completeness and verification outcome/evidence reference. |
| `CHECKPOINT_RECOVERABLE` | References the exact PREPARING and both side-verification events; records successful cross-store reconciliation evidence. It is the sole positive selector. |

The two side-verification events may appear in either order. The final event must bind both event identities and the same common binding. No database row, manifest, single backup side or unverified journal tail can substitute for it.

### 6.3 Checkpoint retry and idempotency

Apply DL-037 exactly:
- retry continuing the same checkpoint with the same bound anchor and manifest reuses its `checkpoint_id`;
- a new/abandoned checkpoint, or one with a changed anchor or manifest, receives a new `checkpoint_id`;
- re-appending an already committed event operation with the same operation identity and canonical payload returns the same logical event and adds no second event;
- the same operation identity with a different canonical payload is a hard conflict;
- sequence is strictly increasing within a recovery epoch.

This does **not** define the number or vocabulary of events for failed/abandoned checkpoints. R22-R1 §6's broader failed-checkpoint retry details remain NOT SPECIFIED.

## 7. Latest-head commitment and the journal-ahead crash window

This is the most important unresolved physical boundary exposed by R35.

### 7.1 Proposed publication order

For one serialized writer:
1. Verify the current recovery epoch, fence and last committed head.
2. Construct the next canonical event with `sequence = head.sequence + 1` and the previous event hash.
3. Append the event to the journal and complete the selected durable-publication operation.
4. Update the separate local head commitment to the new epoch, sequence and event hash using an atomic replacement/publication operation and its required durability steps.
5. Only after both sides verify may the caller report the append as committed.

The journal and head commitment remain distinct records. DL-037 permits them to share the host/device; no second failure domain is implied. The actual journal/head file format, storage backend, cryptographic mechanism and physical placement remain unselected.

### 7.2 Crash after journal append but before head update

If the event exists in the journal but the head commitment still names the previous event, the journal is **ahead of its head**.

Required safe behavior:
- declare the journal/head pair inconsistent;
- fail closed for checkpoint selection and all new journal writes;
- do not silently advance the head to the journal's apparent tail;
- do not truncate/delete the extra event or rewrite its history;
- do not infer that the event is committed merely because its hash chain is valid;
- preserve both records for investigation.

This is consistent with the R35 selector's fail-closed behavior and DL-037's rule that an absent, stale or inconsistent head blocks selection and writing.

### 7.3 Recovery from this state is not specified

DL-037 states that no journal writer or checkpoint selection resumes until an authorized recovery procedure establishes a new recovery epoch and invalidates stale writer tokens. It does not specify the exact repair algorithm or whether the ahead event is adopted, superseded or left as uncommitted historical evidence.

**Recommendation:** do not implement automatic repair. Treat the pair as read-only/blocked. A future Owner-authorized recovery procedure must:
- preserve the old journal and head evidence;
- establish a new recovery epoch;
- invalidate all old writer/fencing tokens;
- explicitly declare which prior checkpoints remain selectable under the new epoch;
- record an auditable recovery decision without rewriting the prior event chain.

The exact procedure is an Owner-reserved decision. This design does not select a repair rule.

### 7.4 Other head states

| Observed state | Required behavior |
|---|---|
| Journal and head match exactly | Continue only after verifying epoch, sequence, hash chain and bindings. |
| Head missing | Fail closed; no selection or writer resumes. |
| Head stale / journal ahead | Fail closed; no auto-advance. |
| Head claims a sequence/hash absent from journal | Fail closed; no truncation repair. |
| Journal internally corrupt or chain mismatch | Fail closed. |
| Journal prefix truncated behind head | Fail closed. |
| Journal and head jointly rolled back/lost with device | Not detectable from the local anchor alone; explicitly outside DL-037's accepted protection. |

## 8. Recovery selection and restore barrier

The recovery selector should follow the R20/R22-R1 contract and R35 evidence:

1. Enter recovery/degraded mode; prevent artifact reuse and new finalization.
2. Verify journal identity, epoch, event sequence, event chain and latest-head commitment.
3. Select only a complete committed `CHECKPOINT_RECOVERABLE` event for the required failure-domain profile.
4. Restore PostgreSQL to the exact bound database backup identity and recovery anchor.
5. Restore the exact artifact backup identity and complete manifest.
6. Reconcile every restored FINALIZED database reference against the exact artifact generation, digest and byte length.
7. Confirm that post-anchor references are absent and that the restored DB/manifest binding matches the selected event.
8. After both restore sides are complete, quarantine only missing/corrupt referenced generations; preserve lineage and evidence. Do not silently invalidate, recompute or delete.
9. Release the restore barrier only after full reconciliation passes.

The journal remains authoritative outside PITR. A PostgreSQL row or an artifact's mere presence never selects a checkpoint.

## 9. DDL readiness map

| Area | Design status | DDL readiness |
|---|---|---|
| CYCLE and CELL base identity | Logical requirements available in R16 | Candidate for detailed DDL after review of canonical field types/versions. |
| SPEC and source CELL cardinality | R16 vs Draft 09 discrepancy | BLOCKED on explicit relationship resolution. |
| Research-execution ATTEMPT purpose/parent | R16 vs Draft 09 scope difference | BLOCKED on contract reconciliation/Owner disposition. |
| Research vs artifact ATTEMPT link | DL-037 says distinct and linked; cardinality/schema open | BLOCKED on D1 Owner decision. |
| OUTCOME | R16 logical contract | Candidate after ATTEMPT/SPEC parent semantics are resolved. |
| Artifact slot/fencing/conflict hold | R18/R20 logical/physical requirements | Relational mapping is clear; exact constraints/index/transaction DDL still needs detailed design. |
| Artifact generation/parent/transition | R18 accepted; R20 accepted for specified physical rules | Relational mapping is clear; exact column/check/index design remains to be reviewed. |
| Idempotency | R18/R20 | Relational mapping is clear; operation scope and canonical payload contract need explicit versioning. |
| Four checkpoint event names/order | DL-037 OWNER-ACCEPTED | Logical vocabulary/order settled. |
| Journal envelope/event payload schema | DL-035–DL-037 leave schema open | BLOCKED on D2 Owner decision. |
| Journal/head crash recovery | Fail-closed policy is clear; repair procedure is not | BLOCKED on D3 Owner decision; no auto-repair. |
| Journal physical backend, placement, cryptography, retention, RPO/RTO | Not selected | OUT OF SCOPE / NOT SELECTED. |

## 10. Owner decisions required before freezing schema

This review identifies three distinct Owner decisions. They should not be collapsed into one broad approval.

### D1 — ATTEMPT relationship and adjacent logical cardinalities

Choose/direct the relationship semantics for research-execution and artifact-production ATTEMPT identities, including:
- whether a research execution may produce zero, one or many artifact-production attempts;
- whether an artifact-production attempt can derive from multiple research executions;
- how pre-SPEC discovery artifacts are represented;
- how adoption of existing immutable bytes records source attempt versus current publishing attempt;
- whether the R16 broad research-attempt purposes or Draft 09 confirmatory-only scope governs the first slice;
- whether SPEC references one source CELL or multiple.

DL-037 already settles that the two ATTEMPT identities are distinct and linked; it does not settle these details. The design must not assume 1:1.

### D2 — journal event envelope/schema

Approve or revise the proposed common envelope, event-specific payloads, binding set, operation idempotency identity and hash-chain fields in §6. This is separate from selecting a physical serialization or backend. The four successful event names/order are already settled by DL-037; this decision concerns their field contract and versioning.

### D3 — journal-ahead-of-head recovery policy

Choose/direct the recovery policy for a durable event append whose head-commitment update did not complete. The safe default is fail-closed, read-only preservation, no auto-advance/truncation, followed only by an authorized new-epoch recovery procedure. The exact method for retaining/selecting earlier checkpoints under the new epoch remains unresolved.

## 11. Recommended sequence

1. Owner reviews D1–D3 and accepts/revises the logical schema directions. No implementation is authorized by that review.
2. After those decisions, prepare a detailed PostgreSQL DDL draft with exact types, PK/FK/unique/check constraints, indexes, transition guards and transaction boundaries.
3. Independently review that DDL against DL-032–DL-037, R18/R20 and the selected D1–D3 answers.
4. Only then define a separate non-production implementation/test task. Any Lab database activity or production-affecting action requires its own applicable authorization; no such action is authorized here.

## 12. Explicit non-goals

This design does not:
- execute or generate deployable SQL;
- connect to PostgreSQL, inspect Lab state or run migrations;
- create a journal writer, storage adapter, service or runtime integration;
- choose the journal format, backend, path, cryptographic algorithm or independent physical failure domain;
- select backup/PITR products, retention, RPO/RTO or power-loss durability claims;
- alter Ledger v3, access policy, observation territory or research protocols;
- decide the ATTEMPT relationship or journal-ahead repair algorithm on the Owner's behalf;
- authorize Lab or Production changes.

**Disposition:** R36 design proposal prepared for Owner review. The next implementation gate remains closed pending the decisions in §10 and a later DDL-specific review.

## 13. D1 — source-traced relationship recommendation (2026-12-24)

This section records a design recommendation based on direct inspection of the current tracked producer/consumer scripts and the accepted logical contracts. It is not an Owner decision and does not freeze schema.

### 13.1 What the source actually demonstrates

The R14 trace correctly found no implemented autonomous S0–S7 lifecycle or general research-state writer. The existing protocol scripts are separate experiment entry points, not a hidden unified ATTEMPT model. Their file operations nevertheless provide concrete cardinality evidence:

- `protocols/exp0002_events.py` is one script execution that writes two distinct Parquet outputs: `EXP_0002_H1_events_discovery.parquet` and `EXP_0002_H1_eligibility_discovery.parquet` (lines 70–79).
- `protocols/exp0002_a3_run.py` writes one NPZ accumulation artifact and a separate run-info record (lines 114–120).
- `protocols/exp0002_a3_report.py` consumes both the A3 NPZ and the EXP-0002 events Parquet, and writes distinct calibration / primary-variant / secondary-analysis CSV outputs depending on mode (lines 7, 27, 39–41).
- `protocols/exp0001_primary.py` consumes one events Parquet and writes multiple result artifacts: variants, profiles and (in real mode) by-symbol output (lines 44–51).
- `protocols/exp0001_g_selection.py` writes a gate-by-symbol-day CSV and a separate G-selection result text file (lines 40–55).

These are source-code facts, not claims that the scripts were run in this review. No experiment, data, runtime or Lab access was performed.

**Direct implication:** a single research script execution can produce multiple independently identifiable output artifacts. Conversely, one artifact-producing execution can consume multiple upstream artifacts. The latter is already represented by R18's artifact-parent lineage; it is not evidence that multiple research-execution ATTEMPTs jointly own one artifact-production ATTEMPT.

### 13.2 Keep three relationships separate

1. **Execution → produced artifact publications.** This is the relationship between the research-execution ATTEMPT and artifact-production ATTEMPT.
2. **Artifact → consumed parent artifacts.** This is R18's ordered/role-labelled `artifact_parent` lineage. It can point to outputs from multiple earlier research executions.
3. **Adoption → prior immutable payload.** This is R20's `adopted_payload_from` provenance to the prior immutable generation/source attempt. The current publication attempt does not revive or replace the earlier attempt.

Conflating these three edges would either lose lineage or force a false many-to-many ATTEMPT relationship.

### 13.3 Recommended relationship and cardinality

**Recommendation for the initial V3 model:**

`research_execution_attempt 1 ─── 0..N artifact_production_attempt`

- A research execution may produce zero artifacts (for example, it fails before publication), one artifact, or many artifacts.
- Each artifact-production ATTEMPT belongs to exactly one research-execution ATTEMPT: it is the per-`artifact_key` publication attempt initiated for one executing run.
- A retry of research computation is a new research-execution ATTEMPT. Each new per-artifact publication attempt has its own identity and points to that new execution.
- A retry of publication under R18/R20 is a new artifact-production ATTEMPT under the same still-relevant research execution, with its own fence/attempt identity. If it adopts bytes, `adopted_payload_from` points to the earlier immutable generation/source publication attempt.
- An artifact attempt's multiple consumed inputs are recorded as `artifact_parent` edges, not as multiple research-execution parents.
- A research execution that emits no publishable artifact still remains a durable failed/partial execution record; absence of artifact attempts is not interpreted as absence of execution.

This is a one-to-many relationship, **not** 1:1 and not many-to-many for the execution-to-publication edge. A relational FK from each artifact-production ATTEMPT to exactly one research-execution ATTEMPT is sufficient for this initial model; a generalized association table is not justified by the inspected paths. The artifact's parent-input graph already carries the multi-source provenance.

### 13.4 Pre-SPEC discovery and the R16 / Draft 09 mismatch

R16 §3.4 proposes an ATTEMPT with a mandatory SPEC parent but lists discovery diagnostics, calibration and confirmation as purposes. Draft 09 §3 and §5.1 narrow its ATTEMPT to a confirmatory run per frozen SPEC. Neither formulation adequately records an S1/S2 discovery scan execution before any SPEC exists.

**Recommendation:** define the DL-037 research-execution ATTEMPT as the general run identity, cycle-bound and purpose-typed:
- `cycle_id` is required;
- `spec_id` is nullable for cycle-level discovery/scan execution, but required for a confirmatory execution;
- a discovery execution may be linked to the CELL records it generated (or to a scan manifest whose CELL rows are all children of the same cycle);
- calibration/diagnostic executions are explicitly typed and cannot be relabelled as confirmation;
- confirmatory executions retain Draft 09's per-SPEC `attempt_no`, frozen-spec identity, confirmatory input manifest, sufficiency verdict and `statistic_computed` flag;
- retries are new execution ATTEMPT identities; an audit replay is separately marked and cannot change a terminal outcome.

This treats Draft 09's confirmatory ATTEMPT as a constrained kind of research execution rather than forcing every discovery execution to invent a SPEC parent. It requires a narrow reconciliation of the two proposed documents before DDL; neither R16 nor Draft 09 is an Owner-approved schema.

### 13.5 Adjacent SPEC → CELL cardinality

Draft 09 §5.1 and conservation rule C2 specify exactly one source CELL per SPEC, while R16 §3.3 allows source CELL(s). The current experiment scripts do not implement a general SPEC freeze and therefore do not establish a need for multiple source CELL parents.

**Recommendation for the first slice:** one promoted CELL → zero or one SPEC; every SPEC has exactly one source CELL. If a future hypothesis genuinely combines multiple candidate cells, represent the composite as an explicit derived/promoted CELL with its own canonical coordinates and provenance, rather than silently making SPEC-to-CELL many-to-many. Revisit only when a concrete grammar requires it.

### 13.6 D1 recommendation summary — Owner decision still required

The proposed first-slice model is:

- general research-execution ATTEMPT: one cycle parent, optional SPEC for discovery, mandatory SPEC for confirmation;
- artifact-production ATTEMPT: exactly one research-execution ATTEMPT parent, one `artifact_key` slot per attempt;
- one research execution may own zero-to-many artifact-production ATTEMPTs;
- multi-input artifact lineage is represented by `artifact_parent`, not by multiple research-execution parents;
- adoption provenance remains a separate edge to the prior immutable generation/source publication attempt;
- one promoted CELL per SPEC for the initial bounded grammar.

This recommendation resolves the cardinality question without adding a generic many-to-many registry or confusing computation, publication and data lineage. It remains **PROPOSED — OWNER DECISION REQUIRED**. No DDL or implementation is authorized by this analysis.

### 13.7 D1 Owner disposition (2026-12-24)

**OWNER-ACCEPTED — DL-040.** The Owner accepted the source-traced D1 relationship/cardinality recommendation in R36 §13. The accepted logical constraints are:
- every research-execution ATTEMPT belongs to one CYCLE;
- its SPEC reference is nullable for pre-SPEC discovery/scan and required for confirmatory execution;
- one research-execution ATTEMPT may own zero or more artifact-production ATTEMPTs;
- each artifact-production ATTEMPT belongs to exactly one research-execution ATTEMPT;
- multi-input artifact lineage is represented by R18 artifact_parent, not multiple research-execution parents;
- adoption provenance remains separate and identifies the earlier immutable payload/source publication attempt;
- every initial-slice SPEC has exactly one PROMOTED CELL parent; one PROMOTED CELL produces at most one SPEC under the initial grammar.

This accepts logical semantics only. It does not freeze SQL names/types/constraints/indexes/transactions or authorize DDL, database activity, journal writer, adapter, runtime integration, Lab/Production change or deployment. D2 and D3 remain Owner-reserved.

## 14. D2 — recommended logical event-envelope and payload contract (2026-12-24)

This section is a non-binding recommendation for the D2 Owner decision. It specifies logical identity, binding and evidence semantics only. It does not select JSON/CBOR/row encoding, file layout, hash algorithm, canonical byte encoding, signature scheme or physical journal backend.

### 14.1 Common immutable envelope

Every committed event should contain or unambiguously bind:

| Field | Contract |
|---|---|
| `journal_id` | Stable identity of the journal stream. |
| `recovery_epoch` | Current journal recovery generation. A new authorized recovery establishes a new epoch; all prior writer tokens are stale. |
| `sequence` | Strictly increasing event position within `journal_id + recovery_epoch`; never inferred from timestamps. |
| `event_id` | Unique identity allocated to the committed logical event. |
| `operation_id` | Caller-stable identity of the append operation. Same operation identity plus same canonical payload returns the same event; same operation identity plus different payload is a hard conflict. |
| `event_type` | Exactly one of the four DL-037 successful-path event names. No failure/abandonment event is added by D2. |
| `checkpoint_id` | Identity of the checkpoint lifecycle; reuse/new-ID semantics remain exactly DL-037. |
| `writer_fencing_token` | Monotonic token for serialized writer authority. A token from a prior recovery epoch is invalid. This is not the consistency-cut epoch. |
| `previous_event_hash` | Hash link to the previous committed event in the same journal epoch; genesis handling remains a versioned format rule. |
| `envelope_schema_version` | Version of the common envelope contract. |
| `payload_schema_version` | Version of the event-type-specific payload contract. |
| `canonicalization_profile_id` | Identifies the versioned canonical representation used for digest calculation; not a choice of physical storage encoding. |
| `digest_algorithm_id` | Identifies the digest algorithm used for payload and event integrity. The algorithm itself remains unselected. |
| `canonical_payload_digest` | Digest of the canonical event-specific payload. |
| `event_hash` | Integrity digest over the canonical envelope fields and payload digest, including the previous-event link; excludes its own value. |
| `created_at` | Audit timestamp only. It is not sequence, ordering, freshness or recovery authority. |
| `binding` | The immutable common checkpoint binding described below. |

The binding is identical across all events for one checkpoint and includes:
- PostgreSQL cluster/system identity and database backup-set identity;
- exact database recovery anchor: restore-point identity/name, LSN and required timeline/WAL context;
- consistency-cut identity and barrier epoch;
- immutable artifact manifest identity and digest, with completeness bound to the exact finalized-reference set;
- artifact backup/snapshot identity;
- explicit recovery profile/failure-domain label.

**Keep three epochs/identities distinct:**
1. `recovery_epoch` identifies the journal generation after an authorized recovery.
2. `writer_fencing_token` orders/authorizes the current writer and rejects stale writers.
3. `barrier_epoch` / `consistency_cut_id` identifies the database/artifact cut being backed up.

They must not be collapsed into one integer or reused as interchangeable authority.

### 14.2 Event-specific payloads

| Event | Required payload semantics |
|---|---|
| `CHECKPOINT_PREPARING` | Exact common binding; evidence that the finalization barrier drained in-flight finalizations, the PostgreSQL recovery anchor was established, the complete immutable artifact manifest was derived and verified, and the manifest was durably published before this event. Carries the writer fence and barrier/cut identity. Not a recovery selector. |
| `DATABASE_BACKUP_VERIFIED` | References the same checkpoint, database backup set and exact recovery anchor; records a successful restore-capability verification, verification method/version, and immutable sanitized evidence reference/digest. A mere backup-complete flag is insufficient. |
| `ARTIFACT_BACKUP_VERIFIED` | References the same checkpoint, artifact backup and exact manifest identity/digest; records inventory completeness and successful verification of every referenced immutable generation by identity, digest and byte length, with verification method/version and immutable evidence reference/digest. |
| `CHECKPOINT_RECOVERABLE` | References the exact PREPARING event and both exact side-verification event IDs; binds the same immutable checkpoint binding; records successful cross-store reconciliation evidence/reference/digest. It is the only positive recovery selector. |

The two side-verification events may be appended in either order. The final event must reference both and verify that their checkpoint ID, recovery epoch, writer fence, anchor, consistency cut and manifest bindings agree exactly.

### 14.3 Identity, append and chain constraints

- Unique event identity: one `event_id` per committed logical event.
- Unique order: `(journal_id, recovery_epoch, sequence)` is unique and sequence strictly increases within the epoch.
- Idempotency: `(journal_id, recovery_epoch, operation_id)` identifies one append operation. Same identity/same canonical payload returns the existing event; same identity/different payload conflicts. It creates no second sequence/event.
- Checkpoint continuation: preserve DL-037 checkpoint-ID reuse for the same bound anchor and manifest; use a new checkpoint ID for a new/abandoned checkpoint or changed anchor/manifest.
- Chain: each event commits to its predecessor hash; event hash binds the common envelope and canonical payload digest. A chain alone does not establish latest-head freshness; the separately retained head commitment remains required by DL-037.
- Append-only: no event update/delete, no timestamp-based reordering, and no last-write-wins.
- Unknown event types, unsupported schema versions, invalid digests, duplicate operation IDs with changed payload, broken sequence/chain, or mismatched bindings fail closed.
- The four successful-path event types remain exactly those accepted by DL-037. Failure/abandonment event vocabulary is outside D2 and requires a separate decision if needed.

### 14.4 Versioning and implementation boundary

D2 may accept the above field meanings and invariants while leaving the following open: physical serialization, canonical byte encoding details, digest algorithm choice, optional authentication/signatures, genesis representation, journal file/database format, storage path/backend, retention and backup method. These are separate physical-format and operational decisions; they must be versioned and tested before a writer is implemented.

**Recommendation:** accept §§14.1–14.4 as the logical D2 contract, with the three epoch concepts kept distinct. Do not approve SQL DDL, a journal writer, physical format/backend or deployment as part of D2.

### 14.5 D2 Owner disposition (2026-12-24)

**OWNER-ACCEPTED — DL-041.** The Owner accepted the logical event-envelope and event-specific payload contract in §§14.1–14.4.

This acceptance fixes the logical fields and invariants only. Physical serialization, canonical byte encoding, digest algorithm, authentication/signatures, genesis representation, journal format/backend, storage location, retention/backup and implementation remain open. No failure/abandonment event vocabulary is added. No DDL or writer implementation is authorized.

## 15. D3 — recommended journal-ahead-of-head recovery policy (2026-12-24)

This is a proposed logical recovery policy for Owner disposition. It does not authorize an automatic repair routine or journal writer.

### 15.1 Detection and immediate state

If the journal contains a complete event beyond the sequence/hash named by the separately retained latest-head commitment:

1. Enter a persistent RECOVERY_HOLD state.
2. Block all checkpoint selection, journal appends, checkpoint retries and writer acquisition.
3. Preserve the journal and head commitment byte-for-byte as evidence; do not truncate, rewrite, delete, compact or replace either.
4. Do not advance the head to the journal tail, even when the tail event has a valid digest and hash-chain link.
5. Treat every event after the verified prior head as uncommitted evidence, not as a committed logical transition or recovery selector.

A valid hash chain proves internal consistency of the tail; it does not prove that the head update committed. The old head is the commit frontier.

### 15.2 Authorized recovery procedure

Resumption requires an explicit, auditable recovery authorization and a new recovery_epoch. The procedure must:

1. Preserve immutable copies/references and digests of the pre-recovery journal and head evidence.
2. Verify the old head commitment and the entire journal prefix through that exact sequence/hash. If this cannot be established, no prior checkpoint is automatically eligible.
3. Classify all records after the old head as uncommitted historical evidence. They remain preserved and are never silently adopted into the committed history.
4. Establish a new recovery epoch and invalidate every prior writer-fencing token.
5. Create an auditable recovery-decision record outside the ordinary four-event successful-checkpoint vocabulary. It identifies the old epoch/head, preserved evidence, new epoch, authorization, operator/reason and the explicit disposition of prior checkpoint IDs.
6. Permit only those earlier CHECKPOINT_RECOVERABLE records that lie within the verified old committed prefix and whose complete database/artifact bindings still pass the normal recovery-selection checks. If no such record can be proven, checkpoint selection remains blocked.
7. Initialize the new epoch's head from its explicitly established genesis/recovery anchor. No old-epoch writer may resume.

The recovery-decision record is not a fifth successful-checkpoint event and does not change DL-037's four-event path. Its exact physical representation remains a later format detail.

### 15.3 Explicit prohibitions

- No automatic head advancement to the journal tail.
- No automatic truncation or deletion of the ahead records.
- No adoption of an ahead CHECKPOINT_RECOVERABLE event merely because its payload and chain validate.
- No reuse of old writer tokens or sequence authority in the new epoch.
- No checkpoint selection from an unverified prefix or incomplete recovery-decision record.
- No resumption solely because a human has inspected the files informally; the authorized recovery decision and evidence must be durably recorded.

### 15.4 Recommendation and limits

**Recommendation:** accept this fail-closed, preserve-both, verified-prefix policy. The previously committed head defines the maximum committed prefix; journal records beyond it are preserved but never promoted automatically. Recovery is an explicit authorized transition to a new epoch, with prior checkpoint eligibility limited to complete recoverable records inside the verified old prefix.

This policy does not provide protection against joint rollback/loss of the journal and local head with the whole device; that limitation remains explicitly accepted by DL-037. It does not select a physical recovery-record format, journal backend, cryptographic mechanism or implementation. No automatic repair, DDL, journal writer or deployment is authorized.

### 15.5 D3 Owner disposition (2026-12-24)

**OWNER-ACCEPTED — DL-042.** The Owner accepted the fail-closed, preserve-both, verified-prefix policy in §§15.1–15.4.

This acceptance settles the logical recovery policy only. The physical representation of the recovery-decision record, journal format/backend, storage placement, cryptographic mechanism and implementation remain open. No DDL, journal writer, adapter or deployment is authorized.

## 16. Status reconciliation after Owner decisions (2026-12-24)

Sections 9–10 record the DDL-readiness and Owner-decision status at the time R36 was first drafted. The subsequent Owner dispositions supersede only the then-open D1/D2/D3 blockers:

- D1 relationship/cardinality semantics are **OWNER-ACCEPTED — DL-040** (§13.7).
- D2 logical external-journal envelope and event payload semantics are **OWNER-ACCEPTED — DL-041** (§14.5).
- D3 fail-closed journal-ahead-of-head recovery policy is **OWNER-ACCEPTED — DL-042** (§15.5).

Accordingly, the earlier DDL-readiness rows for SPEC/CELL cardinality, research/artifact ATTEMPT relationship, journal envelope and journal-ahead recovery must no longer be read as unresolved Owner decisions. Their logical semantics are settled within the exact scope of DL-040–DL-042.

This does **not** mean that exact PostgreSQL table/column names, SQL types, constraints, indexes, triggers, transaction functions or deployable migration have been approved. Those are the subject of the separate design-only R37 task. R37 may prepare a proposed DDL text artifact for review; it may not execute SQL, connect to a database, create a migration deployment, or introduce a journal table/projection in PostgreSQL. The external journal's physical format/backend, canonical byte encoding, digest algorithm, authentication, recovery-decision record representation, storage placement and operational policy remain unselected.
