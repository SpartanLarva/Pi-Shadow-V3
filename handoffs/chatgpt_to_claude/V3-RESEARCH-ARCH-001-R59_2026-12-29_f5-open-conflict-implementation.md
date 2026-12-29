# V3-RESEARCH-ARCH-001-R59 — Implement F5 open_conflict and integrate it in the V3 Lab

**Task ID:** V3-RESEARCH-ARCH-001-R59
**Date issued:** 2026-12-29
**Issued by:** ChatGPT (within the Owner's explicit authorization)
**Priority:** P0

## Objective

Implement the ordinary initial-profile F5 writer `rss.open_conflict` from the Owner-approved Research State Store contract, add focused source-level tests, and integrate/test the writer against the existing persistent V3-only PostgreSQL Lab database using synthetic data. This is the first writer integration beyond F4 under the Owner's expanded authorization.

## Context

- Canonical repository: `SpartanLarva/Pi-Shadow-V3`.
- Execution-start branch: `task/V3-RESEARCH-ARCH-001-R59-f5-open-conflict-implementation`, created at commit `54edf3d3b99659770d7a065ad180d20be1a26e84` (R58-R1 state-synchronized task tip).
- Normative F4/Research State Store contract: `reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md`, blob `1f02e3888dd561fd379340296e2847f59d50dd1d`, as clarified by the Owner-accepted R55-C2-R1 under DL-060 and the two exact DDL errata under DL-061. Consult §7.4/§7.4a, the F5 catalogue entry in §7.4, F5 in §7.9, F2's conflict branch in §7.6, and the role/grant contract in §9.2.
- Relevant decisions: DL-044–DL-053, DL-058–DL-063. DL-063 confirms the common P0 ordering and authorizes staged non-production implementation/integration of sufficiently specified components using existing V3 technology.
- Existing F4 source is `sql/rss_transition_artifact_attempt.sql`, blob `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c`; its offline test is `sql/test_rss_transition_artifact_attempt.py`, blob `547b5d9d5a60b6e41da056b916ff20c8f2ce03a2`. Preserve both unchanged.
- The existing persistent V3-only PostgreSQL 18.7 Lab cluster/database was established under R58 and re-verified under R58-R1. R58-R1 reports the database name `pi_shadow_v3_f4_lab`, socket-only isolation, the cluster stopped at task end, and synthetic rows retained. Reuse this same cluster/database; do not create another cluster. R58/R58-R1 evidence limitations remain as recorded in their reports/reviews and CURRENT_STATE §20DF–§20DG.

## Scope

1. Implement only `rss.open_conflict(p_artifact_key rss.digest_bytes, p_reason rss.reason_code, p_observed_generation_id uuid, p_reference_generation_id uuid, p_private_evidence_ref rss.opaque_ref, p_close_artifact_attempt_id uuid DEFAULT NULL) RETURNS rss.op_result`.
2. Use the existing schema and roles already installed in the persistent V3 Lab database. The writer must follow the approved SECURITY DEFINER ownership, pinned `search_path`, `rss.writer_ctx = 'controlled'`, DL-053 creation order, and §9.2 EXECUTE boundary. Confirm the existing cluster's prerequisite/catalog state before creation; do not broaden any grant.
3. Add a dedicated SQL source file and focused offline source-level tests. Add a focused, reproducible Lab test harness/evidence for the F5 behaviors below, without modifying the existing R56 harness, F4 source, F4 tests, schema DDL, or prior evidence.
4. Integrate F5 into the existing persistent V3-only Lab database, run focused synthetic behavior, guard, idempotency and concurrency tests, capture actual command/output/exit evidence, and stop the same cluster after verification.
5. The common P0 rule for F1–F8 is mandatory: call `rss.barrier_open()` at the start of the function before acquiring any row lock. Do not add a second barrier check under a lock. Follow the contract's slot-first locking order and do not invent a different lock order.
6. Implement the contract's F5 behavior: create an incident with a generated public reference; append `CONFLICT_HOLD_ENTERED` with the next event sequence; set the slot to `CONFLICT_HOLD`; return the existing incident when a hold is already active; and, when requested, close a CREATED/RUNNING attempt in the same transaction with an appended ABORTED transition reason `CONFLICT_HOLD_OPENED` and `is_current = false`. Never change a generation. Enforce the incident FK rules: `CONTENT_DIGEST_MISMATCH` requires existing observed/reference generation rows; `IDENTITY_CONFLICT` requires both generation IDs NULL.
7. Test both direct F5 calls and the F2-style register-then-hold prerequisites where needed, using synthetic data only. Test barrier precedence/no writes, first hold, repeated active hold, optional closure of CREATED and RUNNING attempts, terminal-attempt non-mutation, incident FK/reason constraints, slot event sequence, no generation mutation, and concurrent calls against one slot. Where the contract does not define a behavior needed by implementation, report the exact ambiguity rather than inventing a rule.

## Restrictions

- No Production code/configuration, deployment, approval, production-affecting action, V2 resource, guarded/raw/market data, or real strategy/trading activity.
- No other writer (F1–F4, F6–F9 or R1–R9), adapter, journal, broker, worker, pipeline, schema redesign, new persistence/source-of-truth mechanism, migration or rollout.
- Do not modify the existing schema DDL or any existing F4 source/test/harness/evidence. Do not alter or clean up pre-existing Lab rows or historical evidence. Newly created synthetic evidence may remain in the database; document exactly what was added.
- Reuse only the existing R58/R58-R1 persistent V3 Lab cluster/database. No new PGDATA, cluster, database, service, systemd registration, TCP listener, package installation, host configuration, sudo/root or privileged workaround.
- If the existing cluster cannot be accessed or a required operation unexpectedly needs privilege escalation, stop before the affected write and report the exact blocker and, if relevant, the exact command and intended effect for the Owner. Do not work around it.
- Do not infer missing contract semantics. Preserve DL-044's exclusion of F1R/F3R and all other safety boundaries.
- Keep the task branch separate. Do not publish to `main`, open a PR, or change `development/v3-build`.

## Expected deliverables

- `sql/rss_open_conflict.sql` — only the F5 function source.
- `sql/test_rss_open_conflict.py` — focused offline source-level tests.
- A focused Lab harness and sanitized run-bound evidence under a new `evidence/R59/` directory, without overwriting existing evidence.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R59-REPORT.md` — Channel B report using the repository report template.
- Report all changed paths, commit SHAs, exact tests/commands and actual results, cluster identity/isolation, catalog checks, concurrency results, synthetic row/event deltas, cleanup/retention, deviations and remaining risks.

## Acceptance criteria

- F5 SQL matches the accepted contract and uses P0-before-lock ordering.
- No existing schema, F4 source/test/harness, earlier evidence, unrelated writer, role or grant is changed.
- Offline tests pass and demonstrate the intended source-level properties; they are not described as runtime proof.
- PostgreSQL successfully parses/creates the function in the existing Lab database as `rss_owner`, with correct owner/security/configuration and only the approved caller EXECUTE privilege.
- Focused synthetic Lab tests establish the listed F5 behavior, including concurrent same-slot calls, with actual evidence retained.
- Existing F4 catalog/function state remains unchanged; the same Lab cluster is stopped at the end.
- The full task diff is reviewed untruncated before commit; privacy checks are reported accurately; no unsupported hook/test/verification claims are made.
- Claude's report is available and the task branch diff is suitable for independent review. ChatGPT will independently review before changing project status.

## Required verification

1. Re-read the exact F5 contract and schema constraints/indexes that F5 touches; trace all current F5 callers described in the contract.
2. Run focused offline tests and any existing relevant offline checks; report exact commands, counts and exit codes.
3. Before Lab writes, verify the existing cluster/database identity, stopped/running state, socket-only isolation, version and DL-053 prerequisite. Do not access any other PostgreSQL service.
4. Create the function as `rss_owner` and run read-only catalog checks for owner, SECURITY DEFINER, `search_path`, `rss.writer_ctx`, and EXECUTE grants.
5. Run the focused synthetic F5 behavior/guard/concurrency tests. Capture fresh stdout/stderr/results directly from each invocation, with timestamps, exit status and hashes; do not rely on copied prior output.
6. Verify F4 source/catalog state remains unchanged, summarize synthetic row/event deltas, stop the same cluster and verify it is stopped.
7. Review the complete staged diff without truncation and run the applicable public-repository privacy scan before each commit.
