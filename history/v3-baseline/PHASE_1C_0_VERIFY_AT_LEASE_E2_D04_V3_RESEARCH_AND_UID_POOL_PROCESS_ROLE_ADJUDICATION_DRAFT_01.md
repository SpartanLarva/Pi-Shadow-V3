# Phase 1C-0 — E2-D04 `v3-research` and UID-Pool Process-Role Adjudication (DRAFT 0.1)

**Status:** DOCUMENTARY DESIGN ADJUDICATION — WORKING PROPOSAL, NOT APPROVED.  
**Active thread:** E2-D04 / broker-client process identity, per-invocation UID lease, trusted launcher and invocation binding.  
**Reviewed baseline:** project-history owner decisions recorded in `New Text Document.md`; D6.6b UID lifecycle / pool direction recorded in the same project history; canonical E2 G0 Design Specification Draft 0.1; Producer/Invocation-Binding Contract Draft 0.2; UID-Role/Pre-Execution Adversarial Review Draft 0.1; Register Draft 0.27; Human Decision Sheet Draft 0.12; Master R7.8.  
**Method:** local documentary source review only. No Lab, DB, runtime, `/proc`, service, kernel, or host inspection.

## 1. Executive finding

The previous review used the phrase “broker-facing `v3-research` identity”. That wording is imprecise and risks conflating the broker daemon with the broker client:

- The broker daemon is recorded in the earlier OS identity proposal as running under `pishadow-data`.
- `v3-research` is the research/experiment-side OS principal whose process connects to the broker over a Unix socket.
- The broker derives peer evidence from `SO_PEERCRED`, then resolves the process through the trusted OS invocation context; the client does not supply its own verified identity.

More importantly, the available project history contains two owner decisions/directions that must now be reconciled:

1. The owner accepted one stable `v3-research` UID and a trusted system-level launcher, with the experiment system unit explicitly using `User=v3-research`.
2. Later D6.6b design introduced a static UID pool with a durable `FREE → LEASED` reservation before unit start and a VERIFY-AT-LEASE check for every UID lease. The static pool became the preferred direction, but the final static-pool-versus-`DynamicUser` choice remained OPEN.

Under the current E2 whole-visible-`/proc` RUID/EUID/SUID scan, a stable shared `v3-research` UID cannot simultaneously behave as an ordinary long-lived/shared worker identity and as an exclusive per-invocation leased target UID. The cgroup is invocation attribution; it does not erase UID matches elsewhere in the visible `/proc` scope.

**Verdict:** the process-role contract is not yet closed. The earlier recommendation to “keep broker/control identity and E2 target separate” needs precision: `v3-research` is the broker-client/research principal, not the broker daemon identity. The design must decide whether it remains the worker UID or becomes a launcher/control principal while the experiment worker runs under a separate UID-pool lease.

## 2. Source-derived facts

### 2.1 Previously owner-accepted stable-principal model

The project-history record states:
- “one `v3-research` UID plus trusted system-level launcher” was accepted;
- the trusted launcher validates the experiment and selects registered code/version;
- the systemd system unit uses `User=v3-research`;
- the experiment process tree connects to the broker over a Unix socket;
- the broker uses `SO_PEERCRED`, PID-to-cgroup resolution, active experiment registration and period-role policy.

A later owner decision explicitly selected `User=v3-research` over `DynamicUser` for the then-described research-unit model. These are owner-accepted historical decisions and must not be silently overwritten.

### 2.2 Later D6.6b UID-pool direction

The project-history record for D6.6b describes:
- a durable UID journal reservation `FREE → LEASED` before the unit starts;
- a check for processes carrying the UID in `/proc`;
- a lifecycle that stops the unit, verifies an empty cgroup, transfers results, cleans the writable surface, checks residuals, and only then releases the UID;
- the UID pool journal as OS-resource allocation authority, separate from Access Ledger scientific authorization/exclusivity;
- static UID pool as the preferred direction, while the final choice remained OPEN.

The later VERIFY-AT-LEASE direction explicitly calls for an independent check at every UID allocation and says not to trust `FREE` in the journal alone.

### 2.3 E2 process observation

The canonical E2 contract and current Per-Class proposal require the Process class to examine every task in the approved visible `/proc` scope and compare target UID with RUID/EUID/SUID. Cgroup-only filtering is not an allowed substitute under the current scope.

### 2.4 Current V3 source trace limitation

The owner-provided Claude source trace reported no current V3 UID allocator, pool journal, UID-bearing lease, launcher implementation or E2 `target_uid` caller in the searched source scope. The Access Ledger lease found there is an experiment launch lease keyed by unit/invocation, not a UID lease. This is bounded owner-provided source-trace evidence, not independent Lab verification.

## 3. Adversarial reconciliation

### 3.1 If `User=v3-research` remains the execution worker UID

A static pool lease cannot also be the execution UID unless the numeric UID is the same. If it is the same stable UID, E2's whole-visible-`/proc` scan will find any other visible task carrying that UID, including interactive or concurrent research processes. A cgroup filter would violate E2's declared process surface. Making the stable UID exclusive for one lease at a time would require changing its lifecycle semantics and proving that no launcher, interactive or unrelated task uses it during the lease.

**Result:** incompatible with ordinary shared/persistent use; only conceivable under a separately accepted exclusive-lifecycle model that is not established by the current record.

### 3.2 If the pool UID becomes the experiment worker UID

This aligns the per-invocation UID lease, pre-execution E2 check, post-run cleanup and UID release lifecycle. The broker must then accept the worker's actual pool UID as peer evidence and bind it to the exact invocation through trusted PID/pidfd → cgroup → systemd unit → InvocationID evidence and the authoritative UID-lease record. The previous `User=v3-research` unit decision would need to be explicitly superseded or narrowed; it cannot be left ambiguously in force.

**Result:** strongest alignment with D6.6b and E2, but requires an explicit owner decision and a broker peer-acceptance contract update.

### 3.3 If `v3-research` becomes launcher/control identity and the pool UID runs the worker

This can preserve a stable `v3-research` account for controlled orchestration or interactive code access while assigning the actual experiment process tree a lease-owned UID. It requires a precise process boundary:
- which executable runs as `v3-research`;
- which trusted component requests and starts the leased-UID worker unit;
- whether the `v3-research` process is outside or inside the experiment unit/cgroup;
- which process opens the broker socket and under which UID;
- whether the broker authorizes the worker directly or a trusted control proxy;
- how the broker prevents a control process from reading protected data and forwarding it outside the authorized worker/invocation boundary;
- how both processes, if both exist, are bound to one launch attempt without trusting caller-supplied identity.

This split may add a new trust boundary and data-forwarding path. It must not be adopted merely to preserve a historical account name.

**Result:** technically possible as a design candidate, but not yet shown to be simpler or safer than running the worker directly under the leased UID. No new proxy or process tier is approved by this note.

## 4. Recommended direction for owner decision

**Recommendation:** make the per-invocation leased UID the identity of the actual experiment worker process tree. Keep the broker daemon under its separate protected-data service identity. Retain `v3-research` only as a launcher/control or administrative research account if a concrete required process role is demonstrated; do not make it the worker UID by default.

This recommendation best aligns:
- UID lease exclusivity and lifecycle;
- E2 pre-execution whole-visible-`/proc` verification;
- systemd unit/cgroup and InvocationID attribution;
- broker peer credentials;
- separation of UID-pool OS-resource authority from Access Ledger authorization.

However, it changes/narrows the previously accepted `User=v3-research` execution-unit model. Therefore it is **NOT an accepted decision** and must not be applied to the canonical contract until the owner explicitly decides.

## 5. Required process-role contract before implementation

The design must name each process role and its OS identity, without assuming that account labels equal invocation identity:

| Role | Required authority/evidence | Current status |
|---|---|---|
| Broker daemon | Protected-data service identity; owns broker endpoint and policy evaluation | Historical model says `pishadow-data`; current V3 runtime not verified |
| Trusted launcher | Root-owned/system-trusted start authority; validates registered experiment and obtains UID lease | V3-owned future capability owner-confirmed; implementation absent in searched scope |
| Research control/orchestrator (`v3-research`, if retained) | Explicitly bounded request/control duties; no implicit protected-data authority | Exact role unresolved |
| Experiment worker | Exact lease target UID; exact unit/cgroup and InvocationID; immutable registered execution payload | Must be bound before start; no current implementation found |
| E2 observer | Separate read-only identity; completes before first task under target UID starts | Timing proposed in Contract Draft 0.2; acceptance OPEN |
| UID pool authority | Durable OS-resource allocation lifecycle and recovery | Static pool preferred historically, final mode OPEN |
| Access Ledger | Scientific authorization/exclusivity; linked to same invocation, not UID allocator | Existing source trace reports experiment launch lease, not UID lease |

At minimum, the final contract must prove these edges:

`experiment authorization → trusted launcher → UID lease reservation → target UID + authority namespace → pre-execution E2 → downstream launch gate → systemd unit/cgroup + InvocationID → worker credentials → broker peer verification → Access Ledger authorization for the same invocation`.

The order of Access Ledger authorization relative to E2 must follow its canonical contract; this note does not choose that order. E2 remains read-only and does not allocate/release the UID or mutate the ledger.

## 6. Decisions that remain OPEN

- Whether the previously accepted `User=v3-research` worker model is superseded, narrowed, or retained under an exclusive lifecycle.
- Whether `v3-research` is needed as a distinct launcher/control process at all.
- Whether the broker accepts the leased worker UID directly or a separately trusted control peer; no proxy is assumed.
- Static UID pool versus `DynamicUser`; the static pool is a preferred direction, not a final selection.
- Exact source of truth for UID allocation reference, invocation binding and systemd InvocationID.
- Pre-execution E2 timing and the downstream gate that permits unit start.
- Namespace coordinate, proc-status mapping and task/thread credential semantics.
- Independent technical review and owner acceptance.

## 7. Next action

The next required action is one owner-level process-role decision, not a Lab inventory or code change:

**Should the actual experiment worker run under the per-invocation leased UID from the V3 UID pool (recommended), with `v3-research` retained only if a separately justified launcher/control role is needed — thereby narrowing/superseding the earlier `User=v3-research` worker decision?**

If the owner does not accept that change, the alternative is to preserve `User=v3-research` for the worker and explicitly define an exclusive lease lifecycle for that same UID, including the treatment of every interactive/launcher/concurrent process carrying it. That alternative must still satisfy whole-visible-`/proc` E2 without cgroup filtering.

Until this decision is made, do not update Per-Class Draft 0.12, select static pool versus `DynamicUser`, implement a broker proxy, or alter the launcher/unit contract.

## 8. Limits and change log

- Documentary source review only; no Lab/DB/runtime/host or `/proc` inspection.
- No code, tests, permissions, services, production, commit or push.
- No owner decision, technical acceptance, G0 closure or execution permission is created.
- The current V3 source-trace findings remain bounded to the searched source scope and owner-provided Claude report.
- The owner reports that the R7.8 candidate files are uploaded to Lab; this is not independently verified by ChatGPT.
