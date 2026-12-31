# V3-RESEARCH-ARCH-001-R66-R2-C1 — Correct identity evolution, PostgreSQL ACL and validator provenance

**Task ID:** V3-RESEARCH-ARCH-001-R66-R2-C1
**Date issued:** 2027-01-01
**Base:** `fdfa7677886d19c7b5bccbaa4f771adbdaa1befa`
**Task type:** bounded documentation/evidence correction only.

## Objective

Correct three material issues found in the independent review of R66-R2. Preserve the integrated architecture direction where it survives scrutiny; do not broaden into a general redesign.

## Finding 1 — Format-set revision, slot identity and R18/DL-044 interaction (blocking)

The proposal says a new physical format revision can serve new slots without changing semantic identity. But F1 uses `artifact_key` as the slot primary key and reuses an existing slot for the same canonical request. Its pin is set only on slot insertion. Since R18 §4 excludes physical format from semantic request identity, a format-only change does not produce a new `artifact_key`; therefore a subsequent request with the same semantic identity returns to the old slot and old revision.

Additionally, DL-044 treats a different content digest for the same `artifact_key` as a conflict. A different physical encoding can produce a different digest for the same semantic request. The proposal must not assume that a new revision/new slot is available for that same request.

Required:
1. Trace exact F1 insert/conflict/idempotency behavior from source and DL-070, and the R18 semantic identity rules.
2. Give a concrete lifecycle example: first request/slot/revision A; later format-set revision B; same semantic request; determine exact F1 result and which revision is pinned; then attempt a different physical representation and determine exact F2/DL-044 outcome.
3. Compare only source-supported possible resolutions, including:
   - whether the same semantic artifact can have multiple representation generations under current DL-044 (likely no);
   - whether the format revision should be immutable at kind-contract level and a new semantic contract version be required (identity impact must be explicit);
   - whether a representation identity dimension or separate representation-key/record is required (this would be a new architectural/persistence mechanism and cannot be smuggled in);
   - whether current rules intentionally mean one physical representation per semantic artifact key, in which case say so and narrow the recommendation.
4. Do not claim that a revision pin solves physical-format evolution for the same artifact request unless proven.
5. Preserve DL-044 and R18 as accepted unless a successor decision is explicitly proposed. Do not edit decision records.

## Finding 2 — PostgreSQL function-owner and ACL semantics (blocking for D-3/D-7 wording)

The proposal says exactly the publication role has EXECUTE on F2/F3. Both functions are specified as SECURITY DEFINER owned by `rss_owner` in CONTRACT-5 §1. PostgreSQL function owners have inherent owner privileges; the catalog gate must account for that and must not confuse explicit ACL entries with effective principals.

Required:
1. Distinguish runtime-capable principals from object-owner authority.
2. Specify how the function owner is made non-login/non-invokable by application principals and how membership/SET ROLE paths are excluded, without assuming the actual deployed role state.
3. Account for PUBLIC, explicit grants, inherited role membership, default privileges, schema USAGE, superusers and administrative/owner powers.
4. Correct the §8 catalog pass criteria so it proves the intended runtime boundary and reports unavoidable administrative powers separately. Do not claim that a catalog query can eliminate superuser authority.
5. Do not choose actual credentials, host, OS account or deployment topology.

## Finding 3 — Per-generation validator provenance (material contract gap)

The proposal defines validation as including an exact validator identity/build, but §4.4 and U-5 admit that no per-generation validator identity is persisted. A release manifest plus `verified_at` does not uniquely bind a particular generation to the exact build when builds/rollouts can overlap or history changes.

Required:
1. Trace existing R18 identity/provenance and R20 evidence mechanisms for a possible place to bind validator identity/build to a generation.
2. Determine whether the adapter release manifest plus a durable, immutable, attempt-correlated execution record can establish the link using an existing mechanism. Do not invent such a mechanism if none exists.
3. If a new column/sidecar/evidence record is required, identify it as a new persistence mechanism requiring a separate decision; do not add it.
4. Reconcile §7.1's "exact validator identity" claim, §4.4, U-5, and D-7. Either provide a proven auditable binding or explicitly narrow the guarantee and identify what O-2 can and cannot establish. Do not describe self-attestation as independent proof.
5. Preserve separation between format conformance, scientific validation, economic evaluation and production approval.

## Deliverables

1. Edit only the existing R66-R2 proposal in place, updating the affected sections and cross-references.
2. Edit only the existing R66-R2 Channel B report in place to record the corrections and any remaining blockers.
3. Keep the document PROPOSED. O-2 remains BLOCKED. No Owner decision is recorded.
4. Add a concise independent-review findings disposition in the proposal: finding, evidence, correction or unresolved status.

## Restrictions

- Documentation/research only. No code, SQL, DDL, database, PostgreSQL, Lab, runtime, tests, benchmarks, host/filesystem inspection, payload bytes, real/guarded/market data or Production activity.
- Do not edit `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`.
- Do not create a new registry, representation layer, table, column, sidecar, adapter, role, grant, service or configuration.
- Do not change accepted R18, DL-044, DL-072, DL-073, DL-075, DL-076 or F1/F2/F3 signatures/results. Any possible successor change must be described as a proposal only.
- No PR, merge, main or development changes.

## Acceptance criteria

- The format-set example follows actual F1 code and exposes the same-key/old-pin behavior.
- The proposal no longer claims physical format evolution for an unchanged semantic key unless a supported mechanism is demonstrated.
- R18/DL-044 interaction is explicit and not silently reinterpreted.
- ACL evidence distinguishes runtime principals from function owner and privileged administrators.
- Validator build identity is not called per-generation verified unless an immutable attempt/generation-correlated evidence path exists.
- Any additional persistence/security mechanism is identified as a separate reserved decision, not silently selected.
- Full staged diff reviewed; privacy scan and required pre-commit hook pass without bypass.
- Report exact commit, parent, changed paths and actual checks.

No tests or runtime verification are authorized or expected.
