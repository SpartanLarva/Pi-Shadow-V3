# PHASE 1C-0 / E2-D04
# C1 — Trusted Launch-Request Intake: Technical Feasibility Proposal

**Document:** C1 Trusted Launch Intake Technical Feasibility Proposal Draft 0.2 — document-only scope correction of Draft 0.1 (preserved unchanged, SHA-256 `922654345f6151cd6317c87515e340743633c55522f06d1f0ded86c62d676292`); revision log §13  
**Date:** 2026-12-14  
**Status:** PROPOSED / NOT APPROVED  
**Task type:** READ-ONLY TECHNICAL FEASIBILITY INVESTIGATION  
**Implementation authorization:** NOT AUTHORIZED  
**Production authorization:** NOT AUTHORIZED  
**Author:** Claude (internal team review; not an external audit). Claude co-authored several of the input documents (C1–C3 Audit, Minimum Capability Map, Intake Draft 0.2, Adjudication 0.2); independence is therefore limited.

Evidence labels: `VERIFIED IN SOURCE`, `VERIFIED ON LAB`, `INFERENCE`, `PROPOSED`, `OPEN`, `NOT PROVEN`, `NOT AUTHORIZED`.

---

## 1. Executive verdict

**`MINIMAL V3 C1 CAPABILITY REQUIRED`**

- No existing V3 component accepts a launch request through an OS-authenticated boundary. Existing pieces (`access_policy.decide`, `registry_contract`, `ledger_v3.prepare`, `loader`) are pure libraries or data-read guards with no production launch caller. (`VERIFIED IN SOURCE`)
- No V3 listener, socket unit, socket-activation configuration, launcher, broker or coordinator exists in the repository or on the Lab host within the searched scope. (`VERIFIED IN SOURCE`, `VERIFIED ON LAB`)
- The Lab host provides platform primitives that a future mechanism could use (systemd 259, Python `socket.SO_PEERCRED`, polkit installed). They are available platform facilities only. They are not a deployed, configured or authorized V3 capability. (`VERIFIED ON LAB` for availability; deployment as a V3 capability `NOT PROVEN`)
- The verdict is not a recommendation of any mechanism. A candidate OS-authentication primitive exists; selecting one requires owner policy input that this document leaves `OPEN` (§10). The verdict label `CANDIDATE MECHANISM FOUND — OWNER POLICY INPUT REQUIRED` was considered and not chosen, because no mechanism is configured or demonstrated on Lab; only generic primitives are present.
- Request-level duplicate protection before UID/systemd side effects cannot be provided by C1 alone. It depends on C2 (§6 C1-D).
- No previous negative finding of the C1–C3 audit is contradicted. One count difference is recorded in §3 and §12.

The verdict label is a feasibility finding. It is not an owner decision, assigns no owner, process model, service identity or mechanism, and does not select D-02.A.

---

## 2. Exact source and host evidence scope

**Inputs (hash status):**

| # | Input | Expected SHA-256 | Status |
|---|---|---|---|
| 1 | C1–C3 Existing-Capability Audit Draft 0.1 | `3fff1f61813f2a62cfe8c3a2cf6c530ee89c519de136e806f99b972a6c318c56` | MATCH on Lab (19,532 B) |
| 2 | Minimum Capability Boundary and Dependency Map Draft 0.3 | `628a51dc83235cf90cc4be346becd3a0cdb74b8bf2ad142747a0064c4b36e3ea` | MATCH on Lab (26,257 B) |
| 3 | Trusted Launch Intake and Attempt Correlation Technical Proposal Draft 0.2 | `7ee4b2ad53d74e6c1a8e274eabafa69153cb3fa248843194748475eda83f40e2` | MATCH in the Claude working copy only; file NOT present on Lab |
| 4 | Coordinator Lifecycle Adjudication Draft 0.2 | `425c03bd9e85e9eda22e96aebb6a4144dcfea2e9d3f01eb15d7a3e58d117c63d` | MATCH in the Claude working copy only; file NOT present on Lab |
| 5 | Access Ledger Launch-Writer Integration Contract Draft 2.4 | `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3` | MATCH on Lab (R10.12 folder, 100,649 B) |
| 6 | UID Producer/Broker Invocation-Binding Contract Draft 0.6 | see below | see below |
| 7 | Master Continuity R10.13 | `dded0835cc03b1ae3cc53c823ee8b43e8d41d3253db57a153d92c9dfc14cba7c` | MATCH on Lab (190,141 B) |

**Input 6 hash discrepancy.** The task text states `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18e13066c79272e1733`. The Lab file `…BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_06.md` (13,975 B, R10.12 folder) has SHA-256 `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18d13066c79272e1733`. They differ at one hex digit (`…e18e…` vs `…e18d…`). The Lab value `…e18d…` is the verified one; the task-text value does not match any file examined and was not used. No other version was substituted. §3 of that contract remains NOT ADOPTED; only §§2 and 4 are used as context and were not re-read in full for this task (`NOT PROVEN` beyond what the Master and earlier drafts quote).

**Inputs 3 and 4:** because those two files are not on Lab, their content was used only as background from the Claude working copy; no conclusion in this document depends on them alone.

**Host scope:** Lab `192.168.0.63` only. Production `192.168.0.213` was not inspected. No Lab write, no listener, no service action, no launch request, no test, no DB, no Ledger access. One `ss -xlp` call was run once (a socket listing); it listed only system sockets. It is a socket-table listing and not a deliberate `/proc` inspection, but the tool reads kernel tables internally; disclosed for completeness. No `systemctl`, no D-Bus calls, no `GetUnitByPIDFD`/`GetUnitByInvocationID`.

---

## 3. Repository baseline and relevant file hashes (`VERIFIED IN SOURCE`)

- Repository `/home/lab/pishadow_v3`, branch `main`, HEAD `d0f4d1581f08df5c54cec14849de086327051f23` (2026-12-08, "fix: Phase 1A.1 minimal policy hardening …").
- `git status --short` (excluding `protocols/results/` and `review_archives/` entries): ` M docs/incidents/2026-12-08-holdout-metadata-read.md`; untracked `data_contract/ledger_store.py`, `data_contract/ledger_v3.py`, `data_contract/measure_ledger_v3.py`, `data_contract/strict_json.py`, `data_contract/test_ledger_v3.py`, `docs/V3_PHASE_1B_LEDGER.md`. `protocols/results/*` and `review_archives/` also show untracked.

| File | Tracked | Bytes | Lines | SHA-256 |
|---|---|---|---|---|
| `data_contract/access_policy.py` | yes | 7,594 | 138 | `9172e0987af16ed6cfe0cc8ef5528e347393ffb97b615673fba6a69f9679ace4` |
| `data_contract/registry_contract.py` | yes | 12,141 | 252 | `cfab8c380ef113de2222e56d800b4d027910f95547def24b38a59b6a87c9991a` |
| `data_contract/loader.py` | yes | 7,401 | 90 | `b5967ea092904dd1e2dfc5f79cf400be2a3682368d7cbe729f238fcf16eab509` |
| `registry/register_hypothesis.py` | yes | 1,280 | 13 | `0389418a7b0eb01908ea9e759fca8e8ddb7e13a0b563ff0cac7d18fbd1a5e9fa` |
| `data_contract/ledger_v3.py` | NO | 21,095 | 487 | `2de491f334747e2f6426a4ac406b1491767e351b7953709e7989e02b7abe2829` |
| `data_contract/ledger_store.py` | NO | 20,551 | 442 | `07a8ee208f41a2fcca49d26017e64790d9ef8f6101bd0751b62d57b75a5c6f8c` |
| `data_contract/strict_json.py` | NO | 3,284 | 104 | `7196e351db4c7a2ac17ba99263bf359ac58ceacd6f772b4ba6d114f8e3a2c76a` |
| `docs/V3_PHASE_1A_ACCESS_POLICY.md` | yes | 5,183 | 53 | `e93497cf62273a0415dfadefc94423f4d7649f531fc5bb319c0573fd9fd476c9` |
| `docs/V3_PHASE_1B_LEDGER.md` | NO | 11,244 | 90 | `fff1f1d786f5272a2f93e9cbb0986867e88358f9b58cda7f9a95443b4bbddf16` |

The three Ledger code files and the Ledger doc are untracked working-tree files; no earlier hashes exist for comparison.

**Reconfirmation of the five prior audit claims (§3.1 of the task):**

| Prior claim | Current evidence | Result |
|---|---|---|
| `attest()` is not a security boundary | `access_policy.py` lines 4–6, 31–33 and `docs/V3_PHASE_1A_ACCESS_POLICY.md` lines 19, 48: in-process, forgeable; "Phase 1B removes it" | CONFIRMED |
| `decide()` is pure policy with no production caller | In-repo references to `access_policy`: `test_access_policy.py` (4) and `registry_contract.py` (1); the `decide(` hits in `protocols/a1_2_measure.py` are a different, local function `decide(A,B,A_slip2)` unrelated to `access_policy` | CONFIRMED |
| `registry_contract` has no production launch-intake caller | referenced only by `test_access_policy.py`, `access_policy.py`, `ledger_v3.py` | CONFIRMED |
| `ledger_v3.prepare()` is a pure validator | `ledger_v3.py:390`; callers only inside `ledger_store.py` (381, 428, 435) and `ledger_v3.py:450`; no request entrypoint | CONFIRMED |
| `loader` is a data-read guard | `loader.py` `load*`/`check_*` functions read data and log; `getpass.getuser()` at line 12 | CONFIRMED |
| No authenticated V3 launch entrypoint | No `AF_UNIX`, `SO_PEERCRED`, `socketserver`, `LISTEN_FDS`, `sd_listen` use in any Python file; `SO_PEERCRED` appears only in docs (`V3_PHASE_1A_ACCESS_POLICY.md` lines 20, 48). `os.getuid`/`pwd` unused; `getpass` only in `loader.py` | CONFIRMED |

**Count difference (recorded, not resolved):** the C1–C3 audit reported 32 `loader.load*` call sites in `protocols/`. This task's pattern (`loader\.(load|load_funding|load_premium|load_quotes)\(` on `*.py`, excluding `results/` and `review_archives/`) found 31 in `protocols/`, 0 in `collectors/` and `data_contract/`, and 17 in `registry/test_loader_guard.py`. The audit's pattern may have differed by one match (for example a multi-line call or an alias). This does not change the classification (data-read uses, not launch intake). Not reconciled. `NOT PROVEN` which pattern is exact.

---

## 4. Existing V3 capability inventory

Chain: defined → imported → actually called → data producer → data consumer → production path.

| Candidate | Defined | Imported | Actually called | Produces | Consumes | Production path | Assessment |
|---|---|---|---|---|---|---|---|
| `access_policy.attest()` | yes | tests | tests only | in-process `VerifiedIdentity` | `decide()` | none | Not authentication evidence (own docstring) |
| `access_policy.decide()` | yes | tests | tests only | `Decision` | none in production | none | Pure policy; no OS identity input |
| `registry_contract` | yes | by `access_policy`, `ledger_v3` | tests and libraries | validated records | libraries | none | Record validators only |
| `ledger_v3.prepare()` | yes | by `ledger_store` | via `Ledger.append` paths; tests, `measure_ledger_v3.py` | applies/validates a record | Ledger state | none | Validates a Ledger record; not a request entrypoint |
| `ledger_store.Ledger` | yes | tests, measure script | tests, `measure_ledger_v3.py` | durable chain | readers | none | Durable append; no caller identity |
| `loader.load*` / `check_*` | yes | many protocol scripts | yes | data frames, access log | scripts | research scripts | Data-read guard; logs `getpass.getuser()` |
| `register_hypothesis.py` | script | n/a | manual CLI | `registry/hypotheses.jsonl` | `loader` | manual | Hypothesis registration CLI; not a launch interface |

No V3 component is both called in production and accepts a launch request. (`VERIFIED IN SOURCE`)

---

## 5. OS authentication mechanism inventory (`VERIFIED ON LAB` unless stated)

| Item | Evidence | Meaning for C1 |
|---|---|---|
| OS | Ubuntu 26.04 LTS, kernel 7.0.0-44-generic | platform fact |
| systemd | 259 (259.5-0ubuntu3.4), +SECCOMP +ACL +PAM etc. | socket activation and peer-credential facilities exist at the platform level |
| Python | 3.14.4; `socket.SO_PEERCRED` attribute present; `socket.SO_PEERPIDFD` attribute NOT present in the module (numeric use not tested) | kernel peer credentials reachable from Python; PIDFD variant unconfirmed |
| User `lab` | uid 1000, gid 1000, groups `lab adm cdrom sudo dip plugdev users lxd`; only non-system user listed | Among the inspected system-level `pishadow-*` unit definitions across V2/V3, all 31 entries specify `User=lab`. The interactive operator also uses account `lab`. User-level systemd units and D-Bus policy were not inspected |
| V3 service identities | `pishadow-v3-exchangeinfo.service` (`User=lab`, oneshot, runs `collectors/exchange_info_snapshot.py`) and `.timer`; identical to repo copies; 31 `User=lab` entries across V2/V3 `pishadow-*` units | no dedicated V3 principals, no trusted-writer or requester account |
| V3 users/groups | no user or group matching `pishadow|v3|ledger|broker|launch` | none exist (name pattern only) |
| Sockets | `*.socket` units present are system units (ssh, dbus, snapd, systemd-*, etc.); none for pishadow/V3; `ss -xl` showed 62 unix entries and none matching `pishadow|v3|launch|coord|broker`; no socket/FIFO files under `/home/lab/pishadow_v3` or `/tmp/Project` | no V3 listener or socket activation configured |
| Socket permissions for V3 | not applicable: none exists | — |
| Authorization config | `/etc/sudoers.d` contains only `README` (contents not read); `lab` is in group `sudo`; polkit installed (`pkaction`), rules directory lists default and distribution rules (names only, contents not read) | possible authorization facilities exist; whether any affects a V3 endpoint is `NOT PROVEN` |
| `/run/user/1000` | `drwx------ lab lab` | per-user runtime directory exists; not evidence of a V3 endpoint |

Within the inspected configuration and available evidence (the 31 inspected system-level `pishadow-*` entries with `User=lab`, and the interactive operator account `lab`), the kernel peer UID alone would not distinguish the intended requester from another process running as `lab` (`INFERENCE` from `VERIFIED ON LAB` facts). This inference does not extend to unit definitions or accounts that were not inspected (for example user-level systemd units). Distinguishing them would need a different principal separation, which is an owner decision (§10).

Not tested: the behavior of any mechanism, the absence of systemd socket definitions outside the listed directories, and a user-level systemd instance's unit set.

---

## 6. C1-A through C1-D assessment

### C1-A — Authenticated entrypoint — `NOT PROVEN` (missing)

- Receiving process: none exists. (`VERIFIED IN SOURCE`, `VERIFIED ON LAB`)
- Kernel identification of the peer: `SO_PEERCRED` (pid, uid, gid at connect time) is a documented platform facility and is available in Python on Lab; a connect-time credential snapshot has a documented PID-reuse limitation, which the Master and earlier drafts address via PIDFD/cgroup attestation (accepted ORDER-04 event order concerns the worker side, not this intake). Applicability to C1 is `NOT PROVEN`.
- Forgeability: peer credentials provided by the kernel are not client-supplied; JSON username, environment, argv, `getpass.getuser()` and `attest()` are client- or process-controlled and are not evidence. (`INFERENCE` from platform semantics)
- Independent verification by the receiver: the receiver would read the credential from the kernel; not implementable or testable now.
- Absent/malformed/unavailable identity evidence: required behavior would be rejection before any side effect. No code exists; this is `PROPOSED` as a requirement only.

### C1-B — Defined launch-request contract — partially grounded

Fields that exist in an authoritative or source contract (`VERIFIED IN SOURCE`):

| Field | Meaning | Producer today | Trust | Validation source |
|---|---|---|---|---|
| `launch_id` | Ledger launch identifier, `[A-Za-z0-9-]{8,64}` | caller of `Ledger.append` (no production caller) | caller-supplied until durable append | `ledger_v3._str` / `_REF`, uniqueness `DUPLICATE_ID` |
| `invocation_id` | 32 lowercase hex, intended as the systemd InvocationID | caller (Ledger contract: from OS attestation) | must come from OS attestation, not a client | `_INV`; uniqueness |
| `unit` | `pishadow-exp-….service` | caller | caller-supplied until attested | `_UNIT`; uniqueness |
| `lease_expires_utc` | must equal ts + min(max_lease_s, time to expiry) | caller | computed from Ledger state | `_prep_launch` |
| experiment reference | the registered experiment (`make_registration(xid, …)`) | registration record | Ledger state | `_exp_of`, state must be REGISTERED (launch) or CLOSED_ABORTED/LEASE_LAPSED (resume) |

A request identifier, a requester claim, and any `launch_attempt_ref` do not exist in an authoritative contract as C1 inputs. They are `OPEN`:

- a request identifier (for duplicate detection) is `PROPOSED` only as a need; its generator, durability and mapping are not defined;
- `launch_attempt_ref` generator and its mapping to `launch_id` remain `OPEN`; no equivalence is assumed;
- `launch_id`, `invocation_id`, UID lease identity and the systemd InvocationID are distinct identifiers; no equivalence between a request identifier and any of them is asserted.

Minimum fields that can be grounded today are therefore: an experiment reference and the requested action kind (launch/resume), both traceable to Ledger state. Everything about requester identity must come from the OS, not the request body. (`INFERENCE`)

### C1-C — Validation and rejection before side effects — partial

Distinguish five levels:

| Level | Existing capability | What it does not establish |
|---|---|---|
| Request syntax validation | `ledger_v3._keys/_str/_int` regex and key-set checks; `strict_json` | says nothing about who sent it |
| Requester authentication | none | — |
| Requester authorization | `access_policy.decide()` pure logic over a `VerifiedIdentity`; no OS-derived identity input | identity is in-process `attest()`; not a boundary |
| Scientific launch eligibility | `ledger_v3.prepare()` can evaluate state transitions without mutation (full validation first, then apply) | it validates against Ledger state only; it does not authenticate; `prepare()` followed by `apply` is the append path |
| Durable launch authorization | Access Ledger append (accepted single authorization source; classification discrepancy preserved, see §11) | occurs only at append |

Pure validators can be called before UID allocation, systemd activation, worker start and Ledger mutation because they are pure (`VERIFIED IN SOURCE`: `ledger_store.py:428` validates "no mutation" first). That does not make them sufficient: they validate content and Ledger state, not identity, and Ledger state can change between validation and append (`INFERENCE`; append re-validates under lock).

### C1-D — Request-level duplicate handling

| Case | C1 alone | Depends on |
|---|---|---|
| duplicate delivery of the same request | can be detected only if a request identifier exists and a record of seen identifiers survives; no such record exists | C2 for durability |
| concurrent requests, same principal | in-memory serialization possible within one live receiver (`INFERENCE`); not durable | C2/C10 |
| concurrent requests, same experiment | Ledger append rejects a second launch for a RUNNING experiment (`ledger_v3.py:276-285`, uniqueness of `launch_id`/`invocation_id`/`unit`); only at append | C2 for pre-effect |
| retry after caller timeout | cannot be classified as duplicate or new without a durable request identity | C2 |
| retry after Coordinator interruption | same | C2, C5, C6/RD |
| duplicate prevention before UID/systemd side effects | not provided by any existing mechanism | C2 (and C3 for UID reservation) |
| duplicate prevention only at Ledger append | exists (flock-serialized append and uniqueness checks) | — |

No durable request journal, marker or registry is proposed here. If durable pre-effect duplicate prevention is wanted, that is C2's responsibility and remains `OPEN`.

---

## 7. Trust-boundary and failure matrix

"Side effects possible" refers to what could already exist when the case occurs. No mechanism exists today, so every "expected behavior" is a requirement statement (`PROPOSED`), not an observed behavior.

| # | Case | Evidence available | Expected rejection / unresolved behavior | UID/systemd/Ledger side effect already possible? | Owning capability |
|---|---|---|---|---|---|
| 1 | Unauthenticated local process | kernel peer credentials (if mechanism exists) | reject before any effect | none, if rejection precedes effects | C1 |
| 2 | Authenticated but unauthorized principal | authenticated UID/GID | reject; policy definition is an owner decision | none | C1 (authentication), policy `OPEN` |
| 3 | Forged username/request identity | request body is untrusted | ignore body identity; use OS evidence only | none | C1 |
| 4 | Malformed/incomplete request | syntax validators | reject (`MalformedInput`/`LedgerRuleError`-style) | none | C1 |
| 5 | Duplicate request | none durable | unresolved; needs request identity | possible if first request passed effects | C1 detection scope; durable part C2 |
| 6 | Concurrent requests | in-process lock only | unresolved across processes; Ledger serializes only at append | possible duplicate pre-append effects | C2/C10 |
| 7 | Client disconnect/timeout | none | unresolved: request may or may not have been admitted | possible | C1 (reporting), C2 (state) |
| 8 | Receiver crash during handling | none | unresolved; no recovery procedure is invented | possible | C2, C5, C6/RD |
| 9 | Unavailable identity evidence | n/a | fail closed: reject | none | C1 |
| 10 | Unavailable/degraded downstream authorization dependency (e.g. Ledger state, policy source) | `LedgerDegraded` / uncertain-marker exist in Ledger code | reject or hold; do not admit on partial evidence | none if admission waits | C1 admission; C7/C11 for Ledger |

---

## 8. C1/C2/C3 responsibility boundary

- **C1:** trusted request intake, OS requester authentication, request validation, admission boundary.
- **C2:** durable pending-attempt identity and pre-activation correlation.
- **C3:** UID allocation and UID lease lifecycle (owner scope decision of 2026-12-14: no Ledger mutation, no scientific launch authorization).

Dependencies: C1 admission needs C2 to be restart-safe and duplicate-safe before side effects; C1 does not hold UID lease facts or Ledger launch facts. The request receiver must not become a second source of truth for UID leases or Ledger launch facts. No journal, naming registry or independent marker is added. The `launch_attempt_ref` generator and mapping to `launch_id` stay `OPEN`.

---

## 9. Minimal capability boundary (PROPOSED)

If C1 is built, its smallest responsibility boundary is:

1. Receive a launch/resume request through a boundary where the kernel (not the client) supplies the requester's identity.
2. Reject, before any side effect, requests whose OS identity evidence is absent, malformed, unavailable or outside the owner-defined authorized set.
3. Validate request syntax and reference to a Ledger-known experiment using existing pure validators, treating that as non-authoritative pre-checking.
4. Hand an admitted request to the next stage (C2/C3 and the Coordinator) without writing UID, systemd or Ledger state itself.

Not decided here: process model, service identity, socket/transport, authorization policy, request format beyond the grounded fields, implementation mechanism, where it runs (Persistent vs On-Demand).

---

## 10. Owner decisions and unresolved dependencies (all `OPEN`)

| Dependency | Why it matters for C1 |
|---|---|
| Trusted requester principal (UID/GID/group/service account) | In the inspected configuration, the 31 inspected system-level `pishadow-*` entries and the interactive operator use account `lab`; within that evidence the OS cannot distinguish them by UID alone |
| Authorization policy for who may submit (sudoers/polkit/other) | Authentication is not authorization |
| Transport/boundary choice (e.g. Unix socket with peer credentials, socket activation, other OS-authenticated IPC) | Candidates exist as platform facilities only; none selected |
| D-02.A Persistent vs On-Demand, and delegated execution | Affects who owns the listener; not decided |
| D-01 production Ledger path/configuration; D-03 trusted writer OS principal; D-02.B/D-02.C | Outside C1; may constrain it |
| Request identifier existence/generator/durability | Duplicate handling; belongs to C2 |
| `launch_attempt_ref` generator and mapping to `launch_id`; I-1/I-2 | `OPEN` / `NOT PROVEN` |
| Missing evidence to distinguish candidate transports | no mechanism was deployed or tested on Lab, so no comparison against requirements is possible |

Nothing in this document selects, assumes or implies any of these.

---

## 11. Explicit non-authorization and preserved statuses

This document authorizes no implementation, no production use, no listener, socket, service, user or group, no Ledger/UID-pool write, no systemd or permission change.

Preserved without reinterpretation: D-02.A OPEN (no topology selected); HD-E2-D04-ABORT-02 (responsibility boundary only); HD-E2-09; UNIT-IDENTITY-03 Option A; UNIT-SCOPE-05 Option B; ORDER-04 Option A (event order only, no mechanism or directive selected); OS-level Access Ledger sole-writer requirement; `recover_uncertain()` same trusted writer identity (trigger/procedure OPEN and NOT AUTHORIZED); UID-pool authority scope; E2 read-only within accepted scope; no second journal, marker or naming registry; UID-pool durable lease as pending-attempt anchor PROPOSED / NOT PROVEN; `launch_attempt_ref` and its mapping OPEN; I-1/I-2 OPEN / NOT PROVEN.

Documentary classification discrepancies preserved, not resolved: (1) "Access Ledger is the single scientific launch-authorization source" is a Proposal constraint `NOT APPROVED` in Brief 0.2 §2, `OWNER-ACCEPTED` in UID-Pool 0.3 §4 and Adjudication 0.2 §3, and not recorded as owner-accepted in Master R10.13; (2) the wider E2 design is `PROPOSED / NOT APPROVED` in Brief §2 while Adjudication §3 labels the ORDER-04 gate `OWNER-ACCEPTED`.

| Item | Status |
|---|---|
| E2-D04 | OPEN |
| G0-VAL-E2 | OPEN |
| G0 | OPEN |
| D6.6b | NOT APPROVED |
| Implementation | NOT AUTHORIZED |
| Production | NOT APPROVED |
| Pre-start Ledger append | NOT AUTHORIZED |
| Broker Draft 0.6 §3 | NOT ADOPTED |

---

## 12. Evidence limitations and reproducibility

- Source analysis used grep/`git`/`sha256sum`/`sed` reads of the working tree at HEAD `d0f4d15…`; the three Ledger code files and `V3_PHASE_1B_LEDGER.md` are untracked and unreviewed. Tests were read for existence only (66 test functions in `test_ledger_v3.py`, 32 in `test_access_policy.py` by `def test` count) and were not run.
- Call-chain conclusions are pattern-based; individual protocol scripts were not traced end to end. Loader call-site count 31 (this task) vs 32 (audit) is unreconciled (§3).
- Host findings are bounded to the listed directories and the commands used: unit files in `/etc/systemd/system`, `ls` of socket-unit directories, `ss -xl` (name filter), `getent` name patterns, polkit/sudoers directory listings (contents not read), `python3` attribute checks. Scope of the `User=lab` finding: 31 inspected system-level `pishadow-*` entries (service units and drop-ins matched by `/etc/systemd/system/pishadow-*.service` and `pishadow-*.service.d/*.conf`) plus the interactive operator account; it does not cover every possible V2/V3 unit. Not inspected: user-level systemd units, D-Bus policy, `/etc/polkit-1` contents, other hosts, runtime behavior, any `/proc` data by deliberate inspection. Absence statements are not host-wide impossibility claims.
- Peer-credential semantics and PID-reuse behavior are platform knowledge (`INFERENCE`), not tested on Lab in this task.
- Inputs 3 and 4 are not on Lab (§2). Input 6's task-text hash differs from the Lab file by one digit; the Lab value was used.
- Reproduction: run the listed read-only commands against `/home/lab/pishadow_v3` (HEAD `d0f4d15…`) and `/etc/systemd/system`; compare hashes in §3.
- No changes were made to Lab source, configuration, services, permissions, DB, Ledger or Production. The only new file is this document and its working path under `/tmp/Project/R10.13/`.

## 13. Revision log (Draft 0.1 → Draft 0.2)

| Item | Where applied |
|---|---|
| Scope overstatement corrected: "all V3 and V2 units run as `lab`" replaced by the precise statement that among the inspected system-level `pishadow-*` unit definitions across V2/V3 all 31 entries specify `User=lab`, the interactive operator also uses `lab`, and user-level systemd units and D-Bus policy were not inspected | §5, `User lab` row |
| Peer-UID inference kept, explicitly scoped to the inspected configuration and available evidence; not extended to uninspected units | §5 closing paragraph |
| Same scoping applied to the owner-dependency row | §10, first row |
| Scope of the `User=lab` finding stated | §12 |
| Header baseline | Document line |
| Unchanged | Verdict `MINIMAL V3 C1 CAPABILITY REQUIRED`; C1-A…C1-D findings; C1/C2/C3 boundaries; dependency of durable pre-effect duplicate protection on C2; all source hashes and input discrepancy disclosures; 31 vs 32 `loader` call-site discrepancy; `ss -xlp` disclosure; all uninspected host areas; all accepted owner decisions and gates; no mechanism, requester principal, authorization policy or process model selected |

No new source or host inspection was performed for this revision.

**Document status:** PROPOSED / NOT APPROVED. This is a technical feasibility proposal. It is not an owner decision and does not authorize implementation or production use.