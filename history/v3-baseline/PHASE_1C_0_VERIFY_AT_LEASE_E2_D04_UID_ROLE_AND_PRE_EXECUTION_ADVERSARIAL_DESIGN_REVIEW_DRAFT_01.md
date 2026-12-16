# Phase 1C-0 — E2-D04 UID-Role and Pre-Execution Adversarial Design Review (DRAFT 0.1)

**Status:** DOCUMENTARY ADVERSARIAL REVIEW — WORKING FINDINGS, NOT APPROVED.  
**Active thread:** E2-D04 / target-UID authority, task-credential semantics, producer-to-invocation binding.  
**Reviewed baseline:** E2 G0 Design Specification Draft 0.1; V3 UID Producer and Invocation-Binding Contract Draft 0.1; UID Namespace and Task-Credential Semantics Analysis Draft 0.4; UID Source-Trace Adjudication Draft 0.1; Register Draft 0.26; Human Decision Sheet Draft 0.11; Master Continuity R7.7.  
**Scope:** local documentary review only. No Lab, DB, runtime, `/proc`, service, kernel, or host inspection was performed.

## 1. Executive finding

The available design records do not support treating the stable broker-facing `v3-research` UID as interchangeable with the E2 lease `target_uid`.

Two material design hazards are identified:

1. **Identity-scope collision:** E2's source-derived process surface scans the entire visible `/proc` and compares the target UID with each task's RUID/EUID/SUID. A persistent/shared `v3-research` UID would therefore match every visible process carrying that UID, regardless of invocation cgroup. Filtering those matches to the current invocation cgroup would contradict the present E2 scope.
2. **Temporal self-match:** Producer Contract Draft 0.1 places E2 after system-unit/cgroup creation and invocation binding. If a target-UID process has already started, the whole-visible-`/proc` scan will observe that process's own RUID/EUID/SUID and report a target-UID match. The contract must define E2 as a pre-execution observation: after the target UID is authoritatively selected/reserved, but before any task under that target UID starts.

These are design-level findings, not evidence of a defect in a running V3 implementation. The bounded V3 source trace found no current UID allocator, pool journal, UID-bearing lease, launcher implementation, or E2 `target_uid` caller in the searched source scope.

**Recommended direction:** preserve `v3-research` and the E2 lease target as distinct logical roles. The E2 target should be an invocation/lease-scoped execution identity unless the owner explicitly accepts a different exclusive-lifecycle model. Do not select static pool versus `DynamicUser` in this review. Any selected mode must prove that the target UID is known before the first task under it starts and is not shared with unrelated persistent broker/launcher processes.

## 2. Evidence basis and limits

### 2.1 Canonical E2 contract

The current canonical E2 G0 specification says:
- E2 is an independent read-only check at every UID lease.
- The process scan covers the entire visible `/proc`, not only the latest principal's cgroup.
- Target UID matching uses RUID, EUID, or SUID.
- The exact observation timing relative to process start, namespace scope, enumeration method, and race handling remain OPEN.

This review does not broaden “entire visible `/proc`” into host-wide visibility.

### 2.2 Broker-facing identity record

Project history records a previously owner-accepted direction:
- one stable `v3-research` UID;
- a trusted system-level launcher;
- a system unit configured with `User=v3-research`;
- invocation attribution through the OS-managed system unit/cgroup and a trusted chain such as `SO_PEERCRED → PID → cgroup`.

This establishes a historical design direction for the broker-facing trusted research process model. It does not establish that the UID is lease-scoped, recycled, or intended to be E2's target UID.

### 2.3 Current V3 source-trace boundary

The owner-provided Claude report, as adjudicated in the current documentary record, found no UID allocator, UID pool journal, UID-bearing lease, launcher implementation, or E2 `target_uid` caller in the searched V3 scope. The Access Ledger lease was reported as an experiment launch lease keyed by `unit` and `invocation_id`, not a UID lease.

This review treats those findings as owner-provided source-trace evidence, not as independent Lab verification. V2 was not searched and is not used as a V3 source of truth.

## 3. Adversarial test A — Can the stable broker UID also be the E2 target?

### A1. Shared or persistent use

If `v3-research` remains a persistent identity used by broker-facing or other long-lived processes, E2 will see those processes in the whole-visible-`/proc` scan and their RUID/EUID/SUID will match the target UID.

- The fact that a process belongs to another cgroup does not remove the match under the current E2 contract.
- Excluding the broker, launcher, or unrelated invocation by cgroup would silently narrow the E2 process surface.
- A shared stable UID cannot provide per-invocation process isolation merely because each invocation has a separate unit/cgroup.

**Result:** using a persistent/shared broker UID as the E2 target is incompatible with a clean result whenever another visible task carries that UID, unless the E2 scope or identity lifecycle is explicitly changed and accepted.

### A2. Exclusive lease reuse

The same numeric UID could only be reused as an E2 target if it is made exclusive to one lease lifecycle, all tasks carrying it are absent at the pre-execution check, and no unrelated persistent broker/launcher process uses it during that lifecycle.

That would no longer be the ordinary “one stable shared broker principal” model. It would require explicit lease allocation, exclusivity, cleanup/recovery, and reissue semantics for that UID. The current record does not establish such a model.

**Result:** numeric equality is technically conceivable only under an explicitly defined exclusive lease lifecycle; it is not supported by the current accepted stable-principal description.

## 4. Adversarial test B — Separate lease-owned execution UID

A separate lease-owned execution UID avoids the direct collision between a long-lived broker/control principal and the target identity that E2 scans.

The separation must be real, not merely two labels for the same shared OS account:
- broker/control and launcher processes must not run under the lease target UID during the E2 observation;
- the execution unit must run under the exact target UID selected by the V3 identity authority;
- the broker must authenticate the connecting execution process using trusted invocation binding, OS peer credentials, PID and cgroup evidence, rather than assuming a single fixed UID is sufficient;
- the launcher must bind the target UID allocation reference, invocation ID, planned unit identity, and Access Ledger launch authorization to the same launch attempt.

This is the more coherent candidate under the current E2 process-scan contract. However, it may require a deliberate refinement of the earlier broker-facing identity model, particularly the meaning of `User=v3-research` and which process is expected to connect to the broker. That refinement is not approved by this review.

## 5. Adversarial test C — E2 observation timing

### C1. Self-match hazard

If E2 runs after the target execution process starts, the process itself is visible in `/proc` and has the target UID in at least one of RUID/EUID/SUID in the ordinary case. E2 will therefore observe a match.

The current Contract Draft 0.1 lineage sequence places “OS-managed system unit/cgroup creation” and “invocation binding” before the E2 read-only input and task enumeration. That sequence is ambiguous: creating a unit definition is not necessarily starting it, but a launcher operation that starts the unit before E2 would trigger the self-match hazard.

### C2. Required temporal invariant

The future contract must state and prove:

> E2's target-UID process observation completes before the first task carrying that target UID is started for the new invocation. The E2 observer itself must not run under the target UID.

At E2 time, the system may know the intended `experiment_ref`, `invocation_ref`, target UID allocation/lease reference, and planned unit identity. It cannot claim an observed active cgroup/process identity for the new invocation unless the platform can establish that identity without starting a target-UID task.

After E2 returns, the trusted launcher may start the unit only through the separately accepted downstream gate. It must then attest that the actual unit/cgroup and process credentials match the predeclared invocation binding. This post-start attestation is distinct from E2's pre-execution cleanliness observation.

### C3. `DynamicUser` viability condition

`DynamicUser` remains OPEN. It is not automatically compatible with pre-execution E2 merely because systemd owns the identity lifecycle.

Before selecting it, the design must prove that the actual numeric UID and its authoritative namespace coordinate can be obtained from trusted OS/systemd evidence before the first task under that UID starts, while the E2 observer runs under a different identity. If the UID only becomes available after a target-UID task starts, the mode cannot satisfy the proposed pre-execution invariant without a separately justified mechanism.

## 6. Corrected logical sequence — proposal only

The following sequence is a design constraint proposal, not an implementation prescription or approved policy:

1. V3 authorizes the experiment and creates a unique launch intent/invocation reference.
2. V3-owned identity authority selects or reserves the E2 target UID and records its authority namespace coordinate and lifecycle/allocation reference.
3. Trusted launcher binds the planned invocation reference and intended unit identity to that target UID reference. The unit must not yet have started a task under the target UID.
4. Access Ledger authorization/launch-lease evidence is associated with the same experiment and invocation. Its exact state/order relative to E2 remains subject to the existing Access Ledger contract; E2 does not create or mutate it.
5. E2 receives a read-only snapshot of the target UID reference, authority coordinate, allocation/lease reference, invocation reference, and Access Ledger reference, then completes its approved whole-visible-`/proc` observation before any target-UID task starts.
6. A separately defined downstream gate decides whether launch may proceed. E2 does not perform that decision or change UID lifecycle/ledger state.
7. If launch proceeds, the trusted launcher starts the unit and records post-start attestation of the actual unit/cgroup and process credentials against the planned invocation binding.

The design must not claim that a planned unit/cgroup is already an observed active cgroup. Planned identity and post-start OS identity evidence are separate facts.

## 7. Required decisions and unresolved contracts

| ID | Question | Current disposition |
|---|---|---|
| R-01 | Is the broker-facing `v3-research` UID shared/persistent, or itself an exclusive lease-scoped identity? | OPEN |
| R-02 | Which process runs as `v3-research`: broker/control service, launcher, experiment worker, or another explicitly named role? | OPEN in the available design evidence |
| R-03 | Is E2 target UID a separate lease-owned execution identity? | Recommended, not owner-decided |
| R-04 | Which peer UID/process identity does the broker accept, and how is it bound to invocation/cgroup? | OPEN |
| R-05 | Does E2 run before the first task under target UID? | Required proposed invariant; canonical timing not yet explicitly accepted |
| R-06 | How are planned unit identity and actual post-start unit/cgroup attestation represented without conflation? | OPEN |
| R-07 | Static pool versus `DynamicUser` or another V3-owned OS identity mode? | OPEN |
| R-08 | For the selected mode, what is the authoritative UID namespace coordinate and mapping evidence? | OPEN except conditional pool coordinate |
| R-09 | What existing downstream gate prevents launch on non-clean E2, without giving E2 lifecycle/ledger authority? | OPEN; cross-cutting downstream authority remains OPEN |

## 8. Required corrections before technical acceptance

1. Amend the Producer/Invocation-Binding Contract to distinguish:
   - planned invocation/unit identity available before E2;
   - actual unit/cgroup and task identity observed only after launch.
2. Add the pre-execution temporal invariant and explicit self-match prohibition.
3. Keep broker/control UID and E2 target UID as separate logical roles unless an owner decision and lifecycle proof establish an exclusive same-UID model.
4. Require the selected identity mode to expose the target UID and authority coordinate before target execution begins.
5. Bind E2 evidence to the exact target UID allocation/lease reference and planned invocation; bind post-start launcher attestation to the same invocation.
6. Do not solve the collision by narrowing E2 to a cgroup-only scan.
7. Do not change Per-Class Draft 0.12 until the role, timing, namespace/mapping, task credential and technical acceptance contracts are explicit.

## 9. Verdict

**`PASS WITH MATERIAL DESIGN FINDINGS — CONTRACT REVISION REQUIRED`.**

The current evidence supports keeping the broker-facing UID and E2 lease target as separate logical roles. It does not support selecting a final numeric-UID relationship or provisioning mode. Contract Draft 0.1 also has a material temporal ambiguity that must be corrected before it can serve as an E2 producer/invocation-binding contract.

No G0/G0-VAL-E2 approval, D6.6b approval, human decision, technical acceptance, implementation permission, Lab/DB/runtime permission, production authority, commit or push is created by this review.

## 10. Review provenance

This review was prepared from the local files named in the header and the owner-provided Claude source-trace adjudication recorded in the project continuity. The user reports that the prior documents are uploaded to Lab; this is owner-reported only. ChatGPT has not independently verified the Lab copies or their hashes.

