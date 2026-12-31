# V3-RESEARCH-ARCH-001-R66-R1 — Evidence and trust-boundary documentation corrections

**Task ID:** V3-RESEARCH-ARCH-001-R66-R1
**Date issued:** 2026-12-31
**Issued by:** ChatGPT (within the Owner-approved R66 design/research scope)
**Priority:** P0

## Objective

Correct the R66 design document and Channel B report so they accurately distinguish repository facts, accepted decisions, proposed privileges, and external implementation evidence. Close the specific gaps identified in the independent review: the F2/F3 grant claim, the authoritative format-definition/validator binding, and the Iceberg practitioner evidence.

This is a documentation-only revision of R66. It does not decide the proposed architecture or close DL-073 O-2.

## Context

Base branch: `task/V3-RESEARCH-ARCH-001-R66-publication-boundary-design` at commit `732fc22adf88a8c1ab4619c1f02f61c7f8562729`.

Original R66 task:
`handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R66_2026-12-31_trusted-publication-boundary-design.md`

Current R66 design:
`reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md`

Current R66 report:
`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-REPORT.md`

Governing project sources:
- `DECISION_LOG.md`: DL-036, DL-044, DL-059, DL-063–DL-076, especially DL-072 and DL-073.
- `reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-5.md`: fixed F2/F3 contract, §1, §7.2, §8.
- `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md`: §§2.1, 2.2, 18.1.
- `reviews/V3-RESEARCH-ARCH-001-R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md`: §3 artifact-kind and logical payload/schema contract identity.
- SQL fixture sources named in R66 §3.1: fixture roles/schema and grants; these are fixture evidence, not proof of installed production schema or production privileges.

Independent review findings to address:
1. R66 currently treats an F2/F3 EXECUTE grant to `rss_writer` as established. The evidence supports only the fixture's actual grant(s), while the R43 material is reference-only and CONTRACT-5 text is not an implemented grant. DL-072 did not approve any F2/F3 role/grant.
2. C1 states which `format_contract_id/version` a kind-contract version accepts, but does not define how those identifiers resolve to the exact immutable format rules and validation semantics used by the adapter. The design must distinguish (a) the kind-to-format allow-list, (b) the immutable format definition/specification, and (c) the validator implementation/version. Do not silently choose where these live or invent a registry. Explain what would need to be pinned/recorded to prevent a mutable definition or validator upgrade from changing the meaning of an already accepted format version, and which of these facts F2 can check versus what only the adapter can prove. If evidence is insufficient, say so and leave the architecture choice reserved to the Owner.
3. Correct Iceberg evidence using the actual issue/PR history below. Do not present the closed PR #15002 as adopted behavior.

Pinned external evidence and verified metadata:
- lakeFS commit `d373230b124869b10eb6e38f7b2f7c7e491b62a2`, author Yiğitcan Öztürk (`yigitcan-ozturk`), 2026-12-27T16:45:29Z. The hook design remains a PROPOSAL; do not imply it shipped.
- delta-rs commit `1ac7f082972e333da1fe25633d0833f8bb65e953`, author R. Tyler Croy (`rtyler`), 2026-12-31T15:00:55Z.
- Apache Iceberg commit `f7ea01160a741f49f429ecc1e3a88f702d302562`, author FNU Aditya Ranjan (`adiranjan25`), 2026-12-30T09:18:43Z.
- Iceberg issue #15001: https://github.com/apache/iceberg/issues/15001 — opened by `agnes-xinyi-lu` on 2026-01-08; closed 2026-07-29. Maintainer `rdblue` commented 2026-01-22 that a sequence-number conflict should be retryable and discussed alternatives; do not describe the issue as still open or say no maintainer reply was visible.
- Iceberg PR #15002: https://github.com/apache/iceberg/pull/15002 — opened 2026-01-08, closed 2026-02-22 without merge. It proposed an AssertLastSequenceNumber requirement; it was not adopted through this PR.
- Iceberg PR #15126: https://github.com/apache/iceberg/pull/15126 — opened 2026-01-23 by `agnes-xinyi-lu`, merged 2026-03-10 as merge commit `1d6c685c1391df604d59f3335a1fba7a1af2c25f`. It added `RetryableValidationException` and changed REST Catalog handling so the relevant stale sequence/row-id validation is returned to the client as retryable `CommitFailedException`, avoiding an unhelpful server-side retry with the same stale request. This is the adopted implementation evidence; verify the exact changed source and test paths at the merge commit before paraphrasing.

## Scope

1. Correct R66 §3.1 I-8 and every dependent claim in §§6–8 and §9:
   - report exactly what fixture role/grant files establish;
   - distinguish F2/F3 contract text, reference-only R43 material, and implemented fixture grants;
   - remove any assertion that F2/F3 are actually granted to `rss_writer`;
   - preserve the finding that no dedicated adapter identity or enforceable sole-caller boundary is currently established.
2. Refine C1 and the recommended data flow to distinguish:
   - kind-contract version → accepted format identifier/version;
   - immutable format definition/specification (exact content or canonical digest and version);
   - validator identity/version (and, where necessary, immutable build/source identity);
   - byte validation and digest/length binding to the same immutable object generation.
   State explicitly that an identifier pair alone does not prove which validator or exact rules were used. Identify what F2 can check from persisted state while retaining DL-072 signature/result codes, and what remains an adapter assertion. Compare plausible locations only as alternatives; do not decide one for the Owner.
3. Update the external evidence table and synthesis with the corrected Iceberg issue/PR lifecycle, maintainer discussion, and merged PR #15126. Classify each as issue report, unmerged proposal, or merged implementation. Cite exact source paths and commit/PR references.
4. Update source authors/dates for the three pinned external commits using the verified metadata above.
5. Update the comparison matrix, threat analysis, NOT VERIFIED list, decision list, executive finding and Channel B report wherever the above corrections require it.
6. Keep the existing recommendation explicitly PROPOSED. Preserve D-1…D-7 as undecided unless the corrected evidence justifies changing their wording; do not answer them on the Owner's behalf.

## Restrictions

- Documentation only. No code, SQL, DDL, database, PostgreSQL, Lab, runtime, tests, real/guarded/private data or payload bytes.
- Do not change F1/F2/F3/F4 signatures, result codes, accepted decisions or any SQL fixture.
- Do not create a role, grant, credential, service, adapter, registry, persistence, format catalogue or configuration.
- Do not edit `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`.
- Do not mark O-2 closed or claim implementation readiness.
- Do not convert an external project's approach into Pi Shadow authority.
- Preserve the original R66 documents' history: edit the existing R66 design/report on this new task branch using their current blob SHAs; do not overwrite or delete prior commits/files.
- No PR, merge, or changes to `main` or `development/v3-build`.

## Expected deliverables

1. Revised `reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md`.
2. Revised `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-REPORT.md`.

## Acceptance criteria

- No text states or implies that F2/F3 are actually granted to `rss_writer` unless a direct current source proves it; fixture facts and proposed grants are clearly separated.
- The document distinguishes kind-to-format allow-list, exact immutable format definition, and validator implementation/version, and explicitly identifies unresolved authority/pinning decisions.
- The document explains exactly what F2 can validate without payload I/O and what it cannot prove about adapter execution or byte conformance.
- Iceberg #15001/#15002/#15126 statuses and outcomes are accurate; #15126 is the merged implementation and #15002 is not.
- Commit author/date metadata for the three pinned source commits is corrected.
- Every changed external claim is supported by a directly inspected primary source, with path/line or PR/issue references and commit SHA.
- The corrected design remains PROPOSED; D-1…D-7 remain Owner-reserved; O-2 remains BLOCKED.
- No prohibited implementation or execution occurs.

## Required verification

- Re-fetch and inspect the exact Pi Shadow source files used for role/grant and F2/F3 claims.
- Inspect Iceberg #15001 discussion and #15002/#15126 metadata, changed files, merge status, and exact changed source/test at merge commit `1d6c685c1391df604d59f3335a1fba7a1af2c25f`.
- Inspect the three pinned commit metadata and cite author/date accurately.
- Re-run the documentation/privacy checks and repository pre-commit hook. Do not bypass hooks.
- Review the complete diff against `732fc22adf88a8c1ab4619c1f02f61c7f8562729`; report exact changed paths, commit SHA, tests/checks actually run, and all remaining limitations.
