# V3-RESEARCH-ARCH-001-R38 — PostgreSQL DDL design corrections

**Task ID:** V3-RESEARCH-ARCH-001-R38  
**Date issued:** 2026-12-24  
**Issued by:** ChatGPT (architectural integrator)  
**Priority:** P0

## Objective

Produce an append-only corrected PostgreSQL 18 Research State Store DDL design that resolves the material contradictions and enforcement gaps in R37, while preserving the Owner-approved contracts and leaving all Owner-reserved choices explicitly provisional. This remains a documentation/design task only.

## Context and governing sources

- R37 draft: `reviews/V3-RESEARCH-ARCH-001-R37-POSTGRES-DDL-DRAFT.md`
- R37 independent review: `reviews/V3-RESEARCH-ARCH-001-R37-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-R37-independent-review`, commit `f4769f79a75975f84e917f9f6e2fa3f2078734ca`.
- R37 completion report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R37-REPORT.md`.
- Governing logical/physical sources: R16, R18, R20, R22-R1 and R36.
- Owner decisions: DL-032–DL-042, especially DL-034, DL-036, DL-037, DL-040, DL-041 and DL-042.
- R37 independent-review findings R37-R01 through R37-R11 are the bounded correction list. Read the review in full before editing the design.

R37's independent verdict is **FAIL — REVISION REQUIRED**. This is not a rejection of the overall PostgreSQL direction or the 23-relation model. The correction task addresses specific internal inconsistencies and missing enforcement contracts.

## Scope

Create a new, append-only complete corrected design document based on R37. Do not edit or overwrite R37 or its report/review.

The corrected draft must address all of the following:

### A. Supersession and one-FINALIZED invariant — R37-R01 (CRITICAL)

- Reconcile the partial unique index allowing one FINALIZED generation per artifact key with successor supersession.
- Define one atomic, slot-locked replacement transaction that can transition the old generation to SUPERSEDED and the successor DRAFT to FINALIZED without ever committing two FINALIZED rows.
- Make the order, transition-history records, projection updates, deferred checks, rollback behavior and successor references explicit.
- Correct the contradictory F3 statements (“no other FINALIZED generation” and then a branch for an existing different FINALIZED generation).
- Do not weaken the one-FINALIZED invariant or permit a two-commit intermediate state.

### B. Research execution / artifact SPEC lineage — R37-R02

- Define when a SPEC-bearing artifact slot must match the SPEC of its research-execution parent.
- Enforce this in a composite relational key or in the controlled reservation/publication functions, while allowing only artifact-kind cases where SPEC is explicitly not applicable.
- Prevent a research attempt for SPEC A from publishing a SPEC-bound artifact for SPEC B.
- Preserve DL-040's exact-one research-execution parent per artifact-production ATTEMPT and the accepted 0..N relationship.

### C. Outcome evidence eligibility and lineage — R37-R03

- Specify the controlled `record_outcome` function contract and checks.
- Prevent OUTCOME evidence from referencing DRAFT, QUARANTINED, INVALIDATED or otherwise ineligible generations.
- Where the artifact kind is SPEC/stage-bearing, verify compatibility with the outcome's SPEC and inferential stage.
- Preserve immutable digest and parent lineage. Do not promote an artifact merely because it is referenced by an outcome.
- Keep scientific validity, review acceptance, economic evaluation and production approval separate.

### D. Parent-list binding to artifact identity — R37-R04

- Resolve the trust boundary created by opaque canonical request bytes and caller-supplied `parents[]`.
- Explain exactly how the ordered/role-labelled parent list persisted in `artifact_parent` is proven to be the same parent list whose identities and content digests are included in the canonical request hashed into `artifact_key`.
- If the database cannot parse canonical bytes, state the trusted canonicalizer contract and how a single canonical request object supplies both the digest bytes and structured parent list. Do not claim database enforcement of a check that is only a caller assertion.
- Do not select a canonical byte encoding or digest algorithm beyond existing accepted decisions.

### E. Orphan adoption — R37-R05

- Specify all R20 §2.2 adoption predicates explicitly: exact artifact key and full canonical identity; parent identities/digests/order/roles; producer/semantic/dependency/environment/deterministic identity; exact content digest and byte length; kind and representation/format contract; completeness metadata; immutable storage generation; current fence; no hold/invalidation/quarantine.
- State which fields are inherited from the source generation and which are compared to the current request.
- Preserve the R20 rule that the old DRAFT generation/attempt is not rewritten or revived; the new generation is published under the new attempt/fence.
- Reassess P-20. Do not impose a permanent one-adopter-per-source uniqueness restriction unless a source-backed invariant justifies it. A failed adoption attempt must not prevent a later current-fence retry from adopting the same still-eligible source.
- Never adopt a QUARANTINED source or an orphan discovered during restore reconciliation.

### F. Trigger and controlled-writer enforcement — R37-R06

- No placeholder trigger/function body may be represented as a completed enforcement mechanism.
- Provide exact trigger attachment points and timing for immutable/append-only guards, transition-chain checks and deferred projection/history equality checks.
- Provide complete function signatures and unambiguous algorithmic contracts for F1–F9, including locks, predicates, mutations, result/exception behavior and privilege boundary.
- Provide at least the required `record_outcome` function contract and the research-lifecycle controlled writer signatures omitted under P-25.
- If any function body remains illustrative pseudocode rather than valid candidate PL/pgSQL, label it clearly as pseudocode and mark that enforcement path as NOT IMPLEMENTED / implementation blocker. Do not claim it is executable DDL.
- Do not run or parse SQL.

### G. Cycle freeze boundary — R37-R07

- Align with R16 §3.1: cycle-defining fields become immutable after the first candidate is evaluated, not automatically at cycle creation.
- Define how the first candidate-evaluation transaction freezes the header atomically.
- If any stricter rule is still proposed, keep it explicitly provisional and explain its operational consequence; do not silently replace R16.

### H. Recovery provenance — R37-R08

- Correct P-17's source traceability: R20 §6.2 requires an explicit recovery/supersession link when a new generation replaces a quarantined generation after restore.
- Define when a recovery link is mandatory and how it differs from ordinary R18 parent lineage and ordinary supersession.
- The exact column/edge shape may remain a clearly labelled design choice if the source does not dictate it.

### I. Public reference safety — R37-R09

- Treat `opaque_ref` as a syntactic token type only; its regex does not prove that a value is free of hostnames, IP addresses, host:port strings or other private identifiers.
- Ensure public incident references are generated from a constrained non-sensitive identifier rule, not accepted as arbitrary caller strings.
- Public views must expose only generated public references and allow-listed fields. Private runtime references remain private.
- Do not claim a privacy guarantee that the DDL cannot enforce.

### J. Idempotency row shape — R37-R11

- Make the result-reference shape exact for each idempotency scope: required result references non-NULL; unrelated result columns NULL.
- Clarify whether an artifact reservation row points to an active attempt or a finalized generation, and whether both can ever be present.
- Preserve R20 precedence and P-13's attach behavior.

### K. Explicit dispositions

- Preserve P-13's attach-to-active interpretation: the artifact-production ATTEMPT retains its single original research-execution parent; `requesting_research_attempt_id` on the idempotency row records the later requester only. This is compatible with DL-040 and R20 §4.1; do not create a second computation-provenance parent.
- Keep the three restore-barrier relations as a local, non-authoritative audit/gating mechanism for R20 post-restore reconciliation. Clarify that they do not mirror journal status, select checkpoints, establish recoverability or replace DL-035/DL-042. Do not add a PostgreSQL journal/recoverability projection.
- Keep P-07/P-08/P-11 and all other Owner-reserved choices provisional unless directly settled by an existing decision. Do not infer new Owner approval.
- Keep tamper-evidence, role assignment, lease/takeover policy, migration, deployment and operational recovery choices out of scope.

## Restrictions

- Documentation/design only. SQL may appear only inside the new Markdown design document.
- Do not create or apply a standalone migration.
- No SQL parsing/execution, database connection, test cluster, Lab, runtime, services, packages, configuration, adapter, journal writer, migration or deployment.
- No raw/guarded market data, credentials or private runtime records.
- Do not modify R16, R18, R20, R22-R1, R36, DL-032–DL-042, the R37 draft/report/review, main or development/v3-build.
- Do not choose the external journal's physical format, location, backend, canonical encoding, digest/authentication mechanism, retention, backup, RPO/RTO or failure domain.
- Preserve all historical evidence and lineage.

## Expected deliverables

1. `reviews/V3-RESEARCH-ARCH-001-R38-POSTGRES-DDL-CORRECTED-DRAFT.md`
   - Complete corrected draft, not an overwrite of R37.
   - Change summary mapping each R37-R01…R37-R11 finding to its correction/disposition.
   - Clearly marked PROPOSED — NOT APPROVED; NOT EXECUTED.
   - Traceability and unresolved/provisional choices retained.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R38-REPORT.md`
   - Base and commit SHAs, exact changed paths, source sections, actual checks, NOT RUN checks, unresolved issues and deviations.

## Acceptance criteria

- R37-R01 through R37-R11 are each explicitly resolved, or a specific unresolved blocker is explained without weakening a governing invariant.
- No contradictory supersession path remains.
- Research execution, artifact publication, SPEC, outcome evidence, adoption and parent lineage cannot be silently cross-wired.
- All R20 adoption predicates and retry semantics are represented.
- Trigger/function enforcement claims match the actual level of detail supplied.
- Cycle freeze and recovery-link traceability match R16/R20.
- Public-reference safety claims are accurate.
- P-13 and the restore-barrier audit interpretation preserve the accepted boundaries.
- No Owner-reserved choice is silently decided.
- Exactly the two expected new files are added relative to this R38 task's execution-start HEAD.
- Complete diff is reviewed; privacy scan and pre-commit results are reported accurately, without bypass.
- No SQL, DB, Lab, runtime or Production checks are run.

## Required verification

Perform a static source-to-design review against R16/R18/R20/R36 and DL-032–DL-042; review the supersession transaction step-by-step against the partial unique index; trace each lineage FK and controlled-function check; and report all runtime/database checks as **NOT RUN**.
