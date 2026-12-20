# E2-D04 — Independent Source Review of the Committed V3 Ledger Library

**Review type:** bounded, read-only source review.  
**Reviewed ref:** `development/v3-build` at `9bdb34e3de4a184f1a80336e1fa523ccefbc3393`.  
**Review date:** 2026-12-20.  
**Verdict:** **REUSABLE LIBRARY CAPABILITY CONFIRMED; END-TO-END LAUNCH/AUTHORIZATION INTEGRATION NOT PROVEN.**  
**Authority:** this review does not approve the E2-D04 Draft 2.3 integration, implementation, Lab/runtime inspection, permission changes, or Production activity.

## 1. Scope and method

Reviewed the active branch tree and the relevant source/document paths: `data_contract/ledger_v3.py`, `ledger_store.py`, `access_policy.py`, `loader.py`, `measure_ledger_v3.py`, `test_ledger_v3.py`, `test_access_policy.py`, `registry/register_hypothesis.py`, the existing exchange-info systemd unit/timer, `docs/V3_PHASE_1A_ACCESS_POLICY.md`, `docs/V3_PHASE_1B_LEDGER.md`, and the normative body of the historical E2-D04 Draft 2.3. Candidate source paths and non-Python configuration paths were checked for Ledger, broker, launcher, UID-pool, E2 and systemd integration references.

No tests, measurement scripts, application entrypoints, Lab, host, DB, `/proc`, systemd manager, or Production systems were executed or inspected. This is not a full audit of every protocol's data-reader behavior and makes no claim about external/manual launchers or code outside the repository.

## 2. Confirmed reusable Ledger capability

1. `data_contract/ledger_v3.py` is a pure transition/validation layer. It defines exact launch keys at line 43: `type`, `id`, `launch_id`, `invocation_id`, `unit`, and `lease_expires_utc`. `_prep_launch()` at line 275 validates launch/resume transitions, rejects previously used launch IDs, invocation IDs and unit names, calculates the fixed lease from the append timestamp, and transitions the experiment to `RUNNING`. `find_launch()` at line 455 matches a unit and InvocationID against the Ledger state and requires a currently valid RUNNING lease. `resolve_claim()` at line 466 is a pure decision helper.
2. `data_contract/ledger_store.py` is the persistence layer. `Ledger.__init__()` at line 277 opens the supplied path; `_append_locked()` at line 376 performs validation, durable intent-marker creation, line write/fsync, in-memory application and marker resolution; `append()` at line 413 is the public append API. `load_state()` at line 150 uses a shared flock and refuses an uncertain marker. `recover_uncertain()` at line 214 is an explicit recovery API.
3. The append-only chain, exact schemas, launch/claim rules, lease handling, and uncertain-write protocol are real committed source capabilities. They are not merely proposals in documentation.

## 3. Integration findings

### F-01 — No production launch writer/caller found

The reviewed active source paths contain no non-test production caller that composes a registration/UID/E2/attestation context and calls `Ledger.append()` for `launch` or `resume`. The concrete append callers found are in `data_contract/test_ledger_v3.py` (tests) and `data_contract/measure_ledger_v3.py` (a benchmark/concurrency/replay/crash-recovery measurement harness writing only under a temporary directory). The latter is not a launcher or production writer.

**Disposition:** library API exists; production launch writer remains NOT PRESENT in the reviewed repository scope.

### F-02 — Broker consumer and OS-derived identity are absent

`find_launch()` accepts `unit` and `invocation_id` as function arguments. The helper can validate supplied values against Ledger state, but it does not obtain or attest those values from a PIDFD, systemd manager, cgroup, or per-message broker context. No broker request path, PIDFD transfer/resolution client, cgroup cross-check, or per-message sender revalidation was found in the reviewed active source/configuration paths.

**Disposition:** the pure broker-facing lookup helper exists; actual broker identity acquisition and enforcement remain NOT PRESENT / NOT PROVEN.

### F-03 — No UID-pool producer or E2 evidence integration found

The Ledger schema has no UID lease or E2 observation fields, consistent with Draft 2.3's no-silent-schema-expansion rule. However, the reviewed active tree contains no UID-pool authority/producer, durable UID lease lookup, E2 observer/evidence writer, or unique E2-evidence lookup bound to a launch attempt. No producer composes these authorities before Ledger append.

**Disposition:** cross-authority lineage and ordering remain NOT PRESENT / OPEN. No schema expansion is recommended by this review.

### F-04 — Cooperative serialization is not OS writer authorization

`Ledger.__init__()` accepts a caller-supplied path and opens it with `O_RDWR` (plus `O_CREAT` when requested) and mode `0600` for creation. The store uses thread locking and `flock` for cooperative serialization. The reviewed source does not establish a designated writer UID/GID, protected parent-directory ownership/modes, ACLs, mount/namespace policy, or denial of writes/replacement by workers or other principals. File creation mode alone does not establish those controls for an existing file or its parent path.

**Disposition:** OS-enforced single-writer authorization remains NOT ESTABLISHED. Do not equate `flock` with authorization.

### F-05 — Current access-policy and loader path is separate from Ledger v3

`data_contract/access_policy.py` remains the Phase 1A pure policy using `VerifiedIdentity` from `attest()`; its own source explicitly warns that this in-process stand-in is not a security boundary. It consumes parsed v2 registry records, not Ledger v3 state. `data_contract/loader.py` still uses `registry/hypotheses.jsonl` and appends `registry/access_log.jsonl`; it does not call `ledger_store`, `ledger_v3`, or the Phase 1A access policy. `registry/register_hypothesis.py` writes the older hypotheses JSONL, not the V3 Ledger.

**Disposition:** the V3 Ledger, Phase 1A access policy, and current loader are separate code paths; no integrated authorization data path is established.

### F-06 — No experiment systemd unit or launcher

The active systemd configuration contains only the exchange-info oneshot collector and its timer. The service runs `collectors/exchange_info_snapshot.py`; no experiment worker, coordinator, pre-start helper, template/transient unit, or launcher integration is present in the reviewed active tree.

**Disposition:** no source evidence for actual pre-start execution credentials, InvocationID acquisition, or worker-start ordering.

## 4. Alignment with the E2-D04 Draft 2.3 contract

- The exact launch record key set and fixed lease calculation in source are compatible with the contract's stated existing Ledger record shape and Owner-accepted `RUNNING` meaning: durable launch authorization/lease recorded, not proof that the worker has started.
- Permanent uniqueness of `launch_id`, `invocation_id`, and `unit` is enforced by the current transition state. The source does not decide the corresponding systemd lifecycle or naming strategy.
- The store has a durable write-ahead intent marker and a positive-proof `recover_uncertain()` mechanism. This establishes library-level recovery mechanics, **not** an approved invocation trigger, coordinator recovery procedure, abort reconciliation, idempotency, or crash/resume protocol. Contract §§7 and 9 correctly keep those OPEN.
- Draft 2.3's remaining integration gates remain open: OS writer authorization; actual PIDFD-derived systemd identity; UID-pool and E2 evidence lineage; production writer/coordinator; broker enforcement; and the approved failure/recovery lifecycle. Pre-start Ledger append remains NOT APPROVED.

## 5. Documentation discrepancies

`docs/V3_PHASE_1B_LEDGER.md` line 3 still says the library is “NOT committed, awaiting independent review”, which is stale at this reviewed ref: both `ledger_v3.py` and `ledger_store.py` are committed in the active branch. The same document's line 71 says `load_state` takes “no lock”, but source line 150 and following code take a shared `flock`; it is read-only in the sense that it writes no ledger data, not lock-free.

These are documentation corrections only. The reported historical test/measurement figures were not independently rerun in this review.

## 6. Disposition and next evidence boundary

**Source-review verdict:** reusable library capability confirmed; end-to-end integration not proven.

No architecture choice is made. No implementation is authorized. No Lab/runtime or Production work follows from this review. Keep E2-D04, G0-VAL-E2 and G0 OPEN; keep D6.6b NOT APPROVED; keep pre-start Ledger append NOT APPROVED. Keep D-02.A and D-01 at KEEP OPEN and D-02.B, D-02.C and D-03 OPEN.

The next useful evidence step within the present source-only boundary is to close the documentation discrepancies and update the current state to distinguish the committed Ledger library from the still-absent integration. Any runtime authorization investigation or integration implementation requires its own applicable authorization and must not be inferred from this review.

## 7. Files and line references

- `data_contract/ledger_v3.py`: 43, 275, 455–466.
- `data_contract/ledger_store.py`: 150, 214, 276–277, 376–420.
- `data_contract/access_policy.py`: 1–31, 60.
- `data_contract/loader.py`: 1–10, 41–54.
- `data_contract/measure_ledger_v3.py`: 1–16, 25–45, 54–90.
- `data_contract/test_ledger_v3.py`: test-only Ledger append/recovery/concurrency call sites.
- `registry/register_hypothesis.py`: legacy `hypotheses.jsonl` writer.
- `collectors/systemd/pishadow-v3-exchangeinfo.service`: only active service unit found in the relevant configuration inventory.
- `docs/V3_PHASE_1B_LEDGER.md`: lines 3 and 71; `docs/V3_PHASE_1A_ACCESS_POLICY.md`: Phase 1A stand-in and future broker boundary.
- Historical E2-D04 Draft 2.3: §§4–10 and current normative supplement; integration and recovery gates remain OPEN.
