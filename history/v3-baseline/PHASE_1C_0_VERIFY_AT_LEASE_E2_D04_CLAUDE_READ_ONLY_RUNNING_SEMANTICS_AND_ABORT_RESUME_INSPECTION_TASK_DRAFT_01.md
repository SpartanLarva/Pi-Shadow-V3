# Phase 1C-0 / E2-D04 --- Claude Read-Only Adjudication Task: Access Ledger RUNNING Semantics and Abort/Resume Lifecycle (DRAFT 0.1)

**Task type:** bounded source-only inspection; no execution.\
**Status:** HANDOFF DRAFT --- not yet executed.\
**Purpose:** resolve the blocking semantic question in Access Ledger
Launch-Writer Integration Contract Draft 0.1: whether `_prep_launch`'s
`RUNNING` state can validly be created in `ExecStartPre`, before worker
`ExecStart`, and establish the actual abort/resume/recovery caller
path.\
**Repository:** `/home/lab/pishadow_v3`, branch `main` (re-read current
HEAD and working-tree status before inspection).\
**Required report timestamp:** UTC.\
**Primary contract:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_01.md`.

## 1. Strict scope

Read-only inspection of current V3 source, tests as static text, and
documentation relevant to Access Ledger state semantics and launch
lifecycle.

Inspect at minimum: - `data_contract/ledger_v3.py`; -
`data_contract/ledger_store.py`; - `data_contract/test_ledger_v3.py` and
any other Ledger-related tests (read only; do not run); -
`docs/V3_PHASE_1B_LEDGER.md`; - all other V3 source/docs references to
`RUNNING`, `LEASE_LAPSED`, `CLOSED_ABORTED`, `close(outcome=aborted)`,
`resume`, `find_launch`, `resolve_claim`, `exp_state`, `_prep_launch`,
and launch lease expiry.

Search the entire V3 repository, excluding `.git`, `protocols/results/`,
and review archives. State exact exclusions. Do not infer beyond the
searched scope.

## 2. Questions that must be answered with exact file/line evidence

### A. Meaning of `RUNNING`

1.  What exact state is created by `_prep_launch` for a new `launch`
    record?
2.  What exact state is created by `resume`?
3.  Is `RUNNING` defined as:
    -   authorization/launch lease active;
    -   systemd unit invocation accepted/activating;
    -   experiment worker process actually started;
    -   worker confirmed ready/serving;
    -   or something else?
4.  Which documentation defines the semantics? Quote only the minimum
    phrase and cite exact lines.
5.  Which functions and non-test callers consume `RUNNING`? Does any
    consumer infer that worker code has actually started?
6.  Is there an existing distinct event/state that can represent
    "pre-start authorization granted, worker not yet started" without
    changing schema or semantics?

### B. Launch record and correlation semantics

1.  What is the precise meaning and lifecycle of `launch_id`?
2.  Is `launch_id` generated for a single launch attempt and suitable to
    serve as `launch_attempt_ref`, or is that an unsafe semantic
    overloading?
3.  What uniqueness constraints apply to `launch_id`, `unit`, and
    `invocation_id`?
4.  Are `unit` and `invocation_id` validated only syntactically, or are
    they attested elsewhere in current source?

### C. Abort / close / resume / expiry

1.  Exact preconditions and transitions for `close(outcome="aborted")`.
2.  Exact preconditions and transitions for `resume`.
3.  Exact lease-expiry transition to `LEASE_LAPSED`.
4.  All production, test, measurement and documentation callers of these
    operations.
5.  Is `close(aborted)` idempotent? What happens on duplicate, stale,
    expired or mismatched invocation?
6.  What happens if launch append succeeds in `ExecStartPre`, but
    `ExecStart` fails or systemd unit activation fails before worker
    process start?
7.  Is there any existing launcher/supervisor/systemd callback that
    detects this and performs the correct close/recovery transition?
8.  If no caller exists, identify the smallest missing responsibility
    without designing a new subsystem.

### D. Writer and durability semantics relevant to this gate

1.  What does `Ledger.append` return and what state is persisted
    before/after `apply()`?
2.  On degraded/uncertain append, what exact caller-visible state and
    recovery preconditions apply?
3.  Can the proposed writer distinguish "append definitely absent",
    "append definitely committed", and "append outcome uncertain" using
    existing APIs?
4.  Which operation is allowed to call `recover_uncertain()`? Is there
    any production caller?

## 3. Caller classification

For every relevant symbol, provide a table: - symbol; - definition
file/lines; - production callers; - test callers; - measurement/tool
callers; - import-only or unreferenced status; - what state/authority it
consumes or mutates.

Do not equate import, definition, test invocation, measurement
invocation and production caller.

## 4. Required conclusion

Choose exactly one source-supported verdict:

-   `PRE-START SEMANTICS COMPATIBLE`: `RUNNING` is demonstrably an
    authorization/lease state and does not claim the worker has started;
    existing state model can represent pre-start append safely.
-   `PRE-START SEMANTICS INCOMPATIBLE`: `RUNNING` means worker has
    started/another later lifecycle point; pre-start append would
    misstate state.
-   `SEMANTICS UNRESOLVED`: source/docs/consumers do not establish the
    meaning or caller behavior sufficiently.

Then state whether the current library supports the proposed pre-start
append without a state/schema change. Do not propose or implement a new
state. If incompatible/unresolved, identify the exact minimal decision
that must return to documentary design.

## 5. Evidence quality

-   Provide exact paths and line ranges for every material claim.
-   Re-read current `git rev-parse HEAD`, `git status --short`, and
    `git ls-files` status for `ledger_v3.py` and `ledger_store.py` as
    static repository metadata only. Do not change the tree.
-   Record SHA-256 for the inspected source files and docs.
-   Clearly separate source fact, documentation statement, test
    assertion, inference and unknown.
-   State whether each cited file is tracked, modified, untracked or
    ignored.
-   Do not use prior report hashes as substitutes for current hashes.

## 6. Hard prohibitions

Do not: - run tests, Python modules, scripts, benchmarks or application
code; - import project modules or invoke functions; - access DB, host
services, systemd runtime, `/proc`, sockets, processes or logs; -
start/stop/restart units or inspect live service state; - write or
modify any file, including generated reports inside the repository; -
alter permissions, users, groups, ACLs or service configuration; -
commit, push, stage, stash, checkout, reset or clean; - inspect
`protocols/results/`, archives, V2 or production; - create a new state,
schema, journal, writer, proxy or implementation.

Return a report in the chat or outside the repository. No code changes.
No tests. No runtime operations.

## 7. Expected output

1.  Repository identity and read-only working-tree status.
2.  Exact state-transition trace for launch, resume, close-aborted and
    expiry.
3.  Caller matrix.
4.  Evidence for the meaning of `RUNNING`.
5.  Specific answer for the `ExecStartPre` append timing.
6.  Failure/recovery behavior after append but before worker start.
7.  One verdict from §4.
8.  Remaining minimum documentary decision, if any.

**Do not claim implementation readiness or G0/D6.6b approval.**
