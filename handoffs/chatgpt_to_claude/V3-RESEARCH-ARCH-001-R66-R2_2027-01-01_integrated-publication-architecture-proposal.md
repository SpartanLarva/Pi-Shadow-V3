# V3-RESEARCH-ARCH-001-R66-R2 — Integrated publication architecture proposal

**Task ID:** V3-RESEARCH-ARCH-001-R66-R2
**Date issued:** 2027-01-01
**Priority:** P1
**Base:** `484db2d4829f4f9888493c7a01021ea3c0e31fae`
**Task type:** architecture/evidence proposal only; no implementation or Owner decision recording.

## Objective

Produce one coherent, evidence-traced successor proposal that reconciles R66 D-1…D-7 into the smallest safe publication architecture, identifies every required successor decision, and defines measurable evidence for closing O-2.

The Owner has explicitly delegated routine technical/architectural analysis and recommendation to ChatGPT and Claude. Do not send routine implementation-level alternatives back to the Owner. Recommend one best-supported design, explain rejected alternatives, and identify only genuine governance/safety/production decisions that remain reserved. This delegation does not authorize Production activity or bypass Human Approval.

## Verified baseline

At base `484db2d4829f4f9888493c7a01021ea3c0e31fae`:
- R66 is PROPOSED; O-2 is BLOCKED.
- DL-072 fixes the F2/F3 signatures and result-code set.
- DL-073 O-2 requires an already-authorized trusted adapter/caller to validate the format id/version against the actual artifact-kind contract before F2, and requires positive repository evidence of that existing path and authoritative source. No such adapter/caller or format allow-list is present in the R66 source trace.
- DL-073 explicitly says not to invent a new registry; any new mechanism is outside DL-073 and requires a successor decision.
- R18 separates semantic artifact identity from physical representation metadata. Format/codec changes do not by themselves change semantic request identity.
- R20/DL-036 require PostgreSQL never to read payload bytes; the adapter owns no-replace publication, durability ordering and read-back verification on the actual target host/filesystem.
- DL-059/DL-063 P0 restore-barrier rules, DL-044 no-replacement, and all territory/DSL/scientific/economic/production safety invariants remain unchanged.
- R65 CONTRACT-5 §7.2 keeps O-2 BLOCKED and records that no F2/F3 grant or caller is established. Its F2 signature and result-code mapping remain fixed by DL-072/DL-070/DL-075/DL-076.
- R66-R1-C3 documentation line is accepted by independent review; this task starts from that commit.

## Core reasoning requirements

### A. Reconcile DL-073 without pretending its condition is met

DL-073's requirement for an **already-existing** trusted path cannot be satisfied by the repository evidence. Do not claim otherwise and do not weaken the requirement into a caller assertion.

Develop a successor-decision proposal that replaces the temporal requirement "the trusted adapter already exists" with a controlled development path:
1. the architecture and contract are approved as a successor to the affected part of DL-073;
2. a new adapter and authoritative format-contract source are implemented in the approved non-production scope;
3. O-2 remains BLOCKED until the actual source, ACL, process/credential boundary, and target-host publication/recovery evidence pass the closing standard;
4. no implementation is treated as evidence of completion merely because files or tests exist.

Do not edit DECISION_LOG.md or claim the successor is Owner-accepted. State precisely which DL-073 clause would be superseded and which parts remain unchanged (including O-1, F2 signature/result codes, no-payload-I/O, no unvalidated caller assertion, and no production authority).

### B. Solve L1/L2/L3 coherently

Keep these distinct:
- L1: immutable per-kind allow-list of accepted format id/version pairs.
- L2: exact immutable format definition (structure, types, units, completeness/semantic rules).
- L3: exact validator implementation identity/version/build permitted to validate L2.

Avoid a second conflicting source of truth or a generic registry/framework. If the definition content is in versioned repository files, bind it to L1 with an exact content digest and explain how the runtime resolves and verifies it without network dependency or mutable tags. Explain where validator build identity is pinned and how the adapter proves it ran that build. Do not claim F2 can prove L2/L3 execution: DL-072 gives F2 no proof parameter.

### C. Resolve the format-set evolution problem (critical)

R18 §4 says physical representation metadata is not semantic request identity. Adding another physical format must not silently change an existing slot's accepted set, and should not force a new semantic kind-contract version merely to add a representation unless that consequence is explicitly justified.

Compare at least:
1. format allow-list embedded in immutable kind-contract row (new kind-contract version needed to change it);
2. append-only versioned format-set relation, with F1 pinning the selected format-set revision into the slot and F2 checking against that pinned revision;
3. any simpler existing-contract-compatible alternative supported by repository evidence.

For each, assess:
- effect on `artifact_key` and R18 semantic identity;
- how F1 pins a stable set without changing its public signature;
- how F2 checks exact membership without changing its public signature/result codes;
- atomic publication of a complete set and prevention of later mutation/extension;
- schema/contract changes and migration cost;
- whether it creates a new registry or only a bounded extension of the existing kind-contract authority.

Choose the smallest design that is genuinely immutable and evolvable. Do not simply repeat the original R66 child-relation recommendation: prove how existing slots are protected from later additions. If no safe minimal choice can be supported, state the precise blocker rather than inventing semantics.

### D. Reconcile D-3 and D-6 as one trust boundary

Evaluate the actual consequences of restricting **both F2 and F3** to one dedicated publication identity versus restricting only F2. F3 can finalize a DRAFT generation; assess whether allowing another caller to invoke F3 creates a bypass.

Recommend one logical publication boundary with specialized validators, but do not assume a daemon, broker, queue, service manager, secret broker, OS account, peer-auth mapping or deployment topology without repository/host evidence. Distinguish:
- PostgreSQL ACL identity;
- operating-system/process identity;
- credential custody;
- storage permissions.

Explain what each control proves and what it does not. No secrets, private paths, host/account names or credentials may be placed in the public repository. Keep actual host/filesystem selection and privileged configuration outside this documentation task.

### E. Define D-5 validation precisely

Define the publication validation boundary as:
- syntax/decoding and format integrity;
- full structural and kind-specific semantic conformance required by the pinned L2 contract;
- exact validator/build identity;
- binding to the same immutable object generation (locator, storage generation, digest and length) that F2 records.

Keep scientific validation, economic evaluation and production decisions separate. Factory remains a variant generator/data-sufficiency filter, not an economic selector. Define whether read-back requires a full second semantic parse or whether a digest/length match to the exact validated bytes is sufficient, grounded in R20 and the actual threat model. Avoid unnecessary duplicate work.

### F. Define D-7 as an evidence gate, not a document checklist

Propose a closing standard for O-2 that requires actual evidence of:
- source and caller path;
- pinned L1/L2/L3 resolution;
- sole-caller ACL and no bypass through PUBLIC/shared roles/role membership;
- process/credential isolation;
- no-replace and fsync behavior on the actual approved non-production host/filesystem;
- read-back digest/length binding;
- F2/F3 ordering and failure/recovery behavior, including orphan lineage and fencing;
- focused tests, independent review and preserved raw evidence/lineage.

Separate source-level evidence, catalog evidence, host-level evidence and runtime/test evidence. A design document or unit tests alone cannot close O-2.

## Scope and deliverables

1. Create one new successor proposal under `reviews/` with:
   - executive recommendation;
   - source-traced baseline and exact constraints;
   - integrated D-1…D-7 decision matrix;
   - end-to-end sequence and trust boundaries;
   - alternative comparison and rejected options;
   - required successor decisions to DL-073 and any other affected accepted contract;
   - migration/rollout sequence for non-production only;
   - acceptance/evidence matrix for O-2;
   - open unknowns and non-decisions.
2. Create one Channel B report using the existing template.
3. Preserve R66, R65 CONTRACT-5, R18, R20 and all earlier history; do not edit them in place.

## Restrictions

- Documentation/research only. No code, SQL, DDL, database, PostgreSQL, Lab, runtime, tests, benchmarks, host inspection, filesystem operations, payload bytes, real/guarded/market data or Production activity.
- Do not edit `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`.
- Do not create a registry, broker, service, daemon, queue, credential store or other implementation.
- Do not change any accepted signature, result code, lock order, P0 barrier, territory invariant, DSL behavior, Factory role, scientific/economic separation, production gate or DL-044 no-replacement rule.
- Do not treat the Owner's delegation of technical analysis as production approval or permission to bypass required Owner/Human Approval gates.
- Do not publish secrets, private paths, host/account names or private data.
- No PR, merge, main or development changes.

## Acceptance criteria

- The proposal identifies and resolves (or explicitly blocks on) every cross-dependency among D-1…D-7.
- The format-set evolution analysis explicitly protects existing slots and R18 semantic identity.
- The DL-073 successor proposal is explicit; no existing-path evidence is fabricated and O-2 remains BLOCKED.
- F2/F3 caller boundary is justified against actual contracts; both functions are considered.
- L2/L3 pinning and proof limitations are technically accurate.
- No new mechanism is proposed without a demonstrated gap and a clear minimality argument.
- All claims cite exact repository paths/sections and distinguish source facts from proposals/unknowns.
- Full diff and privacy scan reviewed; repository pre-commit hook passes and is not bypassed.
- Claude reports exact commit, parent, changed paths and actual checks. ChatGPT will independently review before acceptance.

## Required verification

Read the governing source sections directly at the task base. Review the full staged diff and run the repository's required documentation/privacy checks and pre-commit hook. Do not bypass a failing hook; report the exact blocker. No tests or runtime checks are authorized or expected.
