# Phase 1C-0 --- V3 UID Producer, Trusted Launcher and Broker Invocation-Binding Contract (DRAFT 0.6)

**Status:** WORKING ARCHITECTURAL CONTRACT PROPOSAL --- NOT APPROVED.\
**Owner decision:** HD-E2-09 accepted on 2026-12-13.\
**Historical candidate (§3):** systemd `ExecStartPre=!` preflight gate; NOT ADOPTED and NOT APPROVED (see §3). It is not a current mechanism and no mechanism is selected.\
**Scope:** future V3-owned UID lease producer, trusted launch, E2 pre-execution verification, systemd invocation identity and direct broker-client binding.\
**Non-scope:** implementation, DB schema, D6.6b approval, E2 technical approval, Lab/runtime verification, production.

## 1. Accepted process-role model

-   Actual experiment worker process tree runs under one per-invocation UID leased from the V3-owned UID pool.
-   The earlier experiment-unit `User=v3-research` setting is superseded for the worker. The unit runs under the leased target UID.
-   `v3-research` is optional and may remain only as a separately justified launch-request/control principal. It is not the worker identity and has no implicit protected-data authority.
-   The broker daemon is separate from the worker and historically used `pishadow-data`; this current runtime identity is not verified.
-   Worker connects directly to the broker. No proxy/data-forwarding process is approved.
-   Broker authorization principal is `(unit, InvocationID)`. UID is the OS isolation attribute and must be bound to that invocation; UID alone does not authorize scientific access.

## 2. Identity evidence and authority owners

  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  Value                                        Authoritative source                                                                                 Consumer / rule
  -------------------------------------------- ---------------------------------------------------------------------------------------------------- -----------------------------------------------------------------------
  `target_uid_value`                           V3 UID-pool lease record / trusted UID authority                                                     E2 target and expected worker OS identity

  `target_uid_authority_namespace_ref`         Initial user namespace of the kernel instance owning the persistent pool, subject to lineage proof   Common comparison coordinate for E2 UID mapping

  `uid_lease_ref`                              UID-pool journal/authority                                                                           OS resource lease only; not scientific authorization

  `launch_attempt_ref`                         Trusted launcher-generated unique attempt reference                                                  Joins pre-start steps; not an actual systemd InvocationID

  `planned_unit_ref`                           Trusted launcher                                                                                     Pre-start intent only; not post-start proof

  `actual_unit_ref` / `actual_invocation_id`   systemd manager, resolved from the actual sender's PIDFD                                             Broker principal identity; never client supplied

  `actual_cgroup_ref`                          Kernel/systemd evidence cross-checked by broker                                                      Invocation attribution; not a substitute for UID check

  `worker_pidfd`                               Per-message SCM_PIDFD received by broker                                                             Actual sender process reference; revalidate through request handling

  `access_lease_ref`                           Access Ledger                                                                                        Scientific authorization/exclusivity; must resolve to same invocation

  `e2_observation_ref`                         E2 evidence producer                                                                                 Read-only observation; not lifecycle authority
  -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

Do not create a parallel authoritative identity journal. UID-pool authority owns UID allocation/lifecycle; Access Ledger owns scientific authorization; systemd owns actual unit/InvocationID; E2 owns only its observation evidence. The trusted launcher supplies cross-references/attestation, not a competing lifecycle or authorization source of truth.

## 3. NOT ADOPTED — historical candidate sequence and timing (systemd pre-start gate)

The following is a candidate sequence, not an approved implementation contract:

1.  Trusted V3 launcher validates the registered experiment and obtains the UID-pool lease for one launch attempt. The lease is durable before systemd activation.
2.  The launcher asks the system manager to start the exact trusted system unit. The unit is configured with `User=<leased target UID>` for the worker `ExecStart=` command.
3.  systemd enters the unit's activating state and assigns its actual InvocationID.
4.  A root-owned, immutable, bounded `ExecStartPre=!<trusted-preflight-helper>` runs before the worker. `!` is preferred to `+`: the former changes only user/group credential handling; the latter bypasses broader capability and filesystem namespace restrictions.
5.  The preflight helper supplies a real PIDFD identity reference to the independent E2 observer. The observer resolves the helper PIDFD through systemd `GetUnitByPIDFD` and binds the E2 evidence to the actual worker unit/InvocationID. It does not trust a client-supplied unit, InvocationID or environment variable.
6.  E2 performs the approved whole-visible-`/proc` target-UID scan and other mandatory read-only checks before any worker task under the leased UID exists. No cgroup-only filtering is permitted.
7.  Only after E2 passes does one trusted V3-owned launch writer compose the existing pure `ledger_v3` launch transition (`_prep_launch`) with the existing append-only `ledger_store` I/O to create the Access Ledger launch authorization bound to the actual unit and InvocationID. The Phase 1B components are library capabilities; no production caller is currently proven in the searched source scope. This is a new integration caller, not a new Ledger or journal.
8.  The preflight command exits successfully only after E2 and Access Ledger write succeed. systemd then starts `ExecStart=` as the leased UID. If any preflight gate fails, `ExecStart=` is not run.
9.  The worker directly connects to the broker. For every request the broker receives the actual sender's per-message PIDFD, resolves unit/InvocationID through systemd, cross-checks cgroup, revalidates the PIDFD, checks the UID lease binding, and resolves `(unit, InvocationID)` through Access Ledger.
10. On preflight or startup failure, D6.6b failure/quarantine/close rules preserve evidence and retain the UID safely. A failed unit is not evidence that the UID is clean or releasable.

The helper is part of the worker unit and therefore the same `(unit, InvocationID)` principal. It is a control/ledger-writer helper only; it must not connect to the broker data path or receive protected research data. The E2 observer remains read-only and separate from the worker process. `v3-research` remains optional only if a concrete launch-request/control caller requires it.

The exact writer API, single-writer boundary, Access Ledger record ordering, E2 evidence contract, helper credentials/capabilities and Lab-specific systemd behavior remain OPEN. Do not treat `$INVOCATION_ID` as authority; systemd/PIDFD is the source.

## 4. Broker peer authentication contract

The project-history D6.5 design specifies per-message `SCM_PIDFD` for the actual sender, systemd resolution to unit and InvocationID, cgroup cross-check, and PIDFD revalidation. It explicitly rejects `SO_PEERCRED → pidfd_open(pid)` as a fallback because PID reuse can substitute a different process. If the required PIDFD/systemd mechanism is unavailable or cannot be verified, the broker fails closed; no weaker fallback is silently substituted.

Broker authorization then uses `(unit, InvocationID)` and Access Ledger `find_launch` resolution. The client cannot provide its own experiment ID, component, role, period role, unit name or InvocationID as trusted identity. Those may be request data only where the protocol explicitly defines them, and must be checked against authoritative records.

The worker's leased UID is an additional required consistency check. It is not a replacement for PIDFD/unit/InvocationID evidence, and PIDFD/unit evidence does not replace the UID lease check.

## 5. `v3-research` control boundary

If retained, `v3-research` may submit a constrained launch request to the trusted V3 launcher. It remains outside the experiment worker unit and is not granted broker data access for the worker's claims. It cannot impersonate the worker, pass worker identity fields, act as a data proxy or receive/forward protected data.

If no concrete caller requires it, no active runtime role is assumed. No account deletion or host change is implied.

## 6. FD recipient boundary

A readable socket, pipe or memfd is a capability. Sender authentication does not authenticate later readers. The selected per-invocation UID pool is necessary OS separation but is not sufficient proof by itself. D6.6b must define and validate the OS isolation profile preventing cross-invocation descriptor/data access (including `/proc/<pid>/fd`, ptrace and `pidfd_getfd` within the declared threat model). Same-unit processes are the same invocation principal; intra-invocation compromise is not prevented by a per-invocation UID.

This contract does not claim recipient isolation until D6.6b and its required tests are accepted.

## 7. Fail-closed conditions

Deny launch or broker data access when:
- UID lease is missing, not durable, ambiguous, stale or not bound to the exact launch attempt;
- E2 has not completed before the first target-UID task starts;
- target UID authority namespace or UID mapping is unknown/incomplete/overflow-ambiguous;
- actual sender PIDFD cannot be resolved/revalidated, systemd unit/InvocationID cannot be obtained, or cgroup cross-check disagrees;
- actual unit/InvocationID cannot be bound to the same launch attempt, UID lease and Access Ledger authorization;
- worker's real/effective/saved UID credentials do not satisfy the accepted target relation;
- broker cannot prove the D6.6b recipient-isolation preconditions required by the declared threat model;
- Access Ledger and UID-pool records disagree or are degraded.

No fail-closed path may silently allocate another UID, clean residuals, mutate Access Ledger or release/quarantine a UID from inside E2 or the broker request path.

## 8. Open design/evidence items

-   Concrete persistent UID pool owner, UID range, journal, writer exclusivity, durability and recovery: D6.6b OPEN / NOT APPROVED.
-   Allocator→pool record→lease lineage and initial-user-namespace proof: OPEN.
-   Access Ledger authorization ordering relative to E2 and systemd unit start: candidate is E2 first, then existing `_prep_launch` + `ledger_store` writer inside pre-start gate; exact current APIs/callers, single-writer boundary and atomicity remain OPEN.
-   Planned launch attempt to actual systemd InvocationID binding: `ExecStartPre=!` candidate; actual Lab behavior requires separately authorized read-only verification.
-   E2 UID namespace mapping, proc-status opener namespace, RUID/EUID/SUID semantics, task/thread model, enumeration/race/visibility completeness: E2-D04/D03/D11 OPEN.
-   Owner-reported Lab capability: systemd 259.5 is installed and D-Bus introspection exposed `GetUnitByPIDFD` and `GetUnitByInvocationID`. This is OWNER-REPORTED VERIFIED for method presence only; neither method invocation nor effective authorization, PIDFD provenance, cgroup binding or end-to-end attestation has been tested. These remain OPEN.
-   FD recipient isolation and D6.6b OS profile: OPEN.
-   Downstream launch-gate owner and result contract: pre-start helper is a candidate; no production caller is proven in searched V3 scope.
-   Per-Class Draft 0.12 remains unchanged and NOT APPROVED; G0-VAL-E2/G0 remain OPEN.

## 9. Change log

-   Draft 0.3 incorporated owner acceptance of HD-E2-09. Draft 0.4 adds the systemd `ExecStartPre=!` candidate and reuse-only Access Ledger writer integration.

-   Replaces the prior unresolved `v3-research`/lease UID relationship with the accepted per-invocation pool-backed worker model.

-   Incorporates the later D6.5/D6.6 broker identity history: `SCM_PIDFD` per message, systemd unit/InvocationID, cgroup cross-check, `(unit, InvocationID)` principal, and no unsafe PID-number fallback.

-   Explicitly keeps FD recipient isolation, D6.6b implementation/evidence, Access Ledger ordering, E2 credential/mapping semantics and launch-gate ownership OPEN.

-   No implementation, schema, Lab/DB/runtime operation, test, permission change, production, commit or push.

-   Draft 0.5 reconciles §8 with the owner-reported Lab systemd introspection
    result. Method presence is not method invocation or effective authorization.
    The candidate launch/helper sequence in §3 remains NOT ADOPTED and is not
    relied on by the current integration proposal.

-   Draft 0.6 is a documentary metadata correction only (R10.12): the header now states that the `ExecStartPre=!` candidate is NOT ADOPTED, consistent with §3.
    No accepted decision, event ordering, gate or technical content is changed.
    Draft 0.5 is preserved unchanged as the prior file.
