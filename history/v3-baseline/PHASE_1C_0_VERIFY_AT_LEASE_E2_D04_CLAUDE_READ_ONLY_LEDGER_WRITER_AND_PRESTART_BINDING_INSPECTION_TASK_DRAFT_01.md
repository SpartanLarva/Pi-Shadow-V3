# Phase 1C-0 — Claude Read-Only Inspection Task: Access Ledger Writer and systemd Pre-Start Binding (DRAFT 0.1)

**Task type:** BOUNDED SOURCE-ONLY READ-ONLY INSPECTION.  
**Repository:** `/home/lab/pishadow_v3` (previously reported branch `main`; re-check read-only).  
**Active thread:** E2-D04 / V3 per-invocation UID-pool worker, systemd `ExecStartPre=!` candidate, Access Ledger launch-writer integration.  
**Owner decision in force:** HD-E2-09 ACCEPTED.  
**Status:** HANDOFF PROPOSAL — NOT EXECUTED; no implementation or runtime authority.

## 1. Purpose

Establish whether the existing Phase 1B Access Ledger library can support the minimum V3-owned launch-writer path proposed for a systemd pre-start gate, and identify the exact source-level join from actual systemd invocation identity to the Access Ledger launch record.

The inspection must determine what exists today, not design around assumptions. It must distinguish:

- defined vs imported vs actually called;
- pure state-transition producer vs append-only I/O writer;
- test caller vs production caller;
- writer vs reader/consumer;
- planned launch-attempt reference vs actual systemd `(unit, InvocationID)`;
- Access Ledger scientific authorization vs UID-pool OS identity/lifecycle.

## 2. Scope — inspect only

1. `data_contract/ledger_v3.py`
   - `_prep_launch` exact signature, arguments, validation, state transition and output;
   - `find_launch` and `resolve_claim` exact signatures and read semantics;
   - all launch record fields, required fields and uniqueness constraints;
   - expiry, close, resume, aborted/failure and health/degraded behavior relevant to a pre-start failure.
2. `data_contract/ledger_store.py`
   - exact public/private read/write APIs;
   - how pure `ledger_v3` state transitions are composed with append-only I/O;
   - lock (`flock`), `fsync`, snapshot, recovery and corruption handling;
   - file path, parent directory and descriptor assumptions visible in source;
   - whether a single-writer rule is enforced by code or only assumed/documented.
3. All source call sites for the above APIs:
   - search all V3 source and tests for `_prep_launch`, launch record creation, store append/write functions, `find_launch`, `resolve_claim`;
   - classify each callsite as production, test, tool, dead/unreferenced, import-only or uncertain;
   - trace the real call chain from entry point to store write and from broker request to `find_launch`.
4. Launcher and systemd source artefacts within the repository:
   - search tracked source/config/templates for `ExecStartPre`, `ExecStart`, `User=`, `DynamicUser=`, transient unit construction, `StartTransientUnit`, `StartUnit`, `InvocationID`, `GetUnitByPIDFD`, `SCM_PIDFD`, `SO_PASSPIDFD`, and broker socket client calls;
   - identify whether any existing trusted launcher/preflight helper exists and who calls it;
   - identify any actual `v3-research` process role or references.
5. Existing V3 docs that define launch, UID pool, Access Ledger, broker identity, D6.5/D6.6/D6.6b, and current E2 requirements. Do not infer implementation from docs alone.

## 3. Exact questions to answer

### A. Access Ledger writer path

1. Is `_prep_launch` pure logic only, or is there any wrapper that calls it and persists the resulting state?
2. What exact function appends the launch record to `ledger_store`? Show the complete call chain and line ranges.
3. Does the existing store guarantee one writer, or only serialize cooperating writers with `flock`? Identify every process that can open the Ledger for write.
4. Is there any production caller today? If not, state exactly which library components are reusable and which production integration is missing.
5. Can the existing writer create the launch record after systemd has entered `activating` and assigned actual InvocationID, but before `ExecStart` starts the worker?
6. Does the record bind the exact unit, actual InvocationID, launch ID, experiment ID and expiry? Which fields are trusted inputs, and where are they obtained?
7. What happens if E2 passes but the Ledger append fails, partially writes, or the unit fails after the append but before worker start? Cite existing lifecycle behavior; do not invent cleanup semantics.

### B. systemd pre-start binding

1. Is there any source-level unit template or launcher construction path that could set `User=<leased UID>` for `ExecStart` and a bounded `ExecStartPre=!` helper?
2. Does the repository contain a helper that can obtain/pass an actual PIDFD reference for itself without relying on PID-only re-open or client-supplied identity?
3. Is there a source-level client for systemd `GetUnitByPIDFD`? If not, identify the exact missing integration; do not add one.
4. Can the pre-start helper call the existing Access Ledger writer with actual unit/InvocationID after E2 success, without becoming a broker data client?
5. Does any existing code treat `$INVOCATION_ID` or a caller-provided unit name as authoritative? Report all occurrences and actual consumers.
6. Is the E2 observer a separate service/module in the current source, or only a design requirement? Identify actual callers and interfaces.

### C. UID and authority separation

1. Is there a current UID allocator, pool journal, lease record, or target UID producer in the searched source scope?
2. Is the target UID carried unchanged through the UID-pool record, launcher/unit configuration, E2 input and broker-side validation? If absent, say so.
3. Are any UIDs shared with `v3-research`, broker service identity, system users or root? Source-only evidence only; do not inspect host accounts.
4. Is there any source path that conflates UID allocation with Access Ledger authorization?

## 4. Required report format

Return a concise evidence report with:

1. **Repository identity:** branch, HEAD commit, clean/dirty status (read-only).
2. **Call graph:** exact function/file/line chain for launch record producer → store writer → `find_launch` consumer → broker authorization path.
3. **Caller matrix:** each relevant symbol and all callers, separated into production/test/import-only/unreferenced/uncertain.
4. **Field lineage matrix:** experiment ID, launch ID, unit, InvocationID, target UID, UID lease reference, E2 result reference, expiry — producer, transformation, persistence, consumer, missing link.
5. **Pre-start feasibility:** which pieces already exist; which are absent; whether the `ExecStartPre=!` candidate can use existing components without a new source of truth.
6. **Single-writer and failure analysis:** exact lock/write/recovery behavior and what remains unspecified.
7. **Adversarial findings:** PID reuse, client-controlled identity, stale invocation, duplicate launch, partial append, E2 failure, ExecStart failure, UID mismatch, helper accidentally using broker data path.
8. **Verdict:** `SOURCE PATH EXISTS`, `PARTIAL LIBRARY CAPABILITY ONLY`, `NO PATH IN SEARCHED SCOPE`, or `UNRESOLVED`, with exact scope limitations.
9. **No code changes.** Include before/after `git status` only if a read-only status check can be done without side effects; do not alter files.

Every factual finding must include exact path and line range. If no match is found, state the search terms and searched directories. Do not say “no caller exists” beyond the inspected scope.

## 5. Hard execution boundary

Allowed:
- read-only `git status`, `git rev-parse`, `git branch`;
- `rg`, `grep`, `find`, `sed`, `nl`, `cat`, `sha256sum` on source/docs in scope;
- reading tracked source, tests and docs.

Forbidden:
- code/document changes, formatting, generated files, caches, bytecode, build outputs;
- running tests, application code, broker, launcher, systemd units or helper scripts;
- DB queries, registry/ledger writes, migrations, runtime or host inventory;
- `systemctl`, `/proc`, process inspection, account/group inventory, permissions changes;
- `sudo`, service starts/stops/restarts, `daemon-reload`, unit creation;
- inspecting protected `protocols/results/` or archives unless separately authorized;
- commit, push, checkout, reset, clean or any git mutation.

If a question requires runtime/host/DB evidence, stop and report the gap. Do not expand scope.

## 6. Current design constraints to preserve

- Worker runs under a per-invocation UID leased by the V3-owned UID pool.
- `v3-research` is optional launcher/control only if a concrete caller requires it; it is not the worker identity.
- Worker is the direct broker client; no proxy/data-forwarding process.
- Broker authorization principal is `(unit, InvocationID)`, obtained from actual per-message PIDFD/systemd evidence, with cgroup cross-check and PIDFD revalidation.
- Historical D6.5 design rejects `SO_PEERCRED → pidfd_open(pid)` as a PID-reuse fallback.
- UID-pool journal owns OS UID lifecycle; Access Ledger owns scientific authorization/exclusivity; no second Ledger/journal.
- E2 is read-only and must complete before the first task under the target UID starts; whole-visible `/proc`, no cgroup-only filtering.
- D6.6 FD recipient isolation remains OPEN; UID separation alone does not prove recipient isolation.
- Preserve all current OPEN/NOT APPROVED statuses; Per-Class Draft 0.12 is unchanged.

## 7. Expected outcome / stop condition

The output is a source-only evidence report, not a design approval. The immediate decision it supports is whether the next minimum step is:

- reuse the existing pure transition + append-only store through one V3-owned pre-start launch writer;
- identify a concrete missing library capability before considering any new abstraction; or
- stop because the required identity/writer chain cannot be established from source.

Do not implement the writer, add a unit, create an E2 service, change the broker or run runtime verification as part of this task. A later bounded read-only Lab runtime verification of `ExecStartPre=!`/PIDFD/InvocationID requires separate owner authorization.
