# Phase 1C-0 — E2-D04 UID Namespace and Task-Credential Semantics Analysis (DRAFT 0.1)

**Status:** TECHNICAL ANALYSIS — WORKING DOCUMENT — NOT APPROVED.  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **E2-D04:** OPEN. **E2-D03:** OPEN. **E2-D11:** OPEN. **D6.6b:** NOT APPROVED.  
**Active thread:** Phase 1C-0 / D6.6b / G0 closure — E2-D04.  
**Purpose:** Analyze the two unresolved semantic dependencies in Per-Class Contract Draft 0.12: (A) UID namespace/mapping and (B) process-versus-thread/task credential evidence.  
**Boundary:** Documentary technical analysis only. This is not a decision, accepted policy, implementation specification, executable test protocol, Lab inventory, runtime evidence, permission request, or execution authorization.

---

## 1. Executive conclusion

The two dependencies are distinct but interact at the comparison boundary:

1. **UID namespace/mapping determines what a numeric UID means.** A numeric UID read from a task's credentials cannot safely be compared with `target_uid` unless both values are expressed in the same explicitly identified UID namespace coordinate system, or a valid mapping between their namespaces is established.
2. **Process-versus-thread/task semantics determines which credential-bearing kernel entities must be observed.** Linux maintains credentials per task/thread in the kernel. POSIX requires process threads to share credentials, and NPTL normally coordinates credential-changing calls across threads, but that user-space convention is not identical to the kernel's per-task representation.

The current E2 source set requires checking the complete visible `/proc` and matching target UID against RUID/EUID/SUID, but does not choose the UID coordinate system or the credential enumeration unit. Per-Class Draft 0.12 correctly keeps both OPEN and blocks a no-finding/CLEAN conclusion when their applicability cannot be excluded using accepted rules and evidence.

**Technical recommendation for owner review (not accepted):** treat the kernel task/thread as the minimum credential-evidence unit, group task observations under a process/thread-group identity, and compare each observed RUID/EUID/SUID only after mapping it into one explicitly designated target-UID comparison namespace. This is the conservative representation that avoids losing a per-thread credential difference or comparing unrelated numeric UID coordinate systems. It does not decide the required namespace scope, visibility baseline, implementation method, or final result aggregation.

No claim is made about the current Lab observer, its privileges, its procfs mount, its namespace topology, or its actual visibility.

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
- accept a UID namespace coordinate system or target UID authority;
- accept process or task as the final E2 enumeration unit;
- set an attribution threshold or legitimate/system exemption;
- appoint a technical reviewer or acceptance authority;
- change any OPEN status or the Human Decision Sheet;
- define overall-result mapping/precedence or downstream action;
- authorize Lab inventory, code, tests, DB/runtime access, privileges, production, commit, or push.

---

## 3. Dependency A — UID namespace and mapping

### 3.1 The semantic problem

A UID is a numeric identifier interpreted within a user-namespace mapping. The same integer in two different user namespaces is not, by itself, proof that the two values identify the same underlying user. Conversely, different numeric values in different namespaces may map to the same UID in a common ancestor namespace.

Linux user namespaces define UID mappings. `/proc/<pid>/uid_map` exposes mappings, but the interpretation of its mapped-to column depends on the relationship between the namespace of the process being inspected and the namespace of the process that opened the file. The mapping view is therefore reader-context-sensitive; it is not safe to treat a raw `uid_map` line as a universal host-global identity without establishing its coordinate frame.

Linux system calls that return UIDs return values mapped into the caller's user namespace. File ownership values returned by `stat()` are likewise presented relative to the caller's mappings. These rules demonstrate why a bare integer is not a complete target-UID reference.

### 3.2 Required identity contract

Before a numeric comparison can be accepted, the contract must identify:

| Required fact | Why it is needed | Status |
|---|---|---|
| `target_uid_ref` | Identifies the target UID value and the user namespace in which that value is authoritative | OPEN |
| `target_uid_namespace_ref` | Prevents a bare integer from being mistaken for a globally meaningful UID | OPEN |
| `observer_user_namespace_ref` | Establishes the reader's coordinate frame for namespace-relative values and mapping inspection | OPEN |
| `observed_task_user_namespace_ref` | Identifies the user namespace associated with the credential-bearing task | OPEN |
| `uid_mapping_evidence_ref` | Preserves the mapping evidence and the namespace endpoints to which it applies | OPEN |
| `comparison_namespace_ref` | Names the common coordinate frame into which both target and observed IDs are translated before equality comparison | OPEN |
| `mapping_completeness/status` | Distinguishes a valid mapped comparison from an unmapped, partial, unreadable, or ambiguous one | OPEN |
| `mapping_observation_window` | Binds mapping evidence to the same observation interval as task identity and credentials | OPEN |

These are logical evidence requirements, not accepted schema fields or a persistence design.

### 3.3 Safe comparison rule (proposed)

A comparison is semantically valid only when:
1. the authoritative namespace for `target_uid` is identified;
2. the namespace in which the observed RUID/EUID/SUID values are expressed is identified;
3. an evidence-backed mapping path places both values into the same declared comparison namespace;
4. the mapping is complete for the relevant UID values and remains bound to the observed identity/window;
5. the conversion does not silently substitute an unmapped or overflow/sentinel value.

Only then may numeric equality be used as evidence of a UID match. If the mapping is absent, partial, unreadable, ambiguous, or cannot be tied to the correct task and observation window, the comparison is unresolved/not assessable; it is not a negative match and cannot support `EXCLUDED` or `COMPLETE_NO_FINDING`.

This rule is a proposed semantic constraint. It does not choose whether the common comparison namespace must be the initial user namespace, the lease owner's namespace, or another explicitly designated authority namespace. That choice must be made from the lease/target identity contract, not inferred by the observer.

### 3.4 What is not sufficient

The following do not independently establish a valid target-UID comparison:
- comparing raw integers from two different namespace contexts;
- assuming UID 0 or another familiar number has the same meaning in every namespace;
- reading one `/proc/<pid>/uid_map` without recording the reader context and the mapping endpoints;
- knowing only the PID namespace or mount namespace (neither identifies the UID mapping coordinate frame);
- seeing a process in `/proc` without reading/establishing its relevant UID mapping;
- treating an unmapped UID as a non-match;
- assuming the Lab observer runs in the initial user namespace or has complete visibility.

### 3.5 Evidence and failure cases

| Case | Evidence state | Safe interpretation |
|---|---|---|
| Target and task UID are both represented in the accepted comparison namespace; complete mapping evidence | Comparable | Equality/non-equality may be evaluated under the accepted rule |
| Task UID maps only partially or not at all into the comparison namespace | Mapping unresolved | No negative attribution; no `EXCLUDED` inference |
| `uid_map` cannot be read or its reader-relative interpretation is unknown | Mapping unavailable/ambiguous | No reliable comparison; fail closed for no-finding |
| Target UID's authoritative namespace is unspecified | Target reference incomplete | Comparison contract cannot be applied |
| Mapping evidence and task credentials are from inconsistent identity/window observations | Identity/race affected | Preserve conflict/race; do not combine into a clean comparison |

### 3.6 Minimal owner decision needed

The owner-level semantic decision is not “which Linux command should be run?” It is:

**Which namespace is authoritative for the lease's `target_uid`, and in which common namespace must observed RUID/EUID/SUID values be compared?**

The answer must be explicit in the E2 target reference contract. A technical reviewer can then assess whether the required mapping evidence is obtainable and complete within the approved observation context. No answer is assumed here.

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
- **Process/thread-group identity:** the parent grouping entity represented by the process/TGID view.
- **Task/thread identity:** an individual kernel task represented by its TID within the relevant PID namespace view.
- **Credential evidence:** the RUID/EUID/SUID tuple associated with that task's status observation.

A task observation should carry a parent process reference. A process-level candidate may be derived from one or more task-level credential observations, but the derivation rule must be explicit and must not duplicate or silently discard task evidence.

### 4.3 Proposed minimum observation model

For each visible process entry in the declared `/proc` view:
1. preserve the process/thread-group identity and its namespace-relative PID/TGID identity;
2. enumerate the task entries required by the accepted task-coverage contract;
3. preserve each task's TID identity and its namespace context;
4. read and bind each task's RUID/EUID/SUID tuple to that task identity and observation window;
5. preserve task-level differences and conflicting observations;
6. compare each task tuple to target UID only after Dependency A's mapping rule is satisfied;
7. group matching task evidence under the parent process identity without converting a task finding into multiple process findings.

This is a proposed evidence model, not an instruction to run commands or a final enumeration specification. The exact mandatory task coverage, treatment of kernel threads, task exit, leader exit, PID/TID reuse, and procfs visibility remain OPEN.

### 4.4 Why process-leader-only credentials are insufficient as an unqualified assumption

A process-level `/proc/<pid>/status` sample can describe the thread-group leader. Linux also exposes `/proc/<pid>/task/<tid>/` entries for individual threads, and per-thread attributes may differ. The kernel's per-task credential model means the leader's tuple cannot be assumed to represent every task unless the accepted execution/runtime contract establishes that invariant and the observation method provides evidence for it.

NPTL's coordination of credential changes is important evidence about the common POSIX path, but it does not by itself prove:
- that every target process uses NPTL;
- that all credential changes use the NPTL wrappers;
- that a sample cannot occur during a multi-thread credential transition;
- that no task-level divergence exists in the actual declared scope;
- that the Lab's process population or observer has a particular runtime/library profile.

Those are not Lab facts and must not be assumed.

### 4.5 Candidate and aggregation implications

If the accepted contract chooses task-level credential evidence, a conservative candidate rule would be:

> A process-group candidate exists when at least one task belonging to that process group has an RUID, EUID, or SUID that matches the target UID after valid namespace mapping.

This is a proposed aggregation rule for review, not an accepted rule. It preserves the current source-derived RUID/EUID/SUID comparison while avoiding a false negative caused by examining only the leader.

The following must remain separate:
- task-level credential match evidence;
- process-group identity and candidate grouping;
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

Technical recommendation: select task-level credential evidence as the conservative baseline, with process-group identity retained as the grouping key. If the owner prefers process-level semantics, the accepted contract must name the runtime assumptions and evidence that make leader-only sampling sufficient; “POSIX threads normally share credentials” alone is not enough to prove the property for an unknown host population.

---

## 5. Interaction between the two dependencies

The two dependencies form a serial correctness chain:

`declared target UID reference → observed task identity → task credential tuple → UID namespace mapping → common comparison namespace → UID equality result → process-group candidate grouping`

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
- observer user namespace reference;
- observed task user namespace reference;
- mapping evidence and explicit source/destination namespace endpoints;
- comparison namespace reference;
- mapping completeness/readability result;
- observation window and identity binding;
- explicit unresolved reason when comparison cannot be completed.

### Task/process evidence
- process/thread-group identity and namespace-relative PID/TGID;
- task TID identity and namespace-relative representation;
- parent process reference for each task;
- per-task RUID/EUID/SUID values;
- per-task status-read success/failure and observation time;
- credential consistency/conflict evidence;
- task enumeration coverage and race evidence;
- process-group candidate grouping references derived from task observations.

### Lineage rule
Per-Class remains authoritative for class-level enumeration/completeness/race/visibility facts. Finding-level attribution remains under the separate E2-D10 child-record contract. This analysis does not create a second source of truth, a new table, or a persistence location.

---

## 7. Decisions and acceptance criteria still required

| ID | Decision / evidence question | Proposed technical direction | Authority/status |
|---|---|---|---|
| A-1 | What namespace defines the lease target UID? | Explicit namespace-qualified `target_uid_ref` | Owner decision required; OPEN |
| A-2 | What common coordinate frame is used for comparison? | One declared comparison namespace; map both sides into it | Owner/technical review; OPEN |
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
4. Leader UID tuple matches target, worker thread does not: both observations remain represented and the process grouping rule is explicit.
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

After that review, present the owner with the two semantic choices and their consequences. Do not mark either dependency resolved until the owner decision, technical acceptance authority, evidence rule, and applicable scope are explicit. Do not proceed to implementation or Lab inventory under this document.

---

## 9. External technical references (Linux semantics, not Pi Shadow policy)

1. Linux man-pages, `user_namespaces(7)`: UID mappings, reader-relative interpretation of `/proc/<pid>/uid_map`, and namespace-relative UID values.
2. Linux man-pages, `credentials(7)`: POSIX shared-thread credential requirement versus Linux per-thread kernel credentials.
3. Linux man-pages, `nptl(7)`: NPTL coordination of credential-changing calls across threads.
4. Linux man-pages, `proc_pid_task(5)`: `/proc/<pid>/task/<tid>/` entries and per-thread attributes that may differ.
5. Linux kernel documentation, “The /proc Filesystem”: `/proc/<pid>/status` UID fields and PID/procfs visibility behavior.
6. Linux kernel documentation, “Credentials in Linux”: task credentials are held by each task.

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

**Draft 0.1 change log:** Initial bounded documentary analysis of the UID namespace/mapping and process-versus-thread/task credential dependencies. No source proposal semantics, statuses, authority boundaries, or human decisions were changed.
