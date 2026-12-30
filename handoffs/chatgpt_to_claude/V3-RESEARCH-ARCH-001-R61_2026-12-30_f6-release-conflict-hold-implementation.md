# Channel A — R61: implement Owner-approved F6 `rss.release_conflict_hold`

**Status:** ISSUED — bounded implementation and offline verification only  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R61-f6-release-conflict-hold-implementation`  
**Base:** R60 F6 contract-clarification branch, including Owner-accepted DL-069.

## 1. Authority and exact contract

The Owner accepted the exact R60 proposal blob `6c9629560388026060eb483c7f1080778b215572`. The acceptance is recorded as **DL-069 OWNER-ACCEPTED** in `DECISION_LOG.md`.

Normative contract: `reviews/V3-RESEARCH-ARCH-001-R60-F6-RELEASE-CONFLICT-HOLD-CONTRACT-CLARIFICATION-PROPOSAL.md` as accepted by DL-069. Read it in full before implementation. Do not reinterpret it or copy obsolete/contradictory earlier draft text.

F6 result codes:
- `REJECTED_RESTORE_BARRIER`
- `REJECTED_CONFLICT_HOLD_NOT_ACTIVE`
- `CONFLICT_HOLD_RELEASED`

Result fields:
- P0: only `result_code`; all other `rss.op_result` fields NULL.
- Both non-P0 results: `incident_id = p_incident_id`; all other fields NULL.

Accepted contract also fixes D-1–D-7 order, SQLSTATE 22023 versus 23000 boundaries, slot→incident lock order, P0-before-lock, projection/history consistency checks, append-only event write and slot projection update, and the complete case/concurrency matrix. DL-063, DL-064 and DL-066 remain governing.

## 2. Scope

Implement only F6 `rss.release_conflict_hold` in the existing initial-profile source and add focused offline/source-level tests. Reuse the current schema, types, tables, constraints, roles, grants, helper functions, writer-context mechanism and existing test conventions. Inspect the actual current F4/F5 source, callers/consumers, schema DDL, R59 tests and harness to establish the right integration point; do not assume paths or duplicate an existing implementation.

No other writer (F1–F5 or F7–F8), schema object, role, grant, index, trigger, persistence mechanism, adapter, worker, pipeline or runtime component may be changed. Do not alter the accepted R50-C1 baseline, R59 history, prior evidence, or historical artifacts. No source/schema redesign.

## 3. Mandatory behavior

1. First executable statement is P0 `rss.barrier_open()`; if open, return `REJECTED_RESTORE_BARRIER` before any lock or argument semantic validation.
2. Apply only the accepted invocation-only validation and disposition allow-list; invalid caller arguments under DL-064/DL-066 raise 22023. Do not introduce a new resolution-reason allow-list.
3. Lock slot first, incident second. Missing slot, missing incident, foreign-slot incident, required ENTERED-event absence, and persisted projection/history contradictions raise class-23 integrity violation (23000). No catch-all conversion.
4. Return `REJECTED_CONFLICT_HOLD_NOT_ACTIVE` for a valid persisted incident that does not own the currently active releasable hold, including OPEN/no active hold and another incident owning the current hold.
5. On success append exactly one `CONFLICT_HOLD_RELEASED` slot event with the supplied resolution fields and next event sequence, then update the slot projection to OPEN in the same transaction. Return `CONFLICT_HOLD_RELEASED` with the accepted result fields.
6. No generation mutation, incident-row mutation, COMMIT/ROLLBACK, free-text detail, or alternate authorization path.
7. Respect PostgreSQL function-boundary behavior: ordinary type/domain input checks occur before function entry and are not bypassed.

## 4. Tests and measurements

Before changing source, identify the existing focused test command and record baseline results. Then add focused tests for at least:
- exact P0 first-statement/order and no locks/writes on barrier;
- 22023 for each named invocation-only invalid case;
- 23000 for missing slot, missing incident, foreign-slot incident, missing ENTERED event, and each projection/history contradiction;
- ordinary business refusal with exact result fields and zero writes;
- successful release with exact result fields, one append-only RELEASED event and slot OPEN projection;
- slot→incident lock order and no second barrier check;
- no generation/incident mutation and no catch-all;
- concurrent/serialized behavior where the offline harness can test it; clearly distinguish source-level assertions from runtime concurrency evidence.

Run the exact baseline command before and after the change. Report test counts and exit status; retain any new tests under existing conventions. Do not claim PostgreSQL parse/runtime/concurrency verification from static tests.

## 5. Hard exclusions — no Lab authorization in this task

This task does **not** authorize PostgreSQL parsing/execution, database access, Lab access, starting/stopping a cluster/service, modifying persistent Lab data, a new cluster/database/PGDATA, cleanup, runtime invocation, or any privileged action. R59-C2's Lab authorization was limited to F5 and does not extend to F6. DL-069 accepts the F6 contract only.

No sudo/root, package installation, system/service/host configuration, TCP listener, V2, guarded/raw/market data, rollout, deployment or Production. If a runtime/Lab check appears necessary, stop after the offline work and provide the exact proposed check and why it is necessary; await separate explicit Owner authorization. If any privileged operation unexpectedly appears necessary, stop and give the exact command and intended effect for the Owner to execute. Do not seek a workaround.

## 6. Branch and evidence discipline

- Work only on this task branch, from its exact starting HEAD.
- Before writes, inspect branch/ref and current target blobs. Never overwrite concurrent work.
- Preserve existing files/evidence. Add only the minimum F6 source/test files and one Channel B report.
- Before commit, inspect the complete staged diff, not truncated output; record exact changed paths and blob hashes.
- Do not edit `CURRENT_STATE.md`, `NEXT_ACTIONS.md` or `DECISION_LOG.md`; ChatGPT handles state synchronization after independent review.
- Report start HEAD, commit(s), parent(s), complete changed-path list, baseline/post test commands and results, test counts, evidence paths/hashes, and all limitations. Separate reported facts from independently reproducible evidence.

## 7. Acceptance criteria

R61 is ready for independent review only when:
1. F6 source matches DL-069 exactly and changes no other writer or schema contract.
2. Focused offline tests pass before and after, with baseline and post-change counts recorded.
3. The full diff is reviewed and exact changed paths/hashes are reported.
4. No Lab/DB/runtime/privileged activity occurred.
5. Channel B report is complete and candid about static-only verification.

Do not mark F6 accepted or the overall R60/R61 work complete. ChatGPT will independently review the full diff and evidence. Any Lab verification, if later shown necessary, requires a separate Owner authorization and task.
