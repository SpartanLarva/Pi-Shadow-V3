# V3-RESEARCH-ARCH-001-R59-C1 — DL-064 common writer error-taxonomy clarification

**Status: PROPOSED SUCCESSOR CLARIFICATION — NOT YET ACCEPTED AS PART OF THE COMPOSITE CONTRACT.**

DL-064 is OWNER-ACCEPTED. The exact wording of this document is PROPOSED: it awaits independent review and, if the reviewer or the Owner requires it, a separate acceptance (as DL-060 did for R55-C2-R1). It does not edit, replace or supersede the DL-058-pinned baseline or any accepted successor artifact, and nothing here is merged into them. It authorizes no SQL, database, Lab, runtime, rollout, deployment or Production activity.

**Task:** V3-RESEARCH-ARCH-001-R59-C1 (contract documentation plus offline test; no source change was found necessary)
**Date:** 2026-12-30
**Scope:** the common error and result taxonomy of the initial-profile writers F1–F8 (§7.4 item 4 and the comment above `rss.op_result`), and its application to F5 `rss.open_conflict`. It does NOT decide R59-R02 (active-hold precedence).

## 1. Baseline and decisions

| Item | Identity |
|---|---|
| Baseline (DL-058, OWNER-ACCEPTED) | `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`; preserved unchanged (checked again at this task) |
| Accepted successor clarification, §§6.6 and 8.1 (DL-060) | `reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION-R1.md`, blob `aa18e0b0ead23dc5264064fef6c0684be90bf619`; not edited |
| Accepted DDL errata (DL-061) | `reviews/V3-RESEARCH-ARCH-001-R56-C1-F4-SPEC-DDL-ERRATUM-PROPOSAL.md`, blob `7c601dc4570cbf35a7ed01d72b0acbc0cbee8d70`; not edited |
| Decision applied here | DL-064 (OWNER-ACCEPTED 2026-12-30): bounded error taxonomy |
| Related decisions kept intact | DL-044–DL-063; in particular DL-045/DL-047–DL-052 (F4 result vocabulary), DL-053 (writer context), DL-059/DL-060 (F4 barrier), DL-063 (P0 before any lock for F1–F8) |
| Origin | R59 independent review finding that R59 F5 raises `invalid_parameter_value` while §7.4 item 4 said "only integrity violations RAISE" |

Baseline line numbers below refer to blob `1f02e388…` as read for this task.

## 2. The statements this clarification touches

| Where (baseline line) | Statement | Effect of this clarification |
|---|---|---|
| §4 comment above `CREATE TYPE rss.op_result` (417–418) | "Conflict outcomes are RETURNED (so the hold and its incident COMMIT); only integrity violations and programming errors RAISE." | Replaced by the text in §3.2 |
| §7.4 P0 item 4 (1386) | "Conflict outcomes are returned (and committed); only integrity violations RAISE." | Replaced by the text in §3.1 |
| §7.4 P0 item 1 (1383) | barrier check first, returns `REJECTED_RESTORE_BARRIER`, reads only | Unchanged; restated as the first rule in §3.1 |
| §7.9 F5 text (1799) | hold, idempotent return, incident FK rule, optional attempt closure | Unchanged. The F5 text names no argument rule beyond "for `IDENTITY_CONFLICT` both ids are NULL" and the FK rule for `CONTENT_DIGEST_MISMATCH` |
| §7.9a F4 taxonomy R1–R9 | F4 returns every rejection, including a reason that is not allowed (R7), as `rss.op_result` | Unchanged (see §6) |

## 3. Proposed replacement text (the clarification itself)

### 3.1 Replacement for §7.4 P0 item 4

> 4. **Outcomes and exceptions (DL-064).** A writer reports its outcome in one of three ways.
>    (a) *Returned.* Ordinary business conflicts and refusals are returned through `rss.op_result` with the result code its contract names. A returned conflict outcome is committed by the caller's transaction where the writer's contract says so (for example the F5 hold). The restore barrier (item 1) is such an outcome: `REJECTED_RESTORE_BARRIER` is returned first, before argument validation, any lock or any write.
>    (b) *Invalid invocation argument.* A caller-supplied value, or a combination of caller-supplied values, that the writer's own contract classifies as malformed or unsupported **may** raise SQLSTATE `22023` (`invalid_parameter_value`). The writer's contract names each such case; a writer does not raise `22023` for a case its contract does not name. The classification is for values whose invalidity follows from the invocation arguments alone. A refusal that depends on persisted state is a business outcome (item (a)).
>    (c) *Integrity violation.* A persisted-data integrity violation, including a missing or foreign persisted entity where the writer's contract defines the integrity violation, raises the appropriate SQLSTATE of class 23 (for example `23000` `integrity_constraint_violation`, or the class-23 code PostgreSQL itself assigns to a violated key or check).
>    A raised exception rolls back the caller's transaction (fail-closed). No writer converts, swallows or relabels an unrelated SQL error, and none uses a catch-all exception handler (`WHEN OTHERS` or equivalent). Unexpected implementation or runtime failures keep the SQLSTATE PostgreSQL assigns. No new result code and no change to `rss.op_result` follows from this item.

### 3.2 Replacement for the comment above `rss.op_result` (§4)

> -- Result of every controlled writer. Ordinary business conflicts and refusals are RETURNED (so a hold and its incident COMMIT). The common restore-barrier check is first and returns REJECTED_RESTORE_BARRIER. Only the bounded exceptions of section 7.4 item 4 RAISE: an invalid invocation argument named by the writer's contract (SQLSTATE 22023), a persisted-data integrity violation (class 23), and unexpected runtime errors with the SQLSTATE PostgreSQL assigns.

### 3.3 Exact SQLSTATE values used

| Condition name | SQLSTATE | Use under this clarification |
|---|---|---|
| `invalid_parameter_value` | `22023` | invalid invocation argument named by the writer's contract (item (b)) |
| `integrity_constraint_violation` | `23000` | persisted-data integrity violation raised by the writer itself (item (c)) |
| other class-23 conditions (for example `foreign_key_violation` `23503`, `unique_violation` `23505`, `check_violation` `23514`) | as assigned by PostgreSQL | raised by the database itself when a writer's insert violates a declared constraint; not relabelled |
| `insufficient_privilege` | `42501` | unchanged: the existing projection guard (baseline §7.1) |

## 4. What this clarification does not do

1. It does not add an exception path other than those of §3.1, and it adds no `WHEN OTHERS` or other catch-all conversion.
2. It does not use `22023` for a persisted-state integrity fault or for a normal business conflict.
3. It does not add or change a result code and does not change the shape of `rss.op_result`.
4. It does not change the P0 position: `rss.barrier_open()` stays first at function entry, before argument validation, before any row lock and before any write; there is no second check (DL-059, DL-063).
5. It does not change the lock order (slot, attempt, generations ascending by id, barrier rows).
6. It does not require any existing writer to start raising `22023`; item (b) is permissive ("may") and only for cases a writer's contract names.
7. It does not decide R59-R02 (see §7).

## 5. Application to F5 `rss.open_conflict` (as read in the R59 source, blob `91b5a4f3ec0cd9536b3eb296f7d7136cfe05d5f7`)

| # | F5 statement raising an exception | Class under §3.1 | SQLSTATE in the source | Conforms |
|---|---|---|---|---|
| 1 | `p_reason` is not `IDENTITY_CONFLICT` or `CONTENT_DIGEST_MISMATCH` (including NULL) | (b) invalid argument: unsupported value | `invalid_parameter_value` (22023) | YES |
| 2 | `IDENTITY_CONFLICT` with a non-NULL generation id | (b) invalid argument: parameter combination (the F5 text says both ids are NULL for this reason) | `invalid_parameter_value` (22023) | YES |
| 3 | `CONTENT_DIGEST_MISMATCH` with a NULL generation id | (b) invalid argument: parameter combination (the incident CHECK needs both ids) | `invalid_parameter_value` (22023) | YES |
| 4 | the slot does not exist | see §5.1 | `integrity_constraint_violation` (23000) | CLASSIFICATION NOT DECIDED BY DL-064 (kept as in R59) |
| 5 | the attempt to close does not exist | see §5.1 | `integrity_constraint_violation` (23000) | CLASSIFICATION NOT DECIDED BY DL-064 (kept as in R59) |
| 6 | the attempt to close belongs to another slot | see §5.1 | `integrity_constraint_violation` (23000) | CLASSIFICATION NOT DECIDED BY DL-064 (kept as in R59) |
| 7 | the attempt to close has no transition history | (c) persisted-data integrity violation | `integrity_constraint_violation` (23000) | YES |
| 8 | the slot is in `CONFLICT_HOLD` without an ENTERED event as its latest event | (c) persisted-data integrity violation | `integrity_constraint_violation` (23000) | YES |
| 9 | the incident insert violates a declared FK or CHECK (nonexistent generation ids, ids of another slot) | (c), raised by PostgreSQL | `23503` / `23514` as assigned by PostgreSQL, not caught | YES |

F5 has no exception handler, no `WHEN OTHERS`, no numeric SQLSTATE literal, and returns the barrier result before every RAISE. Rows 1–3 already used `22023` at R59; no source correction was required by this clarification.

### 5.1 Open point of classification, not decided here (R59-C1-O01)

Rows 4–6 concern a caller-supplied identifier (`p_artifact_key`, `p_close_artifact_attempt_id`) that names no persisted entity, or a foreign one. DL-064 states that its invalid-argument category "does not cover ... missing/foreign persisted entities where the contract defines an integrity violation", but the F5 text (baseline 1799) does not define these three cases as integrity violations or as anything else. Two readings are possible: class (c) as in the R59 source, or a business outcome that needs a result code the contract does not have. A new result code is outside this task. The R59 behavior (class 23) is kept unchanged and is marked OPEN for independent review and, if the reviewer judges it material, an Owner decision. This clarification neither endorses nor rejects it.

## 6. Trace of existing F1–F8 behavior (checked for contradictions)

| Writer | Existing contract position | Contradicted by §3.1? |
|---|---|---|
| F1 | rejections returned as results (for example `REJECTED_KIND_CONTRACT`, `REJECTED_PARENT_NOT_FINALIZED`, `REJECTED_SPEC_MISMATCH`, `REJECTED_KEY_DIGEST_MISMATCH`, `REJECTED_CONFLICT_HOLD`); no argument-RAISE text | no; any F1 invalid-argument case must be named by F1's own task before it may raise `22023` |
| F2 | rejections returned (for example `REJECTED_PARENT_MISMATCH`, `REJECTED_RECOVERY_LINK`); conflict branch returns `CONFLICT_HOLD` and commits (register-then-hold) | no |
| F3 | rejections returned (`REJECTED_USE_REPLACEMENT_PATH`); conflict branch returns `CONFLICT_HOLD` | no |
| F4 | accepted R1–R9 vocabulary (DL-048); a reason that is not allowed returns `REJECTED_REASON_NOT_ALLOWED` (R7, DL-047/DL-051/DL-052); an unknown attempt id returns a result; barrier first (D-1) | no. Item (b) is permissive; F4's accepted result-code behavior, source and tests are unchanged and F4 does not start raising `22023` |
| F5 | §5 above | no |
| F6, F8 | preconditions listed in the writer text; no argument-RAISE text | no |
| F7 | rejections and `CONFLICT_HOLD`; no argument-RAISE text | no |
| F1R, F3R | excluded from the initial profile (DL-044) | not applicable |

Result: the clarification is common and permissive. It does not contradict an accepted F1–F8 text. Whether another writer has any case that item (b) should cover is for that writer's own task; none is asserted here.

## 7. R59-R02 remains OPEN and unchanged

R59-R02 asks whether active-hold detection precedes validation of new incident-only arguments (reason, generation ids, evidence reference) in F5. This clarification does not answer it. The R59 source validates those arguments after the barrier check and before the slot lock, also when a hold is already active, and returns the existing incident without looking at them otherwise; that order is untouched. Nothing in §3 or §5 should be read as approving or rejecting that order.

## 8. Traceability

| Requirement | Where |
|---|---|
| DL-064 point 1 (invalid argument may raise 22023) | §3.1 (b), §3.3, §5 rows 1–3 |
| DL-064 point 2 (integrity → class 23) | §3.1 (c), §5 rows 7–9 |
| DL-064 point 3 (business conflicts returned) | §3.1 (a) |
| DL-064 point 4 / DL-063 (P0 first) | §3.1 (a), §4 item 4 |
| DL-064 point 5 (no arbitrary exceptions) | §3.1 last paragraph, §4 items 1–2 |
| No contradiction with DL-044–DL-063 | §6 and §1 |
| R59-R02 unresolved | §7 |

## 9. Status vocabulary

- This clarification: PROPOSED; independent review and any required Owner acceptance: NOT VERIFIED.
- F5 `22023` paths (rows 1–3): VERIFIED against the R59 source by the new offline test `sql/test_rss_open_conflict_c1.py`; runtime behavior of those paths was already observed in R59 (B10a–B10f) and was not re-run.
- Rows 4–6 classification: OPEN (R59-C1-O01).
- R59-R02: OPEN.
- F5 as a whole: NOT ACCEPTED; not a settled dependency.
