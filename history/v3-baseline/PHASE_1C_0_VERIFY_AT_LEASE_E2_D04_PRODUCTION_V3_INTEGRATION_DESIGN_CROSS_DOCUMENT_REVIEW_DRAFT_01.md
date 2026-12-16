# PHASE 1C-0 / E2-D04

## Production V3 Integration Design Proposal --- Cross-Document Review

### Review Draft 0.1 --- DOCUMENTARY REVIEW / NOT INDEPENDENT SIGN-OFF

**Date:** 2026-12-13\
**Reviewed proposal:** Production V3 Integration Design Proposal Draft
0.1\
**Current authority set reviewed:** Master Continuity R10.4; Decision &
Criteria Register Draft 0.53; Human Decision Sheet Draft 0.37 (filename
suffix 38); Access Ledger Launch-Writer Integration Contract Draft 1.8;
owner-provided bounded Claude reports recorded in that set.

**Scope:** documentary consistency and design-boundary review only. No
Lab, repository, DB, runtime, `/proc`, systemd, permissions, tests,
implementation, commit or push were performed. This is ChatGPT's bounded
review, not independent reviewer sign-off.

## 1. Verdict

**PARTIALLY ALIGNED --- MATERIAL DOCUMENTARY CORRECTIONS REQUIRED BEFORE
INDEPENDENT REVIEW.**

The proposal's overall architecture is directionally aligned with
accepted authority boundaries: - coordinator owns orchestration and
failure reconciliation; - UID-pool authority owns UID lifecycle; - E2
owns read-only observation evidence; - systemd owns actual
unit/invocation identity; - Access Ledger owns launch authorization; -
broker owns per-request authorization; - worker runs under the
per-invocation leased UID and is not a Ledger writer.

The proposal correctly avoids inventing a production path, service
identity, UID/GID, unit mechanism, permissions, E2 store/schema, second
Ledger, parallel UID journal, broker proxy or general orchestration
layer.

The following material points required correction or explicit OPEN
status.

## 2. Findings

### F-01 --- Stale authority baseline and version references

**Severity:** MAJOR\
**Evidence:** Proposal Draft 0.1 header names Master R10.3, Register
0.52, Human Decision Sheet 0.36 and Contract 1.7. Its §5.1 also
identifies Contract 1.7 as current. The owner-confirmed current package
is R10.4 / Register 0.53 / Human Decision Sheet 0.37 / Contract 1.8.\
**Impact:** A proposal can misstate the active authority set and direct
a later reviewer to a superseded contract.\
**Disposition:** Corrected in Proposal Draft 0.2. Upload status of R10.4
is owner-reported, not independently verified.

### F-02 --- Coordinator responsibility versus OS writer principal

**Severity:** MAJOR\
**Evidence:** The owner-accepted OS boundary permits only the trusted V3
coordinator to mutate/replace/rename the Ledger. Proposal Draft 0.1
describes a logical coordinator and a possible pre-start helper, but
leaves process/credential mapping open while also requiring a writer
credential distinct from the worker.\
**Impact:** If the helper is a distinct OS principal, it may become a
second Ledger writer principal, contrary to the accepted sole-writer
boundary. If it shares the worker's leased UID, it violates worker
denial and may contaminate E2 observation.\
**Disposition:** Proposal Draft 0.2 states the invariant: the writer
must remain within the coordinator's sole authorized OS principal; a
distinct helper principal requires a separate owner decision. The
concrete process mapping remains OPEN.

### F-03 --- Pre-start helper self-observation risk in E2

**Severity:** MAJOR\
**Evidence:** Proposal §4 requires E2 to inspect the approved
whole-visible `/proc` scope for the leased target UID before worker
`ExecStart`. The pre-start helper is not yet mapped to an effective
UID.\
**Impact:** If the helper runs under the leased target UID, E2 may
observe the helper itself as a target-UID process. Silently excluding it
would invent an E2 rule and could weaken the declared observation.\
**Disposition:** Proposal Draft 0.2 explicitly requires the E2 observer
and pre-start helper to remain outside the leased target UID. If that
cannot be established, the E2 gate cannot be treated as successfully
completed. No heuristic self-exclusion is proposed.

### F-04 --- Recovery contradiction is still present in current Contract Draft 1.8

**Severity:** MAJOR\
**Evidence:** Contract Draft 1.8 §16.1 and §18.1 record accepted
same-writer responsibility. However, §4.1 and §7 retain older statements
that the writer does not recover uncertain writes / that recovery is an
operator action with owner OPEN. Contract §18.2 explicitly acknowledges
that the body has not yet been semantically reconciled.\
**Impact:** The responsibility owner is decided, but the normative
contract remains internally inconsistent. This is not merely a Draft 1.7
issue.\
**Disposition:** Proposal Draft 0.2 cites Draft 1.8 and §18.2
accurately. A successor contract must reconcile the body without
inventing an automatic trigger. Trigger, evidence, idempotency,
crash/restart and resume procedure remain OPEN.

### F-05 --- Pre-activation durable anchor versus Ledger-scoped non-reuse

**Severity:** MAJOR\
**Evidence:** Contract Draft 1.8 §18.1 requires a durable correlation
anchor before activation that prevents reuse across a crash before
Ledger append. Contract §19.1 records accepted Option B: permanent
non-reuse applies to durable Ledger launch/resume attempts; failed
pre-append preparation does not require permanent project-level identity
history and reuse is outside policy until systemd releases/unloads the
failed unit.\
**Impact:** The proposal must distinguish a durable in-flight
reservation needed to reconcile an active/uncertain activation from
permanent historical non-reuse. The exact lifecycle after crash,
confirmed systemd release, and aborted preparation is not yet specified.
The UID-pool producer/anchor capability is also not proven.\
**Disposition:** Proposal Draft 0.2 makes this a named OPEN dependency.
No second journal or new UID-pool capability is assumed.

### F-06 --- Data lineage and existing schema boundary

**Severity:** MODERATE\
**Evidence:** Proposal §4 correctly makes `launch_attempt_ref` a
correlation key and says existing `launch_id` may carry it only after
source semantics are confirmed. It also correctly avoids adding UID/E2
fields to the Ledger by implication.\
**Impact:** The durable producer and uniqueness semantics for the
pre-activation anchor are not proven; `launch_id` compatibility is not
established.\
**Disposition:** Retain as OPEN. Any schema/reference change requires a
separate necessity and owner review; no silent field reuse.

## 3. Confirmed alignment

1.  Event order matches accepted HD-E2-D04-ORDER-04 Option A: systemd
    activation → short-lived pre-start PIDFD/InvocationID attestation →
    independent E2 read-only gate → durable Ledger append → worker
    `ExecStart`.
2.  `RUNNING` is treated as durable authorization/lease recorded, not
    proof worker code started; lease time begins at durable append.
3.  Per-attempt worker unit identity and accepted Ledger-scoped Option B
    are not silently expanded into a permanent project-level registry.
4.  Pre-append failed activation must not run worker `ExecStart` and
    must not obtain broker authorization.
5.  The Ledger writer's mutation surface includes the parent directory
    and recovery/rollback operations; file-only append rights are not
    claimed sufficient.
6.  Read-only consumers must use the existing read-only `load_state()`
    path; no parallel Ledger is proposed.
7.  No E2 lifecycle, UID-pool lifecycle, broker authorization or
    production approval is transferred to another layer.
8.  No implementation permission or G0/phase approval is inferred.

## 4. Review limitations

-   The review uses the exact local documents named above and the
    owner-provided bounded reports recorded in them.
-   No new Lab fact was independently verified.
-   No source-code feasibility conclusion is made about systemd helper
    credentials or actual E2 execution.
-   The review is not an independent external review and does not
    satisfy any separate independent-review gate.

## 5. Next bounded documentary step

1.  Use Proposal Draft 0.2 as the corrected review candidate.
2.  Prepare a successor Access Ledger Integration Contract that
    reconciles §§4.1/7 with the accepted same-writer responsibility
    while keeping recovery trigger/procedure OPEN.
3.  Obtain a separate independent documentary review before treating the
    integration design as technically reviewed.
4.  Keep E2-D04, G0-VAL-E2 and G0 OPEN; D6.6b NOT APPROVED; pre-start
    Ledger append NOT AUTHORIZED.

**No new human decision is requested by this review.** No owner-accepted
decision is changed.
