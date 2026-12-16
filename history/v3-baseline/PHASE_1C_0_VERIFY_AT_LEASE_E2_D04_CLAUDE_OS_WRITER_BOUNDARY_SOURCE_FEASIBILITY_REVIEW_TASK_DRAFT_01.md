# Claude Task --- Access Ledger OS Writer Boundary: Source-Only Feasibility Review (DRAFT 0.1)

**Project:** Pi Shadow V3  
**Active thread:** Phase 1C-0 / D6.6b / G0 closure; E2-D04 Access Ledger launch-writer integration  
**Authority:** owner accepted the OS-level sole-writer requirement. This task authorizes only the bounded source-only review below. It does not authorize implementation, host/runtime inspection, tests, DB access, permissions, production, commit or push.

## 1. Objective

Determine whether the existing V3 Access Ledger store and repository structure can support the accepted OS-enforced writer boundary without creating a parallel Ledger, journal, registry, proxy, or changing the Ledger schema.

Accepted requirement:
- only the trusted V3 coordinator may perform the narrowly required Ledger append/commit mutations;
- workers, `v3-research`, and all other untrusted processes must be denied direct write, truncate, create-replacement, rename-over, unlink/recreate, and parent-directory mutation;
- privileged system administration is a separate trusted boundary.

Do not choose a service UID/GID, account, Ledger path, owner/group/mode/ACL, capability set, systemd unit mechanism, or sandbox configuration.

## 2. Required source-only inspection

Inspect only the current V3 repository source and checked-in service/configuration definitions available in the repository. Record branch, HEAD, timestamp, exact files inspected, and bounded search scope.

### A. Ledger write path

Trace the real call chain from public append API to durable completion. Identify exact operations and ordering, including as applicable:
- opening existing file and flags;
- append/write/truncate behavior;
- temporary or replacement file creation;
- `rename`/atomic replacement;
- unlink/cleanup;
- fsync of file and parent directory;
- write-ahead marker creation/resolution;
- lock files and `flock` usage;
- recovery/degraded-handle behavior.

For every operation, cite exact file/line and classify whether it mutates the Ledger file, its parent directory, a sidecar, or unrelated data. Do not infer operations from function names; follow actual calls.

### B. Callers and data flow

For each actual caller of `Ledger.append`, `_append_locked`, `prepare`, `apply`, and relevant recovery functions found in the inspected scope, classify:
- imported/defined;
- actually called;
- production caller vs test/tool/documentation caller;
- data producer vs consumer;
- effective call path and inputs.

An imported symbol is not evidence of a production caller. State exact search boundaries and avoid repository-wide absence claims if not proven.

### C. Path and configuration lineage

Determine whether the repository defines a configured production Ledger path, and trace its producer → consumer. Distinguish default/test paths from production configuration. Do not inspect host paths or host account/permission state.

### D. Writer-boundary feasibility

Using only established source facts, determine:
1. the minimum filesystem operations the trusted writer must be able to perform;
2. whether the current append/store protocol requires parent-directory write/rename rights;
3. whether the protocol can be constrained to a narrow coordinator-only mutation capability without changing schema or duplicating the Ledger;
4. which worker-facing code paths, inherited handles, sidecars or helper interfaces could expose mutation authority, if any are present in source;
5. what cannot be concluded until a real coordinator, worker and Ledger path exist on Lab.

You may present multiple bounded feasibility patterns, but do not select one or recommend specific identities/permissions. Separate source-proven facts from Linux/systemd general knowledge and design inference.

## 3. Explicit exclusions

Do NOT:
- SSH or inspect the Lab/production hosts;
- inspect `/etc`, `/proc`, D-Bus, polkit, systemd runtime state, users/groups, ACLs, mounts or effective permissions;
- invoke `systemctl`, systemd D-Bus methods, PIDFD APIs or activate units;
- access DBs or mutate runtime state;
- run tests, benchmarks, app code or helper scripts;
- edit files, generate code, change configuration/permissions, stage, commit or push;
- propose a new Ledger, journal, registry, proxy, general permission-management layer, or schema change without proving the current capability cannot satisfy the requirement.

If source review reveals that additional host evidence is essential, list it as a separate future evidence request; do not perform it.

## 4. Required report format

Return:
1. **Verdict:** `FEASIBILITY ESTABLISHED`, `PARTIALLY ESTABLISHED`, or `NOT ESTABLISHED`.
2. Repository identity and bounded inspection scope.
3. Ledger append/commit operation table with exact file:line evidence.
4. Caller matrix separating defined/imported/called/producer/consumer.
5. Configured path lineage or explicit `NOT FOUND IN INSPECTED SCOPE`.
6. Minimum writer filesystem capability derived from the actual source path.
7. Source-proven feasibility and blockers for OS-level sole-writer enforcement.
8. Facts requiring future Lab evidence, clearly separated from source facts.
9. Explicit confirmation that no excluded action was performed.
10. A minimal next evidence step; no implementation proposal unless separately requested.

## 5. Acceptance criteria

The report is useful only if it traces actual operations, not just class/function names; includes exact source locations; distinguishes production from test/tool callers; avoids unsupported absence claims; and preserves the accepted boundary without selecting identities or permissions.

The report must not claim that OS authorization is proven. Source feasibility is not effective host authorization. All gates remain unchanged.
