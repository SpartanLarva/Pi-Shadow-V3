# V3-RESEARCH-ARCH-001-R68 — F1 Y09 first-reservation concurrency correction

**Task ID:** V3-RESEARCH-ARCH-001-R68
**Date issued:** 2027-01-01
**Issued by:** ChatGPT (independent architectural reviewer)
**Priority:** P0

## Objective

Diagnose and correct the F1 first-reservation concurrency defect exposed by R67 Y09, preserving the accepted F1 API, result mapping, lock/check order and all existing identity, idempotency, parent and conflict-hold semantics. Prove the correction with repeated six-caller contention tests and the unchanged R63 regression harness in the isolated V3-only PostgreSQL 18.7 Lab.

## Context and verified starting point

- Base and execution-start HEAD: `fbbabcf874e63226064af5b79da2723645f889f2` (R67 task tip).
- R67 independent review: `reviews/V3-RESEARCH-ARCH-001-R67-INDEPENDENT-REVIEW.md`, review commit `8ef5b3f317dfdbfcd6f41388541660c9e9411ad9` on `review/V3-RESEARCH-ARCH-001-R67-independent-review`.
- R67 report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R67-REPORT.md`.
- F1 source: `sql/rss_reserve_artifact_attempt.sql`, byte-identical to the R67 execution base.
- Existing Y09 case: `sql/r63_f1_pg_lab_harness.py`, concurrency() / Y09. Six simultaneous callers for one new request, each with a distinct idempotency key, must yield exactly one `RESERVED`, five `ATTACHED_TO_ACTIVE`, one attempt and fence 1.
- R67 observed Y09 failure: some callers received native SQLSTATE 23505 on `artifact_publication_slot_artifact_key_spec_binding_key` instead of `ATTACHED_TO_ACTIVE`; the separate probe observed this in 4 of 8 repetitions, including with a 1.5-second hold. The R63 harness had previously reported Y09 PASS, but the introduction time of the race is NOT PROVEN.
- Diagnostic lead, not a pre-decided fix: F1 uses `INSERT ... ON CONFLICT (artifact_key) DO NOTHING`, while `rss.artifact_publication_slot` also has unique constraints on `(artifact_key, spec_binding)` and `(artifact_key, spec_id)`. The reported 23505 is on the former secondary unique constraint, not the explicit conflict target. Prove the exact PostgreSQL behavior before changing code.

## Authority and Lab authorization

The Owner explicitly stated in the 2027-01-01 project conversation: “да имате пълното разрешение за използване на лаб както е угодно” (“you have full permission to use the Lab as you see fit”). This is explicit authorization for the V3-only non-production Lab verification necessary for this bounded correction. Record it additively as the next available decision (DL-086) without rewriting DL-062 or DL-085.

The authorization is limited by the standing project safety rules: isolated V3-only Lab, PostgreSQL 18.7, synthetic data only, no V2, no raw/guarded/market data, no Production, no package installation, systemd/service registration, host configuration, TCP listener, sudo/root or privileged workaround. Preserve existing evidence and all pre-existing Lab objects/data. No cleanup/deletion of R67 iteration databases or roles is authorized. If the V3-only identity/isolation cannot be proved, stop before writes.

## Scope

1. Re-read the current entry guide, relevant state/decision records, F1 source and callers, R63 harness, F1 independent review, R63 report/evidence and R67 Y09 evidence. Trace the actual table constraints and every F1 caller that may be affected.
2. Establish the exact race mechanism. Run a baseline stress measurement on the current F1 source in a fresh V3-only synthetic test database: repeat the six-caller Y09 scenario enough times to quantify the failure rate, using the same success predicate as the existing Y09 case. Do not alter the pre-existing R67 databases.
3. Select the smallest correction consistent with the accepted F1 contract and existing lock/check order. The secondary unique constraint conflict is a diagnostic lead only. Do not add a new persistence mechanism, registry, table, column or general concurrency layer. Do not add an advisory lock ahead of the slot lock unless you first prove that it preserves the accepted lock order and cannot deadlock with F2/F3/F4/F5/F6.
4. Preserve F1 P0 barrier precedence, early rejections, parent validation, idempotency semantics, existing-slot identity comparison, active-hold precedence, finalized reuse, attach and new-attempt behavior, fence semantics, result codes/fields and native error behavior outside the corrected race.
5. Add deterministic/repeated concurrency coverage for Y09. Keep the existing R63 Y09 case intact as the acceptance oracle; add a separate probe or a bounded stress loop if needed. Also preserve and rerun Y01–Y08 and the full unchanged R63 harness.
6. Verify that only intended F1 source/test/harness paths change; F2/F3, F4/F5/F6 and their grants remain unchanged. If a necessary shared change is identified, justify it and keep the diff minimal.
7. Update the appropriate existing state and next-action records after verified results. Do not create a recursive review task or a new evidence ledger.
8. Return a Channel B report with exact changed paths, commit SHAs, baseline and post-fix measurements, commands, actual test results, raw evidence hashes/locations, deviations, defects and residual risks.

## Restrictions

- No changes to F2/F3 semantics or source unless a proven dependency makes one strictly necessary; if so, explain before expanding scope.
- No changes to F1 signature, accepted result-code set or `rss.op_result` mapping.
- No weakening of uniqueness constraints, parent/identity validation, idempotency guarantees, conflict-hold precedence or P0 barrier behavior.
- No generic exception handler and no swallowing/relabeling of unrelated SQLSTATEs.
- No destructive cleanup, DELETE, TRUNCATE, reset, history rewrite, force push or publication to `main`.
- No V2, real/guarded/market data, Production, root/sudo, package/service/host/TCP changes or secrets in the public repository.
- Keep the existing five R67 iteration databases and two roles untouched; create only the minimum new V3-only test database/resources required and preserve them as evidence unless an explicit later cleanup task authorizes deletion.
- Do not claim the race is newly introduced by R67; the introduction time is unknown.
- Ordinary implementation choices within this task are covered by DL-016. Do not ask the Owner for step-by-step approval.

## Expected deliverables

- Additive DL-086 recording the Owner's explicit V3-only non-production Lab authorization for bounded implementation and synthetic verification tasks, with all standing exclusions retained.
- Minimal F1 SQL correction, if the baseline measurement confirms the reported race.
- Tests/probe that reproduce the baseline failure and demonstrate the corrected behavior.
- Full unchanged R63 harness results and repeated Y09 post-fix results.
- Preserved Lab evidence: cluster/database identity, catalog/ACL/row-count snapshots, raw harness/probe output and SHA-256 hashes, no TCP listener before/after, and confirmation that pre-existing databases/objects were not changed.
- Updated `CURRENT_STATE.md` and `NEXT_ACTIONS.md` after verification.
- Channel B completion report.

## Acceptance criteria

1. The baseline reproduces the Y09 defect on the unmodified F1 source, or a clear evidence-based explanation is provided if it no longer reproduces.
2. The exact unique-index conflict mechanism is demonstrated, not merely inferred from the error name.
3. The smallest correction eliminates the Y09 23505 outcome without weakening any existing unique constraint or accepted F1 semantics.
4. Repeated six-caller tests after correction produce one `RESERVED`, five `ATTACHED_TO_ACTIVE`, exactly one attempt and fence 1 on every repetition; target at least 20 independent repetitions with deliberate contention.
5. The unchanged R63 harness passes all its applicable cases: no FAIL; Y09 PASS; IC09 remains explicitly NOT EXERCISED and X04/X05 remain OBSERVED as outside-contract cases.
6. All existing offline F1 tests and the full `sql/` offline suite pass; relevant mutation checks catch the corrected race behavior.
7. F1/F4/F5/F6 grants and all F2/F3 source/behavior are unchanged.
8. The isolated V3-only Lab is used with synthetic data only; before/after evidence proves pre-existing databases and objects remain unchanged. No prohibited host or production action occurs.
9. For every commit, the full staged diff is read before commit; project pre-commit hook, privacy scan and `git diff --cached --check` run on the exact staged state. Report actual outcomes only.
10. No cleanup, deletion or claim of full production readiness is made.

## Required verification

- Inspect the unique constraints and indexes on `rss.artifact_publication_slot`, the exact F1 insert statement, and PostgreSQL's actual conflict-target behavior under concurrent inserts.
- Baseline and post-fix use the same Y09 success predicate. Record number of repetitions and all per-caller outcomes.
- Run the complete unchanged `sql/r63_f1_pg_lab_harness.py` against the fresh V3-only synthetic database, with the required `ensure_base` precondition and in the documented order.
- Run all relevant offline tests and the full `sql/` suite.
- Confirm exactly one slot and attempt per key, correct idempotency rows, no partial parent/slot writes, and no unrelated 23505/SQLSTATE behavior changed.
- Compare F1 source, grants and relevant schema/catalog against the R67 base; compare pre-existing Lab catalog digests and row counts before/after.
- Preserve raw output and hashes; do not replace raw evidence with summaries.
