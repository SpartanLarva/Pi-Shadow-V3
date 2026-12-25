# V3 Access Broker / Ledger v3 / loader integration — design draft 03 (direct-reader inventory correction)

**Status: PROPOSED — NOT IMPLEMENTED. NOT APPROVED AS AN IMPLEMENTATION.**
**Task:** V3-ACCESS-005 (documentation correction only; corrects V3-ACCESS-004 Draft 02 finding R4-01)
**Execution-start commit:** `87bd332657e47e7bb141ff0b0d00c77c6e7c05e9` (task base: V3-ACCESS-004 independent review commit `0d900c5ee624894dc14d38f1264bc051bfd18127`)
**Corrects (append-only; Draft 02 and its report are historical evidence and are not edited):** `architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_02.md` at commit `83cb7ca915917f158dc9a0f88de4562ceb21164f`. Draft 02 was itself an append-only correction of Draft 01.
**Task history carried forward from Draft 02 (unchanged):** V3-ACCESS-004 execution-start commit `0d52cb3557016998435d99f13b8f1b60f3cd12fd`
**Corrects (append-only; Draft 01 and its report are historical evidence and are not edited):** `architecture/V3_ACCESS_BROKER_LOADER_INTEGRATION_DRAFT_01.md` at commit `1aa7490e34251f1326a8eb801f0024da04b4bee5` (Draft 01 execution-start commit `bf0e9f68d7f647bee867283e8acb1f8b61cd6c97`)
**Driven by:** V3-ACCESS-003 independent review, commit `06468b45adab96451e77204aaefb008de0767867` (FAIL — REVISION REQUIRED), findings R3-01 to R3-04
**Authority:** DL-043 (OWNER-ACCEPTED). Its logical decisions are applied as written and are not reopened. Everything below that is a physical, API or sequencing choice is a **design detail** proposed for independent review; none of it is an additional Owner decision.

> **Read this first.** This document changes no source, test, configuration, registry, data or decision. No code, test, script or simulation was run; no host, systemd, process, filesystem, database, registry content, market data or guarded data was touched, and nothing was retrieved from outside the repository. All statements about the operating system and systemd are **design assumptions** unless marked VERIFIED with a source reference; none was checked on a live host (NOT VERIFIED). The active loader remains exactly as the source at the execution-start commit shows; this draft does not disable, replace or approve replacing it. No guarded-data read is authorized by this document.

Status words are used literally: VERIFIED (with a source reference), NOT VERIFIED, ASSUMPTION, OPEN, NOT FOUND, PROPOSED.

---

## 0a. Draft 03 change note (V3-ACCESS-005; R4-01 only)

Draft 03 is a complete copy of Draft 02 with **one** substantive correction. Finding R4-01 of the V3-ACCESS-004 independent review (commit `0d900c5ee624894dc14d38f1264bc051bfd18127`): the §9a.1 inventory said no direct reader of `vision_funding` or `vision_premium` was found, although `protocols/funding_contract.py` and `protocols/prem_contract.py` also read their saved local files after an optional network download. Both are now classified as **direct local readers and network downloaders/writers** (§9a.1). Nothing else in the design is changed: DL-043, O-4, O-5, D-A, D-B, O-13, the launch-writer contract (§9b), the gates (§9a), the evidence and audit corrections (§8a, §8b) and all other text are Draft 02 text. The only edits besides the §9a.1 rows and observations are this note, the header, one cross-reference sentence in §6.1, and the §13 non-claims. No source, test, configuration, registry, data or decision was changed and nothing was run.

---

## 0. Draft 02 change note (carried forward unchanged)

Draft 02 is a complete replacement of Draft 01 that carries it forward unchanged except where this table says otherwise. DL-043 is not reopened. No source, test, configuration, registry, data or decision was changed, and nothing was run.

| Finding | Severity | Disposition | Where |
|---|---|---|---|
| **R3-01** exposure coalescing does not preserve per-request or per-symbol evidence; Draft 01 called the Ledger exposure the surviving evidence of a request | CRITICAL | **Corrected.** The exposure lifecycle is traced (§8a). Coalescing is keyed by claim and interval only; a covered interval writes no new envelope. The Ledger exposure is now stated to prove only interval-level, durable contamination accounting before the read; it does not prove the request's source/op/symbol set, the request identity, or that a read completed. A boundary-by-boundary evidence table, a comparison of three mechanisms and the exact Owner decisions needed for stronger evidence are given. No mechanism is chosen. | §4.5, §8a |
| **R3-02** "exactly one audit record per request" was not established | HIGH | **Corrected.** The claim is withdrawn. The guarantee is labelled best-effort (one write attempt per request attempt; not exactly-once, not at-least-once). Request identity, ordering, partial/failed reads, crash and retry behaviour, and the unverified durability of the existing access log are stated. | §3.3, §8, §8b |
| **R3-03** exclusive Broker read permission was an operational note | HIGH | **Corrected.** Five mandatory pre-cutover gates (G-1 to G-5) replace the note; a bounded inventory of source-visible direct paths to the four data roots is added; runtime permissions remain NOT VERIFIED; no cutover before independent OS-level verification. | §2, §9a |
| **R3-04** launch-record production had no owner or contract | MEDIUM | **Corrected.** A minimum producer contract and trust boundary is specified; Broker implementation is declared **BLOCKED** pending a separately reviewed launch-writer design, because no launch or supervisor component exists in tracked source. | §9b, S-6 |
| **O-4** (claims for periods before `GUARD_FROM`) | Owner-reserved | **Unchanged: OPEN.** Not inferred. Implementation and cutover for those periods are blocked pending the Owner's disposition. | §9, §12 |
| **O-5** (authorization of the two download workflows) | Owner-reserved | **Unchanged: OPEN.** Download is not mapped to READ, LIST or METADATA; `protocols/funding_contract.py` and `protocols/prem_contract.py` are not migrated; implementation and cutover for those paths are blocked pending the Owner's disposition. | §6, §12 |

Everything else (trust chain, claim selection, purpose and `symbol=None` handling, loader mapping, territory ordering, legacy and cutover rules) is Draft 01 text, unchanged except for the cross-references and rows named in the table above.

---

## 1. What the source at the execution-start commit actually does

All line numbers refer to the Draft 01 execution-start commit; the files named in §1 were not changed between that commit and the Draft 02 execution-start commit (the only differences are added documents).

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
   5 interval exposure (contamination accounting), §4.5 / §8a
   6 Broker-side data access (list / metadata / read)                (§7)
   7 return result; one best-effort audit write attempt              (§8b)
```

Design details fixed here:

* The Broker must be the only process that can read the four data roots, and only the processes named in §9b/§8b may write the ledger file and `access_log.jsonl`. The client library must hold none of these rights. This is **not an assumed property**: it is a mandatory pre-cutover gate (§9a, G-1 to G-5) that cannot be verified from source (NOT VERIFIED). **A socket API alone enforces nothing**: without the OS-level gates the Broker is advisory and any process with read access can bypass it.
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

Every deny triggers one audit-write attempt (§8b); delivery of that record is best-effort, not guaranteed. The client sees only the stable code.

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

### 4.5 Exposure recording (corrected; see §8a)

After selection and before any data access the Broker calls the existing `Ledger.expose` once per symbol with the selected claim, the request's source and op, and the full interval. **What this call is and is not:**

* It is a **validation and contamination-accounting** step. `Ledger.expose` re-validates grant, op, symbol, interval and lease under the file lock (`ledger_store.py` 420–438), and writes only the sub-intervals not yet exposed **through that claim** (`ledger_v3.uncovered`, lines 477–479). Source, op and symbol are fields of a written record (line 44) but are **not part of the coalescing key**.
* Therefore the second and later per-symbol calls for the same claim and interval, and later requests for another source, op or symbol over an already covered interval, normally produce **no envelope** (the existing test `test_exposure_coalescing`, lines 469–487, asserts exactly this for a covered interval). A written record, when there is one, describes only the call that happened to write it.
* **It is not evidence of the request.** An exposure record does not identify the request, does not list the request's symbol set, and does not show that any read started or completed. Draft 01's statement that the Ledger exposure is the surviving evidence of a request is withdrawn.
* **What it does prove:** after the call returns without exception, the requested interval is contained in the Ledger's merged exposure list and, for a spent-role claim, the claim is CONSUMED (apply step, lines 349–354). This is the safety-critical property (contamination is durably recorded before the read) and it is crash-safe (§8a, CS).

If an append fails after earlier appends succeeded (race: revocation, lease end), the whole request is denied with no data; the interval stays recorded (over-recording is the safe side). If the interval cannot be made covered, no data is read.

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

`protocols/funding_contract.py` and `protocols/prem_contract.py` call the helper once, then (a) download files over the network into the data root and (b) open each saved file and compute sha256, row count, first and last timestamp and gaps (`funding_contract.py` 13–30; `prem_contract.py` 13–25). So the real action is a **download plus a statistics pass over file content**. Network download is not one of `READ/LIST/METADATA`. The statistics pass resembles the "metadata/statistics" wording of DL-043 but reads column values; whether it is METADATA or READ, and how the download itself is authorized, is part of O-5 (Owner-reserved, OPEN) and is **not decided or inferred here**. (Draft 03: the local read of the saved files in these two scripts is also listed as a direct-reader path in §9a.1; that listing is a source classification, not an operation mapping.) The helper today conflates "download", "listing" and "statistics" in one guard and takes no symbols.

### 6.2 Smallest explicit API distinction (PROPOSED, S-4)

* `check_funding_months`, `check_premium_months` and `check_quotes_days` gain **required keyword-only** arguments `op` (one of `LIST`, `METADATA`, `READ`; no default), `symbols` (explicit list; no default and not `None`) and `purpose` (token). A caller that does not declare them raises `TypeError` before anything is sent (fail closed). The two existing download scripts must be edited to declare them at cutover.
* `what` stays, as an audit note only.
* A download for which no listed operation fits is **not** mapped to one. It is O-5, **Owner-reserved and OPEN**; the two scripts stay unmigrated and their implementation/cutover is blocked pending the Owner's disposition.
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
| P8 | Interval exposure through the existing `Ledger.expose` (§4.5); on return the interval is covered in the Ledger. |
| P9 | Data access, only for paths derived from `S × I`, performed by the Broker. |
| P10 | Return; one best-effort audit write attempt (§8b). |

`loaded_symbols ⊆ get_observation_territory()` holds because P6 precedes P9 and P9 reads only for `S`. **No data-file access happens before the Broker has decided ALLOW and the interval is covered in the Ledger (P8 returned without exception).**

### 7.1 Data-return modes (design details)

* `vision_5m`, `vision_funding`, `vision_premium`: one file per symbol and month (`loader.py` 77, 88, 102). The Broker opens only the files for `S × I` after ALLOW and may pass the open read-only file descriptors to the client, or return the bytes. The file contents are exactly the granted symbol.
* `quotes_1m`: files are per day and the loader filters rows by symbol after reading (`_terr_rows`, 33–40), so a file seems to hold rows of several symbols. File layout is **NOT VERIFIED** (no data access). If it is multi-symbol, a file descriptor would hand over ungranted rows; therefore the Broker must filter to `S` **before** anything leaves the Broker and return the filtered result, not the file. The Broker process still materializes ungranted rows in its own memory while filtering, as the current loader does; pushing the symbol filter into the read is a possible reduction and is O-7.

### 7.2 Parameters that cannot be client-chosen

Data roots, the quote holdout day, the territory manifest and the registry path are Broker configuration. The loader's global constants and environment override are legacy-path concerns only.

---

## 8. Failure handling (corrected; evidence and audit semantics are in §8a and §8b)

* Every malformed request, policy exception, ambiguous identity or claim, Ledger error and unexpected exception ends in a denial, handled by one outermost handler that denies and makes one audit-write attempt, including exceptions that the current loader lets escape unlogged (§1.1, last row).
* The Ledger's own errors (`LedgerRuleError.code`, `LedgerDegraded`) are mapped to the stable codes above; nothing is retried with another claim or a weaker rule.
* Draft 01's unconditional "exactly one audit record per request" and its statement that the Ledger exposure survives as the evidence of a request are **withdrawn**. What is and is not guaranteed is in §8a and §8b.

## 8a. Evidence lifecycle and crash boundaries (R3-01)

### 8a.1 Source facts (VERIFIED by reading; nothing run)

| ID | Fact | Where |
|---|---|---|
| EV-1 | `Ledger.expose` first validates the whole requested record against the current state (`prepare`), then writes only the uncovered sub-intervals; if there are none it returns the head and an empty list, i.e. **no envelope**. | `ledger_store.py` 420–438 |
| EV-2 | `uncovered` reads only `claim_exposed[claim_id]`: the key is **claim and interval**. The record fields `source`, `op`, `symbol` are not in it. | `ledger_v3.py` 131, 477–479 |
| EV-3 | The behaviour in EV-1/EV-2 is intended and tested: "already covered: nothing written, still validated". | `test_ledger_v3.py` 469–487 |
| EV-4 | When a record is applied, its `corr_id` is remembered, its interval is merged into the global exposure list, and into `claim_exposed[claim_id]`; a spent-role claim becomes CONSUMED. Hence every interval in `claim_exposed` is also in the global list. | `ledger_v3.py` 349–354 |
| EV-5 | `prepare` rejects a `corr_id` already remembered (`DUPLICATE_ID`) **even when no part would be written**; a `corr_id` is remembered only when an envelope is written. A retry with the same `corr_id` is therefore detectable only if the earlier call wrote a record. | `ledger_v3.py` 338–340, 350; `ledger_store.py` 427–434 |
| EV-6 | Replay applies stored envelopes through `apply_envelope` → `prepare` → apply and rebuilds the derived indexes (`exposures`, `claim_exposed`, `corr_ids`) from record contents; `uncovered` is not called on replay. | `ledger_store.py` 88–99; `ledger_v3.py` 443–451 |
| EV-7 | An append is durable when `expose`/`append` returns: exclusive flock, intent marker made durable before the first ledger byte, ledger write and fsync, then marker removal; loss of power is outside what the store claims (its own "Limits" note). | `ledger_store.py` module docstring, 376–411 |
| EV-8 | Reusable-role access and new registrations are checked against the global exposure list. | `ledger_v3.py` 155–162, 328–331 |

**Consequences.**

* **CS (contamination safety), VERIFIED by reading:** for any request, if P8 returned without exception then the requested interval is in the global exposure list **before** any data read, and this survives a Broker crash (the covering record was durable earlier, or was written by this call and fsynced). This holds whether or not this call wrote a record.
* **Not provided by the Ledger exposure, in any case:** the request's identity; its source/op/symbol set; its purpose; whether the read started, finished or failed. A single interval-level record cannot establish the request's resource set.
* **"Authorized and recorded" is not "read completed".** No evidence in Draft 02's current contract distinguishes the two.

### 8a.2 State and evidence by boundary

Boundaries: B1 request accepted · B2 identity and claim authorization complete · B3 interval exposure returned · B4 data read begins · B5 data read completes · B6 audit outcome written. "Exit" means the Broker process ends at that point; "retry" means the client sends the request again, which the Broker treats as a new request.

| Boundary | Durable state if the Broker exits here | What a retry or restart can observe | What can be concluded |
|---|---|---|---|
| B1 | none (in memory) | nothing | nothing |
| B2 | none: the decision is in memory; the Ledger is unchanged | nothing | nothing |
| B3, interval **uncovered** | one or more fsynced exposure envelopes (fields of the call that wrote them); CS holds; a spent claim may be CONSUMED | the envelope(s); same `corr_id` → `DUPLICATE_ID` (EV-5) | an authorized access through that claim to that interval was recorded; **not** the request's symbols/ops and **not** that a read happened |
| B3, interval **covered** | no new envelope; CS holds from earlier records | nothing request-specific; the same `corr_id` is **not** remembered | the interval was already accounted for; **nothing about this request** |
| B4 | as B3; a partial read may exist in Broker memory only | as B3 | no evidence that the read began |
| B5 | as B3 | as B3 | no evidence that the read completed or how much was returned |
| B6 | as B3, plus one access-log line **if** it reached the OS (no fsync, §8b) | the line, if present | best-effort request-level record; a missing line proves nothing |
| after B6 | as B6 | as B6 | a present line says the Broker reached P10; it does not prove the client received the result |

Crash windows that leave **no request-level evidence at all** (B3 covered, B4, B5 before B6) cannot be detected afterwards: there is no intent record and no way to link a surviving exposure to a request.

### 8a.3 Mechanisms compared (grounded in existing repository capabilities; none selected)

| | **A. Extend the coalescing key** with the existing fields (claim, source, op, symbol, interval) | **B. Request-bound intent then completion** using the existing `access_log.jsonl` (and `corr_id`) | **C. Best-effort audit, stated honestly** (this draft's contract) |
|---|---|---|---|
| What it adds | A record for each distinct (source, op, symbol) over an interval, so per-resource exposure is no longer collapsed. | An intent line before P8/P9 and a completion line after P9, both carrying a Broker-generated request id and the full source/op/symbol-set/interval/purpose binding; an intent without completion marks an **unknown** outcome. | Nothing new. States exactly what survives (§8a.2). |
| Replay and index | Replay is unaffected (EV-6: `uncovered` is not used on replay). The derived index would need the new key dimensions, rebuilt from fields all present in existing records; historical chains under-represent per-symbol coverage because collapsed records were never written, so the first later request would write new records (conservative). `uncovered`'s signature and the test in EV-3 would change. | None for the Ledger. | None. |
| Cost | Up to one envelope per (symbol, source, op, interval) per request, each with a durable marker/write/fsync sequence; for a whole-territory quote request this is up to 910 envelopes. Not measured: NOT VERIFIED. | Two log appends per request; needs a durable append (the legacy writer has none, §8b). | none |
| What it still does not prove | Request identity (unless the Broker builds `corr_id` from a request id) and that any read completed. | That the client received the data; completion is "the Broker finished P9". | Request-level facts. |
| Governance | Changes **which exposure records are written** (lineage), although no record kind or schema changes. **Owner/architecture decision required (D-A).** | Introduces new record kinds and fields in an existing free-form log (it has no declared schema, `loader.py` 13–16) and gives the log an evidence role it does not have today (source-of-truth question). **Owner decision required (D-B).** A Ledger-side intent/completion would be a new event type: **not proposed; would need its own decision (D-C).** | None. |

**Draft 02 contract.** Unless and until the Owner approves D-A and/or D-B, the contract in force in this design is **C**, plus CS. No new event type, record schema, store, registry, journal or source-of-truth owner is introduced here, and none is silently chosen. The gap is stated: **exact, crash-safe, request-bound evidence of what was read is not achievable with the current capabilities without D-A or D-B.**

**Decisions needed for stronger evidence (not decided; none made here):**
* **D-A:** may the writer-side coalescing in `Ledger.expose` be keyed by more than claim and interval (using only existing record fields), accepting the replay/index/volume implications above?
* **D-B:** may `access_log.jsonl` carry a request id and an intent/completion phase, with a stated durable-append rule, and is it then an evidence source alongside the Ledger?
* **D-C:** (only if A and B are rejected as insufficient) may the Ledger gain a new record type? Not proposed.

## 8b. Audit delivery, crash and retry semantics (R3-02)

| Question | Answer in this design |
|---|---|
| Request identity | A Broker-generated request id (pattern `[A-Za-z0-9-]{8,64}`, same shape as `corr_id`), unique per accepted attempt. The client supplies no identity. An optional client-supplied retry token may be copied into the record as a non-authoritative note; it is not used for any decision. |
| Idempotency scope | None. There is no stored request table and none is added; retries are new attempts (see below). |
| When the audit record becomes durable | After the read (P10). It is therefore **never durable before authorization, exposure or data access**; the Ledger's CS (§8a) is what is durable before the read. A deny record is written at the point of denial. |
| Partial or failed reads | The outermost handler makes one write attempt with `allowed` false/true and a `reason` text using the **existing** keys. A read that fails after P8 leaves the interval covered and, if the write succeeds, a line saying the request failed. A crash leaves no line. |
| Crash | No recovery for the access log. Zero lines for a request is possible after any exit at B3-covered..B5. The Ledger's own uncertain-append recovery (`recover_uncertain`) concerns the Ledger file only and is an operator action. |
| Retry after an uncertain outcome | Always a new attempt with a new request id, a new exposure call (a no-op when covered) and a new audit attempt. Duplicate suppression is **not** provided. A client cannot learn from the Broker whether an earlier attempt read data. |
| Access-log append atomicity, locking, fsync | VERIFIED in the legacy writer (`loader.py` 13–16): the file is opened for append, one JSON line is written and the file is closed; **no lock, no fsync, no directory fsync**. Atomicity of concurrent appends and the effect of long lines (a request with many symbols can exceed the usual buffer size) are **NOT VERIFIED** (OS and filesystem behaviour). A Broker writer could add a lock and fsync; that would improve durability only, would not make the record exactly-once, and is part of D-B. |
| Cross-store atomicity | **None.** The Ledger append and the access-log append are independent writes; no transactional atomicity across them is claimed. |
| **Label** | **Best-effort.** Per request attempt: at most one write attempt, possibly lost. Per logical request across retries: zero or several lines. It is **not exactly-once, not at-most-once and not at-least-once** as a delivery guarantee. Supporting evidence: the writer's source (no lock, no fsync, §1.1) and the absence of any request table (§8a). |
| Existing fields vs. additions | The record keeps the existing keys. The additional keys proposed in Draft 01 (experiment id, unit, InvocationID, claim id, role, decision code) and the request id are an **extension of a free-form record** and are proposed, not approved (part of D-B). |

---

## 9. Legacy and cutover (design question 3.5)

* Legacy hypothesis records are never read by the Broker path, never converted and never interpreted as permission. The functions `_legacy_registry`, `_check` and the `hypothesis_id` parameters are legacy-path code. A request in the new path that carries `hypothesis_id` is `DENY BAD_REQUEST` (it is not ignored, so nothing looks as if it granted permission).
* **No fallback after cutover:** if the Broker is unreachable, the identity cannot be established or the Ledger cannot be read, the result is a denial, never a call into the legacy guard.
* New guarded authorization requires a **fresh explicit Ledger v3 registration** of the experiment with its claims and grants (token purposes, explicit symbols, intervals) and a valid launch record.
* **Current tracked state is unchanged by this task:** the active loader still uses the legacy guard exactly as in §1.1. This draft does not claim that the legacy path is disabled, replaced or scheduled; cutover requires an implementation, tests and independent review (DL-043 point 5).
* **Cutover mechanism (design detail):** the choice between legacy path and Broker path must not be selectable by the client (an environment variable would be). Proposed: the stub library is a separate module that has no legacy code; scripts are migrated one by one by changing the import, so the legacy `loader` module can stay untouched until the last script has moved. Which mechanism is used is left to the implementation task.
* Phase 1A `access_policy.decide()` / `registry/v2` is **not** wired as an authority and `attest()` is not exposed. The Broker uses only Ledger v3.
* **GUARD_FROM:** the legacy threshold (2026-08) has no counterpart in Ledger v3. The simplest fail-closed reading is that every Broker request needs a claim; the alternative (reads before the threshold bypass the Broker) would be a legacy-style permission. Which applies to non-guarded months is O-4, **OPEN and Owner-reserved: not inferred here. Implementation and cutover for periods before `GUARD_FROM` are blocked pending the Owner's disposition.**

---

## 9a. Mandatory pre-cutover enforcement gates (R3-03)

**No cutover may occur until every gate below has been independently verified on an authorized host review. These are not properties this design assumes; a Unix-socket API alone is not enforcement.** Source can show only which code paths exist; the actual operating-system permissions, unit settings and identities are **NOT VERIFIED** and are out of scope for this task.

| Gate | Requirement | Status |
|---|---|---|
| G-1 | Experiment/client processes cannot read the guarded data roots directly. | NOT VERIFIED |
| G-2 | Only the Broker identity has read access to the relevant data roots (`vision_5m`, `vision_funding`, `vision_premium`, `quotes_1m`). | NOT VERIFIED |
| G-3 | Experiment units cannot delegate or otherwise escape the cgroup identity boundary. | NOT VERIFIED |
| G-4 | The service UID and unit identity are sufficiently isolated (no shared UID between experiment units, the Broker and anything with data-root access). | NOT VERIFIED |
| G-5 | The Broker cannot be bypassed by an alternate loader or import path or by direct file access (see the inventory below). | NOT VERIFIED |

### 9a.1 Bounded inventory of source-visible direct paths (four data roots only; tracked `*.py`, `*.sh`, unit files; excluding `history/` and `archive/`)

The search looked for the four root names and read each match's neighbouring lines. It is **not** a repository-wide audit and may omit paths built indirectly. "Source-visible" means a path exists in the tracked source; it does not show that the path is used, or what permissions the process holds at runtime.

| Root | Guarded loader callers (legacy guard today) | Direct readers that do not use the loader (source-visible) | Writers (source-visible) |
|---|---|---|---|
| `vision_5m` | `loader.load` (28 call-site lines) | `data_contract/build_symbol_month_contract.py` (lines 33, 56); `audits/universe_checks_20261206.py` (14); `audits/vision_rest_arbiter.py` (31); `audits/vision_vs_raw_compare.py` (24) | `collectors/vision_5m_download.py` (25, 44); `collectors/vision_1d_download.py` reads an inventory file under this root (14) |
| `vision_funding` | `loader.load_funding` (3) | **`protocols/funding_contract.py` (combined reader/writer, see below)**: line 23 reads the saved file bytes, line 24 reads the saved `.CHECKSUM` file, line 26 opens the ZIP and parses its CSV. `protocols/funding_lines.py` defines the path constant and reads through the loader. | **`protocols/funding_contract.py`** (combined): creates the month directory (line 16), downloads when the file is absent (lines 18–20) and writes the ZIP and `.CHECKSUM` files (lines 21–22). Authorization is O-5 (Owner-reserved, OPEN). |
| `vision_premium` | `loader.load_premium` (1) | **`protocols/prem_contract.py` (combined reader/writer, see below)**: line 21 reads the saved file bytes, line 22 reads the saved `.CHECKSUM` file, line 23 opens the ZIP and parses its CSV. | **`protocols/prem_contract.py`** (combined): creates the month directory (line 14), downloads when the file is absent (lines 16–18) and writes the ZIP and `.CHECKSUM` files (lines 19–20). Authorization is O-5 (Owner-reserved, OPEN). |
| `quotes_1m` | `loader.load_quotes` (3: `exec1.py`, `exec2.py`, `exec1_report.py`) | `audits/quote_data_audit.py` (4); `audits/rs_bottom_robustness_exploratory.py` (10); `audits/rs_bottom_tier_net_exploratory.py` (11); `protocols/a1_2_measure.py` (168) | none found (the producer of this feed is outside the four-root search) |

**Combined reader/writer scripts (R4-01 correction).** Line numbers are those at the Draft 03 execution-start commit. Source proves, for each script:

| Script | Local path construction | Download and write (when the file is absent) | Local read of the saved file | Derived output |
|---|---|---|---|---|
| `protocols/funding_contract.py` | root constant line 4; per-month directory and file path line 16 | existence test line 18; network fetch lines 8–11 and 19; writes at lines 21–22 | bytes read line 23; `.CHECKSUM` file read line 24; ZIP opened and CSV parsed line 26 | sha256, checksum comparison, row count, first and last timestamp and gap figures (lines 23–30) |
| `protocols/prem_contract.py` | root constant line 5; per-month directory and file path line 14 | existence test line 16; network fetch lines 8–11 and 17; writes at lines 19–20 | bytes read line 21; `.CHECKSUM` file read line 22; ZIP opened and CSV parsed (two columns) line 23 | sha256, checksum comparison, row count, first timestamp and gap figures (lines 21–25) |

The local read happens on every processed file, whether the file was already present or has just been downloaded. Therefore these two scripts are **direct local readers of `vision_funding` and `vision_premium`** in the same sense as the other direct readers in the table, **as well as** network downloaders and writers into the same roots. They are not on the Broker path today and they read with the permissions of their own process.

This is a source classification only. It does **not** say that either script ran, was run on any data, or what runtime permissions its process holds (NOT VERIFIED). It does **not** map the download or the local statistics pass to READ, LIST or METADATA, does not migrate either script and does not change O-5, which stays **OPEN and Owner-reserved**; implementation and cutover for both workflows remain **blocked pending the Owner's disposition**. For gate G-5 these two scripts count as source-visible direct-read paths to two of the four roots; the inventory therefore now lists at least one source-visible direct reader for each of `vision_5m`, `vision_funding`, `vision_premium` and `quotes_1m`.

Observations (VERIFIED in source): (a) the loader's own docstrings state that direct reads "are not allowed in V3 code" — a convention, not enforcement; (b) every direct reader above, including the two combined reader/writer scripts, reads with the permissions of its own process, so G-1 and G-2 decide whether they keep working after cutover; whether they must move to the Broker or lose access is **not decided here**; (c) the legacy `loader` module stays importable and reads the roots directly (`loader.py` 10, 111) and keeps an environment override for the registry directory (line 11); the Broker must not import it and a client-side copy gives no protection unless G-1/G-2 hold; (d) the only tracked unit file is `collectors/systemd/pishadow-v3-exchangeinfo.service` (a collector with a placeholder service account); **no `pishadow-exp-*.service` unit and no unit setting for cgroup delegation, sandboxing or data-root access exists in tracked source outside tests** — NOT FOUND.

## 9b. Launch-record producer: minimum contract and trust boundary (R3-04)

**Status: Broker implementation is BLOCKED pending a separately reviewed launch-writer design.** No launch writer, supervisor, coordinator or experiment unit exists in tracked source (searches in Draft 01 and Draft 02; `CURRENT_STATE.md` line 64 records the same): **NOT FOUND**. Historical working drafts about such a component exist under `history/v3-baseline/`; they are frozen evidence, are marked NOT APPROVED in their own text, and are **not adopted** by this draft. This section states only what any producer must satisfy so the Broker's trust chain is not circular.

**Minimum contract (constraints for the future design; not a design of the producer):**

| # | Requirement | Grounding |
|---|---|---|
| L-1 | The producer accepts **no** experiment id, unit, InvocationID, PID, role, claim or time from any client or experiment process. It selects the experiment from a registered, REGISTERED-state Ledger record it is asked to start by a trusted caller, never from the process it starts. | DL-043 point 2 |
| L-2 | **Unit name:** the producer itself chooses the unit name and it must match the existing pattern `pishadow-exp-<id>.service`; every launch and every resume needs a **new, never reused unit name** (the ledger rejects reuse of a launch id, InvocationID or unit). | `ledger_v3.py` 31, 283–285, 303 |
| L-3 | **InvocationID:** read from the systemd manager for the unit the producer started (the same manager-attested source as trust-chain step T4), never from the started process. | §3.1 T4 (ASSUMPTION) |
| L-4 | **Lease and time:** the record's `lease_expires_utc` must equal the append time plus the smaller of `max_lease_s` and the time to expiry, computed from the same `now` the Ledger receives; the producer uses its own clock. | `ledger_v3.py` 286–288 |
| L-5 | **Ledger state machine:** `launch` only for an experiment that is REGISTERED; `resume` only for CLOSED_ABORTED or LEASE_LAPSED; one RUNNING launch per experiment; claims move to RESERVED by the existing rule. The producer calls the existing `Ledger.append`, handles `LedgerRuleError` and `LedgerDegraded` by **not** leaving a started unit unrecorded (it stops the unit), and bypasses no rule. | `ledger_v3.py` 275–306 |
| L-6 | **Stale or duplicate launches:** a failed or duplicate append means the unit is stopped; the producer never rewrites a record. After an uncertain Ledger outcome the producer does nothing further until the existing `recover_uncertain` operator action has resolved it. | `ledger_store.py` module docstring |
| L-7 | **Registered identity binding:** the producer is the only place that can check that what it starts matches the registration's `commit`, `tree`, `entrypoint` and `env_sha256`; the Broker's `find_launch` does not (O-8). Whether the producer performs this check is a design question for the launch-writer design. | `ledger_v3.py` 237–238, 455–463 |
| L-8 | **Ordering and fail-closed start-up:** the Ledger append is the commit point. A unit that runs before its launch record exists is denied by the Broker (`NO_ACTIVE_LAUNCH`), which is safe; the experiment must retry after the record exists. A launch record whose unit never started lapses by lease. | §3.3 |
| L-9 | **Close:** `close` needs the RUNNING launch id; lease lapse covers a producer that disappears. | `ledger_v3.py` 358–373 |
| L-10 | **Trust boundary:** the producer's Ledger writes and the Broker's exposure writes use the same Ledger file. Whether one process must be the single OS-level writer, or two writers sharing the Ledger lock are acceptable, is **not decided here** (O-13). | `ledger_store.py` docstring ("single logical writer") |

Anything beyond L-1 to L-10 (who starts the producer, how the UID is chosen, how registrations are authorized) belongs to the separate launch-writer design.

---

## 10. Smallest source changes (PROPOSED; none made)

| ID | File | Change | Behaviour change for existing callers/replay |
|---|---|---|---|
| S-1 | `data_contract/ledger_v3.py` | `resolve_claim` gains required `purpose`; compare with `claim['grants'][source]['purpose']` after `_access`. | None for replay. `resolve_claim` has no caller outside its own test module `data_contract/test_ledger_v3.py` (bounded search); those test calls would need the new argument. |
| S-2 | `data_contract/ledger_v3.py` | `resolve_claim` rejects `symbol is None`. | None for replay (`_access` unchanged). |
| S-3 | `data_contract/ledger_v3.py` | New pure helper that applies §4.2 (candidates, per-claim resolution, exactly-one rule). | Additive. |
| S-4 | `data_contract/loader.py` (or a new stub module) | Required `op`, `symbols`, `purpose` on the three `check_*` functions; purpose becomes a token; request/stub surface. | Callers must change at cutover (2 scripts, 3 quote callers, `load*` callers for the purpose token). |
| S-5 | new Broker module (location OPEN) | Socket server, identity chain (§3), claim selection, exposure, Broker-side data access, audit. | New component. |
| S-6 | Launch-record writer | **NOT FOUND** in tracked source. **Broker implementation is BLOCKED** until a separately reviewed launch-writer design exists that satisfies §9b (L-1 to L-10). | Blocking dependency. |
| S-7 | `data_contract/ledger_v3.py`, `ledger_store.py` | **Only if D-A is approved:** coalescing keyed by more than claim and interval. Not proposed; shown for completeness. | Changes which exposure records are written; replay unchanged (EV-6); `uncovered` and the test at lines 469–487 change. |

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
| V-11 | Exposure call fails after the first symbol | deny, no data; the interval stays covered; no claim of request-level evidence |
| V-12 | Ledger `LedgerDegraded`; Broker exception | deny; one audit-write attempt is made |
| V-13 | A failing audit write does not change the decision or the data returned | outcome unchanged; the failure is surfaced to the operator |
| V-17 | Covered-interval requests for a second symbol/source/op through the same claim | no new envelope; CS holds (interval in the global list before the read) |
| V-18 | Same `corr_id` retried after a written envelope / after a covered (unwritten) call | `DUPLICATE_ID` / accepted again (EV-5) |
| V-19 | Replay of a stored synthetic chain is unchanged by S-1 to S-3 | pass |
| V-14 | Legacy records present in the registry directory | never read; never permission |
| V-15 | Each `check_*` without declared `op`/`symbols`/`purpose` | `TypeError`, nothing sent |
| V-16 | Whole existing `test_ledger_v3.py` suite and the replay of a stored synthetic chain after S-1..S-3 | unchanged results |

The OS/systemd steps (T1–T5) cannot be fully tested without a host; they would need a separate, Owner-authorized host test and are NOT covered by V-1…V-16.

---

## 12. Open points, limitations and ambiguities

| ID | Point | Status |
|---|---|---|
| O-1 | No writer of `launch` records exists in tracked source; Broker implementation is BLOCKED pending a reviewed launch-writer design satisfying §9b. | NOT FOUND; blocking |
| O-2 | Purpose tokens versus the prose strings of the three quote callers; the token vocabulary and who defines it. | OPEN (design detail) |
| O-3 | Mapping file-period to ledger interval (month → `[first day 00:00Z, next month)`, day → `[day, day+1)`). The ledger deliberately does not encode source time semantics (`ledger_v3.py` line 11), so whether file-period equals data-time for each source is not established here. | OPEN; NOT VERIFIED |
| O-4 | Do reads before `GUARD_FROM` (2026-08) need a claim in the Broker path? Not inferred; not resolved by DL-043. Implementation/cutover for those periods is blocked. | OPEN; Owner-reserved |
| O-5 | Network download is not `READ/LIST/METADATA`; how the two download workflows are authorized is not inferred, not mapped to any operation and not resolved by DL-043. Those callers are not migrated; their implementation/cutover is blocked. | OPEN; Owner-reserved |
| O-6 | The exact field set a `METADATA` answer may contain (size, count, first/last timestamp, hash). | OPEN |
| O-7 | Multi-symbol quote files: possible reduction by filtering at read time; file layout. | NOT VERIFIED |
| O-8 | Identity is unit-instance level, not binary level. | By DL-043; recorded |
| O-9 | PID-only fallback leaves a residual race; kernel support for the preferred mechanism is not checked. | NOT VERIFIED |
| O-10 | Ledger exposure is claim-and-interval keyed (EV-2): after the first exposure, later symbols/sources/ops over a covered interval leave no record, so it is not request evidence (§8a). Stronger evidence needs D-A or D-B. | VERIFIED limitation; decision-gated |
| O-11 | Exclusive data-root read permission, non-delegated cgroup control and UID isolation are **mandatory pre-cutover gates G-1 to G-5** (§9a), not assumptions. | NOT VERIFIED; blocking for cutover |
| O-12 | The quote lock exists as two constants (`loader.py` 111, `registry_contract.py` 35); the Broker should read one, and the two can drift. | VERIFIED; observation |
| O-13 | Single OS-level Ledger writer versus a launch producer and the Broker both writing the Ledger (§9b L-10). | OPEN |
| O-14 | Stronger request-level evidence needs decisions D-A and/or D-B (§8a.3). | OPEN; decision required |
| O-15 | Durability and atomicity of the access-log append (no lock, no fsync; long-line behaviour) are NOT VERIFIED (§8b). | NOT VERIFIED |

Items O-4 and O-5 are **Owner-reserved** and remain OPEN; they are named for the independent reviewer and the Owner, not decided, not inferred and not resolved by DL-043. Decisions D-A and D-B (§8a.3) are likewise open. Nothing in this draft makes an Owner decision.

---

## 13. What this draft does not claim

It does not claim that anything is implemented; that the current loader is disabled; that any OS, kernel or systemd property holds on any host; that a real registry is compatible with the proposed token purposes or symbol lists; that any guarded or market data was read or may be read; or anything about runtime state. It does not claim that an exposure record proves a request or a completed read, that any audit record is delivered exactly once, that any data-root permission, cgroup or UID property holds, or that a launch producer exists. No test was run. Draft 03 additionally does not claim that the §9a.1 inventory is complete beyond its stated bounded scope, that either combined reader/writer script ran, or that any operation mapping for them has been decided.
