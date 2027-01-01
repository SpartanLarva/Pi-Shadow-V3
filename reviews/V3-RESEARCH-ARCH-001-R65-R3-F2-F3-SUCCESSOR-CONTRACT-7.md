# V3-RESEARCH-ARCH-001-R65-R3 — Initial-profile F2 `register_generation` and F3 `finalize_generation`: successor contract, revision 7 (F2-R-11d corrected; implementation reference for R67)

**Revision note (R67, CONTRACT-7).** This file is an append-only successor to CONTRACT-6 (`reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-6.md`), which is left unchanged. It is a full copy of CONTRACT-6 with **one** change: case **F2-R-11d** of §15.1 is corrected. Every signature, result code, `rss.op_result` mapping, check order, lock order and every other case is unchanged. Section numbers are preserved.

| # | Section | Change | Basis |
|---|---|---|---|
| 1 | §15.1 case F2-R-11d | The case described "an exact repeat of an already registered request after the kind-contract pair changed". That cannot arise: the referenced `artifact_kind_contract` row is immutable (DL-079 (i)), so the pair stored in it never changes. The case is reframed as: an exact repeat of an already registered request is decided by the replay rule at F2-6, **before** the format-contract pair comparison of F2-11, and therefore never reaches that comparison (§7.3). A differing request for the same attempt gives `REJECTED_GENERATION_ALREADY_REGISTERED` at F2-6, also before F2-11. No mutable kind-contract row is introduced and the existing F2-6 semantics, result code, signature and check order are unchanged. | task V3-RESEARCH-ARCH-001-R67 scope item 2; CONTRACT-6 §11 flag; DL-079 (i), DL-080 |

**Status of CONTRACT-7.** PROPOSED successor contract text, as CONTRACT-6 was. It is used as the implementation specification of task R67 only where it is consistent with the accepted decisions (DL-084, DL-085 and the decisions listed in the task) and with actual source evidence. It has not been independently reviewed and is not an Owner acceptance of the F2/F3 contract. The dependency named in CONTRACT-6's change record (the S-2 (i) columns and the controlled kind-contract writer) is addressed by the R67 implementation and recorded in the R67 report, not by this text.

---


**Revision note (R66-S1-S6, CONTRACT-6).** This file is an append-only successor to CONTRACT-5 (`reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-5.md`), which is left unchanged. It is a full copy of CONTRACT-5 with **only** the Owner-accepted S-3 amendment (DL-080) applied to F2-11 and §§7/7.2 and to the statements that depend on them (§0, §2.1, §15 case F2-R-11, §16). Section numbers are preserved; a new §7.3 carries the amendment. All earlier change records are kept as history.

**Document status of CONTRACT-6:** PROPOSED successor contract text. It has not been independently reviewed and it is **not an accepted implementation baseline and not implementation authority**. It authorizes no SQL/DDL, SQL parsing or execution, database, Lab, runtime, real-data, role/grant, host, registry, adapter, rollout or Production activity. The Owner acceptance of S-3 (DL-080) accepts the specification/documentation change only. CONTRACT-5 remains the last reviewed text (R65-R3-C1 independent review: PASS WITH LIMITATIONS, no recorded Owner acceptance as an implementation baseline).

**Authority added by CONTRACT-6:** DL-078 (S-1), DL-079 (S-2 i–iii), DL-080 (S-3), DL-081 (S-4), DL-082 (S-5), DL-083 (S-6). Only DL-080 changes contract text here; the others are recorded for dependency and are not normative F2/F3 clauses.

## R66-S1-S6 change record (CONTRACT-6)

| # | Section | Change | Basis |
|---|---|---|---|
| 1 | §4 (F2-11), §7 table, new §7.3 | **S-3 (Variant A) applied.** After F2-6 exact replay (and after F2-0…F2-10), F2 compares the supplied `p_format_contract_id` and `p_format_contract_version` with the pair stored in the `artifact_kind_contract` row referenced by the slot (`artifact_kind_id`, `kind_contract_version`). A mismatch returns the existing `REJECTED_FORMAT_CONTRACT`, result_code only, no write. | DL-080 (Owner acceptance of S-3 Variant A) |
| 2 | §2.1 | The `REJECTED_FORMAT_CONTRACT` row now names the evaluable condition. The code, the result-code set and the `rss.op_result` field mapping are unchanged. | DL-080 |
| 3 | §0, §7.2 (lead note), §15 (F2-R-11), §16 | Statements that the format row has no evaluable condition are updated. The adapter-side validation of DL-073 (2) and O-2 closure stay **BLOCKED**; the O-2 evidence text of §7.2 is carried unchanged as historical evidence. | DL-078, DL-080, DL-083 |
| — | everything else | **Unchanged:** both signatures (F2 keeps `p_format_contract_id` and `p_format_contract_version`), all result codes, the `rss.op_result` mapping, replay behavior (F2-6, §10), lock and check order, F5 conflict-hold integration, F1, F3, F4, F6, and every safety constraint. | task scope |

**Dependency, stated exactly.** The pair exists in the slot-referenced row only when the immutable `artifact_kind_contract` row carries `format_contract_id`, `format_contract_version` and `definition_digest` (S-2 (i), DL-079). Those columns, and the reviewed writer path for kind-contract rows, are **not created** by this document. No source, DDL or test for them exists or is authorized here. Until they exist the comparison is a specified but non-implementable clause.

---


**Revision note (R65-R3-C1).** This is an append-only successor to CONTRACT-4. It records the Owner's O-8 decision: F2 exact replay returns the current persisted truth, not the first response. The replay is read-only and does not add persistence. This file is an append-only successor to `reviews/V3-RESEARCH-ARCH-001-R65-R1-F2-F3-SUCCESSOR-CONTRACT-2.md` (blob `96efb2118a2abeaff5e1ef9dec5d24badc30c154`, task-branch commit `bb9c4dc533666becab1b48094e24c2474b41d49a`), which in turn succeeds `reviews/V3-RESEARCH-ARCH-001-R65-F2-F3-SUCCESSOR-CONTRACT.md` (blob `daac59d49493b1210ddf1f744f31e59c2dde41f1`, commit `7b2a75dfa7d8d5dca47dc4b2439f3183a2be396a`). Both earlier files are left unchanged. This is a full copy of the R65-R1 text with the R65-R2 and R65-R3 corrections recorded below; both earlier change records are kept as history. Section numbers are preserved. Wherever this text says "original R65", it means the unchanged earlier file.

**Document status:** PROPOSED successor contract text incorporating Owner-accepted decisions DL-072–DL-076. It is not independently reviewed and is not implementation authorization. It is append-only: it supersedes no earlier file and edits no prior decision. Normative clauses below are either traced to DL-072 or an earlier accepted decision (marked **[T: …]**), derived from current source evidence (marked **[S: …]**), or explicitly marked **NOT DECIDED** with the exact Owner choice required.
**Task:** V3-RESEARCH-ARCH-001-R65-R3 (Owner decisions and append-only contract correction; documentation only; no SQL parsed or executed, no database or Lab used, no test run).
**Execution-start HEAD of the original R65:** `efcf016852ab2dd95507cbc45d3a389aeb5a9c5f`. **R65-R1 execution-start HEAD (remote task-branch tip):** `4bc17cd6c624141d0b48aa94b601d52f831cf676` (the task text names base `1aa79cf7602cd0718e37fdb68481caf758951033`, which is its parent; the task file was added on top).
**R65-R2 execution-start HEAD (remote task-branch tip):** `5a652c4f298319f71e54c538c8ef173973db53b2` (parent `be3d60537e38432edc05a97c5f21458efdb71bc2`, the head named in the task text; the task file was added on top).
**Authority used:** DL-075 (R65-R3 Owner decisions), DL-074 (O-1 reference-set clarification), DL-073 (Owner decisions O-1 and O-2), DL-059 (restore-barrier drain protocol, unchanged), DL-063 (P0 at entry, unchanged), DL-072 (accepts R64, blob `e7d1b6de67a46313be880a9ad3a74eb1fe8d5985`), DL-034 (R18), DL-036 (R20 §§2–6, 11–18), DL-044, DL-063–DL-070, DL-071.
**Reference-only (never a silent source):** `reviews/V3-RESEARCH-ARCH-001-R43-POSTGRES-DDL-INITIAL-PROFILE-DRAFT.md` §7.6/§7.7 (blob `22ddf434e5bf1cd415fd9f0e373eaac1154ad7c4`). Where this document uses R43 text, it says so and marks the clause accordingly.

Status vocabulary is used literally: OWNER-ACCEPTED, PROPOSED, NOT DECIDED, VERIFIED (source read), NOT VERIFIED, UNKNOWN, OPEN.

---

## R65-R3 change record

| # | Section | Change | Basis |
|---|---|---|---|
| 1 | §2, §3.2, §16 | **O-3 accepted.** The payload-owner unique index remains the enforcement point: its native 23505 is propagated; F2 performs no pre-check and catches no such violation. | Owner decision 2026-12-31 |
| 2 | §2, §16 | **F2/F3 `rss.op_result` mapping accepted.** Ordinary refusals populate only `result_code`; all other fields NULL. Success/conflict rows return only the IDs/tokens shown in the tables. `detail_code` is always NULL. | Owner decision 2026-12-31; DL-070 pattern |
| 3 | §5, §9, §16 | **O-4a–d accepted.** A recovery link is mandatory when an unrecovered restore-origin quarantine exists; the caller names the target explicitly; only one successor may link to a target; only restore-origin quarantines are eligible. | Owner decision 2026-12-31 |
| 4 | §3.3, §7, §16 | **O-5 accepted.** Scope interval null/empty/unbounded rules are normative per completeness class; invalid invocation combinations raise named 22023. | Owner decision 2026-12-31; DL-066 |
| 5 | §7, §16 | **O-6 accepted.** For COMPOSED, seam policy version must equal the slot kind's `incremental_contract_version`. The draft maps a mismatch to the existing `REJECTED_COMPLETENESS` result as a derived classification, not a separate Owner decision. | Owner decision (equality); contract interpretation (result mapping) |
| 6 | §5, §16 | **O-7 accepted.** NULL/unknown generation id returns `REJECTED_NO_SUCH_ATTEMPT` as an ordinary refusal. | Owner decision 2026-12-31 |
| 7 | §10, §16 | **O-8 decided.** Exact F2 replay returns the current persisted truth, not the historical first response; replay is no-write and does not require storing the first response. | Owner decision 2026-12-31; DL-076 |
| 8 | §0, §2, §10, §15, §16 | **O-8 applied throughout.** Exact replay derives the response from the current generation/incident state; F2-RP-01/02/03/06/07 now have explicit expected outcomes. No original-response persistence is introduced. | Owner decision 2026-12-31; DL-076 |

---

## R65-R2 change record (history, carried unchanged)

| # | Section | Change | Basis |
|---|---|---|---|
| 1 | §4 (F2-13), §11.1, §11.2, §15 (F2-D-02c, new F2-D-02f), §16 | **O-1 reference set made explicit.** The conflict predicate is defined **once** (§11.2): a conflict exists iff at least one *other* persisted generation of the same `artifact_key`, in any state, has a `content_digest` different from the candidate's. *R* is the smallest `artifact_generation_id` **among only those differing-digest generations**; same-digest generations are excluded from the minimum even when their ids are smaller. The "flagged reading" note of R65-R1 is removed because DL-074 decided it. Worked example added: g1 = A, g2 = B, candidate A → hold, *R* = g2. | DL-074, DL-073 |
| 2 | §11.1 | The F5 call no longer sits under a second digest `if`; the redundant `content_digest(candidate) <> content_digest(R)` test and the unreachable "if the digests are equal → continue" branch are **removed**. The only equal-digest outcome is F2-14 (no *R* exists), stated in §11.2. | R65-R1-IR (minor consistency item); DL-074 |
| 3 | §13.2, §15 (F2-D-03, F2-D-03a, F2-D-03b), §0 | **R65-R1-IR-01 corrected.** The nested-F5 barrier refusal is **not** a supported concurrent schedule. Under DL-059 admission stops and every started writer transaction finishes before the barrier opens, and DL-063 applies P0 at entry to F1–F8, so a restore-barrier commit cannot become visible while an F2 call that passed P0 is still in flight. The F2/F5 atomic rollback boundary and the exact public `REJECTED_RESTORE_BARRIER` result are **kept** as a defensive fail-safe against a violated or bypassed drain precondition. F2-D-03 is reclassified as a **fault-injection test** of that fail-safe, not a two-session restore schedule. | R65-R1 independent review R65-R1-IR-01; DL-059; DL-063 |
| 4 | §12.5 | **Additional textual correction.** The parenthetical that said the F5 barrier refusal is "only possible if the barrier opened between P0 and the F5 call" was reworded to "only possible in a faulted or drain-violating barrier state, see §13.2; not a supported schedule under DL-059", to remove the same unsupported barrier-interleaving narrative. Wording only; F3 behavior is unchanged (F3 still writes nothing before its F5 call and still returns F5's result unchanged). Added for DL-059/DL-063 consistency; listed here by R65-R2-C1. | R65-R2-IR-01; DL-059; DL-063 |
| — | everything else | Unchanged: both signatures, the result-code sets, the SQLSTATE rows, O-2 **BLOCKED** (§7.2), O-3…O-8 and the `rss.op_result` field mapping **Owner-pending**, the F3 behavior and decision tree (§12; only the §12.5 wording of row 4 differs), F4/F6 interaction. | task scope items 6–7 |

This revision records the accepted Owner decisions above, but remains a proposed contract successor pending independent review. O-2 format validation remains BLOCKED. It authorizes no implementation or SQL/DDL. No earlier decision, DL-059 or DL-063 text is changed.

---

## R65-R1 change record (history, carried unchanged)

| # | Section | Change | Basis |
|---|---|---|---|
| 1 | §3.2, §4 (F2-13…F2-15), §13.2, case F2-D-03 | **Blocking finding R65-IR-01 corrected.** The nested-F5 barrier result is no longer mapped to SQLSTATE 23000. F2 now selects the conflict reference before any write and, on the conflict path only, wraps the candidate inserts and the F5 call in one rollback boundary; a nested `REJECTED_RESTORE_BARRIER` rolls back every F2 write of that boundary and F2 returns `REJECTED_RESTORE_BARRIER` as an ordinary public result. | independent review R65-IR-01; DL-063–DL-066 |
| 2 | §11.2, §15 (F2-D-02), §16 | **O-1 decided: Option B.** Comparison against every other persisted generation of the key, any state; smallest-id reference. | DL-073 |
| 3 | §7, §7.1, §15 (F2-R-11), §16 | **O-2 decided: Option C under a strict evidence condition.** The condition is **not satisfied by repository evidence**; format validation stays BLOCKED (§7.2). | DL-073 |
| 4 | §0, §16 | Status wording. O-3…O-8 and the `rss.op_result` field mapping stay **Owner-pending**; earlier "proposed default" wording is a drafting default only, not an adopted recommendation. | task §3 item 3 |
| — | everything else | Unchanged, including both signatures, the result-code sets, the SQLSTATE cases other than the corrected row, F3 and F4/F6 interaction text. | task §3 |

Nothing in this revision is accepted or implementation-ready: it has not been independently reviewed, O-2 format validation is blocked, and O-3…O-8 and the field mapping are undecided.

---

## 0. Summary of closure

| Item | Result |
|---|---|
| F2/F3 public signatures | Preserved exactly from R64 §3 / DL-072. No conflict with source or decisions found (§1). |
| Result-code taxonomy and `rss.op_result` mapping | Complete (§2). F2/F3 field mapping is **OWNER-ACCEPTED** under DL-075, following DL-070. |
| SQLSTATE matrix (DL-063–066) | Complete (§3). |
| Check order, lock order, re-reads | Complete (§§4–5). |
| Parent ordinal mapping | Complete and derived from the actual slot-parent/parent tables (§6). |
| Kind-contract metadata validation | O-5 scope and O-6 COMPOSED seam-version equality are **DECIDED** (§7); the F2 format-pair comparison against the slot-referenced kind-contract row is **specified (PROPOSED, S-3 / DL-080, §7.3)** and depends on the S-2 (i) columns that do not exist yet; adapter-side format validation and O-2 closure remain **BLOCKED** (§7.2, DL-078, DL-083). |
| R20 publication boundary | Complete (§8). |
| R20 recovery lineage | O-4a–d are **DECIDED**: mandatory link when an unrecovered restore-origin quarantine exists; caller-selected explicit target; one successor; restore-origin only (§9). |
| F2 exact-replay rule | Request equality is derived from current persisted state (§10.2); exact replay returns the **current persisted truth** (§10.3), no-write. O-8 is **OWNER-ACCEPTED** under DL-076. |
| F2 different-digest path | F5 call, arguments, transaction behavior and results specified (§11). The reference set is decided by **O-1 = Option B** (DL-073) with the reference-selection clarification of DL-074 (§11.2); the atomic boundary around the F2 write and the nested F5 call is a defensive fail-safe, §13.2. |
| F3 branches | Complete (§12). Reachability finding: the `F exists` branches are unreachable through accepted writers F1/F2/F3/F4 in the initial profile; they are specified as defensive branches (DL-072) and need fixture-injected state to test. |
| F1/F4/F5/F6 interaction | Specified without changing any of their contracts (§13). The F5-after-F2-writes finding is corrected: atomic rollback with an ordinary public result, no SQLSTATE (§13.2); the barrier refusal at that point is a fault-injected state, not a supported schedule under DL-059. |
| Traceability matrix | §14. |
| Case matrix | §15. |
| Owner items | §16: O-1/O-2 decided (O-2 evidence-blocked); O-3–O-7 and field mapping decided by DL-075; O-8 decided by DL-076; S-3 pair comparison accepted as a specification by DL-080 (§7.3). |

**What is blocked and what is not.** Under DL-063 only the affected behavior stops. Blocked: adapter-side format validation and O-2 closure (O-2 condition unmet, §7.2; DL-078, DL-083), and the implementation of the S-3 comparison, which needs the S-2 (i) kind-contract columns (DL-079). O-3–O-8 and the F2/F3 result-field mapping are decided by DL-075/DL-076. F2 replay is a no-write projection of current persisted state; no original-response persistence mechanism is required or authorized.

---

## 1. Public signatures (preserved from R64 §3)

Both are `SECURITY DEFINER`, owned by `rss_owner`, `SET search_path = pg_catalog, rss`, `SET rss.writer_ctx = 'controlled'`, `EXECUTE` granted to `rss_writer` only **[T: R43 §7.4 catalogue (reference); same attributes as the installed F4/F5/F6 sources]**. This document does not create or change any grant.

```
rss.register_generation(
  p_artifact_attempt_id        uuid,
  p_fence_token                bigint,
  p_content_digest             rss.digest_bytes,
  p_content_digest_alg         rss.digest_alg_id,
  p_byte_length                bigint,
  p_format_contract_id         rss.opaque_ref,
  p_format_contract_version    rss.version_label,
  p_payload_locator_ref        rss.opaque_ref,
  p_payload_storage_generation rss.opaque_ref,
  p_completeness_class         text,
  p_scope_interval             tstzrange,
  p_seam_policy_version        rss.version_label,
  p_seam_reconciliation_result text,
  p_parent_generation_ids      uuid[],
  p_recovers_generation_id     uuid,
  p_verified_at                timestamptz
) RETURNS rss.op_result

rss.finalize_generation(
  p_artifact_generation_id uuid,
  p_fence_token            bigint
) RETURNS rss.op_result
```

Source check **[S: `sql/r56c2_f4_fixture_a_roles_schema.sql` lines 17–21 for the domains; `sql/r56c2_f4_fixture_b_tables_functions.sql` line 300 for `artifact_generation`]**: every parameter type matches the column type of the row it will populate (`digest_bytes`, `digest_alg_id`, `opaque_ref`, `version_label` domains; `bigint` for `byte_length`; `tstzrange`; `text` with the table CHECK value sets). No signature conflict was found. `p_parent_generation_ids` ordering (element *i* ↔ slot-parent ordinal *i*) is carried from R64.

**Pre-body checks (DL-068).** PostgreSQL resolves and coerces the arguments and applies the domain checks before the function body is entered. A domain failure (for example an `rss.opaque_ref` value that does not match its regular expression, or a digest outside 16–64 octets) raises before P0 and is not bypassed by an open barrier or any other state. Those failures are not F2 results and are not listed as named 22023 cases (§3.3).

**Isolation.** Behavior is specified for the default READ COMMITTED level used by the existing F4/F5 evidence. Other isolation levels are NOT VERIFIED.

---

## 2. Result codes and `rss.op_result` mapping

`rss.op_result` fields: `(result_code, artifact_attempt_id, artifact_generation_id, fence_token, incident_id, detail_code)` **[S: fixture A lines 31–37]**. `detail_code` is always NULL for F2/F3 (as in DL-070 for F1).

### 2.1 F2 (`register_generation`) — codes fixed by R64/DL-072

| Result code | Kind | `artifact_attempt_id` | `artifact_generation_id` | `fence_token` | `incident_id` | Writes |
|---|---|---|---|---|---|---|
| `REJECTED_RESTORE_BARRIER` | refusal (P0) | NULL | NULL | NULL | NULL | none |
| `REJECTED_NO_SUCH_ATTEMPT` | refusal | NULL | NULL | NULL | NULL | none |
| `STALE_FENCE` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_GENERATION_ALREADY_REGISTERED` | refusal (replay rule, different request) | NULL | NULL | NULL | NULL | none |
| `REJECTED_ATTEMPT_NOT_RUNNING` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_SLOT_NOT_OPEN` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_PARENT_MISMATCH` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_FORMAT_CONTRACT` | refusal (F2-11: supplied format-contract pair differs from the pair of the slot-referenced kind-contract row, §7.3; S-3, DL-080) | NULL | NULL | NULL | NULL | none |
| `REJECTED_COMPLETENESS` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_RECOVERY_LINK` | refusal | NULL | NULL | NULL | NULL | none |
| `REGISTERED` | success; exact repeat is no-write and returns current-truth `REGISTERED` when no incident observes the generation (§10.3) | the attempt | the generation | the attempt's `fence_token` | NULL | first call: generation + first transition + parent rows; replay: none |
| `CONFLICT_HOLD` | conflict committed; exact repeat is no-write and returns current-truth `CONFLICT_HOLD` with the existing incident (§10.3) | the attempt | the candidate generation | NULL | the incident | first call: see §11; replay: none |

**OWNER-ACCEPTED mapping (Owner decision 2026-12-31; [T: DL-070]).** Every ordinary refusal returns `result_code` only; `artifact_attempt_id`, `artifact_generation_id`, `fence_token`, `incident_id` and `detail_code` are NULL. Success and conflict outcomes populate only the identifiers/tokens explicitly shown in the rows above. `detail_code` is always NULL. No F4-style identifier echo is used for refusals.

### 2.2 F3 (`finalize_generation`) — codes fixed by R64/DL-072

| Result code | Kind | `artifact_attempt_id` | `artifact_generation_id` | `fence_token` | `incident_id` | Writes |
|---|---|---|---|---|---|---|
| `REJECTED_RESTORE_BARRIER` | refusal (P0) | NULL | NULL | NULL | NULL | none |
| `REJECTED_NO_SUCH_ATTEMPT` | refusal (also used when the generation id resolves to no row; see **O-7**) | NULL | NULL | NULL | NULL | none |
| `STALE_FENCE` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_ATTEMPT_NOT_RUNNING` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_SLOT_NOT_OPEN` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_GENERATION_NOT_DRAFT` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_PARENT_NOT_FINALIZED` | refusal | NULL | NULL | NULL | NULL | none |
| `REJECTED_INCOMPLETE_ARTIFACT` | refusal | NULL | NULL | NULL | NULL | none |
| `FINALIZED` | success; also exact finalized replay | the attempt | the generation | the attempt's `fence_token` | NULL | first finalization: §12.3; replay: none |
| `REUSED_FINALIZED` | no promotion; an equal-digest FINALIZED generation exists | the attempt | the **existing FINALIZED** generation | NULL | NULL | none |
| `CONFLICT_HOLD` | conflict committed | the attempt | the candidate generation | NULL | the incident | §12.5 |

No code is added beyond R64/DL-072. The payload-owner index's native 23505 remains an exception, not an `rss.op_result` outcome (O-3).

---

## 3. SQLSTATE matrix (DL-063, DL-064, DL-065, DL-066)

Rules applied: P0 `rss.barrier_open()` is the first statement, before any lock and before any argument validation; its only result is `REJECTED_RESTORE_BARRIER` **[T: DL-063, DL-064]**. SQLSTATE `22023` is used only for named cases whose invalidity follows from the invocation arguments alone **[T: DL-066]**. State-dependent refusals are business results or class-23 integrity violations, never `22023` **[T: DL-066]**. Persisted-entity integrity violations raise class 23 (`integrity_constraint_violation`, 23000, unless stated) **[T: DL-064, DL-065 pattern]**. No `WHEN OTHERS`, no relabelling of unrelated errors **[T: DL-064]**. Business conflicts are returned and committed **[T: DL-064, R43 §7.4 item 4 as amended]**.

### 3.1 Business outcomes (returned, not raised)

Every result code in §2 is a returned business outcome; none of them raises.

### 3.2 Class 23 (raised) — persisted-entity / history integrity

| Writer | Case | SQLSTATE | Message stem |
|---|---|---|---|
| F2, F3 | the slot named by the attempt (F2) or by the generation (F3) does not exist under the slot lock | 23000 | `rss: slot of attempt … is missing` (same wording pattern as F4 D-2(b)) |
| F2, F3 | the attempt disappeared under the slot lock | 23000 | as F4 D-2(c) |
| F2, F3 | the attempt no longer belongs to the locked slot | 23000 | as F4 D-2(d) |
| F2, F3 | the attempt has no transition history | 23000 | as F4 |
| F3 | the generation disappeared under the locks, or its `artifact_key` or `artifact_attempt_id` no longer matches the locked slot/attempt | 23000 | new, same pattern |
| F2 | the slot has fewer or more `artifact_slot_parent` rows than `parent_count` (immutable F1 data is incomplete) | 23000 | new |
| F2, F3 | an `artifact_parent` row set for an existing generation is incomplete (count ≠ `declared_parent_count`) | 23000 | new |
| F2 | the payload-owner index `artifact_generation_payload_owner_ux` (global, not per slot) rejects the insert because another non-adopting generation already owns `(payload_locator_ref, payload_storage_generation)` | 23505 (raised by the index; F2 neither pre-checks nor catches it) | engine message; **OWNER-ACCEPTED (O-3)** |
| F3 | `artifact_generation_one_finalized_ux` rejects the promotion (race) | 23505 | engine message; whole transaction rolls back (§12.6) |
| F2 | *(removed in R65-R1)* The nested-F5 `REJECTED_RESTORE_BARRIER` is **not** an integrity violation: it is state-dependent and is returned as the public P0 result after an atomic rollback (§13.2). It arises only in a faulted or drain-violating state (DL-059), not in a compliant schedule. | — | — |
| F2, F3 | any deferred projection-equals-history check at COMMIT | 23000 (engine-raised by the existing triggers) | existing messages |

### 3.3 `22023` named invocation-only cases (F2)

Raised after P0 and **before any lock and before any write**; message form `rss: register_generation <CASE>`; never relabelled. They follow DL-066 because each is decidable from the arguments alone.

| `<CASE>` | Condition |
|---|---|
| `P_REQUIRED_ARGUMENT_NULL` | any of `p_content_digest`, `p_content_digest_alg`, `p_byte_length`, `p_format_contract_id`, `p_format_contract_version`, `p_payload_locator_ref`, `p_payload_storage_generation`, `p_completeness_class`, `p_verified_at` is NULL |
| `P_BYTE_LENGTH_NEGATIVE` | `p_byte_length < 0` (mirrors `CHECK (byte_length >= 0)`) |
| `P_DIGEST_LENGTH_MISMATCH` | `p_content_digest_alg = 'sha256'` and `octet_length(p_content_digest) <> 32` (the only algorithm in the domain is `sha256`, fixture A line 21; the `digest_bytes` domain alone admits 16–64 octets) |
| `P_COMPLETENESS_CLASS_UNKNOWN` | `p_completeness_class` not in `FULL`, `INCREMENTAL_SEGMENT`, `COMPOSED`, `PARTIAL` (mirrors the table CHECK) |
| `P_SEAM_RESULT_UNKNOWN` | `p_seam_reconciliation_result` non-NULL and not in `RECONCILED`, `MISMATCH`, `UNRESOLVED` |
| `P_SEAM_FIELDS_INCONSISTENT` | `(p_completeness_class = 'COMPOSED')` is not equal to `(p_seam_policy_version IS NOT NULL AND p_seam_reconciliation_result IS NOT NULL)`, or class is not `COMPOSED` and either seam argument is non-NULL (mirrors the two table CHECKs, fixture B lines 331–332) |
| `P_PARENT_IDS_NULL` | `p_parent_generation_ids` is NULL (an empty array is valid and means zero parents) |
| `P_PARENT_IDS_ELEMENT_NULL` | an element of `p_parent_generation_ids` is NULL |
| `P_SCOPE_INTERVAL_INVALID` | `p_scope_interval` is NULL, empty or unbounded in a completeness class where §7.1 forbids that shape |

These cases exist so that the table CHECKs are never the first line of defence; a CHECK failure would otherwise surface as SQLSTATE 23514 from the engine and would blur the DL-066 boundary. **F3 has no `22023` case.** A NULL `p_artifact_generation_id` or `p_fence_token` is not an invalid-argument case: it follows F4 D-3 (a NULL token never matches) and the no-row result (§12).

Cases that are **not** `22023` because they depend on persisted state: unknown attempt, stale fence, parent mismatch, kind-contract mismatches, recovery link, same-digest/different-digest.

---

## 4. F2 — ordered clauses

Order is normative. A later clause is reached only if every earlier clause passed. Lock order slot → attempt → generations (ascending id) **[T: R18/R20 lock order carried by DL-063, F4 D-2, F5; R43 §7.4]**.

**F2-0 (P0).** `rss.barrier_open()`; if true return `REJECTED_RESTORE_BARRIER`. No lock, no write.

**F2-1 (arguments).** Evaluate the named `22023` cases in §3.3, in the table order. First failing case raises. No lock, no write.

**F2-2 (resolve).** Non-locking read of `artifact_production_attempt` by `p_artifact_attempt_id` only to learn `artifact_key`. No row (including NULL input) → `REJECTED_NO_SUCH_ATTEMPT`.

**F2-3 (slot lock).** `SELECT … FROM artifact_publication_slot WHERE artifact_key = <key> FOR UPDATE`. Missing → class 23 (§3.2). Read `slot_state`, `current_fence`, `parent_count`, `supports_incremental`, `artifact_kind_id`, `kind_contract_version`.

**F2-4 (attempt lock and re-read).** `FOR UPDATE` on the attempt; re-read `artifact_key`, `fence_token`, `is_current`; read its latest `artifact_attempt_transition` row. Key mismatch, vanished attempt or empty history → class 23.

**F2-5 (attempt fence).** `p_fence_token IS DISTINCT FROM attempt.fence_token` → `STALE_FENCE`. (Same rule as F4 D-3 **[S: `sql/rss_transition_artifact_attempt.sql` D-3]**.)

**F2-6 (replay / one generation per attempt).** Read the generation row with `artifact_attempt_id = p_artifact_attempt_id` (at most one: `UNIQUE (artifact_attempt_id)` **[S: fixture B line 322]**). If it exists:
- compare the request against persisted state (§10.2); an exact repeat → no write, return per §10.3; any difference → `REJECTED_GENERATION_ALREADY_REGISTERED`, no write.
Replay is decided here, before the state checks that follow, because after F3 the attempt is `SUCCEEDED` and after a hold it is `ABORTED`, and an exact repeat must still resolve to the registered generation. The fence check F2-5 still precedes replay.

**F2-7 (attempt state).** `is_current` is false, or the latest state is not `RUNNING` → `REJECTED_ATTEMPT_NOT_RUNNING`.

**F2-8 (slot state).** `slot_state <> 'OPEN'` → `REJECTED_SLOT_NOT_OPEN` **[T: R20 §3.1 item 4, DL-036]**.

**F2-9 (slot fence, defensive).** `p_fence_token <> slot.current_fence` → `STALE_FENCE`. Under the accepted writers this cannot differ from F2-5 for a current attempt (F1 advances the fence only when it creates the current attempt); the check is retained as the staleness guard of R20 §2.1 **[T: DL-036]**. It is not an authorization.

**F2-10 (parents).** §6. Failure → `REJECTED_PARENT_MISMATCH`.

**F2-11 (metadata against the kind contract).** §7. `REJECTED_COMPLETENESS` for unsupported incremental metadata or a COMPOSED seam-version mismatch; scope-shape invalidity is raised as `22023` under §3.3. **Format-contract pair (S-3, DL-080; §7.3):** after the checks above, F2 compares `p_format_contract_id` and `p_format_contract_version` with the pair in the `artifact_kind_contract` row that the slot references; a mismatch of either value returns `REJECTED_FORMAT_CONTRACT` with no write. This comparison is reached only after the F2-6 exact-replay decision. It is not adapter validation and does not make any claim about L2 or the validator (§7.3); adapter-side validation under DL-073 (2) stays **BLOCKED** under the unmet O-2 evidence condition (§7.2).

**F2-12 (recovery link).** §9. The mandatory-link, target eligibility and single-successor rules are checked against persisted state. Failure → `REJECTED_RECOVERY_LINK`.

**F2-13 (conflict reference, read-only).** With the slot and attempt locks held, evaluate the single conflict predicate of §11.2 by reading `artifact_generation` for the slot key: let *D* be the set of generations of the key (any state) whose `content_digest <> p_content_digest`. No row for this attempt exists yet (F2-6), so *D* never contains the candidate. If *D* is non-empty, *R* is the member of *D* with the smallest `artifact_generation_id`; if *D* is empty there is no *R*. No write happens in this step. Generations of a key are created only by F2 under the slot lock, so the set cannot change between this read and F2-14/F2-15.

**F2-14 (no conflict: ordinary registration).** If *D* is empty (no *R* exists; this includes the case where every other generation of the key has the same digest): insert, in this order and in the caller's transaction, (a) the `artifact_generation` row with `generation_state = 'DRAFT'`, `adopted_payload_from_generation_id = NULL`, `declared_parent_count = slot.parent_count`, `recovers_generation_id` as validated, all other columns from the arguments; (b) the `artifact_generation_transition` row `(transition_seq = 1, from_state = NULL, to_state = 'DRAFT')`; (c) one `artifact_parent` row per ordinal (§6.3). Return `REGISTERED`. F5 is not called, so no rollback boundary is needed.

**F2-15 (conflict: atomic sub-operation).** If *R* exists: perform the inserts (a)–(c) of F2-14, call F5 and decide the result inside **one rollback boundary** defined in §13.2, so that the candidate rows and the hold either both commit with the caller's transaction (`CONFLICT_HOLD`) or none of the F2 writes of the boundary survive (`REJECTED_RESTORE_BARRIER`, a defensive fail-safe, §13.2). §11.1 gives the F5 arguments.

No `COMMIT`, `ROLLBACK`, autonomous transaction, advisory lock or sleep in the function **[S: same as F4/F5 headers]**. A conflict outcome is committed by the caller's transaction **[T: DL-064, R43 §7.4 item 4]**.

---

## 5. F3 — ordered clauses

**F3-0 (P0).** As F2-0.

**F3-1 (resolve).** Non-locking read of the generation by `p_artifact_generation_id` to learn `artifact_key` and `artifact_attempt_id`. No row (including NULL) → `REJECTED_NO_SUCH_ATTEMPT` (**O-7**: no dedicated "no such generation" code exists in the accepted set).

**F3-2 (locks).** Slot `FOR UPDATE`; then the attempt `FOR UPDATE`; then lock the generation rows in ascending `artifact_generation_id` order, the set being the candidate generation and every parent generation named by its `artifact_parent` rows (`FOR UPDATE` on the candidate, `FOR SHARE` on parents). Re-read the candidate under the locks. Class 23 for a vanished slot, attempt or generation, and for any key/attempt mismatch between the locked rows and the re-read generation.

**F3-3 (fence).** `p_fence_token IS DISTINCT FROM attempt.fence_token` → `STALE_FENCE`.

**F3-4 (exact finalized replay).** If the generation is `FINALIZED` **and** the attempt's latest state is `SUCCEEDED` → no write, return `FINALIZED` (attempt id, generation id, attempt fence). This is evaluated after the fence check and before every state check below, so a repeat after success is not refused as "not RUNNING". It is independent of the slot's current hold state.

**F3-5 (attempt state).** `is_current` false or latest state not `RUNNING` → `REJECTED_ATTEMPT_NOT_RUNNING`.

**F3-6 (slot state).** `slot_state <> 'OPEN'` → `REJECTED_SLOT_NOT_OPEN`.

**F3-7 (slot fence, defensive).** `p_fence_token <> slot.current_fence` → `STALE_FENCE`.

**F3-8 (generation state).** `generation_state <> 'DRAFT'` → `REJECTED_GENERATION_NOT_DRAFT`. (Includes a FINALIZED generation whose attempt is not SUCCEEDED, which the accepted writers cannot produce; it is refused rather than repaired.)

**F3-9 (parent lineage).** The generation must have exactly `slot.parent_count` `artifact_parent` rows; each parent generation must currently be `FINALIZED` with the recorded key and digest. Failure → `REJECTED_PARENT_NOT_FINALIZED`. An `artifact_parent` set whose count differs from `declared_parent_count` is a class-23 integrity violation (§3.2), not a business result.

**F3-10 (eligibility).** `completeness_class = 'PARTIAL'`, or `COMPOSED` with `seam_reconciliation_result IS DISTINCT FROM 'RECONCILED'` → `REJECTED_INCOMPLETE_ARTIFACT` **[T: R18 §5 item 6 and §13.3 line 229 via DL-034; S: table CHECK at fixture B lines 333–334]**. The CHECK stays the last line of defence; F3 must reject first so the CHECK never raises.

**F3-11 (decision tree).** §12.

---

## 6. F2 parents — ordinal mapping to immutable slot-parent rows

Sources **[S: fixture B lines 241–251 and 424–437]**:
- `artifact_slot_parent(artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest)` — immutable, written by F1 with the slot; `parent_ordinal >= 1`; PK `(artifact_key, parent_ordinal)`.
- `artifact_parent(child_generation_id, artifact_key, parent_ordinal, parent_role, parent_generation_id, parent_artifact_key, parent_content_digest)` — PK `(child_generation_id, parent_ordinal)`; composite FK to the slot-parent row on all of `(artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest)`; composite FK to `artifact_generation (parent_generation_id, parent_artifact_key, parent_content_digest)`; `CHECK (parent_generation_id <> child_generation_id)`.

### 6.1 Checks (F2-10), in order

1. **Count.** `cardinality(p_parent_generation_ids)` must equal `slot.parent_count`. The slot must also hold exactly `parent_count` slot-parent rows; otherwise class 23 (§3.2). A cardinality mismatch → `REJECTED_PARENT_MISMATCH`.
2. **Lock.** Lock the distinct parent generation rows `FOR SHARE` in ascending `artifact_generation_id` order (R20 lock order: slot, attempt, generations ascending).
3. **Per ordinal *i* (1-based, array position *i*):** the element must identify an existing generation *g_i*; `g_i.artifact_key` must equal slot-parent row *i*'s `parent_artifact_key`; `g_i.content_digest` must equal its `parent_content_digest`; `g_i.generation_state` must be `FINALIZED`. Any failure — including an id that identifies no row, a generation of another artifact key, a digest difference, or a non-FINALIZED state — returns `REJECTED_PARENT_MISMATCH`.
4. Duplicate ids at different ordinals are permitted when each ordinal's checks pass (the tables allow it; nothing accepted forbids it).

**Classification note (missing/foreign entity).** A parent id that identifies no generation, or a generation of the wrong key, is a business refusal `REJECTED_PARENT_MISMATCH`, not a class-23 error: the id is caller-supplied, so the condition depends on persisted state and not on the argument alone (DL-066), and DL-065's class-23 cases are limited to F5. R64's F2 code set has no separate "parent not finalized" code, so all parent failures map to `REJECTED_PARENT_MISMATCH`; F3 has its own `REJECTED_PARENT_NOT_FINALIZED` for the later re-check.

### 6.2 What F2 reads state from
The parent-state read uses the `generation_state` projection column; the history/projection equality is enforced at COMMIT by the deferred triggers `generation_hist_eq_proj` and `generation_proj_eq_hist` **[S: fixture B lines 729–730]**, so within a transaction the projection is authoritative for the check.

### 6.3 Copied fields
Each inserted `artifact_parent` row copies `parent_role`, `parent_artifact_key` and `parent_content_digest` **from slot-parent row *i***, never from the caller; `parent_generation_id` = the array element; `artifact_key` = the slot key; `parent_ordinal` = *i*; `child_generation_id` = the new generation **[T: R43 §7.6 step 4 (reference) and R64 §3; consistent with the composite FK, which makes any other copy impossible]**.

---

## 7. F2 metadata validation against the accepted kind contract

**What exists [S: fixture B lines 2–18 and 214–236].** `artifact_kind_contract` holds only: `stage_bearing`, `supports_incremental`, `incremental_contract_version`, `incremental_contract_digest`, `incremental_digest_alg`, `spec_binding`, `may_be_outcome_evidence`. The slot copies `stage_bearing`, `supports_incremental`, `spec_binding` and the kind id/version. There is **no** column or table that lists acceptable format contract ids/versions, completeness classes, scope shapes, seam policy versions or payload locator rules for a kind. R18 declares these as per-kind contract content (R18 §5 item 6, §13.3) but no accepted schema persists them.

| Check | Source | Result |
|---|---|---|
| `completeness_class IN ('INCREMENTAL_SEGMENT','COMPOSED')` requires `slot.supports_incremental = true` | R18 line 86, "incremental processing is allowed only when the artifact-kind contract explicitly defines composable segments" **[T: DL-034; S: slot column]** | **DECIDED.** Violation → `REJECTED_COMPLETENESS`. |
| `completeness_class = 'PARTIAL'`, or `COMPOSED` with a non-`RECONCILED` result | R18 §5 item 6, §13.3 line 229 | **Registration allowed** (the table permits a PARTIAL/UNRESOLVED DRAFT); finalization refused by F3-10. Not an F2 refusal. |
| `COMPOSED` ⇔ seam fields present | table CHECKs | Argument-only; `22023` (§3.3). |
| Format contract id/version acceptable for the kind | **S-3 (DL-080):** equality of the supplied pair with the pair stored in the `artifact_kind_contract` row referenced by the slot. The adapter-side validation of **O-2 = Option C** (DL-073) is a separate matter and is not changed. | **SPECIFIED (PROPOSED)** — §7.3. Mismatch → `REJECTED_FORMAT_CONTRACT`. Not implementable until the S-2 (i) columns exist; adapter-side validation and O-2 closure stay **BLOCKED** (§7.2). |
| `scope_interval` required/empty/unbounded rules per class | Owner decision O-5 | **DECIDED** — see the normative matrix below. |
| `seam_policy_version` equals the kind's `incremental_contract_version` | Owner decision O-6 | **DECIDED** — required for COMPOSED; mismatch → `REJECTED_COMPLETENESS`. |
| Payload locator/storage-generation form | domain `opaque_ref`/`opaque_ref` only | Domain syntax only (pre-body). Uniqueness is the payload-owner index (§3.2). |

### 7.1 Normative scope and seam rules (Owner decisions O-5/O-6)

| Completeness class | `scope_interval` NULL allowed | Empty range allowed | Unbounded range allowed |
|---|---:|---:|---:|
| `FULL` | Yes | No | Yes |
| `INCREMENTAL_SEGMENT` | No | No | No |
| `COMPOSED` | No | No | No |
| `PARTIAL` | No | No | No |

Any `scope_interval` violating this matrix is an invocation-only invalid parameter combination and raises SQLSTATE `22023` under DL-066, after P0 and before any lock or write (`P_SCOPE_INTERVAL_INVALID`). For `COMPOSED`, `p_seam_policy_version` must equal the locked slot kind's `artifact_kind_contract.incremental_contract_version`; mismatch returns `REJECTED_COMPLETENESS` with no write. The use of this existing completeness result is the contract's derived classification, not an additional Owner decision beyond the equality rule. The existing COMPOSED seam-field presence and seam-result checks remain in force. `INCREMENTAL_SEGMENT` does not acquire a seam-policy-version requirement from O-6.

### 7.2 O-2 evidence condition and outcome (R65-R1)

---

### 7.2 O-2 evidence condition and outcome (R65-R1)

**CONTRACT-6 note.** The text of this section is carried unchanged from CONTRACT-5 as the historical record of the O-2 evidence search at the R65-R1 start HEAD. O-2 remains **BLOCKED** (DL-073; only its temporal clause is superseded by DL-078, and closure needs evidence and a separate Owner decision, DL-083). Consequence items 1 and 2 below are superseded **only** for the F2 pair comparison by §7.3: F2 now compares the pair against the slot-referenced kind-contract row and returns `REJECTED_FORMAT_CONTRACT` on mismatch. They still hold for adapter-side validation: F2 does not claim that the adapter validated anything, and no unvalidated caller assertion is presented as validated.

DL-073 requires that the existing trusted adapter/caller **and** the authoritative kind-contract source be identified from repository evidence; otherwise format validation stays blocked. Searches at the R65-R1 start HEAD (`git grep`, tracked files outside `history/`; counts are in the Channel B report):

- **Trusted publication adapter/caller:** no implementation exists. `publication adapter`, `storage adapter`, `renameat2` and `format_contract` have **zero** matches in code (`*.py`, `*.sh`, `*.service`, `*.json`); the only `format_contract` matches in `sql/` are the three schema/fixture files that define the generation column. The accepted documents describe the adapter only as a role: R20 §2.2 / §18.1 and CURRENT_STATE line 472 ("private local POSIX filesystem behind the storage adapter, conditional on targeted verification"), and DL-036 states it does **not** select the storage adapter, filesystem or backend. R64 and DL-072 define no adapter and no caller of F2/F3, and no F2/F3 caller exists anywhere outside documents (original R65 report). DL-073 itself says the condition is not evidence that an adapter exists.
- **Authoritative kind-contract source for format id/version:** the only persisted kind contract is `rss.artifact_kind_contract` (`sql/r56c2_f4_fixture_b_tables_functions.sql` lines 2–18), which has no format id/version, completeness, scope or seam columns. Its rows are inserted only by test fixture/harness code (`sql/r49_f4_fixture_4_helpers.sql` line 10, `sql/r56_f4_fixture_3_helpers.sql` line 11, `sql/r63_f1_pg_lab_harness.py` line 186), each with five columns only. No repository file defines per-kind format contract ids or versions.

**Outcome: the O-2 condition is NOT met; format validation remains BLOCKED.** Consequences, stated exactly:
1. F2 must not claim to validate `p_format_contract_id` / `p_format_contract_version`, and must not present an unvalidated caller assertion as validated; the format part of F2-11 is not specified as performed.
2. `REJECTED_FORMAT_CONTRACT` stays a defined result code (DL-072) with no evaluable condition.
3. No registry, allow-list, column, table or persistence mechanism is created, and the signature is unchanged (the two arguments remain, because DL-072 fixes the signature).
4. **Evidence required to unblock:** (a) the repository path and symbol of the existing trusted adapter/caller that validates the format contract before F2, and the interface by which F2 learns that validation occurred without a new persistence mechanism; and (b) the repository path of the authoritative source that states which format contract id/versions are valid for a kind. If an item requires a new mechanism, that is outside DL-073 and needs a separate Owner decision.

This revision does not decide how an F2 implementation may proceed on the format arguments while blocked; any implementation task must carry the blocked clause forward explicitly.

### 7.3 S-3 format-contract pair comparison (DL-080; PROPOSED text, no implementation authority)

**Clause.** In F2-11, after F2-0…F2-10 (and therefore after the F2-6 exact-replay decision) and after the existing F2-11 completeness and seam checks, F2 reads the `artifact_kind_contract` row identified by the slot values `artifact_kind_id` and `kind_contract_version` already read at F2-3, and compares:

| Supplied argument | Compared with (kind-contract row) |
|---|---|
| `p_format_contract_id` | `format_contract_id` |
| `p_format_contract_version` | `format_contract_version` |

- **Equal (both):** F2-11 passes; processing continues with F2-12.
- **Different (either):** return the existing `REJECTED_FORMAT_CONTRACT`; result_code only, all other `rss.op_result` fields NULL, no write, no F5 call.
- The kind-contract row is immutable; reading it takes no additional lock and changes neither the slot → attempt → generations lock order nor any other check.
- **Replay precedence.** Because F2-6 precedes F2-11, an exact repeat of an already registered request is decided by the replay rule (§10) and does not reach this comparison; a repeat with a changed request yields `REJECTED_GENERATION_ALREADY_REGISTERED` as before.

**What the comparison is not.** It is an equality test on two identifiers that F2 can evaluate without reading payload bytes (DL-036). It does not validate the artifact against the L2 semantic definition, does not verify that a trusted adapter ran, does not bind a validator build or verdict to a generation (that limitation is reported as PRV-1 under S-6, DL-083), and does not close O-2.

**Unchanged.** The F2 signature (both arguments remain), the result-code set, the `rss.op_result` field mapping, F1, F3, F4, F5, F6, the replay behavior, the lock order and every safety constraint.

**Dependency and non-authorization.** The pair exists in the row only after the S-2 (i) change (DL-079: `format_contract_id`, `format_contract_version` and `definition_digest` added to the immutable row, with one controlled, reviewed writer path for kind-contract records). This document does not create those columns or that writer, and no SQL is proposed or executed here. The comparison is therefore a specified clause, not an implemented or testable behavior.

---

## 8. R20 publication boundary

**Accepted rule [T: DL-036; R20 §2.1, §2.2, §18.1].** PostgreSQL never touches payload bytes. Atomic no-overwrite publication (`renameat2` `RENAME_NOREPLACE` or a tested fallback), file/directory fsync and read-back verification are performed by the caller/trusted storage adapter **before** F2. A stale attempt can never finalize even if its upload succeeded (R20 §2.1).

**What F2 attests.** Only that the caller supplied a digest, length, locator, storage generation, format identity and `verified_at`, and that those values were recorded under a current fence. `p_verified_at` is the caller's assertion of when read-back verification completed; PostgreSQL does not check it against payload bytes **[T: R64 §3 F2, P-16 per R43 §7.6 step 9 (reference)]**.

**What F2 cannot attest.** That the object exists, is durable, has the stated length or digest, or was published with a no-replace primitive; that `p_verified_at` is truthful or not in the future; that two callers did not publish the same object under different keys (the global payload-owner index catches only an identical `(locator, storage_generation)` pair from non-adopting generations).

**`p_verified_at` plausibility.** No bound (for example "not after `clock_timestamp()`") is applied: no accepted source requires one and a bound would add semantics. Recorded only. **NOT VERIFIED:** the actual storage adapter, filesystem and its durability behavior (DL-036 requires actual-host tests; none is run here).

**F3 cannot re-verify payload either.** F3 relies on the F2 attestation and the DRAFT row; restore-time re-verification is R20 §6.2 and is outside F2/F3.

---

## 9. R20 recovery lineage and `p_recovers_generation_id`

### 9.1 What the accepted sources say
- R20 §6.2 **[T: DL-036]**: after a completed restore, a missing/mismatched object makes the associated **FINALIZED** generation transition to `QUARANTINED` preserving metadata and lineage; terminal dispositions are irreversible; later recovery of the original bytes does not reverse `QUARANTINED`; "a new artifact generation must be created and verified, with an explicit recovery/supersession link."
- DL-044 **[T]**: no supersession in the initial profile; a different digest for the same key remains a conflict; "no different-digest recovery replacement is permitted."
- Schema **[S: fixture B lines 300–335, 398–422]**: `artifact_generation.recovers_generation_id` (same-slot FK, `<> self`; "shape provisional (P-17)") and `artifact_generation_transition.restore_operation_id` (FK to `restore_barrier`).

### 9.2 Normative clauses (F2-12)
1. **R-1 (argument).** `p_recovers_generation_id` may be NULL; no argument-only `22023` case exists for it.
2. **R-2 (target validity, applies only when non-NULL).** The target row must exist, belong to the same slot, be in state `QUARANTINED`, and its latest transition must be `FINALIZED → QUARANTINED` with `restore_operation_id IS NOT NULL` (the case R20 §6.2 describes). Otherwise `REJECTED_RECOVERY_LINK`, no write. The same-slot rule is also enforced by the FK; F2 refuses first so the FK never raises.
3. **R-3 (digest).** If the candidate's `content_digest` differs from the target's, the different-digest path (§11) applies with reference = the target **[T: DL-044 item 2]**. Equal digest → ordinary registration.
4. **R-4 (finalization).** Registering with a link does not finalize; F3 does, and F3 treats it as any DRAFT.

### 9.3 Owner decisions O-4a–d — normative recovery-link rules
1. **Mandatory link (O-4a).** If the slot contains one or more unrecovered restore-origin quarantined generations, `p_recovers_generation_id` must be non-NULL and must identify one of them; omission returns `REJECTED_RECOVERY_LINK` with no write. If no such eligible target exists, NULL remains allowed.
2. **Explicit target (O-4b).** The caller must name the target through `p_recovers_generation_id`. F2 does not choose a target automatically, including when several eligible targets exist; it does not select by recency or identifier order.
3. **Single successor (O-4c).** A target may be linked from at most one successor generation. If any persisted generation already has `recovers_generation_id = p_recovers_generation_id`, F2 returns `REJECTED_RECOVERY_LINK` with no write.
4. **Restore-origin only (O-4d).** An eligible target must be `QUARANTINED` and its latest transition must be `FINALIZED → QUARANTINED` with `restore_operation_id IS NOT NULL`. A quarantine produced by any non-restore/integrity path is not eligible.

For these rules, an *unrecovered restore-origin quarantined generation* is a generation of the slot whose latest transition is `to_state = 'QUARANTINED'` with `restore_operation_id IS NOT NULL`, and for which no generation row has `recovers_generation_id` equal to that generation id. The scan is confined to the existing slot/generation/transition records; no new object or persistence mechanism is introduced.

**Reachability note.** The writers that create `QUARANTINED` transitions (F8 and the restore functions F9) are not part of RS-0. In the initial slice a recovery link can only be exercised against fixture-injected state. This is a testing constraint, not a contract defect.

---

## 10. F2 exact-replay rule (DL-072)

### 10.1 Feasibility verdict
**IMPLEMENTABLE FROM CURRENT PERSISTED STATE WITHOUT A SCHEMA CHANGE.** Every compared value is persisted or derivable; no new table, column or index is required.

### 10.2 Compared fields and where each is persisted
| Request value | Persisted at |
|---|---|
| `p_artifact_attempt_id` | `artifact_generation.artifact_attempt_id` (`UNIQUE`), the lookup key |
| `p_fence_token` | `artifact_production_attempt.fence_token` (compared at F2-5, before replay) |
| `p_content_digest`, `p_content_digest_alg`, `p_byte_length` | `content_digest`, `content_digest_alg`, `byte_length` |
| `p_format_contract_id`, `p_format_contract_version` | `format_contract_id`, `format_contract_version` |
| `p_payload_locator_ref`, `p_payload_storage_generation` | `payload_locator_ref`, `payload_storage_generation` |
| `p_completeness_class` | `completeness_class` |
| `p_scope_interval` | `scope_interval` (range equality; NULL-safe) |
| `p_seam_policy_version`, `p_seam_reconciliation_result` | same-named columns (NULL-safe) |
| `p_recovers_generation_id` | `recovers_generation_id` (NULL-safe) |
| `p_verified_at` | `verified_at` (timestamptz equality; a caller must resend the same value) |
| `p_parent_generation_ids` | `artifact_parent.parent_generation_id` ordered by `parent_ordinal` (array equality including length and order) |

An exact repeat is: **every** row above is equal. Comparisons use `IS NOT DISTINCT FROM`. The comparison runs under the slot and attempt locks.

### 10.3 Owner-accepted current-truth replay — O-8 DECIDED (DL-076)
An exact repeat is a **read-only projection of the generation's current persisted state**, not a replay of the first response:
- If an incident exists with `observed_generation_id` = this generation → return `CONFLICT_HOLD` with that incident id, the attempt id and the generation id; no write.
- Otherwise → return `REGISTERED` with the attempt id, generation id and the attempt's `fence_token`; no write. This applies whatever the generation's current state is (including `FINALIZED` after F3) and even if a later attempt has advanced the slot fence, because the exact-repeat fence comparison is against this attempt's own persisted fence token (§10.2).

Thus, when the first F2 call returned `REGISTERED`, and F3 later caused a conflict incident for that generation, an identical F2 repeat returns `CONFLICT_HOLD` with that incident id. It does not re-register, mutate or create another incident. The response describes current truth; it does not claim to reproduce the first answer.

Any other (non-identical) request for an attempt that already has a generation → `REJECTED_GENERATION_ALREADY_REGISTERED`, no mutation **[T: DL-072]**. This changed-request refusal is distinct from exact replay.

### 10.4 O-8 — OWNER-ACCEPTED; current persisted truth
The Owner selected current-truth replay rather than literal first-answer fidelity. F2 does not persist the original response solely for replay. The existing generation and incident records are sufficient to derive the current response under §10.3. Exact replay remains no-write; no new table, column, registry or persistence mechanism is introduced or authorized.

### 10.5 Other replay notes
- A replay after the slot fence moved on (a later attempt exists) still matches because the fence comparison is against the attempt's own `fence_token`; it is a no-write read. A replay does not require the attempt to be current or the slot OPEN.
- Replay never calls F5 and never inserts.
- A concurrent identical call: both sessions serialize on the slot lock; the second finds the generation and replays (§15 case C-02).

---

## 11. F2 different-digest path (DL-072, DL-044, DL-036/R20 §3)

### 11.1 Behavior once a reference generation *R* is identified
Evaluated in F2-15 only when *R* exists (§11.2 predicate; no further digest test is made here), **after** the candidate inserts and inside the rollback boundary of §13.2 (the incident foreign keys require both generation rows to exist **[S: fixture B incident FKs at lines 363–376]**):

1. Call F5 inline: `rss.open_conflict(p_artifact_key => slot key, p_reason => 'CONTENT_DIGEST_MISMATCH', p_observed_generation_id => candidate id, p_reference_generation_id => R id, p_private_evidence_ref => NULL, p_close_artifact_attempt_id => p_artifact_attempt_id)` **[S: F5 signature, `sql/rss_open_conflict.sql`]**. F5 under no active hold writes the incident, the `CONFLICT_HOLD_ENTERED` slot event, the slot projection `CONFLICT_HOLD`, and closes the attempt `RUNNING → ABORTED` with reason `CONFLICT_HOLD_OPENED` and `is_current = false`.
2. Return `CONFLICT_HOLD` with `artifact_attempt_id`, `artifact_generation_id` = candidate, `incident_id` = F5's incident; commit.

Preserved evidence: the candidate `DRAFT` row, its first transition, its parent rows, *R* unchanged, the incident, the slot event, the aborted attempt. Nothing is finalized, adopted, deleted, invalidated, superseded or rewritten **[T: DL-044 item 2, R20 §3.1 item 1]**. The candidate cannot be finalized while the hold lasts (F3-6) and a release (F6) does not promote it (F6 only appends the RELEASED slot event and projects the slot to OPEN, and never reads or changes a generation [S: `sql/rss_release_conflict_hold.sql` header]).

The path without a differing-digest generation is not part of §11: it is F2-14 (`REGISTERED`, ordinary `DRAFT`; F3 decides finalization).

### 11.2 The conflict predicate and the reference set — DECIDED: O-1 = Option B (DL-073), reference selector clarified by DL-074

Owner decision: compare the candidate's content digest against **every other persisted generation of the same `artifact_key`, regardless of generation state** (DRAFT, FINALIZED, SUPERSEDED, INVALIDATED, QUARANTINED). If any has a different digest, F2 enters the F5 conflict-hold path (§11.1). The comparison is not restricted to FINALIZED or recovery-target generations. If historical generations contain several distinct digest groups the conflict is not suppressed.

**Single predicate (defined here once; F2-13, §11.1 and §15 use it unchanged).** Let *D* = the set of generations of the slot's `artifact_key`, other than the candidate, **in any state**, whose `content_digest` differs from the candidate's `content_digest`.
- *D* is empty → no conflict; F2-14 (`REGISTERED`). Same-digest generations of the key, however many and whatever their state, do not create a conflict.
- *D* is non-empty → conflict; F2-15 and §11.1.

**Reference selection (DL-074).** *R* = the member of *D* with the smallest `artifact_generation_id`. The minimum is taken **only over *D***: a same-digest generation is excluded from the reference set even if its id is smaller. Worked example (DL-074): existing g1 = A, g2 = B, candidate A → *D* = {g2}, a hold is required and *R* = g2 (not g1). The reference id affects only the immutable incident evidence reference, not whether a hold occurs.

Consequences recorded, not new decisions: a DRAFT left by an earlier FAILED/ABORTED attempt with different bytes puts the slot on `CONFLICT_HOLD`; retries then need an F6 release and a new key, with no takeover (DL-044 item 3). The recovery digest rule of §9.2 R-3 is covered by this rule (the recovery target is one of the other generations of the key). F3's own comparison (§12) is unchanged: it compares against the slot's FINALIZED generation only, and any earlier differing generation has already put the slot on hold at F2 time.

Traceability: DL-074; DL-073; R20 §3 (accepted through DL-036); R18 line 120 (accepted through DL-034); DL-044 item 2.

**Not changed by this clause:** F5 behavior, F5's active-hold precedence (DL-067), F5's argument rules (DL-066) — F2 always passes both generation ids non-NULL and a valid reason, so F5 never raises `22023` for these calls.

---

## 12. F3 decision tree (F3-11)

Reached only after F3-0 … F3-10. Let *F* = the slot's FINALIZED generation if any (at most one, by `artifact_generation_one_finalized_ux` **[S: fixture B line 336]**), found with `generation_state = 'FINALIZED' AND artifact_key = <key>`.

### 12.1 Branch table
| Condition | Action | Result |
|---|---|---|
| no *F* | §12.3 | `FINALIZED` |
| *F* exists, same `content_digest` as the candidate | no write; the candidate stays DRAFT; the attempt stays `RUNNING` and current (the caller may close it with F4) | `REUSED_FINALIZED` (generation id = *F*) |
| *F* exists, different digest | §12.5 | `CONFLICT_HOLD` |

### 12.2 Replacement is not a branch
No replacement or supersession path exists (DL-044); F3 has no replacement parameter and the attempt table's replacement columns are always NULL in the initial profile. R43's `REJECTED_USE_REPLACEMENT_PATH` is not carried: it is not in the DL-072 code set and the condition cannot arise.

### 12.3 First finalization (atomic, one transaction)
1. Append `artifact_generation_transition (transition_seq = n+1, from_state = 'DRAFT', to_state = 'FINALIZED')`.
2. Update the generation projection `generation_state = 'FINALIZED'` (only column the projection guard allows to change **[S: fixture B `guard_projection`]**).
3. Append `artifact_attempt_transition (RUNNING → SUCCEEDED)` with reason NULL and set `is_current = false` on the attempt.
Return `FINALIZED`. The deferred constraint triggers check projection = history and `is_current` = history at COMMIT.

### 12.4 Same-digest reuse
`REUSED_FINALIZED` writes nothing and returns the existing FINALIZED generation's id so the caller can bind to it. The candidate DRAFT and the still-RUNNING attempt are preserved.

### 12.5 Different-digest hold
Call F5 inline with the arguments of §11.1 (observed = this candidate, reference = *F*, close = this attempt); return `CONFLICT_HOLD`. F3 wrote nothing before the F5 call, so if F5 returns anything other than `CONFLICT_HOLD` (only possible in a faulted or drain-violating barrier state, see §13.2; not a supported schedule under DL-059) F3 returns that F5 `result_code` unchanged and nothing has been written; this differs from F2 (§13.2).

### 12.6 Unique-constraint race and rollback
The one-FINALIZED index is the last line of defence. A concurrent path that passed the tree and then loses the index race receives SQLSTATE 23505, the whole F3 transaction rolls back, and no state changed. Under the slot lock, two F3 calls for one key serialize; the second sees the attempt no longer `RUNNING` (F3-4/F3-5) and never reaches the index. The index therefore cannot be exercised through F1–F4 alone (§12.7).

### 12.7 Reachability finding (important for tests)
- F1 returns `REUSED_FINALIZED` instead of creating an attempt whenever a FINALIZED generation exists **[S: `sql/rss_reserve_artifact_attempt.sql` step 10]**; at most one current attempt exists per key (`artifact_attempt_one_current_ux`); a generation is finalized only by F3 for the current RUNNING attempt, which then ends `SUCCEEDED`.
- Therefore, through the accepted writers F1/F2/F3/F4, no state exists in which F3 sees a FINALIZED generation *F* of the same slot while the attempt being finalized is RUNNING. The `REUSED_FINALIZED` and different-digest branches of F3  are **defensive** and can be exercised only on fixture-injected or externally created state. DL-072 requires them regardless, so they are specified; their tests must say how the state was constructed.

---

## 13. Interaction with F1, F4, F5, F6 (no change to their contracts)

### 13.1 F1 (`rss.reserve_artifact_attempt`, blob `364c4c51…`)
Produces the slot, `artifact_slot_parent` rows (ordinals 1..n from the `p_parents` array order), the attempt (`fence_token`, `is_current`, CREATED), and idempotency rows. F1 validates parents are FINALIZED at reservation time (step 5) and reuses a FINALIZED generation (step 10). F2's parent check (§6) repeats the FINALIZED test because parent state can change between F1 and F2. F1's replay returns the finalized generation id when its attempt has since finalized — that finalization is produced by F3 (§12.3), so F3 must leave exactly the rows F1's replay reads (`artifact_generation.artifact_attempt_id`, `generation_state = 'FINALIZED'`). **F1 independent review is PASS WITH LIMITATIONS; F1 acceptance status is therefore not stated here beyond that review (`reviews/V3-RESEARCH-ARCH-001-R63-C1-INDEPENDENT-REVIEW.md`).**

### 13.2 F5 (`rss.open_conflict`, blob `e9504348…`) — nested call and defensive atomic rollback boundary (corrects R65-IR-01 and R65-R1-IR-01)

**Facts [S: `sql/rss_open_conflict.sql`].** F5's first statement is its own P0 `rss.barrier_open()` and it returns `REJECTED_RESTORE_BARRIER` (result_code only) before any lock or write. After P0 and with no active hold it writes the incident, the `CONFLICT_HOLD_ENTERED` event and the slot projection, closes the attempt, and returns `CONFLICT_HOLD`. Its other outcomes are raised exceptions (22023/23000), none of which can occur for the arguments F2 passes (§11.2 last paragraph; the hold check precedes because F2-8 requires an OPEN slot under the slot lock).

**Normal guarantee (DL-059, DL-063 — unchanged).** A restore operation first stops admission of new application-writer operations, waits until every already-started writer transaction (commit or rollback) has finished, and only then opens the restore barrier; writers stay stopped until `RECONCILIATION_CLOSED`. DL-063 puts P0 `rss.barrier_open()` at function entry of F1–F8, before any lock, and adds no second check under a lock. F2 is one of these writers. Consequence: once an F2 call has passed its P0 and its transaction has started, a compliant restore operation cannot open and commit the barrier until that F2 transaction has finished. Therefore, **under the accepted protocol the nested F5 never sees an open barrier that F2's P0 did not see**, and there is no supported concurrent schedule in which a restore-operation commit becomes visible to F5 while F2 is in flight. This document describes none, and DL-059 and DL-063 are neither changed nor weakened by it.

**Why the boundary is nevertheless kept.** The database barrier check does not serialize with an already-running writer (DL-059); the drain is an operational precondition. If that precondition is violated or bypassed, or the barrier state is faulted, F5 would return `REJECTED_RESTORE_BARRIER` without raising, after F2 has written the candidate rows. Returning that result directly would commit the candidate rows without the hold. The rollback boundary below is therefore a **defensive fail-safe against violation or failure of the drain protocol**, not a handler for an ordinary reachable race. The refusal is state-dependent, not an invalid argument and not a persisted-data integrity violation, so DL-064–DL-066 forbid SQLSTATE 22023 and class 23 for it, and the P0 public result `REJECTED_RESTORE_BARRIER` must be preserved.

**Normative rule.** The candidate inserts (F2-14 (a)–(c)) and the F5 call form **one atomic sub-operation**:
1. If F5 returns `CONFLICT_HOLD`: the sub-operation succeeds; F2 returns `CONFLICT_HOLD` (§2.1), and the candidate rows, incident, slot event, slot projection and attempt closure all commit or roll back together with the caller's transaction.
2. If F5 returns `REJECTED_RESTORE_BARRIER` (reachable only through a faulted or drain-violating state, see above): **every write made inside the sub-operation is rolled back** — the candidate `artifact_generation` row, its `DRAFT` transition and its `artifact_parent` rows (F5 itself wrote nothing). F2 then returns `REJECTED_RESTORE_BARRIER`, result_code only, as an ordinary return value. No exception reaches the caller: not 23000, not 22023, no other relabelling.
3. Any other F5 result code is outside the accepted F5 contract (the source returns only the two above). It is **NOT VERIFIED** how an implementation should treat it, and this revision does not invent a mapping; the implementation task must carry it as an explicit open item rather than commit the candidate rows with a non-hold result.
4. Errors raised by the inserts or by F5 (for example 23505 from the payload-owner index, domain or CHECK failures, F5's own 22023/23000) are **not** part of this mechanism: they propagate unchanged under their existing taxonomy (§3.2) and abort the caller's statement as they would without this clause.

**Specification technique (one possible mechanism, not an implementation mandate).** A PL/pgSQL block with an `EXCEPTION` clause around the inserts and the F5 call; when F5 returns the barrier refusal the block raises a private sentinel condition (a SQLSTATE reserved for this purpose and raised by nothing else); the block's handler is `WHEN` that exact SQLSTATE only, sets a local flag and returns control; after the block F2 returns the P0 result row. The handler has no `OTHERS` branch and swallows no other condition. Why the writes do not survive, stated at the level the source supports:
- In PL/pgSQL a block that has an `EXCEPTION` clause is executed within a subtransaction; when an error is caught by that block, the block's changes to database state are rolled back, while local variables keep their values. This is PostgreSQL documented behavior ("Trapping Errors"); it was **not re-verified from the documentation or by execution in this task** and is therefore **NOT VERIFIED**. The slot and attempt locks were taken before the block, in the outer transaction, and are unaffected by the sub-block rollback.
- Row locks, queued deferred-constraint-trigger events and sequence/`uuidv7()` defaults evaluated inside the block: that they are discarded or irrelevant after the rollback is **NOT VERIFIED**. The deferred projection-equals-history triggers fire at COMMIT, by which time the rolled-back rows no longer exist.
- Whether the private sentinel SQLSTATE can collide with any condition raised elsewhere is **NOT VERIFIED**; the implementation must reserve a value no other function in the schema raises.

A different mechanism (for example reordering so F5's barrier test precedes the inserts) is not available because the incident foreign keys require the candidate rows to exist before F5 inserts the incident; if an implementer proposes another mechanism, it needs its own PostgreSQL-semantics evidence and independent review.

**Other writers.** F3 is unaffected: it writes nothing before its F5 call, so it returns F5's refusal unchanged (§12.5). F1 is unaffected: its F5 call occurs before any F1 write in the identity-conflict path. No F1/F4/F5/F6 contract is changed.

### 13.3 F4 (`rss.transition_artifact_attempt`, blob `6de7ef91…`)
- F4 never writes `RUNNING → SUCCEEDED`; its D-5 comment says "written only inside F3/F3R" **[S: `sql/rss_transition_artifact_attempt.sql` D-5]** — this is the F3 consumer of that reservation (§12.3).
- F2/F3 require the attempt to be `RUNNING`; the caller moves `CREATED → RUNNING` with F4 first (which also requires `p_fence_token = slot.current_fence` and slot OPEN). F4 `RUNNING → FAILED/ABORTED` remain available to close an attempt after a `REUSED_FINALIZED` (§12.4).
- F4's "replay of terminal state" does not apply to `SUCCEEDED` by F4 (not an F4 edge); F3 owns its own finalized replay (F3-4).

### 13.4 F6 (`rss.release_conflict_hold`, blob `a1b8447d…`)
F6 releases the slot hold by an audited event. F2/F3 treat a released slot as OPEN (F2-8/F3-6) but never promote a candidate left by a hold: after release, the slot has a new `OPEN` state and the aborted attempt stays closed; any later registration needs a fresh F1 attempt. The preserved candidate remains evidence and is not adoptable (F7 is not in the initial profile).

### 13.5 Idempotency table
F2/F3 write no `idempotency_record` row (scopes are `ARTIFACT_RESERVE`, `ARTIFACT_REPLACE_RESERVE` and the research creators **[S: fixture B `idempotency_record`]**). F2 replay is derived from `artifact_generation` + `artifact_parent` (§10); F3 replay from the generation/attempt states.

---

## 14. Producer / caller / consumer traceability matrix

Paths are repository-relative. "Line" is the line in the file as of the execution-start HEAD, or the section for documents.

| Identity / argument / transition | Producer | Caller | Consumer | Evidence |
|---|---|---|---|---|
| `artifact_key` | trusted canonicalizer (D2, not yet implemented) → F1 inserts slot | F1 | F2/F3 (via attempt or generation), F4, F5, F6 | `sql/rss_reserve_artifact_attempt.sql` step 6; DL-072 D2; fixture B line 214 |
| Slot, `parent_count`, `slot_state`, `current_fence` | F1 (insert/advance), F5 (`slot_state`→HOLD), F6 (→OPEN) | F1, F5, F6 | F2-3/F3-2 | `sql/rss_reserve_artifact_attempt.sql` steps 6, 12; `sql/rss_open_conflict.sql`; `sql/rss_release_conflict_hold.sql` |
| `artifact_slot_parent` rows (ordinal, role, key, digest) | F1 step 6 | F1 | F2 §6, F3-9 | `sql/rss_reserve_artifact_attempt.sql` step 6; fixture B lines 241–251 |
| Attempt (`fence_token`, `is_current`, CREATED) | F1 step 12 | F1 | F2-4/F3-2, F4, F5 | `sql/rss_reserve_artifact_attempt.sql` step 12; fixture B line 253 |
| Attempt `CREATED → RUNNING` | F4 D-9 | F4 | F2-7/F3-5 | `sql/rss_transition_artifact_attempt.sql` D-5, D-9 |
| Attempt `RUNNING → SUCCEEDED` | **F3 (new)** | F3 | F1 step 9 replay (finalized id), F3-4 | `sql/rss_transition_artifact_attempt.sql` D-5 comment; fixture B edge table `edge_allowed('attempt','RUNNING','SUCCEEDED')` |
| Attempt `RUNNING → ABORTED` (`CONFLICT_HOLD_OPENED`) | F5 | F2 (§11), F3 (§12.5) | F4 replay, F2-7 | `sql/rss_open_conflict.sql` closure block |
| Generation row (DRAFT) and first transition | **F2 (new)** | F2 | F3, F1 step 9/10, F5 FKs | fixture B lines 300–335, 398–422 |
| `artifact_parent` rows | **F2 (new)** | F2 | F3-9, outcome-evidence FKs | fixture B lines 424–437 |
| `DRAFT → FINALIZED` and projection | **F3 (new)** | F3 | F1 step 10 (`REUSED_FINALIZED`), outcome_evidence FK | `sql/rss_reserve_artifact_attempt.sql` step 10; fixture B line 336 |
| Conflict incident, slot event, `CONFLICT_HOLD` | F5 | F2, F3, F1 (identity only) | F6, F2/F3 refusals, §10.3 replay | `sql/rss_open_conflict.sql`; fixture B lines 363–395 |
| Hold release | F6 | operator | F2-8/F3-6 | `sql/rss_release_conflict_hold.sql` |
| Barrier | F9 (not implemented) | restore operator | P0 of every writer | fixture B `barrier_open` line 683 |
| Callers of F2/F3 | — | **none exist in the repository** | — | search commands and counts in the Channel B report (outside DL-072/R64/R43/R63 text, zero callers) |

---

## 15. Case matrix (for later tests; none was run)

Notation: S1/S2 = two sessions; "no-write" = no row inserted or updated in any table; "unchanged" = the named rows are byte-identical.

### 15.1 F2

| ID | Case | Expected |
|---|---|---|
| F2-P-01 | barrier open | `REJECTED_RESTORE_BARRIER`, result_code only, no-write, **no lock taken** |
| F2-P-02 | barrier open and a NULL required argument | `REJECTED_RESTORE_BARRIER` (P0 precedes argument checks) |
| F2-P-03 | barrier open and nonexistent attempt id | `REJECTED_RESTORE_BARRIER` |
| F2-A-01…08 | each §3.3 case in turn | SQLSTATE 22023, message ends with the named case, no-write, no lock held after |
| F2-A-09 | domain violation (bad `opaque_ref`) | engine error before body; not a named case; with barrier open also raises (DL-068) |
| F2-A-10 | scope interval violates the class matrix (NULL/empty/unbounded) | SQLSTATE 22023 `P_SCOPE_INTERVAL_INVALID`; no-write |
| F2-R-01 | NULL / unknown attempt id | `REJECTED_NO_SUCH_ATTEMPT`, no-write |
| F2-R-02 | wrong fence (stale) on a RUNNING attempt | `STALE_FENCE`, no-write |
| F2-R-03 | NULL fence | `STALE_FENCE` |
| F2-R-04 | attempt CREATED (not RUNNING) | `REJECTED_ATTEMPT_NOT_RUNNING` |
| F2-R-05 | attempt FAILED/ABORTED/SUCCEEDED, no generation yet | `REJECTED_ATTEMPT_NOT_RUNNING` |
| F2-R-06 | slot in `CONFLICT_HOLD`, attempt RUNNING | `REJECTED_SLOT_NOT_OPEN` |
| F2-R-07 | `cardinality` ≠ `parent_count` | `REJECTED_PARENT_MISMATCH` |
| F2-R-08 | parent id identifies no row / wrong key / wrong digest / not FINALIZED | `REJECTED_PARENT_MISMATCH` (one case each) |
| F2-R-09 | INCREMENTAL_SEGMENT or COMPOSED on `supports_incremental = false` | `REJECTED_COMPLETENESS` |
| F2-R-10 | recovery link: target absent / other slot / not QUARANTINED / quarantine without restore op / already recovered (O-4c) | `REJECTED_RECOVERY_LINK` (one case each) |
| F2-R-11 | supplied `p_format_contract_id` differs from the slot-referenced kind-contract row's `format_contract_id` (version equal) | `REJECTED_FORMAT_CONTRACT`, result_code only, no-write (S-3, DL-080; §7.3). Not testable until the S-2 (i) columns exist. |
| F2-R-11a | supplied `p_format_contract_version` differs (id equal) | `REJECTED_FORMAT_CONTRACT`, no-write (S-3). Same dependency. |
| F2-R-11b | both differ | `REJECTED_FORMAT_CONTRACT`, no-write (S-3). Same dependency. |
| F2-R-11c | both equal and every earlier check passes | F2-11 passes; processing continues with F2-12 (S-3). Same dependency. |
| F2-R-11d | (a) exact repeat of an already registered request; (b) repeat of an already registered request whose supplied format-contract pair differs from the pair stored in the registered generation | decided at F2-6 by the replay rule, before F2-11: (a) returns the current-truth result of §10.3, (b) returns `REJECTED_GENERATION_ALREADY_REGISTERED`; the pair comparison against the kind-contract row is not reached in either case (S-3 ordering, §7.3). The kind-contract row is immutable and is not changed by the test. |
| F2-R-12 | COMPOSED seam policy version differs from the slot kind's `incremental_contract_version` | `REJECTED_COMPLETENESS` |
| F2-S-01 | valid FULL, zero parents | `REGISTERED`; one DRAFT generation; one transition (seq 1, `NULL→DRAFT`); zero parent rows; attempt unchanged (RUNNING, current); slot unchanged |
| F2-S-02 | valid FULL, two parents | as S-01 plus two parent rows whose role/key/digest equal slot-parent rows 1 and 2 |
| F2-S-03 | PARTIAL registered | `REGISTERED` (DRAFT allowed); F3 later refuses |
| F2-S-04 | COMPOSED with `RECONCILED` / `MISMATCH` / `UNRESOLVED` on an incremental kind | `REGISTERED` each |
| F2-S-05 | recovery link, equal digest | `REGISTERED`, `recovers_generation_id` set |
| F2-D-01 | recovery link, different digest | `CONFLICT_HOLD`; candidate DRAFT + parents + incident (observed = candidate, reference = target) + `CONFLICT_HOLD_ENTERED` event + slot `CONFLICT_HOLD` + attempt `RUNNING→ABORTED` (`CONFLICT_HOLD_OPENED`), `is_current = false`; target unchanged |
| F2-D-02a | prior DRAFT of the same key from an earlier aborted attempt, different digest | `CONFLICT_HOLD`; reference = that DRAFT; evidence preserved as in F2-D-01 |
| F2-D-02b | prior generation with the **same** digest only | `REGISTERED`, no incident |
| F2-D-02c | several prior generations in two digest groups (one equal, one different, one earlier id with the equal digest) | `CONFLICT_HOLD`; reference = smallest id among those with a **different** digest only (DL-074, §11.2); the smaller-id equal-digest generation is not the reference |
| F2-D-02d | prior generation in each of FINALIZED / SUPERSEDED / INVALIDATED / QUARANTINED with a different digest | `CONFLICT_HOLD` each (state is not a filter) |
| F2-D-02e | O-1 is exercised only on injected or multi-attempt state; the test must state how it was built | — |
| F2-D-02f | DL-074 example: prior g1 = A, g2 = B (ids ascending), candidate digest A | `CONFLICT_HOLD`; incident reference = g2, not g1; observed = candidate; g1 and g2 unchanged |
| F2-D-03 | **Fault-injection test, outside the DL-059 drain protocol.** The barrier state is made open after F2's P0 and before the nested F5 P0, conflict path. The test deliberately violates or bypasses the drain precondition (or injects the barrier state); it is **not** a supported two-session restore schedule and must not be described or used as one. | **No exception.** F2 returns `REJECTED_RESTORE_BARRIER`, result_code only; **no** new `artifact_generation`, `artifact_generation_transition` or `artifact_parent` row; no incident, no slot event; slot still `OPEN`; attempt still `RUNNING` and current; row counts of the touched tables equal to their values before the call. How the faulted state is produced is NOT VERIFIED here (an injection hook or a deliberate bypass of the drain); the test must state which and must record that it is fault injection. |
| F2-D-03a | same injected state, non-conflict path (*D* empty) | the barrier is not consulted again after P0; `REGISTERED` (F5 not called) |
| F2-D-03b | an unrelated error inside the sub-operation (for example 23505 from the payload-owner index) | propagates unchanged with its own SQLSTATE; the sentinel handler does not catch it |
| F2-RP-01 | exact repeat after REGISTERED, with no incident observed for the generation | `REGISTERED` with attempt id, generation id and own fence token; no-write |
| F2-RP-02 | exact repeat after F3 finalized it, with no incident observed | `REGISTERED` with attempt id, generation id and own fence token; no-write |
| F2-RP-03 | exact repeat after the §11 hold (incident observed for this generation) | `CONFLICT_HOLD` with the same incident id, attempt id and generation id; no-write |
| F2-RP-04 | repeat with one field different — each of the 13 compared values and the parent array order/length | `REJECTED_GENERATION_ALREADY_REGISTERED`, no-write (one case per field) |
| F2-RP-05 | repeat with a wrong fence | `STALE_FENCE` (fence precedes replay) |
| F2-RP-06 | repeat after a later attempt advanced the slot fence, with no incident observed for this generation | `REGISTERED` with attempt id, generation id and own fence token; no-write |
| F2-RP-07 | first F2 returns `REGISTERED`, then F3 opens a conflict incident observed for that generation, then exact F2 repeat | `CONFLICT_HOLD` with that incident id, attempt id and generation id; no-write |
| F2-X-01 | two different slots, same payload locator and storage generation, non-adopting | second commit raises 23505 (O-3); first unaffected |
| F2-X-02 | S1, S2 both call F2 identically for one attempt | one inserts, the other replays (`REGISTERED`); exactly one generation |
| F2-X-03 | S1 F2 vs S2 F5 (hold) on the same slot | slot lock serializes; S2 first → F2 `REJECTED_SLOT_NOT_OPEN`; S1 first → F5 sees an OPEN slot and closes nothing further |
| F2-X-04 | S1 F2 vs S2 F4 `RUNNING→ABORTED` same attempt | slot→attempt lock order; either F2 registered then F4 aborts, or F4 first and F2 `REJECTED_ATTEMPT_NOT_RUNNING` |
| F2-X-05 | S1 F2 vs S2 F2 for two attempts of the same key (impossible while one current) | cannot occur through F1; not a case |
| F2-I-01 | missing slot / vanished attempt / key mismatch / no history / incomplete slot-parent rows | class 23, rolled back |

### 15.2 F3

| ID | Case | Expected |
|---|---|---|
| F3-P-01 | barrier open | `REJECTED_RESTORE_BARRIER`, no-write |
| F3-R-01 | NULL or unknown generation id | `REJECTED_NO_SUCH_ATTEMPT` (O-7) |
| F3-R-02 | stale/NULL fence | `STALE_FENCE` |
| F3-R-03 | attempt not RUNNING and generation not FINALIZED | `REJECTED_ATTEMPT_NOT_RUNNING` |
| F3-R-04 | slot in hold | `REJECTED_SLOT_NOT_OPEN` |
| F3-R-05 | generation already QUARANTINED/INVALIDATED/SUPERSEDED, or FINALIZED with a non-SUCCEEDED attempt | `REJECTED_GENERATION_NOT_DRAFT` |
| F3-R-06 | a parent no longer FINALIZED / count short | `REJECTED_PARENT_NOT_FINALIZED` |
| F3-R-07 | PARTIAL; COMPOSED with MISMATCH; COMPOSED with UNRESOLVED | `REJECTED_INCOMPLETE_ARTIFACT`, no-write, CHECK never raises |
| F3-S-01 | first finalization | `FINALIZED`; generation FINALIZED; transition `DRAFT→FINALIZED`; attempt `RUNNING→SUCCEEDED`, `is_current = false`; F1 replay now returns the generation id |
| F3-S-02 | exact finalized replay | `FINALIZED`, no-write, regardless of slot hold |
| F3-D-01…03 | defensive branches on injected state: same digest FINALIZED exists → `REUSED_FINALIZED`, candidate DRAFT and attempt RUNNING unchanged; different digest → `CONFLICT_HOLD` with F5 effects; injected second FINALIZED → 23505 and rollback | state construction must be stated in the test |
| F3-X-01 | S1 F3 vs S2 F3, same generation | serialized by the slot lock; second returns `FINALIZED` replay |
| F3-X-02 | S1 F3 vs S2 F4 `RUNNING→ABORTED`, same attempt | either order is valid; no half state; deferred checks pass |
| F3-X-03 | S1 F3 vs S2 F5 hold | F3 first → `FINALIZED`; hold later; F5 first → `REJECTED_SLOT_NOT_OPEN` |
| F3-X-04 | S1 F3 vs a concurrent parent-state change | parent `FOR SHARE` lock serializes; no FINALIZED child over a non-FINALIZED parent |
| F3-I-01 | vanished rows / key mismatch | class 23, rolled back |

---

## 16. Owner items and their status (R65-R3)

| ID | Question | Status |
|---|---|---|
| **O-1** | Reference generation for same-key / different-digest | **DECIDED — Option B** (DL-073); reference selector clarified by **DL-074** (smallest id among differing-digest generations only). §11.2. |
| **O-2** | Format-contract validation source | **DECIDED — Option C, conditional** (DL-073); only its temporal clause is superseded by DL-078 (S-1). Adapter-side validation and O-2 closure remain **BLOCKED** (§7.2, DL-083); the F2 pair comparison is **SPECIFIED, PROPOSED** (S-3, DL-080, §7.3). |
| **O-3** | Payload-owner index violation classification | **DECIDED** — native index 23505 propagates; no pre-check/catch. |
| **O-4a–d** | Recovery link mandatory, explicit target, single successor, restore-origin only | **DECIDED** — §9.3. |
| **O-5** | `scope_interval` rules per class | **DECIDED** — §7.1; invalid input raises 22023. |
| **O-6** | `seam_policy_version` vs the kind's `incremental_contract_version` | **DECIDED** — equality required for COMPOSED; the draft maps mismatch to existing `REJECTED_COMPLETENESS` as a derived classification. |
| **O-7** | F3 result for an unknown generation id | **DECIDED** — `REJECTED_NO_SUCH_ATTEMPT`, ordinary refusal. |
| **O-8** | F2 exact-replay response semantics | **DECIDED — current persisted truth**, not literal first-answer replay; exact replay is no-write (§10.3; DL-076). |
| **Field mapping** | `rss.op_result` field mapping for F2/F3 (§2) | **DECIDED** — DL-070 pattern; §2. |

The independent review's proposals are adopted only to the extent recorded in this R65-R3 change record and DL-075/DL-076. O-8 is decided; O-2 remains BLOCKED. CONTRACT-6 adds only the S-3 comparison (DL-080) and remains PROPOSED pending independent review.

---

## 17. What this document does not do
It authorizes no DDL, SQL parse or execution, database or Lab access, real or guarded data, loader-root or configuration change, registry or broker wiring, new object, grant or writer, rollout or Production action. It does not claim F1 is accepted, that any F2/F3 source exists, or that any behavior above has been executed.
