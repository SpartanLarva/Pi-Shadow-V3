# V3-RESEARCH-ARCH-001-R39 — Supersession reachability and recovery-conflict corrections

**Task ID:** V3-RESEARCH-ARCH-001-R39  
**Date issued:** 2026-12-24  
**Priority:** P0  
**Issued by:** ChatGPT (architectural integrator)

## Objective

Resolve the remaining end-to-end design defects identified in the independent R38 review. Produce a new append-only R39 corrected draft and report. This remains a documentation/design task only.

## Governing context

- R38 draft: reviews/V3-RESEARCH-ARCH-001-R38-POSTGRES-DDL-CORRECTED-DRAFT.md
- R38 report: handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R38-REPORT.md
- R38 independent review: reviews/V3-RESEARCH-ARCH-001-R38-INDEPENDENT-REVIEW.md on review/V3-RESEARCH-ARCH-001-R38-independent-review, commit c4c34f8e864c1d9d9e0f0d813145b4536686de35
- Governing logical sources: R16, R18, R20, R36 and DL-032–DL-042.
- R38 task execution-start HEAD: 753f19010c23b379badc91b0c995d6862b41ba07.
- R38 task commit: 0f1af855cae497661f7a95c2221ed8168322f83c.

R38 is a substantial improvement, but independent verdict is FAIL — REVISION REQUIRED because F3R cannot be reached through F1, the different-digest recovery conflict path is internally inconsistent, and the candidate check_slot_state guard has an apparent deterministic decoding defect.

## Scope

Create a complete append-only corrected design draft based on R38. Do not edit R37, R38, their reports or reviews.

### A. F1 / F3R reachability — R38-R01 (CRITICAL)

R38 F1 step 10 returns REUSED_FINALIZED_GENERATION whenever a FINALIZED generation exists and never creates a new attempt. F3R requires a new current RUNNING attempt and a DRAFT generation. Therefore no normal defined path can reach F3R.

Correct this end-to-end, not only the F3R transaction:
- Preserve R20 §4.1 normal precedence: for an ordinary identical request, an eligible FINALIZED generation is reused; do not make every repeated request a replacement.
- Define a distinct, explicit replacement-intent path or prove that supersession must remain unavailable until an Owner decision. Do not silently add a general bypass.
- If presenting a candidate replacement path, specify its exact intent signal, caller/role boundary, idempotency scope and result shape, fence allocation, attempt parent, retry behavior, conflict behavior, lock order, and all transaction boundaries.
- Show how it creates the current RUNNING artifact-production attempt and DRAFT generation required by F3R while preserving DL-040's exact-one research-execution parent.
- Show the full path from request → reservation → computation/verification → generation registration → F3R, including races with ordinary reuse, another replacement request, conflict hold, stale attempts and failed attempts.
- Preserve the one-FINALIZED partial unique index and R38 F3R demote-before-promote ordering.
- Do not silently decide whether P-26 identical-content supersession is Owner-approved. Keep it explicitly provisional and present the decision dependency if the route relies on it.

### B. P-29 different-digest recovery conflict transaction — R38-R02

R38 F2 step 6 routes a different-digest recovery candidate to F5 before inserting the new generation, but F5's CONTENT_DIGEST_MISMATCH incident requires two existing generation IDs, including the candidate generation that does not yet exist.

Resolve the transaction/incident consistency:
- Specify a valid ordering and record shape that satisfies the current incident FK/CHECK constraints, or propose a clearly labelled schema alternative.
- If inserting a DRAFT generation before F5, state what is committed, its transition/state, how the attempt is closed or retained, how the slot enters CONFLICT_HOLD, and how the evidence remains append-only.
- Keep the substantive Owner decision on whether a different-digest recovery replacement may be allowed unresolved (P-29); this task is to make the conservative conflict path coherent, not to decide the policy.
- Never auto-recover, auto-finalize, delete or rewrite a quarantined generation.

### C. Candidate check_slot_state guard — R38-R03

- Remove the initializer that passes to_jsonb(NEW)->>'artifact_key' to decode(...,'hex') before assigning the typed NEW.artifact_key.
- Use the typed trigger record field directly or provide a correct per-table trigger argument contract.
- Recheck the trigger attachment and update the known-weakness disclosure accurately.
- Candidate PL/pgSQL remains NOT PARSED / NOT EXECUTED.

### D. Replacement intent versus ordinary reuse — R38-R04

- Make the ordinary reuse and explicit replacement operations distinct in the contract and idempotency behavior.
- Do not allow caller-controlled generic bypass of finalized reuse.
- If a role/authority or Owner decision is required to permit replacement, state it as unresolved rather than inventing the role or approval workflow.
- Preserve P-13 requester identity separation and DL-040 lineage.

## Restrictions

- Design/documentation only.
- No SQL parsing or execution, psql, PostgreSQL server, database, test cluster, Lab, runtime, services, packages, adapter, journal writer, migration, configuration, or Production activity.
- No raw/guarded market data, credentials or private runtime records.
- Do not modify R16, R18, R20, R36, DL-032–DL-042, R37, R38, their reports/reviews, main or development/v3-build.
- Do not decide P-26 or P-29 on the Owner's behalf.
- Do not change external checkpoint journal authority or introduce a PostgreSQL journal/recoverability projection.
- Preserve all historical evidence and lineage.

## Expected deliverables

1. reviews/V3-RESEARCH-ARCH-001-R39-POSTGRES-DDL-REACHABILITY-CORRECTED-DRAFT.md
   - Complete append-only corrected draft based on R38.
   - Explicit change map for R38-R01…R38-R04.
   - P-26 and P-29 remain PROPOSED / OWNER DECISION REQUIRED where applicable.
   - Status PROPOSED — NOT APPROVED; NOT EXECUTED.
2. handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R39-REPORT.md
   - Base and commit SHAs, exact paths, source sections, actual checks, NOT RUN checks, unresolved issues and deviations.

## Acceptance criteria

- The replacement path is reachable from a defined API/controlled writer, or explicitly marked blocked pending an Owner decision; no unreachable precondition chain is claimed resolved.
- Ordinary finalized reuse remains the default for ordinary identical requests.
- Replacement intent, idempotency, fencing, retries, conflict handling and concurrency are fully traced.
- F3R's unique-index-safe transaction remains intact.
- Different-digest recovery conflict can create a valid incident satisfying all FKs/CHECKs, without deciding whether different-digest recovery is allowed.
- check_slot_state no longer performs the defective bytea decode and remains clearly NOT PARSED.
- DL-040 exact-one parent, R20 §4.1 precedence, R18 identity and append-only history are preserved.
- Owner-reserved choices are not silently decided.
- Exactly two new deliverable files are added relative to R39 execution-start HEAD.
- Complete diff is reviewed; privacy/pre-commit checks are accurately reported without bypass.
- No SQL, DB, Lab, runtime or Production checks are run.

## Required verification

Perform a state-path reachability proof from F1 through F2 to F3R; a statement-by-statement unique-index check for F3R; a transaction/foreign-key proof for the P-29 incident path; and a static re-read of all affected signatures, idempotency shapes, lock order and trigger attachments. All runtime/database checks remain NOT RUN.
