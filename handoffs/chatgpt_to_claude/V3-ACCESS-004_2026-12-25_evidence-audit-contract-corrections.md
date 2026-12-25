# V3-ACCESS-004 — evidence and audit contract corrections

**Task ID:** V3-ACCESS-004  
**Date:** 2026-12-25  
**Status:** OPEN — DESIGN ONLY  
**Base:** V3-ACCESS-003 independent review commit 06468b45adab96451e77204aaefb008de0767867  
**Authority:** DL-043; preserve all Owner-reserved questions  
**Execution:** Claude (append-only design correction and Channel B report); ChatGPT (independent review)

## 1. Objective

Correct the evidence/audit contract in V3-ACCESS-003 Draft 01 in response to independent findings R3-01 through R3-04.

Draft 01 and its report are historical evidence. Do not edit or overwrite them. Produce an append-only Draft 02 and a new Channel B report. This is a design-only correction, not implementation authorization.

## 2. Required inputs

Read the V3-ACCESS-003 independent review, Draft 01, its Channel B report, DL-043, DL-017, DL-018, current Ledger v3 / Ledger store / loader source at the reviewed task commit, and the relevant NEXT_ACTIONS.md / CURRENT_STATE.md sections.

Do not reopen or weaken DL-043.

## 3. Required corrections

### 3.1 R3-01 — request-bound exposure evidence and crash window

Independently trace the exact exposure lifecycle and every relevant use of claim_exposed, uncovered, Ledger.expose, and replay. Confirm and document that current coalescing is keyed only by claim and interval, while exposure records carry source/op/symbol.

The current Draft 01 sequence calls Ledger.expose once per symbol but claims the surviving Ledger exposure is evidence if the Broker exits between data read and audit. This is not established: subsequent symbol/source/op exposures for an already-covered claim interval can produce no new envelope, and the audit is written only after the data read.

Produce a precise state/evidence table for these boundaries:

1. request accepted;
2. identity and claim authorization complete;
3. durable evidence written;
4. data read begins;
5. data read completes;
6. audit outcome written;
7. Broker exits or request is retried at each boundary.

Evaluate only mechanisms grounded in existing repository capabilities. At minimum compare:

- changing exposure coalescing to preserve source/op/symbol identity using the existing exposure fields (including backward replay and index rebuild implications);
- a request-bound durable intent/completion sequence using existing Ledger and/or access-log mechanisms;
- a deliberately weaker, explicitly stated best-effort audit guarantee if exact crash-safe evidence cannot be achieved without a separately approved persistence/lineage change.

Do not silently choose a new event type, record schema, persistence store, registry, journal, or source-of-truth owner. If a valid design requires any such change, state the gap and the exact Owner decision needed. Preserve append-only history and replay compatibility. Never claim that an authorization/exposure record proves a read completed unless the evidence protocol proves that distinction.

### 3.2 R3-02 — audit delivery, crash, and retry semantics

Correct the unconditional “exactly one audit record per request” claim unless the design proves it.

Specify:
- request identity/idempotency scope;
- when an audit record becomes durable relative to authorization, exposure and data access;
- how partial/failed reads and process crashes are represented;
- what happens on retry after an uncertain outcome;
- duplicate suppression or the absence of such a guarantee;
- append atomicity, locking and fsync/durability assumptions for the existing access log;
- whether the guarantee is exactly-once, at-most-once, at-least-once, or best-effort, and the evidence supporting that label.

Do not claim transactional atomicity across the Ledger and access log. Do not add a new persistence store. If no honest exactly-once protocol exists with current capabilities, say so and narrow the guarantee rather than inventing one.

### 3.3 R3-03 — enforcement preconditions

Elevate these to explicit mandatory pre-cutover gates:

- experiment/client processes cannot read the guarded data roots directly;
- only the Broker identity has read access to the relevant data roots;
- experiment units cannot delegate or otherwise escape the cgroup identity boundary;
- service UID and unit identity are sufficiently isolated;
- the Broker cannot be bypassed by an alternate loader/import path or direct file access.

Do a bounded source trace of direct read/write paths for the four relevant data roots and the active loader callers. Do not expand into a repository-wide audit. Distinguish source-visible paths from actual OS permissions, which remain NOT VERIFIED without an authorized host review.

No cutover may occur until the OS-level gates are independently verified. A Unix socket API alone is not enforcement.

### 3.4 R3-04 — launch-record producer

Specify the minimum contract and trust boundary for producing Ledger launch records, or explicitly mark Broker implementation blocked pending a separate launch-writer design.

The producer must not accept client-asserted experiment, unit, InvocationID, PID, role or trusted time. Explain how its trusted inputs are established, how it binds the active unit instance to the registered experiment, how it avoids duplicate/stale launch records, and how its writes preserve the existing Ledger state machine, lease and append-only rules.

Do not implement the producer and do not assume one exists. If the correct producer depends on a launch/supervisor component not present in the tracked source, identify it as NOT FOUND and leave implementation blocked.

## 4. Owner-reserved questions — MUST REMAIN OPEN

- **O-4:** whether the new Broker path requires a fresh Ledger claim for periods before legacy GUARD_FROM=2026-08.
- **O-5:** how the two download workflows are authorized when network acquisition is not one of READ/LIST/METADATA.

Do not infer either answer, map download to READ or METADATA, or migrate those callers. Preserve their current OPEN status and explicitly state that implementation/cutover for those paths is blocked pending Owner disposition.

Do not treat O-4/O-5 as resolved by DL-043.

## 5. Deliverables

Create exactly two new files:

1. architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_02.md — append-only corrected design based on Draft 01, labelled PROPOSED — NOT IMPLEMENTED and NOT APPROVED AS AN IMPLEMENTATION. Include a change note and retain all unresolved points without silently deciding them.
2. handoffs/claude_to_chatgpt/V3-ACCESS-004-REPORT.md — Channel B report with exact source refs/commit, changed paths, bounded direct-read search scope, findings, deviations and next action.

No other paths may change in this task branch.

## 6. Restrictions

- No source-code, test, configuration, registry, data or decision-log changes.
- No tests, scripts, benchmarks, simulations or test-plan execution.
- No real registry, market data, guarded/holdout data or user/account data access.
- No external retrieval or network research.
- No host, process, systemd runtime, filesystem permission inspection, Lab, database, PostgreSQL, exchange, Production or deployment activity.
- No Broker, launch writer, loader migration, policy wiring or cutover implementation.
- No new persistence, registry, ledger, journal, audit store, or source-of-truth mechanism.
- Do not change DL-043, DL-017, DL-018 or any Owner-reserved decision.
- Preserve Draft 01, all prior reports/reviews, source and historical evidence.
- Review the complete diff; exactly two new deliverable paths.

## 7. Acceptance criteria

1. The draft correctly explains claim+interval exposure coalescing and its consequences for multiple symbols, sources and operations.
2. It no longer claims interval-level exposure proves the exact request or a completed read.
3. Crash boundaries before/after exposure, data read and audit append are explicit.
4. Audit guarantees are accurately labelled and supported; exactly-once is not claimed without a real mechanism.
5. The existing access-log durability, locking, atomicity and retry assumptions are explicit or marked NOT VERIFIED.
6. Broker-exclusive filesystem access and process/cgroup identity isolation are mandatory pre-cutover gates, not assumed properties.
7. The bounded direct-read inventory is scoped to the four relevant roots and active callers; source-visible access is distinguished from runtime permissions.
8. The launch-record producer is either specified as a separate trusted contract or explicitly blocks Broker implementation; no client-supplied identity is trusted.
9. O-4 and O-5 remain unresolved Owner-reserved questions; no download operation is silently mapped.
10. No new persistence, record schema, event type, registry, or source-of-truth owner is introduced without explicitly identifying the required Owner decision.
11. Draft 02 remains proposed and no implementation/access authorization is implied.
12. Complete diff contains exactly the two deliverables and no existing-file modifications.

## 8. Required status

Use COMPLETE only if every acceptance criterion is met. Otherwise use COMPLETE WITH DEVIATIONS, PARTIAL or BLOCKED and explain precisely. Task completion does not authorize implementation, guarded-data reads, host access, or cutover.
