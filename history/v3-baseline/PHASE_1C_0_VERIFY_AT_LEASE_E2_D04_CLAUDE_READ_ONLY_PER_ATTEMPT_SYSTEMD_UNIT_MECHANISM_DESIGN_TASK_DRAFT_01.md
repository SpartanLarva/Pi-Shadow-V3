# Phase 1C-0 / E2-D04 --- Claude Read-Only Per-Attempt systemd Unit Mechanism Design Task (DRAFT 0.1)

**Task status:** PREPARED --- NOT EXECUTED.\
**Purpose:** produce a source-grounded technical design comparison for
the owner-accepted per-attempt worker-unit identity policy.\
**Authority:** owner accepted `HD-E2-D04-UNIT-IDENTITY-03`, Option A, on
2026-12-13. Every Access Ledger `launch` or `resume` attempt must use a
distinct, globally non-reused worker systemd unit identity.\
**Hard boundary:** static, template-instance and transient systemd
mechanisms are candidates to inspect, not preselected designs. This task
does not authorize implementation, tests, runtime, DB, `/proc`, systemd
manager inspection, permissions, production action, commit or push.

------------------------------------------------------------------------

## 1. Objective

Determine whether an existing V3 source/design artifact already supports
a safe per-attempt worker-unit lifecycle. If not, compare the candidate
systemd mechanisms at the design level and identify the minimum missing
contract.

The output must preserve these distinctions:

-   planned unit identity before activation;
-   actual systemd unit identity;
-   actual `InvocationID`;
-   Ledger `launch_id`;
-   worker process identity / PIDFD;
-   UID lease identity;
-   Access Ledger authorization principal `(unit, InvocationID)`.

Do not collapse these into one identifier.

## 2. Source-of-truth constraints

Treat the following as fixed inputs:

1.  The current Ledger source, as reported by prior source-only
    inspections, permanently/global-uniquely indexes `unit`, `launch_id`
    and `invocation_id` across launch/resume records. Close, lapse and
    expiry do not free those values; replay reconstructs the indexes.
2.  Owner accepted `RUNNING` to mean durable authorization/lease
    recorded, not proof that the worker has started. The lease clock
    begins at durable append and includes pre-start delay.
3.  One trusted V3 launch coordinator owns append → activation/start and
    coordinates failure/uncertain-outcome reconciliation.
4.  Owner accepted one distinct worker-unit identity per Ledger
    launch/resume attempt.
5.  The accepted per-attempt unit identity is not authentication. Actual
    systemd unit and InvocationID still require trusted attestation
    through the approved PIDFD/systemd binding chain.
6.  UID lease identity is an OS-isolation identity, not scientific
    authorization.
7.  E2 remains read-only and does not write or close the Access Ledger.
8.  Pre-start Ledger append remains NOT APPROVED. G0, G0-VAL-E2 and
    E2-D04 remain OPEN; D6.6b remains NOT APPROVED.

If source evidence conflicts with these constraints, report the
conflict. Do not silently reinterpret or alter them.

## 3. Permitted inspection scope

Read-only inspection of the V3 repository source and documentation
relevant to:

-   worker launcher / coordinator design;
-   systemd unit definitions or templates;
-   transient-unit creation code or design;
-   `ExecStartPre` / pre-start gate candidates;
-   actual unit and InvocationID acquisition;
-   PIDFD handoff and systemd resolution;
-   restart, retry, resume and failure recovery;
-   Ledger writer call path and current identity fields.

Search only as needed to identify the relevant source files and callers.
Record repository path, branch, HEAD, `git status --short` and file
hashes for every source file materially relied upon.

Do not inspect or execute runtime state. Do not read DB, `/proc`,
systemd manager state, service status, host inventory or permissions. Do
not run tests, benchmarks, application code or shell scripts from the
repository. Do not write, extract archives to disk, stage, commit or
push.

If a relevant source artifact is outside the accessible V3 repository
scope, state that explicitly rather than assuming it does not exist.

## 4. Candidate mechanisms to compare

Compare only to the extent supported by the actual V3 source/design and
authoritative systemd documentation available to the executor:

### A. Static unit with generated unique name

Assess whether a distinct static unit name per attempt is compatible
with the repository's naming/management model, and what lifecycle
cleanup or non-reuse guarantees would be required.

### B. Template-instance unit

Assess whether a template instance can provide a fresh per-attempt unit
name and stable mapping to the Ledger attempt, including
escaping/identity constraints and restart behavior.

### C. Transient unit

Assess whether transient unit creation can provide a fresh per-attempt
unit identity, how the trusted coordinator would obtain the actual
unit/InvocationID, and what durable lifecycle/recovery semantics would
be required.

Do not recommend a candidate merely because systemd supports it in
general. It must fit the actual V3 source/design and preserve the
accepted identity/authorization boundaries.

## 5. Required traces

For every candidate considered viable, trace:

`launch request → fresh planned unit identity → trusted systemd creation/activation → actual unit + InvocationID attestation → E2 terminal evidence gate → Access Ledger append → worker ExecStart → broker peer validation`

The exact order may differ only if source/design evidence justifies it
and E2-before-worker-start and trusted identity attestation remain
satisfied.

Explicitly answer:

1.  Who generates the planned unit name, and how is global non-reuse
    guaranteed across process/host crashes and concurrent launchers?
2.  At what point does the coordinator obtain the actual systemd unit
    identity?
3.  How is actual `InvocationID` derived from trusted systemd evidence,
    not supplied by the caller?
4.  How is a pre-start unit activation represented before the worker
    process exists?
5.  Does `ExecStartPre` run with the credentials/capabilities and
    filesystem view required to append to the Ledger? If not known
    without runtime inspection, mark it OPEN; do not assume.
6.  What happens when append succeeds but activation or worker
    `ExecStart` fails?
7.  What happens when append outcome is uncertain or `LedgerDegraded` is
    returned?
8.  How do systemd restart/retry semantics map to a new Ledger attempt
    and a new unit identity?
9.  How are `close(aborted)` and `resume` triggered and reconciled after
    process or host interruption?
10. How are duplicate/concurrent starts prevented without relying on
    cooperative `flock` as authorization?
11. Does the design preserve direct worker-to-broker connection and the
    accepted `(unit, InvocationID)` principal?
12. Does it preserve per-invocation FD isolation requirements without
    assuming UID separation alone is sufficient?

## 6. Required output structure

Return a concise but evidence-rich report:

1.  **Identity:** timestamp, repository, branch, HEAD, status, inspected
    paths and file hashes.
2.  **Existing design/callers:** exact definitions and callers;
    distinguish defined/imported/called/producer/consumer.
3.  **Candidate comparison:** static vs template-instance vs transient,
    with source evidence and explicit unknowns.
4.  **Lifecycle traces:** launch, successful start, pre-start failure,
    post-append failure, uncertain append, restart, resume, concurrent
    launch.
5.  **Contract gaps:** only demonstrated missing decisions/behaviors; do
    not propose new tables or abstractions unless unavoidable and
    proven.
6.  **Recommendation:** one candidate only if the evidence supports it;
    otherwise return `NO CANDIDATE PROVEN`.
7.  **Open gates:** exact evidence needed to close each.
8.  **Safety confirmation:** list what was not executed or modified.

Use exact line references and small relevant excerpts. Separate: -
source fact; - accepted owner decision; - existing documentation; - test
assertion (tests are not to be run); - inference; - unresolved unknown.

## 7. Verdict --- choose exactly one

-   `EXISTING PER-ATTEMPT SYSTEMD DESIGN PROVEN`
-   `ONE CANDIDATE DESIGN SUPPORTED — NOT YET IMPLEMENTED`
-   `NO CANDIDATE PROVEN — DESIGN CONTRACT INCOMPLETE`
-   `SOURCE SCOPE INSUFFICIENT`

A candidate may be called "supported" only if it preserves global
per-attempt unit non-reuse, trusted actual unit/InvocationID
attestation, E2-before-worker-start, coordinator-owned failure
reconciliation and all existing authorization boundaries.

## 8. Prohibited conclusions/actions

-   Do not relax Ledger uniqueness.
-   Do not infer the design from test fixture names.
-   Do not treat caller-supplied `unit` or `invocation_id` strings as
    attestation.
-   Do not claim `RUNNING` means worker started.
-   Do not treat `ExecStartPre` feasibility as proven without evidence.
-   Do not create a new Ledger, UID journal, naming registry or schema.
-   Do not implement, run tests, inspect runtime, change permissions,
    touch DB, start/stop services, or perform production actions.
-   Do not stage, commit or push.
-   Do not report `CLEAN` or repository-wide absence based on bounded
    search.

**Completion condition:** a source-grounded candidate comparison and
exact list of remaining gates. No implementation approval is implied.
