# Phase 1C-0 — E2-D04 UID Namespace and Task-Credential Semantics Analysis — Adversarial Review (DRAFT 0.1)

**Status:** DOCUMENTARY ADVERSARIAL REVIEW — WORKING REVIEW NOTE — NOT APPROVED.  
**Target:** `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_NAMESPACE_AND_TASK_CREDENTIAL_SEMANTICS_ANALYSIS_DRAFT_01.md`  
**Target SHA-256:** `2f3fff67b48b9aed8b5543081a52118768bd033a0badcb82f6dd2126a65dd2a3` (recomputed locally after review; exact match to the reviewed target bytes).  
**Active thread:** Phase 1C-0 / D6.6b / G0 closure — E2-D04.  
**Review mode:** Adversarial source/technical review by ChatGPT; this is not an independent external reviewer sign-off.  
**Boundary:** Documentary review only. No Lab/DB/runtime inventory, implementation, executable test, permission change, production action, commit, or push.

---

## 1. Overall verdict

**PASS WITH MATERIAL FINDINGS.**

The target analysis has a sound central direction:

1. UID equality must not be inferred by comparing bare numeric values whose user-namespace coordinate frames are unknown or different.
2. Linux kernel credentials are per-task, while POSIX requires process threads to share credentials and NPTL normally coordinates credential-changing interfaces.
3. Task-level credential evidence is a defensible conservative evidence model, with task observations grouped under the corresponding thread-group identity.
4. Neither recommendation should be treated as an accepted E2 policy, final enumeration method, or Lab capability claim.

However, the analysis is not ready to be integrated into Per-Class Draft 0.12 without corrections. Two material findings affect the exact UID coordinate frame and the identity/grouping vocabulary. One additional technical clarification is recommended.

This review does not resolve E2-D04, E2-D03, E2-D11, HD-E2-07, or any other OPEN item. It does not appoint an acceptance authority or change any status.

## 2. Findings

### F-01 — MODERATE — `/proc/<pid>/status` UID coordinate frame is not explicitly modeled

**Target sections:** §§3.1–3.5, especially the required identity contract in §3.2 and the task evidence model in §4.3.

**Finding:** The target analysis correctly explains that `/proc/<pid>/uid_map` is interpreted relative to the process that opened that file, subject to the same-user-namespace qualification. But it does not explicitly identify the coordinate frame used for UID values emitted by `/proc/<pid>/status` and `/proc/<pid>/task/<tid>/status`.

In the Linux kernel proc status implementation, UID fields are rendered using `from_kuid_munged(user_ns, ...)`, where `user_ns` is obtained through `seq_user_ns(m)`. The current `seq_user_ns()` implementation returns `seq->file->f_cred->user_ns`. Thus, for the proc status seq-file path, the displayed UID values are mapped into the user namespace associated with the credentials captured for the opened file. This is not automatically the observed task's own user namespace, nor should it be described simply as the reader's current namespace at the later read time.

**Why it matters:** A consumer could incorrectly treat the numeric RUID/EUID/SUID fields in a task's status file as values expressed in `observed_task_user_namespace_ref`. If the observer opens proc files under a different user namespace, the values may be translated into the opener's user namespace. Comparing them using the wrong coordinate frame can produce a false match or false non-match.

**Required correction before integration:**
- Add an explicit logical reference for the user namespace used to render UID values in the opened proc status file (for example, `proc_status_rendering_user_namespace_ref` / `status_file_opener_user_namespace_ref`).
- Bind the UID tuple to the exact opened status file and its open-time credential context.
- Distinguish that rendering namespace from the observed task's credential `user_ns` and from the namespace in which the lease's `target_uid` is authoritative.
- Require the target UID to be translated into the status-value coordinate frame, or use another explicitly specified evidence source whose coordinate frame is proven. Do not silently assume these frames coincide.
- Preserve unmapped/overflow rendering as unresolved; `from_kuid_munged()` can return the configured overflow UID when no mapping exists, so a displayed sentinel-like number must not be treated as an ordinary identity match.

**Disposition:** MATERIAL; revise the analysis before using it as a basis for a Per-Class contract change. This finding does not invalidate the namespace-qualified comparison principle; it makes the coordinate-frame definition more exact.

### F-02 — MODERATE — “process group” is ambiguous and can be confused with Linux PGID

**Target sections:** §§4.2, 4.5, 5, and 6.

**Finding:** The analysis uses expressions such as “process-group candidate” and “process-group candidate grouping” to describe grouping task/thread observations under a process identity. Linux distinguishes:
- **thread group ID (TGID):** the identifier shared by threads in one process/thread group;
- **thread ID (TID / task PID):** the identifier of an individual task/thread;
- **process group ID (PGID):** a separate job-control grouping identifier.

The intended parent/grouping identity in the proposal is TGID/thread-group identity, not PGID/process-group identity.

**Why it matters:** A future implementer or reviewer could group task observations by PGID, which can include multiple processes and is not the required parent identity for a thread's credentials. That would corrupt candidate grouping and lineage.

**Required correction before integration:**
- Replace “process group” when used to mean the set of threads belonging to one process with “thread group” or “process/thread group”.
- Name the grouping identifier `TGID` (with the relevant PID namespace context); name individual task identity `TID`.
- Explicitly state that PGID is not the grouping key for this contract.

**Disposition:** MATERIAL terminology correction. No change to the proposed task-level evidence direction.

### F-03 — MINOR — Per-task user-namespace reference should not imply different user namespaces among threads in one thread group

**Target sections:** §§3.2 and 4.2–4.3.

**Finding:** The analysis lists `observed_task_user_namespace_ref` as a per-task identity fact. This is safe as a traceability field if repeated, but it may imply that threads in one thread group can ordinarily have different user namespaces.

The Linux `setns()` user-namespace installation path rejects the operation when the caller is not the only thread in its thread group (`thread_group_empty(current)` check). This supports the kernel invariant that tasks sharing a thread group share a user namespace for this transition model. The analysis should not suggest that per-thread UID credential divergence also implies per-thread user-namespace divergence.

**Recommended clarification:** Record the user namespace at thread-group/process identity level (or repeat the same reference on task records only as a consistency check). Keep RUID/EUID/SUID as per-task credential evidence. State that per-task namespace identity is checked for consistency, not presumed independently variable within one thread group.

**Disposition:** MINOR clarification; does not block the central recommendation if the model is made explicit.

## 3. Confirmed technical points

### 3.1 UID namespace mapping

The Linux `user_namespaces(7)` documentation states that `uid_map` maps IDs from the target process's user namespace into the namespace of the process that opened the mapping file, with a special interpretation when both processes are in the same user namespace. It also states that UID values returned by relevant system calls are mapped into the caller's user namespace. Therefore, the target analysis is correct to reject unqualified comparison of raw numeric UID values and to require explicit mapping endpoints and reader context.

The kernel's `from_kuid_munged()` helper returns the configured overflow UID when the kernel UID has no mapping into the requested user namespace. Therefore, a user-space observer relying on rendered proc status values must preserve whether a value may be an overflow representation; it cannot safely treat every displayed integer as a unique mapped UID.

### 3.2 Per-task credentials and NPTL

`credentials(7)` and `nptl(7)` explicitly distinguish POSIX's shared-thread credential requirement from Linux's per-thread kernel credential storage. NPTL wraps credential-changing interfaces and coordinates changes across threads. The kernel credentials documentation describes credentials as attached to each task through its `task_struct` credential pointer.

This supports task-level credential evidence as a conservative representation. It does not prove that every process in a target host uses NPTL, that every change follows the NPTL wrappers, or that a multi-thread credential transition is observed atomically.

### 3.3 `/proc` status and task identity

The kernel `/proc` documentation exposes `Tgid` and `Pid` as distinct status fields and documents per-process `/proc` entries. The proc status implementation obtains the credentials of the task being rendered and emits UID fields after mapping them into the seq-file's user namespace. The task status path therefore needs both task identity and the file's UID-rendering coordinate frame.

## 4. Scope and policy checks

The target analysis remains within the intended E2-D04 boundary provided the findings above are corrected:

- It does not select a concrete Lab command, API, privilege, or implementation.
- It does not claim host-wide `/proc` visibility or an atomic snapshot.
- It does not introduce FSUID into the E2 target-match rule; canonical E2 requires RUID/EUID/SUID. The additional FSUID field visible in Linux proc status must not silently expand that rule.
- It does not turn a task-level UID match into `RESIDUAL_FOUND`; E2-D10 attribution and role assessment remain separate.
- It does not define overall-result precedence or a tie-break for multiple non-clean conditions.
- It does not define persistence, retention, lifecycle ownership, or downstream action.
- It does not change any Human Decision Sheet field or OPEN status.

## 5. Minimal revision required

Revise the target analysis as Draft 0.2 with only these bounded changes:

1. Add the proc status UID rendering namespace and file-open credential context to Dependency A.
2. Clarify that target UID and observed RUID/EUID/SUID must be represented in a demonstrably common coordinate frame, with overflow/unmapped values remaining unresolved.
3. Replace process-group terminology with thread-group/TGID terminology wherever the text means threads belonging to one process; explicitly distinguish PGID.
4. Clarify that task-level credential values are per-task, while the user namespace is a thread-group-consistent context under the relevant Linux kernel constraints.
5. Update the external reference list to include the kernel seq_file definition of `seq_user_ns()` and the proc status UID rendering path.
6. Preserve all OPEN statuses, authority boundaries, and the prohibition on Lab execution/inventory.

Do not change the owner decision questions into accepted choices. Do not update Per-Class Draft 0.12 until the revised analysis has been reviewed and the owner has decided the semantic choices that require owner authority.

## 6. Review disposition

| Item | Result |
|---|---|
| Namespace-qualified UID comparison principle | SUPPORTED, with F-01 correction required |
| Task-level credential evidence principle | SUPPORTED |
| Process/thread-group grouping | SUPPORTED, with F-02 terminology correction required |
| Per-task user namespace as independent variable | NOT ESTABLISHED; clarify per F-03 |
| Ready to integrate into Per-Class Draft 0.12 | NO — revise analysis first |
| E2-D04 status | OPEN |
| E2-D03 / E2-D11 | OPEN |
| HD-E2-07 reviewer/acceptance authority | OPEN |
| G0-VAL-E2 / G0 | OPEN |
| D6.6b | NOT APPROVED |

**Conclusion:** Draft 0.1 has the correct high-level direction but is not yet a safe integration basis. The minimum next action is a narrowly scoped Draft 0.2 correcting the proc-status UID coordinate frame and TGID terminology, while preserving the task-level evidence recommendation and all OPEN boundaries. This review is a ChatGPT adversarial review, not independent technical acceptance or human approval.

## 7. External technical references

1. Linux man-pages, `user_namespaces(7)`: https://man7.org/linux/man-pages/man7/user_namespaces.7.html
2. Linux man-pages, `credentials(7)`: https://man7.org/linux/man-pages/man7/credentials.7.html
3. Linux man-pages, `nptl(7)`: https://man7.org/linux/man-pages/man7/nptl.7.html
4. Linux kernel documentation, “Credentials in Linux”: https://docs.kernel.org/security/credentials.html
5. Linux kernel documentation, “The /proc Filesystem”: https://docs.kernel.org/filesystems/proc.html
6. Linux kernel `fs/proc/array.c` status rendering (`from_kuid_munged(user_ns, cred->uid/euid/suid)`): https://github.com/torvalds/linux/blob/master/fs/proc/array.c
7. Linux kernel `include/linux/seq_file.h`, `seq_user_ns()` (`seq->file->f_cred->user_ns`): https://github.com/torvalds/linux/blob/master/include/linux/seq_file.h
8. Linux kernel user namespace installation constraints (thread-group check): https://kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux-stable/+/refs/tags/v5.15.49/kernel/user_namespace.c
