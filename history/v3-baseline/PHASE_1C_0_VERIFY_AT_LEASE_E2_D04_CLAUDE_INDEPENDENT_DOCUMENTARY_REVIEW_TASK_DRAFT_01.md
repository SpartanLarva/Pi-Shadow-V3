# PI SHADOW V3 --- Independent Documentary Review Task

## E2-D04 / Production V3 Integration and Access Ledger Contract

### TASK DRAFT 0.1 --- READ-ONLY DOCUMENT REVIEW ONLY

**Reviewer:** Claude (independent documentary reviewer)\
**Requested by:** Project Owner / Architectural Integrator\
**Date:** 2026-12-13

## 1. Objective

Perform an independent, adversarial documentary review of the current
Production V3 Integration Design Proposal and Access Ledger
Launch-Writer Integration Contract. Determine whether the documents are
internally consistent, consistent with the accepted owner decisions, and
explicit about unresolved evidence/design dependencies without silently
selecting implementation or policy.

This is a document review only. Do not execute Lab commands or inspect
the repository, DB, runtime, `/proc`, systemd, permissions, ACLs, mounts
or processes. Do not modify any file.

## 2. Exact review set

Read the complete current versions, not excerpts:

1.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_19.md`
2.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_03.md`
3.  `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R10.5.md`
4.  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_054.md`
5.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_39.md`
6.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_CROSS_DOCUMENT_REVIEW_DRAFT_01.md`

The review is against the accepted decisions and bounded evidence
recorded in the source documents. If a cited prior report is not in the
review set, do not claim to have re-verified it.

## 3. Mandatory review questions

### A. Recovery responsibility and fail-closed behavior

-   Do §§4.1 and 7 of Contract Draft 1.9 consistently assign
    `recover_uncertain()` to the same trusted Ledger writer identity as
    append/commit?
-   Is that responsibility clearly separated from permission to invoke
    recovery?
-   Are trigger, required evidence, invocation procedure, idempotency,
    coordinator crash recovery, host restart behavior and resume
    correctly left OPEN?
-   Does any wording still imply automatic recovery, operator-owned
    recovery, blind retry, inferred rollback, or UID release from
    timeout / worker absence?
-   Is the distinction between coordinator reconciliation responsibility
    and writer identity precise without assuming a process mapping?

### B. Pre-activation identity and accepted Option B

-   Does the contract correctly distinguish pending activation
    correlation/reservation while a systemd unit may still be active or
    loaded from permanent project-level identity history?
-   Does it preserve accepted Option B: permanent non-reuse for durable
    Ledger launch/resume attempts, but no permanent project-level
    history for a proven failed pre-append activation after systemd
    release/unload?
-   Is reuse blocked while release/unload is unknown?
-   Are producer, durability, crash reconciliation and release evidence
    correctly OPEN without inventing a new journal, registry, table or
    schema?

### C. Source-of-truth and data lineage

-   UID-pool authority remains sole owner of UID allocation/lifecycle.
-   E2 remains read-only and owns observation evidence.
-   systemd remains authority for actual unit/InvocationID.
-   Access Ledger remains authority for launch
    authorization/exclusivity.
-   Broker remains authority for per-request authorization.
-   Coordinator joins references and orchestrates; it does not become a
    competing source of truth.
-   `launch_attempt_ref`, `launch_id`, `uid_lease_ref` and E2 evidence
    references are not treated as proven compatible/available unless the
    source documents prove that.

### D. Trust boundary and writer authorization

-   Is the sole trusted OS writer principal requirement preserved?
-   Is a possible pre-start helper prevented from silently becoming a
    second writer principal or running under the leased target UID?
-   Are D-Bus PIDFD methods correctly treated as identity resolution
    primitives rather than principal authorization?
-   Are `flock`, file mode `0600`, and parent-directory permissions not
    overstated as sufficient OS authorization?
-   Is the parent-directory mutation requirement (marker create/unlink,
    rename/quarantine/truncate) represented accurately?

### E. Event ordering and RUNNING semantics

-   Is the accepted event order preserved exactly: systemd activation →
    short-lived pre-start PIDFD/InvocationID attestation → independent
    E2 read-only gate → durable Access Ledger append → worker
    `ExecStart`?
-   Is `RUNNING` described as durable authorization/lease recorded, not
    proof the worker started?
-   Does the lease clock begin at durable append and include pre-start
    delay?

### F. Cross-document accuracy and status

-   Are all version pointers and document titles correct?
-   Are historical states explicitly identified as historical where
    later owner decisions superseded them?
-   Are accepted decisions distinguished from OPEN decisions?
-   Are E2-D04, G0-VAL-E2 and G0 still OPEN; D6.6b NOT APPROVED; and
    pre-start Ledger append NOT AUTHORIZED?
-   Does the proposal avoid selecting concrete production path, service
    identity, UID/GID, unit mechanism, permissions, ACL, capabilities,
    sandbox, E2 store/schema or broker proxy?

## 4. Required output

Return a standalone review report with:

1.  Overall verdict: `PASS`, `PASS WITH FINDINGS`, or
    `FAIL — MATERIAL FINDINGS`.
2.  Exact source inventory and versions actually inspected.
3.  Findings table with ID, severity (`CRITICAL/MAJOR/MODERATE/MINOR`),
    exact document/section, evidence quotation or precise paraphrase,
    impact, and minimum correction.
4.  Explicit list of confirmed alignments.
5.  Explicit list of items that remain OPEN and why.
6.  Scope limitations and confirmation that no Lab/runtime/DB/source
    execution or file modification occurred.

Do not edit the reviewed documents. Do not resolve an OPEN item by
choosing a design. Do not infer a production path or runtime fact. Do
not treat this review as owner approval, G0 closure, implementation
authorization or independent runtime verification.

## 5. Stop conditions

If any required source file is missing, report the exact missing file
and stop review of claims that depend on it. Do not substitute an older
version or a filename-only assumption.

**Expected outcome:** an independent documentary verdict on Contract
Draft 1.9 and Proposal Draft 0.3, with no change to project authority or
execution scope.
