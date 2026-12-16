# PHASE 1C-0 / E2-D04

## Production V3 Integration Design Proposal

### Draft 0.8 --- DOCUMENTARY PROPOSAL / NOT APPROVED

**Status:** WORKING DESIGN PROPOSAL --- NOT APPROVED.\
**Authority:** Continues the owner's explicit agreement to proceed with
a document-only Production V3 Integration Design Proposal. This authority
is documentary only and does not imply upload, implementation or runtime
permission.\
**Current local documentary baseline for this revision:** Master Continuity
R10.12; Decision & Criteria Register Draft 0.60; Human Decision Sheet
Draft 0.44 (filename suffix 45); Access Ledger Launch-Writer Integration
Contract Draft 2.4; Broker support Contract Draft 0.6. These are local
candidates; upload status is not asserted and has not been independently verified by ChatGPT.\
**Purpose:** Define the minimum logical production integration among the
already identified V3 authorities/components, explain their data/control
flow and preserve the accepted security boundary.\
**Non-purpose:** This proposal does not create implementation
permission, close E2-D04/G0/G0-VAL-E2, approve D6.6b, select a
production path, service/unit name, account, UID/GID, filesystem
permission, ACL, capability, systemd mechanism, database/schema, or E2
persistence location.

------------------------------------------------------------------------

## 1. Executive conclusion

The current Lab evidence establishes that the inspected V3 repository
and filtered systemd configuration contain no production Access Ledger
path, production Ledger caller, V3 coordinator unit, or V3 worker unit.
The only filtered V3 service is the Exchange Info collector and its
timer; neither is an E2/Access Ledger launch component. The result is
bounded to the search scope and is not a host-wide absence claim.

The production integration must therefore be treated as **not yet
deployed and not yet concretely configured**. This proposal defines a
logical integration design candidate, not an assertion that the
components already exist.

The minimum candidate reuses the existing V3 authority boundaries and
existing Access Ledger library: - one V3 launch coordinator owns launch
orchestration and failure reconciliation; - one trusted Ledger-writer
capability within that coordinator trust boundary performs Access Ledger
mutations, including the accepted recovery responsibility; - the V3
UID-pool authority owns UID allocation and lifecycle; - independent E2
performs read-only observation and produces evidence; - systemd supplies
actual unit/invocation identity after activation; - the experiment
worker runs under its per-invocation lease-owned UID and is not a Ledger
writer; - the worker remains a direct broker client; the broker derives
peer identity from per-message PIDFD and checks both Access Ledger
authorization and UID-pool lease.

No second Ledger, parallel UID journal, broker proxy, or general-purpose
orchestration layer is proposed.

## 2. Evidence versus design assumptions

### 2.1 Bounded source evidence

1.  The inspected source has reusable Access Ledger transition/store
    code, but the reviewed scope found no production launch writer/caller.
2.  The source-level append/recovery protocol mutates both the Ledger
    file and its parent directory. Intent markers, quarantine sidecars,
    marker rename/unlink, `ftruncate`, and `fsync` mean file-only append
    rights are insufficient.

### 2.1A Owner-accepted decisions and established project contracts

3.  The owner accepted that `recover_uncertain()` responsibility belongs
    to the same trusted writer identity as append/commit. This does not
    authorize automatic invocation or recovery mutation.
4.  The owner accepted `RUNNING` as durable authorization/lease
    recorded, not proof that the worker has started. Lease time begins
    at durable Ledger append.
5.  The owner accepted one distinct globally non-reused worker systemd
    unit identity for each durable Ledger launch/resume attempt.
6.  The owner accepted the event order:
    `systemd unit activation → short-lived pre-start PIDFD/InvocationID attestation → independent E2 read-only gate → durable Access Ledger append → worker ExecStart=`.
7.  The owner accepted that pre-append failed activation is aborted
    preparation, not a recorded authorized worker launch; worker
    `ExecStart=` must not run and broker authorization must remain
    absent.
8.  The owner accepted an OS-enforced sole-writer requirement: only the
    trusted V3 coordinator/writer identity may mutate/replace/rename the
    Access Ledger; workers, `v3-research`, and other untrusted processes
    must be denied.
9.  HD-E2-09 is recorded in the Human Decision Sheet: the experiment
    worker uses the per-invocation V3 UID-pool lease; `v3-research` is not
    the worker identity and may only have a separately justified
    control/launcher role.
10. The broker identity chain is grounded in the available
    `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_06.md`,
    §§2 and 4 only (identity sources and broker peer authentication).
    Its §3 candidate launch/helper sequence is explicitly NOT ADOPTED and
    is not relied on. The cited file is a documentary design proposal,
    not proof of Lab runtime capability or deployed broker behavior.
    The helper mechanism remains OPEN under the current Contract §§4.3
    and 6.

### 2.2 Not established

-   A production Ledger path/configuration source.
-   A production coordinator, worker, pre-start helper, or their actual
    unit definitions.
-   The process-level mapping between the logical coordinator and the
    pre-start writer step.
-   The concrete service identities, UID/GID, capabilities, sandbox and
    filesystem authorization.
-   A deployed UID-pool producer or E2 observer/evidence store.
-   A production broker consumer and FD recipient-isolation proof.
-   Runtime-opened Ledger path or effective OS authorization.

No design value may be inferred from Phase 1A `PISHADOW_REGISTRY_DIR`,
test/measurement paths, the Exchange Info collector, V2 services, or
historical placeholder names.

## 3. Logical component model

The following are **logical responsibilities**, not a commitment to one
process per box.

  -----------------------------------------------------------------------------
  Logical role              Sole responsibility       Must not do
  ------------------------- ------------------------- -------------------------
  V3 launch coordinator     Own one launch/resume     Become UID allocator,
                            attempt's                 E2 observer, broker, or
                            orchestration,            alternate Ledger
                            correlation and failure   authority
                            reconciliation            

  Trusted Ledger writer     Perform the existing      Allocate/release UIDs,
                            Access Ledger             run E2, authorize
                            append/close/recovery     broker requests, or
                            mutations under the       create a second journal
                            coordinator's trusted     
                            writer boundary           

  UID-pool authority        Allocate/reserve and      Treat UID possession as
                            manage per-invocation     scientific launch
                            UID lease lifecycle;      authorization
                            provide durable lease     
                            reference and target      
                            UID/namespace facts       

  Independent E2 observer   Perform approved          Mutate target
                            read-only observation     resources, UID-pool
                            and persist its           state, or Access Ledger
                            independently             
                            identifiable evidence     

  systemd manager           Activate the              Be replaced by
                            per-attempt unit and      caller-supplied
                            provide actual            identity strings
                            unit/InvocationID         
                            identity                  

  Experiment worker         Execute the experiment    Write/replace/unlink
                            under the lease-owned     Access Ledger or mutate
                            UID and call the broker   UID-pool/E2 evidence
                            directly                  

  Broker                    Authenticate each         Trust client-supplied
                            request from actual       unit/InvocationID/UID
                            per-message PIDFD and     or rerun E2
                            authorize against         
                            Ledger + UID lease        
  -----------------------------------------------------------------------------

The coordinator and trusted writer are one accepted trust boundary for
authorization purposes. Whether they are the same process, or a tightly
bounded pre-start helper acting as part of the coordinator's authority,
is **not selected**. The helper is not a second OS writer principal: any
Ledger mutation it performs must execute under the same owner-accepted
trusted writer principal. A distinct helper principal with independent
Ledger mutation authority is not permitted by the current decision. This
constraint does not select process mapping or credentials. The helper
must also not run under the leased target UID, because E2's whole-visible
`/proc` observation could otherwise observe the helper itself as a
target-UID process. No separate permanent recovery writer is permitted
by the accepted owner decision.

## 4. Proposed end-to-end logical flow

This flow preserves the owner-accepted ordering and existing
source-of-truth boundaries. It is a design sequence only.

### Stage A --- prepare attempt and UID lease

1.  The launch coordinator validates that the experiment is registered
    and that the request is within the approved launch contract.
2.  The coordinator creates one opaque `launch_attempt_ref`. It is a
    correlation key only, not a credential or authorization.
3.  The UID-pool authority durably reserves the per-invocation UID lease
    and returns a stable `uid_lease_ref`, target UID value, namespace
    coordinate and lifecycle state.
4.  If reservation is absent, ambiguous, or not durable, do not activate
    a worker unit. Preserve the evidence and leave UID disposition to
    the UID-pool lifecycle authority.

**Source of truth:** UID-pool authority for UID lifecycle; coordinator
for orchestration/correlation; no Ledger write yet.

### Stage B --- activate and attest actual systemd identity

5.  The coordinator requests activation of the distinct, globally
    non-reused worker unit identity associated with this planned/intended
    launch/resume attempt. The attempt becomes a permanent non-reuse
    Ledger launch/resume attempt only at durable Ledger append under the
    accepted Option B scope.
6.  Systemd activates the unit and assigns its actual InvocationID.
7.  A short-lived pre-start context obtains a real PIDFD for itself. The
    PIDFD is resolved through the systemd manager to the actual unit and
    InvocationID; cgroup is cross-checked and PIDFD is revalidated.
8.  Caller-supplied unit names, `INVOCATION_ID` environment values,
    numeric PIDs, or UID values are not accepted as identity proof.
9.  If the actual identity cannot be attested or any check disagrees,
    fail closed before E2-to-Ledger authorization; worker `ExecStart=`
    must not run.

**Important unresolved mapping:** the pre-start step is a candidate
location for the attestation and writer gate. Its exact process,
credentials and relationship to the logical coordinator remain OPEN. The
accepted event order does not itself approve `ExecStartPre=!`, `+`, a
transient unit, a static unit, or any other mechanism.

### Stage C --- independent E2 observation

10. E2 observes the approved whole-visible `/proc` scope before any
    experiment worker task under the leased UID exists. It must not
    reduce the declared scope to a cgroup-only view. The E2 observer and
    any pre-start helper participating in the gate must not execute
    under the leased target UID; otherwise the helper itself may enter
    the target-UID finding set. If this separation cannot be established
    and evidenced, the E2 gate must not be treated as successfully
    completed. No heuristic self-exclusion is introduced by this
    proposal.
11. E2 records the exact `launch_attempt_ref`, `uid_lease_ref`, target
    UID identifier, specification/version, declared scope, actual
    coverage, per-class results, overall result, timing, and
    visibility/permission errors under the later approved E2 evidence
    contract.
12. The E2 evidence must be durable, uniquely resolvable for the
    attempt, and terminal/acceptable under the approved E2 gate.
13. Missing, ambiguous, incomplete, mismatched or unacceptable evidence
    blocks Ledger append and worker start.

**Source of truth:** E2 evidence for observation facts. The exact
evidence schema, persistence store, retention/integrity and reviewer
authority remain OPEN under G0. This proposal does not select a table,
file, DB, or new journal.

### Stage D --- Access Ledger authorization

14. The trusted Ledger writer validates:
    -   the durable UID lease and its binding to the same launch
        attempt;
    -   the durable terminal E2 observation for that same attempt/lease;
    -   the attested actual systemd unit and InvocationID;
    -   experiment registration and existing `_prep_launch`
        preconditions;
    -   the existing Ledger's integrity/degraded state and append
        preconditions.
15. It appends through the existing `Ledger.append` / transition/store
    path. The current proposal does not duplicate transition logic or
    silently expand the Ledger schema.
16. The existing `launch_id` may carry the shared `launch_attempt_ref`
    only after source semantics are confirmed. If that join is not
    compatible, stop for a separate lineage/schema decision; do not
    smuggle references into unrelated fields.
17. Durable append records the authorization/lease. Under the accepted
    owner definition, `RUNNING` now means durable authorization/lease
    recorded, not worker-start proof. Lease time begins at append and
    includes remaining pre-start delay.
18. Only successful, unambiguous durable append allows systemd to
    proceed to worker `ExecStart=`.

**OS writer boundary:** only the trusted writer may mutate the Ledger
file and its parent directory. Workers, `v3-research` and other
untrusted principals must be denied. Because the current store
creates/removes/renames sidecars in the parent directory, this is
broader directory authority, not a narrow append-only file permission.
It must be treated as a material security constraint.

### Stage E --- worker execution and broker authorization

19. The experiment worker starts under the per-invocation UID-pool lease
    identity. It is not granted Ledger directory/file mutation
    authority.
20. The worker sends broker requests directly; no proxy is introduced.
21. For each request, the broker obtains the actual sender PIDFD from
    the message, resolves systemd unit/InvocationID, cross-checks
    cgroup, revalidates PIDFD, resolves the Access Ledger authorization,
    and verifies the worker's actual UID against the UID-pool lease.
22. Any missing, stale, ambiguous or inconsistent binding causes denial.
    No fallback to caller-supplied identity or numeric PID is permitted.

The broker's authorization principal remains `(unit, InvocationID)`; the
UID remains the OS isolation identity. D6.6 FD recipient isolation
remains a separate unresolved blocker and is not solved by this
proposal.

## 5. Failure and recovery ownership

  ---------------------------------------------------------------------------------
  Failure                                Immediate           Responsibility
                                         behavior            
  -------------------------------------- ------------------- ----------------------
  UID reservation absent/ambiguous       Do not activate;    UID-pool authority +
                                         preserve evidence   coordinator

  Unit activation fails before durable   No worker           Coordinator
  Ledger append                          `ExecStart`; no     
                                         broker              
                                         authorization;      
                                         not a recorded      
                                         Ledger launch       

  Coordinator/helper crashes after B     lock identity       Coordinator owns
  activation but before durable r        euse until          pending-attempt
  append s                               ystemd release/     reconciliation;
                                         unload is proven;   lifecycle OPEN
                                         no worker start,    
                                         no Ledger auth,     
                                         no UID release      

  PIDFD/systemd/cgroup attestation       No E2-to-Ledger     Pre-start gate
  fails                                  authorization; no   within coordinator
                                         worker start        trust boundary

  E2                                     No Ledger append;   E2 reports;
  incomplete/non-terminal/mismatched     no worker start     coordinator blocks

  Ledger append fails before durable     No worker start;    Trusted Ledger
  intent                                 preserve failure    writer
                                         evidence            

  Ledger append outcome                  No worker start;    Trusted Ledger
  uncertain/degraded                     no blind retry or   writer/coordinator
                                         auto-recovery       boundary; approved
                                                             recovery procedure
                                                             required

  Durable append succeeds but worker     Do not treat        Coordinator
  `ExecStart` fails                      absence/timeout     reconciliation
                                         as proof of no      
                                         authorization or    
                                         safe UID release    

  Worker broker identity/UID/ledger      Deny request        Broker
  join fails                                                 

  UID-pool and Ledger disagree           Deny launch/data    Relevant source
                                         access; preserve    authorities; no
                                         both records        silent repair
  ---------------------------------------------------------------------------------

### 5.1 Recovery responsibility

Owner decision: `recover_uncertain()` belongs to the same trusted Ledger
writer identity as append/commit. There is no separate permanent
recovery writer or independent operator process.

This is a responsibility/identity decision, **not** approval to call
recovery automatically, on every failure, or from the pre-start helper
without a separately approved trigger and procedure.

The Access Ledger Launch-Writer Integration Contract Draft 2.4
preserves the normative body in §§4.1 and 7 with the accepted
same-writer responsibility. The stale statement that the writer does not
recover uncertain Ledger writes and the description of
`recover_uncertain()` as an operator-owned action have been removed from
the current normative body.

The responsibility owner is now consistent: the same trusted Ledger
writer identity as append/commit owns `recover_uncertain()`, with the
trusted V3 coordinator retaining launch orchestration and failure-
reconciliation responsibility. This does not authorize automatic
recovery. Exact trigger, required evidence, invocation procedure,
idempotency, coordinator crash recovery, host restart behavior and
resume protocol remain OPEN pending a separate reviewed/approved
procedure.

### 5.2 Recovery must preserve liveness and evidence

-   No blind retry of an uncertain append.
-   No automatic UID release from worker absence, timeout, or unit
    failure alone.
-   No evidence deletion or silent Ledger/UID-pool repair.
-   Every reconciliation path must produce measurable progress. However,
    the existing store evidence has not yet been proven to distinguish
    `committed`, `proven-absent`, and `uncertain/degraded` across every
    failure path. This three-way classification capability is OPEN; a
    prior Claude report dated 2026-12-13T14:28Z raised a specific
    `LedgerDegraded` / marker-removal limitation, but that report was not
    in the current review set and has not been revalidated here.
-   No state may be labelled `proven-absent` from an error string alone;
    no blind retry, rollback, truncate, quarantine or UID release may be
    inferred from an unproven classification.
-   The same trusted writer identity owns any authorized
    `recover_uncertain()` invocation; the exact authorization/trigger
    remains OPEN.

## 6. OS-level sole-writer security model

The accepted security property is logical and normative:

-   trusted coordinator/writer: only permitted principal for Ledger file
    and parent-directory mutations;
-   experiment worker under leased UID: denied Ledger file and directory
    mutation;
-   `v3-research`: denied Ledger file and directory mutation unless a
    future explicit owner decision changes the policy (none exists);
-   E2 observer: read-only to its approved observation inputs and must
    not mutate Ledger/UID-pool/target resources;
-   broker: no Ledger mutation;
-   other untrusted local processes: denied;
-   root/system administrator: separate trusted administrative boundary,
    not covered by the ordinary-principal denial claim.

The current Ledger implementation's parent-directory operations mean the
trusted writer's capability includes create/unlink/rename of directory
entries, not just append. Therefore the design must eventually prove: -
only the trusted writer can mutate the Ledger directory; - worker and
other untrusted principals cannot replace, rename or unlink the Ledger
file; - worker cannot modify the writer executable/configuration or
impersonate its control channel; - read-only consumers use the read-only
`load_state()` API rather than constructing `Ledger()` (which opens
`O_RDWR`); - actual file, directory, ACL, mount, namespace,
supplementary group and capability effects are covered by later
effective authorization tests.

This proposal does not select how to enforce these properties.

## 7. Process topology: logical model versus deployment mapping

The logical roles above do not imply one systemd unit per component. The
minimum design candidate requires these trust domains:

1.  **Coordinator/writer trust domain:** controls attempt orchestration
    and has the only Ledger mutation authority. Recovery responsibility
    is within this same writer identity.
2.  **E2 observation trust domain:** independent read-only observer, not
    granted Ledger or UID-pool mutation.
3.  **Worker trust domain:** per-invocation leased UID, no Ledger
    mutation, direct broker client.
4.  **Broker trust domain:** validates message-sender identity and
    authorizes data access; does not mutate Ledger or rerun E2.
5.  **UID-pool authority domain:** owns UID lease lifecycle and is not
    replaced by Ledger state.

A short-lived pre-start helper may be the execution point for PIDFD
attestation/E2 gate/Ledger append, but it is only a candidate. Its
credentials must differ from the worker's effective credentials
sufficiently to enforce the accepted OS writer boundary, while the
actual unit/InvocationID remains bound to the same worker invocation.
Whether systemd can provide this combination under an approved,
least-privilege mechanism is a feasibility question for a later
source/design review; no mechanism is selected here.

The accepted responsibility owner is one coordinator. This proposal does
not create a second coordinator, permanent recovery daemon, broker
proxy, or general orchestration service.

## 8. Data contracts and source-of-truth lineage

  -----------------------------------------------------------------------------------
  Data                    Producer /            Consumers         Must not become
                          authority                               
  ----------------------- --------------------- ----------------- -------------------
  `launch_attempt_ref`    Coordinator           UID pool, E2,     Credential or
                                                Ledger join,      authorization
                                                reconciliation    

  `uid_lease_ref`,        UID-pool authority    Coordinator, E2   Scientific
  target UID,                                   correlation,      authorization
  namespace/lifecycle                           broker            
                                                verification      

  E2 observation ID and   Independent E2        Coordinator       UID lifecycle or
  results                 observer/evidence     gate,             Ledger state
                          store                 audit/review      

  Actual                  systemd manager,      Ledger record,    Caller-supplied
  unit/InvocationID       attested from PIDFD   broker binding    claim

  Access Ledger launch    Existing Ledger       Broker and        UID allocator or
  authorization           writer/store          reconciliation    E2 evidence store

  Per-message sender      Kernel/systemd        Broker            Durable launch
  identity                PIDFD binding path                      correlation alone
  -----------------------------------------------------------------------------------

No derived status label replaces the underlying authority record.
Evidence and lineage remain durable and independently traceable.

## 9. Explicitly unresolved design dependencies

The proposal intentionally does not close these items:

1.  **Coordinator implementation mapping:** which existing V3 launch
    entrypoint owns the accepted coordinator role; none was found in the
    bounded current scope.
2.  **Pre-start writer feasibility:** exact helper/process/credential
    relationship to worker, and whether it can satisfy least privilege
    while binding the same actual unit/InvocationID.
3.  **Production Ledger path:** canonical path and configuration source.
4.  **UID-pool authority:** actual producer, durable lease contract,
    namespace mapping and lifecycle semantics.
5.  **E2:** approved observer method, evidence schema/store,
    retention/integrity, reviewer and terminal acceptance criteria.
6.  **Access Ledger library readiness:** tracked/committed source
    status, exact current API/callers, path construction and production
    invocation.
7.  **Recovery protocol:** trigger, evidence, idempotency,
    crash/host-restart recovery, and resume semantics remain OPEN after
    the responsibility-text reconciliation in Contract Draft 2.4 §§4.1 and 7. No automatic recovery invocation is approved.
8.  **Systemd unit lifecycle and attempt identity:** exact unit
    mechanism; pending correlation/reservation while an activation may
    still be active or loaded; evidence of systemd release/unload before
    reuse; crash handling; and cleanup semantics. The historical Draft 0.8
    addendum and current §19.1 Option B decision in Contract Draft 2.4
    distinguish pending-attempt reconciliation from permanent
    project-level history. Option B limits permanent non-reuse to
    durable Ledger launch/resume attempts.
    The pending reservation producer, durable lifetime and crash
    reconciliation remain OPEN; no UID-pool producer/capability has been
    proven.
9.  **OS writer authorization:** effective allow/deny proof for file and
    parent directory, including replacement/unlink risk and
    executable/control-channel integrity.
10. **Broker:** production consumer and per-message PIDFD chain
    implementation.
11. **D6.6 FD recipient isolation:** remains independent and OPEN.
12. **Liveness:** blocking `flock(LOCK_EX)` can be delayed by shared
    reader locks; no runtime stall is measured and no lock change is
    proposed.
13. **G0 / human decisions:** all relevant E2 and cross-cutting
    approvals remain as recorded in the current Register/Decision Sheet.

## 10. Minimal design review questions before any implementation proposal

A later bounded source/design review must answer, with evidence: - Is
there an existing V3 launch entrypoint that can own the coordinator role
without creating a new orchestration layer? - Can the existing Access
Ledger library be called through one trusted writer path while workers
are OS-denied from Ledger file and directory mutations? - Can a
pre-start helper perform the required attestation/E2/append sequence
under the coordinator's sole authorized writer principal, while
remaining outside the leased target UID and preserving the worker's
`(unit, InvocationID)` binding? - Can E2 produce a durable observation
before worker `ExecStart` and correlate it without a new parallel source
of truth? - Can the accepted recovery responsibility be exercised by the
same writer identity with an explicit, fail-closed trigger and without
blind retry? - Can the broker validate the worker directly without
proxying and without compromising D6.6 FD recipient isolation?

If the answer requires a new table, journal, proxy, general
orchestration layer, or Ledger schema change, stop and present a
separate necessity analysis rather than adding it implicitly.

## 11. Acceptance criteria for this proposal

This proposal may be considered technically reviewable only when: -
every logical role has one clear responsibility and source of truth; -
every edge in the launch sequence has an explicit input, producer,
consumer and fail-closed behavior; - no role crosses into E2, UID-pool,
Ledger, broker or production authority owned by another layer; - the
current Ledger directory-mutation constraint is explicit; - the
same-writer recovery decision is reconciled with the older contract
text; - all deployment-specific values remain OPEN until supported by
evidence and owner review; - independent technical review and required
human decisions are completed.

This document itself satisfies none of the implementation, G0 or
production approval gates.

## 12. Status and authority

-   Production path/topology in inspected scope: `NOT FOUND`.
-   Logical production integration candidate:
    `DOCUMENTED — NOT APPROVED`.
-   OS-enforced sole-writer policy: `OWNER-ACCEPTED REQUIREMENT`.
-   Same-writer `recover_uncertain()` responsibility: `OWNER-ACCEPTED`.
-   Actual OS authorization: `OPEN / NOT PROVEN`.
-   E2-D04: `OPEN`.
-   G0-VAL-E2: `OPEN`.
-   G0: `OPEN`.
-   D6.6b: `NOT APPROVED`.
-   Pre-start Ledger append implementation: `NOT AUTHORIZED`.

No source code, tests, DB/runtime, `/proc`, systemd lifecycle,
permissions, production configuration, commit or push are changed or
authorized by this proposal.

## Historical addendum --- Draft 0.2 review corrections (superseded)

This revision is a documentary correction following the bounded
cross-document review dated 2026-12-13. It does not change owner
decisions or close any gate.

-   The evidence/authority baseline is aligned to Master R10.4, Register
    Draft 0.53, Human Decision Sheet Draft 0.37 and Contract Draft 1.9.
-   The recovery contradiction is attributed to the current Contract
    Draft 1.8 historical addendum on recovery-text reconciliation; the
    stale normative body text is not represented as already fixed. (The
    old numeric §18.2 locator is intentionally not reused after Contract
    Draft 2.0's section-identifier repair.)
-   The coordinator's sole-writer OS principal is distinguished from a
    possible helper process. A helper cannot silently become an
    additional writer principal.
-   The pre-start helper/E2 execution context is explicitly prohibited
    from using the leased target UID unless a separately approved E2
    contract defines a safe treatment; no self-exclusion heuristic is
    proposed.
-   The pre-activation durable correlation-anchor lifecycle is
    explicitly left OPEN against the accepted Ledger-scoped Option B
    non-reuse policy. No new journal or UID-pool capability is assumed.

**Review disposition:**
`PARTIALLY ALIGNED — MATERIAL DOCUMENTARY CORRECTIONS APPLIED; INDEPENDENT REVIEW STILL REQUIRED`.
No implementation, G0, G0-VAL-E2, D6.6b or production approval is
implied.

## Historical addendum --- Proposal Draft 0.4 document repair and authority-pointer synchronization

At the Draft 0.4 historical snapshot, the proposal corrected the
evidence/decision classification, Stage B wording, recovery evidence
limitation, coordinator/helper pre-append crash row, and normative
contract references. Its snapshot-time baseline was Master R10.8 /
Register 0.57 / Human Decision Sheet Draft 0.40 (filename suffix 41) /
Access Ledger Integration Contract Draft 2.0. These pointers are historical
and were superseded by later baselines; the current baseline is in the header.

The substantive design remains a documentary proposal. The Contract
Draft 2.0 documentary repair at that historical snapshot did not resolve the OPEN recovery trigger,
pending-activation crash reconciliation, helper credential mapping,
production path, UID-pool producer, E2 persistence, OS writer
authorization, broker FD isolation or implementation mechanism.

**Review status:** DOCUMENTARY REPAIR CANDIDATE --- NOT APPROVED.
Independent review remains required. E2-D04, G0-VAL-E2 and G0 remain
OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append remains NOT
AUTHORIZED.

**End of historical Draft 0.4 record.**

### Historical Draft 0.4 repair boundaries

No human decision or accepted policy is
changed. E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT
APPROVED; pre-start Ledger append remains NOT AUTHORIZED. The proposal
does not select a production path, account, UID/GID, unit mechanism,
permission, ACL, capability, E2 store/schema, broker proxy or recovery
procedure.

## Historical addendum --- Draft 0.5 documentary review repair (superseded)

Draft 0.5 corrected the broker source pointer to the then-current
V3 UID Producer/Broker Invocation Binding Contract Draft 0.4 and limits
the citation to its identity-source and broker-authentication material.
The cited Draft 0.4 contract was a documentary proposal, not runtime proof;
its separate pre-start mechanism language was not adopted.

The coordinator/helper crash row now blocks identity reuse until
systemd release/unload is positively established. No worker start, Ledger
authorization or UID release is inferred.

Historical pointers recorded at Draft 0.5 snapshot (superseded): Master
R10.8; Register Draft 0.57; Human Decision Sheet Draft 0.41 (filename
suffix 42); Access Ledger Launch-Writer Integration Contract Draft 2.1.

No owner decision or design selection is changed. E2-D04, G0-VAL-E2 and
G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append
remains NOT AUTHORIZED.

------------------------------------------------------------------------

## Historical revision record --- Draft 0.6 (2026-12-13)

Draft 0.6 reconciles the R10.8 independent documentary review findings:

-   The broker supporting contract is cited only at §§2 and 4 for identity
    sources and broker peer authentication. Its §3 proposed launch/helper
    sequence is explicitly NOT ADOPTED and is not a source for the current
    helper boundary or a systemd mechanism.
-   The coordinator/helper pre-append crash row has a coherent failure,
    responsibility and lifecycle description.
-   Recovery responsibility references point to Contract §§4.1 and 7.
    Contract §19.1 is cited only for accepted Option B, not recovery.
-   Earlier Draft 0.4/0.5 pointers remain historical snapshots; the
    then-current baseline at this historical Draft 0.6 snapshot was Master R10.9
    / Register 0.58 / Sheet 0.42 (suffix 43) / Contract 2.2 (now superseded).

No owner decision or design selection is changed. E2-D04, G0-VAL-E2 and
G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start Ledger append
remains NOT AUTHORIZED. This proposal remains documentary and NOT APPROVED.

------------------------------------------------------------------------

## Historical revision record --- Draft 0.7 (R10.11 pointer synchronization)

This revision updates the current companion pointers to Master R10.11,
Register 0.59, Human Decision Sheet Draft 0.43, Contract Draft 2.3 and
Broker support Contract Draft 0.5. It adds a heading to the orphaned
historical Draft 0.4 repair-boundary paragraph. No design choice or
implementation mechanism is selected.
These pointers were the then-current baseline at the Draft 0.7 snapshot and are
now superseded.

E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED;
pre-start Ledger append remains NOT AUTHORIZED. No implementation,
runtime, permission or production authority is created.

------------------------------------------------------------------------

## Current revision record --- Draft 0.8 (R10.12 documentary reconciliation)

This revision updates the current companion pointers to Master R10.12,
Register 0.60, Human Decision Sheet Draft 0.44 (filename suffix 45), Contract
Draft 2.4 and Broker support Contract Draft 0.6 (only §§2 and 4 cited; §3 NOT
ADOPTED). It relabels the Draft 0.6 and Draft 0.7 revision records as
historical so that this is the only current revision record, and corrects one
stale "current" reference in the historical Draft 0.4 addendum. No design
choice or implementation mechanism is selected. Draft 0.7 is preserved
unchanged as the prior file.

E2-D04, G0-VAL-E2 and G0 remain OPEN; D6.6b remains NOT APPROVED; pre-start
Ledger append remains NOT AUTHORIZED. No implementation, runtime, permission
or production authority is created.
