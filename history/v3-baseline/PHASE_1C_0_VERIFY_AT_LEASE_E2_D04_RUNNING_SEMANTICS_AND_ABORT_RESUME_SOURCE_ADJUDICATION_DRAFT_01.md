# Phase 1C-0 / E2-D04 — RUNNING Semantics and Abort/Resume Source Adjudication (DRAFT 0.1)

**Status:** SOURCE-REPORT ADJUDICATION — DOCUMENTARY ONLY; NOT APPROVED.  
**Evidence origin:** owner-provided Claude read-only source report, 2026-12-13T10:29Z.  
**Repository identity reported by Claude:** `/home/lab/pishadow_v3`, branch `main`, HEAD `d0f4d1581f08df5c54cec14849de086327051f23`.  
**Verification boundary:** ChatGPT has not independently accessed the Lab repository or runtime. This adjudication evaluates the supplied report, not a fresh Lab inspection.

## 1. Verdict

**`SEMANTICS UNRESOLVED`.**

The supplied source evidence shows that the implementation operationally treats `RUNNING` as a recorded launch authorization with an unexpired lease. It does not show that a worker has started. However, the documentation does not define `RUNNING` with that meaning, and the source tree has no production caller that owns compensation/recovery after a successful append followed by worker-start failure.

Therefore:
- The source code does not establish a direct incompatibility with pre-start append.
- The evidence is insufficient to approve pre-start append.
- The current `ExecStartPre` append proposal remains **NOT APPROVED**.
- No new state, schema change, reinterpretation, implementation or runtime action is authorized by this adjudication.

## 2. Established source facts in the supplied report

### 2.1 State transition and effective meaning

- `_prep_launch` accepts an effective `REGISTERED` state; `resume` accepts `CLOSED_ABORTED` or `LEASE_LAPSED`.
- Both successful `launch` and `resume` transitions set raw state to `RUNNING`, write launch metadata and reserve eligible claims.
- The transition validates `launch_id`, `invocation_id`, `unit` and lease timestamp. It does not verify that a process or systemd unit has started.
- The reported consumers (`_access`, `find_launch`, `exp_state`) use `RUNNING` as a recorded launch plus active lease/access authorization. None asserts that worker code has begun.
- Lease expiry is lazy: effective state becomes `LEASE_LAPSED`, while raw state remains `RUNNING`.
- `close(aborted)` checks raw `RUNNING` and current `launch_id`; it can therefore close after lease lapse. It does not release claims.
- A second `close(aborted)` is not idempotent and returns `INVALID_TRANSITION`.
- `resume` after experiment expiry is rejected.

### 2.2 Documentation and tests

- The inspected documentation shows the state diagram and fixed/no-renewal lease, but does not define whether `RUNNING` means authorization recorded, activation underway, or worker started.
- The supplied report found no test asserting that the worker has started when state is `RUNNING`.
- No separate pre-start authorization state exists. This adjudication does not propose one.

### 2.3 Callers and recovery

- The supplied search found no production caller for launch, close, resume, or `recover_uncertain` in its searched scope.
- `recover_uncertain` is documented as an operator operation; it is not an automatic worker recovery path.
- No production component was found to close an authorization as aborted or resume after `ExecStart`/activation failure.
- The search scope excluded protected result/archive areas, V2, host, DB, `/proc`, systemd runtime and application execution. Dynamic dispatch and code outside that scope remain unassessed.

### 2.4 Attempt identity

- `launch_id` is unique across the full Ledger history and must be new for every resume.
- `close` requires the current `launch_id`.
- `unit` and `invocation_id` are also reported as globally non-reusable identifiers. The report infers that a systemd restart using the same unit name and a new InvocationID would collide with the permanent uniqueness rule.
- The fields are syntax-validated but are caller-supplied; this source does not attest their actual systemd origin.

### 2.5 Append durability boundary

- A returned envelope means append completed through fsync.
- Some `LedgerDegraded` paths mean append did not start; others mean append outcome is uncertain. The exception type alone does not distinguish them.
- A durable append can return an envelope while `self.degraded` is set because marker cleanup failed. The caller must inspect degraded state.
- `recover_uncertain` is operator-driven and may return `ABSENT`/`LANDED` only when supported by evidence; otherwise it raises `LedgerDegraded`.

## 3. Adjudication: what is and is not proven

**Supported inference:** implementation consumers treat `RUNNING` as an active authorization/lease record, not as proof of worker execution.

**Not proven:** that this is the accepted domain meaning of `RUNNING`. The documentation is silent, and the name plus “OS-attested unit instance” wording can be read as a started unit instance.

**Not proven:** which trusted component owns abort compensation and recovery after append but before successful worker start.

**Not proven:** that the current pre-start design can safely recover every failure window, including crash/uncertain-append cases.

Accordingly, the only defensible verdict is `SEMANTICS UNRESOLVED`, matching Claude's own conservative classification.

## 4. Required owner decisions before any implementation approval

Two explicit decisions are required. These are policy/authority decisions, not code-level choices to infer.

### HD-E2-D04-RUNNING-01 — Meaning of `RUNNING`

Choose and document one meaning:
1. **Authorization/lease recorded:** a durable Ledger launch authorization exists and its lease is active; this state does not assert that the worker has started.
2. **Worker started:** the state asserts that the worker has actually begun execution; in that case, the proposed pre-start append is semantically incompatible.

If option 1 is selected, the owner must explicitly accept that the lease clock begins at the Ledger append timestamp and includes all pre-start delay.

### HD-E2-D04-ABORT-02 — Abort/recovery authority

Identify the single trusted component and trigger that owns:
- `close(outcome="aborted")` when append succeeded but worker start/activation failed;
- handling of process crash between append and worker start;
- reconciliation of uncertain append outcomes without treating a typed `LedgerDegraded` exception as proof of absence;
- any later `resume`, with a new `launch_id` and the required new invocation identity.

The component, its authority boundary, and its crash/retry behavior must be specified before implementation. This adjudication does not select a component or grant it authority.

## 5. Additional material finding: identity uniqueness

The reported permanent uniqueness of `unit` means a reusable systemd unit name may conflict with subsequent launches/restarts. This is a separate unresolved contract issue. Do not silently relax Ledger uniqueness or invent a new unit naming scheme. Reconcile the intended systemd unit lifecycle with Ledger identity semantics in the documentary contract before implementation.

## 6. Updated disposition of the Integration Contract

The Integration Contract Draft 0.1 remains a valid working proposal but its prior wording that the next source inspection would decide the semantic gate must be superseded by this adjudication:

- Source inspection is complete within the reported scope.
- The result is `SEMANTICS UNRESOLVED`, not `PRE-START SEMANTICS COMPATIBLE`.
- The source evidence supports the authorization/lease interpretation at code-consumer level, but documentation and owner intent do not establish it as the domain contract.
- Pre-start append remains NOT APPROVED pending the two owner decisions above and a documented abort/recovery authority.
- Unit-name reuse and permanent uniqueness must be resolved.
- No implementation, tests, DB/runtime, permissions, production action, commit or push was performed or authorized.

## 7. Status snapshot

- HD-E2-09: ACCEPTED (unchanged).
- HD-E2-01…08: OPEN (unchanged).
- New HD-E2-D04-RUNNING-01: OPEN — owner decision required.
- New HD-E2-D04-ABORT-02: OPEN — owner decision required.
- E2-D04: OPEN.
- G0-VAL-E2 / G0: OPEN.
- D6.6b: NOT APPROVED.
- Per-Class Draft 0.12: unchanged / NOT APPROVED.
- Access Ledger Launch-Writer Integration Contract: NOT APPROVED.
- No Lab/runtime verification is claimed.

## 8. Source report references

Owner-provided Claude report `Pasted markdown(20261213-103137).md`:
- State transitions and lazy lease semantics: §2, lines 24–38.
- Caller classification and search boundary: §3, lines 40–55.
- `RUNNING` implementation meaning vs documentation: §4, lines 57–77.
- `launch_id` uniqueness and caller-supplied identity: §5, lines 79–89.
- Pre-start consequences and missing abort/resume caller: §6, lines 91–100.
- Append durability and uncertain outcome distinctions: §7, lines 102–111.
- Claude verdict and proposed owner decisions: §§8–10, lines 113–139.
