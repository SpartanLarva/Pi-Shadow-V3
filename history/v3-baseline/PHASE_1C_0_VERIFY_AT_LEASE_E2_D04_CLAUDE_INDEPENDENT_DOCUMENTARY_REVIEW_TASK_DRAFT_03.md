# PI SHADOW V3 --- Independent Documentary Review Task

## E2-D04 / Production V3 Integration and Access Ledger Contract

### TASK DRAFT 0.3 --- READ-ONLY DOCUMENT REVIEW ONLY

**Reviewer:** Claude (independent documentary reviewer)\
**Requested by:** Project Owner / Architectural Integrator\
**Date:** 2026-12-13

## 1. Objective

Perform a complete, adversarial documentary review of the repaired E2-D04
Access Ledger Contract and Production V3 Integration Design Proposal,
plus the paired Master Continuity, Decision & Criteria Register and Human
Decision Sheet. Determine whether the package is internally consistent,
accurately preserves owner-accepted decisions, clearly separates
evidence from decisions and design proposals, and identifies all OPEN
dependencies without silently selecting implementation or policy.

## 2. Strict scope

Read the complete contents of the five documents listed below. Use only
the files explicitly supplied for this review. Do not inspect Lab,
repository, DB, runtime, `/proc`, systemd, permissions, ACLs, mounts,
processes or external host state. Do not execute shell commands. Do not
modify, rename, upload, commit or push any file.

If any document is unavailable, report it as missing and stop claims that
depend on it. Do not substitute older versions.

## 3. Exact review set

1. `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_21.md` — read all lines.
2. `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_05.md` — read all lines.
3. `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R10.8.md` — read all lines.
4. `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_057.md` — read all lines.
5. `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_42.md` — read all lines.

Supporting source document (not an authority baseline document):
`PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_04.md`.
Read the complete file, but assess it only as a documentary design source.
Its pre-start helper mechanism language is not current authority and must
not be treated as an approved mechanism.

Do not treat prior Contract/Proposal review tasks or reports as the current
authority baseline. They are review history only.

## 4. Required checks

A. Header/version identity: each header semantic version must agree with
the intended version in the file name; where filename suffixes differ
from semantic versions, the convention must be explicit and consistent.
B. Authority pointers: all current pointers must converge on Master
R10.8 / Register 0.57 / Sheet 0.41 (filename suffix 42) / Contract 2.1 /
Proposal 0.5. Historical pointers must be labelled historical/superseded.
C. Contract section identifiers: no duplicate normative section IDs;
historical addenda must not be cited as if they were current normative
sections; every cross-document reference must be unambiguous.
D. Recovery: same trusted writer identity responsibility for
`recover_uncertain()`; responsibility is not blanket invocation or
mutation permission; trigger, evidence, procedure, idempotency, crash,
restart and resume remain OPEN. Verify explicit OPEN status of the
three-way `committed` / `proven-absent` / `uncertain/degraded` evidence
classification.
E. Helper trust boundary: helper is not a second OS writer principal and
must not run under the leased target UID; exact credentials and systemd
mechanism remain OPEN.
F. Event ordering and RUNNING: activation → pre-start PIDFD/InvocationID
attestation → independent E2 gate → durable Ledger append → worker
`ExecStart=`; `RUNNING` remains durable authorization/lease, not worker
start proof.
G. Option B: permanent non-reuse applies to durable Ledger launch/resume
attempts; pending activation is blocked while unit may remain active or
release/unload is unproven; no unsupported permanent history requirement
for proven failed pre-append preparation.
H. Failure table: explicit coordinator/helper crash after activation
but before durable append; no worker start, no Ledger authorization, no
UID release, and no identity reuse until release/unload is proven.
I. Evidence vs decision: distinguish bounded source evidence,
owner-accepted decisions, design proposals, owner-reported Lab facts and
unverified runtime claims. Verify the broker identity chain's documentary
source pointer.
J. Broker pointer: verify the exact filename exists in the supplied review
set and that the cited sections support only the documentary identity chain;
verify no stale helper-mechanism wording is adopted.
K. Source of truth, lineage, and OPEN dependencies: no new store,
journal, schema, process identity, path, account, permission, ACL,
capability or deployment mechanism is silently selected.
L. Gate/status preservation: HD-E2-01...08 OPEN; accepted decisions
unchanged; E2-D04, G0-VAL-E2 and G0 OPEN; D6.6b NOT APPROVED; pre-start
Ledger append NOT AUTHORIZED.
M. Historical review hygiene: previous Cross-Document Review Drafts 0.1/0.2, Contract 1.9/2.0 and
Proposal 0.3/0.4 are retained as history, not current authority.

## 5. Required output

Return a standalone report containing:
1. Verdict: `PASS`, `PASS WITH FINDINGS`, or `FAIL — MATERIAL FINDINGS`.
2. Exact inventory, semantic versions, filenames, complete-read status
   and line counts for all five documents.
3. Findings with ID, severity, exact document/section, evidence, impact
   and minimum correction.
4. Confirmed alignments and all remaining OPEN items.
5. Explicit statement that no Lab/repository/DB/runtime/systemd/`/proc`
   inspection, command execution or file modification occurred.

This review is not owner approval, G0 closure, D6.6b approval,
implementation authorization, permission authorization or runtime
verification.


## 6. Mandatory full-read proof

The report must state a separate `FULL READ: YES/NO` for each of the
five authority documents and the supporting broker contract. For each,
record exact line count and SHA-256 of the supplied file. If any authority
document is not fully read, the overall verdict cannot be `PASS`; findings
about unread portions must be explicitly qualified. Do not use diffs,
grep, excerpts or prior review reports as substitutes for reading all
lines.

The review must be performed solely on the supplied files. Do not access
Lab even if the files are also present there. Do not run shell commands or
other inspection commands; use the provided document content directly.
