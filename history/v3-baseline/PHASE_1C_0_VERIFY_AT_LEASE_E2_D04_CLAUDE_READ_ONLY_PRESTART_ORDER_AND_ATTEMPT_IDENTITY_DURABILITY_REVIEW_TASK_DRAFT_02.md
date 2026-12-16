# Phase 1C-0 / E2-D04 --- Claude Read-Only Pre-Start Order & Attempt-Identity Durability Review (DRAFT 0.2)

**Status:** PREPARED FOR CLAUDE EXECUTION --- NOT EXECUTED BY CHATGPT.\
**Purpose:** resolve the exact event order for actual systemd
InvocationID binding and identify the existing durable source for
per-attempt unit-name non-reuse.\
**Authority:** owner accepted per-attempt worker-unit identity. Owner
accepted one trusted coordinator as the responsibility owner for launch
and failure reconciliation. Owner accepted Option A event ordering on 2026-12-13. The remaining review is specifically the durable pre-activation attempt identity/name non-reuse anchor and associated failure windows.\
**Hard boundary:** source/document inspection only. No tests,
application execution, DB, `/proc`, systemd manager/runtime, host
inventory, permissions, writes, implementation, production action,
staging, commit or push.

------------------------------------------------------------------------

## 1. Questions to resolve

1.  Does the existing V3 contract mean:
    -   systemd unit activation → pre-start identity attestation → E2 →
        Ledger append → worker `ExecStart=`, or
    -   Ledger append → systemd unit activation?
2.  Which ordering is required if the Ledger record must contain the
    actual systemd-assigned InvocationID?
3.  Can the existing `launch_attempt_ref` and future UID-pool lease
    record provide a durable, never-reused attempt identity before
    systemd activation, without creating a second registry/journal?
4.  Which systemd unit mechanism, if any, can preserve the current
    `_UNIT` grammar and accepted per-attempt identity?
5.  What failure callbacks and crash-recovery evidence are available
    from the proposed unit lifecycle?

## 2. Fixed owner decisions and invariants

-   `RUNNING` means durable authorization/lease recorded, not proof that
    the worker has started. Lease time starts at durable append.
-   One trusted V3 launch coordinator owns the complete launch sequence
    and failure/uncertain-append reconciliation.
-   Every Ledger launch/resume attempt uses a distinct, globally
    non-reused worker systemd unit identity.
-   Existing Ledger uniqueness for `unit`, `launch_id`, `invocation_id`
    must not be relaxed.
-   Caller-supplied `unit` or `invocation_id` is not systemd
    attestation.
-   Broker principal remains `(unit, InvocationID)`, resolved from
    actual sender PIDFD; the accepted broker chain includes systemd
    resolution, cgroup cross-check and PIDFD revalidation.
-   UID lease is OS isolation identity, not scientific authorization.
-   E2 remains independent and read-only; E2 terminal evidence must
    precede worker `ExecStart=`.
-   No new Ledger, UID journal, naming registry or schema unless a
    separate proven gap and owner decision requires it.

## 3. Evidence already available --- verify, do not merely repeat

The latest Claude report (2026-12-13T12:09Z) states: - `_UNIT` is
`pishadow-exp-[A-Za-z0-9._-]{1,120}\.service`; - `@` is not accepted, so
ordinary template-instance names are incompatible with current Ledger
validation; - no V3 coordinator, launcher, worker unit, PIDFD helper, E2
module, UID-pool producer or production Ledger caller was found; -
static and transient names may fit the expression, but neither has a V3
implementation/design; - external D6.5/D6.6 documents were not inspected
and Lab systemd version was not verified.

Official systemd documentation states: - `$INVOCATION_ID` is generated
when the unit moves from inactive to activating/active and is passed to
processes of that invocation; - `ExecStartPre=` runs before `ExecStart=`
and a failing required pre-start command prevents `ExecStart=`; -
`GetUnitByPIDFD()` returns unit ID and InvocationID for a PIDFD and was
added in systemd 253; - `ExecStartPre=` must not launch long-running
processes; children forked from it are killed before the next service
process.

Use the official manuals: -
https://www.freedesktop.org/software/systemd/man/latest/systemd.exec.html -
https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html -
https://www.freedesktop.org/software/systemd/man/latest/org.freedesktop.systemd1.html -
https://www.freedesktop.org/software/systemd/man/253/org.freedesktop.systemd1.html

These manuals do not prove the Lab's installed systemd version or
runtime behavior.

## 4. Required bounded source inspection

### A. V3 repository

Inspect exact source/docs for: - `_UNIT`, `LAUNCH_KEYS`, `_prep_launch`,
launch/resume uniqueness and replay; - `launch_attempt_ref` creation and
UID-pool reservation contract; - any UID lease record/journal
specification that persists attempt identity; - systemd unit creation,
if any; - `ExecStartPre`, `ExecStart`, `ExecStopPost`, `OnFailure`,
restart/retry behavior; - Ledger writer call path and `LedgerDegraded`
handling; - actual PIDFD/systemd binding design and callers.

For every relevant symbol classify: defined / imported / actually called
/ data producer / data consumer. Record exact file, line range, branch,
HEAD, status and hashes. Do not infer production use from tests or
imports.

### B. Existing D6.5/D6.6 documentary sources

The prior V3 report says relevant D6.5/D6.6 documents exist outside the
V3 repository (historically referenced under `/tmp/Project`) and were
not inspected in that report.

Inspect only the exact D6.5/D6.6 documents relevant to: - `SCM_PIDFD` →
`GetUnitByPIDFD` → cgroup cross-check → PIDFD revalidation; - the
pre-start helper / actual InvocationID binding; - any accepted
launch/activation sequence.

If exact documents cannot be located without broad search, report them
as unavailable and stop. Do not sweep unrelated V2 material. Treat
older/shared-runtime material as historical design input, not V3
authority.

## 5. Required event-order analysis

Compare the following:

**Candidate order A** 1. Create durable attempt reference and reserve
UID lease. 2. Activate the distinct systemd unit. 3. Short-lived
`ExecStartPre` helper obtains PIDFD and resolves actual
unit/InvocationID via `GetUnitByPIDFD`. 4. cgroup and expected-unit
checks. 5. independent E2 scan and durable terminal evidence. 6. trusted
writer appends Access Ledger launch record using actual
unit/InvocationID. 7. systemd proceeds to worker `ExecStart`.

**Candidate order B** 1. Append Access Ledger launch record. 2. Activate
systemd unit.

Determine whether B can possibly contain the actual systemd-assigned
InvocationID without caller-supplied or invented values. If not, say so
explicitly.

Do not treat the `$INVOCATION_ID` environment string alone as
authorization. It may be a consistency check; actual identity must be
resolved from PIDFD through systemd.

## 6. Required durable non-reuse analysis

The owner accepted globally non-reused per-attempt unit identity. The
Ledger uniqueness check occurs at append. If activation precedes append,
analyze the crash window:

`unit activated → actual InvocationID known → crash before Ledger append`.

Determine whether the already proposed `launch_attempt_ref` can be
durably persisted as part of the existing UID-pool lease reservation
before activation, and whether that existing authority can guarantee
permanent non-reuse. Do not create a new journal/table/registry.

If no existing durable source can guarantee non-reuse, report the exact
missing contract. Do not claim random UUID generation alone is a strict
durable guarantee unless the accepted uniqueness semantics explicitly
allow probabilistic uniqueness.

## 7. Required systemd mechanism comparison

Compare only source-supported possibilities: - static per-attempt unit
name; - transient per-attempt unit with explicit name; - template
instance (expected to conflict with current `_UNIT` because of `@`).

For transient units, distinguish systemd's runtime uniqueness/lifetime
from the project's permanent historical non-reuse requirement. For
static units, identify the need for durable file/name management and
cleanup without reuse. Do not recommend a candidate unless the full
identity and crash guarantees are supported.

## 8. Required failure/recovery analysis

For: - `ExecStartPre` failure before Ledger append; - Ledger append
committed then worker `ExecStart` fails; - uncertain/degraded append; -
coordinator crash before append; - coordinator crash after append but
before worker start; - host restart; - systemd restart/retry; -
concurrent launch attempts.

Identify exact evidence, owner and callback. `ExecStopPost=` may be
examined as a systemd failure hook, but do not assume it solves host
crash recovery or is already an authorized Ledger close caller.

## 9. Output format

Return: 1. identity/scope and exact source hashes; 2. source/caller
matrix; 3. official documentation facts vs V3 source facts vs owner
decisions vs inference; 4. event-order comparison; 5. durable attempt
identity/non-reuse analysis; 6. static/transient/template comparison; 7.
failure/recovery matrix; 8. one verdict; 9. exact remaining owner
decisions and technical gates; 10. explicit confirmation of prohibited
actions not performed.

Verdicts: -
`PRE-START ORDER SUPPORTED — DURABLE ATTEMPT IDENTITY PROVEN` -
`ORDER SUPPORTED — DURABLE ATTEMPT IDENTITY OPEN` -
`NO ORDER PROVEN — SOURCE/DESIGN INCOMPLETE` -
`SOURCE SCOPE INSUFFICIENT`

## 10. Prohibited actions

No tests, application execution, DB, `/proc`, systemd manager/runtime,
service status, host inventory, permissions, file writes,
implementation, production action, staging, commit or push. Do not
modify the Ledger regex or schema. Do not claim Lab behavior from
upstream documentation alone. Do not mark any gate approved.


## 11. Owner decision update and narrowed execution scope

`HD-E2-D04-ORDER-04` is now ACCEPTED — OPTION A. Do not reopen or relitigate the accepted ordering unless new source evidence directly falsifies a required premise. The accepted order is systemd activation → pre-start actual PIDFD/InvocationID attestation → independent E2 → Ledger append → worker `ExecStart=`.

The primary question for this review is now: **does an existing V3-owned durable authority reserve a unique attempt identity and corresponding unit name before activation, such that the identity/name can never be reused after a crash before Ledger append?**

Inspect only the relevant V3 source/docs and actual callers. Determine whether `launch_attempt_ref` and/or the UID-pool lease record already provide: (a) a real producer; (b) durable write-before-activation ordering; (c) global uniqueness/non-reuse scope; (d) crash/restart recovery; (e) deterministic, Ledger-compatible unit-name mapping; and (f) safe reconciliation when activation occurs but Ledger append does not. Do not propose a second registry/journal. If no existing authority proves the invariant, report the gap without inventing a new abstraction.

Also establish from source/docs (not runtime) the minimum required systemd version/API contract for `GetUnitByPIDFD()` and identify what remains unprovable without separately authorized Lab runtime inspection. Re-evaluate static/transient/template only insofar as the already accepted ordering and existing Ledger `_UNIT` contract require; do not select a mechanism.

Return a bounded source/caller/evidence matrix, explicit crash-window state machine, one verdict, and exact unresolved owner/technical gates. No tests, application execution, DB, `/proc`, systemd manager/runtime, host inventory, permissions, writes, implementation, production, staging, commit or push. Preserve all prior evidence and historical documents.
