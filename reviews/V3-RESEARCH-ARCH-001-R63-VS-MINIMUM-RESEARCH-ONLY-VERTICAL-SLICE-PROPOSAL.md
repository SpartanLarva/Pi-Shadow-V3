# V3-RESEARCH-ARCH-001-R63-VS — Minimum research-only vertical slice: implementation-readiness proposal

**Task:** V3-RESEARCH-ARCH-001-R63 (vertical-slice readiness, issued 2026-12-31)
**Task branch:** `task/V3-RESEARCH-ARCH-001-R63-initial-research-store-vertical-slice-readiness`
**Execution-start HEAD (actual remote tip, verified before work):** `24841d892685d16594f2533b0db4301e4674ae24`. The task names the state-synchronized base `e412fac9296a735c55037c0657f8f2cdc79fa17e`; the actual tip is one commit later (the Channel A issuance commit).
**Status of this document:** **PROPOSED — NOT APPROVED.** Nothing here is an Owner decision, a schema approval or an implementation authorization. No code, SQL, test, Lab, database, data or runtime activity was performed for this document; the only commands run were repository reads (`git fetch`, `git ls-remote`, `git hash-object`, file reads).

Status words are used literally: **VERIFIED (source)** = read in a file at the stated blob; **LAB-REPORTED** = claimed by a Channel B report/review, not reproduced; **PROPOSED** = design offered here or in a draft; **NOT VERIFIED / UNKNOWN / OPEN / NOT PROVEN** as defined in `CLAUDE.md` §6.

---

## 0. Summary

1. **What can run research-only today:** nothing end to end. Discovery-period data access (loader + territory) exists and is reusable; the Research State Store has four working writers on the Lab (F4, F5, F6; F1 installed but NOT ACCEPTED) and a *test-fixture* schema; **no** candidate-scan code, spec emitter, cycle/cell/spec/attempt writers, F2/F3, trusted canonicalizer, artifact publisher or orchestrator exists in the repository.
2. **Smallest executable slice (proposed "RS-0"):** discovery-only S0–S3 — one cycle, one pre-SPEC `DISCOVERY_SCAN` research attempt, one finalized scan artifact, every candidate cell with a disposition, one frozen SPEC per promoted cell, cycle closed. No confirmation, no outcomes, no guarded data, no registry/broker wiring, no downstream consumer.
3. **Critical path is writer contracts, not code volume.** The review of F1 (R63 F1 task) showed that the R50-C1 reference text is *not* accepted authority beyond F4 (DL-058). F2, F3 and the research-lifecycle writers R1/R3/R3b/R4/R5/R5b/R8 exist only as R43 reference text. They need an Owner-accepted API-contract package (as DL-070 did for F1) before they can be implemented without invention (§6, D3).
4. **Earliest reliable cycle by 2027-01-03:** only a *synthetic-data* RS-0 on the existing Lab schema is plausibly reachable, and only if the Owner accepts the §6 package at the start of the window. Real-data scanning additionally needs a loader data-root configuration change (the committed loader contains placeholder paths) and Owner choice of grammar and rules. **Statistical confirmation and Production are not represented as reachable** (§9).

---

## 1. Evidence inventory and status classes

### 1.1 Existing capabilities (VERIFIED (source) at the stated blobs)

| Capability | Path | Blob | Note |
|---|---|---|---|
| Territory authority | `data_contract/observation_territory.py` | `1bed22aea25cbdfbe17694e3c61e0aba3f082d60` | `get_observation_territory()` (frozenset, pinned manifest hash), `canonicalize()`, `require_in_territory()`; no fallback source |
| Territory manifest | `data_contract/observation_territory_v1.json` | `44e06769c538fe5ac6ecd658c0e49ce3018c457b` | pinned by `PINNED_SYMBOLS_SHA256` in the module |
| Loader (legacy guard + territory) | `data_contract/loader.py` | `e63ac7a62e9409a7bbe3430c705d43fda2ba0091` | `GUARD_FROM='2026-08'`; `load`, `load_funding`, `load_premium`, `load_quotes`; every call appended to `<registry>/access_log.jsonl` |
| Protocol data wrapper | `protocols/exp0001_common.py` | `e3eac340ee428b5c28185094ee4599027d9fb65b` | `symbols()` = sorted territory; `load()` via the loader; `MONTHS` runs to `2026-11` (includes guarded months) |
| Data-adaptive selection (pattern only) | `protocols/exp0001_g_selection.py` | `76f95e93676412c6ea554dcf6b81ab620df87d3e` | past-only tick/gate selection; one-off, not an engine |
| Event builder (pattern only) | `protocols/exp0002_events.py` | `e57b6204b22112b1f5d4ef22d3b4d8339a043a0e` | EXP-0002 discovery window `2026-01-31..2026-07-31`; one-off |
| TR/ATR arithmetic | `protocols/exp0001_tr_atr.py` | `cbc4bb8772eb6f8ede6160158a6ceb243165fc0d` | reusable only where a hypothesis needs it |
| Legacy hypothesis registration helper | `registry/register_hypothesis.py` | `8a72ed5654d51da78d7bdb5e69310ae29534993b` | not a spec freeze; not used by RS-0 |
| Pure registry/v2, policy, ledger | `data_contract/registry_contract.py` `984e16c14881e9236c8506e7064ffd768ab7de18`, `access_policy.py` `0f4b488cf1cd41af7fadbd96696ad3ebcdb30f9a`, `ledger_v3.py` `598040aecbf7367dbad4fb947e38be7d259ca9db` | | not wired into the loader (R15 §4; DL-054..057 are architecture decisions only) |
| F4 writer | `sql/rss_transition_artifact_attempt.sql` | `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c` | Lab-installed (R58); unchanged |
| F5 writer | `sql/rss_open_conflict.sql` | `e9504348b5602dccd86d15c4b954a7a1c3a7fbba` | Lab-installed (R59-C2); unchanged |
| F6 writer | `sql/rss_release_conflict_hold.sql` | `a1b8447d3af65cd144fc22b50e033841464232f4` | Lab-installed (R62); unchanged |
| Schema as tracked | `sql/r56c2_f4_fixture_a_roles_schema.sql` `c3f833d2489752a9c295fcb55e1591ccbe42c0ec`; `…_b_tables_functions.sql` `39d43406e6f38e826327f1badd3184533402f286`; `…_c_grants.sql` `68e4d234a213699701327270c081d47151d0515e` | | **test fixture** (see §1.3) |
| Fixture helpers | `sql/r59_f5_fixture_helpers.sql` | `a96ba91da927bda7ff033022d6e54379fd136dae` | synthetic slot/attempt/generation helpers in schemas `r56t`/`r59t` |

### 1.2 Reported Lab evidence (LAB-REPORTED; raw host captures are not in the repository)

R56-C2/R58/R58-R1 (F4), R59/R59-C2 (F5), R62 (F6): reviewed PASS WITH LIMITATIONS or equivalent per `CURRENT_STATE.md`. Persistent V3-only cluster, socket-only, database `pi_shadow_v3_f4_lab`. R34 (independent review blob `24d6441d4f6422e47116e7592a9df927cf6df1e6`, PASS WITH LIMITATIONS): `renameat2(RENAME_NOREPLACE)` no-overwrite publication, fsync ordering and 100×8 concurrency on the designated data volume; SIGKILL boundary tests; **power-loss durability NOT VERIFIED**.

### 1.3 Facts about the schema that the task asks to confirm

- **The Lab schema is not a committed deployable schema.** The only tracked DDL is the R56-C2 *fixture* set (`sql/r56c2_f4_fixture_a/b/c_*.sql`, built by `sql/r56c2_build_fixture.py` from fenced regions of the R43/R47-C2 review text). Its header says "bounded fixture"; its grants file creates no view and grants only `rss.transition_artifact_attempt`. R43 itself is **PROPOSED — NOT APPROVED; NOT EXECUTED** (task §2); DL-061 accepted only the F4 DDL erratum. There is no migration, version table or deployable DDL (R43 §12.B item 10).
- **Present in the fixture (relations):** `artifact_kind_contract`, `research_cycle`, `cycle_header_amendment`, `cycle_transition`, `candidate_cell`, `cell_disposition`, `research_execution_attempt`, `research_attempt_transition`, `research_spec`, `research_outcome`, `outcome_review`, `outcome_evidence`, `artifact_publication_slot`, `artifact_slot_parent`, `artifact_production_attempt`, `artifact_attempt_transition`, `artifact_generation`, `artifact_conflict_incident`, `artifact_slot_event`, `artifact_generation_transition`, `artifact_parent`, `restore_barrier`, `restore_barrier_event`, `restore_reconciliation_item`, `idempotency_record`, plus guard/trigger functions (`deny_mutation`, `edge_allowed`, `guard_transition_chain`, `guard_projection`, the deferred projection-equality checks, `guard_cycle_header`, `freeze_cycle_on_first_disposition`, `barrier_open`).
- **Absent from the tracked fixture:** all R43 §6.8 views; every research-lifecycle writer R1–R8; F2, F3, F7, F8, F9; the trusted canonicalizer; grants for anything but F4 (F5/F6/F1 ACLs were applied ad hoc by the R59/R62/R63 runners); any reference-data seed path for `artifact_kind_contract` (the harnesses insert rows as superuser).
- **Lab state reported by the F1 task (LAB-REPORTED):** F1 additionally installed (NOT ACCEPTED, see §1.4); the R62 case-9 contradictory synthetic slot remains and must not be reused.

### 1.4 Status of F1 as seen from refs outside this task's base

This task's base does not contain the F1 files. Refs read for context only: `task/V3-RESEARCH-ARCH-001-R63-f1-reserve-artifact-attempt-implementation` (F1 source `sql/rss_reserve_artifact_attempt.sql`, blob `aa3d2e9329062dd947c331a1c1e5dee01aa414a0`, branch tip `13d911068fea7a2d0fdc6aad94862333993766e2` at the time of reading, VERIFIED by `git rev-parse`), `review/V3-RESEARCH-ARCH-001-R63-independent-review` (verdict FAIL — CORRECTION REQUIRED) and `task/V3-RESEARCH-ARCH-001-R63-C1-f1-contract-correction` (tip `382b10291433b8a9e4d1d373fa67ec52294abded`; review branch tip `df5b25a85702aa4f1576732300d0c1439df16785`; reports DL-070 Owner acceptance of the F1 API contract and issues the correction). **DL-070 is not in this task's `DECISION_LOG.md`**; it is cited here as reported by the R63-C1 branch's `CURRENT_STATE.md`. F1 therefore counts as **implemented-but-NOT ACCEPTED** until C1 is done and independently reviewed.

---

## 2. First-slice boundary (task §4.1)

### 2.1 Proposed lifecycle RS-0 (discovery-only; each step names who writes what)

| Step | Action | Authoritative record | Writer / component | Exists? |
|---|---|---|---|---|
| L0 | Preconditions: territory manifest pin OK; barrier closed; kind-contract rows seeded; roles/ACLs as §4.4 | — | Owner-run seed; Lab runner | seed path ABSENT |
| L1 | Create cycle: discovery period (unguarded months only), data-contract id, code/env identity, pre-cycle history digest, rule ids/versions; transition `OPEN` | `research_cycle`, `cycle_transition`, `idempotency_record(CYCLE_CREATE)` | R1 `create_cycle`, R8 `transition_cycle` | tables PRESENT (fixture); writers ABSENT |
| L2 | Create research attempt `purpose=DISCOVERY_SCAN` (no SPEC), `CREATED`→`RUNNING` | `research_execution_attempt`, `research_attempt_transition`, `idempotency_record(RESEARCH_ATTEMPT_CREATE)` | R5, R5b | writers ABSENT |
| L3 | Scan: for the territory subset and discovery months, read **only through the loader**; enumerate the whole bounded grammar; compute per-cell descriptive statistics | in-memory → payload bytes | NEW scan code (`research/` is a placeholder) | ABSENT |
| L4 | Publish scan output as one artifact: trusted canonicalizer builds request bytes + key; F1 reserve (T1); F4 `CREATED→RUNNING` (T2); write temp file, fsync, `renameat2(NOREPLACE)`, fsync directory, read back (no DB tx open); F2 register (T3); F3 finalize + attempt `SUCCEEDED` (T4) | `artifact_publication_slot`, `artifact_slot_parent`, `artifact_production_attempt`, `artifact_attempt_transition`, `artifact_generation`, `artifact_generation_transition`, `artifact_parent`, `idempotency_record(ARTIFACT_RESERVE)` | F1 (impl., NOT ACCEPTED), F4 (impl.), F2/F3 (ABSENT), canonicalizer (ABSENT), file publisher (ABSENT; R34 evidence for the primitive only) | see §4 |
| L5 | Record every enumerated cell (all, not just winners) | `candidate_cell`, `idempotency_record(CELL_CREATE)` | R3 `create_cell` | ABSENT |
| L6 | Apply the predeclared promotion rule to the stored statistics; record a disposition for every cell (`PROMOTED / NOT_PROMOTED / INSUFFICIENT_DATA / EVALUATION_FAILED`). The first disposition freezes the cycle header (same transaction) | `cell_disposition`; `research_cycle.header_frozen_at` | R3b `dispose_cell` | ABSENT |
| L7 | Freeze one SPEC per promoted cell: canonical spec bytes (binding cycle and source cell), `spec_id = sha256(bytes)`, `inferential_validity_status = NOT_ASSESSED` | `research_spec`, `idempotency_record(SPEC_CREATE)` | R4 `create_spec` | ABSENT |
| L8 | Close the research attempt (`SUCCEEDED`/`FAILED`/`ABORTED` with reason) and the cycle (`CLOSED`, or `ABORTED` with reason) | transitions | R5b, R8 | ABSENT |

The cell/disposition/spec rows reference the scan artifact only by `evidence_window_ref`/`generated_by_research_attempt_id`/`evaluated_by_research_attempt_id` columns; there is **no** declarative FK from a cell to the artifact generation in the fixture (the lineage cell → artifact is by research attempt and artifact request identity). This is a lineage-completeness gap to be stated, not hidden (§4.5 item 6).

### 2.2 Inputs and the authorized discovery boundary

- Symbols: `get_observation_territory()` (or a declared subset of it, DL-018) only; never `available_symbols()`, directory listings or protocol-local lists (VERIFIED (source): `exp0001_common.symbols()`).
- Months: only months strictly before `GUARD_FROM = '2026-08'` (VERIFIED (source): `loader.py` line 10). `exp0001_common.MONTHS` includes `2026-08..2026-11` and **must not be reused** as the RS-0 window; the cycle header's `discovery_period` is the single window source and the scan must refuse any month at or after the guard.
- `hypothesis_id` is `None` for every RS-0 read (DL-056: no-ID requests are allowed only outside the guarded boundary; no legacy ID is ever supplied).
- Access log: the loader appends to `registry/access_log.jsonl` under the directory named by `PISHADOW_REGISTRY_DIR` (default a placeholder path inside the repository). Runtime RS-0 runs must set that variable to a directory outside the repository clone so access logs are never committed (public-repository rule).
- **Real-data blocker (VERIFIED (source)):** the committed loader's data roots are sanitized placeholders (`<DATA_ROOT>`, `<V3_REPO>`); as committed it cannot read data. A real-data run needs a configuration mechanism (for example an environment variable with the same pattern as `PISHADOW_REGISTRY_DIR`) — a *change to an existing component*, reserved to a separate task and review. Synthetic-data RS-0 does not need it.

### 2.3 Reused versus newly implemented

| Reused unchanged | Newly implemented (all ABSENT today) |
|---|---|
| territory authority; loader guards and logging; F4/F5/F6; the fixture schema (as Lab test schema) | candidate grammar and scan; promotion rule code; spec emitter and canonical SPEC encoder; trusted canonicalizer + parent-array builder (IB-13); artifact payload publisher/reader (no-replace publication, read-back, digest/length); F1 corrections (C1) ; F2; F3; R1, R3, R3b, R4, R5, R5b, R8; run orchestrator with deterministic idempotency keys; conservation/lineage checker (Draft 09 §5.5, A-2) |
| EXP-0001/2 *patterns* (past-only selection, loader use) | everything EXP-specific (tick/gate/G, event construction) — parameters are **not** transferable (R15 §2) |

### 2.4 Deliberately excluded from RS-0

Confirmation (S4–S6), alpha allocation and `CONFIRMATORY` cycle state, guarded months and any registry/v2 or broker wiring (DL-054..057), `research_outcome`/`outcome_review`/`outcome_evidence` and R6/R7, `cycle_header_amendment` and R2, F7 orphan adoption, F8 generation transitions, F9 restore functions and any restore/checkpoint journal, replacement/supersession/takeover (DL-044), incremental artifacts, composed artifacts, Ledger v3 extension, V2 components, any consumer in Strategy/Factory/Shadow/Recommendation/approval (A-11), and the Production path.

---

## 3. Dataflow trace (producers → consumers)

| Item | Producer | Consumer(s) | Evidence |
|---|---|---|---|
| Symbol set | `get_observation_territory()` | `exp0001_common.symbols()`, loader `_terr_*` | VERIFIED (source) |
| 5m bars | loader `load()` (zip read) | `exp0001_common.load` → protocol code | VERIFIED (source) |
| Access log record | loader `_log` | none inside V3 research code (audit only) | VERIFIED (source) |
| Cycle/cell/spec/attempt rows | R1–R8 (ABSENT) | later writers (FK parents), F1 requester check (reads `research_execution_attempt` + latest `research_attempt_transition`) | F1 source blob above; fixture |
| Artifact request key | canonicalizer (ABSENT) | F1 (key = sha256(bytes) check) | R43 §7.12 |
| Scan payload file | publisher (ABSENT) | F2 (digest/length/locator recorded), readers of the artifact | R20 §§2, 13, 18; R34 |
| `artifact_generation` FINALIZED | F3 (ABSENT) | F1 step 10 (reuse), later consumers | R43 §7.7 |

`imported ≠ called ≠ produced ≠ consumed` check for the one live path: F4/F5/F6 are *called* only by their own harnesses; no research code calls any writer today. (VERIFIED (source) by a repository grep for the three function names: matches only in `sql/*harness*.py` and `sql/test_rss_*.py`.)

---

## 4. Minimal schema and writer proposal (task §4.2)

### 4.1 Relation subset

"Fixture lines" are approximate line ranges (taken from the `CREATE` statement positions; a relation extends to the next `CREATE`) and refer to `sql/r56c2_f4_fixture_b_tables_functions.sql` (blob `39d43406e6f38e826327f1badd3184533402f286`); columns, types, nullability, defaults, constraints and indexes are exactly as written there and are **not** repeated; this section states *use*, *status* and *gaps*. Every relation below is PROPOSED (R43/R47-C2 text) and fixture-installed on the Lab (LAB-REPORTED); none is Owner-approved DDL except what DL-061 accepted for F4.

| # | Relation | Fixture lines | Used in RS-0 by | Class | Idempotency / identity |
|---|---|---|---|---|---|
| 1 | `artifact_kind_contract` | 2–18 | F1 (reads), F2/F3 | reference (INSERT only; **no writer, no seed path**) | PK `(kind id, version)` |
| 2 | `research_cycle` | 20–39 | R1 insert; R3b freeze trigger | header immutable after first disposition (`guard_cycle_header`) | `CYCLE_CREATE` scope |
| 3 | `cycle_transition` | 55–67 | R1/R8 | append-only; chain guard | PK `(cycle, seq)` |
| 4 | `candidate_cell` | 69–81 | R3 | append-only; `UNIQUE (cycle, coordinates_digest)` | `CELL_CREATE` scope |
| 5 | `cell_disposition` | 83–98 | R3b | append-only; one per cell | via cell |
| 6 | `research_execution_attempt` | 100–126 | R5 | immutable row | `RESEARCH_ATTEMPT_CREATE` scope |
| 7 | `research_attempt_transition` | 128–138 | R5/R5b | append-only; chain guard | PK `(attempt, seq)` |
| 8 | `research_spec` | 140–176 | R4 | immutable; `spec_id = sha256(canonical_spec)`; at most one per promoted cell | `SPEC_CREATE` scope |
| 9 | `artifact_publication_slot` (+`artifact_slot_parent`) | 214–251 | F1 (insert/lock), F2/F3/F4/F5/F6 | current projection of history; updates only with `rss.writer_ctx='controlled'` | key = sha256(canonical request) |
| 10 | `artifact_production_attempt` + `artifact_attempt_transition` | 253–298 | F1, F4, F3 | one current per key (partial unique index); history authoritative | fence token per slot |
| 11 | `artifact_generation` + `artifact_generation_transition` + `artifact_parent` | 300–342, 398–440 | F2, F3 | immutable payload record + guarded projection; one FINALIZED per key | content digest |
| 12 | `artifact_conflict_incident`, `artifact_slot_event` | 363–396 | F5, F6 (via F1/F2/F3) | append-only | public ref `INC-…` |
| 13 | `idempotency_record` | 475–545 | all creating writers | immutable; scope-specific CHECKs | PK `(scope, key)` |
| 14 | `restore_barrier`, `restore_barrier_event` | 442–457 | `barrier_open()` read by P0 | read-only in RS-0 (0 rows; F9 excluded) | — |

Present in the fixture but **unused** in RS-0: `cycle_header_amendment`, `research_outcome`, `outcome_review`, `outcome_evidence`, `restore_reconciliation_item`.

### 4.2 Writer inventory for RS-0

| Writer | Source today | Contract authority | Needed before RS-0 |
|---|---|---|---|
| F1 `reserve_artifact_attempt` | implemented (branch), NOT ACCEPTED | DL-070 (reported) + R18/R20/DL-040/044 | C1 correction + independent review |
| F4 `transition_artifact_attempt` | VERIFIED (source), Lab | DL-045..052, DL-058..061 | none |
| F5 `open_conflict`, F6 `release_conflict_hold` | VERIFIED (source), Lab | DL-064..069 | none (F6 only as break-glass) |
| F2 `register_generation` | ABSENT | R43 §7.6 reference only; **not accepted** | Owner-accepted API contract (D3) |
| F3 `finalize_generation` | ABSENT | R43 §7.7 reference only; **not accepted** | Owner-accepted API contract (D3) |
| R1 `create_cycle` | ABSENT | R43 §7.11 reference; R16 §3.1 invariants (accepted DL-032 boundary only) | contract (D3) |
| R3 `create_cell`, R3b `dispose_cell` | ABSENT | same | contract (D3) |
| R4 `create_spec` | ABSENT | same; DL-040 (one SPEC per PROMOTED cell) | contract (D3) |
| R5 `create_research_attempt`, R5b `transition_research_attempt` | ABSENT | same; DL-040 (pre-SPEC discovery has no SPEC parent) | contract (D3) |
| R8 `transition_cycle` | ABSENT | same | contract (D3) |

Common properties proposed for every new writer (all PROPOSED; carried from the accepted writer taxonomy): `SECURITY DEFINER` owned by `rss_owner`; `SET search_path = pg_catalog, rss`; `SET rss.writer_ctx = 'controlled'`; P0 `rss.barrier_open()` first (artifact-visible writers) with result `REJECTED_RESTORE_BARRIER`; business outcomes through `rss.op_result`; SQLSTATE `22023` only for invocation-only cases *named in the contract* (DL-064/DL-066); class-23 for persisted-entity integrity violations (DL-065 pattern); no generic `WHEN OTHERS`; no COMMIT/ROLLBACK inside; idempotent replay for same key + same canonical bytes, `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST` otherwise.

### 4.3 Transactions and lock order (reference: R43 §8 and P-05; PROPOSED, reasoned, NOT RUN for new writers)

READ COMMITTED; fixed order **research parent rows (cycle → cell → spec → research attempt) before artifact slot → attempt → generation**; every artifact writer takes the slot lock before any attempt/generation lock (as F1/F4/F5/F6 do). Each writer is one short transaction (T1 reserve, T2 start, T3 register, T4 finalize, T5 conflict, T6 release); no file I/O or computation inside any transaction; `lock_timeout` recommended, value NOT chosen (P-24). A scan run spans many transactions; atomicity per record, not per cycle (§5.4 describes the resulting partial states).

### 4.4 Roles and ACL requirements (PROPOSED; R43 §9.2)

`rss_owner` owns objects and functions; `rss_writer` holds EXECUTE on the ordinary writers only; `rss_conflict_operator` on F6 only; `rss_restore_operator` on F9 only (unused in RS-0); `rss_reader` has no EXECUTE and no table privilege. No non-owner role has table INSERT/UPDATE/DELETE/TRUNCATE (LAB-REPORTED by the R63 F1 report; not re-checked here). Every function: `REVOKE ALL … FROM PUBLIC` then the exact grant, per function signature. Who may *hold* `rss_conflict_operator` is Owner-reserved and unresolved (R43 §12.B item 4); RS-0 never needs F6.

### 4.5 Gaps that must be labelled, not hidden

1. **No approved deployable DDL** (fixture only; no migration/version table). RS-0 on the Lab can run on the fixture schema as a *test schema*; this must not be called a deployed schema.
2. **No seed path for `artifact_kind_contract`.** RS-0 needs at least one row (proposed ids in §4.6).
3. **Views absent** (R43 §6.8): RS-0 does not depend on them if every reader queries base tables through a documented query set; if the Owner wants views, that is a schema task.
4. **Deferred completeness checks (R43 §7.3 item 6, IB-12)** are not shown to be implemented in the fixture beyond the triggers listed in §1.3; a task must enumerate which checks exist before RS-0 claims "complete lineage".
5. **Trusted canonicalizer (IB-13)** is an undesigned external component; the database does not prove the parent list equals the list inside the bytes (R43 §7.12). Conformance corpus is part of the first implementation task.
6. **Cell → artifact lineage is not declarative** (§2.1). Proposed remedy that adds **no relation**: the scan artifact's `canonical_request` includes `cycle_id`; each `candidate_cell.evidence_window_ref` records the artifact key (an `opaque_ref`); a conservation check (A-2) verifies equality. Adding a FK would be a schema change (Owner-reserved).
7. **Stalled attempt (no takeover, DL-044):** if the process holding an attempt vanishes, the attempt stays `is_current` and every later F1 for that key returns `ATTACHED_TO_ACTIVE`. RS-0 mitigation within accepted rules: deterministic idempotency keys so a restarted *same* research attempt replays its own key and recovers the attempt id and fence from F1's replay (LAB-REPORTED by the R63 F1 report as idempotent-replay behaviour; not re-checked here). A *different* requester receives the fence token on attach and could close the attempt with F4 — mechanically possible, but whether that is acceptable "reassignment" under DL-044 is **UNDECIDED** (D9).
8. **Payload file format/contract** (`format_contract_id/version`) and the byte-level canonical encoding of requests are not selected (R18 §13 leaves the profile open; R43 §7.12 point 2).
9. **Power-loss durability NOT VERIFIED** (R34); RS-0 must not claim it.

### 4.6 Proposed first artifact kind contracts (PROPOSED; ids are placeholders)

`rs0.scan.cell_statistics` v1: `stage_bearing=false`, `supports_incremental=false`, `spec_binding='SPEC_NOT_APPLICABLE'`, `may_be_outcome_evidence=false`; completeness class `FULL` only. One artifact per scan (not per cell) keeps the slice at one artifact reservation per cycle.

---

## 5. Scientific, territory and access boundary (task §4.3)

1. **Separation preserved:** RS-0 produces descriptive discovery statistics, dispositions and frozen SPECs. It computes no p-value, no validity claim (`inferential_validity_status = NOT_ASSESSED` is a label, not a claim), no PF/ROI/cost field (A-11), and nothing is consumed by any strategy, economic or approval component.
2. **Confirmation closed:** no `CONFIRMATION` research attempt, no read of any guarded period, no `CONFIRMATORY` cycle state. DL-030/DL-031's conditional-validity premise remains NOT PROVEN; RS-0 neither relies on nor tests it. Discovery outputs are never relabelled as confirmation (R16 §3.4).
3. **Territory invariant:** `loaded_symbols ⊆ get_observation_territory()`; only through `loader.py`. Test must include a negative case (a symbol outside the territory is denied before any file read) — existing behavior VERIFIED (source), existing tests `data_contract/test_observation_territory.py`/`test_loader_legacy_registry.py` are the baseline inventory.
4. **Guard:** no month ≥ `2026-08`; no hypothesis id; the cycle header window is checked against the guard *before* the first read, and the scan code refuses months outside the header window.
5. **No new access authority:** store rows grant nothing (R16 §4 items 10–11); RS-0 does not call `access_policy`, registry/v2/v3 or any broker.
6. **No V2:** no V2 reader/worker/pipeline; no collector migration is required by RS-0 (DL-027: none until a concrete dependency).

---

## 6. Owner-reserved choices (task §4.4) — decision package

Recommendations are PROPOSALS. "Proceeds independently" names work that does not depend on the decision.

**D1 — Slice scope and first data scope.** Alternatives: (a) RS-0 on **synthetic data only**; (b) RS-0 on real unguarded months for a declared territory subset; (c) (a) first, then (b) as a second task. *Evidence:* real reads need a loader data-root configuration change (§2.2) and a scientific grammar/rule choice (D7). *Recommendation:* (c). *Proceeds independently:* schema/writer/canonicalizer/publisher work, which uses synthetic payloads either way.

**D2 — Canonical byte encoding / canonicalization profile** for artifact requests, SPEC bytes and creation requests (R18 leaves it open; R43 §7.12). Alternatives: (a) UTF-8 JSON, sorted keys, no insignificant whitespace, integers/strings/booleans/null/arrays/objects only, **no floating-point numbers** (floats carried as decimal strings); (b) length-prefixed framed binary (the style R43 used for its inactive replacement-operation request); (c) other. *Consequence:* the choice fixes every `artifact_key`/`spec_id`; changing it later creates new identities. *Recommendation:* (a). *Proceeds independently:* nothing that computes identities.

**D3 — Writer API-contract package for F2, F3, R1, R3, R3b, R4, R5, R5b, R8** (result-code set, exact `rss.op_result`/return shape, named 22023 cases, class-23 cases, idempotency semantics, ACL), in the same form as the F1 package of DL-070. Alternatives: (a) accept R43 §§7.6, 7.7, 7.11 as written (reference text, with their known gaps: R1/R3/R4/R5 return `uuid`/`bytea` instead of `op_result`; replacement branches inert); (b) ChatGPT drafts two compact packages — **P-A: F2+F3**, **P-B: R1/R3/R3b/R4/R5/R5b/R8** — with Claude's traceability table of each step to accepted authority, then the Owner accepts or revises; (c) implement without a package (not recommended: it repeats the R63 F1 FAIL finding). *Recommendation:* (b). *Proceeds independently:* F1-C1; offline test scaffolding; the publisher adapter (R20 §18 is specific).

**D4 — Pre-SPEC outcomes** (R43 P-07/P-08/P-11). Alternatives: (a) discovery produces cells, dispositions and artifacts only (no outcome); (b) allow a SPEC-less discovery outcome (requires `research_outcome.spec_id` nullable — a schema change); (c) keep (a) for RS-0 and revisit. *Recommendation:* (c). *Effect:* R6/R7 and the outcome tables stay unused.

**D5 — Research purpose vocabulary.** The fixture CHECK lists `DISCOVERY_SCAN, DISCOVERY_DIAGNOSTIC, CALIBRATION, CONFIRMATION` (not from accepted text). Alternatives: (a) leave the vocabulary, but R5 accepts only `DISCOVERY_SCAN` in RS-0 (function-local allow-list, as DL-051 did for F4 reasons); (b) shrink the CHECK (schema change). *Recommendation:* (a). Confirmation therefore cannot be created by any granted writer.

**D6 — Header freeze and cycle close.** (P-06) Alternatives: (a) R16 minimum: header freezes at the first disposition, no amendment writer in RS-0 (a wrong header ⇒ new cycle); (b) stricter immutability from creation; (c) implement R2. Cycle end: (i) `CLOSED` after L8; (ii) leave `OPEN`. *Recommendation:* (a) and (i).

**D7 — Candidate grammar, statistics and promotion rule for the first *real-data* cycle** (research objective, grammar version, candidate-generation and promotion rule ids/versions). Alternatives: (a) a deliberately trivial mechanics grammar (e.g., a small countable family over bar-derived summary statistics), explicitly not a trading hypothesis; (b) a grammar derived from EXP-0001/2 patterns (re-specified, history recorded; parameters not transferred); (c) Owner-specified. *Recommendation:* (a) for RS-0. Not needed for the synthetic run beyond a toy grammar.

**D8 — Artifact kind contract rows and seeding path** (§4.6). Alternatives: (a) Owner-run privileged seed as part of the Lab runner, rows listed in the task; (b) a controlled writer for reference data (new function). *Recommendation:* (a) for the Lab; (b) deferred.

**D9 — Stalled-attempt recovery for RS-0** (DL-044 defines none). Alternatives: (a) none: only same-requester replay; a lost holder blocks that artifact key and is reported; (b) allow any attached requester to close via F4 (mechanically possible); (c) design a bounded operator closure procedure (new, reserved). *Recommendation:* (a) for RS-0, with the run orchestrator reporting `RUNNING BUT STALLED` (project loop-safety rule); (b)/(c) need a separate decision.

**D10 — Status of the tracked schema for RS-0.** Alternatives: (a) run RS-0 on the existing R56-C2 composite fixture as a *Lab test schema*, labelled non-deployable; (b) first commission a consolidated, independently reviewed deployable DDL from R43 + DL-061 + accepted contract packages. *Recommendation:* (a) for the Lab milestone; (b) is required before any non-Lab deployment (not part of RS-0).

**D11 — Payload file format and storage adapter boundary.** Alternatives: (a) newline-delimited UTF-8 JSON, deterministic key order, numbers as decimal strings, `format_contract_id` = `rs0.jsonl` v1; (b) Parquet; (c) other. Storage: the R33/DL-038 artifact root and the R34-validated `renameat2(RENAME_NOREPLACE)` idiom (no fallback). *Recommendation:* (a).

**D12 — Deferred, no decision needed for RS-0:** holders of conflict/restore operator roles, F7/F8/F9, journal, tamper evidence, migration/rollout, power-loss durability, content re-finalization after target loss, per-kind incremental contracts (R43 §12.B items 1–4, 9–13).

**Smallest package that unblocks the first implementation task:** D1 (scope), D2 (encoding), D3-P-A and D3-P-B (contracts), D8 (kind row), D10 (fixture status). D4–D7, D9, D11 have recommended defaults that the packages can state; they do not need separate Owner turns unless the Owner disagrees.

---

## 7. Acceptance and measurement (task §4.5)

**Nothing below has been run; all items are definitions.**

### 7.1 Baseline inventory and commands (offline, no database)

Repeat before and after every implementation task, reporting counts:
`python3 -m pytest -q -p no:cacheprovider sql/test_rss_open_conflict.py sql/test_rss_open_conflict_c1.py sql/test_rss_transition_artifact_attempt.py sql/test_rss_release_conflict_hold.py data_contract/test_observation_territory.py data_contract/test_loader_legacy_registry.py data_contract/test_ledger_v3.py`
(plus the F1 test file after C1). The pre-task baseline number for this combined command is **NOT MEASURED** here (no tests may run in this task); the first implementation task must record it before changing files. Also record blob ids of F4/F5/F6/F1 sources and tests and require them unchanged unless a task names a change.

### 7.2 State and lineage invariants (DB checks, Lab, separate authorization)

I1 every `candidate_cell` of a cycle has exactly one disposition once the cycle is `CLOSED`; I2 `count(cells) = count(dispositions)` and the cell set equals the grammar enumeration recomputed independently; I3 every `research_spec.source_cell_id` is `PROMOTED`, same cycle; at most one SPEC per cell; I4 `spec_id = sha256(canonical_spec)` recomputed by independent code; I5 exactly one FINALIZED generation for the scan artifact key, whose parents rows equal the slot parent rows; I6 `artifact_key = sha256(canonical_request)` recomputed externally; I7 payload file digest and byte length equal the generation row; I8 header frozen iff a disposition exists; I9 no research attempt of purpose `CONFIRMATION`; I10 attempt/slot history equals projection (deferred triggers pass); I11 idempotency rows reference existing results and their `request_digest = sha256(canonical_request)`; I12 no row references a month ≥ `2026-08` or a symbol outside the territory (cycle header, spec bytes, artifact request); I13 row counts of non-RS-0 relations unchanged.

### 7.3 Synthetic lifecycle and negative cases

Success path (L1–L8) on a deterministic synthetic panel; each writer's P0 barrier case (rolled-back barrier rows, as in R62/R63 harnesses); for every writer: wrong-argument cases with *named* 22023 cases, class-23 persisted-entity violations, no-write assertions via before/after snapshots; header-freeze race (R3b vs R2-absent attempts to update the header → blocked by trigger); promotion of zero cells (all `NOT_PROMOTED`), of all cells; insufficient data cells; an `EVALUATION_FAILED` cell; SPEC creation for a non-promoted cell rejected; second SPEC for a cell rejected; `CONFIRMATION` purpose rejected by R5 allow-list.

### 7.4 Restart / idempotency / reuse / conflict

Crash after F1 before F4 (replay of the same key recovers attempt and fence); crash after payload publish before F2 (orphan file preserved, no automatic collection — DL-037; F7 not run); crash after F2 before F3 (DRAFT stays; same-key retry by the same research attempt continues; a *different* attempt receives `ATTACHED_TO_ACTIVE`); re-run of the identical cycle request → `REUSED_FINALIZED`, no new payload; same key + different bytes → `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST`; different content digest for an existing key → F2/F3 conflict path → F5 `CONFLICT_HOLD`, both candidate and reference preserved; every creation writer replayed with same key (returns existing id) and with changed bytes (refused).

### 7.5 Artifact digest, length, completeness

Reader recomputes SHA-256 and length of the published file and compares with `content_digest`/`byte_length`; PARTIAL/COMPOSED completeness classes are rejected for finalization (CHECK); flipped-byte and truncated-copy negatives (the R34 self-check pattern); publisher concurrency: N writers, one final name → exactly one success, others explicit `EEXIST`-class conflict, winner bytes unchanged (R34 pattern, on a Lab artifact-root workspace, separate authorization).

### 7.6 Territory and access

Negative: a non-territory symbol, a legacy spelling outside `load_quotes`, a month ≥ `2026-08`, a call with a hypothesis id → all denied/refused before any file read, and each denial logged by the loader (access-log directory outside the repository). Positive: `loaded_symbols ⊆ get_observation_territory()` asserted from the loader log of the run. A recomputation of the territory manifest hash equals the pinned value.

### 7.7 Concurrency

Two-session lock-wait observations (`pg_stat_activity` `Lock:transactionid`) for: two research attempts creating the same cell key; R3b vs R4 on one cell; F1/F1 same key; F2 vs F5; F3 vs F5; six simultaneous callers of the artifact path. Same method as the R62/R63 harnesses.

### 7.8 What is offline versus Lab

Offline (no DB; allowed under DL-016/DL-063): canonicalizer + corpus, spec emitter, scan code on synthetic data, publisher against a temporary directory on a local filesystem *except* the target-volume claims, writer source parse-level/static tests in the existing style, conservation checker unit tests. **Parsing or executing SQL** and anything on the persistent cluster needs the existing V3-Lab authorization per task (DL-062/DL-063: staged, non-production, synthetic). Target-volume publisher concurrency needs a Lab task using the R33 root (DL-038/039 scope). Nothing requires the Owner to authorize Production, guarded data or V2.

---

## 8. Risks and unverified assumptions

1. R43 is a very large proposal (≈2000 lines); the F4 chain shows each writer needs an accepted contract plus review; seven new writers plus F2/F3 risk repeating the F1 cycle (implementation → review FAIL → Owner decision → correction) if D3 is skipped.
2. The fixture is a bounded extraction; R43 text and the Lab schema may diverge in places not yet exercised (e.g., deferred completeness checks IB-12). UNKNOWN until enumerated.
3. Loader placeholder paths: real-data runs cannot be claimed until a configuration change is reviewed.
4. Whole-device rollback/loss and power-loss durability are accepted limits (DL-037) / NOT VERIFIED (R34); RS-0 results are research-quality only.
5. LAB-REPORTED evidence for F1/F4/F5/F6 is hand-assembled and not reproducible from the repository (raw captures stay on the host).
6. ACCESS-002 is not an open item (per the R62 review state synchronization); registry compatibility remains UNKNOWN / NOT VERIFIED.
7. The single-writer-per-artifact assumption with deterministic idempotency keys is PROPOSED and untested.

---

## 9. Deadline-aware execution sequence through 2027-01-03 (task §4.6)

No effort estimates are claimed. Items are ordered by dependency; "gate" means do not start the next item as representing complete.

| # | Work | Depends on | Parallel? | Evidence required | Gate |
|---|---|---|---|---|---|
| 0 | Owner decisions D1–D3, D8, D10 (§6) | this proposal reviewed | — | recorded DL entries | G0 |
| 1 | **F1-C1** (already issued, R63-C1) + independent review | DL-070 | with 2, 3 | offline + F1 Lab measurements | G1: F1 ACCEPTED |
| 2 | **First implementation task after approval: trusted canonicalizer + parent-array builder + conformance corpus + spec emitter** (pure offline Python, DL-070 parent JSON form, D2 encoding) | D2 | yes | corpus tests; mutation checks; no DB | — |
| 3 | Contract packages P-A, P-B drafted and Owner-accepted | D3 | yes | traceability tables | G2 |
| 4 | Writers R1/R5/R5b/R8, then R3/R3b/R4 (offline source+tests, then Lab verification per writer) | G2 | R-writers independent of F2/F3 | per-writer Lab harness as R62/R63 | — |
| 5 | F2, F3 (and F2/F3 → F5 inline conflict) | G1, G2 | with 4 | Lab harness incl. conflict path | G3: artifact path closed |
| 6 | Payload publisher/reader adapter with R34-style tests (temp dir offline; Lab root separately) | D11 | yes | digest/length/concurrency | — |
| 7 | Orchestrator + synthetic RS-0 run + conservation checker (A-2, §7.2) | 2, 4, 5, 6 | no | full §7 matrix on the Lab | G4: synthetic RS-0 |
| 8 | Loader data-root configuration change + real unguarded-month scan with Owner grammar (D7) | G4, D1(b), D7 | no | territory/guard negatives; access log | G5 |

**What must not be represented as complete by 2027-01-03:** statistical confirmation (S4–S6), any validity claim, a deployed/approved schema, restore/checkpoint recovery, the registry/broker access path, guarded-data reads, any Strategy/Factory/Shadow/Production linkage. A *synthetic* RS-0 run (G4) is the earliest candidate for a "working research-only cycle"; whether it is reachable by the date depends on Owner decision timing and on how many review cycles items 1, 3, 4, 5 need — **UNKNOWN**, not estimated here.

---

## 10. First implementation task after Owner acceptance

**Task proposal (not issued):** `V3-RESEARCH-ARCH-001-RS0-01 — trusted canonicalizer and spec emitter (offline)`. Scope: one new Python module under the repository's research area plus tests; builds the canonical request object per D2, derives `canonical_request` bytes, `artifact_key`, the DL-070 `p_parents` array and `spec_id` from one object; conformance corpus with byte-exact vectors, negative cases (floats rejected, duplicate keys, non-canonical spelling), mutation checks; no database, no Lab, no data read. Acceptance: tests + mutation catch; blob list recorded; privacy grep; independent review.

---

## 11. Changed paths and non-actions

This document adds one file. Not changed: F4/F5/F6 sources or tests, fixtures, helpers, harnesses, existing reviews/handoffs/evidence, `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, `DECISION_LOG.md`. No source code, SQL, test, database, Lab, runtime, V2, guarded/raw data or Production activity occurred.
