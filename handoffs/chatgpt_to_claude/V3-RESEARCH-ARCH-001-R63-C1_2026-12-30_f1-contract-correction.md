# V3-RESEARCH-ARCH-001-R63-C1 — Correct F1 to the Owner-approved API contract

**Task ID:** V3-RESEARCH-ARCH-001-R63-C1  
**Date issued:** 2026-12-30  
**Issued by:** ChatGPT (architectural integrator)  
**Priority:** P0  
**Branch:** `task/V3-RESEARCH-ARCH-001-R63-C1-f1-contract-correction`  
**Base:** current R63 task branch after DL-070 and independent-review/state updates.

## Objective

Correct only the existing F1 `rss.reserve_artifact_attempt` implementation, its focused tests and Lab harness/evidence so the implementation conforms to the Owner-approved API contract in DL-070 and the independent review R63-IR-01/R63-IR-03. Re-run the same offline and Lab measurements against the existing persistent V3-only PostgreSQL 18.7 Lab database using synthetic data. Do not start F2/F3 or broaden the architecture.

## Authority

- **DL-070** is the Owner-approved F1 public API contract for this correction. Read its exact entry in `DECISION_LOG.md`; do not reinterpret or broaden it.
- DL-063: P0 `rss.barrier_open()` is the first function-entry check before any row lock; no second under-lock check.
- DL-064/DL-066: named invocation-only invalid arguments raise 22023; each case must be named; no generic exception conversion.
- DL-034 / R18: logical artifact identity, parent lineage and digest requirements.
- DL-036 / R20: publication/idempotency/reuse and transaction behavior.
- DL-040: requester research-execution attempt and SPEC binding.
- DL-044: initial-profile replacement/supersession is excluded; no takeover/reassignment.
- DL-053: writer-context bootstrap already exists on the existing Lab cluster.
- DL-065/DL-067/DL-068: existing F5 persisted-entity and active-hold rules; F1 must preserve its existing F5 integration.
- R63 independent review: `reviews/V3-RESEARCH-ARCH-001-R63-INDEPENDENT-REVIEW.md`, especially R63-IR-01 and R63-IR-03.
- Existing R63 source commit: `67ba94885cff9ec800ba2163052921a6dc5c879d`; existing R63 task/evidence commit: `d690198c7eadb6a17ff7f12a9a1ae63f99f4d2d3`.

## Required changes

### 1. Explicit parent-input validation and SQLSTATE 22023

Keep P0 as the first executable statement. Only after P0, validate `p_parents` explicitly before any persistent write or slot lock.

Accepted parent-input contract:
- `p_parents` must be a JSON array; an empty array is valid.
- Every element must be an object containing exactly three text fields: `role`, `parent_artifact_key`, `parent_content_digest`.
- Both key/digest values must each be exactly 64 lowercase hexadecimal characters.
- NULL, a non-array value, a non-object element, missing/extra fields, non-text field values, invalid role text or invalid hex values are named invocation-only invalid arguments and must raise SQLSTATE `22023`.
- A parent that is syntactically valid but has no persisted FINALIZED generation with the exact identity remains the existing business result `REJECTED_PARENT_NOT_FINALIZED`, not 22023.
- Do not use `WHEN OTHERS`, do not catch/relabel unrelated SQL errors, and do not change class-23 behavior for persisted integrity/unique violations.

Use explicit validation that cannot leak the currently observed native 22023/22004 errors. Keep the error cases and validation order clear in source comments and the tests.

### 2. Idempotency mismatch must not leave a new slot

For a new artifact key:
1. Preserve P0 and the current key/kind/requester/SPEC checks.
2. Validate the parent JSON shape and, where required for a new slot, validate that the referenced parents are finalized.
3. Before inserting a new publication slot or slot-parent rows, look up the `ARTIFACT_RESERVE` idempotency key.
4. If the key exists with different canonical request bytes, return `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST` with only `result_code`; do not create a slot, slot-parent rows, attempt, idempotency row or hold.
5. If the key exists with identical canonical bytes, preserve the recorded-result replay semantics in DL-070.
6. If no idempotency row exists, proceed with the slot insert/lock and existing identity/hold/reuse/attach/new-attempt behavior.

For an already-existing slot, preserve the established order and precedence: lock and compare the stored identity first; an identity mismatch invokes F5 and returns `CONFLICT_HOLD`; an active hold refuses before idempotency handling. Do not weaken F5 integration or hold precedence.

Preserve the unique idempotency constraint as the concurrency authority. A concurrent same-key/different-request race may still result in a class-23 unique violation for the losing transaction; verify the losing transaction rolls back its writes. Do not add a new lock, table, index, helper, registry or persistence mechanism.

### 3. Exact result contract

Conform exactly to DL-070:
- Accepted result-code set: `REJECTED_RESTORE_BARRIER`, `REJECTED_KEY_DIGEST_MISMATCH`, `REJECTED_KIND_CONTRACT`, `REJECTED_SPEC_MISMATCH`, `REJECTED_PARENT_NOT_FINALIZED`, `REJECTED_CONFLICT_HOLD`, `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST`, `REUSED_FINALIZED`, `ATTACHED_TO_ACTIVE`, `RESERVED`, `CONFLICT_HOLD`.
- Ordinary refusals return only `result_code`.
- `CONFLICT_HOLD` additionally returns `incident_id`.
- `REUSED_FINALIZED` returns `artifact_generation_id`.
- `RESERVED` and `ATTACHED_TO_ACTIVE` return `artifact_attempt_id` and `fence_token`.
- Replay preserves the originally recorded result; if its attempt has since finalized, it also returns that attempt's finalized generation ID.
- `detail_code` remains NULL.

Do not change function signature, domains, schema, tables, indexes, constraints, triggers, helper functions, F4/F5/F6, or role/grant scope.

### 4. Tests and measurements

- Before editing, verify branch HEAD and exact source/test blobs; preserve them in the report.
- Run the same offline suite used in R63. Baseline on R63 was 103 passed (including the 26 F1 tests). Record the actual pre-correction baseline on this branch and then repeat the exact suite after the change.
- Add focused tests for every named 22023 input shape and verify no persistent writes. Test P0 precedence over malformed parent inputs.
- Add tests for exact parent JSON shape/field count/types and lowercase 64-character hex validation.
- Add a sequential idempotency-mismatch test for a new artifact key and assert zero delta in slot, slot-parent, attempt, transition, idempotency and incident rows.
- Preserve tests for same-key/same-request replay, different-key/same-request convergence, existing-slot identity conflict, active hold, finalized reuse, active attach, new attempt/fence, and F5 interaction.
- Preserve the concurrent same-key race test and assert the losing transaction's slot/attempt/idempotency writes do not commit.
- Add/adjust mutation checks so removing any input validation or moving idempotency lookup after new-slot insertion is detected.

## Lab scope and restrictions

R63 already authorizes this bounded non-production F1 integration on the **existing persistent V3-only PostgreSQL 18.7 Lab cluster/database** `pi_shadow_v3_f4_lab`, socket-only, synthetic data. This task inherits that exact scope and does not authorize any additional Lab resource.

Before any Lab write, verify the exact existing cluster/database, role, F1 function signature/owner/configuration/ACL and current relevant catalog state. Do not assume the previous cluster-stop statement proves the current target. Install/replace only F1 as `rss_owner`, and apply only its existing F1-specific ACL if required. Do not touch F4/F5/F6, schema or other objects.

Use fresh unique synthetic keys. Preserve all existing Lab data, including the R62 contradictory synthetic fixture; no cleanup, DELETE, TRUNCATE, reset, repair, database recreation, new cluster/database/PGDATA or history rewrite. Do not rerun broad harness cases that would mutate unrelated fixtures unless the harness is explicitly confirmed safe and uses fresh isolated identities. The same F1-specific Lab harness/measurements should be repeated and results recorded.

No sudo/root, privileged workaround, package installation, system/service/host configuration, systemd registration or TCP listener. If privileged action is unexpectedly required, stop and provide the exact command and intended effect for the Owner; do not execute it.

No V2 access/change; no guarded/raw/market data or credentials; no rollout, deployment or Production activity.

## Deliverables

1. Corrected `sql/rss_reserve_artifact_attempt.sql`.
2. Corrected/new focused F1 offline tests.
3. Corrected F1-specific Lab harness as needed, without modifying existing R56/R59/R62 harnesses.
4. Sanitized evidence with clear distinction between raw captures and transcriptions, including hashes, exact command/results, catalog/ACL delta, row-delta assertions, and final cluster state.
5. Channel B report with:
   - actual start HEAD and exact changed paths;
   - pre/post offline test results using the same command;
   - mutation results;
   - Lab results and evidence limitations;
   - explicit traceability to DL-070 and DL-063–DL-068;
   - any deviation or remaining risk.
6. Do not update `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ChatGPT will independently review and synchronize state.

## Acceptance criteria

- P0 remains first.
- Every DL-070 named malformed parent input raises 22023 explicitly before writes; valid but nonexistent/non-finalized parent remains an ordinary business result.
- Sequential mismatch on a new artifact key creates no slot or parent rows.
- Existing-slot identity conflict and active-hold precedence remain unchanged.
- All result codes/fields match DL-070 exactly.
- Offline suite and Lab harness pass, with any NOT EXERCISED/OBSERVED cases accurately explained.
- No out-of-scope paths or objects changed.
- Independent review is required before F1 acceptance or F2/F3 work.
