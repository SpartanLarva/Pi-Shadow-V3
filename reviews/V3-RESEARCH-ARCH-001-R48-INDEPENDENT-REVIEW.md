# V3-RESEARCH-ARCH-001-R48 — Independent review

**Reviewed commit:** `470d44455594f5c72dd906937f3b3b7b43bebd32`
**Claimed parent / execution-start HEAD:** `39e849272b73181e53d46ab62e48d6e96810afb7`
**Task branch:** `task/V3-RESEARCH-ARCH-001-R48-f4-sql-ddl-implementation`
**Review branch:** `review/V3-RESEARCH-ARCH-001-R48-independent-review`
**Verdict:** **PASS WITH LIMITATIONS**
**Review scope:** R48 SQL source, offline source-level tests, Channel B report, R47-C2 F4 contract and DL-044–DL-052. No database or runtime was accessed.

## 1. Repository and commit verification

GitHub compare from the claimed execution-start HEAD to the R48 task branch reports exactly one commit ahead and zero behind. The commit comparison lists exactly three added files and no modified or deleted files:

- `sql/rss_transition_artifact_attempt.sql` — 147 added lines
- `sql/test_rss_transition_artifact_attempt.py` — 270 added lines
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R48-REPORT.md` — 71 added lines

The reviewed commit message and report agree on scope. The `main` ref remains identical to `44d82124b77f7e29da50e5b936c2f664dfe47c6e`; `development/v3-build` remains identical to `53e63f9bfcfd5bea0061885a1238e953abba37ad`. No merge or PR was part of this review.

## 2. Contract conformance

The SQL source was read against R47-C2 §§6.2, 7.4, 7.9, 7.9a C–F, 8, 9.1–9.2 and DL-044–DL-052.

| Area | Independent review |
|---|---|
| Signature and attributes | Signature matches the R47-C2 F4 signature. PL/pgSQL, SECURITY DEFINER, pinned `search_path` and controlled writer context are present. |
| D-1 | Restore-barrier check is first and returns R1 without writes. |
| D-2 | Non-locking attempt lookup, slot lock, attempt lock/re-read and slot-key revalidation appear in the required order. No attempt-first row lock. |
| D-3 | Compares the supplied token with the attempt's own fence using `IS DISTINCT FROM`; R3. |
| D-4 | Covers SUCCEEDED, FAILED and ABORTED; uses null-safe recorded-reason comparison; R4/R5 precede edge and caller-reason validation; no write in either branch. |
| D-5 | The five ordinary F4 first-write edges are exact. No RUNNING→SUCCEEDED edge. R6 is returned for other pairs. |
| D-6 | Caller reason rules are enforced inside F4: NULL for RUNNING, EXECUTION_FAILED for FAILED, EXECUTION_ABORTED for ABORTED. No caller acceptance of F5's internal reason or deferred P-36 reason. R7. |
| D-7 / D-8 | Conflict Hold rejects only CREATED→RUNNING after reason validation (R8); closing transitions remain permitted. Defensive slot-current-fence check returns R3. |
| D-9 | One transition insert; FAILED/ABORTED clears `is_current`; R9. No internal transaction control. |

No source-level contradiction with DL-044–DL-052 was identified in the implemented D-1–D-9 sequence. The four RAISE paths are confined to integrity conditions: missing slot, attempt disappearing after the initial lookup, attempt/slot relationship mismatch, and missing attempt history. The latter two defensive cases are not separately named as result codes in the contract; raising an integrity exception is consistent with the common prologue's rule that integrity violations raise rather than return an ordinary result.

## 3. Offline test and report review

The Python test file is explicitly source-level. It strips line comments before its SQL assertions and checks the signature, function attributes, result token order, six-field result rows, D-step order, lock order, replay ordering, edge set, reason policy, Conflict Hold order, write locations and absence of selected prohibited constructs.

The report accurately distinguishes those checks from properties they do not prove. Its statements that PL/pgSQL syntax, type/name resolution, branch behavior, trigger interactions, deferred constraints, actual locking and matrix scenarios remain NOT VERIFIED are appropriate. The reported five mutation checks provide useful evidence that selected source-level tests detect those specific mutations; they do not establish semantic correctness generally.

I did not independently execute pytest, the mutation checks, privacy grep or pre-commit hook. Their reported results are therefore attributed to the execution report / Owner message, not represented here as reviewer-run checks. The empty hook output is correctly not called a pass.

## 4. Findings and limitations

### R48-L01 — MINOR: SECURITY DEFINER ownership is an integration precondition

The source sets `SECURITY DEFINER`, but PostgreSQL assigns function ownership to the role that creates it. This file does not itself execute `SET ROLE rss_owner` or alter the function owner. R47-C2 §4 establishes `SET ROLE rss_owner` in the schema-creation context and §7.4 says controlled writers are owned by `rss_owner`; the R48 source is a function fragment, not a migration or bootstrap script.

**Disposition:** not a blocker for this isolated source-artifact task, but the eventual schema integration must create the function as `rss_owner` (or otherwise explicitly establish that ownership) before it can be treated as satisfying the SECURITY DEFINER ownership boundary. The current source file does not independently prove ownership.

### R48-L02 — LIMITATION: `op_result` payload fields are an implementation choice

R47-C2's F4 result taxonomy prescribes `result_code`, while the composite type also contains `artifact_attempt_id`, `artifact_generation_id`, `fence_token`, `incident_id` and `detail_code`. R48 returns the attempt id for R3–R9 and NULL for other fields; R1/R2 return only the result code. This is explicit in the SQL header and report, and no F4 consumer was identified in the cited source trace.

**Disposition:** accepted as a documented provisional implementation choice for this isolated function. It is not an Owner decision and must not be generalized into an API-wide payload contract without evidence and the appropriate review.

### R48-L03 — LIMITATION: no parser or runtime evidence

The PL/pgSQL body was not parsed or executed. Source-text tests cannot verify grammar, domain coercion, referenced-object resolution, actual branch behavior, row-lock semantics, trigger behavior, deferred constraints or transaction effects.

**Disposition:** accepted limitation under the explicit R48 restriction against database/server/runtime use. This verdict does not certify executable SQL or operational correctness. Any future database-backed verification requires its own explicit authorization and isolated task; it must not be inferred from this PASS WITH LIMITATIONS.

### R48-L04 — MINOR: barrier prose has an inherited ordering inconsistency

R47-C2 §7.4 P0 puts the `barrier_open()` read before lock acquisition and §7.9a D-1 explicitly puts it before D-2. R48 follows that explicit F4 order. However, R47-C2 §§6.6 and 8.1 also describe the barrier as being checked under the slot lock. The candidate `barrier_open()` function is a read-only query and takes no such lock. The design separately says that stopping/draining application writers before opening the restore barrier is a procedural control because an already-in-flight writer cannot be stopped by the barrier.

**Disposition:** inherited contract wording discrepancy, not an R48 implementation deviation. R48 is not to reorder D-1 on its own. Preserve the procedural writer-stop/drain requirement and resolve the wording consistently in a later design review before relying on a claim that the barrier itself serializes with F4.

### R48-L05 — LIMITATION: D-2 does not explicitly read the `is_current` projection

R47-C2 §7.9a D-2 analysis describes re-reading the attempt's `artifact_key`, `fence_token`, `is_current` and latest transition under the slot lock. R48 re-reads `artifact_key` and `fence_token`, and reads the latest transition, but does not select `is_current`. No D-1–D-9 decision is specified to depend on that projection; the latest history state is used for the transition decision, and the deferred current-flag trigger is intended to keep the projection equal to history.

**Disposition:** non-blocking textual deviation/limitation. No new predicate is invented in this review. The field omission must remain visible for any later integration/behavioral test, especially the deferred `check_attempt_current_flag` interaction.

## 5. Final assessment

R48 is within its approved scope and the inspected source follows the explicit R47-C2 D-1–D-9 contract at the source-text level. The implementation and report are transparent about the two implementation choices and the absence of parser/runtime evidence. No correction is required before closing this bounded source-artifact task.

**PASS WITH LIMITATIONS** means only that the isolated source artifact and its offline evidence pass this independent review with the limitations above. It does **not** mean that the function is parsed, executable, integrated, tested against PostgreSQL, or approved for database/Lab/runtime/Production use. No database or Production authorization is created by this review.
