# Phase 1C-0 — E2-D04 Target UID Authority Coordinate Decision Proposal (DRAFT 0.2)

**Status:** OWNER DECISION RECORDED — CONDITIONAL TECHNICAL CONTRACT — WORKING DOCUMENT — NOT TECHNICALLY APPROVED  
**G0:** OPEN. **G0-VAL-E2:** OPEN. **E2-D04:** OPEN. **D6.6b:** NOT APPROVED.  
**Scope:** Resolve only the authoritative user-namespace coordinate frame for `target_uid` used by VERIFY-AT-LEASE E2-D04 comparisons.  
**Does not authorize:** Lab/DB/runtime inventory, implementation, tests, permission changes, production action, commit, or push.

---

## 1. Decision required

E2-D04 requires comparison of `target_uid` against each observed task's RUID/EUID/SUID. A bare numeric UID is not a complete identity because its meaning depends on a user-namespace mapping.

The unresolved owner-level question is:

> In which user namespace is the numeric UID allocated by the persistent UID pool authoritative when it is placed into the lease/Access Ledger record?

This proposal recommends an explicit answer for owner acceptance. It does not silently convert the recommendation into an accepted decision.

## 2. Source-grounded facts

The current source set supports the following:

1. The canonical E2 Design Specification requires checking the target UID against real, effective, or saved UID and identifies the lease/target UID as the identity being checked. It does not name a user namespace for that identifier.
2. The historical owner decision supports a persistent UID pool over `DynamicUser` as the design direction.
3. The UID pool journal is described as the authority for allocation/state of the OS UID resource. It is explicitly distinct from the Access Ledger, which remains the source of truth for scientific access/exclusivity.
4. The UID pool journal records a numeric `uid`; the source material does not explicitly bind that number to a named user namespace.
5. The E2 analysis already requires both the target UID and observed UID values to be placed into one explicitly identified comparison coordinate frame. It prohibits raw integer comparison across unidentified namespace contexts.
6. `/proc/<pid>/status` UID fields must be interpreted in the user namespace associated with the credentials captured when that status file was opened, not assumed to be the observed task's own namespace. This coordinate frame must be recorded with the observation.

These facts establish the need for a canonical UID authority coordinate. They do not, by themselves, constitute owner acceptance of a particular namespace.

## 3. Recommendation

**Recommended authority coordinate: the initial (host) user namespace of the Linux kernel instance that owns the persistent UID pool.**

The recommendation follows from the existing architecture:

- The UID pool allocates a persistent OS UID resource, not a namespace-local alias.
- The UID pool journal is the authority for that OS resource.
- The lease carries the allocated pool UID into VERIFY-AT-LEASE.
- Therefore, the canonical identity should be the kernel UID identity represented in the initial user namespace, rather than a number interpreted relative to whichever namespace happens to be used by the E2 observer or by a target task.

This is a source-consistent architectural inference and recommendation, **not an already documented or accepted fact**. It must be confirmed against the actual UID-pool allocation contract before being treated as normative.

## 4. Proposed contract if the owner accepts the recommendation

The lease/target identity must be represented logically as:

- `target_uid_value`: numeric UID allocated by the persistent UID pool;
- `target_uid_authority_namespace_ref`: explicit reference identifying the initial user namespace of the kernel instance that owns that pool;
- `target_uid_pool_record_ref`: reference to the authoritative UID-pool allocation record;
- `target_uid_identity_epoch_or_generation`: allocation generation/identity reference if the existing pool contract already supplies one; do not invent a new lifecycle field if it does not.

The exact serialized schema and persistence location remain OPEN and are not introduced by this proposal.

The E2 comparison rule would then be:

1. Resolve the target UID from the authoritative UID-pool record and bind it to the accepted initial-user-namespace coordinate.
2. For each opened proc status file, record the user namespace associated with the file's captured opener credentials.
3. Interpret its RUID/EUID/SUID values in that status-file rendering coordinate.
4. Establish an evidence-backed mapping between the status-file coordinate and the target UID authority coordinate.
5. Compare only after both sides are expressed in the same explicitly named coordinate frame.
6. Preserve mapping evidence and the exact source/destination namespace endpoints.

The initial user namespace is the recommended common comparison coordinate because it is the proposed authority coordinate. If the mapping cannot be established, the comparison is unresolved/not assessable; it is not a negative match.

## 5. Required fail-closed cases

No `COMPLETE_NO_FINDING` and no CLEAN support may be derived from a numeric non-match when any of the following applies:

- the lease UID cannot be tied to the authoritative UID-pool allocation record;
- the pool's authority namespace cannot be identified;
- the status-file opener namespace is unknown or not bound to the opened file context;
- the mapping path is missing, partial, unreadable, inconsistent, or ambiguous;
- a rendered value may be the configured overflow UID and independent mapping evidence does not disambiguate it;
- the observation cannot establish that the UID tuple and mapping evidence refer to the same task/file context and observation window.

A displayed overflow UID is not automatically a true match or a true non-match.

## 6. Alternatives considered

| Alternative | Assessment |
|---|---|
| Observer's current user namespace | Reject as authority. It is an observation-context property and may vary with observer execution context; it must not redefine the lease's target identity. |
| Observed task's user namespace | Reject as authority. It is task context, not the authority that allocated the UID pool resource; it is also not necessarily the coordinate frame used to render `/proc/<pid>/status`. |
| Lease owner's user namespace | Not recommended unless the UID-pool/lease source of truth explicitly defines it as the UID authority. Current reviewed sources do not establish this. |
| Initial user namespace of the UID-pool-owning kernel | Recommended, subject to owner confirmation and verification that the pool's allocated UID is indeed defined in this coordinate. |

## 7. Evidence needed before acceptance

Documentary acceptance should require an explicit source-level confirmation of:

1. Which component allocates the persistent UID-pool number.
2. The namespace coordinate in which that allocator defines and persists the number.
3. Whether the Access Ledger stores the pool UID unchanged or transforms it.
4. Whether any user-namespace remapping occurs between pool allocation, lease creation, launcher use, and E2 invocation.
5. The authoritative reference that ties a lease's `target_uid` to one specific pool allocation/generation.

This is a documentary/source-contract check. It does not authorize live Lab inspection. If the current source documents cannot establish these points, the owner must confirm the intended contract or separately authorize a read-only source inspection.

## 8. Impact and boundaries

If accepted, this decision resolves only the target UID authority coordinate. It does not resolve:

- observer/status-file opener namespace capture and mapping implementation;
- UID mapping completeness and overflow handling in the actual Lab kernel;
- process/thread/task credential enumeration and TGID grouping;
- procfs/PID namespace scope, visibility, snapshot/race semantics;
- independent technical acceptance authority;
- E2 evidence persistence, overall-result aggregation, or downstream authority.

No change is made to Per-Class Draft 0.12 by this proposal. Its interim fail-closed gate remains in force until the relevant semantics and acceptance path are explicitly resolved.

## 9. Owner decision

**Proposed decision:** Accept the initial user namespace of the UID-pool-owning kernel as the authoritative coordinate for `target_uid`, conditional on confirming that the existing allocator and lease path preserve the pool UID in that coordinate.

**Owner decision (2026-12-13): ACCEPTED WITH CONDITION.** The owner explicitly confirmed: the authoritative coordinate for `target_uid` is the initial user namespace of the Linux kernel instance that owns the persistent UID pool. This decision accepts the namespace authority coordinate; it does not assert that the current allocator, pool journal, Access Ledger, launcher, lease record, or E2 path has been inspected or proven to preserve the UID in that coordinate.

**Decision status:** OWNER-ACCEPTED — CONDITIONAL. The allocator→pool record→lease identity lineage remains OPEN pending source-contract evidence. The decision does not close E2-D04, E2-D03, E2-D11, G0-VAL-E2, or G0; it does not approve the implementation/schema, technical acceptance path, or any runtime claim.

**Draft 0.2 change log:** records the owner's explicit 2026-12-13 acceptance of the recommended initial-user-namespace authority coordinate, conditional on confirming the existing allocator/pool/lease lineage. No source-lineage fact is inferred; no Lab/DB/runtime inspection or execution was performed; all other OPEN/NOT APPROVED boundaries remain.
