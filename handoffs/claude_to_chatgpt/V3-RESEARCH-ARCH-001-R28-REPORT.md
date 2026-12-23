# V3-RESEARCH-ARCH-001-R28 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R28
**Execution status:** COMPLETE
**Date:** 2026-12-23
**Execution base:** `c507fd181f5f0c47ab68faaab3f552b758368de5` (HEAD of `task/V3-RESEARCH-ARCH-001-R28-journal-workload-mapping` when work started). A report cannot contain the SHA of the commit that contains it; the containing commit is stated in the Owner message.

## Interpretation notes

- Read-only repository inspection. No Lab, runtime, database, filesystem outside the clone, market data, credentials, web retrieval, code, test, simulation or benchmark was used.
- Source status labels used below: **FACT** = stated in an OWNER-ACCEPTED decision or accepted contract; **PROPOSED** = stated in a PROPOSED document (R22-R1, Draft 09, R16 recommendations); **NOT SPECIFIED** = no repository source states it. Line numbers refer to the files at the execution base.
- R22-R1 (not the preserved R22) is used as the current journal protocol. It is PROPOSED, not a physical or DDL approval. Draft 09 is a PROPOSAL and is not treated as implemented behavior.
- "Commit" in R27 means one head-advancing journal commit in the synthetic Candidate C harness. Candidate C is NOT SELECTED.
- Nothing in NEXT_ACTIONS item 63 (orphan retention, retry fairness, head-anchor failure domain) is decided here. No numeric value is chosen for any unknown.

## 1. Mandatory and optional journal events for one checkpoint

Source: `reviews/V3-RESEARCH-ARCH-001-R22-R1-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md` §6 (lines 77–86), PROPOSED; governing authority model DL-035 (OWNER-ACCEPTED, logical model only).

| # | Event | When appended (R22-R1) | Class |
|---|---|---|---|
| 1 | `CHECKPOINT_PREPARING` | After §4 has durably bound the recovery anchor and the complete manifest (§4 step 6) | Mandatory |
| 2 | `DATABASE_BACKUP_VERIFIED` | After the database backup is complete and verified against the exact bound anchor | Mandatory |
| 3 | `ARTIFACT_BACKUP_VERIFIED` | After the artifact backup is complete and every manifest generation is verified (identity, digest, byte length) | Mandatory |
| 4 | `CHECKPOINT_RECOVERABLE` | Only after events 2 and 3 exist for the same checkpoint ID, journal recovery epoch, fencing epoch, anchor and manifest, and cross-store reconciliation passes | Mandatory; the sole positive selector event |

Events 2 and 3 may occur in either order (§6). The successful baseline is therefore **exactly four committed journal events per successful checkpoint**, as the task directs.

Optional / not part of the successful baseline:
- `CHECKPOINT_ABORTED`, `CHECKPOINT_QUARANTINED` are given only as examples of failure/abandonment events; "the final event vocabulary and retry policy remain open" (§6, line 86). How many events a failed checkpoint appends, and whether a retry reuses a checkpoint ID, is NOT SPECIFIED.
- Same-operation retries add zero events: the same operation identity and identical payload return the already-committed event (§7).
- Not named as journal events by any source: barrier request/release (§4 steps 1 and 7 are protocol steps), writer fencing-token allocation, journal recovery-epoch establishment (§7, mechanism "open"), restore-time reads (§10). Whether any of these is recorded as a journal event is NOT SPECIFIED. The four-event baseline therefore excludes them, and any such events would be extra (term `E_x` in section 6).

Source-level difference (not resolved here): `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md` §18.2 (lines 313–325) describes only a `PREPARING` record and a final `RECOVERABLE` transition, with the two backup completion states recorded before the final step. Only R22-R1 §6 enumerates the two separate verification events. Both are consistent with the four-event reading; R20 does not state that the intermediate states are separate events.

## 2. Role of the journal versus the manifest and the artifact store

Sources: R22-R1 §2, §3, §4, §5; R20 §15; R18 §9.

| Object | What it holds | Where defined | Notes |
|---|---|---|---|
| Checkpoint journal | Compact control/audit events and checkpoint bindings: checkpoint ID, journal and fencing epochs, event sequence and link to the previous event, PostgreSQL cluster/backup-set/anchor identity, manifest identity/digest/completeness declaration, artifact backup identity, verification identities, consistency-cut identity (R22-R1 §5, lines 62–69) | R22-R1 §2 ("not research artifact payloads"), §3 | Records identities and the verified relationship of the two backup sides; replaces neither |
| Artifact manifest | One entry per immutable artifact generation referenced by the finalized metadata at the cut: locator generation, artifact identity, content digest, byte length (R22-R1 §4 step 4; R20 §15) | Immutable, with its own identity/digest (R22-R1 §4 step 5) | Manifest storage location, format and size are NOT SPECIFIED (R20 §15 line 270) |
| Artifact store / backup | Derived file payloads (R18 §9) | Separately managed | Layout, format, replication, retention, backup not selected (R18 §9, §10) |
| PostgreSQL recovery object | Research State Store metadata and the exact PITR anchor (R22-R1 §3) | DL-032, DL-033 | Engine fixed by DL-033; physical backup tooling open |

Reading: the journal carries the manifest's identity and digest, not its entries (R22-R1 §5 lists identity/digest/completeness). On that reading the journal event size does not scale with the number of manifest entries; the manifest and the artifact verification work do. The exact event serialization is open (R22-R1 §5, line 71), so no event byte size is stated by any source.

## 3. Lifecycle records versus artifact generations versus journal events

Three different kinds of object, with different sources and different lifecycles:

| Kind | Examples | Source | Written by |
|---|---|---|---|
| Lifecycle records (Research State Store) | CYCLE, CELL, SPEC, ATTEMPT, OUTCOME | R16 §3 (logical, not a schema); Draft 09 §5.4 (PROPOSAL); DL-032 | Research workflow stages S0–S6 (Draft 09 §3) |
| Artifact identities and generations | `artifact_key`, `artifact_id`, generations `DRAFT → FINALIZED → SUPERSEDED/INVALIDATED/QUARANTINED`; artifact-production ATTEMPT states `CREATED → RUNNING → SUCCEEDED/FAILED/ABORTED` | R18 §2, §13.2 (OWNER-ACCEPTED, DL-034) | Artifact producers under fencing |
| Journal events | The four events above plus optional failure events | R22-R1 §6 | Checkpoint protocol only |

Cardinalities in the sources (none is a 1:1 equivalence):
- CYCLE: one per research cycle (R16 §3.1). CELL: one per enumerated candidate cell, including non-promoted ones (§3.2). SPEC: one per promoted variant, content-addressed (§3.3). ATTEMPT: one per execution against a frozen SPEC; "retries are new attempts" (§3.4; Draft 09 §4.5 I-3 allows a retry only for an infrastructure failure that emitted no statistic, line 348). OUTCOME: one per finalized result (§3.5). These counts are all NOT SPECIFIED numerically.
- Which lifecycle records are themselves artifact generations, which reference artifact generations, and how many generations one record produces is NOT SPECIFIED. The only stated links are references: ATTEMPT carries "output artifact references and hashes" (R16 §3.4), OUTCOME carries "immutable output/evidence references and hashes" (§3.5), and the CYCLE discovery-input manifest is "part of the cycle lineage" with its storage location OWNER-RESERVED (Draft 09 §5.2, line 508).
- One logical product can span several generations: composable segments are separate artifacts (R18 §6); an adopted orphan payload creates a new generation record under the adopting attempt (R20 §2.2); several idempotency keys may resolve to one attempt/generation (R20 §4).
- Lifecycle records and generation transitions create **no** journal events. They affect the journal only indirectly: the manifest entry count at a cut equals the finalized references at that cut (R22-R1 §4 step 4), and finalizations after barrier release belong to a later checkpoint (§4, line 52).

Discrepancies noticed (reported, not resolved):
- "ATTEMPT" appears with two scopes and two status vocabularies. R16 §3.4 / Draft 09 §5.4: one execution against a frozen SPEC, status `STARTED/FINISHED/FAILED`. R18 §13.2: artifact-production attempt, states `CREATED/RUNNING/SUCCEEDED/FAILED/ABORTED`. No source states whether these are the same record. This matters for counting, so no attempt count is converted to generations here.
- R16 §6–§8 still lists SQLite as the leading candidate; DL-033 (OWNER-ACCEPTED) selected PostgreSQL. R16 is not edited.
- Whether `SUPERSEDED`/`INVALIDATED`/`QUARANTINED` generations remain in the manifest ("referenced by finalized metadata", R22-R1 §3, §4) is NOT SPECIFIED.

## 4. Repository statements on frequency, cadence, concurrency, failure, counts, sizes and retention

| Topic | Statement found | Source | Status |
|---|---|---|---|
| Checkpoint frequency / schedule | "Journal growth depends on checkpoint frequency, event volume and retention"; backup schedule, RPO/RTO and operational policy are open | R22-R1 §12 (line 166), §14 (line 202); R20 §15 (line 270) | NOT SPECIFIED |
| Scheduler / trigger | Scheduler and unattended operation OWNER-RESERVED; one command per cycle versus a scheduler is an open alternative | Draft 09 §1A.6 (line 185), §9 (line 621) | NOT SPECIFIED |
| Cycle cadence | Only an inference: the number of valid confirmatory cycles is bounded by externally supplied fresh data, not by compute; K_max, stopping and windows are OWNER-RESERVED | Draft 09 §4.5 (line 356), §10 item 2 (line 628) | NOT SPECIFIED (no rate) |
| Number of cycles / cells / specs / attempts | A bounded countable grammar makes cells and specs "finite and recordable"; "N specs per cycle" with N undefined | Draft 09 §1A.3 (line 150), §6.2 (line 562) | NOT SPECIFIED |
| Concurrent checkpoint writers | The store needs a single-writer or serialized transaction boundary; journal appends are serialized or compare-and-append; a stale writer must be fenced; single-host research engine. No number of writers or contenders is stated | R16 §4 item 6 (line 124); R22-R1 §7 (lines 88–101); R20 §12 (lines 218–229) | Rule FACT/PROPOSED; count NOT SPECIFIED |
| Retry / failure rate | Retry and failure policy open; retries are new attempts; no rate | R22-R1 §6 (line 86); R16 §3.4; Draft 09 I-3 | NOT SPECIFIED |
| Artifact counts | None | R18, R20, Draft 09 | NOT SPECIFIED |
| Manifest size / entries per checkpoint | Entry fields named; no count or size; manifest storage open | R22-R1 §4 step 4; R20 §15 | NOT SPECIFIED |
| Artifact sizes | None; file format and compression not selected; hashing cost "not measured" | R18 §10 (lines 139–147); Draft 09 §5.2 (line 508) | NOT SPECIFIED |
| Journal event bytes | Canonical serialization and digest algorithm open | R22-R1 §5 (line 71) | NOT SPECIFIED |
| Retention | Open for artifacts, journal, orphans; compaction/archive open | R22-R1 §11, §14; R18 §10; R20 §9 | NOT SPECIFIED |
| Storage capacity / performance thresholds | "No storage-capacity forecast is claimed"; numerical thresholds, scheduling and performance policy not decided | R22-R1 §12 (line 166); R18 §10 (line 147) | NOT SPECIFIED |

Numbers that do appear in Draft 09 (for example 200 shifts in the p-value calibration, §4.9) concern the statistical procedure of an existing protocol; "the number of shifts" is itself OWNER-RESERVED (line 472). They are not checkpoint, journal, artifact-count or size statements and are not used here.

## 5. R27 generic commits expressed as checkpoint-event equivalents (conditional arithmetic)

R27 reports 200, 500 and 1,000 synthetic head-advancing commits (`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R27-REPORT.md`). R27's 1,000 commits are **not** 1,000 checkpoints.

The conversion is valid only under all of these assumptions, none of which is a V3 measurement:
- A1: each R27 commit corresponds to exactly one committed journal event.
- A2: every checkpoint in the equivalent workload is successful and appends exactly the four mandatory events of section 1.
- A3: no optional failure/abandonment events, no epoch/recovery events (`E_x = 0`), and no retried checkpoint contributes events.

Under A1–A3, `C_ok = commits / 4`:

| R27 commits | Conditional successful-checkpoint equivalent |
|---:|---:|
| 200 | 50 |
| 500 | 125 |
| 1,000 | 250 |

No calendar period, rate or capacity statement is attached. Any failed or abandoned checkpoint, any extra event type, or a different event-per-commit relation changes the equivalents; in particular, with failures present, a given number of commits corresponds to **fewer** than `commits / 4` successful checkpoints.

## 6. Synthetic workload versus the V3 design

R27 harness parameters (R27 report, line 51 and line 59; line 86 for limits):
- Per commit, 5 stale losing candidates were published and 1 winner committed (ratio 5:1, "as in R26"); about 380 bytes per candidate file; each candidate occupied one 4 KiB block; one host, one `flock`, warm cache, one run, up to 1,000 commits and 6,000 candidates. The R27 independent review accepts these as descriptive and not a capacity estimate.

Assessment against the design:
- The 5:1 ratio is a test parameter inherited from R26. No V3 source states how many contenders or stale writers exist per event. The sources require serialization/fencing (R22-R1 §7) and a single-host topology (R20 §12) but give no concurrency count. A stale candidate in R27 is a rejected competing append in a Candidate C prototype that is NOT SELECTED; it is not a lifecycle record, an artifact generation or a manifest entry.
- The ~380-byte payload is not derived from the R22-R1 §5 binding list; no canonical serialization, digest encoding or format is selected, so no V3 event size exists to compare with it.
- The 4,096 bytes per candidate is an observation of one filesystem's block allocation for the harness file layout, not a property of V3 events. The journal format and filesystem are unselected.
- R27 does not model manifests or artifact generations at all; it measures only journal-side files. Artifact backup/verification cost (which scales with manifest entries and artifact bytes, R22-R1 §6 event 3) is outside R27.

Therefore R27's byte counts, timings and orphan counts are harness measurements, not V3 operating rates or artifact sizes.

## 7. Variables and formulas (no values chosen)

Over an interval of interest `T` (not defined by any source):
- `C_ok`: checkpoints reaching `CHECKPOINT_RECOVERABLE`.
- `C_f`: checkpoints that fail or are abandoned; `e_j`: committed events appended by failed checkpoint `j`.
- `E_x`: other committed events, if any are defined (epoch/recovery/barrier); NOT SPECIFIED.
- `E = 4·C_ok + Σ_j e_j + E_x` (committed journal events). Under A1, head advances = `E`.
- `ρ_i`: orphan candidates produced per committed event `i`; `O = Σ_i ρ_i` (R27 set `ρ = 5` by construction).
- `b_ev`, `b_orph`: event and orphan bytes; `a(b)`: allocated bytes for a `b`-byte file in the chosen format and filesystem. `S_journal = Σ a(b_ev) + Σ a(b_orph)`. R27 observed `a ≈ 4,096` for ≈380-byte files on one filesystem; this is not generalized.
- `M_c`: manifest entries of checkpoint `c` = generations referenced by finalized metadata at cut `c` (R22-R1 §4 step 4); `L_k`: byte length of entry `k`. Manifest bytes ≈ `Σ_k entry_bytes(k)`; artifact bytes to verify at checkpoint `c` = `Σ_k L_k`. These live in the manifest and artifact store, not in journal events.
- `λ_c`: checkpoint rate (NOT SPECIFIED); `retention`: NOT SPECIFIED.
- Journal verification work depends on `E` and `O` (R27: full verification includes orphan inventory; chain-only depends on `E`); artifact verification work depends on `M_c` and `Σ L_k`. They are separate cost terms.

## 8. Conclusion

The current repository evidence does **not** support any real capacity or performance forecast for the checkpoint journal. The only sourced count is structural: four mandatory events per successful checkpoint (R22-R1 §6, PROPOSED). Every rate, count and size needed to turn that into volume, bytes or latency is NOT SPECIFIED, and the sources say so explicitly (R22-R1 §12). R27 is valid as a synthetic harness measurement only.

Minimum real inputs required before a later forecast (inputs, not proposals for infrastructure; how each would be obtained is not addressed here):
1. Checkpoint trigger/cadence policy (scheduler is OWNER-RESERVED) to obtain `λ_c`.
2. Failure/abandon frequency and events appended per failed checkpoint, which depends on the open retry policy (`C_f`, `e_j`).
3. Whether any non-checkpoint journal events exist (`E_x`).
4. The number of potentially concurrent or superseded writers per event, to replace the harness `ρ`.
5. Manifest entries per checkpoint `M_c`, which requires generation counts per lifecycle record (including the ATTEMPT scope question in section 3) and the rule for which generation states stay in the manifest.
6. Artifact byte lengths and the canonical journal event serialization size.
7. The selected journal format and filesystem allocation behavior (`a(b)`), and the retention policy.

## Changes made

One new Channel B file (this report). No other file was created or modified. `CURRENT_STATE.md` and `NEXT_ACTIONS.md` were not updated, as the task directs.

## Changed file paths

- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R28-REPORT.md` (added)

## Commit SHA

Execution base: `c507fd181f5f0c47ab68faaab3f552b758368de5`. The report commit follows the base and contains this file; its SHA is given in the Owner message, not here.

## Tests and their actual results

None run; none permitted by the task. Verification performed (read-only, in the clone): source reading and line-number checks listed above; branch-versus-base comparison and privacy scan are recorded in the Owner message after the commit.

## Evidence

Sources read: R22-R1; R20 §§2, 4, 12, 15, 18, 19; R18 §§2, 6, 9, 10, 13.2; R16 §§3, 4, 6–8; R15 (searched for workload statements, none found); Draft 09 §§0, 1A, 3, 4.5, 5, 6.2, 9, 10; DL-032..036; R27 report and independent review; NEXT_ACTIONS items 63 and 66.

## Discovered defects

- ATTEMPT scope and status vocabulary differ between R16/Draft 09 and R18 (section 3). Not resolved.
- R16 text still names SQLite as the leading candidate after DL-033 selected PostgreSQL. Not edited.
- R20 §18.2 and R22-R1 §6 describe the checkpoint lifecycle at different granularity (section 1). Not edited.

## Outstanding risks

- Reading R27 as a capacity or performance estimate would be unsupported (sections 6 and 8).
- The four-event baseline is a PROPOSED protocol property; if the final event vocabulary adds events, the conversion in section 5 changes.
- Owner-reserved matters in NEXT_ACTIONS item 63 remain open and untouched.

## Recommended next step

Independent ChatGPT review. If a forecast is later wanted, the Owner decisions or evidence behind inputs 1–7 in section 8 must exist first; no design change is proposed here.
