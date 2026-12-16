# Claude Read-only Review Task 0.1 — D-Bus Authorization, Pre-start Credentials and Ledger Writer Access

**Project:** Pi Shadow V3  
**Phase/thread:** Phase 1C-0 / D6.6b / G0 / E2-D04  
**Authorization:** owner explicitly agreed to this bounded read-only analysis on 2026-12-13.  
**Target repo:** `/home/lab/pishadow_v3`, branch `main`; prior reported HEAD `d0f4d1581f08df5c54cec14849de086327051f23` (re-check read-only before relying on it).  
**Lab systemd evidence:** owner reports systemd `259.5-0ubuntu3.4`; Manager `Version` matches; D-Bus introspection lists `GetUnitByPIDFD` (`h` → `osay`) and `GetUnitByInvocationID` (`ay` → `o`). Methods were not invoked.

## 1. Objective

Determine, using source/configuration evidence only and read-only inspection, whether the proposed pre-start identity-attestation and existing Ledger writer boundaries have a demonstrable authorization path. Do not design or implement a new mechanism.

## 2. Required questions

### A. systemd D-Bus authorization
1. Identify the actual authorization mechanism applied to `GetUnitByPIDFD` on this Lab systemd build (method annotations/introspection, systemd source/docs for this exact version, D-Bus policy and/or polkit integration as applicable).
2. Distinguish method visibility in introspection from authorization to invoke it.
3. Identify which principals/groups/policies are actually granted or denied access, with exact source/configuration evidence. If effective policy cannot be established read-only, mark OPEN; do not infer.
4. Check whether `GetUnitByInvocationID` has any relevant authorization distinction, without invoking either method.

### B. Actual pre-start execution context
1. Search the bounded V3 repo and relevant deployed systemd unit definitions for an actual coordinator/helper/worker unit or service.
2. If present, report exact `User=`, `Group=`, supplementary groups, `DynamicUser=`, `CapabilityBoundingSet=`, `AmbientCapabilities=`, `NoNewPrivileges=`, `PrivateUsers=`, namespace/filesystem restrictions, `ProtectSystem=`, `ReadWritePaths=`, `RestrictAddressFamilies=`, and relevant sandboxing settings. Include drop-ins and effective `systemctl cat/show` output only if available through read-only inspection.
3. If no actual helper/coordinator exists, state `NOT PRESENT / EFFECTIVE CREDENTIALS NOT ESTABLISHED`. Do not describe a proposed design as deployed reality.
4. Establish whether the intended short-lived `ExecStartPre` process could obtain/use a PIDFD and call the method from its actual context only from existing evidence; do not perform a test call.

### C. Access Ledger writer authorization
1. Trace actual production callers of `Ledger.append` / `_append_locked` for `launch` and `resume`. Distinguish import, definition, call site, producer and consumer.
2. Establish actual Ledger path and existing file/parent-directory owner, group, mode, ACL and relevant mount/namespace access controls from read-only evidence if available.
3. Identify who can write, replace, rename or recreate the Ledger and parent path. Distinguish cooperative `flock`/thread locking from OS-enforced authorization.
4. Determine whether workers or `v3-research` are actually prevented from writing. If not proven, mark OPEN.
5. Identify existing E2 evidence read path and its actual access controls, without opening unrelated datasets.

### D. Principal × operation matrix

Return a table for each actual/proposed principal and each operation:
- call `GetUnitByPIDFD`;
- resolve actual unit + InvocationID;
- read the matching E2 evidence;
- append Ledger launch/resume;
- write/replace Ledger file or parent directory;
- access broker directly under the accepted worker identity.

For every cell use one of: PROVEN ALLOWED, PROVEN DENIED, NOT PRESENT, NOT ESTABLISHED, or OPEN, with evidence. Do not fill gaps by design assumption.

## 3. Required failure and boundary notes

- Keep accepted event order: systemd activation → pre-start PIDFD/InvocationID attestation → independent E2 read-only gate → durable Ledger append → worker `ExecStart=`.
- Keep accepted identity scope: permanent non-reuse applies to durable Ledger launch/resume attempts; failed pre-append helper-only activation is outside permanent project identity history and must not reach worker `ExecStart=` or broker authorization.
- `$INVOCATION_ID` environment value is corroborating data only, not authorization.
- Do not use `SO_PEERCRED → pidfd_open(pid)` fallback.
- Do not turn the launch writer into UID allocator, E2 evaluator, cleanup/recovery agent or production approval gate.
- Do not change the Ledger schema or introduce another registry/journal.

## 4. Strict execution boundary

READ ONLY ONLY. Allowed: bounded `git` metadata/source reads, `grep`/`rg`, `sed`/`cat`, read-only `systemctl cat/show`, D-Bus policy/configuration file reads, and read-only `stat`/`getfacl`/mount metadata if needed and permitted. Record exact commands and outputs.

Forbidden: invoking `GetUnitByPIDFD` or `GetUnitByInvocationID`; `systemctl start/stop/restart/enable/disable/reset-failed`; creating or activating units; `systemd-run`; changing D-Bus/polkit policy; changing ownership/modes/ACLs/capabilities; editing files; DB writes; `/proc` inspection; tests; code execution of application paths; staging/commit/push; production actions. Do not broaden to V2 or unrelated host inventory.

If any read requires elevated access or crosses this boundary, stop and report the exact missing evidence. Do not ask for broader access inside this task.

## 5. Output format

1. Verdict: `AUTHORIZATION PATH PROVEN`, `PARTIALLY PROVEN`, or `NOT PROVEN`.
2. Exact HEAD and inspected file/config scope.
3. Findings A–D with paths, line numbers, command outputs and evidence class.
4. Principal × operation matrix.
5. Explicit unknowns and any read-only access limitation.
6. Whether the current contract can proceed to owner review without new architecture.
7. Minimal next evidence request, if any.
8. Confirmation that no prohibited action occurred.

Do not implement, propose a new architecture, claim runtime behavior from source alone, or mark any gate closed. Existing statuses remain E2-D04/G0-VAL-E2/G0 OPEN; D6.6b NOT APPROVED; pre-start Ledger append NOT APPROVED.
