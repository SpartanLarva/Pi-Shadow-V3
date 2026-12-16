# PHASE 1C-0 / E2-D04
# Existing Infrastructure Reuse Assessment — Lab, V2 and OS

**Document:** Existing Infrastructure Reuse Assessment Draft 0.1  
**Date:** 2026-12-14  
**Target:** Lab `192.168.0.63` only (Production `192.168.0.213` not accessed)  
**Status:** READ-ONLY TECHNICAL AUDIT — PROPOSED / NOT APPROVED  
**Implementation authorization:** NOT AUTHORIZED  
**Production authorization:** NOT AUTHORIZED  
**Author:** Claude (internal team review, not an external audit). Claude authored the earlier C1–C3, C1 Proposal and OS Boundary documents reused here; independence is limited.

Labels: `VERIFIED IN SOURCE`, `VERIFIED ON LAB` (read-only command), `INFERENCE`, `NOT VERIFIED` (not established without a state-changing operation, a DB query, or a test; not performed), `OPEN`. Classifications: `REUSABLE`, `ADAPTABLE`, `MISSING`, `NOT VERIFIED`, `INCOMPATIBLE`.

---

## 1. Executive findings

1. **Premise note.** The task states V3 has no implementation code. In `/home/lab/pishadow_v3` there are untracked Ledger files (`data_contract/ledger_v3.py`, `ledger_store.py`, `strict_json.py`, `measure_ledger_v3.py`, `test_ledger_v3.py`) that earlier audits found to have tests and a measurement script as their only callers. They are not a production capability. Per task instruction no further V3 search was done; they are mentioned only as context. (`VERIFIED ON LAB`)
2. **V2 is a research pipeline, not a launch/process-control system.** In the V2 workers, dashboard and ops sources there is no Unix-socket/peer-credential code, no UID or account management, no `setuid`/`useradd`, no systemd-control call, and no process launcher. (`VERIFIED IN SOURCE`, §4)
3. **What exists and is active:** systemd supervision of nine loaded V2 services and two timers, all as user `lab`; a PostgreSQL-backed claim/attempt/expiry queue pattern with `FOR UPDATE SKIP LOCKED`; a worker liveness/progress helper distinguishing RUNNING from RUNNING BUT STALLED. (`VERIFIED IN SOURCE`, runtime facts `VERIFIED ON LAB`; persistence behavior `NOT VERIFIED` because no DB query was run.)
4. **What V3 can reuse as platform facilities:** systemd `Restart=` and timers; OS kernel peer credentials / D-Bus `EXTERNAL` as authentication primitives (generic, not deployed for V3); the claim/attempt/liveness patterns as design references.
5. **What must be adapted:** every reusable piece needs a V3-specific integration (receiver, pending-attempt anchor, UID lease semantics) and is bounded by accepted constraints, notably "no second journal, independent marker or naming registry" — using V2's PostgreSQL queues as a pending-attempt store would be a second durable store and is an owner decision, not assumed here.
6. **What is genuinely missing within the inspected scope:** an OS-authenticated launch-request interface (C1); a durable pending-attempt identity and request→process→InvocationID correlation (C2); a UID allocator and lease lifecycle authority (C3); Coordinator-level reconciliation of uncertain outcomes.
7. **Existing V2 dashboard is not a candidate for C1:** `uvicorn --host 0.0.0.0 --port 8090` with POST approval endpoints and no authentication indicators in source (§5). Classified `INCOMPATIBLE` for launch intake; its effective exposure and auth are `NOT VERIFIED` (firewall and reverse proxy not inspected).
8. The earlier C1 conclusion (`MINIMAL V3 C1 CAPABILITY REQUIRED`) is unchanged. No topology is selected; D-02.A remains OPEN.

---

## 2. Actual V2 repository identity and Git baseline (`VERIFIED ON LAB`)

- Path `/home/lab/research_platform_v2`; remote `origin` `https://github.com/SpartanLarva/Lab_V2.git`.
- Branch `main`, HEAD `e56bcb22098434949c0a92e9f97aedfa14408a42` (commit date 2026-11-11T09:29:19Z, "mc_reject/mc_return: само ready …").
- `git status --short`: 0 entries (clean).
- Tracked files: 508 (tests 141, docs 126, workers 103, ops 91, dashboard 3, plus schema and 40 migration SQL files). `workers/` has 100 `.py` files.
- V3 repo is separate: `/home/lab/pishadow_v3` HEAD `d0f4d1581f08df5c54cec14849de086327051f23` (unchanged by this task).
- No other V2 checkout found under `~/pishadow*`, `~/research_platform*`, `/opt/pishadow*`.

---

## 3. Inspected Lab runtime and service inventory (`VERIFIED ON LAB`)

Commands: `systemctl list-units 'pishadow-*' --all`, `systemctl show` (queries), `ps -eo pid,ppid,user,etimes,args --forest` (filtered), `journalctl -u … -n 2`, unit-file reads (no environment values; `EnvironmentFile` contents not read), `ss -tln`.

| Unit | State | User | Restart | Executable | Evidence of progress (journal) |
|---|---|---|---|---|---|
| `pishadow-collector.service` | active/running | lab | on-failure (60 s) | `workers/v2_collector/collector_runner.py` | 2026-12-14 15:43 whale adapter writes |
| `pishadow-collector-5m.service` | active/running | lab | always (60 s) | `collector_5m_runner.py` | not sampled |
| `pishadow-discovery.service` | active/running | lab | always (300 s) | `workers/discovery_worker.py` | 15:42 "scanned 175/375 symbols" |
| `pishadow-observation.service` | active/running | lab | always (3600 s) | `workers/observation_worker.py` | 15:39 "scan complete … Sleeping 3600s" |
| `pishadow-shadow-collector.service` | active/running | lab | always (10 s) | `workers/shadow_collector.py` | 15:34 collection round |
| `pishadow-liquidations-ws.service` | active/running | lab | always (30 s) | `run_liquidations_ws.py` | not sampled |
| `pishadow-quotes-ws.service` | active/running | lab | always (30 s) | `quotes_ws.py` | not sampled |
| `pishadow-dashboard.service` | active/running | lab | always | `python3 -m uvicorn app:app --host 0.0.0.0 --port 8090` | started 2026-12-12 06:30 |
| `pishadow-feature-builder.service` | activating (oneshot) | lab | no | `workers/v2_feature_builder.py` (timer-driven) | running at inspection |
| `pishadow-v3-exchangeinfo.service` | inactive/dead (oneshot, timer-driven) | lab | — | `collectors/exchange_info_snapshot.py` | — |
| timers | `pishadow-feature-builder.timer` active/running; `pishadow-v3-exchangeinfo.timer` active/waiting | — | — | — | — |

- Only nine `pishadow-*` units were loaded; about 38 unit files exist in `/etc/systemd/system` (earlier audit), the others are not loaded.
- All inspected units: `User=lab`, `NRestarts=0`, `WatchdogUSec=0` (no watchdog configured), no `pishadow-exp-*` unit exists anywhere.
- Process tree: each service process has parent PID 1; no launcher, broker or coordinator process; no process owned by a user other than `lab` among the filtered set.
- Listening: TCP `0.0.0.0:8090` (dashboard) and `127.0.0.1:5432` (PostgreSQL). (`ss -tln`)
- `/etc/pishadow/db.env` is `-rw-r----- root:lab` (DB credentials file; contents not read).
- Dashboard log source shows an outbound `ssh BatchMode` call to the Production host in `dashboard/app.py:956-962` (reads a runtime parameters file). Production was not accessed by this task; noted only as a source fact.

Not inspected: the other ~29 unloaded unit files' content, resource limits, firewall rules, PostgreSQL contents, effective restart behavior under fault.

---

## 4. Component inventory with callers and consumers

Chain: Definition → Import → Callers → Producer → Consumer → Runtime → Persistence → Identity → Authorization → Failure.

| Component | Definition | Imported by | Actually called | Producer / consumer | Runtime | Persistence | Identity / authorization | Failure behavior |
|---|---|---|---|---|---|---|---|---|
| `workers/heartbeat.py` (147 lines; `record_start`, `heartbeat`) | yes (`:1-70` read) | 22 modules (incl. `discovery_worker`, `observation_worker`, `shadow_collector`, `collector_runner` reference it) | referenced by the running services' files (grep counts 7/3/3/7) | writes `main.worker_heartbeat` / dashboard and `ops` read it | services running; DB writes `NOT VERIFIED` (no DB query) | PostgreSQL row per worker (`ON CONFLICT (worker_name) DO UPDATE`) | DB DSN from env; user `lab`; no caller authorization | writes in try/except (source); liveness only |
| `workers/queue_guard.py` (41 lines; `expire_exhausted`) | yes (`:1-41` read) | 6 workers (hypothesis, economic, validation, triage, research, calibration) | called in the same transaction before claim (e.g. `research_worker.py:~107`) | updates queue rows (`completed_at`, `outcome`, `last_error`) | those workers: `pishadow-*` services other than the nine loaded were not running at inspection | PostgreSQL | worker DB role | exhausted items (attempt_count ≥ 5, no live lease) closed visibly with `max_attempts_exceeded` |
| Queue claim pattern (`research_worker.py:96-150`, `hypothesis_worker.py:~119`, `validation_worker.py:~403`, `triage_worker.py:~226`, `economic_worker.py:~153`, `calibration_worker.py:~177`) | yes | internal | called by those workers | `UPDATE … WHERE id=(SELECT … FOR UPDATE SKIP LOCKED LIMIT 1) RETURNING`, sets `claimed_by` (`uuid4` prefix), `claimed_at`, `claim_expires`, `attempt_count+1` | the corresponding units were not among the nine loaded; runtime use `NOT VERIFIED` | PostgreSQL tables with `BIGSERIAL id` (`pishadow_v2_schema.sql:259-295`, e.g. `hypothesis_queue` `:277-285`) | worker DB role | crash recovery by claim expiry then re-claim (at-least-once) |
| `dashboard/app.py` HTTP API | yes | — | uvicorn on `0.0.0.0:8090` | POST `/api/candidates/{id}/approve|reject|return` (`:519,576,609`), `/api/approval/approve|reject|return` (`:2685,2754,2782`) | running (journal 2026-12-12) | writes candidate status to DB | user `lab`; **no auth/middleware/401/403 found** by grep (`add_middleware|Depends|HTTPBasic|status_code=40[13]` none) | input validation 400 on bad UUID |
| `ops/check_system.py` | yes | — | operator CLI | `systemctl is-active` queries (`:77-80`) | manual | none | operator | read-only |
| systemd (`Restart=`, `RestartSec=`, timers) | OS | n/a | active for the units above | restarts processes, fires timers | active (`NRestarts=0` everywhere) | unit state in manager (not durable across reboot except enablement) | root-owned unit files; processes run as `lab` | restart on failure/always; restart behavior unexercised in observed counters |
| `lifecycle_worker.py` | yes (`:1-25`) | — | `pishadow-lifecycle` unit (not loaded) | no status transitions by design (D-N5V2-SEL) | not running | — | — | — |

Absent (zero grep hits in `workers`, `dashboard`, `ops`): `SO_PEERCRED|AF_UNIX|socketserver|LISTEN_FDS|sd_notify`; `setuid|setgid|useradd|adduser|getpwnam|os.getuid|chown`; `StartTransientUnit|systemd-run`. `subprocess` appears only in `dashboard/app.py:956` (ssh), `ops/check_system.py`, and a handful of `ops/` scripts. (`VERIFIED IN SOURCE`)

---

## 5. C1 assessment — trusted launch-request intake

| Requirement | Existing | Evidence | Classification |
|---|---|---|---|
| OS-authenticated request interface | none in V2; none in V3 (earlier audits) | §4 absent list; `ss -xl` earlier (no V3/launch sockets) | `MISSING` |
| Requester identity/authorization separation | single account `lab` for operator, user manager, session bus and units; sudoers and local polkit rules unreadable | OS Boundary Audit Draft 0.1 (SHA `72909ab7…`), C1 Proposal Draft 0.2 | `MISSING` in inspected scope; sudoers/local polkit part `NOT VERIFIED` |
| V2 dashboard HTTP API as intake | exists and runs | `app.py:519-2782`, `ss -tln` | `INCOMPATIBLE` (all-interface network listener, no authentication indicators; no kernel-authenticated requester identity; purpose is Human Review, not launch); effective exposure/auth `NOT VERIFIED` |
| Kernel peer credentials / D-Bus `EXTERNAL` | platform primitives present (Python 3.14.4 `socket.SO_PEERCRED`; `<auth>EXTERNAL</auth>` in `/usr/share/dbus-1/system.conf`) | C1 Proposal §5, OS Boundary Audit §3D | `ADAPTABLE` as primitive only: needs a receiver component and owner decisions (principal, policy, transport); no V3 consumer exists |
| Pure request/record validators | `ledger_v3.prepare`, `registry_contract`, `access_policy.decide` (V3, untracked/tracked, no production caller) | earlier audits; C1 Proposal §4 | `ADAPTABLE` for syntax/state pre-check only; do not authenticate |
| Privilege separation | none: all processes uid 1000 | `systemctl show` User=lab for all | `MISSING` |

Satisfies: part of C1-C (validation before side effects) only. Required adaptation: a receiver that obtains requester identity from the kernel and calls the validators. This does not select a mechanism.

---

## 6. C2 assessment — durable attempt identity and correlation

| Requirement | Existing | Classification and limits |
|---|---|---|
| Unique operation IDs | V2 queue `BIGSERIAL id` plus `claimed_by` random token per claim (`research_worker.py:~120`) | `ADAPTABLE` as pattern only. IDs are queue-row ids, not launch-attempt identities; no mapping to `launch_id`/`launch_attempt_ref` (OPEN) |
| Durable job record before side effects | V2 queue rows exist before processing | `ADAPTABLE` as pattern. Using a V2 PostgreSQL table as a V3 pending-attempt store would create a second durable store besides the Access Ledger; the accepted constraint "no second journal, independent marker or naming registry" makes this an owner decision. Not assumed |
| Retry/duplicate handling | claim + `attempt_count` + `queue_guard` ceiling | `ADAPTABLE` for items that are safe to redo; for external side effects (UID, systemd) the pattern re-executes after claim expiry (at-least-once) so duplicate side effects are possible; not idempotent (`INFERENCE` from source) |
| Crash/restart discovery | outstanding items = `completed_at IS NULL` rows with expired claim (source) | `ADAPTABLE` pattern; runtime not demonstrated (no DB query) → `NOT VERIFIED` |
| Correlation request → process → systemd InvocationID | none in V2; V3 Ledger records `invocation_id` only at append | `MISSING` |
| Pre-activation durable identity | none | `MISSING` |

---

## 7. C3 assessment — UID allocation and lease lifecycle

| Requirement | Existing | Classification and limits |
|---|---|---|
| UID pool / allocator authority | none in V2 source or Lab (no accounts besides 1 regular, 32 system, root, 1 high UID) | `MISSING` |
| Account/UID lifecycle management | OS tooling exists (not used by V2); `/etc/login.defs`: `UID_MIN 1000`, `UID_MAX 60000`, `SUB_UID_MIN 100000` `SUB_UID_MAX 600100000` `SUB_UID_COUNT 65536` | platform facts only; no pool defined → `MISSING` as a V3 capability |
| systemd `DynamicUser=` | present in system units (`capsule@`, `chrony-wait`, `xfs_scrub*`); `io.systemd.DynamicUser` userdb socket present; systemd 259 | `NOT VERIFIED`: the UID lifetime is tied to the unit, with no durable lease record, expiry or quarantine semantics demonstrated, and its reuse behavior was not tested. Whether it can coexist with the accepted per-invocation UID-pool lease (HD-E2-09) and with "UID alone is not authorization" is unassessed. No mechanism is proposed |
| User-namespace mapping | `/etc/subuid` and `/etc/subgid`: `lab:100000:65536` | `NOT VERIFIED` for use; platform fact only |
| Lease persistence, concurrency, release/expiry/quarantine | V2 queue lease (`claim_expires`) is a work-claim lease, not a UID lease | `MISSING` for UID; the work-claim pattern is `ADAPTABLE` as a reference only |

---

## 8. Coordinator lifecycle assessment

| Capability | Existing | Classification |
|---|---|---|
| Service supervision/restart | systemd `Restart=always|on-failure`, `RestartSec` active on eight units; `NRestarts=0` (restart behavior unexercised in observed counters); no watchdog | `ADAPTABLE` (platform facility; applicable to a persistent design if one is ever selected; no V3 service uses it; D-02.A OPEN) |
| Scheduling / on-demand trigger | active timers (`feature-builder`, `v3-exchangeinfo`) | `ADAPTABLE` (platform facility; trusted-trigger authenticity unaddressed) |
| Liveness vs stall (RUNNING vs RUNNING BUT STALLED) | `heartbeat.py` semantics (`:1-30`): three levels; stall = recent `last_seen` + old `last_progress_at` + queue > 0 | `ADAPTABLE` (library/pattern; V2 DB-backed; runtime DB writes `NOT VERIFIED`) |
| Queues/workers/job managers | V2 DB queues and workers | `ADAPTABLE` as pattern only (see C2) |
| Failure detection and reconciliation of uncertain outcomes | none in V2; V3 Ledger has same-writer `recover_uncertain()` only at Ledger-append level (no caller; trigger/procedure OPEN and NOT AUTHORIZED) | `MISSING` at Coordinator level |
| Durable progress and retry | queue `attempt_count`, `queue_guard` | `ADAPTABLE`; does not preserve uncertain outcomes |

---

## 9. Persistence and recovery assessment (source only; no DB query)

| Property | V2 queue/claim store (source) | Evidence | Demonstrated at runtime |
|---|---|---|---|
| Unique operation identity | `BIGSERIAL` row id | `pishadow_v2_schema.sql:259-295` | `NOT VERIFIED` |
| Atomic state transitions | single `UPDATE … WHERE id=(SELECT … FOR UPDATE SKIP LOCKED …)` | `research_worker.py:~107-130` | `NOT VERIFIED` |
| Concurrency control | row locks, `SKIP LOCKED`, claim expiry | same | `NOT VERIFIED` |
| Crash recovery | claim expires → re-claim; attempt ceiling | `queue_guard.py:1-41` | `NOT VERIFIED` |
| Idempotent retry | not provided for external effects | `INFERENCE` | — |
| Outstanding-operation discovery | queries on `completed_at IS NULL` | source | `NOT VERIFIED` |
| Uncertain-outcome preservation | none (`outcome`/`last_error` text only; exhausted items closed) | `queue_guard.py` | — |

No DB query was executed. If DB evidence were needed (for example whether queue tables show reclaimed or stuck claims at runtime), the exact read-only queries and reason would have to be reported first; none is proposed now.

---

## 10. Classification matrix

| # | Capability | Class | V3 requirement it could address | Required adaptation |
|---|---|---|---|---|
| 1 | OS-authenticated launch intake interface | `MISSING` | C1-A | new receiver (design decision OPEN) |
| 2 | Requester identity/authorization separation | `MISSING` (sudoers/local polkit `NOT VERIFIED`) | C1-A, authorization | owner decisions on principal/policy |
| 3 | V2 dashboard HTTP API | `INCOMPATIBLE` for C1 | — | not reusable for launch intake |
| 4 | Kernel peer credentials / D-Bus EXTERNAL | `ADAPTABLE` (primitive) | C1-A | receiver + owner decisions |
| 5 | Pure validators (`prepare`, `decide`, `registry_contract`) | `ADAPTABLE` | C1-B/C | wire behind authenticated entrypoint; they do not authenticate |
| 6 | Work-queue claim/attempt pattern (V2 Postgres) | `ADAPTABLE` (pattern) | C2, C4 | adaptation limited by the no-second-journal constraint; owner decision |
| 7 | Pre-activation durable attempt identity | `MISSING` | C2 | — |
| 8 | Request→process→InvocationID correlation | `MISSING` | C2 | — |
| 9 | Idempotent retry for external side effects | `MISSING` | C2/C10 | — |
| 10 | UID allocator / lease lifecycle authority | `MISSING` | C3 | — |
| 11 | systemd `DynamicUser=` | `NOT VERIFIED` | C3 (unassessed) | would need lifetime/lease/quarantine assessment |
| 12 | subuid/subgid mapping | `NOT VERIFIED` | C3 (unassessed) | — |
| 13 | systemd `Restart=` supervision | `ADAPTABLE` (platform) | C5 (persistent) | Coordinator-specific design; D-02.A OPEN |
| 14 | systemd timers | `ADAPTABLE` (platform) | C5 (on-demand) | trusted trigger/missed-run detection |
| 15 | Heartbeat/stall semantics | `ADAPTABLE` | C5, stall detection | V3-specific store/placement; runtime `NOT VERIFIED` |
| 16 | Coordinator-level reconciliation of uncertain outcomes | `MISSING` | RD/C6, C7, C11 | — |
| 17 | Ledger-level same-writer recovery | `NOT VERIFIED` (code exists, untracked, no caller) | C7 | trigger/procedure OPEN, NOT AUTHORIZED |

No row is `REUSABLE` as-is for a V3 launch responsibility. Rows 13–15 are active in V2 runtime but are platform facilities or patterns, not V3 components.

---

## 11. Evidence limitations

- Read-only commands only; no DB, Ledger, UID-pool, service, permission, source or configuration change; no tests; no launch requests; no Production access.
- V2 callers were traced by grep counts and targeted reads, not by a full static call graph. Unit-file contents beyond the nine running units were not read. Environment values and `EnvironmentFile` contents were not read.
- Runtime persistence and failure behavior were not demonstrated: no DB query was run, and no fault was induced. `NRestarts=0` means restart behavior has not been observed, not that it works.
- Dashboard authentication: absence of indicators in `app.py` by grep is not proof of no network-level or proxy protection; firewall and proxy were not inspected.
- Reused evidence (not re-run): C1–C3 Audit Draft 0.1, C1 Proposal Draft 0.2 (SHA `886721672a67086b55b1154f6f3a6b162bbdd7d1fead1002f084b0104717923d`), OS Authorization Boundary Audit Draft 0.1 (SHA `72909ab7234382e7079af1052b5f816dd351ad4b946b305f66acc1f781a5c53d`).
- Line references marked `~` were read from a range output and not re-counted individually.
- Reproduction: run the listed read-only commands on Lab (`git -C ~/research_platform_v2 rev-parse HEAD`, `systemctl list-units 'pishadow-*' --all`, `systemctl show`, `ps -eo … --forest`, `ss -tln`, `grep` patterns above).

---

## 12. Minimal technical recommendation

This is a technical observation, not a decision or topology selection.

1. **Do not build new supervision.** If a persistent Coordinator is ever selected, systemd `Restart=` and, if needed, `WatchdogSec` are existing facilities; heartbeat/stall semantics already exist as a V2 pattern. Whether they suffice is unproven (`NRestarts=0`, no watchdog configured).
2. **Do not reuse the V2 dashboard API for intake.** It is `INCOMPATIBLE` as a launch-request interface.
3. **Reuse the existing validators and OS authentication primitives behind a new receiver.** The receiver is the only part of C1 that is genuinely missing; its principal, policy and transport remain owner decisions.
4. **Treat V2's queue claim/attempt pattern as a design reference for C2, not as a store**, until the owner decides whether any durable store besides the Access Ledger is permitted for pending-attempt identity.
5. **Genuinely missing, with no existing capability to reuse:** pre-activation durable attempt identity and correlation; UID allocation and lease authority; Coordinator-level reconciliation of uncertain outcomes. `DynamicUser=` and subuid are the only existing UID-related facilities and remain `NOT VERIFIED`.
6. A further targeted check would be justified only if the owner wants these resolved with runtime evidence: (a) read-only DB queries for queue claim behavior (exact queries and reason to be reported before execution); (b) a bounded assessment of `DynamicUser=` lifetime/reuse semantics from documentation and unit sources (no test); (c) privileged read of sudoers/local polkit rules (owner-authorized).

### Central question — what V3 can reuse, adapt, and what is missing

| Level of proof | Items |
|---|---|
| Proven in source | V2 queue claim/attempt/expiry pattern; heartbeat/stall semantics; V3 pure validators (untracked Ledger code and tracked `access_policy`/`registry_contract`); absence of IPC/UID/launch code in V2 |
| Proven to have actual callers | heartbeat (22 importers, referenced by running services); queue claim in six workers; `queue_guard` (6 importers); V2 dashboard API (running listener); V3 validators: tests/measure only, no production caller |
| Proven active in runtime | systemd supervision (9 loaded units, `Restart=` set, `User=lab`), 2 timers, dashboard listener `0.0.0.0:8090`, service progress in journals |
| Persistence and failure behavior demonstrated | none: no DB query, no fault test |
| Assumptions | that V2's PostgreSQL queue behavior applies to V3; that `DynamicUser=`/subuid fit the UID lease model; that systemd restart behavior is sufficient; that a V3 receiver can be built from kernel peer credentials |

---

## 13. Explicit non-authorization

This document authorizes no implementation, production use, service, socket, account, group, UID operation, DB or Ledger access, systemd or permission change, test, commit or push. It does not select a Coordinator topology (D-02.A remains OPEN), a requester principal, transport, process model or authorization policy, and it does not decide D-01, D-02.B, D-02.C or D-03. No DB, Ledger or UID-pool state was read or modified; no service was started, stopped, restarted, reloaded, enabled or disabled; no user/group/UID was created or changed; no launch request was made.

Preserved without reinterpretation: HD-E2-D04-ABORT-02 (responsibility boundary only); HD-E2-09; UNIT-IDENTITY-03 Option A; UNIT-SCOPE-05 Option B; ORDER-04 Option A (event order only); OS-level Access Ledger sole-writer requirement; `recover_uncertain()` same-writer responsibility (trigger/procedure OPEN and NOT AUTHORIZED); UID-pool authority scope (UID allocation and lease lifecycle only; no Ledger mutation; no scientific launch authorization); E2 read-only; Broker authorization principal `(unit, InvocationID)`; UID alone is not authorization; no second journal, marker or naming registry; Human Approval is the only production gate. The two documentary classification discrepancies (Access Ledger single launch-authorization source; wider E2 design vs ORDER-04 gate) remain preserved and unresolved.

| Item | Status |
|---|---|
| D-02.A | OPEN |
| E2-D04 | OPEN |
| G0-VAL-E2 | OPEN |
| G0 | OPEN |
| D6.6b | NOT APPROVED |
| Implementation | NOT AUTHORIZED |
| Production | NOT APPROVED |
| Pre-start Ledger append | NOT AUTHORIZED |
| Broker Draft 0.6 §3 | NOT ADOPTED |

**Document status:** PROPOSED / NOT APPROVED — evidence record and technical observation. Not an owner decision.