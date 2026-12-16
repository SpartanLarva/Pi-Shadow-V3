# PHASE 1C-0 / E2-D04 — Targeted Existing-Capability Audit for C1–C3

**Document:** C1–C3 Existing-Capability Audit Draft 0.1
**Type:** READ-ONLY V3 REPOSITORY SOURCE AUDIT — `PROPOSED / NOT APPROVED`
**Date:** 2026-12-14
**Architecture selection:** NOT REQUESTED and NOT MADE. **Implementation:** NOT AUTHORIZED.

Tags: `VERIFIED IN SOURCE` (read directly, file:line) · `INFERENCE` · `OPEN` · `NOT PROVEN` · `NOT RECHECKED`.

## 1. Executive verdict

| Capability | Verdict |
|---|---|
| C1 — trusted launch-request intake | `MINIMAL V3 CAPABILITY REQUIRED` |
| C2 — durable pending-attempt identity and correlation before systemd activation | `MINIMAL V3 CAPABILITY REQUIRED` |
| C3 — UID allocation and lease lifecycle authority | `MINIMAL V3 CAPABILITY REQUIRED` |

The previous conclusion of three minimal V3 capabilities **remains supported within the searched scope**. No previous negative finding was contradicted. Two were narrowed (§8). The previously untraced `loader.load()` call sites are now traced (§4): they are data-read guards in measurement scripts, not launch intake. Reusable library pieces exist and are listed per capability (§9). None of them is a production capability, because none has a production caller.

## 2. Current source baseline and Git state

| Item | Value (`VERIFIED IN SOURCE` via read-only git/stat/sha256sum) |
|---|---|
| Repository | `/home/lab/pishadow_v3` |
| HEAD | `d0f4d1581f08df5c54cec14849de086327051f23` (same as the previous baseline) |
| Tracked files | 274 (`git ls-files`) |
| `git status --short` | ` M docs/incidents/2026-12-08-holdout-metadata-read.md` (+17 lines, not relevant to C1–C3); untracked: `data_contract/{ledger_store.py, ledger_v3.py, measure_ledger_v3.py, strict_json.py, test_ledger_v3.py}`, `docs/V3_PHASE_1B_LEDGER.md`, 12 files under `protocols/results/`, `review_archives/` |
| `ledger_v3.py` | untracked; 487 lines; 21,095 B; mtime 2026-12-08 19:24 UTC; SHA-256 `2de491f334747e2f6426a4ac406b1491767e351b7953709e7989e02b7abe2829` |
| `ledger_store.py` | untracked; 442 lines; 20,551 B; mtime 2026-12-09 05:09 UTC; SHA-256 `07a8ee208f41a2fcca49d26017e64790d9ef8f6101bd0751b62d57b75a5c6f8c` |
| `strict_json.py` | untracked; 104 lines; 3,284 B; mtime 2026-12-08 19:24 UTC; SHA-256 `7196e351db4c7a2ac17ba99263bf359ac58ceacd6f772b4ba6d114f8e3a2c76a` |
| Tracked and relevant | `data_contract/{access_policy.py, registry_contract.py, loader.py, test_access_policy.py}`, `registry/{register_hypothesis.py, test_loader_guard.py, hypotheses.jsonl, access_log.jsonl}`, `collectors/systemd/*`, `docs/V3_PHASE_1A_ACCESS_POLICY.md` |

**Changed since the previous inspection?** No earlier hashes of the three untracked files were recorded in the material available to this audit, so a hash comparison is `NOT RECHECKED`. `INFERENCE`: the mtimes (2026-12-08 and 2026-12-09) pre-date the previous 2026-12-14 inspection, so no modification after that inspection is indicated. Line numbers cited in earlier drafts for these files (`ledger_v3.py` 279–285, `ledger_store.py` 156–157 and 214–271) match the current files.

## 3. Scope and exclusions

- Searched: 151 tracked and untracked text-like files (`.py .sh .md .txt .json .service .timer` and similar), excluding `review_archives/`, `__pycache__`, parquet/npz/csv data, `protocols/results/` and the 10 MB `access_log.jsonl` (its key structure was read only).
- Method: grep of identifier, primitive and token patterns; direct reading of `loader.py`, `access_policy.py`, `register_hypothesis.py`, the launch path of `ledger_v3.py`, the append and load paths of `ledger_store.py`, and the two V3 docs.
- Not done: no tests or benchmarks, no execution of any V3 script, no DB access, no systemd, `/proc`, UID/account, permission or host inspection, no V2 or host-wide inspection, no new file in the repository. This report is written outside the repository (`/tmp/Project/R10.13/`).
- All negative findings are bounded to this scope and these patterns. They are not host-wide or V2 absence claims.

## 4. C1 findings — trusted launch-request intake

### 4.1 `loader.load()` and related call sites (the previously untraced item)

`VERIFIED IN SOURCE`: in `protocols/*.py` there are 27 `loader.load(`, 3 `loader.load_funding(`, 1 `loader.load_premium(` and 1 `loader.load_quotes(` call sites (grep). Examples: `protocols/abs_h2_run.py:20,73`, `protocols/exp0002_events.py:22,27`, `protocols/volpkg_run.py:15,23`, `protocols/exec2.py:6`. The importing scripts are measurement scripts for completed protocols (`import loader` in `abs_h2_*.py`, `exp0002_*.py`, `funding*.py`, `volpkg*.py`, `clustering1_data.py`, `exec2.py`). None passes a `hypothesis_id` in the grepped call lines; the months they use (e.g. `MONTHS=['2026-0%d'%i for i in range(1,7)]`, `abs_h2_placebo_count.py:9`; `range(1,8)`, `exp0002_events.py:8`) are before `GUARD_FROM='2026-08'` (`loader.py:7`). `INFERENCE`: these calls need no registered hypothesis.

What `loader.py` is (`VERIFIED IN SOURCE`):

- A holdout **data-read guard**. `_check` (`loader.py:16–28`) requires a `hypothesis_id` registered in the legacy `registry/hypotheses.jsonl` only for months `>= 2026-08`, and checks the file SHA-256 and `allowed_months`. It reads no experiment launch state.
- `_log` (`loader.py:10–13`) records `getpass.getuser()` (`:12`), `sys.argv` and the script hash, with a plain `open(...,'a')` append (`:13`): no flock, no fsync. The `user` value is not an authenticated identity. In `access_log.jsonl` all 32,845 entries have `user='lab'`.
- It never imports `access_policy`, `registry_contract`, `ledger_v3` or `ledger_store` (import grep, §7).

### 4.2 Other candidates

| Candidate | Evidence | Finding |
|---|---|---|
| `access_policy.attest()` | `access_policy.py:31–33`; docstring `:4–6` | "NOT a security boundary"; any in-process code can call it. Not an authentication mechanism. |
| `access_policy.decide()` | `access_policy.py:60–138` | Pure decision layer (no filesystem, logging or clock; `:1`). Verifies a caller-built `VerifiedIdentity` against already-parsed registry records. No caller outside `test_access_policy.py`. |
| `registry/register_hypothesis.py` | `:1–13` | CLI that appends a legacy hypothesis record (`:12–13`, plain append, no fsync, no lock). It rejects a duplicate `id` (`:11`). The "clean git file" check is skipped when `PISHADOW_REGISTRY_DIR` is set (`:8`). It registers hypotheses for data reads, not launches. |
| `ledger_v3.prepare` (`launch`/`resume`) | `ledger_v3.py:273–304` | Validates a launch record against State: the experiment must be `REGISTERED` (`:276–277`), launch_id/invocation_id/unit must be unused (`:283–285`), and the lease must match (`:286–288`). Library only; reached through `Ledger.append` (`ledger_store.py:381`), which is called by tests and `measure_ledger_v3.py` only. |
| Launcher / broker / coordinator / CLI request path | grep for `launch_attempt_ref`, `uid_lease_ref`, `target_uid`, `pidfd`, `GetUnitBy`, `InvocationID`, `systemctl`, `systemd-run`, `socket.`, `SCM_`, `Popen` and web-framework names, outside the Ledger tests | No match in V3 code. `SO_PEERCRED` appears only in the design text of `docs/V3_PHASE_1A_ACCESS_POLICY.md:20,48`. Docs state "No broker, launcher, OS users, units, sudoers" (`V3_PHASE_1A_ACCESS_POLICY.md:3`; `V3_PHASE_1B_LEDGER.md:3–4`). |

### 4.3 Per-question table (required evidence)

| Question | Finding |
|---|---|
| Who can invoke it? | `loader.load` — any Python process that imports it. `access_policy`/Ledger — nothing outside tests. No launch entrypoint. |
| Who is authenticated? | Nobody. `getpass.getuser()` is a label; `attest()` is forgeable in-process. |
| Can the caller forge the identity? | Yes for `loader` (self-reported `hypothesis_id`, argv) and for `attest()` (documented limit). The Ledger authenticates nothing (`V3_PHASE_1B_LEDGER.md:86`). |
| What request is accepted? | `loader`: a symbol/month list, optional `hypothesis_id`. Ledger: a pre-formed record dict. No launch request type exists. |
| Is the experiment checked as launchable? | Only inside `ledger_v3.prepare` at append time; no caller in production code. |
| Are duplicates detected? | At append time only (`ledger_v3.py:283–285`). Not before UID or systemd effects. |
| Can rejection happen before UID or systemd effects? | No V3 launch path exists to order against. `prepare` is pure and could be invoked pre-effect, but nothing invokes it. `INFERENCE`. |
| Used in a real V3 launch path? | No. No launch path exists in the searched scope. |

**C1 verdict: `MINIMAL V3 CAPABILITY REQUIRED`.** Reusable parts (library only, no production caller): `access_policy.decide` and `registry_contract` as policy logic; `ledger_v3.prepare` as a pure validator. The missing capability is a trusted entrypoint that authenticates the requester from OS context, accepts a defined request and rejects before UID/systemd effects.

## 5. C2 findings — durable pending-attempt identity

| # | Candidate | Exists | Production use | Durable | Identifies an attempt before activation | Discoverable after restart | Pre-append duplicate prevention | Binds attempt ↔ UID lease and planned unit | Second source of truth |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `launch_id`, `invocation_id`, `unit` in the Ledger launch record (`ledger_v3.py:43,283–301`) | yes | tests / measure only | yes, after append (flock, `os.fsync`, `ledger_store.py:376–411`) | **No** — exists only once the append has landed | yes, via `load_state` (`:150–170`), but only for landed records | **No** — checked at append (`:283–285`) | No UID field; `LAUNCH_KEYS` has only `type,id,launch_id,invocation_id,unit,lease_expires_utc` | n/a (this is the Ledger) |
| 2 | `claim_id`, `corr_id` (`ledger_v3.py:40,44`; `ledger_store.py:430–434`) | yes | tests only | yes, after append | No — claim and exposure identifiers, not attempts | landed records only | `corr_id` duplicates rejected at append | No | n/a |
| 3 | Ledger write-ahead marker `<path>.uncertain` (`ledger_store.py:129–141`, `214–271`) | yes | tests only | yes (fsync marker and directory) | Only during one append, after validation | `load_state` refuses while it exists (`:156–157`) | No | No | Append-level evidence only; it does not identify a pre-append attempt |
| 4 | `registry/hypotheses.jsonl` / `access_log.jsonl` | yes | `loader` (log), `register_hypothesis.py` | plain append, no fsync | No (hypothesis ids, read events) | file persists | `register_hypothesis` rejects a duplicate hypothesis id only | No | Unrelated legacy records |
| 5 | Queue / job / run / task state; request or attempt ids | **not found** in the searched scope | — | — | — | — | — | — | — |

**Pre-append serialization test (`INFERENCE` from `VERIFIED IN SOURCE`).** `Ledger.append` takes an exclusive flock (`ledger_store.py:300–318,413–418`), validates against fresh state and writes one fsynced line (`:376–411`). Concurrent appenders are serialized and tested (`test_ledger_v3.py:488` threads; `:529` processes). Two coordinators that raced before the append could each allocate resources and activate units. The Ledger would refuse the second `launch` for the same experiment only at append time (`INVALID_TRANSITION`, `ledger_v3.py:276–277`; `DUPLICATE_ID`, `:283–285`). Rejection therefore happens after any pre-append side effects. The previous conclusion is confirmed, with the narrowing in §8.

Binding to a UID lease and planned unit: no existing store or field provides it. No Ledger field is proposed. The mapping `launch_attempt_ref` ↔ `launch_id` stays `OPEN`: the token `launch_attempt_ref` does not occur in the searched V3 source.

**C2 verdict: `MINIMAL V3 CAPABILITY REQUIRED`.** Reusable: ID syntax rules (`_REF`, `_INV`, `_UNIT`) and the write-ahead-marker pattern as an existing reference. The missing capability is a durable, restart-discoverable record of an attempt that exists before systemd activation and correlates later to the Ledger launch.

## 6. C3 findings — UID allocation and lease lifecycle

Searched terms (all files above): `subuid`, `subgid`, `useradd`, `adduser`, `groupadd`, `setuid`, `setgid`, `seteuid`, `os.setres`, `unshare`, `newuidmap`, `DynamicUser`, `uid`, `gid`, `uid pool`, `lease`, `chown`, `getpwnam`, `pwd.`, `target_uid`, `uid_lease_ref`.

| Hit | Meaning |
|---|---|
| `ledger_v3.py:38,141–142,184,284–288`, `docs/V3_PHASE_1B_LEDGER.md:18–34` | "lease" here is a **time-bounded experiment launch lease** (`lease_expires_utc = ts + min(max_lease_s, time to expiry)`). It is not a UID lease. |
| `collectors/systemd/pishadow-v3-exchangeinfo.service` | `User=lab`, `Type=oneshot`, calls `exchange_info_snapshot.py`. A generic existing service identity, not a V3 experiment-worker identity. |
| `.timer` | `Persistent=true`, daily 00:10 UTC. Unrelated. |
| No other hit | No UID allocation, reservation, release, worker user/group creation, namespace, subuid/subgid, identity switching, resource pool, allocation concurrency control or UID lifecycle evidence. |

**C3 verdict: `MINIMAL V3 CAPABILITY REQUIRED`.** Nothing is reusable as a UID allocator or lease authority. The Ledger's experiment lease does not hold or imply UID state (`LAUNCH_KEYS`). Linux users and unrelated systemd services are not treated as a V3 UID pool.

## 7. Combined producer / caller / consumer matrix

| Component / function | Imported by | Actually called by | Produces | Consumes | Durable? | Production path? |
|---|---|---|---|---|---|---|
| `loader.load*`, `check_*`, `load_quotes` | 21 `protocols/*.py` scripts matched by the import grep (further scripts reach `loader` indirectly); `registry/test_loader_guard.py` (subprocess) | measurement scripts (32 call sites (27 load, 3 load_funding, 1 load_premium, 1 load_quotes) in `protocols/`); guard test | DataFrames; `access_log.jsonl` lines | `hypotheses.jsonl`, data files | log: plain append, no fsync | Measurement scripts; not a launch path |
| `registry/register_hypothesis.py` | — | CLI; `test_loader_guard.py:9` | `hypotheses.jsonl` lines | git state, hypothesis file | plain append | Manual CLI |
| `access_policy.attest` / `decide` | `test_access_policy.py` | tests | `Decision` objects | registry records (parsed lists) | no (pure) | No caller |
| `registry_contract` | `access_policy`, `ledger_v3`, `test_access_policy` | the same | validated records | — | — | No production caller |
| `ledger_v3.prepare`, `find_launch` | `ledger_store`, tests, `measure_ledger_v3` | `Ledger.append`; tests | State transitions | State, records | pure | No production caller |
| `ledger_store.Ledger`, `load_state`, `recover_uncertain` | tests, `measure_ledger_v3` | tests, measurement | Ledger lines, markers | Ledger file | flock + fsync | No production caller |
| Systemd units | — | systemd (outside this audit) | exchangeInfo snapshots | Binance API | — | Unrelated collector |
| Launcher, broker, coordinator, UID allocator, pending-attempt store | — | **not found** | — | — | — | — |

`IMPORTED ≠ CALLED ≠ PRODUCER ≠ CONSUMER` applied: the only importers of `ledger_v3`/`ledger_store` are the Ledger modules themselves, `test_ledger_v3.py` and `measure_ledger_v3.py` (import grep).

## 8. Challenge against previous findings

| # | Previous negative finding | Status | Evidence |
|---|---|---|---|
| 1 | No Coordinator, launcher, orchestrator or daemon in V3 | CONFIRMED | §4.2, §7 |
| 2 | No UID allocator, pool, lease lifecycle or namespace code | CONFIRMED | §6 |
| 3 | No `launch_attempt_ref`, `uid_lease_ref`, `target_uid`, `pidfd` in V3 source | CONFIRMED | §4.2 grep |
| 4 | Only unit files are the unrelated exchangeInfo `.service`/`.timer` | CONFIRMED | §6 |
| 5 | `access_policy.attest()` is not a security boundary and is test-only | CONFIRMED | `access_policy.py:4–6,31–33`; no non-test caller |
| 6 | `loader` logs `getpass.getuser()`, plain append, no fsync | CONFIRMED | `loader.py:12–13` |
| 7 | `loader.load()` call sites untraced (limitation of Intake Draft 0.2) | NARROWED → closed | §4.1: 32 call sites (27 load, 3 load_funding, 1 load_premium, 1 load_quotes) in `protocols/`, all measurement scripts; none enters the Ledger or `access_policy` |
| 8 | Ledger uniqueness applies only at append, no pre-append serialization | CONFIRMED, NARROWED | The Ledger serializes appends and also refuses a second `launch` for an experiment already RUNNING (`ledger_v3.py:276–277`). That prevents duplicate launch authorization, not duplicate pre-append effects. |
| 9 | `find_launch` returns None unless unit/InvocationID are in a launch record (Ledger lookup only; Broker enforcement NOT PROVEN) | CONFIRMED | `ledger_v3.py:455–463`; no Broker code exists |
| 10 | `recover_uncertain()` append-level only; no production caller | CONFIRMED | `ledger_store.py:214–271`; `V3_PHASE_1B_LEDGER.md:83` |
| 11 | Ledger holds no UID or pending-attempt state | CONFIRMED | `LAUNCH_KEYS` (`ledger_v3.py:43`); 7 record types |
| 12 | Contract 2.4, Broker 0.6 §§2/4, Map 0.3, UID-Pool 0.3, Adjudication 0.2 documentary classifications | NOT RECHECKED | Documents were not re-read for this source audit; only their source-verifiable factual claims (rows 1–11) were rechecked |
| 13 | Contradicted findings | none | No previous negative finding was contradicted |

## 9. Exact remaining capability gaps

- **C1:** an authenticated entrypoint (identity from OS context, not self-reported); a defined launch-request type and validation; rejection before UID/systemd effects; request-level duplicate handling. Reusable library only: `decide`, `registry_contract`, `prepare`.
- **C2:** a durable record created before systemd activation and discoverable after restart; pre-effect duplicate prevention; a correlation path to the Ledger launch record. `launch_attempt_ref` ↔ `launch_id` mapping is `OPEN`.
- **C3:** a UID allocator, a durable lease lifecycle record and allocation concurrency control. Only a proposal exists in documents. I-1 and I-2 stay `OPEN / NOT PROVEN`.

## 10. Evidence limitations

- Pattern-based search over 151 files in one repository. Dynamically constructed names, other repositories, V2, host configuration, systemd runtime, DB and permissions were not inspected.
- The three untracked Ledger files are working-tree files; no commit contains them. Earlier hashes were not available, so "unchanged since the previous inspection" rests on mtimes (`INFERENCE`).
- The `loader.load` call-site classification (measurement scripts) rests on the grepped lines and the visible month ranges. Each script was not traced end to end.
- Existing tests were read only as evidence of tested behaviour; none was run.

## 11. Explicit non-authorization

This audit selects no Coordinator topology, assigns no intake ownership, selects no `launch_attempt_ref` generator, resolves no `launch_attempt_ref` ↔ `launch_id` mapping, selects no UID range, namespace, OS principal or persistence technology, does not resolve I-1/I-2, and approves no recovery, release or quarantine. The owner-accepted UID-pool authority scope is unchanged. A UID-pool lease remains a possible durable pending-attempt anchor only if technically proven.

E2-D04, G0-VAL-E2 and G0 `OPEN`. D6.6b `NOT APPROVED`. Implementation `NOT AUTHORIZED`. Production `NOT APPROVED`. Pre-start Ledger append `NOT AUTHORIZED`. No source, DB, runtime, permission or production state was changed.

**Status:** `PROPOSED / NOT APPROVED`.
