# Phase 1C-0 / E2-D04 --- Access Ledger Launch-Writer Integration Contract (DRAFT 0.2)

**Status:** WORKING DOCUMENTARY INTEGRATION CONTRACT --- NOT APPROVED. Draft 0.2 adds source adjudication; no approval or execution authority.\
**Authority:** Owner accepted the plan to define one V3-owned trusted
pre-start writer that reuses the existing Access Ledger library. This
acceptance does not approve implementation, schema changes, G0,
G0-VAL-E2 or D6.6b.\
**Evidence basis:** owner-provided Claude source-only report dated
2026-12-13T10:13Z; report SHA-256 recorded below.\
**Current verdict:** `PARTIAL LIBRARY CAPABILITY ONLY`.\
**Scope:** define the minimum integration boundary among V3 UID lease
authority, E2 observation, systemd invocation identity, existing Access
Ledger library and broker authorization.\
**Non-scope:** implementation, DB/schema migration, UID pool selection
details, E2 persistence location selection, runtime verification,
permission changes, production, commit/push.

## 1. Purpose and design conclusion

The inspected V3 working tree contains reusable Access Ledger library
capability:

`Ledger.append` → cooperative lock / `flock` → `_append_locked` →
`ledger_v3.prepare` → `_prep_launch` → envelope / write-ahead marker /
write + fsync / `apply()` / marker resolution.

The source report found no production launch writer/caller, no actual
systemd InvocationID acquisition, no UID allocator/pool producer, no E2
implementation and no broker consumer in the searched scope.
`ledger_v3.py` and `ledger_store.py` are reported untracked, not
committed.

**Minimum architecture candidate:** one V3-owned trusted launch-writer
path composes the existing pure transition layer and append-only store.
It does not create a second Access Ledger, a second UID journal, a
broker proxy, or a new general-purpose orchestration layer.

This contract is a boundary and ordering proposal. It is not proof that
the existing library can already be safely called from `ExecStartPre`,
nor that the current Ledger state model supports the proposed append
timing.

## 2. Authority and source-of-truth boundaries

  ------------------------------------------------------------------------
  Concern                 Sole authority / source Writer / consumer rule
                          of truth                
  ----------------------- ----------------------- ------------------------
  OS UID allocation and   V3 UID-pool             Produces durable
  lifecycle               authority/journal       `uid_lease_ref`,
                                                  `target_uid_value`,
                                                  namespace coordinate and
                                                  lifecycle state. Access
                                                  Ledger must not
                                                  allocate/release UIDs.

  Scientific launch       Access Ledger           Existing Ledger
  authorization and                               transition/store remain
  exclusivity                                     authoritative. UID-pool
                                                  state alone never
                                                  authorizes scientific
                                                  access.

  Actual unit and         systemd manager,        `unit` and
  invocation identity     resolved from a real    `InvocationID` must not
                          PIDFD belonging to a    be trusted from caller
                          process in the unit     input or an environment
                                                  variable.

  E2 observation          Independent E2 observer E2 remains read-only
                          and its evidence record with respect to target
                                                  resources, Access Ledger
                                                  and UID-pool lifecycle.

  Launch orchestration    Trusted V3 launcher /   Joins references from
  and correlation         pre-start gate          the separate
                                                  authorities; does not
                                                  become a competing
                                                  source of truth.

  Broker peer identity    Actual per-message      Broker authorizes
                          PIDFD, systemd          `(unit, InvocationID)`
                          unit/InvocationID       through Access Ledger
                          resolution, cgroup      and checks the worker's
                          cross-check and PIDFD   UID against the UID-pool
                          revalidation            lease. No PID-number
                                                  fallback.
  ------------------------------------------------------------------------

No layer may infer another layer's authority from a status label. `FREE`
is not proof of cleanliness; E2 evidence is not a lifecycle transition;
UID possession is not scientific authorization; Access Ledger
authorization is not proof that the sender is the authorized process.

## 3. Minimum correlation and lineage contract

### 3.1 Proposed shared launch-attempt key

The trusted launcher creates one opaque, unique `launch_attempt_ref`
before reserving a UID. The same value is proposed to be used as the
existing Access Ledger `launch_id`, **only if source review confirms
that `launch_id` has compatible launch-attempt semantics**.

The key is a correlation identifier only. It is not an authority,
credential, UID, lease or authorization by itself.

The minimum cross-record joins are:

-   UID-pool record: `launch_attempt_ref` → `uid_lease_ref`,
    `target_uid_value`, namespace coordinate and pool lifecycle state.
-   E2 observation evidence: `launch_attempt_ref` + `uid_lease_ref` +
    target UID identifier + E2 specification/version +
    time/scope/coverage/results.
-   Access Ledger launch record: existing `launch_id` (= proposed
    `launch_attempt_ref`), experiment `id`, actual `unit`, actual
    `invocation_id`, and `lease_expires_utc`.
-   systemd: actual unit and InvocationID, independently resolved from
    the pre-start helper's real PIDFD.
-   broker request: actual per-message PIDFD → systemd unit/InvocationID
    → Access Ledger launch; UID checked against the UID-pool lease
    resolved by the same launch-attempt key.

This keeps each record authoritative for its own concern. The Access
Ledger does not copy the target UID or own the UID lifecycle. The
UID-pool journal does not become the scientific authorization source. E2
does not write either authority.

### 3.2 E2 observation reference and persistence

E2 must produce durable, independently identifiable observation evidence
before the launch writer appends authorization. The evidence must
identify the exact `launch_attempt_ref` and `uid_lease_ref`, the target
UID identifier, E2 spec/version, start/end time, declared and actual
checked scope, per-class results, overall result, and
visibility/permission errors.

The G0 design keeps the exact E2 schema, persistence location,
retention/integrity and owner/reviewer roles OPEN. This contract
therefore does **not** select a table, file, database or new journal.

The proposed shared `launch_attempt_ref` allows the E2 observation to be
found without adding an E2-result field to the existing Access Ledger
record. The E2 evidence must have a stable observation identifier and an
unambiguous terminal result for that launch attempt. If the evidence
store cannot uniquely resolve the accepted observation by
`launch_attempt_ref`, stop and return for explicit schema/lineage
review. Do not hide an `e2_observation_ref` in an unrelated field or
create a parallel authority.

### 3.3 No silent Access Ledger schema expansion

The inspected `LAUNCH_KEYS` set is reported as exact and currently
includes `type`, `id`, `launch_id`, `invocation_id`, `unit`, and
`lease_expires_utc`. It has no target UID, UID lease reference or E2
result reference.

Draft 0.1 therefore proposes **no Access Ledger schema change**. The
writer uses the existing `launch_id` as the shared correlation key,
conditional on confirming its semantics. If an explicit `uid_lease_ref`
or `e2_observation_ref` in the Ledger is later shown to be necessary,
that is a separate schema proposal with migration, compatibility, tests
and owner review. It must not be smuggled into this integration.

## 4. Trusted launch-writer boundary

### 4.1 Responsibility

The launch writer is the only V3-owned production caller authorized to
create the launch/resume Access Ledger transition for this launch path.
It must:

1.  receive a trusted launch-attempt context;
2.  resolve the UID-pool lease by `launch_attempt_ref`;
3.  verify the lease is durable, active for this attempt and bound to
    the target UID and authority namespace;
4.  verify a durable E2 observation exists for the same attempt and UID
    lease and has an accepted terminal result under the then-approved E2
    contract;
5.  obtain the actual systemd `unit + InvocationID` from the attested
    pre-start identity path;
6.  validate the experiment registration and exact existing
    `_prep_launch` preconditions;
7.  append through the existing `Ledger.append` / `_append_locked` path;
8.  fail closed if any source is missing, ambiguous, stale, inconsistent
    or degraded.

The writer does not allocate/release/quarantine UIDs, perform E2 scans,
clean residuals, recover uncertain Ledger writes, or authorize
production deployment.

### 4.2 OS-enforced writer authorization

The source report establishes cooperative serialization (`thread lock` +
`flock`) but no process/UID authorization. `flock` is not an
authorization boundary.

Before implementation, the design must identify one permitted OS writer
principal and prove: - owner and group of the Ledger file and every
parent directory; - file and directory modes, ACLs and relevant
mount/namespace exposure; - who can open the Ledger for write and who
can create/replace the file or parent directory; - how non-writer
processes, including experiment workers and `v3-research`, are prevented
from writing; - how the writer's executable and configuration are
protected from modification by the worker; - how concurrent launch
attempts are serialized and how non-cooperative writes are
detected/handled.

The exact writer UID/service identity is **OPEN**. Do not assume that
`root`, `v3-research`, `pishadow-data`, or a new service account is
selected merely because it appears in historical documents.

### 4.3 `ExecStartPre=!` is a candidate, not an authorization decision

The pre-start helper may be the bounded writer entry point, but its
effective UID, GID, supplementary groups, capabilities,
`NoNewPrivileges`, filesystem namespaces, read/write paths and
executable integrity must be established from the actual unit and
runtime. The `!` prefix is not permission to assume unrestricted root or
to bypass all sandbox controls. Do not substitute `+` to make the helper
work.

The helper must not be able to access protected research data or the
broker data path. It is a control/authorization helper only. E2 remains
an independent read-only observer.

## 5. Actual systemd invocation binding

### 5.1 Required evidence path

The unit's planned name is not proof of its actual identity. The
`InvocationID` must be obtained from the actual pre-start process
context:

1.  systemd starts the trusted unit and assigns its invocation identity;
2.  the pre-start helper obtains a real PIDFD for itself;
3.  the PIDFD is transferred over a trusted local FD-passing channel to
    the designated resolver/observer;
4.  systemd resolves that PIDFD to the actual unit and InvocationID
    (candidate API: `GetUnitByPIDFD`);
5.  the result is cross-checked against the expected trusted unit
    definition and actual cgroup;
6.  the resulting actual unit/InvocationID is bound to the same
    `launch_attempt_ref` and UID lease.

The exact PIDFD acquisition/transfer protocol and API availability are
not implemented in the inspected source. This is a candidate protocol,
not an assertion that `GetUnitByPIDFD` exists or works on the Lab host.

### 5.2 Forbidden identity shortcuts

-   Do not trust `INVOCATION_ID`, `$INVOCATION_ID`, a client-supplied
    unit name or InvocationID as authority.
-   Do not use a numeric PID as a durable identity.
-   Do not fall back from required PIDFD resolution to
    `SO_PEERCRED → pidfd_open(pid)`.
-   Do not treat planned unit identity as actual post-activation
    evidence.
-   Do not infer invocation identity from UID or cgroup alone.

If PIDFD resolution, systemd lookup or cgroup cross-check is unavailable
or inconsistent, preflight fails and no Access Ledger launch
authorization is appended.

## 6. Conditional sequence and critical Ledger-state gate

The proposed ordering is:

1.  Validate the registered experiment and create `launch_attempt_ref`.
2.  Reserve the per-invocation UID durably in the V3 UID-pool authority
    before unit activation.
3.  Start the exact trusted system unit configured for the leased UID
    worker.
4.  In `ExecStartPre=!`, obtain and resolve the helper's actual PIDFD to
    systemd unit/InvocationID.
5.  Run independent E2 over the approved whole-visible `/proc` scope
    before any worker task under the leased UID exists. No cgroup-only
    filtering.
6.  Persist the E2 observation evidence and verify it is complete,
    unambiguous and acceptable.
7.  Invoke the trusted Access Ledger writer with the same
    `launch_attempt_ref`, UID lease, E2 evidence and actual
    unit/InvocationID.
8.  Only after the writer gate succeeds may systemd proceed to worker
    `ExecStart`.
9.  The worker connects directly to the broker. For every request, the
    broker resolves the actual sender PIDFD, systemd unit/InvocationID
    and cgroup; revalidates the PIDFD; resolves the Access Ledger
    launch; and checks the sender UID against the UID-pool lease.
10. If any gate fails, worker `ExecStart` is not authorized. The UID is
    not silently released or cleaned; separate D6.6b lifecycle authority
    determines quarantine/recovery.

### 6.1 Blocking semantic issue: `_prep_launch` produces `RUNNING`

The Claude source report states that `_prep_launch` creates a launch
state `RUNNING` with a lease. Under the proposed ordering, the Ledger
append occurs in `ExecStartPre`, before worker `ExecStart`.

It is **not yet proven** that `RUNNING` means "launch
authorization/lease is active" rather than "the experiment worker has
actually started and is running." This distinction is mandatory.

Therefore: - do not implement or approve the pre-start append until the
exact state semantics and downstream consumers are inspected; - if
`RUNNING` denotes a started worker, the proposed pre-start append is
semantically incorrect; - do not silently reinterpret `RUNNING`, invent
a `PREPARED` state, or mutate the Ledger schema in this contract; - if
the existing state model cannot represent pre-start authorization
accurately, stop and prepare a separate minimal state/ordering proposal
for owner review.

This is the immediate next source-level question.

## 7. Failure and recovery contract

  -------------------------------------------------------------------------------------------
  Failure point                               Required result         Authority
  ------------------------------------------- ----------------------- -----------------------
  UID reservation not durable or ambiguous    Do not activate unit;   UID-pool authority /
                                              preserve evidence       launcher

  InvocationID cannot be resolved or          No E2-to-Ledger         Trusted pre-start gate
  disagrees with unit/cgroup                  authorization;          
                                              preflight fails         

  E2 incomplete, failed, non-terminal or      No Ledger append;       E2 reports; launch gate
  mismatched to UID lease/attempt             worker does not start   blocks

  Ledger append fails before durable intent   No worker start;        Ledger writer/store
                                              preserve failure        
                                              evidence                

  Ledger write/fsync uncertain or handle      No worker start; do not Existing operator
  degraded                                    auto-recover or retry   recovery
                                              blindly                 (`recover_uncertain`)

  Ledger append succeeds but `ExecStart`      Do not leave an         Recovery owner remains
  fails before worker starts                  unexamined `RUNNING`    OPEN
                                              authorization; invoke   
                                              only an explicitly      
                                              authorized              
                                              abort/recovery path     

  Worker starts but broker cannot resolve     Deny broker request; do Broker
  PIDFD/unit/InvocationID/cgroup/UID/ledger   not weaken identity     
                                              checks                  

  UID pool and Access Ledger disagree         Deny launch/data        Relevant authority
                                              access; preserve both   owners; no silent
                                              records                 repair
  -------------------------------------------------------------------------------------------

The report found no production caller for `close(outcome=aborted)` and
no automatic observer of unit failure after append. The owner of that
compensation path, its trigger and crash-recovery behavior remain OPEN.
`recover_uncertain()` remains an operator recovery action; it must not
be called by E2, the broker request path or an untrusted helper.

A failed unit is not proof that the UID is clean or releasable. E2
findings, UID quarantine, unit stop, Access Ledger close and UID release
remain distinct outcomes and authorities.

## 8. Broker contract remains unchanged

The broker's authorization principal remains `(unit, InvocationID)`. The
later D6.5/D6.6 design uses per-message `SCM_PIDFD` → systemd
unit/InvocationID resolution → cgroup cross-check → PIDFD revalidation.
The worker is a direct broker client. No proxy is introduced.

The broker: - derives identity from the actual message PIDFD, not client
fields; - resolves the Access Ledger launch by actual
unit/InvocationID; - resolves the corresponding UID-pool lease by the
shared launch-attempt key; - checks actual worker credentials against
the leased target UID and accepted namespace mapping; - denies if any
binding is missing, stale, ambiguous or inconsistent.

E2 evidence is a precondition and audit lineage, not a second broker
authorization source. The broker does not rerun E2 or mutate E2,
UID-pool or Access Ledger state.

## 9. Explicitly unresolved items

1.  Exact semantics of Access Ledger `RUNNING` and whether pre-start
    append is valid.
2.  Actual production writer identity and OS-enforced file/directory
    access boundary.
3.  Whether existing `launch_id` is semantically suitable as
    `launch_attempt_ref`.
4.  E2 evidence persistence location, stable observation ID and unique
    lookup by launch attempt.
5.  Exact PIDFD acquisition and FD transfer to the independent
    resolver/E2 observer.
6.  Actual `GetUnitByPIDFD` availability and systemd version/behavior on
    Lab.
7.  Authorized `close(aborted)`/compensation caller and crash recovery
    after successful append but failed worker start.
8.  Existing library commit/review status; both `ledger_v3.py` and
    `ledger_store.py` are reported untracked in the inspected working
    tree.
9.  Broker implementation and D6.6b FD recipient isolation remain
    absent/unverified in the searched scope.
10. UID-pool implementation, E2 mapping/credential semantics and all
    G0/D6.6b approvals remain OPEN.

## 10. Acceptance criteria for a later technical review

A later review may accept this integration only when it can demonstrate,
with exact source and tests: - one existing Ledger append path, no
second Ledger/journal; - a unique shared launch-attempt correlation key
with unambiguous UID/E2/Ledger lineage; - OS-enforced writer
authorization, not merely cooperative `flock`; - actual systemd
unit/InvocationID obtained from a real PIDFD, not caller strings; - E2
evidence persisted before launch authorization and bound to the same UID
lease/attempt; - correct semantics for the Ledger state written before
worker start; - deterministic failure handling for degraded/uncertain
append and `ExecStart` failure; - broker authorization from actual
per-message PIDFD and `(unit, InvocationID)`, with UID lease
cross-check; - no E2 lifecycle authority, no duplicate source of truth,
no proxy, and no silent fallback.

This document does not authorize tests, implementation or Lab runtime
work. Any runtime inspection requires a separate explicit owner
authorization after the documentary contract is reviewed.

## 11. Evidence provenance and status

Source-specific findings derive from the owner-provided Claude report
dated 2026-12-13T10:13Z, SHA-256:

`446cf55e643c0667102ec9ded1d40506d083ee688eb38b4fdb7c78881ad36084`

The report's scope excludes `protocols/results/`, archives, V2, host
inventory, DB, `/proc`, systemd runtime and application execution.
Pattern searches cannot exclude dynamic dispatch or code outside the
searched scope. ChatGPT has not independently accessed the Lab
repository or runtime.

-   HD-E2-09: ACCEPTED.
-   HD-E2-01...08: OPEN.
-   E2-D04: OPEN.
-   G0-VAL-E2 / G0: OPEN.
-   D6.6b: NOT APPROVED.
-   Per-Class Draft 0.12: unchanged / NOT APPROVED.
-   No implementation, tests, DB/runtime/host inventory, permissions,
    production action, commit or push.


---

## 11. Draft 0.2 — source adjudication of `RUNNING`, abort/recovery and identity reuse

The bounded Claude read-only source report dated 2026-12-13T10:29Z has now been reviewed and adjudicated in:

`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_RUNNING_SEMANTICS_AND_ABORT_RESUME_SOURCE_ADJUDICATION_DRAFT_01.md`

**Verdict: `SEMANTICS UNRESOLVED`.**

The inspected implementation treats `RUNNING` as a recorded launch authorization with an active lease; it does not check that a worker has started. However, the inspected documentation does not define `RUNNING` in that domain sense. The source report also found no production caller for abort compensation or resume after append/worker-start failure. Thus the source result does not prove incompatibility, but it is insufficient to approve pre-start append.

### 11.1 Owner decision required — meaning of `RUNNING`

The owner must explicitly decide whether `RUNNING` means:
- durable authorization/lease recorded, without asserting worker execution; or
- worker actually started.

If authorization/lease is selected, the owner must accept that the lease clock begins at append time and includes pre-start delay. No silent reinterpretation is allowed.

### 11.2 Owner decision required — abort/recovery authority

The owner must identify the single trusted component and trigger responsible for `close(outcome="aborted")`, crash recovery after append-before-start, uncertain append reconciliation, and subsequent resume. Every resume requires a new `launch_id`; the report also identifies permanent uniqueness constraints on `unit` and `invocation_id`.

No component is selected by this contract. No implementation authority is created.

### 11.3 Additional identity constraint

The source report says `unit` is globally unique across Ledger history. A reusable systemd unit name may therefore collide on a later invocation/restart. The intended systemd unit lifecycle must be reconciled with this identity rule before implementation. Do not silently relax Ledger uniqueness or invent a naming scheme.

### 11.4 Current gate

- Source inspection: completed within Claude's reported repository/search scope only.
- Semantic verdict: `SEMANTICS UNRESOLVED`.
- Pre-start Ledger append: **NOT APPROVED**.
- `ExecStartPre` and PIDFD/systemd binding: candidate only.
- Abort/recovery authority: OPEN.
- Unit-name reuse vs permanent uniqueness: OPEN.
- No tests, runtime, DB, `/proc`, systemd runtime, writes, permissions, implementation, production action, commit or push.
