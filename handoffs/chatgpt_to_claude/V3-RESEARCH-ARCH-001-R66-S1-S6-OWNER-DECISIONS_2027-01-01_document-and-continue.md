# V3-RESEARCH-ARCH-001-R66-S1-S6-OWNER-DECISIONS — Record accepted Owner decisions and advance the next documentary task

**Task ID:** V3-RESEARCH-ARCH-001-R66-S1-S6-OWNER-DECISIONS
**Date issued:** 2027-01-01
**Issued by:** ChatGPT (architectural integrator; Owner decisions supplied explicitly in the current conversation)
**Priority:** P0

## Objective

Record the Owner's explicit acceptance of S-1 through S-6 as bounded, append-only decisions in the canonical repository records, and prepare the accepted F2 format-pair comparison as a documentation-only successor to CONTRACT-5. Mark S-7 as FUTURE CANDIDATE without commissioning or designing any mechanism, then advance the next unblocked documentary action.

## Context

Canonical repository: `SpartanLarva/Pi-Shadow-V3`.

Execution base and current task-branch tip at issuance: `fc0576b5acd552b61b9e5aa5a80dcfffba8a7668`, branch `task/V3-RESEARCH-ARCH-001-R66-R3-C1-R1-C2-R1-R1-R1-review-record-sync`. Verify the remote branch head and expected base before writing; stop on any mismatch.

Primary source and prior proposal:
- `reviews/V3-RESEARCH-ARCH-001-R66-R3-FINAL-DOCUMENTARY-CONSOLIDATION.md` §§4–9.
- `reviews/V3-RESEARCH-ARCH-001-R66-R2-INTEGRATED-PUBLICATION-ARCHITECTURE-PROPOSAL.md` §§3–10.
- `reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-5.md`.
- `DECISION_LOG.md` DL-072–DL-077.
- `CURRENT_STATE.md` §§20EP–20ES.
- `NEXT_ACTIONS.md` rows 136–140.
- `CLAUDE.md` §§3–5 and the existing task/report templates.

Owner decisions, explicitly given in the current conversation:

1. **S-1 accepted.** Accept only the temporal change to DL-073 (2): approve architecture/contract first; then implement the adapter/source in separately scoped, approved non-production work; O-2 remains BLOCKED until evidence and independent review; the Owner separately decides closure. All other O-2 conditions remain unchanged. No implementation or production authority.
2. **S-2(i) accepted.** Add `format_contract_id`, `format_contract_version`, and `definition_digest` (SHA-256 of the canonical semantic section) to the immutable `rss.artifact_kind_contract` row, and establish one controlled, reviewed writer path for kind-contract records. No SQL or implementation authorization.
3. **S-2(ii) accepted — Variant B.** Retain REP-1 for the first slice: exactly one physical representation per semantic key. This is a current limitation, not an eternal prohibition. Multiple physical representations remain a future possibility requiring a separately justified representation-identity design.
4. **S-2(iii) accepted.** Separate semantic conformance definition from validator implementation/build/release identity: L2 semantic definition is immutable and digest-bound; semantic changes create a new logical contract version and digest; validator code/build/package/release changes do not change semantic identity if verdict semantics are unchanged; validator semantic version belongs in the semantic section; validator build/release is pinned in the adapter release manifest outside the DB. The exact canonical form of the L2 semantic section remains undefined and is the next documentation task.
5. **S-3 accepted — Variant A.** Amend F2-11 and §§7/7.2 so F2, after F2-6 exact replay, compares supplied `p_format_contract_id` and `p_format_contract_version` with the pair in the `artifact_kind_contract` row referenced by the slot. On mismatch use existing `REJECTED_FORMAT_CONTRACT`. No F2 signature, result-code set or `rss.op_result` mapping change. F1 unchanged. This is specification/documentation acceptance only.
6. **S-4 accepted.** A dedicated publication role is the sole runtime-capable DB principal for F2 `rss.register_generation` and F3 `rss.finalize_generation`; `PUBLIC` and `rss_writer` have no EXECUTE; owner role is separate, non-login and non-invokable; no direct/transitive membership or SET ROLE path bypasses the boundary. Existing grant intent for F1/F4/F5/F6 unchanged. Architecture decision only; no role/GRANT/REVOKE execution.
7. **S-5 accepted — Variant A.** Accept process/credential/storage requirements without selecting infrastructure: distinct identifiable OS/process identity for adapter; DB credentials accessible only to adapter process; staging/final storage permissions allow adapter writes and others only required read-only access; reviewed adapter build with pinned L2/L3 definitions and release manifest; adapter stoppable/drainable before restore barrier opens; unregistered published objects retained and handled under R20, with no automatic adoption or deletion. Actual host, OS user, credential mechanism and filesystem remain for a separate decision on an approved non-production environment. No config or production changes.
8. **S-6 accepted — Variant A.** Adopt R66-R2 §8 O-2 closing standard. SRC, CAT, HST, RUN and REV must each pass their own criteria using actual source, PostgreSQL catalog, approved non-production host and runtime evidence; preserve raw evidence and obtain independent review. CAT-1e unavoidable administrative powers are reported as accepted administrative authority, not claimed eliminated. PRV-1 (no per-generation binding of validator build/verdict) is reported as a limitation, not proof and not a passed guarantee. S-6 does not close O-2; closure requires evidence and a separate Owner decision. No production authorization.
9. **S-7 not commissioned.** It remains FUTURE CANDIDATE only; no mechanism, design task or implementation is to be created now.

## Scope

1. Verify the base, branch, exact source files and relevant current records. Do not broaden into a repository audit.
2. Add append-only Owner decision entries DL-078 through DL-083 (or the next available consecutive DL numbers if the log has advanced) for S-1, S-2(i)–(iii), S-3, S-4, S-5 and S-6. Record exact scope, dependencies, and explicit non-authorizations. Do not record S-7 as an accepted architecture decision.
3. Create CONTRACT-6 as an append-only successor to CONTRACT-5, preserving CONTRACT-5 unchanged. Apply only the accepted S-3 F2 format-pair comparison to F2-11 and §§7/7.2, with the exact ordering and mismatch behavior above. Explicitly state that CONTRACT-6 remains a proposed contract document pending independent review and does not authorize implementation. Preserve all unrelated signatures, result codes, field mapping, replay behavior, lock/check order and safety constraints.
4. Append a new CURRENT_STATE section (next available §20E*) recording S-1…S-6, S-7 FUTURE CANDIDATE, the exact remaining blockers, and the fact that no implementation/runtime/host/DB/production action occurred.
5. Update NEXT_ACTIONS row 138 to DONE — OWNER-ACCEPTED (S-1…S-6 recorded; S-7 not commissioned). Update row 139 to OPEN / NOT STARTED as the next documentation task defining the canonical L2 semantic section, now unblocked by S-2(iii). Keep row 140 unchanged. Preserve all earlier R66-R3/C1 review verdicts.
6. Provide one Channel B report with exact changed paths, commit SHAs, actual checks and remaining limitations.

## Restrictions

- Do not change production code/configuration or perform production-affecting actions.
- Do not execute SQL/DDL, SQL parsing, database operations, PostgreSQL, Lab, runtime, tests requiring a host, or real/guarded data reads.
- Do not create DB roles, grants, revokes, credentials, services, registries, adapters, storage paths or infrastructure.
- Do not select a concrete non-production host, OS user, credential mechanism or filesystem.
- Do not invent S-7 design or create persistence for validator provenance, multiple formats, or representation identity.
- Do not change F1 or any F2/F3 signature, result-code set or `rss.op_result` mapping.
- Do not silently accept the R66-R2 proposal as a whole. Only S-1…S-6 decisions explicitly listed above are accepted. R66-R2 remains PROPOSED outside those bounded decisions.
- Do not change historical R66-R3/C1 review verdicts. In particular, Owner acceptance of S-1…S-6 does not retroactively accept R66-R3, C1 or C1-R1-C2.
- Preserve O-2 as BLOCKED until its evidence gate and separate Owner closure decision. Do not represent S-6 as closure.
- Preserve CONTRACT-5 unchanged. Do not claim CONTRACT-6 is an accepted implementation baseline.
- No new tracking systems or recursive review-record tasks. One bounded independent review at the natural completion point is sufficient; do not create a follow-up task merely to record that review.

## Expected deliverables

- Append-only updates to `DECISION_LOG.md` (DL-078 onward).
- New `reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-6.md`.
- Append-only update to `CURRENT_STATE.md`.
- Accurate update to `NEXT_ACTIONS.md`.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-S1-S6-OWNER-DECISIONS-REPORT.md`.

## Acceptance criteria

1. Each of S-1…S-6 is recorded accurately and independently traceable to this explicit Owner acceptance; no proposal is promoted beyond its accepted scope.
2. S-2(i), S-2(ii), and S-2(iii) are distinct and all exact details above are retained.
3. CONTRACT-6 applies S-3 only after F2-6 exact replay, compares the pair against the slot-referenced kind-contract row, and uses only the existing `REJECTED_FORMAT_CONTRACT` on mismatch.
4. CONTRACT-5 remains unchanged; CONTRACT-6 remains proposed pending independent review and is not described as implementation authority.
5. S-4 and S-5 are documented as architecture/process requirements only, with no infrastructure choice or execution.
6. S-6 is recorded without claiming O-2 closure; SRC/CAT/HST/RUN/REV, CAT-1e and PRV-1 are accurately represented.
7. S-7 remains FUTURE CANDIDATE and no work item/mechanism is commissioned for it.
8. CURRENT_STATE and NEXT_ACTIONS reflect the accepted decisions and next action without altering historical review verdicts or stale historical checkpoint text.
9. Complete staged diffs are read before each commit; actual pre-commit hook, privacy scan and `git diff --cached --check` are run on each exact staged state. No bypass. Report actual commands/results; if a check cannot run, report it as NOT RUN and do not claim completion.
10. Channel B report is separate from the substantive commit and accurately records the substantive commit SHA, changed paths, tests/checks, deviations and remaining risks.
11. Independent review can verify the exact branch/base, complete changed-file scope, source consistency and all acceptance criteria.

## Required verification

- Confirm task branch is based on the exact expected base and no concurrent branch movement occurred.
- Read the complete staged diff before each commit; preserve evidence that it was untruncated and reviewed before commit.
- Run the repository's actual pre-commit hook, privacy scan and `git diff --cached --check` on each exact staged state; report commands and exit codes.
- Verify CONTRACT-5 is unchanged and compare CONTRACT-6 against it.
- Verify DL numbering, links, section references, NEXT_ACTIONS row mapping, and append-only ordering.
- Verify no prohibited implementation/host/DB/production activity occurred.
- Commit substantive documentation first, then the separate report commit. Do not claim a report commit SHA inside the report itself.
