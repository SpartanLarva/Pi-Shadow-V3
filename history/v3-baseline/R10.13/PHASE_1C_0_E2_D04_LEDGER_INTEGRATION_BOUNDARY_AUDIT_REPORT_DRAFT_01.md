# PHASE 1C-0 / D6.6b / G0 closure — E2-D04
# Ledger Integration Boundary Audit — Report Draft 0.1

**Date:** 2026-12-14  
**Task type:** READ-ONLY source / call-graph / runtime-boundary audit.  
**Status:** PROPOSED / NOT APPROVED — technical evidence record. Implementation NOT AUTHORIZED. Production NOT APPROVED. No gate, decision or authorization status is changed by this report.  
**Independence:** Claude executed this audit and also authored earlier E2-D04 documents. This is internal team work, not an external audit.

Evidence classes used throughout: **[SOURCE]** read directly in a file; **[RUNTIME]** a bounded, non-mutating observation on Lab; **[DOC]** statement in a project document (not independent evidence of behavior); **[INFERENCE]** my reasoning, not observed. Status words: `IMPLEMENTED`, `PARTIALLY IMPLEMENTED`, `MISSING`, `NOT VERIFIED`, `NOT APPLICABLE`.

---

## 1. Executive conclusion

1. **The Ledger exists only as a library.** `data_contract/ledger_v3.py` + `ledger_store.py` implement a record schema, a hash chain, a durable append with a write-ahead intent marker, and uncertain-append recovery. Every caller found is a test, a measurement script, or the library itself. There is **no production caller, no runtime-active process, no Ledger file instance, and no consumer** of `find_launch`/`resolve_claim` outside tests. [SOURCE][RUNTIME]
2. **Nothing in the repository enforces the accepted OS-level sole-writer requirement.** The code contains no identity check at all; the files and directories are `lab:lab` with group-write; `lab` is in `sudo` and `lxd`; no dedicated principal exists on the host. `flock` is advisory and protects only cooperating code paths. [SOURCE][RUNTIME]
3. **No verified connection exists between writer identity, systemd unit and InvocationID.** `unit` and `invocation_id` in a launch record are caller strings checked only for format and global uniqueness. There is no systemd, D-Bus or PIDFD code anywhere in the Ledger modules, and no `pishadow-exp-*` unit exists on Lab. [SOURCE][RUNTIME]
4. **No durable pre-append attempt anchor exists.** `launch_id` comes into existence only in the record that is appended. `launch_attempt_ref` does not exist in code, and no UID-pool/lease code or document exists in the V3 repository. The intent marker covers an append already in flight, not a launch attempt before it. [SOURCE]
5. **The accepted decisions are responsibility boundaries; the implementation covers them only at the library level** (uniqueness of unit/invocation/launch identifiers; uncertain-append recovery logic). All integration pieces (attestation, ordering, E2 gate, trusted writer principal, Coordinator, UID pool) are `MISSING` in the searched scope.

Overall: **the Ledger library is a sound-looking building block that no accepted E2-D04 responsibility currently depends on at runtime.** This report does not conclude that anything is wrong with it; it establishes what is absent around it.

## 2. Contract coverage table

Paths are under `/home/lab/pishadow_v3/` unless stated. "M R10.14" = Master Continuity R10.14 (`…2026-12-14_R10.14.md`, SHA-256 `429acfa1…7562`).

| Contract requirement | Existing implementation | Actual caller | Evidence | Gap | Status |
|---|---|---|---|---|---|
| **UNIT-IDENTITY-03 (A):** every launch/resume attempt uses a distinct, globally non-reused worker unit identity (M R10.14:2049-2053; cardinality only) | Ledger rejects a `launch`/`resume` whose `launch_id`, `invocation_id` **or** `unit` was already used; `unit` must match `pishadow-exp-….service` (`ledger_v3.py:31, 283-285`; sets in `State` `:125-132`; recorded at `:301-303`) | Tests only (`test_ledger_v3.py:202`, `launch_rec` `:39-43`) | [SOURCE] | Uniqueness is enforced only among **appended** records. No component creates unit identities; no unit mechanism selected (decision scope excludes it) | `PARTIALLY IMPLEMENTED` |
| Actual unit/InvocationID attestation (ORDER-04 step 2: PIDFD → `GetUnitByPIDFD()` + cgroup cross-check) | None. No `systemctl`, D-Bus, PIDFD, `INVOCATION_ID`, `subprocess` or `environ` use in `ledger_v3.py`, `ledger_store.py`, `strict_json.py` (grep empty) | None | [SOURCE]; [RUNTIME] `systemctl list-units --all 'pishadow-exp-*'` returned no unit; systemd 259 (`259.5-0ubuntu3.4`) installed | The Ledger **accepts** `invocation_id`/`unit` as caller input and cannot tell whether they correspond to a real unit | `MISSING` |
| **ORDER-04 (A, event ordering only):** activation → attestation → E2 read-only gate → durable Ledger append → worker `ExecStart` (M R10.14:2182-2200) | The append step exists as a library call (`Ledger.append` `ledger_store.py:413-418`). No other step exists | None | [SOURCE]; [RUNTIME] no helper unit, no `ExecStartPre` helper, no E2-gate caller in searched scope | Steps 1, 2, 3 and 5 absent; no component enforces the order | `MISSING` (step 4: `PARTIALLY IMPLEMENTED` as a capability) |
| **UNIT-SCOPE-05 (B):** non-reuse scoped to durable Ledger launch/resume attempts; pre-append failed activation is an aborted preparation with no authorization (M R10.14:2324-2332) | By construction the Ledger records nothing for an activation that never reaches append; uniqueness covers recorded attempts only (`ledger_v3.py:283-285`) | None | [SOURCE] | Nothing prevents a pre-append-failed unit from reaching worker `ExecStart` — no helper exists to gate it | `PARTIALLY IMPLEMENTED` (consistent by construction; no enforcement) |
| **OS-level Access Ledger sole-writer** — only the trusted coordinator may write, replace or rename the Ledger; others denied by the OS, not by `flock`/threads (M R10.14:2523-2531) | **None.** `Ledger.__init__` opens `O_RDWR` with mode `0o600` only at creation (`ledger_store.py:280`); no uid/gid/peer-credential/chown/chmod/umask code (grep empty) | None | [SOURCE]; [RUNTIME] see §4 | No writer principal, no permission model, no separate unit/user; any process with write permission can open, lock, append, truncate or replace | `MISSING` |
| Trusted writer mutates ledger file **and parent directory** (M R10.14:2771-2774) | Code creates/renames/unlinks `<path>.uncertain`, `.aborted.<ns>`, `.resolved.<ns>`, `.quarantine.<seq>.<ns>` in the ledger's directory (`ledger_store.py:110, 123, 131, 146, 267`) and fsyncs the directory (`:72-77`) | Tests only | [SOURCE] | Confirms the contract note: permissions broader than append-only are implied by current store behavior. No permission design exists | `IMPLEMENTED` (as a code property; permission model `MISSING`) |
| **`recover_uncertain()` — same trusted writer identity responsibility** (trigger/procedure OPEN, NOT AUTHORIZED) | Function exists (`ledger_store.py:214-273`); opens `O_RDWR`, takes `LOCK_EX`, requires a valid marker, renames it to `.resolved.<ns>` | Tests only (18 call sites, none outside `test_ledger_v3.py`) | [SOURCE]; `docs/V3_PHASE_1B_LEDGER.md:83` ("operator action; who may run it … belongs to the broker phase") | No identity binding, trigger, authorization or audit. M R10.14:2775-2778 records that Contract Draft 1.7 has conflicting §4.1/§7 language to be reconciled before implementation | `MISSING` (identity binding); function itself `PARTIALLY IMPLEMENTED` |
| **UID-pool authority scope** (UID allocation and lease lifecycle; no Ledger mutation; no scientific launch authorization) | None. Case-insensitive search of the V3 repository (excluding `.git`, `review_archives`) for `uid.?pool`, `uid_lease`, `lease_ref`, `launch_attempt`, `DynamicUser`, `PIDFD`, `GetUnitBy` returned nothing | None | [SOURCE] | UID-pool producer, lease record and lifecycle do not exist in the searched scope | `MISSING` |
| Pre-append launch-attempt anchor (`launch_attempt_ref` ↔ `launch_id` OPEN; UID lease as anchor PROPOSED / NOT PROVEN) | None. `launch_attempt_ref`: 0 matches in V3/V2 code. `launch_id` is a caller field validated at append (`ledger_v3.py:29, 283`) | None | [SOURCE]; Writer Integration Contract Draft 24 lines 100-103, 154-159 (SHA-256 `9968f3be…fedb3`) state the relation is conditional on source review | `launch_id` has no existence or persistence before its own record. Lifecycle of any anchor is not proven | `MISSING` |
| Coordinator reconciliation of uncertain launch outcomes | Library-level outcomes for an uncertain **append**: `ABSENT` / `LANDED` / `LedgerDegraded` (`ledger_store.py:214-273`); lease lapse → `LEASE_LAPSED` → `resume` rule (`ledger_v3.py:135-143, 275-306`) | Tests only | [SOURCE] | No Coordinator exists. Outcomes for "worker/unit started but record not appended" or "record appended, worker never started" have no consumer | `PARTIALLY IMPLEMENTED` (library) / Coordinator `MISSING` |
| Broker lookup of a launch record by unit + invocation (E2/broker consumer) | `find_launch` (`ledger_v3.py:455-463`), `resolve_claim` (`:466-474`): pure functions over `State` | Tests only (`test_ledger_v3.py:108-137`) | [SOURCE] | No non-test caller; no E2 or broker integration | `PARTIALLY IMPLEMENTED` |
| E2 independent read-only gate reads the Ledger without mutating it | `load_state` is the intended read path: `O_RDONLY`, shared `flock`, writes nothing (`ledger_store.py:150-164`) | Tests / measure only | [SOURCE] | Reader needs read permission only; nothing consumes it. Using `Ledger()` instead would not be read-only (§3) | `PARTIALLY IMPLEMENTED` |
| Runtime activity of any Ledger path | No Ledger file; no unit; no process | — | [RUNTIME] | — | `NOT APPLICABLE` (nothing runs) |

## 3. Actual producer → persistence → consumer flow

```
Producer      : NOT FOUND IN SEARCHED SCOPE  (tests and measure_ledger_v3.py only)
   ↓ rec {type,id,launch_id,invocation_id,unit,lease_expires_utc}, caller-supplied strings
Validation    : lv.prepare → _prep_launch   ledger_v3.py:390-405, 275-306
   ↓ format, uniqueness, lease equation, state transition, holdout conflict
Persistence   : Ledger.append → _append_locked  ledger_store.py:376-418
   ↓ marker (fsync) → pwrite+fsync line → apply → marker unlink (fsync dir)
Persisted     : canonical JSONL envelope line  {seq,prev,ts,rec,hash}   [no instance on Lab]
   ↓
Consumers     : load_state (150-164), Ledger._sync (327-352), recover_uncertain (214-273)  — library-internal
              : find_launch / resolve_claim (ledger_v3.py:455-474) — tests only
              : broker / E2 / Coordinator / UID pool — NOT FOUND IN SEARCHED SCOPE
```

Per-symbol classification (search: all `*.py`, docs and systemd/sudoers locations; excluded `.git`, `review_archives`, `__pycache__`):

| Symbol | Imported | Referenced | Actually called | Producer | Consumer | Runtime-active |
|---|---|---|---|---|---|---|
| `Ledger()` | by test, measure | `_expose_commit`, docs | tests (42 sites), measure (`:32, 58, 70, 75, 80, 93`) | tests / measure only | — | no |
| `append()` | — | — | tests (52 handle sites), measure (`:62, 72, 82`) | tests / measure only (measure writes registrations only, to a tempdir) | — | no |
| `load_state()` | by test, measure | `ledger_store` internals | tests (12 sites), measure `:44` | — | tests / measure only | no |
| `recover_uncertain()` | by test | docs `:83` | tests only (18 sites) | — | tests only | no |
| `find_launch()` | by test | docs `:15-16` | tests (`test_ledger_v3.py:108-112`) | — | tests only | no |
| `resolve_claim()` | by test | docs | tests (`:114-137`) | — | tests only | no |

Only five repository files contain any of the Ledger names: `ledger_v3.py`, `ledger_store.py`, `test_ledger_v3.py`, `measure_ledger_v3.py`, `docs/V3_PHASE_1B_LEDGER.md`. The V2 repository (`/home/lab/research_platform_v2`) contains no reference. Phase 1A (`loader.py`, `access_policy.py`, `registry_contract.py`, `registry/*.jsonl`) is a different mechanism and does not import the Ledger modules (docs `:86`; import search). `registry/access_log.jsonl` (written by `loader.py:13`) is **not** the V3 Ledger.

## 4. Sole-writer enforcement assessment

**Question-by-question (B):**

| Question | Answer | Class |
|---|---|---|
| What currently prevents concurrent writers? | Within the module: one `flock(LOCK_EX)` + per-handle `threading.Lock` per append, then a re-read (`_sync`) so a handle sees other writers' lines before validating (`ledger_store.py:300-318, 327-352, 413-418`). Test-exercised with processes and threads (`test_ledger_v3.py:488-560`) | [SOURCE] |
| What does `flock` actually guarantee? | Mutual exclusion **between processes that call `flock` on the same file**; it is advisory. It does not stop any process with write permission that does not call it (for example a plain append, `truncate`, or `mv` over the file), does not bind identity, and does not protect the parent directory. The module's own docs say the chain provides detection, not prevention (`docs/V3_PHASE_1B_LEDGER.md:88`) | [SOURCE]+[INFERENCE] about generic `flock` semantics |
| Can another process instantiate `Ledger()` and mutate the file? | **Yes, if the OS lets it open the file `O_RDWR`** (and write the directory for markers). `Ledger.__init__` performs no identity check (`ledger_store.py:277-294`; grep for uid/gid/peer credentials empty). A path with `create=True` creates the file with mode `0o600` for the caller | [SOURCE] |
| Can initialization truncate an incomplete trailing frame? | **Yes.** `__init__` runs `with self._locked(): pass` (`:290-291`) → `_sync` (`:327-352`) → on an incomplete tail with no marker, `_quarantine` copies the tail to `<path>.quarantine.<seq>.<ns>` (fsync file + dir) and then `ftruncate`s the ledger (`:354-365`, `:107-117`). Test: `test_recovery_truncated_at_every_byte_of_last_frame` (`test_ledger_v3.py:391`). `load_state()` does not do this (`:411` test) | [SOURCE] |
| OS-enforced writer identity, or only filesystem permissions? | Neither is implemented in the Ledger. At creation only mode `0o600`; no enforcement design in the repository. Runtime: the repository directory, `data_contract/`, `registry/` and all files are `lab:lab`, group-write (`drwxrwxr-x`, `-rw-rw-r--`); `lab` is in groups `sudo` and `lxd`; the host has no `pishadow*`, `ledger*` or `broker*` user or group (`getent` empty). `/etc/sudoers.d` contains only a root-readable `README` (contents not read) | [SOURCE][RUNTIME] |
| Verified connection between writer identity and systemd unit / InvocationID? | **No.** `invocation_id` and `unit` are strings in the record. Nothing resolves them against systemd, and no Ledger code references systemd, D-Bus, PIDFD or `$INVOCATION_ID`. No `pishadow-exp-*` unit exists. The only V3-related systemd unit/timer is `pishadow-v3-exchangeinfo` (collector; unrelated to the Ledger) | [SOURCE][RUNTIME] |

Further source observations bearing on the boundary (not conclusions about defects):
- A reader needs only read permission to take the shared lock in `load_state` (`:155`); a writer's `LOCK_EX` waits for it. The reader releases it when it closes the descriptor in the same function. Whether a non-cooperating reader could hold the lock indefinitely is an **[INFERENCE]** about generic `flock`, not tested.
- The writer must be able to create, rename and unlink files in the ledger's directory (marker, quarantine, resolved/aborted names). This matches the note recorded in M R10.14:2771-2774; it is wider than append-only permission.
- `_sync` detects a replaced, removed or shrunk file only at the next locked operation (`:332-340`) and degrades; it cannot prevent the replacement.

**Boundary status:** accepted requirement (M R10.14:2523-2531) = `MISSING` in implementation; no permission/UID/ACL/capability choice has been made and none is made here.

## 5. Launch-attempt / UID lease correlation assessment

| Item | What exists | Class |
|---|---|---|
| Pre-append attempt identity | None as a persisted object. The caller must already hold a `launch_id` string when calling `append`; the Ledger does not create or remember it before the append | [SOURCE] |
| `launch_id` | `_REF` pattern `[A-Za-z0-9-]{8,64}`, globally unique across launch **and** resume records (`ledger_v3.py:29, 283-285`); matches the later-persisted `exp['launch']` (`:301`) | [SOURCE] |
| `invocation_id` | 32 lowercase hex, globally unique (`:30`); documented as the OS-attested unit instance (`docs/V3_PHASE_1B_LEDGER.md:15-16`; `find_launch` docstring `ledger_v3.py:456`) — **attestation absent in code** | [SOURCE][DOC] |
| systemd unit identity | `unit` pattern and uniqueness only (`:31, 283-285`); `State.units[unit] = (experiment, launch_id, invocation_id)` (`:303`) | [SOURCE] |
| UID allocation and lease lifecycle | Not present. The only "lease" is `lease_expires_utc`, a Ledger-derived deadline for an experiment launch (`:286-288`), unrelated to a UID lease | [SOURCE] |
| Coordinator reconciliation | Not present | [SOURCE] |
| Uncertain launch outcomes | Library covers an **uncertain append** (marker-based). It does not cover the pre-append interval or a started-but-unrecorded worker | [SOURCE] |
| Existing marker as an anchor | The intent marker is written by `_append_locked` after validation, so it already contains the full intended line (including `launch_id`) — but only for an append that has begun (`ledger_store.py:383-392`). It disappears on success and is kept as `.resolved.<ns>` only after recovery (`:267`). It is therefore **not** a pre-attempt anchor; this report does not propose using or extending it | [SOURCE] |

Conclusion: **no durable pre-append attempt anchor exists, and no anchor lifecycle is proven.** The documents' conditional statements (`launch_attempt_ref` ↔ `launch_id`, UID lease as anchor) remain exactly as classified: OPEN / PROPOSED / NOT PROVEN.

## 6. Accepted-decision mapping (boundary vs implementation authorization)

All of the following are **owner-accepted responsibility boundaries**; none is implementation authorization, and none is changed by this report: HD-E2-09; RUNNING-01; ABORT-02 (responsibility boundary only); UNIT-IDENTITY-03 Option A; ORDER-04 Option A (event ordering only); UNIT-SCOPE-05 Option B; OS-level sole-writer requirement; same-writer `recover_uncertain()` responsibility (trigger/procedure OPEN, NOT AUTHORIZED); UID-pool authority scope. Gates unchanged: E2-D04 OPEN; G0-VAL-E2 OPEN; G0 OPEN; D-02.A/B/C OPEN; D6.6b NOT APPROVED. The classification discrepancies recorded earlier (Access Ledger as the single launch-authorization source; wider E2 design status) are **not resolved** here.

## 7. Source paths and line references

`/home/lab/pishadow_v3/data_contract/` (SHA-256 prefixes identical to those recorded in the Data Contract Trace: `ledger_v3.py 2de491f3…`, `ledger_store.py 07a8ee20…`, `strict_json.py 7196e351…`, `measure_ledger_v3.py fda480a2…`, `test_ledger_v3.py 4894481d…`; docs `fff1f1d7…`):

| Topic | Reference |
|---|---|
| Launch record keys, patterns | `ledger_v3.py:28-31, 43` |
| Launch/resume validation and apply | `ledger_v3.py:275-306` |
| Effective state, lease lapse | `ledger_v3.py:135-143` |
| Broker-facing pure helpers | `ledger_v3.py:455-479` |
| Open mode, no identity check, truncation at init | `ledger_store.py:277-294, 327-352, 354-365` |
| Append order, marker, fsync, failure paths | `ledger_store.py:376-418` |
| Marker creation, resolve, abort rename | `ledger_store.py:120-147` |
| Quarantine file creation | `ledger_store.py:107-117` |
| Directory fsync | `ledger_store.py:72-77` |
| `load_state` (shared lock, read-only) | `ledger_store.py:150-164` |
| `recover_uncertain` | `ledger_store.py:214-273` |
| Limits (power loss/fsync semantics not covered) | `ledger_store.py:20-23`; docs `:82` |
| Tests/measure call sites | `test_ledger_v3.py:39-43, 102-137, 202, 280, 391, 411, 488-560, 600-673, 915`; `measure_ledger_v3.py:32, 44, 58-93` |
| Operator-action, no-runtime, permission statements | `docs/V3_PHASE_1B_LEDGER.md:83, 86-88` |
| Accepted decisions | M R10.14: 2049-2053 (UNIT-IDENTITY-03), 2182-2200 (ORDER-04), 2324-2332 (UNIT-SCOPE-05), 2524-2538 (sole-writer), 2735-2737, 2768-2782 (parent-directory note; Contract 1.7 §4.1/§7 conflict) |
| Attempt-ref conditionality | Writer Integration Contract Draft 24 lines 100-103, 154-159 |

## 8. Runtime evidence and its limitations

All items were bounded, non-mutating, run as `lab` without `sudo`:

| Observation | Result |
|---|---|
| V3 HEAD / branch | `d0f4d1581f08df5c54cec14849de086327051f23` / `main` |
| V3 `git status --porcelain` | 20 entries; sorted hash `b3995fc6c609f43a957f74e59515a66dfeb590a641e5294e3be5307cffb1feeb` |
| V2 HEAD / status | `e56bcb22098434949c0a92e9f97aedfa14408a42` / 0 entries |
| `systemctl --version` | systemd 259 (259.5-0ubuntu3.4) |
| `systemctl list-units --all 'pishadow-exp-*'` | no unit |
| `systemctl list-unit-files 'pishadow-exp-*' 'pishadow-v3*'` | `pishadow-v3-exchangeinfo.service` static; `…timer` enabled; timer active |
| Ledger/launch references in `/etc/systemd/system`, `/usr/lib/systemd/system`, `/run/systemd/system`, `/etc/sudoers.d`, `/etc/polkit-1` | only the exchangeinfo service (path match on `/home/lab/pishadow_v3`); no Ledger or launch unit |
| Principals | `id lab`: uid 1000, groups include `sudo`, `lxd`; `getent passwd|group` with `pishadow|ledger|broker|exp`: none |
| Permissions | repository, `data_contract/`, `registry/` owned `lab:lab`, `drwxrwxr-x`; files `-rw-rw-r--` / `-rw-r--r--`; `/etc/sudoers.d/README` is root-only (not read) |
| Ledger instances | none in the repository; name search of `/home/lab /var/lib /srv /opt /etc /tmp` (depth ≤ 5) found only pytest temp directories from 2026-12-09 (not opened) |

Limitations / `NOT VERIFIED`: whether any Ledger file exists outside the searched paths; whether `lab` has passwordless `sudo` (not probed, to avoid an interactive-authentication path); D-Bus/polkit permissions needed for the ORDER-04 attestation; kernel PIDFD support; whether a transient unit could be created (no unit-creation or `GetUnitBy*` call was made, and `/proc` was not inspected); lock-contention behavior with a non-cooperating reader (not tested). Test pass status of the Ledger suite remains `NOT VERIFIED` here (see the Test Evidence Verification report; no tests were run in this audit).

## 9. Minimal proven integration gaps

Each is a proven absence in the searched scope, not a proposal:

1. **G-A** No production producer or consumer of Ledger records.
2. **G-B** No OS principal, permission model or enforcement for the sole writer; the `lab` account owns everything and has `sudo`/`lxd`.
3. **G-C** No attestation of `unit`/`invocation_id` in code; ORDER-04 steps 1, 2, 3 and 5 have no implementation.
4. **G-D** No pre-append attempt anchor; `launch_id` has no existence before its own append; `launch_attempt_ref` is not modeled.
5. **G-E** No UID-pool producer, lease record or lifecycle.
6. **G-F** No Coordinator; no consumer for the uncertain-launch outcomes outside a single append.
7. **G-G** `recover_uncertain()` has no principal binding, trigger or audit; Contract Draft 1.7 §4.1/§7 language still conflicts (M R10.14:2775-2778).
8. **G-H** `Ledger()` is not a read-only handle (initialization can quarantine and truncate); the intended read path is `load_state()`.
9. **G-I** Documentation discrepancy: `docs/V3_PHASE_1B_LEDGER.md:71` says `load_state` takes no lock; source takes a shared `flock` (`ledger_store.py:155`).

## 10. Recommended next technical step (not implemented here)

The smallest step that unblocks the others without selecting a mechanism: **a documentary, owner-reviewed decision on whether the existing `launch_id` may serve as the pre-append attempt identity**, supported by the source fact in §5 (it has no existence or persistence before its own record). That answer determines whether an anchor outside the Ledger is required at all, and therefore which of G-D, G-E and G-F remain to be designed. It requires no code, no unit, no permission change and no runtime action, and it should reconcile the Contract Draft 1.7 §4.1/§7 conflict (G-G) in the successor contract at the same time. Selecting the writer principal (G-B) and the attestation mechanism (G-C) are separate design inputs that this audit does not pre-empt.

## 11. Before / after verification

| Item | Before | After |
|---|---|---|
| V3 HEAD | `d0f4d158…` | `d0f4d158…` |
| V3 status | 20 entries, hash `b3995fc6…feeb` | see delivery note (re-checked after writing) |
| V2 HEAD / status | `e56bcb22…` / 0 | `e56bcb22…` / 0 |

Operations used: `cat`, `grep`, `sed`, `find`, `ls`, `stat`, `id`, `getent`, `systemctl --version`, `systemctl list-units`, `systemctl list-unit-files`, `systemctl is-active`, `sha256sum`, `git rev-parse`, `git status`. No pytest or other tests, no `recover_uncertain()`, no append/truncate/repair, no DB access, no `sudo`, no `/proc` inspection, no systemd mutation, no permission change, no stage/commit/push. Scratch files written outside the repositories: `/tmp/.boundary_audit_v3_before.txt` (status snapshot) and a temporary CR-stripped copy of the Master text (`/tmp/.m1014.txt`), which I removed; the report itself is the only new document.