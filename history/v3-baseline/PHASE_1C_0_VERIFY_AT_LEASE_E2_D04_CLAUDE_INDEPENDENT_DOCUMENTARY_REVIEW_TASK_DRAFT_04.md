# Phase 1C-0 / E2-D04 — Claude Independent Documentary Review Task (DRAFT 0.4)

**Purpose:** Full independent documentary review of the R10.9 candidate
package after the R10.8 review findings. This is a documentary review
only; it is not owner approval, G0 closure, D6.6b approval, implementation
authorization, or production authorization.

## 1. Exact review set

Read every line of each of these seven documents. Do not substitute
summaries, diffs, grep output, prior review reports, or partial sections
for full reading:

1. `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_22.md`
2. `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_06.md`
3. `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R10.9.md`
4. `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_058.md`
5. `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_43.md`
6. `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_04.md`
7. `SHA256SUMS_R10.9_CANDIDATE.txt` (verify the seven document entries; do not hash the manifest as an entry).

For each file report: exact filename, line count, byte count, SHA-256,
`FULL READ: YES/NO`. If any file is absent, truncated, or differs from
the manifest, stop the completeness claim and report the exact issue.

## 2. Permitted access and strict limits

The owner has authorized a narrowly bounded read-only documentary review
of the exact named files after they are uploaded to the designated
`/tmp/Project` document folder. Permitted operations are limited to
listing the exact named files, reading their contents, counting lines
and bytes, computing SHA-256, and comparing the six document hashes to
the manifest.

No repository inspection, git commands, source-code searches, DB access,
runtime/service inspection, systemd manager/API calls, `/proc`, process
inspection, permissions/ACL/mount inspection, tests, network calls,
file edits, renames, uploads, commits, pushes, or any other Lab operation
is authorized. Do not inspect unrelated files or directories. If the
exact files are not present in the designated folder, report `NOT
AVAILABLE` and stop; do not search elsewhere.

## 3. Review questions

A. **Master current authority**
- Header and §3.1 identify R10.9 / Register 0.58 / Sheet 0.42 (suffix 43) /
  Contract 2.2 / Proposal 0.6.
- §3.1 accurately carries all accepted decisions:
  HD-E2-09; RUNNING-01; ABORT-02; UNIT-IDENTITY-03; ORDER-04 Option A;
  UNIT-SCOPE-05 Option B; OS-level sole-writer; same-writer
  `recover_uncertain()` responsibility.
- Lab systemd 259.5/API introspection is OWNER-REPORTED VERIFIED, while
  actual method invocation, effective authorization and end-to-end
  attestation remain OPEN.
- Current package inventory and supporting broker file identity match
  exact bytes/hash/line count.
- Historical closeouts are clearly historical; duplicate numeric section
  identifiers and stale unbounded “Current”/“Next task” claims are absent
  from the historical closeout range.
- R8.1 `ExecStartPre=!` / same-principal helper model is explicitly
  historical and NOT ADOPTED; current helper boundary is consistent with
  Contract §§4.3 and 6.
- The absent broker adjudication file is not treated as current evidence.

B. **Contract 2.2**
- Normative body §§1–11 and current decision supplement §19 are clearly
  distinguished from historical revision records §§20–21 and current
  revision record §22.
- Normative section IDs and every current cross-reference resolve
  uniquely.
- `recover_uncertain()` responsibility remains separate from invocation
  permission and mutation authority.
- Option B pending activation and permanent non-reuse semantics are
  preserved.
- Coordinator/helper crash after activation and before durable append
  remains fail-closed until release/unload is proven.
- Three-way recovery evidence classification remains OPEN; no capability
  is inferred.

C. **Proposal 0.6 and broker support**
- Recovery references use Contract §§4.1 and 7; Option B references use
  Contract §19.1 only for the identity-scope decision.
- Broker supporting Contract Draft 0.4 is cited only for §§2 and 4.
  Its §3 candidate launch/helper sequence is explicitly NOT ADOPTED and
  is not relied on for helper credentials, `ExecStartPre=!`, or execution
  under the leased target UID.
- The coordinator/helper pre-append crash row is correctly formatted and
  consistent with the normative Contract failure table.
- Historical Draft 0.4/0.5 pointers are explicitly snapshot-time records.

D. **Register 0.58 and Sheet 0.42**
- Current pointers are at the top and match the current package.
- Historical pointers/statuses are labeled as historical/superseded.
- No stale section-5 Draft 0.2 next-step or old “current contract” wording
  is presented as current.
- The missing broker adjudication file is explicitly unavailable and
  not used as evidence.
- The accepted decisions and OPEN/NOT APPROVED gates match Contract and
  Master.

E. **Cross-document and gate consistency**
- Evidence, owner decisions, derived design proposals and production
  authorization remain distinct.
- No new path, account, UID/GID, unit mechanism, permissions, ACL,
  capabilities, store/schema, helper process mapping or recovery procedure
  is silently selected.
- Exact gate status remains: HD-E2-01...08 OPEN; HD-E2-09 and accepted
  E2-D04 decisions ACCEPTED; E2-D04 OPEN; G0-VAL-E2 OPEN; G0 OPEN;
  D6.6b NOT APPROVED; pre-start Ledger append NOT AUTHORIZED.
- No document implies implementation, runtime, permission or production
  authority.

## 4. Required report format

1. Overall verdict: `PASS`, `PASS WITH FINDINGS`, or
   `FAIL — MATERIAL FINDINGS`.
2. Exact inventory table with FULL READ status, line count, bytes and
   SHA-256 for all seven files.
3. Findings table with ID, severity, exact document/section/line,
   evidence, impact and minimum correction.
4. Confirmed alignments A–E above.
5. Explicit limitations and any deviation from this task.
6. Final gate/status statement.

Do not edit any file. Do not repair findings during the review. Return
the report only. No owner approval or implementation authorization is
created by a PASS verdict.
