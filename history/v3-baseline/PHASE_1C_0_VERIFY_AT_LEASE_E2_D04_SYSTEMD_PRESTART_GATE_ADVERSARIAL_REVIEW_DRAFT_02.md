# Phase 1C-0 — E2-D04 systemd pre-start gate adversarial review (DRAFT 0.2)

**Status:** DOCUMENTARY CANDIDATE — NOT APPROVED.  
**Revision 0.2:** incorporates the existing Phase 1B Access Ledger library boundary and the bounded V3 source-trace result; no Lab implementation is inferred.  
**Active thread:** E2-D04 / pre-execution E2 + actual systemd invocation identity + broker/Access Ledger binding.  
**Owner decision in force:** HD-E2-09 accepted; per-invocation V3 UID-pool worker; direct worker-to-broker; `(unit, InvocationID)` principal; no proxy.  
**Method:** review of supplied project history plus public systemd 258/259 documentation. No Lab/DB/runtime/host execution or inspection.

## 1. Finding

A systemd `ExecStartPre` gate is a viable **design candidate** for resolving the temporal mismatch between (a) E2 needing to run before the first task under the leased target UID and (b) Access Ledger/broker authorization needing the actual systemd `(unit, InvocationID)`.

It is not yet accepted as the V3 design. The exact Lab unit semantics, E2 observer identity, privilege set, ledger-writer path and D6.6b failure lifecycle still require review.

## 2. Public systemd contract evidence

The official systemd 259.6 `systemd.service` documentation states that `ExecStartPre=` commands run before `ExecStart=`, and that `ExecStart=` is invoked only after all non-ignored `ExecStartPre=` commands succeed. It also states that `ExecStartPre=` must not launch long-running processes and that children forked by its commands are killed before the next service process runs.

The same systemd 259.6 documentation distinguishes command prefixes:

- `+` runs with full privileges and bypasses `User=`, `Group=`, `CapabilityBoundingSet=` and filesystem namespace restrictions for that command.
- `!` elevates only the user/group credential handling (`User=`, `Group=`, `SupplementaryGroups=`); it does not have the same broad bypass as `+`.

The official systemd 258.8 `systemd.exec` documentation states that `$INVOCATION_ID` is a randomized 128-bit identifier for each unit runtime cycle, assigned when the unit moves from inactive to activating/active, and passed to all processes run as part of the unit. This supports the timing inference that the ID exists while the unit is executing `ExecStartPre`. The broker must still derive identity from the actual sender PIDFD and systemd, not trust the environment variable.

The official systemd D-Bus documentation for version 258 records `GetUnitByPIDFD()` as available since systemd 253 and returning the unit ID and invocation ID with the unit object path. Systemd 259.6 service documentation is a close public version reference to the owner-reported historical Lab version 259.5, but this does not prove the current Lab version, build options, D-Bus method availability or runtime behavior.

## 2.1 Existing Access Ledger capability — what exists and what does not

The supplied project history records Phase 1B as a library implementation with two distinct components:

- `data_contract/ledger_v3.py`: pure logic (no I/O/clock), including launch state transition, `find_launch` and `resolve_claim`.
- `data_contract/ledger_store.py`: append-only I/O with `flock`, `fsync`, snapshot and recovery behavior.

The same project history explicitly records that Phase 1B was not an active runtime access-control mechanism: there was no production caller of `find_launch()`/`resolve_claim()`, no Ledger file/broker/launcher/OS-derived identity in the inspected state, and the legacy loader remained the procedural barrier. The later owner-provided bounded V3 source trace also reports no current production launcher or UID-bearing lease in the searched V3 scope. These are bounded source-history/report findings, not independent current Lab verification.

**Architectural consequence:** there is no proven production Access Ledger launch-writer path to reuse directly. However, the existing pure transition and append-only store are reusable library capabilities. The minimum candidate integration is one trusted V3-owned pre-start launch writer that composes those existing components; it must not create a second Ledger, a second launch journal or a new source of truth. The exact public function signatures, call sites, write ordering, writer exclusivity and filesystem permissions still require source-level confirmation against the current V3 repository before any implementation.

The reported `_prep_launch` transition (`ledger_v3.py` lines 275–305 in the bounded source trace) binds unit, launch ID and InvocationID and indexes the unit to the experiment/launch/invocation tuple. The Access Ledger record must be created only by the authoritative writer and must be bound to the actual systemd InvocationID, not to a guessed or client-supplied value.

## 3. Candidate sequence

1. Trusted V3 launcher validates the registered experiment and obtains the UID-pool lease for one launch attempt. The lease is durable before systemd activation.
2. The launcher asks the system manager to start the exact trusted system unit. The unit is configured with `User=<leased target UID>` for its worker command.
3. systemd enters the unit's activating state and assigns its actual InvocationID.
4. A root-owned, immutable, bounded `ExecStartPre=!<trusted-preflight-helper>` runs before the worker. `!` is the candidate prefix because it changes only user/group credential handling; `+` is rejected as unnecessarily broad for this purpose.
5. The preflight helper obtains an actual PIDFD reference to itself / its own sender identity and asks the independent E2 observer to perform the target-UID scan. The observer derives the actual unit and InvocationID from the passed PIDFD using systemd `GetUnitByPIDFD`; it does not trust a unit name or `$INVOCATION_ID` supplied by the client.
6. E2 scans the entire approved visible `/proc` surface and the other mandatory classes for the target UID, before any worker task with that UID exists. It must not restrict the scan to the target cgroup.
7. The launch gate requires a valid E2 result and a matching UID lease. The single trusted V3-owned launch writer composes the existing pure `ledger_v3` launch transition with the existing append-only `ledger_store` I/O to create the experiment launch authorization bound to the actual unit and InvocationID. No second Ledger/journal is created. This writer is a future integration caller, not an already existing production caller. Its exact API, call site, write ordering and exclusive-writer controls remain OPEN.
8. The preflight command exits successfully only if all required gates pass. systemd then starts `ExecStart=` as the leased UID. If preflight fails, `ExecStart=` does not run.
9. The worker connects directly to the broker. For every request the broker uses the accepted per-message `SCM_PIDFD` path, systemd unit/InvocationID resolution, cgroup cross-check and PIDFD revalidation; it checks the worker UID against the UID-pool lease and resolves the invocation through Access Ledger.
10. On any preflight/start failure, the UID remains reserved pending the D6.6b failure/quarantine lifecycle. No automatic release occurs merely because the unit failed to start.

The preflight helper is in the worker unit/cgroup and therefore resolves to the same `(unit, InvocationID)` principal. It is not the worker identity and must not request or receive protected research data. The E2 observer should remain a separate read-only service/authority if that is required by the accepted E2 independence contract; the helper is only the bounded gate/identity handoff.

## 4. Why this may solve the temporal conflict

- The actual systemd unit and InvocationID exist during activation, before `ExecStart`.
- `ExecStartPre` completes before the worker `ExecStart` command is invoked.
- `!` allows the preflight command to use credentials other than the worker's leased UID while retaining the other unit restrictions, unlike `+`.
- The E2 observer can inspect the whole visible process surface while no task under the leased target UID has started, avoiding self-match without cgroup filtering.
- The actual invocation can be tied to the UID lease and Access Ledger before the worker receives its first instruction.

This is a documentary feasibility result, not a proof of Lab behavior or a final recommendation.

## 5. Adversarial findings / blockers

### F-01 — `!` preflight privilege is still elevated

`!` is narrower than `+`, but it still permits the preflight command to run with elevated user/group credentials. The command must be immutable, root-owned, fixed-path, bounded, non-interactive, and accept no client-controlled executable or shell fragment. Its effective capabilities and file/process visibility must be explicitly tested. If E2 needs a capability not present under the unit's `CapabilityBoundingSet=`, the design must not silently switch to `+`.

### F-02 — E2 observer independence and evidence identity

The helper is part of the worker unit and same invocation principal. It must not itself become the E2 authority or a broker data client unless the E2 independence contract explicitly allows this. Prefer a separate E2 observer service that receives a PIDFD reference and records its own read-only observation. The E2 observation must identify the target lease and actual invocation without using client-supplied unit/InvocationID as authority.

### F-03 — Existing library, missing production launch-writer integration

The project history records `ledger_v3.py` as pure state-transition logic and `ledger_store.py` as append-only I/O. It also explicitly records no production caller for `find_launch()`/`resolve_claim()` and no active runtime launcher at that point. The bounded V3 source trace reports no current launcher or UID-bearing lease in the searched V3 scope. Therefore no production writer path is proven to exist today.

The minimal candidate is one trusted V3-owned pre-start writer that composes the existing pure launch transition (`_prep_launch`) and existing append-only store. Do not duplicate `_prep_launch`, create another Ledger/journal or claim that this integration already exists. Before implementation, inspect the current exact signatures/callers and prove append ordering, flock/fsync behavior, exclusive-writer permissions and failure recovery.

### F-04 — systemd cgroup/InvocationID attribution of ExecStartPre

Public docs establish that `ExecStartPre` is a command of the service unit and that the invocation ID is assigned at activation. They do not prove the current Lab's `GetUnitByPIDFD` behavior for a pre-start control process. This exact behavior requires a read-only/runtime test only after explicit authorization.

### F-05 — E2 whole-visible `/proc` access

`!` does not bypass all sandbox settings. The observer must have exactly the visibility and permissions required by the approved E2 surface. If `ProtectProc=`, mount namespaces, user namespaces, capabilities or proc-status opener credentials hide or transform the required evidence, E2 must return unresolved/non-clean. No `+` escape hatch or cgroup-only workaround.

### F-06 — UID 0 and reserved identities

The UID pool must never allocate UID 0 or a UID shared with a system/control identity. The preflight helper's elevated credentials must remain distinct from the leased target UID and must not set/fsuid to the target UID. This is a required pool invariant to add to the UID-pool contract if confirmed by the existing pool design.

### F-07 — systemd failure lifecycle

If `ExecStartPre` fails or times out, `ExecStart` is not run; systemd may invoke `ExecStopPost` for failed startup. D6.6b must define how the lease remains reserved, evidence is preserved, and UID enters a safe pending/quarantine state. A failed unit is not proof of clean UID and not release authority.

### F-08 — same invocation principal includes the preflight process

Because the broker principal is `(unit, InvocationID)`, the privileged preflight helper belongs to the same principal as the later worker. It must never connect to the broker for experiment data or receive a data FD. The worker's later broker requests resolve to the same unit/InvocationID. This is consistent only if the helper is trusted and its control-only role is explicit.

## 6. Candidate comparison

| Candidate | Actual InvocationID before E2? | Target UID task before E2? | Main risk |
|---|---:|---:|---|
| E2 before starting worker unit | No | No | Access Ledger cannot yet bind to actual systemd InvocationID; must use planned launch ref and post-start join |
| `ExecStartPre=!` gate in worker unit | Yes, per systemd activation semantics | No, if helper remains non-target UID | Elevated trusted helper inside same invocation; E2/ledger/visibility and failure handling must be proved |
| Start worker then run E2 | Yes | Yes | Self-match; rejected |
| `ExecStartPre=+` | Yes | No | Excessive privilege/sandbox bypass; rejected in favor of reviewing `!` first |

## 7. Proposed acceptance tests (not executed)

1. Confirm `ExecStartPre=!` command's actual RUID/EUID/SUID, capabilities, namespace refs, cgroup and InvocationID on the target Lab systemd build.
2. Confirm no task with the leased target UID exists before E2 starts; confirm the first target-UID task is `ExecStart` only after successful E2.
3. From the preflight helper's PIDFD, call `GetUnitByPIDFD`; compare returned unit/InvocationID with systemd manager properties and cgroup path.
4. Confirm the E2 observer receives and binds the exact helper PIDFD/lease/invocation without trusting environment/client fields.
5. Confirm the whole-visible `/proc` scan remains whole-visible and no `ProtectProc`/namespace setting silently narrows it.
6. Inject E2 non-clean, timeout, unreadable mapping, UID mismatch and ledger-write failure; assert `ExecStart` never runs and lease is not released.
7. Confirm the helper never connects to broker data path and never receives protected data/FDs.
8. After successful preflight, confirm worker's first broker request resolves via `SCM_PIDFD` to the same actual unit/InvocationID and matches the leased UID.

No tests or Lab operations are authorized or executed by this review.

## 8. Verdict and next step

**Verdict:** `PROMISING CANDIDATE — MATERIAL SECURITY/ORDERING QUESTIONS OPEN`.

The `ExecStartPre=!` pattern is the narrowest public systemd mechanism found so far that may give the gate an actual InvocationID before worker execution without running the worker under the wrong UID. It avoids fabricating InvocationID. The existing Phase 1B library provides pure launch-transition logic plus append-only storage, but there is no proven production launch writer/caller. The minimal candidate is one V3-owned pre-start writer that composes these existing components after E2 passes and before `ExecStart`.

**Next source task:** inspect the exact current V3 `ledger_v3.py`/`ledger_store.py` APIs and actual callers in the owner-reported Lab source, proving the minimal writer path and single-writer boundary. Do not create a new ledger or journal. Then prepare a bounded read-only Lab verification task for the exact `ExecStartPre`/PIDFD/InvocationID behavior. The Lab task requires separate owner authorization before execution. Per-Class Draft 0.12 remains unchanged.

## 9. External references

- systemd 259.6 `systemd.service`: https://www.freedesktop.org/software/systemd/man/259/systemd.service.html — `ExecStartPre` ordering/failure semantics and executable prefixes `+`/`!`.
- systemd 258.8 `systemd.exec`: https://www.freedesktop.org/software/systemd/man/258/systemd.exec.html — `User=`, `DynamicUser=`, and `$INVOCATION_ID` lifecycle/environment semantics.
- systemd 258 `org.freedesktop.systemd1`: https://www.freedesktop.org/software/systemd/man/258/org.freedesktop.systemd1.html — `GetUnitByPIDFD`, added in version 253, returning unit and invocation identity.

The project-history file reports systemd 259.5 in an earlier environment snapshot. That version report is historical and not current Lab verification. Public documentation is used for design feasibility only.

## 10. Change log

- Draft 0.1 identified the systemd pre-start gate candidate. Draft 0.2 adds the existing Access Ledger library capability versus missing production caller distinction and defines the minimum reuse-only writer direction.
- Prefers `!` over `+` because `!` only alters user/group credential handling while `+` bypasses broader restrictions.
- Adds the actual invocation PIDFD binding, independent E2 observer, Access Ledger writer/order, UID 0 exclusion, same-principal preflight and failure-lifecycle adversarial checks.
- No owner decision, technical approval, code, tests, Lab/DB/runtime inspection, permissions, production, commit or push.
