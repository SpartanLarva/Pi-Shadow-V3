# REPO-IMPORT-001-AUDIT-02 — Read-only manifest and excluded-source evidence audit

**Task ID:** REPO-IMPORT-001-AUDIT-02  
**Project:** Pi Shadow V3  
**Priority:** P1 — unresolved import provenance evidence  
**Type:** Read-only forensic/documentary audit  
**Assigned to:** Claude  
**Reviewer:** ChatGPT  
**Authority:** Standing routine authorization DL-016. No Owner-reserved decision is requested.  
**Base:** `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`  
**Publication target:** this task branch only: `audit/REPO-IMPORT-001-manifest-and-exclusion-evidence`. Do not publish to `main`.

## 1. Context

REPO-IMPORT-001 imported 403 of 409 examined source files. The repository records:
- 44 historical hash manifests: 37 consistent, 5 with 10 differing entries, 2 with one missing reference each.
- 17 groups of identical content among the 403 imported records.
- Six examined but unimported source files: `New Text Document.md`, `d.diff`, and four continuity-package ZIP archives.
- ZIP-member equivalence to individually imported files was explicitly left NOT VERIFIED.

ChatGPT independently inspected the public GitHub manifests, the cross-check document, the provenance CSV, the six excluded-source records, and the 403-row hash grouping. The public records are internally consistent with the stated counts, but the root-cause and source-host evidence remain unverified.

The purpose of this task is to obtain sanitized, read-only source-host evidence. Do not resolve historical conflicts or change the import.

## 2. Objectives

A. Independently validate the ten manifest mismatches against actual source-host files and imported repository copies.

B. Establish whether the two manifest references marked missing are truly absent from the complete examined source directory, or exist under another path/name.

C. Verify the four excluded ZIP archives against their individually imported members without modifying the source or repository.

D. Verify metadata (size and SHA-256) for all six excluded source files without reading the contents of the private conversation file.

E. Independently recount the 17 duplicate-content groups using actual bytes of the 403 imported files, and compare the results with the provenance register.

## 3. Exact scope

Read-only sources:
- Lab source continuity directory used for REPO-IMPORT-001.
- GitHub repository `SpartanLarva/Pi-Shadow-V3`, immutable baseline at commit `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`.

No file or directory under the source directory may be modified. Do not edit or rewrite any GitHub file. Do not perform cleanup.

### A. Ten manifest mismatch targets

For each item below:
1. Read the corresponding manifest entry.
2. Compute SHA-256 and byte size from the actual source-host file.
3. Compute SHA-256 and byte size from the imported repository copy at base commit `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`.
4. Compare both actual hashes with the manifest-declared hash.
5. Record whether source-host and repository-copy bytes match each other.
6. If mismatch exists, inspect only non-sensitive file metadata and available version/manifest chronology to identify a plausible explanation. Do not guess root cause; use UNKNOWN / NOT PROVEN if evidence is insufficient.

Targets:
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_018.md` — manifest `SHA256SUMS_POINTER_SYNC_R6.9.txt`
- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-12_R6.9.md` — manifest `SHA256SUMS_POINTER_SYNC_R6.9.txt`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_019.md` — manifest `SHA256SUMS_POINTER_SYNC_R6.10.txt`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_020.md` — manifest `SHA256SUMS_POINTER_SYNC_R6.11.txt`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_021.md` — manifest `SHA256SUMS_POINTER_SYNC_R6.12.txt`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_23.md` — manifest `SHA256SUMS_R10.10_CANDIDATE.txt`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_07.md` — manifest `SHA256SUMS_R10.10_CANDIDATE.txt`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_059.md` — manifest `SHA256SUMS_R10.10_CANDIDATE.txt`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_44.md` — manifest `SHA256SUMS_R10.10_CANDIDATE.txt`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_05.md` — manifest `SHA256SUMS_R10.10_CANDIDATE.txt`

Do not infer that either the manifest or file is authoritative merely because one hash matches another record.

### B. Two missing manifest references

Check the complete examined source directory and imported tree for:
- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R8.9.md` from `SHA256SUMS_R8.9.txt`
- `SOURCE  Pasted markdown(20261213-114214).md` from `SHA256SUMS_R9.0.txt`

Use case-sensitive and case-insensitive basename/path searches. Record exact search scope and whether any candidate was found under a different relative path or spelling. Do not reconstruct or create either file.

### C. Four excluded ZIP archives

Archives:
- `R10.20/PI_SHADOW_V3_R10.20_CONTINUITY_PACKAGE.zip`
- `R10.23/PI_SHADOW_V3_R10.23_CONTINUITY_PACKAGE.zip`
- `R10.24/PI_SHADOW_V3_R10.24_CONTINUITY_PACKAGE.zip`
- `R10.25/PI_SHADOW_V3_R10.25_CONTINUITY_PACKAGE.zip`

For each archive:
- Compute archive SHA-256 and byte size; compare with the excluded-source register.
- List member count and member names relative to archive root.
- Detect duplicate member names, unsafe absolute paths, parent traversal components, symlinks, encrypted members, and corrupt/unreadable members.
- For each regular file member, compare its uncompressed bytes (SHA-256 and size) with the matching individually imported file under the corresponding package folder in `history/v3-baseline/`.
- Report exact counts: matched, mismatched, missing from imported tree, and extra imported files not represented in archive (where the mapping is unambiguous).
- Do not extract into or modify the source directory. Use in-memory or isolated temporary read-only processing. Do not overwrite any imported file.
- If member-to-import mapping is ambiguous, report it as ambiguous; do not guess.

### D. Six excluded-source metadata

For `New Text Document.md`, `d.diff`, and the four ZIPs:
- Compute SHA-256 and byte size from the source-host files and compare with the public excluded-source register.
- For `New Text Document.md`, do NOT open, parse, summarize, classify, or inspect its content. Only stat and hash the file as an opaque byte stream. Its privacy reason for exclusion remains intact.
- For `d.diff`, do not publish its contents; metadata only is sufficient unless needed to verify the two imported endpoints exist. Do not include private host paths in output.

### E. Duplicate-content groups

- Recompute SHA-256 for the 403 imported source-host files as actual bytes.
- Group by hash; report number of unique hashes, duplicate groups, duplicate excess, and each group's Source IDs / relative paths.
- Compare against the 17 groups in the provenance Markdown/CSV.
- Do not delete, consolidate or modify duplicates; package lineage must be preserved.

## 4. Security and handling restrictions

- Absolutely no writes to the source directory, repository baseline, database, services, systemd, host configuration or production.
- Do not inspect the content of `New Text Document.md`.
- Do not publish private host paths, internal IPs, account names, credentials, secrets, or private conversation content.
- Reports and patches are public. Use only repository-relative paths and sanitized metadata.
- If a finding would require changing historical evidence, resolving a manifest conflict, importing an excluded file, or changing policy, stop and report; do not make that decision.
- Do not claim a root cause without direct evidence.

## 5. Required outputs

Create:
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-AUDIT-02-REPORT.md`
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-AUDIT-02-EVIDENCE.csv` (sanitized, no private paths)
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-AUDIT-02-diff.patch` (documentation-only patch; no private paths)

Report must include:
- actual commands/methods and exact outputs/counts;
- source-host vs GitHub-copy hash comparisons for all ten mismatch targets;
- findings for the two missing references;
- per-ZIP member reconciliation counts and any unsafe/corrupt entries;
- metadata verification for six excluded files;
- independently recomputed duplicate group counts and group identities;
- limitations, inaccessible evidence and unresolved root causes;
- explicit statement that no source/repository/DB/service/production data was modified.

## 6. Git workflow and publication

- Create one task commit and separate report/evidence/patch commit.
- Task branch only: `audit/REPO-IMPORT-001-manifest-and-exclusion-evidence`.
- Base must remain `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`.
- Do not push or modify `main`, do not rebase, do not cherry-pick, do not modify any other branch.
- Before pushing, re-read `main`; if it differs from `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`, stop and report.
- Exact push time: record only if actual push output provides it; otherwise NOT RECORDED.

## 7. Acceptance criteria

Task is complete only if the requested read-only checks are actually performed or explicitly marked blocked, all outputs are sanitized, all counts reconcile, and the task branch plus report/evidence are available on GitHub for independent review.

This task does not authorize a decision to accept or reject any historical manifest, import any excluded source, rewrite evidence, change DL-015, or alter production/architecture policy.
