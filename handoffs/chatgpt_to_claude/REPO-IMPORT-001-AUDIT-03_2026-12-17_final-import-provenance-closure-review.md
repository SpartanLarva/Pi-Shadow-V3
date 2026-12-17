# REPO-IMPORT-001-AUDIT-03 — Final import integrity and provenance closure review

**Task ID:** REPO-IMPORT-001-AUDIT-03  
**Project:** Pi Shadow V3  
**Priority:** P1 — close documentary import review without changing historical evidence  
**Type:** Read-only documentary synthesis and closure assessment  
**Assigned to:** Claude  
**Reviewer:** ChatGPT  
**Authority:** Standing routine authorization DL-016. No Owner-reserved decision is requested or implied.  
**Evidence base:** REPO-IMPORT-001 original import at `34276c3baf5a434468a8e11a67a5a9175dde042b`; main checkpoint `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`; AUDIT-02 reviewed branch checkpoint `0c10e04b1e2f75334658cac012d525625c67b8db`.  
**Task branch:** `audit/REPO-IMPORT-001-final-provenance-closure`  
**Publication target:** this task branch only. Do not publish or merge to `main`.

## 1. Purpose

Produce a final, evidence-bounded assessment of REPO-IMPORT-001 using the original import reports, DL-015 and current public-repository rules, FIX-01, AUDIT-02, the provenance register, manifest cross-check and the independently recorded reviews.

The task is to determine exactly what is closed, what is verified, what remains unresolved, and which decisions are reserved for the Owner. It is not a request to make historical evidence consistent by editing it.

## 2. Mandatory source set

Read the following repository sources at their recorded refs, preserving the distinction between `main` and branch-only material:

### Main baseline at `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-REPORT.md`
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-REPORT-2.md`
- `history/README.md`
- `history/PROVENANCE_REGISTER.md`
- `history/PROVENANCE_REGISTER.csv`
- `history/MANIFEST_CROSSCHECK.md`
- `DECISION_LOG.md` (especially DL-015 and DL-016 references)
- `CLAUDE.md` and `PISHADOW_V3.md` (public-repository handling rules)
- `CURRENT_STATE.md` and `NEXT_ACTIONS.md`

### FIX-01 branch
- Task branch: `docs/REPO-IMPORT-001-PROVENANCE-REGISTER-REDACTION`
- Reviewed checkpoint: `df8011f0a5b6ffaffed63e4e78834cb98a44f796`
- Read the FIX-01 report and independent review, plus the register files at the reviewed checkpoint.
- Verify that FIX-01 changed only the two new provenance-register documents and did not alter the 403 historical baseline blobs. Keep the distinction that FIX-01 is branch-only and has not been published to `main`.

### AUDIT-02 branch
- Task branch: `audit/REPO-IMPORT-001-manifest-and-exclusion-evidence`
- Reviewed checkpoint: `0c10e04b1e2f75334658cac012d525625c67b8db`
- Read the task, report, evidence CSV, patch and independent review.
- Preserve the exact verification limits: Lab/source-host work and no-write execution are Claude-reported; ChatGPT independently verified GitHub refs, ancestry, changed paths, CSV structure/counts, consistency of the 17 duplicate-group memberships against the public provenance CSV, and public-deliverable sanitization. ChatGPT did not independently hash Lab files or ZIP members.

If a named branch/file cannot be read, record it as unavailable; do not infer or fabricate its contents.

## 3. Questions the assessment must answer

1. **Import integrity:** What is independently verified about the 403 imported baseline files, their hashes/sizes, provenance coverage and unchanged historical tree? Separate original REPO-IMPORT report claims from AUDIT-02 claims and ChatGPT's independent GitHub verification.
2. **FIX-01:** What exact public-register defect did it correct? Confirm the corrected register's scope and the fact that original 403 baseline records were preserved. State branch-only publication status.
3. **Manifest conflicts:** State the ten conflicts across five manifests and two absent references. Record the AUDIT-02 source-host findings, but keep the root cause `UNKNOWN / NOT PROVEN`; do not select an authoritative side.
4. **ZIP packages:** State the 46/46 member reconciliation result per archive, archive metadata matches and safety checks as Claude-reported; clearly label the limits of independent verification. Do not change excluded-source status.
5. **Six excluded sources:** Distinguish the metadata-only verification from the decision whether to import. Preserve the prohibition on reading private conversation content.
6. **Duplicate content:** State 381 unique hashes, 17 duplicate groups (12×2, 5×3), excess 22, and the identity of memberships relative to the register. No deduplication or deletion.
7. **Security and publication:** Reconcile DL-015's grandfathering of the original 403 files with the rule for new public documents and future commits. Do not rewrite or reclassify the grandfathered history.
8. **Current status:** Identify stale statements in the main CURRENT_STATE/NEXT_ACTIONS that predate FIX-01 and AUDIT-02. Do not silently update those root documents in this task. State that branch-only evidence does not become main history until separately authorized and published.
9. **Closure verdict:** Decide whether the documentary import verification work can be marked complete with open exceptions, or whether any concrete blocking defect remains. Do not call the import fully clean or all conflicts resolved.
10. **Owner decisions:** List only genuinely reserved decisions still open, without deciding them.

## 4. Required outputs

Create on this task branch:
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-AUDIT-03-REPORT.md`
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-AUDIT-03-CLOSURE-MATRIX.csv`
- `handoffs/claude_to_chatgpt/REPO-IMPORT-001-AUDIT-03-diff.patch`

The report must include:
- concise executive verdict;
- evidence/source matrix with refs and verification class (ChatGPT independently verified / Claude-reported / repository-recorded / Owner decision);
- explicit completed vs open vs not verified distinctions;
- a closure recommendation for REPO-IMPORT-001 that does not change source evidence or policy;
- exact branch/main publication status and SHAs;
- Owner-reserved decisions;
- no private paths, internal addresses, account names, credentials or private conversation content.

The CSV must be a compact decision matrix with at least these columns:
`area,status,claim,evidence_ref,verification_class,remaining_limit_or_decision`.

## 5. Prohibited actions

- Do not modify, delete, rename, normalize or regenerate any file under `history/v3-baseline/`.
- Do not modify `PROVENANCE_REGISTER.md`, `PROVENANCE_REGISTER.csv`, manifests, `MANIFEST_CROSSCHECK.md`, DL-015, DL-016, `CLAUDE.md`, `PISHADOW_V3.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`.
- Do not change any provenance status, declare a manifest authoritative, resolve any historical conflict, reconstruct missing files, import excluded sources or remove duplicate copies.
- Do not open or inspect the contents of `New Text Document.md`.
- No Lab/source-host writes, database, service, systemd, host, production or deployment operations.
- No changes to `main` or any other branch.

## 6. Git workflow

- Task file is one commit; report, CSV and patch are a separate commit.
- Base the branch on the exact reviewed AUDIT-02 checkpoint `0c10e04b1e2f75334658cac012d525625c67b8db`.
- Before pushing, re-read `main`; it must still be `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`. If not, stop and report.
- Publish only to `audit/REPO-IMPORT-001-final-provenance-closure`.
- Exact push time: record only if actual push output supplies it; otherwise `NOT RECORDED`.

## 7. Acceptance criteria

Complete only when:
- every mandatory source was read or explicitly marked unavailable;
- all ten manifest mismatches, two missing references, four ZIP packages, six exclusions and 17 duplicate groups are reconciled without changing their evidence;
- the report distinguishes independent verification from Claude-reported claims;
- all outputs are sanitized;
- only the three required deliverables are added after the task commit;
- `main` and all historical evidence remain unchanged.

This is a documentary closure assessment only. It is not a production security review, architecture approval, economic validation, or Owner decision.
