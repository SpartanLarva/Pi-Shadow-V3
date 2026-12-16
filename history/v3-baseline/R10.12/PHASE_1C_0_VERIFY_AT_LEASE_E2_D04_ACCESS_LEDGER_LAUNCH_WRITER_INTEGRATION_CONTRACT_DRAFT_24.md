# Phase 1C-0 / E2-D04 --- Access Ledger Launch-Writer Integration Contract (DRAFT 2.4)

**Status:** WORKING DOCUMENTARY INTEGRATION CONTRACT --- DRAFT 2.4 / NOT APPROVED.\
**Current authority:** §§1--11 are the normative integration contract; §19 is the current normative owner-decision/evidence supplement; §§20--23 are historical revision records; §24 is the current Draft 2.4 revision record. Historical addenda preserve prior evidence and decisions without acting as current normative sections.\
**Accepted decisions preserved:** `RUNNING` domain meaning, one trusted coordinator responsibility boundary, distinct worker-unit identity per durable Ledger launch/resume, event ordering, Option B, OS-level sole-writer requirement and same-writer `recover_uncertain()` responsibility. None authorizes implementation or execution.\
**Evidence basis:** bounded source-only reports and owner-reported Lab facts remain explicitly qualified; no independent Lab verification is claimed by ChatGPT.\
**Current evidence verdict:** reusable library capability is partially established; production integration, effective OS authorization, recovery capability and runtime behavior are not proven.\
**Current local authority pointers:** Master R10.12; Register Draft 0.60; Human Decision Sheet Draft 0.44 (filename suffix 45); Proposal Draft 0.8; Broker support Contract Draft 0.6 (only §§2 and 4 relied on; §3 NOT ADOPTED).\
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

This contract is a boundary and ordering proposal. The owner has
accepted the domain meaning of `RUNNING` as durable authorization/lease
recorded, not worker-start proof, and accepted one trusted launch
coordinator as the abort/recovery responsibility owner. This does not
prove that the existing library can already be safely called from
`ExecStartPre`, nor resolve the remaining unit-identity, trigger,
crash-recovery, writer-authorization or runtime gates.

## 2. Authority and source-of-truth boundaries

  --------------------------------------------------------------------------
  Concern                 Sole authority /        Writer / consumer rule
                          source of truth         
  ----------------------- ----------------------- --------------------------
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

  E2 observation          Independent E2          E2 remains read-only
                          observer and its        with respect to target
                          evidence record         resources, Access Ledger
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
  --------------------------------------------------------------------------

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
clean residuals, or authorize production deployment.

The same trusted Ledger writer identity also owns the responsibility for
`recover_uncertain()` and for the append/commit uncertainty boundary.
This is an accepted responsibility assignment, not blanket permission to
run recovery automatically. The trusted writer identity (acting for the coordinator) may invoke
`recover_uncertain()` only under a separately specified and approved
recovery procedure with an established trigger, required evidence,
idempotency behavior and crash/restart handling. Until that procedure is
approved, uncertain/degraded outcomes remain fail-closed; do not retry,
truncate, rename, quarantine or otherwise mutate the Ledger as an
inferred recovery action.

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

### 4.3 Pre-start helper boundary --- mechanism remains OPEN

A pre-start helper is only a candidate execution step; no concrete
systemd mechanism is selected. The helper is not a second OS writer
principal: any Ledger mutation must occur under the one owner-accepted
trusted writer identity. The helper must not execute under the leased
target UID, because that would collapse the separation between the
pre-start observer/control context and the experiment worker identity.

The helper's effective UID, GID, supplementary groups, capabilities,
`NoNewPrivileges`, filesystem namespaces, read/write paths and
executable integrity must be established from the actual approved design
and later runtime evidence. It must not access protected research data or
the broker data path. It is a control/attestation step only; E2 remains
an independent read-only observer. These requirements do not select a
process mapping or authorize implementation.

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

The exact PIDFD acquisition/transfer protocol and effective authorization
are not implemented or runtime-proven. Earlier source-review text stating
that `GetUnitByPIDFD` availability was unverified is historical and is
superseded only by the later owner-reported Lab introspection recorded in
the Draft 1.9 decision addendum: method availability was reported, not
independently verified by ChatGPT; effective D-Bus/polkit authorization
and runtime behavior remain OPEN.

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
4.  Run the separately designed pre-start attestation step (candidate
    execution location only) to obtain and resolve the helper's actual
    PIDFD to systemd unit/InvocationID. No `ExecStartPre=` prefix or
    other unit mechanism is selected by this sequence.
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

### 6.1 Owner-accepted domain meaning of `RUNNING` --- implementation still gated

The owner accepted on 2026-12-13 that Access Ledger `RUNNING` means
**durable authorization/lease recorded**. It means a launch
authorization has been durably recorded and its lease is active; it does
**not** assert that the experiment worker has started or is executing.

The owner also accepts the timing consequence: the lease clock begins at
the durable Ledger append (`ts`) and includes all pre-start delay. The
writer must not reset or silently extend that clock after `ExecStart`.

This owner decision resolves the domain-definition choice for this
integration. It does not change the source-only adjudication verdict
`SEMANTICS UNRESOLVED`: the inspected source/documentation did not
itself contain this explicit domain definition. The owner decision
supplies the missing domain contract; it is not source or runtime
verification.

No new state, schema or reinterpretation is introduced. The existing
`RUNNING` state is used with the owner-accepted meaning above. Pre-start
append is still **NOT APPROVED for implementation** until the remaining
failure/recovery and identity gates in this contract are closed.

## 7. Failure and recovery contract

  -------------------------------------------------------------------------------------
  Failure point                                 Required result     Authority
  --------------------------------------------- ------------------- -------------------
  UID reservation not durable or ambiguous      Do not activate     UID-pool
                                                unit; preserve      authority /
                                                evidence            launcher

  InvocationID cannot be resolved or            No E2-to-Ledger     Trusted pre-start
  disagrees with unit/cgroup                    authorization;      gate
                                                preflight fails     

  E2 incomplete, failed, non-terminal or        No Ledger           E2 reports;
  mismatched to UID lease/attempt               append; worker      launch gate
                                                does not start      blocks

  Ledger append fails before durable intent     No worker start;    Ledger
                                                preserve failure    writer/store
                                                evidence            

  Ledger write/fsync uncertain or handle        No worker start;    Same trusted
  degraded                                      preserve exact      Ledger writer
                                                uncertainty         identity /
                                                evidence; no        coordinator owns
                                                blind retry or      recovery
                                                automatic           responsibility;
                                                mutation            invocation
                                                                    procedure and
                                                                    trigger remain
                                                                    OPEN

  Ledger append succeeds but `ExecStart`        Do not leave an     Same trusted
  fails before worker starts                    unexamined          Ledger writer
                                                `RUNNING`           identity /
                                                authorization;      coordinator owns
                                                preserve unit,      reconciliation
                                                Ledger and          responsibility;
                                                process evidence    abort trigger,
                                                pending approved    evidence,
                                                disposition         procedure and
                                                                    idempotency
                                                                    remain OPEN

  Coordinator/helper crashes after systemd N    o worker start; C   oordinator owns
  activation but before durable Ledger append   no Ledger           pending-attempt
                                                authorization;      reconciliation;
                                                block identity      no reuse until
                                                reuse until         release/unload
                                                release/unload      is proven; no
                                                is proven; no       UID release
                                                UID release         

  Worker starts but broker cannot resolve       Deny broker         Broker
  PIDFD/unit/InvocationID/cgroup/UID/ledger     request; do not     
                                                weaken identity     
                                                checks              

  UID pool and Access Ledger disagree           Deny launch/data    Relevant
                                                access; preserve    authority owners;
                                                both records        no silent repair
  -------------------------------------------------------------------------------------

The report found no production caller for `close(outcome=aborted)` and
no automatic observer of unit failure after append. The owner has now
accepted **one trusted V3 launch coordinator** as the sole
responsibility owner for the append → activation/start sequence and for
reconciliation when activation/start fails or the append outcome is
uncertain. This is a responsibility-boundary decision, not an
implemented caller.

The exact event evidence/trigger for `close(outcome=aborted)`, the
conditions under which the trusted writer may invoke
`recover_uncertain()`, crash recovery after coordinator/process/host
interruption, idempotency, and resume orchestration remain OPEN and must
be specified and approved before implementation.

**Additional OPEN source-capability dependency:** the available source
reports do not establish that existing store evidence can reliably
distinguish `committed`, `proven-absent` and `uncertain/degraded` across
all failure paths. A prior Claude report (2026-12-13T14:28Z) described
`LedgerDegraded` and marker-removal cases that may collapse or obscure
that distinction; that report was not part of the current documentary
review set and has not been independently revalidated here. Until the
primary report/source is re-reviewed, the three-way classification
capability is OPEN. Do not infer absence from an error string, retry,
rollback, truncate, or release a UID on that basis.

The owner-accepted responsibility assignment is unambiguous: the same
trusted Ledger writer identity that performs normal append/commit owns
`recover_uncertain()`; there is no separate permanent recovery writer or
independent operator-process owner. The responsibility owner must not be
confused with an approved trigger or an automatic action. Until a
recovery procedure is approved, an uncertain/degraded append is a
fail-closed hold: no worker start, no blind retry, no inferred rollback,
no `recover_uncertain()` invocation, and no UID release based only on
absence of a worker or elapsed time.

In particular, absence of a worker or a timeout alone must not be
treated as proof that an append is absent or that a UID is safe to
release. E2, the broker request path and untrusted helpers must never
invoke `recover_uncertain()`. Any future separately approved recovery procedure must first establish
whether the existing store evidence can distinguish `committed`,
`proven-absent` and `uncertain/degraded` outcomes across every relevant
failure path. That three-way classification capability is OPEN and must
not be presumed. This contract does not establish that the current store
can make the distinction, and does not define the trigger, evidence
threshold, procedure, retry policy, or automatic recovery behavior.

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

1.  Source/domain distinction: owner has accepted `RUNNING` as durable
    authorization/lease recorded (lease clock starts at append); the
    source-only report remains `SEMANTICS UNRESOLVED` because the code
    documentation did not define that domain meaning. This semantic
    choice is no longer an OPEN owner decision.
2.  Actual production writer identity and OS-enforced file/directory
    access boundary.
3.  Whether existing `launch_id` is semantically suitable as
    `launch_attempt_ref`.
4.  E2 evidence persistence location, stable observation ID and unique
    lookup by launch attempt.
5.  Exact PIDFD acquisition and FD transfer to the independent
    resolver/E2 observer.
6.  Owner-reported Lab capability: systemd 259.5 and
    `GetUnitByPIDFD` present by D-Bus introspection. ChatGPT has not
    independently verified the host or invoked the method. Effective
    D-Bus/polkit authorization, PIDFD provenance, runtime behavior and the
    complete attestation chain remain OPEN.
7.  One trusted V3 launch coordinator owns launch orchestration and
    failure reconciliation. The owner has separately accepted that
    `recover_uncertain()` belongs to the same trusted Ledger writer
    identity as append/commit; no separate permanent recovery writer or
    independent operator-process owner exists in the accepted model.
    Exact abort/recovery triggers, evidence requirements, invocation
    procedure, idempotency and crash-recovery/resume protocol remain
    OPEN; no production caller currently exists in the searched source
    scope.
8.  Existing library commit/review status; both `ledger_v3.py` and
    `ledger_store.py` are reported untracked in the inspected working
    tree.
9.  Broker implementation and D6.6b FD recipient isolation remain
    absent/unverified in the searched scope.
10. Implement and prove accepted Option B: distinct non-reused worker
    unit identity for each durable Ledger launch/resume attempt. The
    pending pre-append reservation lifecycle, crash reconciliation and
    evidence of systemd release/unload before reuse remain OPEN.
11. UID-pool implementation, E2 mapping/credential semantics and all
    G0/D6.6b approvals remain OPEN.
12. The current store's ability to distinguish `committed`,
    `proven-absent` and `uncertain/degraded` across all relevant failure
    paths is OPEN; the primary source report/evidence must be re-reviewed
    before any recovery procedure relies on that classification.
13. Coordinator/helper crash after systemd activation but before durable
    append requires pending-attempt reconciliation. Identity reuse remains
    blocked until systemd release/unload is positively established; no
    worker start, Ledger authorization or UID release is inferred.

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
append and `ExecStart` failure; - explicit same-writer recovery
responsibility plus a separately approved, fail-closed trigger/evidence/
idempotency/crash-recovery procedure before any recovery invocation; -
broker authorization from actual per-message PIDFD and
`(unit, InvocationID)`, with UID lease cross-check; - no E2 lifecycle
authority, no duplicate source of truth, no proxy, and no silent
fallback.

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

------------------------------------------------------------------------

> **Document structure and authority note (Draft 2.4):** §§1--11 are the current normative contract body. §19 is the current normative owner-decision supplement for accepted Option B and the owner-reported Lab systemd capability; it is intentionally outside the numbered body sequence but is an explicit current authority section. §§20--23 are historical revision records. §24 is the current Draft 2.4 revision record. All other entries explicitly titled "Historical addendum" preserve revision history and are not parallel normative sections. Subsection identifiers inside §§1--6 are normative; headings inside historical addenda are descriptive and are not normative cross-reference targets. The earlier Cross-Document Review Drafts 0.1/0.2 are historical review records and do not replace the current review status.

## Historical addendum --- Draft 0.2 source adjudication of `RUNNING`, abort/recovery and identity reuse

The bounded Claude read-only source report dated 2026-12-13T10:29Z has
now been reviewed and adjudicated in:

`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_RUNNING_SEMANTICS_AND_ABORT_RESUME_SOURCE_ADJUDICATION_DRAFT_01.md`

**Verdict: `SEMANTICS UNRESOLVED`.**

The inspected implementation treats `RUNNING` as a recorded launch
authorization with an active lease; it does not check that a worker has
started. However, the inspected documentation does not define `RUNNING`
in that domain sense. The source report also found no production caller
for abort compensation or resume after append/worker-start failure. Thus
the source result does not prove incompatibility, but it is insufficient
to approve pre-start append.

### Historical subsection --- Owner decision at Draft 0.2 --- superseded by Draft 0.3 acceptance

At Draft 0.2, the domain meaning of `RUNNING` was awaiting owner
selection. This was resolved by the owner on 2026-12-13 and is recorded
in the Draft 0.3 owner-decision record (historical addendum): `RUNNING` means durable authorization/lease recorded, not worker
execution; the lease clock begins at append and includes pre-start
delay.

### Historical subsection --- Owner decision at Draft 0.2 --- superseded in part by Draft 0.3

At Draft 0.2, the trusted abort/recovery responsibility owner was not
selected. The owner has now accepted one trusted V3 launch coordinator
as the sole responsibility owner for append → activation/start and
coordination of failed/uncertain-outcome reconciliation. The detailed
evidence trigger, crash recovery, idempotency and resume protocol remain
OPEN. Every resume requires a new `launch_id`; the source report also
identifies permanent uniqueness constraints on `unit` and
`invocation_id`.

This selects a responsibility boundary only; no implementation authority
or production caller is created.

### Historical subsection --- Additional identity constraint

The source report says `unit` is globally unique across Ledger history.
A reusable systemd unit name may therefore collide on a later
invocation/restart. The intended systemd unit lifecycle must be
reconciled with this identity rule before implementation. Do not
silently relax Ledger uniqueness or invent a naming scheme.

### Historical subsection --- Current gate

-   Source inspection: completed within Claude's reported
    repository/search scope only.
-   Semantic verdict: `SEMANTICS UNRESOLVED`.
-   Pre-start Ledger append: **NOT APPROVED**.
-   `ExecStartPre` and PIDFD/systemd binding: candidate only.
-   Abort/recovery responsibility owner: ACCEPTED as one trusted V3
    launch coordinator; exact trigger/crash recovery protocol: OPEN.
-   Unit-name reuse vs permanent uniqueness: OPEN.
-   No tests, runtime, DB, `/proc`, systemd runtime, writes,
    permissions, implementation, production action, commit or push.

## Historical addendum --- Draft 0.3 owner decisions recorded (2026-12-13)

The owner explicitly accepted the two proposed D04 domain/responsibility
decisions:

1.  **`RUNNING` domain meaning --- ACCEPTED:** durable
    authorization/lease recorded, not worker-start proof. The lease
    clock begins at the durable Ledger append and includes pre-start
    delay. No new state or schema is introduced.
2.  **Abort/recovery responsibility --- ACCEPTED:** one trusted V3
    launch coordinator is the sole responsibility owner for the append →
    activation/start sequence and reconciliation of failed/uncertain
    outcomes.

The second decision does not yet define the exact evidence-triggered
`close(aborted)` condition, crash recovery after
coordinator/process/host interruption, idempotency, or resume protocol.
Those remain OPEN. The source-only verdict remains
`SEMANTICS UNRESOLVED` as a description of what the inspected
source/docs established independently; the owner decision now supplies
the missing domain definition.

**Remaining immediate blocker:** Ledger `unit` is reported globally
unique across history, while systemd commonly reuses stable unit names.
This contract does not invent a naming scheme or relax Ledger
uniqueness. That identity/lifecycle relationship must be resolved from
source/design evidence before implementation. Writer OS authorization,
actual PIDFD / systemd identity binding, E2 persistence/lineage,
degraded-append reconciliation, broker implementation and FD isolation
also remain OPEN.

No code, tests, DB/runtime, permissions, production action, commit or
push is authorized. Pre-start append remains NOT APPROVED.

**Owner upload confirmation:** the owner reports that the updated
document set has been uploaded to Lab. This is recorded as
owner-reported only; ChatGPT has not independently verified Lab file
contents, hashes or runtime state.

------------------------------------------------------------------------

## Historical addendum --- Draft 0.4 bounded source review of Ledger `unit` identity vs systemd lifecycle

The owner confirmed upload of the R8.8 set (owner-reported only) and
agreed to proceed with the next bounded source-only task. The next task
is specified in:

`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_LEDGER_UNIT_IDENTITY_AND_SYSTEMD_REUSE_INSPECTION_TASK_DRAFT_01.md`

The review must establish the actual V3 unit naming/reuse design from
repository source and documentation, not from general systemd
capabilities. It must trace Ledger uniqueness across launch, close,
lapse and resume; enumerate actual V3 systemd unit definitions and
callers; and classify repeat-launch, restart, resume and retry scenarios
with `UNKNOWN` where evidence is absent.

No uniqueness relaxation, naming scheme, transient/template-unit policy
or new abstraction is selected. The review is read-only and excludes
tests execution, application execution, DB, `/proc`, systemd
manager/runtime, host inventory, permissions, production, staging,
commit and push.

**Current unit-identity gate:** OPEN pending Claude's report. The
verdict must be exactly one of
`COMPATIBLE — EXISTING PER-ATTEMPT UNIT IDENTITY PROVEN`,
`INCOMPATIBLE — STABLE UNIT REUSE REQUIRED`, or
`UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`. Even a compatible verdict
closes only this documentary blocker; pre-start append remains NOT
APPROVED pending all other gates.

**Current statuses unchanged:** HD-E2-09 ACCEPTED; HD-E2-D04-RUNNING-01
ACCEPTED; HD-E2-D04-ABORT-02 ACCEPTED at responsibility-boundary level;
HD-E2-01...08 OPEN; E2-D04 OPEN; G0/G0-VAL-E2 OPEN; D6.6b NOT APPROVED;
Per-Class Draft 0.12 unchanged / NOT APPROVED.

------------------------------------------------------------------------

## Historical addendum --- Draft 0.5 adjudication of Ledger `unit` uniqueness/systemd lifecycle report

Claude's owner-provided source-only report dated 2026-12-13T11:41Z
returned `UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`.

### Historical subsection --- Established Ledger behavior (as reported)

-   `_UNIT` validates the `pishadow-exp-...service` form; `_prep_launch`
    applies the same uniqueness checks to both `launch` and `resume`.
-   `launch_id`, `invocation_id` and `unit` are rejected with
    `DUPLICATE_ID` when already present in their respective state
    indexes.
-   The report found no deletion of `State.units`, `launch_ids` or
    `invocations` on close, resume, lease lapse or expiry. Replay
    rebuilds the indexes from envelopes.
-   Therefore, within the inspected Ledger implementation, each
    launch/resume record requires a new `unit`, a new `launch_id` and a
    new `invocation_id`. The report identifies `find_launch` as the only
    reader of `State.units`, keyed by one unit value.

This is source behavior reported by Claude, not yet an independently
verified ChatGPT source inspection. The global uniqueness rule is not
described in the cited Ledger document and remains an implementation
constraint that must be made explicit in the integration contract.

### Historical subsection --- What the repository review did not establish

The searched V3 scope contained only an unrelated oneshot exchange-info
collector and its timer. No experiment worker unit, launcher, template
or transient unit definition, production launch caller, restart policy
or retry design was found. The report excluded `protocols/results/` and
`review_archives/`; it did not inspect V2. Accordingly, neither
per-attempt unit identity nor stable-unit reuse is an established V3
design decision.

The report's scenario matrix leaves systemd behavior `UNKNOWN`. The
Ledger rejection of reusing a unit name is established as code behavior;
it does not by itself prove what systemd requires or what the intended
V3 launcher lifecycle should be.

### Historical subsection --- Adjudication and constraints

-   **Source-review verdict:**
    `UNRESOLVED — UNIT LIFECYCLE NOT SPECIFIED`.
-   Do not relax permanent/global Ledger uniqueness.
-   Do not assume a reusable stable unit name can produce another
    accepted Ledger launch/resume record.
-   Do not select a template/transient unit strategy by inference.
-   Do not treat test values containing attempt numbers as an accepted
    production naming contract.
-   No implementation or runtime verification follows from this report.

### Historical subsection --- Next bounded evidence step

The only identified uninspected V3 repository areas explicitly named by
the report as possible design evidence are `protocols/results/` and
`review_archives/`. A narrowly scoped read-only handoff has been
prepared:

`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_READ_ONLY_UNIT_LIFECYCLE_EVIDENCE_GAP_CLOSURE_INSPECTION_TASK_DRAFT_01.md`

It must classify material by authority (accepted, working proposal,
historical, test/measurement, or mere mention). If no authoritative V3
unit-lifecycle decision exists in those areas, the remaining issue
returns to the owner as an explicit design decision. V2 is not searched
because V3 is a new research lab and V2 is not its architecture/source
of truth.

**Current gate:** unit uniqueness vs intended systemd lifecycle remains
OPEN. Abort/crash-recovery details, writer OS authorization, actual
PIDFD/systemd binding, E2 persistence/lineage, degraded-append
reconciliation, broker implementation and FD isolation remain OPEN.
Pre-start Ledger append remains **NOT APPROVED**.

No code, tests, DB/runtime, `/proc`, systemd runtime, host inventory,
permissions, production action, commit or push was performed or
authorized.

## Historical addendum --- Draft 0.6 unit-lifecycle evidence-gap closure

### Historical subsection --- Evidence received

Owner-provided Claude source-only report dated 2026-12-13T11:54Z
returned:

`NO AUTHORITATIVE UNIT-LIFECYCLE DESIGN FOUND IN SEARCHED AREAS`.

The bounded search covered only `protocols/results/` and
`review_archives/`. In `protocols/results/`, textual files were
searched; binary/numeric `parquet`, `npz` and `npy` files were not
searched. The two review archives were inspected as streams without
extraction and contained historical Ledger copies, tests, measurement
code, documentation and review diffs. Those copies corroborate existing
Ledger behavior but do not define a worker/systemd lifecycle contract.

This is a bounded negative finding. It does not establish absence from
the entire repository, V2, external documents, or other unsearched
locations. The report did not inspect systemd runtime or execute tests.

### Historical subsection --- Combined source findings

The prior source report established that the current Ledger transition
logic enforces permanent/global uniqueness of `unit`, `launch_id` and
`invocation_id` across launch and resume records. The indexes are not
removed by close, lease lapse or expiry and are reconstructed by replay.
Therefore, every new launch/resume record requires a new value for all
three identifiers.

The new report found no authoritative V3 worker-unit lifecycle design in
the two previously excluded areas. It found no accepted requirement for
stable unit-name reuse and no accepted per-attempt naming contract. Test
fixture values containing attempt numbers remain test evidence only.

### Historical subsection --- Adjudication

`NO AUTHORITATIVE UNIT-LIFECYCLE DESIGN FOUND IN SEARCHED AREAS`.

The Ledger constraint is established by the reported source inspection;
the intended production unit lifecycle remains unspecified. Do not: -
relax or rewrite Ledger uniqueness; - infer a production naming scheme
from test fixtures; - claim that template/transient units are already
the V3 design; - treat a systemd restart with the same unit name as a
new accepted Ledger launch/resume record; - claim the bounded search
proves repository-wide absence.

### Historical subsection --- Owner decision --- ACCEPTED

Owner accepted `HD-E2-D04-UNIT-IDENTITY-03` on 2026-12-13: **one
distinct, globally non-reused worker-unit identity per Ledger
launch/resume attempt**. This preserves the existing permanent/global
`unit` uniqueness rule without changing Ledger semantics.

The decision is semantic identity cardinality only. It does not select
the mechanism that creates the unit name, nor does it approve
implementation.

The later technical design must separately define:

-   how a fresh unit name is generated/allocated for each attempt;
-   how the trusted launcher obtains and attests the actual systemd unit
    and InvocationID;
-   how systemd restart/retry behavior relates to a Ledger attempt;
-   how failed pre-start and post-append activation are reconciled;
-   how uniqueness survives process crashes and concurrent launchers.

Stable unit-name reuse would require a separately reviewed change to the
Ledger contract and its identity model; it must not be introduced as an
implicit workaround.

### Historical subsection --- Gate

Per-attempt worker-unit identity policy: ACCEPTED. The exact systemd
mechanism remains OPEN. Abort/crash-recovery, writer OS authorization,
actual PIDFD / systemd binding, E2 persistence/lineage, degraded-append
reconciliation, broker implementation and FD isolation remain OPEN.

Pre-start Ledger append remains NOT APPROVED. G0, G0-VAL-E2 and E2-D04
remain OPEN; D6.6b remains NOT APPROVED. No implementation, tests,
runtime, DB, permissions, production action, commit or push is
authorized by this document.

## Historical addendum --- Draft 0.7 owner acceptance of per-attempt worker-unit identity

Owner accepted `HD-E2-D04-UNIT-IDENTITY-03` on 2026-12-13: each Access
Ledger `launch` or `resume` record must use a distinct, globally
non-reused worker systemd unit identity. The decision preserves the
existing Ledger uniqueness behavior.

The decision does not select static, template-instance, transient, or
another unit-creation mechanism. It does not establish how the unit name
is generated, how actual systemd identity is attested, or how restart,
retry, crash recovery and failed activation are reconciled.

The accepted identity cardinality is not authentication. The trusted
launcher must still bind the actual unit and InvocationID using the
approved PIDFD/systemd evidence chain; caller-supplied strings are not
attestation.

**Status:** unit identity cardinality ACCEPTED. Exact systemd mechanism,
trusted unit/InvocationID acquisition, abort/crash recovery, writer OS
authorization, E2 persistence/lineage, degraded-append reconciliation,
broker implementation and FD isolation remain OPEN. E2-D04/G0/G0-VAL-E2
remain OPEN; D6.6b remains NOT APPROVED. Pre-start Ledger append remains
NOT APPROVED. No implementation, tests, runtime, DB, permissions,
production action, commit or push is authorized.

## Historical addendum --- Draft 0.8 systemd activation, InvocationID and worker-start ordering

### Historical subsection --- Claude mechanism-review result

The owner-provided Claude report dated 2026-12-13T12:09Z returned:

`NO CANDIDATE PROVEN — DESIGN CONTRACT INCOMPLETE`.

Reported source facts: - the current `_UNIT` expression accepts
`pishadow-exp-[A-Za-z0-9._-]{1,120}.service`; - `@` is not accepted, so
a conventional template-instance unit name is rejected by the current
Ledger validator; - no V3 coordinator, launcher, worker unit, PIDFD
helper, E2 module, UID pool producer or production Ledger caller was
found in the searched source scope; - static and transient units can
potentially be named within the current expression, but no V3
implementation/design proves either candidate; - the report did not
inspect the external D6.5/D6.6 documents referenced in project history
and did not verify the Lab systemd version.

This remains a source-only report, not independent ChatGPT Lab
verification.

### Historical subsection --- Authoritative systemd documentation checked separately

The following facts are supported by the official systemd manual pages:

1.  `systemd.exec(5)` states that `$INVOCATION_ID` is a randomized
    unique 128-bit identifier for each unit runtime cycle. A new value
    is assigned when the unit transitions from inactive to activating or
    active, and the same value is passed to all processes run as part of
    that unit.
2.  `systemd.service(5)` states that `ExecStartPre=` commands execute
    before `ExecStart=`; `ExecStart=` is run only after all non-ignored
    `ExecStartPre=` commands exit successfully. If a pre-start command
    fails, the remaining start commands are not executed and the unit is
    considered failed. The documentation also prohibits using
    `ExecStartPre=` to start long-running processes and states that
    children forked by an `ExecStartPre=` process are killed before the
    next service process is run.
3.  `org.freedesktop.systemd1(5)` documents `GetUnitByPIDFD()`: it
    resolves a Linux PIDFD to the unit object and returns the unit ID
    and invocation ID. The manual explicitly contrasts PIDFD lookup with
    numeric PID lookup because PIDs can be recycled. The method is
    listed as added in systemd version 253.

Official references: -
https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html -
https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html -
https://www.freedesktop.org/software/systemd/man/latest/org.freedesktop.systemd1.html -
https://www.freedesktop.org/software/systemd/man/253/org.freedesktop.systemd1.html

These are general systemd documentation facts. They do not prove the
installed Lab systemd version, its effective unit configuration, the
required privileges, or the behavior of a proposed V3 helper. Lab
runtime verification remains outside the current authorization.

### Historical subsection --- Correct distinction: unit activation is not worker ExecStart

The phrase `append → activation/start` is ambiguous and must not be used
as if it were a single event.

For a service using a pre-start gate, systemd must first begin
activating the unit. That transition is when systemd assigns the
invocation identity. The pre-start process then runs before the worker's
`ExecStart=`.

Therefore the only candidate order consistent with obtaining the actual
systemd InvocationID before the worker starts is:

1.  trusted coordinator creates a fresh launch-attempt context and
    durably reserves the UID lease;
2.  systemd begins activation of the distinct per-attempt worker unit;
3.  the trusted short-lived `ExecStartPre=` helper runs in that unit
    invocation;
4.  the helper obtains a real PIDFD for its own process, and the trusted
    resolver uses `GetUnitByPIDFD()` to obtain the actual unit ID and
    InvocationID; cgroup and expected-unit checks are applied;
5.  independent E2 completes its read-only pre-worker observation and
    persists its terminal evidence;
6.  the trusted writer validates the UID lease, E2 evidence, actual
    unit/InvocationID and Ledger preconditions, then appends the
    existing Ledger launch record;
7.  only after all required pre-start commands exit successfully does
    systemd invoke worker `ExecStart=`;
8.  the worker connects directly to the broker; the broker continues to
    resolve each message's actual sender PIDFD and verify
    `(unit, InvocationID)` plus the independent UID-lease relation.

This is a candidate sequence for owner review, not an approved
implementation order. In this sequence, "activation" means systemd
entering the activating state; "worker start" means the worker's
`ExecStart=`. The Ledger append occurs after systemd activation/identity
attestation but before worker `ExecStart=`.

The helper must not treat the `$INVOCATION_ID` environment string as
authorization. It may be a consistency value only; the authority path
remains PIDFD → systemd `GetUnitByPIDFD()` → cgroup cross-check → PIDFD
revalidation.

### Historical subsection --- Consequence for the accepted coordinator responsibility

`HD-E2-D04-ABORT-02` remains accepted as a responsibility-boundary
decision: one trusted V3 launch coordinator owns the complete launch
sequence and reconciliation of failed/uncertain outcomes.

The earlier shorthand "append → activation/start" is not a sufficiently
precise event order. This draft requests owner clarification that the
coordinator owns: - unit activation; - pre-start actual identity
attestation; - E2 gate; - durable Ledger append; - release of the gate
to worker `ExecStart=`; - failure and uncertain-append reconciliation.

It does not mean that Ledger append occurs before systemd activation.
The exact sequence remains OPEN pending the owner decision in Human
Decision Sheet Draft 0.27.

### Historical subsection --- Per-attempt unit-name durability remains a separate blocker

The owner accepted one globally non-reused worker-unit identity per
Ledger launch/resume attempt. The new report shows that Ledger enforces
uniqueness only when the launch/resume record is appended.

If systemd activation must precede that append, a crash can occur after
systemd has consumed a unit name but before the Ledger records it. The
Ledger alone therefore cannot prove non-reuse for an activation that
never reached a durable Ledger append.

The existing contract already proposes a durable `launch_attempt_ref`
before UID reservation and a UID-pool record linking that reference to
the UID lease. A candidate minimal rule is: - the trusted coordinator
creates the attempt reference; - the existing UID-pool reservation
durably persists it before systemd activation; - the per-attempt unit
name is deterministically derived from that reference using characters
accepted by `_UNIT`; - the UID-pool authority guarantees that the
persisted attempt reference is never reused; - the Access Ledger later
records the same attempt as `launch_id` only after source review
confirms compatible semantics.

This is not yet established as an existing UID-pool capability. No
UID-pool producer or journal was found in the inspected V3 source. Do
not create a second naming registry or journal. If the existing UID-pool
record cannot provide a durable non-reuse anchor, stop and return the
gap for owner review.

### Historical subsection --- Candidate comparison --- current disposition

-   **Static unique-name unit:** name syntax can fit `_UNIT`; no V3
    unit-file generation, daemon-reload, cleanup or durable attempt-name
    binding design exists. NOT PROVEN.
-   **Template-instance unit:** conventional instance names contain `@`,
    which current `_UNIT` rejects. INCOMPATIBLE WITHOUT A SEPARATE
    LEDGER CONTRACT CHANGE; no such change is proposed.
-   **Transient unit:** systemd exposes `StartTransientUnit()` with an
    explicit unit name, but systemd's transient-unit lifetime does not
    itself establish permanent historical non-reuse across stop/reboot.
    A durable attempt key would still be required. No V3 caller/design
    exists. NOT PROVEN.
-   **No mechanism selected.** The current verdict remains
    `NO CANDIDATE PROVEN — DESIGN CONTRACT INCOMPLETE`.

### Historical subsection --- Remaining gates

1.  Owner acceptance of the precise activation → pre-start attestation →
    E2 → Ledger append → worker ExecStart order.
2.  A durable pre-activation attempt identity/non-reuse anchor, without
    a second registry.
3.  Exact mapping from the durable attempt reference to the systemd unit
    name and Ledger `launch_id`.
4.  Lab systemd version and availability of `GetUnitByPIDFD()`; not
    verified without authorized runtime inspection.
5.  Effective `ExecStartPre=` credentials, capabilities, filesystem view
    and Ledger write authorization.
6.  Exact coordinator behavior for pre-start failure, post-append worker
    failure, `ExecStopPost=`, process crash, host crash and uncertain
    append.
7.  Actual E2 persistence, scope/visibility and independent observer
    contract.
8.  Broker PIDFD/systemd/cgroup chain and per-invocation FD isolation.

Pre-start Ledger append remains NOT APPROVED. No implementation or
runtime authority is created by this draft.

## Historical addendum --- owner decision HD-E2-D04-ORDER-04 ACCEPTED

On 2026-12-13 the owner accepted Option A for event ordering only:

`systemd unit activation → short-lived ExecStartPre identity attestation (PIDFD → GetUnitByPIDFD unit/InvocationID resolution + cgroup cross-check) → independent E2 read-only gate → durable Access Ledger append → worker ExecStart=`.

This resolves the event-order decision. It does not resolve or approve
the exact unit-creation mechanism, durable pre-activation attempt
identity, UID-pool producer, writer credentials/permissions, Lab systemd
version/API, E2 persistence/lineage, abort/crash recovery,
degraded-append reconciliation, broker implementation/FD isolation,
implementation, tests, G0, G0-VAL-E2, D6.6b or production.

### Historical Draft 0.8 note --- mandatory pre-activation non-reuse condition

Before systemd activation consumes a per-attempt unit name, the
coordinator needs a reliable correlation/reservation basis for the
pending activation so that an unresolved or still-loaded unit name is
not reused while the activation may remain live. This pending-attempt
reconciliation requirement is distinct from permanent project-level
identity history.

Under the owner-accepted Option B (§19.1), permanent non-reuse applies
to durable Access Ledger `launch`/`resume` attempts. A helper-only
pre-append activation that is proven failed and whose systemd unit has
been released/unloaded is an aborted preparation; it does not require
permanent project-level identity history. Reuse is outside the accepted
policy until that systemd release/unload condition is established.

The existing proposed `launch_attempt_ref` or UID-pool lease record may
provide the pending correlation/reservation basis only if read-only
source review proves the actual V3 producer, persistence ordering,
uniqueness and lifecycle semantics. No such producer/capability has been
established in the inspected source. The mechanism and durable lifetime
needed to reconcile a coordinator crash while an activation may still be
live remain OPEN. Do not assume that coordinator process death proves
systemd unit release; do not assume that a missing Ledger record proves
that the unit name is reusable. Do not introduce a parallel
registry/journal.

### Historical Draft 0.8 note --- verdict and gates

Event ordering: ACCEPTED. Exact systemd mechanism: OPEN. Durable
pre-activation attempt identity/name non-reuse: OPEN. Lab systemd
version and `GetUnitByPIDFD()` availability: OPEN. Effective pre-start
credentials and Ledger authorization: OPEN.
Failure/crash/uncertain-append recovery: OPEN. E2 persistence/lineage
and broker FD isolation: OPEN. Pre-start Ledger append remains NOT
APPROVED; no implementation or runtime authority is created.

## Historical addendum --- bounded source result: pre-append activation identity gap

Claude's owner-provided read-only report dated 2026-12-13T13:06Z
inspected `/home/lab/pishadow_v3`, branch `main`, HEAD
`d0f4d1581f08df5c54cec14849de086327051f23`. Within its declared search
scope, it found no producer for `launch_attempt_ref`, UID-pool lease
records, planned unit names or durable pre-activation reservation. It
reports that the Ledger's `unit`, `launch_id` and `invocation_id`
uniqueness is enforced only at append. The report did not inspect
`/tmp/Project`, Phase 1A registry contents or Lab systemd
runtime/version. These are bounded source findings, not claims of global
absence.

For an activation that fails before Ledger append, there is no Ledger
record. The report states `find_launch` returns `None` for an unknown
unit/InvocationID, so this path is fail-closed for broker authorization.
However, the Ledger cannot remember or permanently reserve the name of
an activation that was never appended.

### Historical identity-policy scope decision note

**Historical state note:** The OPEN wording in the decision question
below predates owner acceptance of Option B. It is superseded by the
accepted decision in §19.1. The owner-reported Lab systemd/API
availability update is recorded in §§19.2--19.3.

The existing accepted policy is explicitly framed as one distinct,
globally non-reused worker unit identity per Ledger launch/resume
attempt. The new owner question `HD-E2-D04-UNIT-SCOPE-05` distinguishes:

-   **A:** extend permanent non-reuse to every activation attempt, even
    if it fails before append. No existing producer/reservation
    authority was found in the bounded report. This would require a
    separately approved authority/design; no new journal/registry/schema
    is implied or authorized here.
-   **B (recommended):** keep permanent non-reuse scoped to durable
    Ledger launch/resume attempts. A pre-append activation that fails
    before append is not an authorized worker launch; worker
    `ExecStart=` must not run and broker authorization must remain
    absent. Such a failed helper activation is not retained in a
    permanent project-level identity history. Reuse after systemd
    releases the failed unit is outside the current Ledger-scoped
    policy.
-   **C:** defer; no mechanism selection or implementation.

This scope question is OPEN pending explicit owner acceptance. It does
not alter the already accepted event order (activation → attestation →
E2 → append → worker `ExecStart=`). The actual systemd version/API on
Lab remains unverified and requires separately authorized read-only
runtime inspection.

No implementation, test, DB/runtime, host inspection, permission change,
production action, commit or push is authorized by this revision.

## 19. Normative owner-decision supplement and owner-reported Lab systemd capability --- 2026-12-13

### 19.1 HD-E2-D04-UNIT-SCOPE-05 ACCEPTED --- OPTION B

The owner accepted the Ledger-scoped interpretation of permanent
unit-name non-reuse. Non-reuse applies to durable Access Ledger
`launch`/`resume` attempts. A pre-append activation that fails before
durable append is an aborted preparation, not an authorized worker
launch. It must not proceed to worker `ExecStart=` and must not receive
broker authorization. The project does not require permanent
project-level identity history for helper-only pre-append activations.
Reuse is outside this policy until systemd has released/unloaded the
failed unit. The uniqueness guarantees for recorded Ledger attempts
remain unchanged.

This decision does not approve cleanup automation, a unit creation
mechanism, implementation, or any production behavior.

### 19.2 Lab systemd version and API availability --- owner-reported result

The owner reports executing the authorized read-only checks as `lab` at
2026-12-13T13:29Z:

-   `systemctl --version`: `systemd 259 (259.5-0ubuntu3.4)`
-   D-Bus Manager `Version`: `259.5-0ubuntu3.4`
-   `GetUnitByPIDFD`: present, input `h`, output `osay`
-   `GetUnitByInvocationID`: present, input `ay`, output `o`

The reported client and manager versions agree. This resolves the
version/API-presence question for the host, based on owner-provided
command output. ChatGPT did not independently execute or verify the
commands. Neither method was invoked. D-Bus introspection does not prove
that the intended pre-start principal is authorized to call the method
or that the full PIDFD-to-unit attestation path works.

### 19.3 Updated evidence status

-   Lab systemd version: OWNER-REPORTED VERIFIED, `259.5-0ubuntu3.4`.
-   `GetUnitByPIDFD` and `GetUnitByInvocationID` availability: OWNER-
    REPORTED VERIFIED by D-Bus introspection.
-   Actual method invocation, caller authorization/policy and PIDFD
    behavior: OPEN.
-   Effective `ExecStartPre=` credentials, capabilities, filesystem view
    and Ledger write authorization: OPEN.
-   Exact unit mechanism; abort/crash/uncertain-append recovery; E2
    persistence/lineage; degraded-append reconciliation; broker
    implementation and FD isolation: OPEN.

Event order remains ACCEPTED: systemd activation → pre-start identity
attestation → independent E2 read-only gate → durable Ledger append →
worker `ExecStart=`. Pre-start Ledger append remains NOT APPROVED as an
implementation permission. No API invocation, policy inspection,
permission change, implementation, tests, DB operation, production
action, commit or push is authorized by this document update.

## Historical addendum --- Draft 1.2 read-only authorization evidence review

The owner has agreed to a bounded read-only review of the authorization
contract. The review shall inspect, without changing, the actual systemd
D-Bus policy relevant to `GetUnitByPIDFD`, actual existing unit/service
credentials and capabilities (if a relevant deployed unit exists), and
the existing Ledger writer path/callers plus file and parent-directory
access controls.

The review must distinguish policy/introspection from effective
permission. It must not invoke `GetUnitByPIDFD` or
`GetUnitByInvocationID`, start or activate units, alter
permissions/policy, create a helper, edit files, run tests, or mutate
DB/runtime state. If no actual helper or coordinator is present, its
effective credentials and capabilities are NOT ESTABLISHED.

Deliver a source-backed principal × operation matrix covering
PIDFD-based unit/InvocationID resolution, E2 evidence read, Ledger
append, worker and `v3-research` write denial, and the direct
worker-to-broker boundary. Trace actual callers and outputs;
`flock`/thread locking is not OS authorization. No principal, permission
set, unit type, or implementation is selected.

The owner-reported Lab systemd version/API result is `259.5-0ubuntu3.4`;
`GetUnitByPIDFD` is present by introspection with input `h` and output
`osay`. This does not prove effective permission or successful
invocation. The owner also confirms uploading R9.7 to Lab; this is not
independent verification of the Lab copies.

All gates remain unchanged: E2-D04/G0-VAL-E2/G0 OPEN; D6.6b NOT
APPROVED; pre-start Ledger append NOT APPROVED.

## Historical addendum --- Draft 1.3 read-only authorization review findings

**Evidence:** owner-provided Claude report
`Pasted markdown(20261213-140304).md`; `/home/lab/pishadow_v3`, branch
`main`, HEAD `d0f4d1581f08df5c54cec14849de086327051f23`; checked
`2026-12-13T13:48Z`; SHA-256
`f7cbfe52e1df0c6859724411ce9682534bea0e88b2b457b22cfc1c53f1f6b957`.
**Verdict:** `PARTIALLY PROVEN`.

### Historical detail --- D-Bus

The inspected systemd bus policy contains explicit default-context
allows for `GetUnitByInvocationID` and `GetUnitByPIDFD`. This does not
prove complete effective authorization: `/etc/polkit-1/rules.d` could
not be read as `lab`, other bus configuration and systemd 259.5 internal
checks were not fully inspected, and neither method was invoked. Method
access is not a trusted-principal boundary. PIDFD provenance must be
established separately and remains OPEN.

### Historical detail --- Pre-start helper

No deployed V3 coordinator, pre-start helper or worker unit was found.
The existing `pishadow-v3-exchangeinfo.service` is a `User=lab` oneshot
collector, not the proposed helper. Effective credentials, capabilities,
filesystem view and restrictions for a future helper are
`NOT PRESENT / NOT ESTABLISHED`.

### Historical detail --- Ledger writer boundary

No production `Ledger.append` caller or configured production Ledger
path/file was found. `Ledger(path)` receives its path from the caller.
No E2 implementation/evidence path was found. Inspected directories
include `/home/lab` (`lab:lab`, `750`) and the V3 repository,
`registry`, and `data_contract` (`lab:lab`, `775`). ACL state is not
fully proven (`getfacl` unavailable); group membership for `lab` was not
inventoried. The report identifies `lab` as a member of `sudo` and
`lxd`. `flock` and thread locks are cooperative serialization, not OS
authorization. No evidence proves worker or `v3-research` write denial.

### Historical detail --- Contract status

The reusable Ledger library is a capability, not a deployed writer. No
principal, Ledger path, ownership, mode, ACL, capability set,
coordinator unit or new registry is selected.

OPEN: PIDFD provenance; effective D-Bus authorization beyond inspected
policy; helper credentials/capabilities; actual Ledger path and OS
writer boundary; E2 evidence read authority; worker and `v3-research`
write denial; crash/abort/uncertain-append reconciliation.

E2-D04/G0-VAL-E2/G0 remain OPEN; D6.6b NOT APPROVED; pre-start Ledger
append NOT APPROVED. No API invocation, unit activation, permission/
policy change, implementation, tests, DB/runtime mutation, production
action, commit or push is authorized.

**Historical companion pointer for this addendum:** Decision & Criteria
Register Draft 0.48; Human Decision Sheet Draft 0.33 (file suffix 34);
Master Continuity R10.0. Historical pointers in earlier sections remain
historical.

## Historical addendum --- owner-accepted OS authorization requirement (2026-12-13)

**ACCEPTED REQUIREMENT:** Access Ledger write, replace, and rename
operations must be authorized at the operating-system boundary for the
trusted V3 coordinator only. Workers, `v3-research`, and other untrusted
processes must be denied direct write/replace/rename access. Privileged
system administration remains a separate trusted boundary.

This contract records the required property, not its implementation. It
does not select the coordinator service identity, unit, Ledger path,
filesystem owner/group, mode, ACL, capabilities, D-Bus policy, helper,
or other mechanism. Those must be established from evidence in a later
bounded design review. Application-level checks, `flock`, and thread
locks alone do not meet the accepted OS-level requirement.

**Proof obligations remain OPEN:** actual Ledger path and effective
access controls; coordinator-only write/replace/rename; worker and
`v3-research` denial; PIDFD provenance; effective D-Bus authorization;
helper credentials and capabilities; E2 read authority;
crash/abort/uncertain-append reconciliation.

**No implementation permission:** no code, unit, permission, policy, DB,
runtime, API, test, production, commit, or push action is authorized by
this acceptance. E2-D04/G0-VAL-E2/G0 remain OPEN; D6.6b NOT APPROVED;
pre-start Ledger append NOT APPROVED.

**Upload:** owner confirmed the previous R9.9 documents were uploaded to
Lab. This Draft 1.4 is a new local artifact; its upload is not
confirmed.

**Historical companion pointers recorded at Draft 1.5 snapshot (superseded):** Decision & Criteria Register Draft 0.49;
Human Decision Sheet Draft 0.33 (file suffix 34); Master Continuity
R10.0.

## Historical addendum --- Draft 1.5 minimum OS-enforced sole-writer design contract (2026-12-13)

**Authority:** The owner explicitly ACCEPTED the OS-level authorization
requirement. This section translates that accepted security property
into minimum design and proof obligations. It is a documentary contract,
NOT an implementation selection or execution authorization.

### Historical detail --- Normative security property

For the Access Ledger's eventual canonical path and every filesystem
operation that can mutate its contents or replace its identity, the
operating system must enforce the following principal boundary:

-   **ALLOW:** only the explicitly designated trusted V3
    coordinator/writer principal may perform the authorized Ledger
    append and any narrowly required atomic commit operation.
-   **DENY:** experiment workers, `v3-research`, and every other
    untrusted process must be unable to write, truncate, append, create
    a replacement, rename over, unlink-and-recreate, or otherwise
    mutate/replace the Ledger.
-   **SEPARATE TRUST BOUNDARY:** privileged system administration is an
    explicitly separate trusted boundary. This exception must not be
    used to claim that ordinary worker processes are authorized.

The requirement attaches to effective kernel-enforced access, not to an
application role name, code convention, `flock`, thread lock, or a
statement that callers are expected not to write.

### Historical detail --- Required identity separation

The eventual coordinator identity must be distinguishable by the OS from
all worker and `v3-research` identities for the relevant access
decision. A shared Unix identity or shared writable capability that
allows a worker to perform the same Ledger mutations would fail the
contract unless a separately evidenced OS-enforced isolation boundary
prevents that worker from exercising the capability.

The earlier report states that account `lab` is a member of `sudo` and
`lxd`. Therefore, `lab` must not be casually treated as an ordinary
unprivileged security principal for this boundary. This finding does not
select or prohibit a future coordinator identity; it requires the design
to account for privileged membership and demonstrate effective denial
under the actual threat model. The administrator exception must be
stated explicitly in the evidence.

No UID, GID, service account, unit, group, ACL, mode, capability, mount
namespace, sandbox directive, or path is selected by this contract.

### Historical detail --- Operation-level authorization matrix

The design must prove the effective result for each operation below,
against the actual canonical Ledger path and its parent-directory chain.
A generic `write denied` check is insufficient.

  --------------------------------------------------------------------------------------------
  Operation                Trusted coordinator       Worker       `v3-research`   Other
                                                                                  untrusted
                                                                                  process
  ------------------------ ------------------------- ------------ --------------- ------------
  Open existing Ledger     As required by design     Only if      Only if         Only if
  read-only                                          separately   separately      separately
                                                     authorized   authorized      authorized

  Open existing Ledger     ALLOW, narrowly scoped    DENY         DENY            DENY
  for append/write                                                                

  Truncate or overwrite    DENY unless a             DENY         DENY            DENY
  existing Ledger          separately approved                                    
                           store protocol requires                                
                           it                                                     

  Create a new Ledger      Only if required by       DENY         DENY            DENY
  file at canonical path   approved                                               
                           initialization/commit                                  
                           protocol                                               

  Replace canonical        Only if required by       DENY         DENY            DENY
  Ledger via               approved append                                        
  rename/atomic rename     protocol                                               

  Unlink canonical         DENY except explicitly    DENY         DENY            DENY
  Ledger or replace its    approved maintenance                                   
  parent entry             boundary                                               

  Create/rename/unlink     Only the minimum          DENY         DENY            DENY
  entries in parent        required by the                                        
  directories              approved store protocol                                

  Change owner, mode,      Not part of ordinary      DENY         DENY            DENY
  ACL, mount or service    writer authority                                       
  security policy                                                                 
  --------------------------------------------------------------------------------------------

Read access is not globally decided here. It remains need-to-know and
must be separately specified for each consumer. The table's mandatory
deny property concerns direct mutation and replacement by untrusted
principals.

### Historical detail --- Filesystem and execution boundary coverage

The future design/evidence package must enumerate and prove, without
assuming a path in advance:

1.  the canonical Ledger file and every parent directory from the
    relevant mount/root boundary to that file;
2.  owner, group, mode, ACLs, mount flags, mount namespace exposure and
    relevant bind mounts for each path component;
3.  all effective identities and supplementary groups of coordinator,
    workers, `v3-research`, and other relevant local principals;
4.  capabilities, privilege escalation paths, `NoNewPrivileges`, systemd
    sandboxing and writable path exceptions applicable to each process;
5.  whether any worker can reach the Ledger through an inherited/open
    FD, shared directory, alternate path, symlink, hard link, bind
    mount, helper, or another process that will write on its behalf;
6.  protection of the writer executable, its configuration, unit
    definition and any authorization helper against modification by
    workers;
7.  the exact system-call/file-operation path used by the existing
    Ledger store, including temporary-file creation, fsync, rename,
    directory fsync, marker handling and cleanup, before deciding which
    narrow operations the coordinator needs;
8.  the separate privileged-administrator exception and the limits of
    the guarantee when an administrator or root-equivalent principal is
    in the threat model.

The report that `getfacl` was unavailable and that group membership was
not inventoried remains a known evidence limitation. An `ls -l` mode
string alone is not a complete ACL or effective-access proof.

### Historical detail --- Required positive and negative proof

Before the requirement can be marked PROVEN, a later explicitly
authorized verification must demonstrate all of the following against
the actual configured boundary:

-   coordinator can complete only the intended append/commit operation;
-   worker is denied append/write, truncate, create, rename-over,
    unlink, and parent-directory replacement operations;
-   `v3-research` is denied the same mutation operations;
-   a representative other untrusted local principal is denied the same
    operations;
-   denial still holds through alternate paths and inherited descriptors
    relevant to the actual process topology;
-   the writer's executable/configuration cannot be altered by those
    denied principals;
-   the positive writer path preserves the existing Ledger durability
    and failure semantics; the security mechanism does not bypass the
    existing append/store protocol;
-   effective access is measured from the real process credentials and
    namespace, not inferred only from static configuration.

A successful negative test on one file operation does not prove the
remaining operations. A permission listing, unit file, ACL dump, or
source-code guard is supporting evidence, not a substitute for the
operation-level result.

### Historical detail --- Failure-closed conditions

The writer must refuse to append and the worker must not reach
`ExecStart=` if any of the following is true: canonical Ledger path is
ambiguous; coordinator identity is not uniquely established; worker and
coordinator share an effective mutation capability; parent-directory
replacement is possible to an untrusted principal; alternate path/FD
exposure is unresolved; effective ACL/group/mount state is unknown; or
the actual store operation sequence requires permissions not included in
the approved narrow writer boundary.

Do not broaden permissions merely to make the helper work. Return to the
design review if the existing append protocol cannot operate inside the
accepted boundary. Do not introduce a second Ledger, journal, registry,
proxy, or generalized permission-management layer without proving that
the existing capability cannot satisfy the contract.

### Historical detail --- Design decisions deliberately left OPEN

The following are evidence/design inputs, not choices made by Draft 1.5:

-   canonical Ledger path and whether a configured production path
    exists;
-   coordinator service identity and its relationship to `lab`;
-   worker and `v3-research` effective identities;
-   owner/group/mode/ACL and parent-directory ownership;
-   static, transient, or other systemd unit mechanism;
-   helper placement and credential/capability model;
-   whether the existing atomic store needs create/rename rights and how
    to scope them without granting general parent-directory mutation;
-   read permissions for E2, broker and diagnostic consumers;
-   administrator/root threat-model treatment;
-   exact verification commands/tests and their authorization window.

No item above may be silently filled from V2, historical proposals, or
conventional Linux deployment patterns.

### Historical detail --- Next bounded design-evidence task

Prepare a source-only feasibility review of the existing V3 Ledger store
and current repository/service definitions. The review must identify the
exact write/replace/rename operations and the minimum filesystem access
those operations require; enumerate existing production callers and
configuration paths in the inspected scope; determine whether the
accepted coordinator/worker separation can be expressed without adding a
parallel Ledger or changing the Ledger schema; and list unresolved host
evidence. It must not select identities or permissions and must not
execute host, DB, systemd, `/proc`, or filesystem mutation operations.

**Current verdict:** requirement ACCEPTED; minimum security contract
DEFINED AS A PROPOSAL; feasibility and effective OS authorization NOT
PROVEN. E2-D04/G0-VAL-E2/G0 remain OPEN; D6.6b remains NOT APPROVED;
pre-start Ledger append remains NOT APPROVED for implementation.

## Historical addendum --- source-feasibility adjudication and owner recovery-role acceptance

### Historical detail --- Owner decision (accepted)

`recover_uncertain()` is exclusively owned by the same trusted Ledger
writer identity that performs normal append/commit. It is not assigned
to a second permanent writer identity or an independent operator
process. This decision defines responsibility only; it does not
authorize implementation, execution, permissions changes, or production
operation.

### Historical detail --- Source findings (bounded)

Claude's source-only review checked repository HEAD
`d0f4d1581f08df5c54cec14849de086327051f23` at 2026-12-13T14:28Z and
returned `PARTIALLY ESTABLISHED`. In the inspected source: the append
path creates and fsyncs an intent marker in the parent directory,
writes/fsyncs the Ledger, then unlinks the marker and fsyncs the
directory; an error path can rename the marker; quarantine can create a
sidecar and truncate the Ledger; `recover_uncertain()` can truncate the
Ledger and rename a marker. No production caller, configured production
Ledger path, or coordinator was found in the inspected scope.

### Historical detail --- Required authority and security limitation

The current protocol requires the trusted writer to mutate the Ledger
parent directory. File-only append permission is insufficient.
Parent-directory write authority is broader and can permit rename/unlink
of directory entries, including the Ledger file, unless a separately
evidenced OS mechanism constrains those operations. Sidecar marker
creation is also within this authority and can affect Ledger
availability. This broader capability is an explicit security
constraint, not an accepted claim of append-only isolation.

The same trusted writer owns append/commit, its rollback/quarantine
behavior, and `recover_uncertain()`. This responsibility assignment does
not itself authorize truncate/overwrite, quarantine, marker rename or any
other recovery mutation; those operations require the separately reviewed
and approved store/recovery protocol described in §7. Read-only consumers must use
`load_state()`; `Ledger()` opens the file with `O_RDWR` and is not a
read-only API. Blocking exclusive `flock` may be delayed by shared
reader locks; this is a source-level liveness risk only, not a measured
runtime failure. No lock change is approved.

### Historical detail --- Remaining proof obligations

-   Establish the real production Ledger path from an actual production
    caller/configuration.
-   Establish the real coordinator/worker topology and effective process
    credentials.
-   For that exact path, prove effective allow/deny for file and
    parent-directory operations, including create, write, truncate,
    rename and unlink; inspect ACL and mount constraints where relevant.
-   Prove read-only consumers use `load_state()` and cannot mutate the
    Ledger directory.
-   Treat administrator/root as the separately defined trusted boundary.

No service UID/GID, account, path, owner/group/mode/ACL, capabilities,
systemd mechanism or sandbox is selected here. The bounded source report
is not host authorization proof. Do not start a generic host audit until
a production path and topology exist.

### Historical detail --- Status

Source feasibility: `PARTIALLY ESTABLISHED`. Owner recovery-role
decision: `ACCEPTED`. Effective OS authorization: `OPEN`. E2-D04,
G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start
Ledger append remains NOT APPROVED for implementation.

## Historical addendum --- Draft 1.7 bounded production path/topology result (2026-12-13)

### Historical detail --- Evidence result

Claude's read-only Lab review checked 2026-12-13T14:39Z at repository
HEAD `d0f4d1581f08df5c54cec14849de086327051f23` and returned
`NO PRODUCTION PATH/TOPOLOGY FOUND IN INSPECTED SCOPE`.

No configured production Access Ledger path/key, production caller, V3
coordinator or V3 worker unit was found in the report's bounded
repository/systemd scope. The only filtered V3 units were
`pishadow-v3-exchangeinfo.service` and its timer; the service is an
Exchange Info collector, not an E2 Ledger component. Phase 1A
`PISHADOW_REGISTRY_DIR` and collector `EXCHANGE_INFO_DIR` are not Ledger
paths. Test/measurement paths are not production paths.

No deployed entrypoint/unit calling `recover_uncertain()` was found. The
owner-accepted responsibility remains assigned to the same trusted
writer identity as append/commit, once that production writer exists.

### Historical detail --- Consequence for OS authorization proof

A path-specific effective permission review cannot proceed without an
evidenced production path and topology. Candidate-path metadata was
therefore not applicable. The report did not inspect runtime-opened
paths, `/proc`, effective process credentials, file/directory metadata,
ACLs, mount options or effective authorization. Its negative result is
bounded to the stated repository/systemd filters and does not establish
host-wide absence.

### Historical detail --- Required upstream design input

Before a path-specific Lab authorization review, the production V3
integration/deployment design must identify: - canonical Access Ledger
path and its configuration source; - coordinator role/unit and its
relationship to the existing V3 launch orchestration; - worker role/unit
topology and the effective identity separation to be proved; - the
source/caller that constructs `Ledger(path, ...)` and invokes
append/recovery.

This contract does not choose any concrete path, unit name, account,
UID/GID, owner/group/mode/ACL, capabilities, mount configuration or
sandbox mechanism. Do not infer them from Phase 1A registry, tests,
measurement tooling, V2 services or the Exchange Info collector.

### Historical detail --- Owner decisions and status

The OS-enforced sole-writer requirement remains ACCEPTED. The owner has
also accepted that `recover_uncertain()` belongs to the same trusted
writer identity as append/commit. These decisions define security
requirements and responsibility only; they do not authorize
implementation or permission changes.

Production path/topology: `NOT FOUND IN INSPECTED SCOPE`. Effective OS
authorization: `OPEN`. E2-D04, G0-VAL-E2 and G0: `OPEN`. D6.6b:
`NOT APPROVED`. Pre-start Ledger append: `NOT APPROVED` for
implementation.

## Historical addendum --- Draft 1.8 Production V3 Integration Design Proposal linkage and recovery-text reconciliation gate

**New companion proposal:**
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_01.md`.

The companion proposal defines a deployment-neutral logical flow and
responsibility map. It does not select a concrete production path,
coordinator process/unit, worker unit mechanism, account, UID/GID,
filesystem permissions, ACL, capabilities, sandbox, E2 evidence store or
schema. It does not authorize implementation.

### Historical Draft 1.8 note --- owner-accepted recovery responsibility

The owner has accepted that `recover_uncertain()` belongs to the same
trusted Ledger writer identity as append/commit. There is no separate
permanent recovery writer or independent operator-process owner in the
accepted model. This is a responsibility/identity decision only.

### Historical Draft 1.8 note --- reconciliation recorded in Draft 1.9

Draft 1.9 updates the normative body in §§4.1 and 7 to match the
accepted same-writer responsibility. It removes the stale statement that
the writer does not recover uncertain writes and removes the description
of `recover_uncertain()` as an operator-owned action. The failure table
now assigns responsibility to the same trusted writer
identity/coordinator while keeping the invocation procedure and trigger
OPEN.

The revision does **not** authorize automatic recovery. The event
trigger, required evidence, invocation procedure, idempotency,
coordinator crash recovery, host restart behavior and resume protocol
remain OPEN and require a separately reviewed/approved procedure. Until
then, uncertain/degraded append outcomes remain fail-closed and must not
trigger blind retry or recovery mutation.

### Historical Draft 1.8 note --- status

Logical integration proposal: DOCUMENTED --- NOT APPROVED. OS
sole-writer requirement: OWNER-ACCEPTED. Same-writer recovery
responsibility: OWNER-ACCEPTED. Effective OS authorization: OPEN / NOT
PROVEN. E2-D04, G0-VAL-E2 and G0: OPEN. D6.6b: NOT APPROVED. Pre-start
Ledger append implementation: NOT AUTHORIZED.

------------------------------------------------------------------------

## 20. Historical revision record --- Draft 2.0 documentary consistency repair and recovery evidence boundary

**Revision basis:** independent documentary review report dated
2026-12-13; source/decision lineage preserved in the preceding historical
addenda; and owner-accepted decisions recorded in this contract,
including same-writer `recover_uncertain()` responsibility and
HD-E2-D04-UNIT-SCOPE-05 Option B.

### 20.1 Recovery responsibility and invocation are separated

-   §§4.1 and 7 now consistently assign `recover_uncertain()`
    responsibility to the same trusted Ledger writer identity as
    append/commit.
-   The coordinator remains the launch orchestration and failure-
    reconciliation responsibility owner.
-   No separate permanent recovery writer or independent
    operator-process owner is introduced.
-   The accepted responsibility does not define or authorize an
    automatic invocation. Trigger, evidence, invocation procedure,
    idempotency, crash/restart handling and resume remain OPEN.
-   Until a separately reviewed and approved procedure exists, uncertain
    or degraded append outcomes remain fail-closed. No blind retry,
    inferred rollback, recovery mutation or UID release is permitted.

### 20.2 Pre-activation pending reservation versus permanent non-reuse

The earlier historical Draft 0.8 pre-activation note could be read as
requiring permanent project-level identity history for every pre-append
activation, which would exceed the owner-accepted Option B recorded in
§19.1. Draft 1.9 narrowed the contract; Draft 2.0 preserves that scope:

-   A pending activation must not be reused while its systemd unit may
    still be active/loaded or its release status is unknown.
-   This pending correlation/reconciliation requirement is not permanent
    project-level non-reuse history.
-   Once a helper-only pre-append activation is proven failed and
    systemd has released/unloaded the unit, Option B does not require
    permanent history for that preparation.
-   The existing UID-pool authority or `launch_attempt_ref` may satisfy
    pending correlation only if its actual producer, persistence and
    lifecycle semantics are proven. No such producer/capability is
    established by current inspected source.
-   Crash reconciliation, the evidence proving systemd release/unload,
    and the durable lifetime/mechanism for an unresolved pending attempt
    remain OPEN. No new journal, registry, table or schema is selected.

### 20.3 Status and non-authorization

This revision is documentary reconciliation only. It does not change
owner decisions, select deployment values, approve a recovery trigger,
approve a unit-creation mechanism, prove OS authorization, or authorize
implementation/runtime activity.

HD-E2-09: ACCEPTED. HD-E2-D04-ORDER-04: ACCEPTED (event order only).
HD-E2-D04-UNIT-SCOPE-05: ACCEPTED (Option B). Same-writer recovery
responsibility: ACCEPTED. E2-D04, G0-VAL-E2 and G0: OPEN. D6.6b: NOT
APPROVED. Pre-start Ledger append: NOT AUTHORIZED.

### 20.4 Draft 2.0 document-repair record

Draft 2.0 applies documentary corrections from the independent review
report dated 2026-12-13: unique descriptive headings for historical
addenda; unambiguous references to the Draft 0.8 historical pre-activation
note and the accepted Option B record; explicit helper constraints (not a
second writer principal and not the leased target UID); removal of the
`ExecStartPre=!` mechanism presumption; correction of the trusted-writer
recovery wording; clarification that responsibility does not itself
authorize truncate/overwrite or recovery mutation; and an OPEN finding on
the unproven three-way recovery evidence classification.

No owner decision, system architecture, production mapping, path,
account, UID/GID, unit mechanism, permission, ACL, capability, schema or
store protocol is selected. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b
remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED.

------------------------------------------------------------------------

## 21. Historical revision record --- Draft 2.1 identifier and failure-contract repair (2026-12-13)

Draft 2.1 addresses the independent review of Draft 2.0:

-   Normative subsections in §§3--6 now have explicit identifiers (3.1--3.3,
    4.1--4.3, 5.1--5.2 and 6.1); the current normative `recover_uncertain()`
    responsibility, helper boundary and `RUNNING` meaning are no longer
    labelled historical.
-   §19 is explicitly designated as the current normative owner-decision
    supplement; §20 is the historical Draft 2.0 revision record; §21 is the historical Draft 2.1 revision record. §22 is the historical Draft 2.2 record; §23 is current. Historical addendum
    headings no longer expose orphaned numeric subsection identifiers.
-   The stale reference to §12 is replaced by a descriptive historical
    locator. Cross-references to §§4.1 and 7 now resolve.
-   The coordinator/helper crash after activation but before durable append
    is included in the normative §7 failure table and §9 OPEN dependencies.
    Reuse remains blocked until release/unload is proven; no worker start,
    Ledger authorization or UID release is inferred.
-   The three-way recovery classification capability remains OPEN in both
    §7 and §9; no store capability is presumed.
-   The document header now identifies the current evidence status and
    current local authority pointers.

No owner decision, architecture, production mapping, path, account,
UID/GID, unit mechanism, permission, ACL, capability, schema or store
protocol is selected. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains
NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED.

------------------------------------------------------------------------

## 22. Historical revision record --- Draft 2.2 / R10.9 independent-review reconciliation (2026-12-13)

Draft 2.2 records the independent documentary review of Contract 2.1,
Proposal 0.5, Master R10.8, Register 0.57, Human Decision Sheet 0.41
(filename suffix 42), and the supplied UID Producer/Broker Invocation
Binding Contract Draft 0.4.

The review confirmed that the normative Contract 2.1 identifier repair,
failure-table pre-append crash case, and recovery evidence limitation were
correct in substance. It did not identify a changed owner decision or
gate semantic. The review did identify cross-document continuity defects
in Master R10.8 and supporting-pointer accuracy. Those are addressed in
the successor Master/Proposal/Register/Sheet documents, not by changing
the accepted Contract semantics.

The supporting broker contract is cited only for its identity-source and
broker-authentication material in §§2 and 4. Its §3 candidate launch/helper
sequence is explicitly NOT ADOPTED and is not an authority for helper
credentials, `ExecStartPre=!`, or execution under the leased target UID.
The exact supplied file identity is recorded in Master R10.9.

No owner decision, architecture, production mapping, path, account,
UID/GID, unit mechanism, permission, ACL, capability, schema or store
protocol is selected. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains
NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED.
No implementation, runtime, permission or production authority is created.

------------------------------------------------------------------------

## 23. Historical revision record --- Draft 2.3 --- R10.9 documentary review reconciliation (2026-12-13)

This revision corrects the internal structure note: §§20--22 are historical
revision records and §23 is the current revision record. It also changes the
stale companion pointer in the historical Draft 0.2 addendum to a historical
pointer label. Current normative contract semantics are unchanged.

All accepted decisions remain ACCEPTED. E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED.
No implementation, runtime, permission or production authority is created.


**Lineage note (added in Draft 2.4):** this §23 records only the R10.9
reconciliation. The supplied Draft 2.3 candidate file was subsequently changed in
place under the same filename and semantic version (the independent review
inventories recorded 99,074 bytes at R10.10 and 99,085 bytes at R10.11). The
exact edit set between those states is not established by the sources available
to Draft 2.4 and is not claimed here; later changes are not part of the R10.9
revision record. Draft 2.4 supersedes that file; Draft 2.3 is preserved unchanged.

------------------------------------------------------------------------

## 24. Draft 2.4 --- R10.11 documentary review reconciliation (current revision record) (2026-12-13)

This revision is a documentary successor created after the independent R10.11 review.
It updates current companion pointers (Master R10.12, Register Draft 0.60,
Human Decision Sheet Draft 0.44 with filename suffix 45, Proposal Draft 0.8,
Broker support Contract Draft 0.6), relabels §23 as a historical record, and
records the Draft 2.3 lineage limitation stated in §23. Normative contract
semantics in §§1--11 and §19 are unchanged. Draft 2.3 is preserved unchanged
as historical evidence.

All accepted decisions remain ACCEPTED. E2-D04, G0-VAL-E2 and G0 remain OPEN;
D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT AUTHORIZED.
No implementation, runtime, permission or production authority is created.
