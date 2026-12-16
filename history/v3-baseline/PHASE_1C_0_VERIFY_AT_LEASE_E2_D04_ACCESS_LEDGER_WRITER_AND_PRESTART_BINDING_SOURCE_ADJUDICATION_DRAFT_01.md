# Phase 1C-0 / E2-D04 --- Access Ledger Writer and Pre-Start Binding Source Adjudication (DRAFT 0.1)

**Статус:** SOURCE-REPORT ADJUDICATION --- DOCUMENTARY ONLY; NOT
TECHNICAL APPROVAL.\
**Evidence basis:** owner-provided Claude source-only report,
2026-12-13T10:13Z.\
**Report file:** `Pasted markdown(20261213-101611).md`\
**Report SHA-256:**
`446cf55e643c0667102ec9ded1d40506d083ee688eb38b4fdb7c78881ad36084`\
**Verdict:** **PARTIAL LIBRARY CAPABILITY ONLY**.

## 1. Executive adjudication

The report establishes reusable Access Ledger library capability in the
searched V3 source scope, but it does **not** establish a production
launch-writer path, systemd invocation attestation, UID-pool producer,
E2 implementation, or broker authorization consumer.

The prior proposal to reuse `ledger_v3.py` and `ledger_store.py` through
one V3-owned trusted pre-start writer remains the minimum candidate. It
is not yet an implemented or source-proven production path.

This adjudication relies on the owner-provided report. ChatGPT has not
independently accessed the Lab repository, host, DB, `/proc`, systemd
manager, or runtime.

## 2. What is proven by the report

### 2.1 Reusable library path

The report traces:

`Ledger.append` → `_locked` / `flock` → `_append_locked` →
`ledger_v3.prepare` → `_prep_launch` → envelope / intent marker /
write + fsync / `apply()` / marker resolution.

`_prep_launch` is a pure transition preparation function; persistence is
performed through `Ledger.append` and `_append_locked`. The read-side
functions `find_launch(st, unit, invocation_id, now)` and
`resolve_claim` exist, but their production broker consumer does not.

### 2.2 Caller status

The searched V3 scope reports: - no production callers for
`_prep_launch`, `prepare`, `Ledger.append`, `find_launch`, or
`resolve_claim`; - test callers exist; - `measure_ledger_v3.py` is a
measurement tool, not a production launcher; - no non-test
`ledger_store` / `ledger_v3` use was found outside the library files in
the searched scope.

This is a scoped negative finding, not a claim about code outside the
searched tree or excluded directories.

### 2.3 Repository/provenance status

The report identifies branch `main`, but `rev-parse` did not yield a
reread HEAD commit. The report states one modified tracked file and 19
untracked paths. Crucially, `data_contract/ledger_v3.py` and
`ledger_store.py` are untracked and are not committed in the reported
repository state. Therefore: - the library files exist in the inspected
working tree; - they are not established as part of a committed
repository baseline; - their presence is not evidence of deployment or
runtime use; - no commit, push, cleanup, or status mutation is
authorized by this adjudication.

The report supplies abbreviated source hashes only; this document does
not expand or independently verify them.

## 3. Material gaps and findings

### F-01 --- No production writer or caller

**Finding:** The library has a reusable append path, but no production
caller, launcher entry point, or broker consumer is present in the
searched scope.

**Impact:** There is no current end-to-end authorization path from
experiment request to persisted launch authorization to broker
enforcement.

**Disposition:** Reuse the library as a candidate; do not create a
second Ledger or duplicate `_prep_launch`. A single trusted V3-owned
caller remains to be designed.

### F-02 --- Invocation fields are caller-supplied, not attested

**Finding:** `unit` and `invocation_id` are passed as strings by the
caller. The report found no `INVOCATION_ID` / `InvocationID` source, no
PIDFD helper, and no `GetUnitByPIDFD` client in the searched source.

**Impact:** `find_launch` can resolve a record by the supplied values,
but the inspected code does not prove that those values identify the
actual systemd unit invocation. The phrase "OS-attested" in
documentation is not implementation evidence.

**Disposition:** The pre-start proposal remains unproven until the exact
actual-invocation acquisition and verification path is specified and
separately validated.

### F-03 --- UID lease and E2 evidence have no Access Ledger lineage

**Finding:** The launch record key set contains `type`, `id`,
`launch_id`, `invocation_id`, `unit`, and `lease_expires_utc`. It
contains no target UID, UID lease reference, or E2 result reference. The
report found no UID allocator, pool journal, target UID producer, or E2
module in the searched V3 scope.

**Impact:** The selected per-invocation worker UID cannot currently be
traced through the launch record to the exact launch attempt. Nor is
there a persisted link to the E2 observation that allowed the launch to
proceed.

**Disposition:** Do not silently add fields or move authority between
stores. A documentary contract must decide the minimum cross-reference
needed to bind the separate authorities: - UID-pool journal remains
authoritative for OS UID allocation/lifecycle; - Access Ledger remains
authoritative for scientific authorization/exclusivity; - E2 remains
read-only evidence; - references may link these records, but no second
source of truth may be introduced.

### F-04 --- "Single writer" is cooperative serialization, not writer authorization

**Finding:** Thread locking and `flock(LOCK_EX)` serialize cooperative
writers. `_sync` rereads external changes. The report states there is no
UID/process authorization check. File mode `0o600` is applied at
creation; the inspected source does not establish owner/directory policy
for an existing file or prevent another process with write access from
opening it.

**Impact:** The library's "single logical writer" property is not, by
itself, an OS-enforced trusted-writer boundary. Chain detection/degraded
state detects some non-cooperative changes; it does not prevent an
unauthorized process that can write the file.

**Disposition:** The trusted writer identity, ledger file owner, parent
directory owner/mode, open policy, and permitted writer set must be
specified before production use. Do not claim `flock` is an
authorization mechanism.

### F-05 --- Pre-start systemd integration is absent

**Finding:** The only unit reported in the repository is the
exchangeinfo service (`User=lab`). No experiment unit template,
`ExecStartPre`, `DynamicUser`, transient unit, PIDFD helper,
`SCM_PIDFD`, `GetUnitByPIDFD` client, or `InvocationID` handling was
found.

**Impact:** `ExecStartPre=!` is not present in the source and its
effective credentials/capabilities, InvocationID binding, and actual
ordering have not been established on Lab.

**Disposition:** Keep the systemd pre-start gate as a candidate only. No
runtime guarantee is inferred from public systemd documentation or from
absence/presence of source patterns.

### F-06 --- E2 and broker enforcement are not implemented in the searched scope

**Finding:** The report found no E2 service/module and no broker
request-to-`find_launch` path. It found no UID producer or target UID
field.

**Impact:** The complete chain --- durable UID reservation → pre-start
E2 → Access Ledger authorization → worker start → per-message broker
identity verification --- is not established by source.

**Disposition:** Do not call the current system "fail-closed" or
"broker-enforced" based on the library alone.

### F-07 --- Launch failure after append has no demonstrated compensating caller

**Finding:** A successful launch append creates a `RUNNING` launch
lease. If the unit fails after append but before worker start, the
report identifies lease expiry or `close(outcome=aborted)` as possible
transitions, but no production caller for close/recovery was found.

**Impact:** A failed pre-start/ExecStart sequence can leave stale
authorization state until expiry or manual/operator action. The exact
timing and recovery owner are not implemented in the searched scope.

**Disposition:** The writer contract must specify append timing,
`ExecStart` failure handling, abort closure/recovery authority, and stop
conditions before runtime work.

## 4. Failure and durability observations

The report describes: - inability to durably create the write-ahead
marker: append does not start and the handle becomes degraded; -
write/fsync failure: rollback is attempted, the handle becomes degraded,
and the marker remains for operator recovery; - successful append with
failed marker removal: the envelope is returned but the handle becomes
degraded; - degraded ledger: subsequent appends are refused; -
`recover_uncertain()` is an operator recovery path, not an automatic
worker action.

These are library-level behaviors in the inspected source, not proof of
correct end-to-end launch recovery.

## 5. Documentation/source conflict

The report identifies a conflict: - Phase 1A documentation describes
`SO_PEERCRED → PID → cgroup`; - later D6.5/D6.6 project history selects
per-message `SCM_PIDFD` → systemd unit/InvocationID → cgroup cross-check
and rejects `SO_PEERCRED → pidfd_open(pid)` as a PID-reuse fallback.

The later accepted design history remains the intended contract. The
source report does not find the later broker implementation. This is a
document-to-source implementation gap, not grounds to revert the
accepted design or to claim it exists in code.

## 6. Minimum next step

Prepare one narrow **documentary integration contract** for a single
V3-owned pre-start launch writer, reusing the existing pure transition
and append-only store. It must resolve, without implementation:

1.  trusted writer identity and OS-enforced file/directory access
    boundary;
2.  exact source of actual systemd `unit + InvocationID` available to
    the pre-start helper;
3.  how the planned launch attempt is joined to the actual invocation
    without trusting caller-supplied identity strings;
4.  minimum cross-reference between UID-pool lease, E2 evidence, and
    Access Ledger launch record, while preserving the separate
    authorities;
5.  ordering: durable UID reservation → E2 completion → Ledger launch
    authorization → worker `ExecStart`;
6.  behavior for Ledger degraded/uncertain state and `ExecStart` failure
    after a successful append;
7.  broker's actual per-message PIDFD/systemd/cgroup verification
    contract, while keeping the worker as direct broker client.

Do not create a new Ledger, duplicate the UID-pool journal, add a proxy,
or implement the writer as part of this step.

Only after the documentary contract is reviewed should a separate,
explicitly authorized read-only Lab runtime verification be prepared for
systemd `ExecStartPre=!`, effective credentials/capabilities,
InvocationID acquisition, PIDFD/systemd APIs, and cgroup binding.

## 7. Scope limitations

The report excludes `protocols/results/`, archives, V2, host inventory,
DB, `/proc`, systemd runtime, service state, tests, and application
execution. Pattern searches cannot exclude dynamic dispatch or code
outside the searched directories. ChatGPT has not independently verified
the Lab repository or runtime.

## 8. Status preservation

-   HD-E2-09: ACCEPTED by owner; unchanged.
-   HD-E2-01...08: OPEN.
-   E2-D04, E2-D03, E2-D11: OPEN.
-   G0-VAL-E2 and G0: OPEN.
-   D6.6b: NOT APPROVED.
-   Per-Class Draft 0.12: unchanged / NOT APPROVED.
-   No implementation, tests, DB/runtime/host inventory, permissions,
    production action, commit, or push.

## 9. Evidence provenance

All source-specific findings above derive from the owner-provided Claude
report, not independent ChatGPT source access. The report's exact line
references are preserved in the source file
`Pasted markdown(20261213-101611).md`; its SHA-256 is
`446cf55e643c0667102ec9ded1d40506d083ee688eb38b4fdb7c78881ad36084`.
