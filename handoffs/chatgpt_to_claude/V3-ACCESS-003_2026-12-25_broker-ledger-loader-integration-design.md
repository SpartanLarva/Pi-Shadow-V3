# V3-ACCESS-003 — Broker / Ledger v3 / loader integration design

**Task ID:** V3-ACCESS-003  
**Date:** 2026-12-25  
**Status:** OPEN — DESIGN ONLY  
**Authority:** Owner-accepted [DL-043](../../DECISION_LOG.md)  
**Execution:** Claude (source-traced design and Channel B report); ChatGPT (independent review)

## 1. Objective

Produce a bounded, source-traced design for the smallest safe integration of the Owner-approved Broker → Ledger v3 → loader authorization path for new guarded V3 confirmation reads.

This is a design task only. It must translate DL-043 into an implementable contract, identify the minimal required source changes and synthetic verification plan, and expose any unresolved technical ambiguity before code is changed.

## 2. Authoritative context

Read and apply:

- [DL-043](../../DECISION_LOG.md) — Owner-approved authorization model.
- [V3-ACCESS-001 report](../claude_to_chatgpt/V3-ACCESS-001-REPORT.md) and [independent review](../../reviews/V3-ACCESS-001-INDEPENDENT-REVIEW.md).
- [R15 vertical-slice readiness](../../reviews/V3-RESEARCH-ARCH-001-R15-VERTICAL-SLICE-READINESS.md).
- Current source at the task execution-start commit: `data_contract/loader.py`, `ledger_v3.py`, `ledger_store.py`, `registry_contract.py`, `access_policy.py`, `observation_territory.py`, and the directly relevant tests/callers.
- [PISHADOW_V3.md §6](../../PISHADOW_V3.md) and the project operating rules.

DL-043 is authoritative. Do not reopen or weaken its decisions. Do not treat this task as approval of a concrete implementation, real data access, runtime integration or deployment.

## 3. Required design questions

### 3.1 Trusted process identity and launch binding

Specify the complete trust chain:

1. Broker receives a request over the proposed local IPC boundary.
2. Broker obtains peer PID/UID/GID from OS-backed Unix-socket credentials (`SO_PEERCRED`); no client-supplied identity fields are accepted.
3. Broker independently establishes that the peer belongs to the expected active systemd unit/cgroup instance and obtains its InvocationID.
4. Broker addresses process-lifetime races, PID reuse and time-of-check/time-of-use changes. Identify the exact OS/systemd evidence and the smallest viable mechanism; distinguish proven properties from assumptions.
5. Broker calls the Ledger v3 launch lookup using the OS-attested unit and InvocationID. The experiment identity must come only from the matching active Ledger launch, not from the request.
6. Explain what happens on missing, stale, conflicting or unverifiable identity: explicit fail-closed denial before any data read.

Do not inspect a live host or systemd runtime. This is a source/design review only.

### 3.2 Claim selection and Ledger v3 enforcement

The client must not choose its own `claim_id`, role, experiment, component or trusted clock.

Specify how the Broker selects the claim bound to the active launch using the request's source, operation, symbol set and interval:

- Exactly one applicable claim is required.
- Zero applicable claims or more than one applicable claim must deny; do not silently prefer the first/last claim.
- The role is read from the selected Ledger claim, never asserted by the client.
- Explain how this can use the current `find_launch()` and `resolve_claim()` APIs without making a client-provided claim ID authoritative.

Inspect and explicitly address two current source-level gaps:

- `ledger_v3._access()` currently checks source, operation, optional symbol and interval, but does not compare the request purpose with the grant's stored purpose. Specify the smallest change that makes purpose an exact authorization predicate. The request purpose must match the selected grant exactly; free-text `what` descriptions are not authorization purposes.
- `ledger_v3._access()` currently skips the symbol-membership test when `symbol is None`. Specify how LIST/METADATA and multi-symbol requests are authorized without turning `None` into a wildcard. Every symbol that can be enumerated, inspected or read must be covered by the grant and the observation territory. If the full symbol set cannot be established and checked before access, deny.

Do not alter the Ledger's existing claim lifecycle, spent/reusable role semantics, exposure lineage, or append-only guarantees.

### 3.3 Loader source and operation mapping

Trace the current loader functions and their actual direct callers. Produce a complete mapping table with at least:

| Loader entry point | Ledger source | Operation / mapping rule |
|---|---|---|
| `load` | `vision_5m` | READ |
| `load_funding` | `vision_funding` | READ |
| `load_premium` | `vision_premium` | READ |
| `load_quotes` | `quotes_1m` | READ |
| `check_funding_months` | `vision_funding` | Operation must reflect the actual guarded action |
| `check_premium_months` | `vision_premium` | Operation must reflect the actual guarded action |
| `check_quotes_days` | `quotes_1m` | Operation must reflect the actual guarded action |

For the three `check_*` entry points, distinguish LIST (listing), METADATA (metadata/statistics), and READ (actual data retrieval) from the real caller action. Do not infer the operation from the free-text `what` parameter or a log label. If one existing helper conflates different actions, propose the smallest explicit API distinction.

State clearly how role and purpose are supplied/derived:

- Role: uniquely selected active Ledger claim.
- Purpose: exact value bound to that claim's source grant and checked during authorization; it is not a free-form caller override.
- Component and experiment: derived through OS-attested identity and the matching active Ledger launch.

### 3.4 Territory and data-read ordering

Preserve the non-negotiable invariant:

`loaded_symbols ⊆ get_observation_territory()`

- `get_observation_territory()` remains the sole authority.
- Territory validation remains unconditional and precedes any file open/read.
- Every symbol enumerated by LIST/METADATA and every symbol read must be validated against both territory and the selected Ledger grant.
- No data-file access occurs before the Broker returns an allow decision.
- All failures, malformed requests, policy exceptions and ambiguous identity/claim outcomes fail closed and produce the existing appropriate denial/audit evidence exactly once. Reuse existing logging/ledger capabilities; do not create a new registry, ledger, log store or authorization layer.

The existing manually locked quote period (from 2026-12-05) remains locked. Do not propose opening it.

### 3.5 Legacy and cutover behavior

- Legacy hypothesis records remain unchanged historical evidence and never grant permission in the new Broker/Ledger v3 path.
- No automatic legacy-to-v3 conversion.
- No fallback to legacy authorization after cutover.
- New guarded authorization requires a fresh explicit Ledger v3 registration and valid launch/claims.
- Clearly separate the future cutover behavior from the current tracked source: this task must not claim that the existing legacy loader path has already been disabled or replaced.
- Do not wire Phase 1A `access_policy.decide()` / `registry/v2` as a parallel authorization authority. The Phase 1A `attest()` helper is not a trusted boundary.

## 4. Deliverables

Create exactly:

1. `architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_01.md` — a source-traced design draft, clearly labelled **PROPOSED — NOT IMPLEMENTED** and **NOT APPROVED AS AN IMPLEMENTATION**. DL-043's logical decisions are accepted; physical/API choices and the implementation plan must be identified as design details, not misreported as additional Owner decisions.
2. `handoffs/claude_to_chatgpt/V3-ACCESS-003-REPORT.md` — Channel B report using the repository template, including actual source refs/commit, changed paths, bounded searches, exact findings, limitations and recommended next action.

No other paths may change.

## 5. Restrictions

- No source-code, test, configuration, registry, data or decision-log changes.
- No tests, scripts, benchmarks or simulations.
- No access to real registry contents, market data, guarded/holdout data or user/account data.
- No external retrieval or network research.
- No Lab, host, systemd runtime, process, filesystem, database, PostgreSQL, exchange, Production or deployment activity.
- No policy wiring, Broker implementation, loader migration or cutover.
- No change to DL-043, DL-017, DL-018 or any other accepted decision.
- No new persistence, registry, ledger, logging store or parallel handoff mechanism.
- Preserve historical evidence and all existing files. Do not edit prior reports/reviews or overwrite handoffs.
- Public-repository restrictions apply; review the complete diff before each commit.

## 6. Acceptance criteria

The task is ready for independent review only if:

1. The design is traceable to the exact execution-start source commit and actual loader callers.
2. The OS → Broker → active systemd instance → Ledger launch trust chain is explicit, including PID reuse/process-lifetime race handling and fail-closed behavior.
3. The client cannot choose identity, experiment, component, role, claim ID or trusted time.
4. Claim selection is deterministic and requires exactly one match; ambiguity denies.
5. Purpose is an exact match against the selected grant, and the current missing enforcement in `_access()` is explicitly addressed.
6. `symbol=None` cannot bypass authorization; LIST/METADATA and multi-symbol access validate every symbol against both grant and territory.
7. Every loader entry point has a source and operation rule grounded in its actual caller behavior.
8. Territory-before-read ordering and no-read-before-allow are preserved.
9. Legacy handling, no fallback after cutover, the existing quote manual lock and the non-authoritative status of Phase 1A are explicit.
10. The smallest source changes and synthetic test plan are listed, with no tests falsely reported as run.
11. The draft does not claim implementation, live-host identity proof, real-registry compatibility, guarded-data access or runtime state.
12. The complete diff contains exactly the two deliverables and no existing-file modifications.

## 7. Required report status

Use `COMPLETE` only if all acceptance criteria are met. Otherwise report `COMPLETE WITH DEVIATIONS`, `PARTIAL` or `BLOCKED` with exact reasons. The design draft remains proposed until independently reviewed; no guarded-data access is authorized by task completion.
