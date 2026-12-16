# Phase 1C-0 — E2-D04 UID Namespace and Task-Credential Semantics Analysis (DRAFT 0.4)

**Status:** TECHNICAL ANALYSIS — WORKING DOCUMENT — NOT APPROVED.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **E2-D04:** OPEN. **E2-D03:** OPEN. **E2-D11:** OPEN. **D6.6b:** NOT APPROVED.  
**Active thread:** Phase 1C-0 / D6.6b / G0 closure — E2-D04.  
**Purpose:** Carry the owner-accepted target-UID authority coordinate into the UID comparison analysis; incorporate the bounded V3 source-trace result; distinguish the future target-UID producer contract from current V3 implementation; retain the separate process-versus-thread/task credential evidence dependency.  
**Boundary:** Documentary technical analysis only. This is not a decision, accepted policy, implementation specification, executable test protocol, Lab inventory, runtime evidence, permission request, or execution authorization.

---

## 1. Executive conclusion

The two dependencies are distinct but interact at the comparison boundary:

1. **Target UID authority coordinate is owner-decided conditionally, but no current V3 producer/consumer chain was found in the searched scope.** The owner accepted the initial user namespace of the Linux kernel instance that owns the persistent UID pool as the authoritative coordinate for `target_uid` (2026-12-13). Claude's bounded source trace reports no UID allocator, UID pool record/journal, UID-bearing lease, launcher, E2 `target_uid` symbol, or caller in the searched V3 scope. The V3 Access Ledger lease is an experiment launch lease keyed by unit/invocation, not a UID lease. Consequently, allocator→pool→lease preservation is not merely unverified: the chain is not established in the searched V3 source. Observed proc-status values still require open-time rendering-context capture and an evidence-backed mapping into the owner-accepted comparison coordinate once a real target UID producer exists.
2. **Process-versus-thread/task semantics determines which credential-bearing kernel entities must be observed.** Linux maintains credentials per task/thread in the kernel. POSIX requires process threads to share credentials, and NPTL normally coordinates credential-changing calls across threads, but that user-space convention is not identical to the kernel's per-task representation.

The canonical E2 source specification requires checking the complete visible `/proc` and matching target UID against RUID/EUID/SUID, but does not itself implement a target-UID producer/consumer or choose the credential enumeration unit. Claude's source trace found no E2 `target_uid` caller in the searched V3 scope. The owner-level authority-coordinate choice is now recorded separately below. Per-Class Draft 0.12 correctly keeps both OPEN and blocks a no-finding/CLEAN conclusion when their applicability cannot be excluded using accepted rules and evidence.

**Current semantic position:** the target UID authority coordinate is **OWNER-ACCEPTED WITH CONDITION** as stated above. The common comparison coordinate is therefore the same initial user namespace of the UID-pool-owning kernel; this is the direct comparison frame for the target identity, not a second independently selected authority. The task/thread minimum evidence unit and thread-group/TGID grouping remain technical proposals, not owner-accepted semantics. No namespace scope, visibility baseline, implementation method, or final result aggregation is accepted here.

No claim is made about the current Lab observer, its privileges, its procfs mount, its namespace topology, or its actual visibility. The source-trace findings below are attributed to Claude's owner-provided report; ChatGPT has not independently inspected the Lab repository or recomputed the reported hashes.

## 2. Source baseline and authority

### 2.1 Pi Shadow source requirements

Canonical `PHASE_1C_0_VERIFY_AT_LEASE_E2_G0_DESIGN_SPEC_DRAFT_01.md` states:
- process checks cover the entire visible `/proc`, not merely the last principal's cgroup;
- target UID is compared with real UID, effective UID, or saved UID;
- required PID namespace/procfs views, snapshot/enumeration method, race handling, permission/visibility classification, and coverage boundary remain OPEN;
- the visible `/proc` is not automatically equivalent to all host namespaces or host-wide visibility.

Per-Class Contract Draft 0.12 §4 preserves these requirements and separates enumeration completeness from semantic/attribution certainty. Its §4.5 interim gate prohibits `COMPLETE_NO_FINDING` and CLEAN while a relevant UID namespace/mapping or process-versus-thread credential dependency is OPEN and its applicability is confirmed or cannot be established by accepted evidence/rule. §4.7 explicitly leaves both dependencies OPEN.

E2-D10 Attribution Proposal Draft 0.5 separately requires object/process identity, RUID/EUID/SUID, exact UID match, observation window, and identity/credential consistency to be considered for Process attribution. It does not define a universal threshold or resolve the E2-D04 semantics.

### 2.2 Authority boundary

This analysis may identify technically supported facts and recommend a design direction. It does not:
- change the owner-accepted target UID authority coordinate;
- assert that allocator→pool→lease lineage has been verified;
- accept process or task as the final E2 enumeration unit;
- set an attribution threshold or legitimate/system exemption;
- appoint a technical reviewer or acceptance authority;
- change any OPEN status or the Human Decision Sheet;
- define overall-result mapping/precedence or downstream action;
- authorize Lab inventory, code, tests, DB/runtime access, privileges, production, commit, or push.

---

### 2.3 Bounded V3 source-trace result (Claude report, 2026-12-13)

Claude reports a read-only source/docs inspection of `/home/lab/pishadow_v3`, branch `main`, at approximately 08:53Z–08:54Z. The report says `protocols/results/` and archives were excluded; V2, DB, runtime, `/proc`, service inventory and tests were not inspected.

Reported findings:
- No UID allocator was found in the searched V3 source. The reported search terms included `useradd`, `getpwnam`, `setuid`, `subuid`, `uid_map`, and `allocat*`; the only `allocate` match was an unrelated file-size comment in `data_contract/ledger_store.py:233`.
- No UID pool record/journal was found in `ledger_v3.py` or `access_policy.py`.
- `ledger_v3.py:43` reportedly defines launch keys as `{type, id, launch_id, invocation_id, unit, lease_expires_utc}`. `_prep_launch` at lines 275–305 creates an experiment launch lease and records `st.units[unit] = (exp_id, launch_id, invocation_id)`. This is not a UID lease.
- `find_launch` at lines 455–463 reportedly resolves by `(unit, invocation_id)`, with no UID/pool binding. The report identifies `find_launch` and `resolve_claim` callers only in tests, not a production caller in the searched repository.
- Phase 1A/1B documents reportedly exclude launcher and OS-user/unit provisioning; launcher is described as a later trusted phase.
- No E2 code or `target_uid` symbol/caller was found in the searched V3 scope.

**Adjudicated status:** `LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE`. This is not proof of absence from excluded archives/results, binaries, dynamic dispatch, other repositories or runtime. It is also not evidence that V2 is the source. The full bounded adjudication and limitations are recorded in `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_UID_SOURCE_TRACE_ADJUDICATION_DRAFT_01.md`.

This report changes the source-state description, not the owner decision or phase status. The initial-user-namespace coordinate remains a conditional future design decision; no concrete V3 UID-pool-owning component has been identified by this trace.

## 3. Dependency A — UID namespace and mapping

### 3.1 The semantic problem

A UID is a numeric identifier interpreted within a user-namespace mapping. The same integer in two different user namespaces is not, by itself, proof that the two values identify the same underlying user. Conversely, different numeric values in different namespaces may map to the same UID in a common ancestor namespace.

Linux user namespaces define UID mappings. `/proc/<pid>/uid_map` exposes mappings, but the interpretation of its mapped-to column depends on the relationship between the namespace of the process being inspected and the namespace of the process that opened the file. The mapping view is therefore reader-context-sensitive; it is not safe to treat a raw `uid_map` line as a universal host-global identity without establishing its coordinate frame.

**Additional proc-status coordinate-frame requirement.** The numeric RUID/EUID/SUID values emitted in `/proc/<pid>/status` and `/proc/<pid>/task/<tid>/status` must also be tied to the user-namespace coordinate frame used to render that opened status file. In the reviewed Linux kernel implementation, `task_state()` renders UID values through `from_kuid_munged(user_ns, ...)`, and `seq_user_ns(m)` obtains `user_ns` from `seq->file->f_cred->user_ns`. Accordingly, the displayed values are mapped into the user namespace associated with the credentials captured for the opened proc status file. This is not automatically the observed task's own user namespace, nor should it be inferred from the observer's later current credentials. The exact host kernel version and behavior remain unverified for Lab and must not be assumed.

Linux system calls that return UIDs return values mapped into the caller's user namespace. File ownership values returned by `stat()` are likewise presented relative to the caller's mappings. These rules demonstrate why a bare integer is not a complete target-UID reference.

### 3.2 Required identity contract

Before a numeric comparison can be accepted, the contract must identify:

| Required fact | Why it is needed | Status |
|---|---|---|
| `target_uid_value` | Future target identity value supplied by an explicitly identified allocator and carried by the E2 target contract | NOT PRESENT / NOT ESTABLISHED IN SEARCHED V3 SCOPE; no current V3 producer, UID-bearing lease or E2 consumer found |
| `target_uid_authority_namespace_ref` | Initial user namespace of the Linux kernel instance that owns the future authoritative UID allocator/pool | OWNER-ACCEPTED WITH CONDITION (2026-12-13); no concrete V3 pool-owning component identified in searched scope |
| `target_uid_pool_record_ref` | Future binding from the E2 target identity to an authoritative allocation record, if a pool is selected | NOT PRESENT / NOT ESTABLISHED IN SEARCHED V3 SCOPE; no UID pool record/journal found |
| `status_file_opener_user_namespace_ref` | Identifies the user namespace associated with the credentials captured when the proc status file was opened; this is the coordinate frame used to render its UID fields in the reviewed kernel implementation | OPEN |
| `observer_user_namespace_ref` | Records the observer context used when opening mapping/status files; do not assume it is interchangeable with the task namespace or a later current namespace | OPEN |
| `thread_group_user_namespace_ref` | Identifies the user namespace associated with the thread group; per-task namespace references, if repeated, are consistency checks rather than an assumption that threads in one group may vary independently | OPEN |
| `uid_mapping_evidence_ref` | Preserves mapping evidence and explicit source/destination namespace endpoints, including the reader context relevant to each opened `uid_map` | OPEN |
| `comparison_namespace_ref` | Names the common coordinate frame into which the target UID and status-rendered observed IDs are translated before equality comparison | OWNER-ACCEPTED DESIGN CONSEQUENCE: same initial user namespace as `target_uid_authority_namespace_ref`; actual mapping evidence OPEN |
| `mapping_completeness/status` | Distinguishes a valid mapped comparison from an unmapped, partial, unreadable, overflow-rendered, or ambiguous one | OPEN |
| `mapping_observation_window` | Binds mapping evidence to the same observation interval as task identity, status-file open context, and credentials | OPEN |

These are logical evidence requirements, not accepted schema fields or a persistence design.

### 3.3 Safe comparison rule (proposed)

A comparison is semantically valid only when:
1. the lease `target_uid` is bound to the owner-accepted initial-user-namespace authority coordinate by source evidence proving the allocator→pool record→lease lineage;
2. the user namespace associated with the credentials captured when each proc status file was opened is identified as the rendering coordinate for its RUID/EUID/SUID values;
3. an evidence-backed mapping path places each status-file-rendered observed UID into the owner-accepted initial-user-namespace comparison coordinate; the target UID is already expressed in that coordinate only if allocator→pool→lease lineage proves it is preserved unchanged;
4. the mapping is complete for the relevant UID values and remains bound to the observed identity/window;
5. the conversion does not silently substitute an unmapped or overflow/sentinel value.

Only then may numeric equality be used as evidence of a UID match. The target UID must be proven to be expressed in the owner-accepted initial-user-namespace coordinate; each observed RUID/EUID/SUID number must first be interpreted in the status file's open-time rendering namespace and then mapped into that same initial-user-namespace coordinate. No alternate comparison coordinate is introduced by this analysis. If the mapping is absent, partial, unreadable, ambiguous, overflow-rendered, or cannot be tied to the correct task, opened file context, and observation window, the comparison is unresolved/not assessable. A displayed value equal to the configured overflow UID is ambiguous unless independent mapping evidence proves that the underlying UID genuinely maps to that same numeric value; the overflow value may also coincide with a legitimate mapped UID, so the status number alone cannot disambiguate it. It is not a negative match and cannot support `EXCLUDED` or `COMPLETE_NO_FINDING`.

This rule is a proposed semantic constraint built on the owner-accepted coordinate. It does not prove that the existing lease/target identity contract conforms to that coordinate; that remains the allocator→pool→lease lineage proof obligation. The observer may not infer or redefine the authority coordinate from its own namespace context.

### 3.4 What is not sufficient

The following do not independently establish a valid target-UID comparison:
- comparing raw integers from two different namespace contexts;
- assuming UID 0 or another familiar number has the same meaning in every namespace;
- reading one `/proc/<pid>/uid_map` without recording the opener context and mapping endpoints;
- treating UID values in `/proc/<pid>/status` as though they are necessarily expressed in the observed task's own user namespace;
- treating a value rendered through `from_kuid_munged()` as an ordinary mapped UID without ruling out the configured overflow UID;
- knowing only the PID namespace or mount namespace (neither identifies the UID mapping coordinate frame);
- seeing a process in `/proc` without reading/establishing its relevant UID mapping;
- treating an unmapped UID as a non-match;
- assuming the Lab observer runs in the initial user namespace or has complete visibility.

### 3.5 Evidence and failure cases

| Case | Evidence state | Safe interpretation |
|---|---|---|
| Target and task UID are both represented in the accepted comparison namespace; complete mapping evidence | Comparable | Equality/non-equality may be evaluated under the accepted rule |
| Task UID maps only partially or not at all into the comparison namespace | Mapping unresolved | No negative attribution; no `EXCLUDED` inference |
| `uid_map` cannot be read or its opener-relative interpretation is unknown | Mapping unavailable/ambiguous | No reliable comparison; fail closed for no-finding |
| Status UID tuple is read but its open-time rendering namespace is unknown | Coordinate frame unresolved | Do not compare the displayed integers; no `EXCLUDED` or no-finding inference |
| Status UID field may be an overflow rendering because no mapping exists in the rendering namespace | Unmapped/overflow-rendered | Preserve as unresolved; do not treat overflow UID as a real match or non-match |
| Target UID's authoritative namespace is unspecified | Target reference incomplete | Comparison contract cannot be applied |
| Mapping evidence and task credentials are from inconsistent identity/window observations | Identity/race affected | Preserve conflict/race; do not combine into a clean comparison |

### 3.6 Owner decision recorded; producer contract still absent

The owner-level coordinate decision has been recorded on 2026-12-13: the authoritative coordinate is the initial user namespace of the Linux kernel instance that owns the persistent UID pool, and the common comparison coordinate is that same namespace. This decision is conditional on a real allocator→pool record→lease identity path being defined and evidenced.

Claude's source trace does not identify such a V3 allocator or pool, a UID-bearing lease, a launcher handoff, or an E2 `target_uid` consumer in the searched scope. Therefore the next unresolved issue is not which namespace coordinate to choose; it is **which future V3 component is the authoritative producer of the target UID and how its value is bound to the E2 invocation**.

The project history describes a UID pool journal as a design idea and a static pool as a preferred direction, not a final accepted implementation choice. Static pool versus `DynamicUser` remains OPEN. This analysis does not choose between them. The owner-accepted coordinate must not be misrepresented as proof that a pool exists or that the V3 Access Ledger lease carries a UID.

### 3.7 V3 target-identity contract status

Until a producer and consumer path is explicitly selected and implemented, the following are design requirements only:
- an authoritative target-UID producer and its kernel/user-namespace coordinate;
- a durable allocation identity/record, if the selected design uses a pool;
- an unambiguous binding from that allocation to the experiment launch/lease and E2 invocation;
- an explicit launcher handoff of the target UID and its namespace reference to E2;
- evidence that the numeric value is preserved or transformed through a documented, verifiable mapping.

The current V3 Access Ledger lease must remain classified as an experiment launch lease (`unit`/`invocation_id`), not a UID lease. No comparison can be executed or claimed against a current V3 `target_uid` until this producer contract exists.

---

## 4. Dependency B — process versus thread/task credential evidence

### 4.1 The semantic problem

Linux kernel credentials are attached to individual tasks (`task_struct`), so user/group credentials are per-thread at kernel level. POSIX requires threads in a process to share credentials. The Native POSIX Thread Library (NPTL) normally implements that requirement by wrapping credential-changing interfaces and coordinating changes across the process's threads.

These facts are compatible, not contradictory:
- the kernel stores credentials per task;
- a POSIX process model expects threads to have a shared credential state;
- NPTL provides user-space coordination for the normal POSIX interfaces;
- the kernel representation still permits task-level credential state and `/proc/<pid>/task/<tid>/status` can expose per-thread status fields that differ.

Therefore, reading only `/proc/<pid>/status` is not automatically proof that every task's credential tuple was checked. The process-level entry and each task-level entry have different roles in the evidence model.

### 4.2 Process identity and task identity must be separate

Proposed logical distinction:
- **Thread-group identity:** the process-like grouping entity identified by TGID in the relevant PID namespace view.
- **Task/thread identity:** an individual kernel task represented by its TID within the relevant PID namespace view.
- **PGID distinction:** Linux process group ID (PGID) is a separate job-control grouping and is not the grouping key for this E2 credential evidence model.
- **Credential evidence:** the RUID/EUID/SUID tuple associated with that task's status observation.

**User-namespace consistency within a thread group.** The user namespace is not proposed as an independently varying per-thread comparison dimension. Linux kernel user-namespace installation through `setns()` rejects the operation when the caller is not alone in its thread group; the analysis therefore records the thread-group user namespace as a shared context and may repeat it on task records only to verify consistency. This does not imply that per-task RUID/EUID/SUID values are interchangeable or identical.

A task observation should carry a parent thread-group reference. A thread-group candidate may be derived from one or more task-level credential observations, but the derivation rule must be explicit and must not duplicate or silently discard task evidence. Do not use PGID as the parent/grouping reference.

### 4.3 Proposed minimum observation model

For each visible process entry in the declared `/proc` view:
1. preserve the thread-group identity and its namespace-relative TGID identity;
2. enumerate the task entries required by the accepted task-coverage contract;
3. preserve each task's TID identity and its namespace context;
4. read and bind each task's RUID/EUID/SUID tuple to that task identity and observation window;
5. preserve task-level differences and conflicting observations;
6. compare each task tuple to target UID only after Dependency A's mapping rule is satisfied;
7. group matching task evidence under the parent process identity without converting a task finding into multiple process findings.

This is a proposed evidence model, not an instruction to run commands or a final enumeration specification. The exact mandatory task coverage, treatment of kernel threads, task exit, leader exit, PID/TID reuse, and procfs visibility remain OPEN.

### 4.4 Why process-leader-only credentials are insufficient as an unqualified assumption

A process-level `/proc/<pid>/status` sample describes the task addressed by that process entry (normally the thread-group leader). Linux also exposes `/proc/<pid>/task/<tid>/` entries for individual threads, and the status view for each task is rendered from that task's credentials. The kernel's per-task credential model means the leader's tuple cannot be assumed to represent every task unless the accepted execution/runtime contract establishes that invariant and the observation method provides evidence for it. In addition, the UID numbers in each status file are rendered in the user namespace associated with that file's open-time credentials, as described in §3.1–§3.3.

NPTL's coordination of credential changes is important evidence about the common POSIX path, but it does not by itself prove:
- that every target process uses NPTL;
- that all credential changes use the NPTL wrappers;
- that a sample cannot occur during a multi-thread credential transition;
- that no task-level divergence exists in the actual declared scope;
- that the Lab's process population or observer has a particular runtime/library profile.

Those are not Lab facts and must not be assumed.

### 4.5 Candidate and aggregation implications

If the accepted contract chooses task-level credential evidence, a conservative candidate rule would be:

> A thread-group candidate exists when at least one task belonging to that thread group has an RUID, EUID, or SUID that matches the target UID after valid namespace mapping into the accepted common comparison coordinate frame.

This is a proposed aggregation rule for review, not an accepted rule. It preserves the current source-derived RUID/EUID/SUID comparison while avoiding a false negative caused by examining only the leader.

The following must remain separate:
- task-level credential match evidence;
- thread-group/TGID identity and candidate grouping;
- target attribution under E2-D10;
- legitimate/system role assessment;
- per-class `class_result` and overall result aggregation.

A task-level match is not automatically a `RESIDUAL_FOUND` result. E2-D10/HD-E2-03 still govern attribution and role policy; HD-E2-05 governs overall aggregation. No precedence is introduced here.

### 4.6 Race and consistency cases

| Case | Required preservation | Safe interpretation |
|---|---|---|
| Task exits before its credential tuple is read | Task identity attempt, failed read, timing/error evidence | Race/visibility gap; not evidence of no target UID |
| Task appears/disappears during task enumeration | Actual coverage and observation window | Completeness/race unresolved according to accepted contract |
| Leader tuple differs from another task tuple | Both tuples and task identities | Do not collapse to leader value or choose one silently |
| Credential transition is observed across tasks | Per-task tuples and timing | Preserve inconsistent transition; do not infer atomic process-wide state |
| TID/PID is reused during observation | Stable identity evidence sufficient to distinguish reuse, or explicit uncertainty | Do not bind old credentials to a new task |
| Some task status entries are unreadable | Exact missing task coverage and reason | No clean/no-finding conclusion if mandatory task coverage is affected |

The proposal does not claim an atomic snapshot. A repeated scan or matching scans alone cannot prove that no transient task existed between observations.

### 4.7 Minimal owner decision needed

The owner-level semantic decision is:

**For the E2-D04 target-UID check, is the credential comparison unit the process/thread-group leader under an accepted POSIX-runtime invariant, or every kernel task/thread in the declared process scope?**

Technical recommendation: select task-level credential evidence as the conservative baseline, with thread-group/TGID identity retained as the grouping key (not PGID). If the owner prefers process-level semantics, the accepted contract must name the runtime assumptions and evidence that make leader-only sampling sufficient; “POSIX threads normally share credentials” alone is not enough to prove the property for an unknown host population.

---

## 5. Interaction between the two dependencies

The two dependencies form a serial correctness chain:

`declared target UID reference → observed task identity → task credential tuple → proc-status rendering coordinate frame → UID namespace mapping → common comparison namespace → UID equality result → thread-group/TGID candidate grouping`

A correct task enumeration with an invalid UID coordinate frame still produces invalid comparisons. A correct UID mapping with incomplete task enumeration can still miss a credential-bearing task. Both conditions must be satisfied before a no-finding conclusion can be considered.

| UID mapping | Task credential coverage | Interpretation |
|---|---|---|
| Resolved | Complete under accepted task contract | UID comparisons may be evaluated; other E2 gates still apply |
| Unresolved | Complete | Enumeration may be complete, but no-finding semantics remain unresolved |
| Resolved | Incomplete/unobservable/race-affected | UID comparisons for observed tasks may be recorded; no-finding is not supported |
| Unresolved | Incomplete/unobservable/race-affected | Preserve both independent failure dimensions; no CLEAN |

This table does not create per-class precedence or an overall-result mapping. Where multiple conditions coexist, preserve each independent fact as required by Per-Class Draft 0.12 §4.6.1.

---

## 6. Proposed evidence package for a future accepted technical contract

The following is a review checklist, not an approved schema:

### UID comparison evidence
- target UID numeric value and authoritative namespace reference;
- status-file opener user namespace reference for each opened proc status file;
- thread-group user namespace reference (shared context; task-level repeats are consistency checks only);
- mapping evidence and explicit source/destination namespace endpoints;
- comparison namespace reference;
- mapping completeness/readability result, including the configured overflow UID and whether a rendered value equal to it is proven mapped or remains ambiguous;
- observation window and identity binding;
- explicit unresolved reason when comparison cannot be completed.

### Task/process evidence
- thread-group/TGID identity and namespace-relative TGID;
- task TID identity and namespace-relative representation;
- parent thread-group reference for each task;
- per-task RUID/EUID/SUID values;
- per-task status-read success/failure and observation time;
- credential consistency/conflict evidence;
- task enumeration coverage and race evidence;
- thread-group candidate grouping references derived from task observations; PGID is not used as the grouping key.

### Lineage rule
Per-Class remains authoritative for class-level enumeration/completeness/race/visibility facts. Finding-level attribution remains under the separate E2-D10 child-record contract. This analysis does not create a second source of truth, a new table, or a persistence location.

---

## 7. Decisions and acceptance criteria still required

| ID | Decision / evidence question | Proposed technical direction | Authority/status |
|---|---|---|---|
| A-1 | What namespace defines the lease target UID? | Initial user namespace of the kernel instance owning the persistent UID pool | OWNER-ACCEPTED WITH CONDITION (2026-12-13); allocator→pool→lease source lineage OPEN |
| A-2 | What common coordinate frame is used for comparison? | Same initial user namespace as the accepted target UID authority coordinate; map proc-status-rendered values into it | Design consequence recorded; mapping evidence and technical acceptance OPEN |
| A-4 | Does the current allocator→pool→lease path preserve the pool UID in that coordinate? | Prove allocator coordinate, journal semantics, lease binding, and absence/presence of remapping | OPEN — documentary source-contract evidence missing; no Lab inspection authorized |
| A-3 | What mapping evidence is sufficient? | Complete, reader-context-aware mapping chain bound to task identity/window | Technical contract/review; OPEN |
| B-1 | What is the credential evidence unit? | Kernel task/thread as minimum evidence unit | Owner decision required; OPEN |
| B-2 | How are tasks grouped into process candidates? | Parent TGID/process reference; candidate if any task matches | Owner/technical review; OPEN |
| B-3 | What task population is mandatory? | Must be defined against declared `/proc`/PID namespace views | E2-D03/E2-D11; OPEN |
| B-4 | How are task/credential races handled? | Preserve task-level timing, identity, conflicts and gaps; no atomicity claim | E2-D04; OPEN |
| B-5 | What makes coverage complete? | Accepted visibility baseline + complete required task enumeration | E2-D03/E2-D11; OPEN |
| X-1 | Who accepts the technical rule and scope-specific invariance evidence? | Formal reviewer/technical acceptance authority and procedure | HD-E2-07; OPEN |
| X-2 | How are multiple non-clean conditions mapped to one class result? | No choice in this analysis | Aggregation design / HD-E2-05; OPEN |

### Acceptance tests for a future contract (not executable tests)

A future accepted contract should be able to answer these documentary test cases without ambiguity:
1. Same numeric UID, different user namespaces, no accepted mapping: must not be treated as a match or non-match.
2. Different numeric UIDs that map to the same UID in the declared comparison namespace: comparison must recognize the mapping, not compare raw integers.
3. Unmapped target or observed UID: must remain unresolved/not assessable, never `EXCLUDED` by default.
4. Leader UID tuple matches target, worker thread does not: both observations remain represented and the thread-group/TGID grouping rule is explicit.
5. Leader tuple does not match, worker thread does: no leader-only false negative if task-level semantics is accepted.
6. One task's status is unreadable or exits during sampling: the exact gap is preserved; no clean inference.
7. Credentials differ during a transition: conflicting/race evidence is preserved; no synthetic atomic tuple is created.
8. PID/TID reuse occurs: old and new task identities are not conflated.

These cases are acceptance criteria for design review only. They do not authorize Lab execution or imply that the current observer has the required capabilities.

---

## 8. Recommended next step

Keep E2-D04 as the sole active thread and request a focused technical review of this analysis against:
- canonical E2 G0 Design Specification Draft 0.1;
- Per-Class Contract Draft 0.12 §§4.2–4.7;
- E2-D10 Attribution Proposal Draft 0.5 §§3–6;
- authoritative Linux documentation cited below.

The review should challenge two specific proposals only:
1. namespace-qualified target UID plus a single declared comparison namespace;
2. task-level credential evidence grouped under process identity.

The owner decision for A-1 is now recorded; do not ask the owner to decide it again. The next step is to establish the existing allocator→pool→lease source contract from available authoritative source material. If that cannot be established from documents, report the exact missing link and seek separate authorization before any read-only source inspection. Do not mark the lineage or mapping dependency resolved until source evidence, technical acceptance authority, evidence rule, and applicable scope are explicit. Do not proceed to implementation or Lab inventory under this document.

---

## 9. External technical references (Linux semantics, not Pi Shadow policy)

1. Linux man-pages, `user_namespaces(7)`: UID mappings, reader-relative interpretation of `/proc/<pid>/uid_map`, and namespace-relative UID values.
2. Linux man-pages, `credentials(7)`: POSIX shared-thread credential requirement versus Linux per-thread kernel credentials.
3. Linux man-pages, `nptl(7)`: NPTL coordination of credential-changing calls across threads.
4. Linux man-pages, `proc_pid_task(5)`: `/proc/<pid>/task/<tid>/` entries and per-thread attributes that may differ.
5. Linux kernel documentation, “The /proc Filesystem”: `/proc/<pid>/status` UID fields and PID/procfs visibility behavior.
6. Linux kernel documentation, “Credentials in Linux”: task credentials are held by each task.
7. Linux kernel `fs/proc/array.c`: proc status UID fields are emitted through `from_kuid_munged(user_ns, ...)`: https://github.com/torvalds/linux/blob/master/fs/proc/array.c
8. Linux kernel `include/linux/seq_file.h`: `seq_user_ns()` obtains the user namespace from `seq->file->f_cred->user_ns`: https://github.com/torvalds/linux/blob/master/include/linux/seq_file.h
9. Linux kernel user-namespace installation path: the `setns()` user-namespace path checks that the caller is alone in its thread group: https://kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux-stable/+/refs/tags/v5.15.49/kernel/user_namespace.c

These references establish general Linux behavior. They do not establish the Lab host's kernel version, procfs mount, namespaces, runtime/library usage, privileges, or actual visibility.

---

## 10. Status and change log

- E2-D04 remains **OPEN**.
- E2-D03 and E2-D11 remain **OPEN**.
- E2-D10 and HD-E2-03 remain **OPEN**.
- HD-E2-07 remains **OPEN**; no reviewer/technical acceptance authority is appointed.
- Overall aggregation/precedence remains **OPEN**.
- Evidence persistence/retention/integrity owner remains **OPEN**.
- G0-VAL-E2 and G0 remain **OPEN**; D6.6b remains **NOT APPROVED**.
- No human decision, technical acceptance, implementation permission, Lab inventory permission, test permission, or production authority is created by this analysis.
- No Lab/DB/runtime command, inventory, test, code change, permission change, operational action, commit, or push was performed.

**Draft 0.1 change log:** Initial bounded documentary analysis of the UID namespace/mapping and process-versus-thread/task credential dependencies.

**Draft 0.2 change log:** Bounded corrections following adversarial review Draft 0.1: (F-01) added the open-time proc status UID rendering namespace and overflow-rendering caveat; (F-02) replaced ambiguous process-group wording with thread-group/TGID and excluded PGID as grouping key; (F-03) clarified thread-group user-namespace consistency while UID credentials remain per-task.

**Draft 0.3 change log:** Records the owner's 2026-12-13 acceptance of the initial user namespace of the UID-pool-owning kernel as the `target_uid` authority coordinate, conditional on proving allocator→pool record→lease preservation. Sets that same coordinate as the common comparison namespace; requires proc-status-rendered RUID/EUID/SUID values to be mapped into it. Adds explicit lineage proof obligations. Does not claim those obligations are met, does not accept task-level credential semantics, mapping implementation/threshold, technical reviewer, scope, or overall aggregation. E2-D04/E2-D03/E2-D11 remain OPEN; G0-VAL-E2/G0 remain OPEN; D6.6b remains NOT APPROVED. No Lab/DB/runtime inspection, implementation, tests, permissions, production, commit, or push was performed.


## 8. Draft 0.4 change log

- Incorporates Claude's owner-provided bounded V3 source-trace report and the adjudication `LINEAGE NOT ESTABLISHED IN THE SEARCHED V3 SCOPE`.
- Corrects Draft 0.3's implicit assumption that a current persistent UID pool allocates the target UID and that a current lease carries it. No such allocator, pool record/journal, UID-bearing lease, launcher, E2 `target_uid` symbol or caller was found in the reported searched V3 scope.
- Clarifies that the V3 Access Ledger lease is an experiment launch lease keyed by unit/invocation, not a UID lease.
- Replaces the stale owner-decision prompt: the target authority/common comparison coordinate is already owner-accepted conditionally; the future V3 producer/lease/launcher contract remains undefined.
- Records static pool versus `DynamicUser` as OPEN; does not choose an implementation or search V2.
- Preserves all UID mapping, proc-status opener namespace, overflow ambiguity, task/TGID semantics, visibility, race, reviewer authority and Per-Class fail-closed dependencies.
- Does not modify Per-Class Draft 0.12 or change any OPEN/NOT APPROVED status.
- Source findings are attributed to Claude's report; ChatGPT has not independently accessed Lab or recomputed the reported source hashes.
