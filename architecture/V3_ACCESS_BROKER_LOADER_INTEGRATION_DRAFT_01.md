# V3 Access Broker / Ledger v3 / loader integration — design draft 01

**Status: PROPOSED — NOT IMPLEMENTED. NOT APPROVED AS AN IMPLEMENTATION.**
**Task:** V3-ACCESS-003 (design only)
**Execution-start commit:** `bf0e9f68d7f647bee867283e8acb1f8b61cd6c97`
**Authority:** DL-043 (OWNER-ACCEPTED). Its logical decisions are applied as written and are not reopened. Everything below that is a physical, API or sequencing choice is a **design detail** proposed for independent review; none of it is an additional Owner decision.

> **Read this first.** This document changes no source, test, configuration, registry, data or decision. No code, test, script or simulation was run; no host, systemd, process, filesystem, database, registry content, market data or guarded data was touched, and nothing was retrieved from outside the repository. All statements about the operating system and systemd are **design assumptions** unless marked VERIFIED with a source reference; none was checked on a live host (NOT VERIFIED). The active loader remains exactly as the source at the execution-start commit shows; this draft does not disable, replace or approve replacing it. No guarded-data read is authorized by this document.

Status words are used literally: VERIFIED (with a source reference), NOT VERIFIED, ASSUMPTION, OPEN, NOT FOUND, PROPOSED.

---

## 1. What the source at the execution-start commit actually does

All line numbers refer to the execution-start commit.

### 1.1 Loader (`data_contract/loader.py`, 139 lines) — VERIFIED

| Fact | Where |
|---|---|
| Authorization today is the **legacy** guard: a client-supplied `hypothesis_id`, looked up in `hypotheses.jsonl`, plus file sha256 and `allowed_months`. Only months `>= GUARD_FROM` (2026-08) are guarded; earlier months are logged and need no id. | `loader.py` lines 10, 42–72 |
| The registry directory is taken from an environment variable (test seam). | line 11 |
| Territory validation precedes any file open in `load`, `load_funding`, `load_premium` (via `_terr_symbol`) and `load_quotes` (via `_terr_quotes`). | lines 19–32, 74, 85, 99, 130 |
| `check_funding_months`, `check_premium_months` and `check_quotes_days` take **no symbols** and perform **no territory check**. They only run the month/day guard and log. | lines 92–94, 106–108, 116–119 |
| `what` is a free-text label that is only written to the log; it takes no part in any decision. | lines 92, 106, 116 |
| `load_quotes(symbols=None)` expands to the whole territory; explicit lists accept canonical `BASEUSDT` and legacy `BASE_USDT`. Rows of other symbols found inside the files are read first and dropped afterwards (`_terr_rows`). | lines 23–40, 130–135 |
| `purpose` for quotes is any non-empty string; the three real callers pass long prose sentences. | lines 112–113; `protocols/exec1.py` line 5, `protocols/exec2.py` line 6, `protocols/exec1_report.py` line 8 |
| The quote holdout lives twice: `QUOTES_HOLDOUT_FROM` in the loader and `MANUALLY_LOCKED` in the registry contract. | `loader.py` line 111; `registry_contract.py` line 35 |
| Every outcome appends one record to `access_log.jsonl`; identity fields in it (`user`, `argv`, `script_sha256`) are taken from the **calling process itself**. | lines 13–18 |
| Only `TerritoryError` is caught at the territory boundary; any other exception propagates without a log record. | lines 21, 26–32 |

### 1.2 Ledger v3 (`data_contract/ledger_v3.py`, 487 lines; `ledger_store.py`, 442 lines) — VERIFIED

| Fact | Where |
|---|---|
| `find_launch(st, unit, invocation_id, now)` returns the experiment id only if the unit and InvocationID match a launch record and the experiment is RUNNING and not lease-lapsed. | `ledger_v3.py` 455–463 |
| `resolve_claim(st, experiment_id, claim_id, source, op, symbol, start, end, now)` takes a **claim id as input** and delegates to `_access`. | 466–474 |
| `_access` checks experiment state, claim ownership and state (RESERVED/CONSUMED), `source` and `op` against the grant, the **symbol only if it is not `None`**, the claim interval, and the reusable-role/spent-period rule. It does **not** receive or compare a purpose. | 309–332 (symbol test at 324) |
| A grant stores `ops`, `purpose` (pattern `[a-z_]{1,32}`), `symbols` (1..2000 canonical symbols). Grants are built at registration and never mutated. | 33, 41, 204–227 |
| The exposure record has the exact key set `type,id,claim_id,source,op,symbol,start,end,corr_id`; `symbol` may be `None`; there is **no purpose key**. | 44, 341–347 |
| Historical replay of every envelope runs through `prepare` → `_prep_exposure` → `_access`. | 443–451 (`prepare` at 450), 347 |
| Exposure coalescing (`uncovered`) is keyed by **claim and interval only**, not by symbol, source or op. | 477–479; `ledger_store.py` 420–438 |
| `Ledger.refresh()` re-reads appended records under the file lock; `LedgerDegraded` makes every append fail. | `ledger_store.py` 40, 372 |
| A quote grant may not reach `2026-12-05`. | `registry_contract.py` 35; `ledger_v3.py` 224–226 |
| Source names are `vision_5m, vision_funding, vision_premium, quotes_1m`; operations are `READ, LIST, METADATA`. | `registry_contract.py` 22; `ledger_v3.py` 22 |
| A search of tracked `*.py` files (excluding `history/`, `archive/`) found no writer of `launch` records outside the ledger library and its tests: **NOT FOUND**. | bounded grep, see report |

### 1.3 Territory and Phase 1A — VERIFIED

`get_observation_territory()` returns a pinned frozenset (910 canonical `BASEUSDT` symbols per the manifest header; every one fits the ledger symbol pattern `[A-Z0-9]{2,20}` by a bounded text search). `require_in_territory` never intersects or drops. `access_policy.attest()` is an in-process stand-in that any code can call (`access_policy.py` 31–33); it is not a trust boundary and is not used below.

### 1.4 Real callers (bounded searches, outside `history/` and `archive/`)

| Entry point | Non-test call-site lines found |
|---|---|
| `loader.load(` | 28 lines in `protocols/*.py` |
| `loader.load_funding(` | 3 |
| `loader.load_premium(` | 1 |
| `loader.load_quotes(` | 3 (`protocols/exec1.py`, `protocols/exec2.py`, `protocols/exec1_report.py`) |
| `check_funding_months` | 1: `protocols/funding_contract.py` line 7 |
| `check_premium_months` | 1: `protocols/prem_contract.py` line 7 |
| `check_quotes_days` | **none** in non-test code (tests only) |

---

## 2. Component model and request flow (PROPOSED)

```
experiment process (unit pishadow-exp-*.service)
   │  loader stub: builds a request, never decides, never reads guarded data
   ▼  AF_UNIX stream socket <BROKER_SOCKET_PATH>
Broker (own unit, own UID; sole writer of exposures and of the audit record)
   1 parse exact-key request, reject anything else
   2 OS peer identity  → active unit instance → InvocationID        (§3)
   3 ledger.refresh(); find_launch(unit, InvocationID, broker_now)  → experiment id
   4 canonicalize symbols → territory check → claim selection        (§4, §6)
   5 append exposure(s) durably                                      (§4.5)
   6 Broker-side data access (list / metadata / read)                (§7)
   7 return result; write exactly one audit record                   (§8)
```

Design details fixed here:

* The Broker is the only process that holds read permission on the four data roots and write access to the ledger file and `access_log.jsonl`. The client library holds neither. This is a **filesystem-permission requirement that cannot be verified from source** (NOT VERIFIED); without it the Broker is advisory only (see O-11).
* The client library is a thin stub. It contains no authorization logic, no `hypothesis_id` path and no registry path.
* The Broker uses its **own** clock (`ledger_store.utcnow`) for every `now`; a time in a request is rejected as an unknown key.
* Broker configuration (socket path, ledger path, data roots, territory manifest, registry directory) comes only from the Broker unit's own configuration. The loader's environment override for the registry directory (line 11) must not exist in the Broker.

---

## 3. Trust chain: OS → Broker → active systemd instance → Ledger launch (design question 3.1)

### 3.1 Steps

| # | Step | Evidence | Status |
|---|---|---|---|
| T1 | The client connects to the Broker's `AF_UNIX` stream socket. The Broker reads the peer credentials (PID, UID, GID) with `SO_PEERCRED`. These are kernel-recorded at `connect()`. No identity field is accepted from the request. | `SO_PEERCRED` | ASSUMPTION (OS behaviour, not checked on a host) |
| T2 | **PID-reuse closure, preferred mechanism:** at accept time the Broker also reads `SO_PEERPIDFD` and keeps the returned pidfd. A pidfd refers to one process for life and cannot be recycled. Every later fact about the peer is obtained **through that pidfd** (or through the PID only while `/proc` is cross-checked against it, see T3). | `SO_PEERPIDFD` (kernel support assumed to exist in the target kernel) | ASSUMPTION; NOT VERIFIED |
| T3 | The Broker resolves the peer's control group from the pidfd-verified process (the process's cgroup membership) and requires the leaf to be exactly a service unit named `pishadow-exp-<id>.service` (the pattern `_UNIT` in `ledger_v3.py` line 31, which also excludes template instances). Any other cgroup (login session, other service, no unit) is denied. | cgroup membership; `ledger_v3.py` 31 | ASSUMPTION; pattern VERIFIED |
| T4 | The Broker asks the **systemd manager** (not the process) for that unit's `InvocationID` and checks that the unit is active and the peer's cgroup is the unit's own cgroup. Values read from the peer's environment or command line are never used (a process can rewrite its own environment block). | manager property `InvocationID` (32 lowercase hex, same shape as `_INV`) | ASSUMPTION; format match NOT VERIFIED |
| T5 | **Time-of-check closure:** after T3–T4 the Broker re-checks that the pidfd still refers to a live process and that the unit's InvocationID is unchanged. If either differs, the request is denied. The same re-check is repeated on **every request** of a long-lived connection (the identity is not cached across requests). | pidfd liveness; manager re-query | ASSUMPTION |
| T6 | The Broker calls `find_launch(state, unit, invocation_id, broker_now)` after `ledger.refresh()`. Only the returned experiment id is used. | `ledger_v3.py` 455–463; `ledger_store.py` 372 | VERIFIED (API) |
| T7 | Component, role and claim come **only** from the Ledger record of that experiment (§4). | `ledger_v3.py` 237–238, 228 | VERIFIED (data model) |

### 3.2 What is proven and what is not

* **Proven by construction (if the assumptions hold):** the request carries no identity; the experiment is the one whose launch record matches the kernel/systemd-attested unit instance at `broker_now`; an exited or recycled peer cannot be impersonated when T2 is available.
* **Granularity:** the identity is "a live process inside the active unit instance", **not** "the registered entrypoint binary". The registration's `commit`, `tree`, `entrypoint` and `env_sha256` are not checked by `find_launch` and are not re-verified here. Any process the unit starts (a child, an interpreter) shares the identity. This matches DL-043 (unit/cgroup and InvocationID) and is recorded as O-8, not widened.
* **Assumed, not proven:** that no process can leave its unit's cgroup (the unit must not delegate cgroup control); that the dedicated service UID is not shared with another unit; that the kernel supports T2. The design requires the Broker to **refuse to start, and refuse every request, if T2 is unsupported**, unless a reviewer accepts the weaker fallback below.
* **Weaker fallback if T2 is unavailable (not recommended):** use the PID only, and compare the process start time read from the process table before and after T3–T4. This detects recycling **between** the two reads but not a recycled PID **before** the first read, because the socket can be inherited by a child after the original peer exits. This leaves a residual race and is listed as O-9.
* The Broker never caches a successful identity beyond the request in which it was established.

### 3.3 Failure behaviour (explicit deny before any data read)

| Condition | Result |
|---|---|
| No peer credentials, no pidfd, peer already exited | `DENY IDENTITY_UNVERIFIABLE` |
| Cgroup is not `pishadow-exp-*.service`, or systemd cannot be asked, or the answer is inconsistent | `DENY IDENTITY_UNVERIFIABLE` |
| InvocationID differs between T4 and T5 | `DENY IDENTITY_CHANGED` |
| `find_launch` returns `None` (unknown unit, other InvocationID, not RUNNING, lease lapsed, revoked, closed) | `DENY NO_ACTIVE_LAUNCH` |
| Ledger cannot be refreshed or is `LedgerDegraded` | `DENY LEDGER_UNAVAILABLE` |
| Any unexpected exception anywhere | `DENY INTERNAL_ERROR` |

Every deny writes exactly one audit record (§8). The client sees only the stable code.

---

## 4. Claim selection and Ledger enforcement (design question 3.2)

### 4.1 Request (client-supplied fields only)

`source`, `op`, `symbols` (explicit list), `periods` (explicit months or days), `purpose` (a purpose **token**, §4.3), optional `columns`, optional `what` (audit note only). The key set is exact; any other key (including `claim_id`, `role`, `experiment`, `component`, `now`, `hypothesis_id`) is `DENY BAD_REQUEST`.

### 4.2 Selection algorithm (deterministic)

Inputs after §3: `experiment_id`, `broker_now`, the canonical symbol set `S`, and the interval list `I` derived from `periods` (§9, O-3).

1. `candidates` = the claims listed in the experiment's `claim_ids`, in ledger order.
2. A claim is **applicable** iff **for every** `s ∈ S` and every interval in `I`, the resolution succeeds with the request's source, op and purpose (this is `resolve_claim` per pair, plus the purpose rule of §4.3). One claim must cover the whole request; requests are never split across claims.
3. If `len(applicable) == 1` → that claim; its `role` is read from the Ledger.
4. If `len(applicable) == 0` → `DENY NO_APPLICABLE_CLAIM` (the audit record lists the per-claim Ledger codes, e.g. `NOT_AUTHORISED`, `OUT_OF_CLAIM`, `HOLDOUT_PERIOD_SPENT`, `PURPOSE_MISMATCH`).
5. If `len(applicable) > 1` → `DENY AMBIGUOUS_CLAIM`. The first or last claim is never preferred. (Reusable claims may overlap by rule W2, so this case is reachable.)

This uses the existing `resolve_claim` and `find_launch` unchanged in behaviour for existing callers. The client-supplied `claim_id` of the current API disappears: the Broker iterates the candidates itself, so no client value is authoritative.

### 4.3 Purpose becomes an exact predicate (current gap in `_access`)

**Gap (VERIFIED):** `_access` (lines 309–332) never reads `g['purpose']`; the grant's purpose is stored (line 227) but unused at access time.

**Smallest change (PROPOSED, S-1):** add one **required** parameter `purpose` to `resolve_claim`, and in `resolve_claim` after `_access` returns `ALLOW`, require `claim['grants'][source]['purpose'] == purpose` (string equality, no normalization, no prefix match); otherwise return `('PURPOSE_MISMATCH', …)`.

**Why in `resolve_claim` and not inside `_access`:**

* `_access` is also reached on **replay** of every historical envelope (`apply_envelope` → `prepare` → `_prep_exposure` → `_access`, lines 443–451, 347). Exposure records carry no purpose (key set at line 44), so a purpose test inside `_access` would either be impossible or would invalidate existing chains. Changing the exposure key set would change the record format and is not proposed.
* Grants are immutable after registration, so a purpose checked by the Broker before the append cannot change between the check and the append (no time-of-check gap for this predicate). `Ledger.expose` re-validates source, op, symbol, interval and lease under the file lock at append time; purpose needs no re-validation.

**Purpose vocabulary (finding):** the ledger accepts only `[a-z_]{1,32}` (line 33) and `CONDITIONAL_PURPOSE` already uses a token (`conformance`). The three real quote callers pass long prose sentences (§1.1). An exact match is therefore only possible with a **purpose token** in the request. The prose becomes the non-authoritative `what` field. Existing callers must change at cutover; no automatic mapping from prose to token is allowed (O-2).

### 4.4 `symbol=None` is not a wildcard (current gap)

**Gap (VERIFIED):** `_access` skips the symbol test when `symbol is None` (line 324), and the exposure record allows `symbol: null` (line 342).

**Smallest change (PROPOSED, S-2):** the Broker-facing layer never passes `None`. `resolve_claim` (the Broker-facing function) returns `('BAD_REQUEST', 'symbol required')` for `None`; `_access` keeps its present behaviour for replay of historical records. The Broker never writes an exposure with `symbol: null`.

**Symbol set rules (all of LIST, METADATA, READ):**

1. The request must name an explicit non-empty symbol list, or the Broker expands the documented "whole territory" form (quotes only, §6) **to an explicit frozenset before any further step**.
2. Each symbol is canonicalized (`canonicalize`, legacy `BASE_USDT` accepted only where the source's files use it, today quotes), then `require_in_territory(set)` is called for the whole set (never intersected or dropped) — **before** the Ledger.
3. Every symbol must be in the selected claim's grant (`resolve_claim` per symbol).
4. If the full symbol set of a listing or statistic cannot be established **before** access, the request is denied. In particular a listing cannot mean "whatever files exist": the Broker lists only paths derived from `S × I`, never a directory scan whose result is filtered afterwards.

### 4.5 Exposure recording

After selection and before any data access the Broker calls the existing `Ledger.expose` **once per symbol** with the selected claim, the request's source and op, and the full interval. Per-symbol calls make the ledger validate each symbol again under the file lock, even though coalescing (§1.2) will write a record only for not-yet-exposed intervals. The existing semantics are unchanged and are stated here so they are not mistaken for new behaviour: any allowed op (including LIST and METADATA) is an exposure; a spent-role claim becomes CONSUMED; exposure evidence is interval-level, not symbol-level (O-10). If an append fails after earlier appends succeeded (race: revocation, lease end), the whole request is denied with no data; the interval stays recorded (over-recording is the safe side). If the exposure cannot be made durable, no data is read.

---

## 5. Role and component derivation (summary)

| Field | Source | Never |
|---|---|---|
| experiment | `find_launch` from the attested unit instance | request |
| component | the registration of that experiment | request |
| role | the `role` of the uniquely selected claim | request |
| claim | selected by the Broker (§4.2) | request |
| purpose | request token, exact-equal to the selected grant's stored purpose | prose, `what` |
| time | Broker clock | request |

`rc.ACCESS_MATRIX` and `CONDITIONAL_PURPOSE` are already enforced at registration (`ledger_v3.py` 172–219) and are not re-implemented in the Broker.

---

## 6. Loader entry point → source and operation (design question 3.3)

Every guarded call becomes a Broker request. Operation is an **explicit required argument** of the request, never derived from `what`, a log label or the function name alone.

| Loader entry point | Ledger source | Operation | Rule and grounding |
|---|---|---|---|
| `load` | `vision_5m` | `READ` | Returns rows from monthly files, one file per symbol and month (`loader.py` 77–78). 28 call-site lines. |
| `load_funding` | `vision_funding` | `READ` | Returns rows (`loader.py` 88–91). 3 call-site lines. |
| `load_premium` | `vision_premium` | `READ` | Returns rows (`loader.py` 101–105). 1 call-site line. |
| `load_quotes` | `quotes_1m` | `READ` | Returns rows; `symbols=None` becomes the explicit territory set (910 symbols at the pinned manifest) before any step; that set must lie inside the grant, otherwise `DENY NO_APPLICABLE_CLAIM`. 3 call-site lines. |
| `check_funding_months` | `vision_funding` | **declared by the caller**: `LIST`, `METADATA` or `READ` | see below |
| `check_premium_months` | `vision_premium` | **declared by the caller** | see below |
| `check_quotes_days` | `quotes_1m` | **declared by the caller**: `LIST` or `METADATA` | No non-test caller exists (§1.4); its docstring says "listing/statistics". There is no caller behaviour to ground a finer rule, so none is invented. |

### 6.1 What the two real `check_*` callers actually do (VERIFIED in source)

`protocols/funding_contract.py` and `protocols/prem_contract.py` call the helper once, then (a) download files over the network into the data root and (b) open each saved file and compute sha256, row count, first and last timestamp and gaps (`funding_contract.py` 13–30; `prem_contract.py` 13–25). So the real action is a **download plus a statistics pass over file content**. Network download is not one of `READ/LIST/METADATA`. The statistics pass is the `METADATA` ("metadata/statistics") case of DL-043, but it reads column values, so the boundary between METADATA and READ is a judgment (O-5). The helper today conflates "download", "listing" and "statistics" in one guard and takes no symbols.

### 6.2 Smallest explicit API distinction (PROPOSED, S-4)

* `check_funding_months`, `check_premium_months` and `check_quotes_days` gain **required keyword-only** arguments `op` (one of `LIST`, `METADATA`, `READ`; no default), `symbols` (explicit list; no default and not `None`) and `purpose` (token). A caller that does not declare them raises `TypeError` before anything is sent (fail closed). The two existing download scripts must be edited to declare them at cutover.
* `what` stays, as an audit note only.
* A download for which no listed operation fits is **not** silently mapped to one: it is O-5 and needs a reviewed answer before the two scripts can be migrated.
* For `LIST` and `METADATA` the Broker itself produces the answer (the listing of paths derived from `S × I`; a defined set of fields, O-6) and returns no file bytes, because a client that is given an open file can read more than it declared.

---

## 7. Territory and read ordering (design question 3.4)

Fixed order inside the Broker for every request (a failure at step *n* stops all later steps):

| # | Step |
|---|---|
| P1 | Exact-key request parse; types; no unknown keys. |
| P2 | OS identity and active-unit attestation (§3). |
| P3 | `ledger.refresh()`; `find_launch`. |
| P4 | Quote manual lock: for `quotes_1m`, any day `>= 2026-12-05` is denied (`rc.MANUALLY_LOCKED`), independent of any claim. The lock stays; this draft does not propose opening it. |
| P5 | Canonicalize every symbol; build the explicit set `S`. |
| P6 | `require_in_territory(S)` — unconditional, whole set, never intersect or drop. `get_observation_territory()` stays the only territory authority. |
| P7 | Claim selection with purpose and symbol rules (§4). |
| P8 | Durable exposure append (§4.5). |
| P9 | Data access, only for paths derived from `S × I`, performed by the Broker. |
| P10 | Return; exactly one audit record. |

`loaded_symbols ⊆ get_observation_territory()` holds because P6 precedes P9 and P9 reads only for `S`. **No data-file access happens before the Broker has decided ALLOW and the exposure is durable.**

### 7.1 Data-return modes (design details)

* `vision_5m`, `vision_funding`, `vision_premium`: one file per symbol and month (`loader.py` 77, 88, 102). The Broker opens only the files for `S × I` after ALLOW and may pass the open read-only file descriptors to the client, or return the bytes. The file contents are exactly the granted symbol.
* `quotes_1m`: files are per day and the loader filters rows by symbol after reading (`_terr_rows`, 33–40), so a file seems to hold rows of several symbols. File layout is **NOT VERIFIED** (no data access). If it is multi-symbol, a file descriptor would hand over ungranted rows; therefore the Broker must filter to `S` **before** anything leaves the Broker and return the filtered result, not the file. The Broker process still materializes ungranted rows in its own memory while filtering, as the current loader does; pushing the symbol filter into the read is a possible reduction and is O-7.

### 7.2 Parameters that cannot be client-chosen

Data roots, the quote holdout day, the territory manifest and the registry path are Broker configuration. The loader's global constants and environment override are legacy-path concerns only.

---

## 8. Failure handling and audit (reuse of existing evidence only)

* Every malformed request, policy exception, ambiguous identity or claim, Ledger error and unexpected exception ends in a denial. A single outermost handler guarantees "deny and log", including exceptions that the current loader would let escape unlogged (§1.1, last row).
* **Exactly one audit record per request**, appended to the **existing** `access_log.jsonl` by the Broker. The record uses the existing fields (kind, symbol(s), months/days, purpose, allowed, reason, rows) and adds, from attested sources only: experiment id, unit, InvocationID, selected claim id and role, decision code. The existing fields `user`, `argv` and `script_sha256` describe the **calling process** in the legacy loader and are replaced by attested values; they are not taken from the client. No new log store, ledger, table or registry is created.
* Order of evidence: durable exposure (P8) → data access (P9) → audit record (P10). An allow record is written after the read so it can carry the row count; if the Broker dies between P8 and P10 the exposure record in the Ledger is the surviving durable evidence. A deny is written at the point of denial. Because P10 is the single write point, no request produces two records.
* The Ledger's own errors (`LedgerRuleError.code`, `LedgerDegraded`) are mapped to the stable codes above; nothing is retried with another claim or a weaker rule.

---

## 9. Legacy and cutover (design question 3.5)

* Legacy hypothesis records are never read by the Broker path, never converted and never interpreted as permission. The functions `_legacy_registry`, `_check` and the `hypothesis_id` parameters are legacy-path code. A request in the new path that carries `hypothesis_id` is `DENY BAD_REQUEST` (it is not ignored, so nothing looks as if it granted permission).
* **No fallback after cutover:** if the Broker is unreachable, the identity cannot be established or the Ledger cannot be read, the result is a denial, never a call into the legacy guard.
* New guarded authorization requires a **fresh explicit Ledger v3 registration** of the experiment with its claims and grants (token purposes, explicit symbols, intervals) and a valid launch record.
* **Current tracked state is unchanged by this task:** the active loader still uses the legacy guard exactly as in §1.1. This draft does not claim that the legacy path is disabled, replaced or scheduled; cutover requires an implementation, tests and independent review (DL-043 point 5).
* **Cutover mechanism (design detail):** the choice between legacy path and Broker path must not be selectable by the client (an environment variable would be). Proposed: the stub library is a separate module that has no legacy code; scripts are migrated one by one by changing the import, so the legacy `loader` module can stay untouched until the last script has moved. Which mechanism is used is left to the implementation task.
* Phase 1A `access_policy.decide()` / `registry/v2` is **not** wired as an authority and `attest()` is not exposed. The Broker uses only Ledger v3.
* **GUARD_FROM:** the legacy threshold (2026-08) has no counterpart in Ledger v3. The simplest fail-closed reading is that every Broker request needs a claim; the alternative (reads before the threshold bypass the Broker) would be a legacy-style permission. Which applies to non-guarded months is O-4.

---

## 10. Smallest source changes (PROPOSED; none made)

| ID | File | Change | Behaviour change for existing callers/replay |
|---|---|---|---|
| S-1 | `data_contract/ledger_v3.py` | `resolve_claim` gains required `purpose`; compare with `claim['grants'][source]['purpose']` after `_access`. | None for replay. `resolve_claim` has no caller outside its own test module `data_contract/test_ledger_v3.py` (bounded search); those test calls would need the new argument. |
| S-2 | `data_contract/ledger_v3.py` | `resolve_claim` rejects `symbol is None`. | None for replay (`_access` unchanged). |
| S-3 | `data_contract/ledger_v3.py` | New pure helper that applies §4.2 (candidates, per-claim resolution, exactly-one rule). | Additive. |
| S-4 | `data_contract/loader.py` (or a new stub module) | Required `op`, `symbols`, `purpose` on the three `check_*` functions; purpose becomes a token; request/stub surface. | Callers must change at cutover (2 scripts, 3 quote callers, `load*` callers for the purpose token). |
| S-5 | new Broker module (location OPEN) | Socket server, identity chain (§3), claim selection, exposure, Broker-side data access, audit. | New component. |
| S-6 | Launch-record writer | **NOT FOUND** in tracked source. The Broker needs launch records to exist; who appends them is outside this draft (O-1). | Dependency. |

Explicitly **not** changed: ledger claim lifecycle, spent/reusable semantics, exposure lineage, append-only store, record formats, `access_policy.py`, `registry_contract.py`, `observation_territory.py`, DL-017/018/019/043.

---

## 11. Synthetic verification plan (NOT RUN; no real registry, market data or host)

All tests use synthetic ledgers built with `make_registration` and synthetic data roots in temporary test locations created by the test itself.

| ID | Case | Expected |
|---|---|---|
| V-1 | Purpose equals grant purpose / differs by case, whitespace, prefix, prose / missing | allow / `PURPOSE_MISMATCH` |
| V-2 | `symbol=None` through the Broker-facing function | `BAD_REQUEST`; replay of a historical `symbol: null` exposure still validates |
| V-3 | LIST/METADATA with a symbol set where one symbol is outside the grant / outside territory / not canonical | deny; nothing read |
| V-4 | `symbols=None` for quotes with a grant covering fewer than the whole territory | `NO_APPLICABLE_CLAIM` |
| V-5 | Zero applicable claims; two overlapping reusable claims both applicable | `NO_APPLICABLE_CLAIM`; `AMBIGUOUS_CLAIM` (neither preferred) |
| V-6 | Client sends `claim_id`, `role`, `experiment`, `component`, `now`, `hypothesis_id` | `BAD_REQUEST` |
| V-7 | Unknown/closed/lease-lapsed/revoked launch; wrong InvocationID; wrong unit pattern | `NO_ACTIVE_LAUNCH` / `IDENTITY_UNVERIFIABLE` |
| V-8 | Identity seam (a fake peer provider in a unit test): peer exits between T3 and T5; InvocationID changes; no pidfd | deny; nothing read |
| V-9 | Order: territory failure before Ledger; Ledger failure before any file open (assert zero opens on a synthetic root) | pass |
| V-10 | Quote day `2026-12-05` and later | deny regardless of claims |
| V-11 | Exposure append fails after the first symbol | deny, no data, interval remains recorded |
| V-12 | Ledger `LedgerDegraded`; Broker exception | deny, exactly one audit record |
| V-13 | Every request outcome writes exactly one audit record | pass |
| V-14 | Legacy records present in the registry directory | never read; never permission |
| V-15 | Each `check_*` without declared `op`/`symbols`/`purpose` | `TypeError`, nothing sent |
| V-16 | Whole existing `test_ledger_v3.py` suite and the replay of a stored synthetic chain after S-1..S-3 | unchanged results |

The OS/systemd steps (T1–T5) cannot be fully tested without a host; they would need a separate, Owner-authorized host test and are NOT covered by V-1…V-16.

---

## 12. Open points, limitations and ambiguities

| ID | Point | Status |
|---|---|---|
| O-1 | No writer of `launch` records exists in tracked source; the Broker's input is not produced yet. | NOT FOUND; dependency |
| O-2 | Purpose tokens versus the prose strings of the three quote callers; the token vocabulary and who defines it. | OPEN (design detail) |
| O-3 | Mapping file-period to ledger interval (month → `[first day 00:00Z, next month)`, day → `[day, day+1)`). The ledger deliberately does not encode source time semantics (`ledger_v3.py` line 11), so whether file-period equals data-time for each source is not established here. | OPEN; NOT VERIFIED |
| O-4 | GUARD_FROM threshold: do reads before it need a claim in the Broker path? | OPEN; may be Owner-reserved policy; not decided here |
| O-5 | Network download is not `READ/LIST/METADATA`; the two download scripts need a reviewed mapping. | OPEN; may be Owner-reserved; not decided here |
| O-6 | The exact field set a `METADATA` answer may contain (size, count, first/last timestamp, hash). | OPEN |
| O-7 | Multi-symbol quote files: possible reduction by filtering at read time; file layout. | NOT VERIFIED |
| O-8 | Identity is unit-instance level, not binary level. | By DL-043; recorded |
| O-9 | PID-only fallback leaves a residual race; kernel support for the preferred mechanism is not checked. | NOT VERIFIED |
| O-10 | Ledger exposure is interval-level (no per-symbol/source/op record after coalescing). Per-symbol evidence exists only in the audit log. | VERIFIED limitation; unchanged |
| O-11 | Filesystem permissions that make the Broker the only reader of the data roots, and delegation/UID settings of experiment units. | NOT VERIFIED; required for the boundary to hold |
| O-12 | The quote lock exists as two constants (`loader.py` 111, `registry_contract.py` 35); the Broker should read one, and the two can drift. | VERIFIED; observation |

Items O-4 and O-5 touch the scope of what is guarded and may be Owner-reserved policy; they are named for the independent reviewer and the Owner, not decided. Nothing in this draft makes an Owner decision.

---

## 13. What this draft does not claim

It does not claim that anything is implemented; that the current loader is disabled; that any OS, kernel or systemd property holds on any host; that a real registry is compatible with the proposed token purposes or symbol lists; that any guarded or market data was read or may be read; or anything about runtime state. No test was run.
