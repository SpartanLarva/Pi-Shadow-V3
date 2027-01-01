# V3-RESEARCH-ARCH-001-R67 — F2/F3 implementation and V3-only synthetic Lab verification

**Task ID:** V3-RESEARCH-ARCH-001-R67
**Date issued:** 2027-01-01
**Issued by:** ChatGPT (within explicit Owner authorization)
**Priority:** P0

## Objective

Implement the accepted initial-profile F2 `rss.register_generation` and F3 `rss.finalize_generation` contracts against the existing F1 baseline, and verify the combined F1–F3 vertical slice with offline tests and synthetic integration tests in the isolated V3-only PostgreSQL 18.7 Lab environment. Record the Owner's L2 canonicalization decisions and the additional Lab authorization in the existing decision/state records.

## Context and authoritative inputs

Execution base: `01a1974d938223d75391a6a064154ca5ae5cc801`, the verified tip of `task/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1`. The R67 branch was created from this exact commit.

Read and follow:
- `PROJECT_ENTRY.md`, `PROJECT_INSTRUCTIONS.md`, `NEXT_ACTIONS.md`, relevant current-state sections and relevant decisions.
- `CLAUDE.md` and `handoffs/templates/REPORT_TEMPLATE.md`.
- `reviews/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-PROPOSAL-C1.md`.
- `reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-6.md`.
- `sql/rss_reserve_artifact_attempt.sql`, its F1 tests and R63-C1 evidence/report; inspect the actual schema, callers, producers, consumers, fixture and test paths relevant to F2/F3.
- The accepted decisions DL-070, DL-073–DL-083, DL-044, DL-059, DL-063–DL-066, DL-079 and the relevant R18/R20 material.

F1 is already implemented at commit `204ec50520891c884c923d0659327e0baa542996` and independently reviewed PASS WITH LIMITATIONS. Do not reimplement or alter F1 behavior. Include F1 regression coverage in the combined tests. A stale F1 source-header authority comment was noted by its independent review; correct it only if the exact correction is obvious from DL-070 and it can be done without changing executable behavior.

CONTRACT-6 is currently PROPOSED. Treat its clauses as the implementation specification for this bounded task only where they are consistent with the accepted decisions below and actual source evidence. Correct the known F2-R-11d inconsistency in the same implementation thread; do not create a separate documentary task or recursive review-record task. If a genuine contradiction with an Owner-approved decision or safety invariant is found, stop only the affected change and report the exact conflict.

## Owner decisions and authorization to record

The following are explicit Owner decisions/instructions from the current project conversation. Record them as new additive entries in `DECISION_LOG.md` (next IDs DL-084 and DL-085, after verifying the current tail); do not rewrite DL-079 or any historical decision.

### DL-084 — L2 canonicalization and first-artifact direction
1. **D-1 accepted:** RFC 8785 JCS over the restricted JSON value described by proposal C1; identifier `L2-CANON-1`.
2. **D-2 accepted:** strict profile rules from proposal C1: inspect raw number lexemes before conversion; reject `-0`, fractions, exponent notation and integers outside ±(2^53−1); require NFC or reject; no `null` in the hashed semantic value; preserve the other accepted restrictions in proposal C1. `null` or other values in `non_semantic` do not affect the digest because that section is not hashed.
3. **D-4 accepted:** add a `canonicalization` column to immutable `rss.artifact_kind_contract`; its value (initially `L2-CANON-1`) must match the canonicalization identifier inside the L2 semantic section.
4. **D-3 implementation direction:** do not create a separate generic member-list document/task. Define the first concrete L2 artifact file in this implementation (OHLCV is the intended first artifact, subject to verification of actual existing artifact semantics). Start with UTC timestamps represented as integer epoch values. Do not add calendar/session identifiers unless the actual artifact and R18 scope semantics require them. This is a first-artifact decision, not a claim that all future artifact kinds share the same fields.

### DL-085 — additional V3-only Lab authorization
The Owner explicitly authorizes use of the isolated V3-only Lab environment for the F1–F3 implementation and synthetic integration verification in this task, including necessary non-production schema, function, database-role/grant and synthetic test-fixture changes. This authorization expands DL-062's original F4-only Lab scope only for this bounded R67 work. It does not authorize V2 access, real/guarded/market data, Production, package installation, systemd/service registration, host configuration, TCP listeners, sudo/root or privileged workarounds. Preserve all existing Lab evidence and data; no destructive cleanup.

## Scope

1. Record DL-084 and DL-085, update the relevant `CURRENT_STATE.md` section and update the existing R66/F2-F3 row in `NEXT_ACTIONS.md` to reflect the now-authorized implementation. Do not create another state/ledger/process.
2. Correct CONTRACT-6 F2-R-11d in the same task: an immutable kind-contract row cannot change; exact replay is resolved at F2-6 before the later format-contract pair comparison. Preserve the existing result code, signature and check order.
3. Implement the minimum schema support required by DL-079 (i) and D-4 on `rss.artifact_kind_contract`: `format_contract_id`, `format_contract_version`, `definition_digest`, and `canonicalization`, with the required immutability and one controlled, reviewed writer path. Use existing project structure and conventions; do not invent a registry or parallel metadata store.
4. Add the first concrete L2 definition file for the selected OHLCV artifact using `L2-CANON-1`, the strict D-2 profile and UTC integer-epoch timestamps. Include the exact semantic bytes and independently reproducible SHA-256 `definition_digest`. Use existing mature dependencies/capabilities if already present; do not add a runtime dependency or create a general adapter/canonicalizer subsystem merely for this task.
5. Implement F2 and F3 per CONTRACT-6 and the accepted decisions, including the F2 format-contract pair comparison after the F2-6 exact-replay decision, current persisted-truth replay semantics, F5 conflict-hold integration, lock order, parent checks, barrier behavior, result codes and exact `rss.op_result` mapping.
6. Implement the S-4 database trust boundary for F2/F3 in the Lab: a dedicated publication role is the sole runtime-capable principal with EXECUTE; `PUBLIC` and `rss_writer` have no EXECUTE; the function-owner role is separate, non-login and non-invokable; no direct/transitive membership or `SET ROLE` route bypasses the boundary. Do not change F1/F4/F5/F6 grant intent.
7. Run offline tests and the relevant synthetic PostgreSQL 18.7 Lab tests for F2/F3 and the combined F1–F3 slice. Use the existing V3-only Lab cluster/database only after checking its identity, current state, catalog, ACLs and relevant row counts. Reuse existing harness/test patterns where possible; add only the smallest test code needed for F2/F3.

## Restrictions and safety

- V3-only, non-production, synthetic data only. No V2 resources, raw/guarded/market data, rollout, deployment or Production actions.
- Do not use sudo/root, privileged workarounds, install packages, register services/systemd, alter host configuration or open TCP listeners.
- Do not reuse or alter any V2 or pre-existing non-V3 resource. Do not delete, truncate, reset or clean up pre-existing Lab objects/data. Preserve before/after catalog and row-count evidence. If safe identity/isolation cannot be established, stop before writes.
- No adapter, broker, worker, pipeline or production runtime integration. O-2 adapter-side evidence and closure remain BLOCKED and are not a dependency for F1–F3.
- Do not change F1 behavior, existing signatures/result codes, accepted lock/check ordering, R18/R20 semantics, the territory invariant, Human Approval or the `approve.py` production gate.
- No destructive history/evidence changes, no secrets/private host/account/path details in the public repository, no force push and no publication to `main`.
- Ordinary implementation choices within this task are yours under DL-016. Do not ask the Owner for step-by-step approval. If an Owner-reserved conflict or real safety blocker appears, report only that blocker.

## Expected deliverables

- Additive decision entries DL-084 and DL-085 in `DECISION_LOG.md`.
- Updated relevant sections of `CURRENT_STATE.md` and `NEXT_ACTIONS.md`.
- Corrected CONTRACT-6 successor text in the same task branch (preserve the prior revision/history; do not overwrite a prior handoff).
- F2/F3 SQL implementation and the minimum schema/writer/grant changes, in existing `sql/` structure.
- First concrete L2 OHLCV definition file and digest evidence, in the existing appropriate definitions/evidence structure.
- Offline tests and Lab harness/tests/evidence for F2/F3 and F1–F3 regression.
- Channel B completion report with exact changed paths, commit SHAs, commands, actual test results, raw evidence hashes/locations, deviations, defects and residual risks.

## Acceptance criteria

1. DL-084 and DL-085 accurately capture the Owner decisions and the narrow Lab authorization; historical DL-079/DL-062 text is not rewritten.
2. The initial OHLCV L2 file conforms to the accepted canonicalization profile, uses UTC integer-epoch timestamps, and has a reproducible canonical byte sequence and SHA-256 digest matching the stored kind-contract row.
3. The kind-contract row carries the four required columns and is immutable under the implemented controlled writer model; no alternate write path bypasses review/validation.
4. F2 and F3 match CONTRACT-6 and all applicable accepted decisions, including exact replay ordering, result fields, SQLSTATE behavior, F5 integration and S-4 grants.
5. F2-R-11d is corrected without changing the actual F2-6 replay semantics or inventing a mutable kind-contract row.
6. F1 behavior and grants remain unchanged; the combined F1–F3 regression suite passes.
7. All applicable CONTRACT-6 §15 positive, refusal, replay, defensive and concurrency cases are covered by offline and/or Lab evidence; any NOT EXERCISED case is explicitly justified and not reported as passed.
8. PostgreSQL 18.7 Lab verification uses only the isolated V3-only environment and synthetic data; before/after identity, catalog, ACL and row-count evidence is preserved; no protected existing rows are removed or altered.
9. The pre-commit hook, full staged-diff review, privacy scan and `git diff --cached --check` are run on the exact staged state for each commit. Report actual results only.
10. No adapter/O-2 closure, Production action, or unapproved architecture expansion is claimed.

## Required verification

- Inspect actual F1/F2/F3 callers, producers, consumers, schema and existing Lab state before editing.
- Run the full relevant offline test command(s), mutation checks for critical guards where appropriate, and the complete synthetic PostgreSQL 18.7 F1–F3 test matrix.
- Verify concurrency/transaction behavior with separate sessions where required; verify rollback and no-write properties by before/after state.
- Verify S-4 privileges from PostgreSQL catalogs, including PUBLIC, rss_writer, owner role and transitive role-membership/SET ROLE paths.
- Independently recompute the L2 canonical bytes and digest from the committed file; compare with the persisted row.
- Capture catalog definitions, ACLs, relevant row counts and test outputs as raw evidence, with SHA-256 hashes. Do not replace raw evidence with summaries.
- Before every commit, read the complete staged diff, run the project hook without bypass, privacy scan and whitespace check; then push only this task branch under DL-016.
