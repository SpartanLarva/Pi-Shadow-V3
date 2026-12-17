# REPO-IMPORT-001-AUDIT-03 — Final import integrity and provenance closure review

**Task ID:** REPO-IMPORT-001-AUDIT-03
**Execution status:** COMPLETE
**Date:** 2026-12-17
**Task commit (base of the deliverables):** `5322935f6126d11a657c965314f61cedd9a7b92b` (parent `0c10e04b1e2f75334658cac012d525625c67b8db`, the reviewed AUDIT-02 checkpoint). The report, matrix and patch are one separate commit; a report cannot contain its own commit's SHA. Exact push time: NOT RECORDED.

## 1. Executive verdict
**Proposed (for ChatGPT's review): the documentary import verification of REPO-IMPORT-001 can be marked COMPLETE WITH OPEN EXCEPTIONS. No blocking defect was found in the evidence.** The import is **not** fully clean and nothing is declared resolved:
- 403/403 imported files are consistent with the provenance register, and source-host bytes equal repository bytes for all 403 (Claude-reported on the source host; repository side re-verified in this task).
- The ten manifest conflicts and two missing references remain **OPEN**, root cause **UNKNOWN / NOT PROVEN**, no side declared authoritative.
- The FIX-01 redaction exists only on a branch. **`main` still carries the unredacted public register** until a separate, authorized publication happens. This is the one concrete conformance gap on `main`; it is a publication matter, not a defect in the evidence.
- Root documents on `main` are stale relative to FIX-01 and AUDIT-02 (section 8). They were not edited.

## 2. Evidence and source matrix
Verification classes: **CG** = ChatGPT independently verified (as stated in its review records); **CR** = Claude-reported, source-host work ChatGPT could not reproduce; **RR** = repository-recorded statement; **CV** = Claude re-verified from Git in this task (repository side only; Claude is the author of the work, so this is not independent); **OD** = Owner decision.

| Source (ref) | Read | Class of what it supports |
|---|---|---|
| `main` `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`: REPO-IMPORT-001-REPORT.md, REPORT-2.md, history/README.md, PROVENANCE_REGISTER.md and .csv, MANIFEST_CROSSCHECK.md, DECISION_LOG.md (DL-015, DL-016), CLAUDE.md, PISHADOW_V3.md, CURRENT_STATE.md, NEXT_ACTIONS.md | all read | RR; counts re-checked by CV |
| Original import commit `34276c3baf5a434468a8e11a67a5a9175dde042b` (ancestor of `main`) | tree compared | CV |
| FIX-01 branch `docs/REPO-IMPORT-001-PROVENANCE-REGISTER-REDACTION`, reviewed checkpoint `df8011f0a5b6ffaffed63e4e78834cb98a44f796` (work `faca7b8…`, report/patch `00b847e…`, review `df8011f`); report, review and both register files at that ref read | read | CG for the review's checks; CV for the tree/path checks |
| AUDIT-02 branch `audit/REPO-IMPORT-001-manifest-and-exclusion-evidence`, reviewed checkpoint `0c10e04b1e2f75334658cac012d525625c67b8db` (deliverables `e159234…`); task, report, evidence CSV, patch and review read | read | CR for source-host findings; CG for CSV consistency |
| This branch `audit/REPO-IMPORT-001-final-provenance-closure`, based on `0c10e04` | — | — |
Unavailable sources: none. Nothing was inferred for an unreadable file.

## 3. Answers to the ten questions
1. **Import integrity.** At `main`, `history/v3-baseline/` has 403 tracked files; its Git tree object is identical at the import commit, `main`, the FIX-01 checkpoint, the AUDIT-02 checkpoint and this branch (CV; the FIX-01 review reports zero blob differences between base and work, CG). The register has 403 CSV rows, 403 unique IDs SRC-0001 to SRC-0403, destination paths equal to the 403 tracked paths, and every register SHA-256 equals the SHA-256 recomputed from the repository blob: 403/403 (CV). The original report claims 403/403 source-host equality (CR); AUDIT-02 repeated the source-host hashing of all 403 files with 0 differences (CR). Git tree identity is not source-host SHA-256 proof, and the source-host passes were single reads by one actor.
2. **FIX-01.** Defect: the new public register contained the private source-host path (403 times in the CSV Changes/notes field, once in the Markdown closing note), against CLAUDE.md §3; DL-015 grandfathers only the 403 original records. Correction: both files now state the path is withheld; all other CSV fields are identical for 403 rows; the 403 Markdown table rows are unchanged; the Markdown now describes the CSV as the complete ten-field register and itself as a concise view. Only the two register files changed; the 403 baseline blobs are unchanged (CG; tree check CV). At the FIX-01 checkpoint the path occurs 0 times in both register files (CV). Accepted by ChatGPT with documented deviations: the committed patch is redacted and not git-apply-able, and the path remains in older history and in the deletion side of the work diff; no history rewrite was authorized. **Branch-only: FIX-01 is not an ancestor of `main`.**
3. **Manifest conflicts.** Ten DIFFERS entries in five manifests plus two absent references (MANIFEST_CROSSCHECK.md, RR). AUDIT-02 (CR): for all ten, source-host and repository bytes are equal to each other and both differ from the manifest-declared hash; the manifest files are identical on both sides. The two referenced files are absent from the whole source directory (case-insensitive name searches; no file with the listed hash). Observations only: the files are newer than their manifests; the actual hashes of the five R10.10 targets are listed in the R10.11 candidate manifest; the five POINTER_SYNC targets match no other manifest. **Root cause UNKNOWN / NOT PROVEN; no side authoritative; whether the two files existed elsewhere is UNKNOWN.**
4. **ZIP packages.** 46 members in four archives (R10.20: 14, R10.23: 16, R10.24: 11, R10.25: 5); 46/46 equal in size and SHA-256 to the same-named individually imported file in the same package folder; no imported file in those folders is absent from its archive; no duplicate names, unsafe paths, symlinks, encrypted or unreadable members; archive size and SHA-256 equal the register (all CR). ChatGPT checked the CSV's internal consistency and its match to the register, but did not hash any archive member. The register on `main` still says ZIP-member equality is NOT VERIFIED (stale, not changed). Excluded-source status unchanged.
5. **Six excluded sources.** Size and SHA-256 of `New Text Document.md`, `d.diff` and the four archives equal the register (CR; CSV rows match the register, CG). `New Text Document.md` was hashed as opaque bytes only and its content was not opened here or in AUDIT-02. Metadata verification is not a decision whether to import; importing remains **NOT AUTHORIZED** and an Owner matter.
6. **Duplicates.** Recomputed from the source-host bytes: 381 unique hashes, 17 groups (12 of two, 5 of three), excess 22 (CR); memberships identical to the register (CG; also re-compared by CV). No deduplication, all copies kept as package lineage.
7. **Security and publication.** DL-015 (OWNER-ACCEPTED) lets the 403 original records keep historical addresses and paths, byte-for-byte; actual authentication secrets are never published; a separate security review is required before production (NOT STARTED). CLAUDE.md §3 and PISHADOW_V3.md §6 bind all new documents and commits, which is why the register files (new documents) were corrected while the grandfathered records were not touched or reclassified. DL-015 is transcribed from a chat message with no stored source file (RR). The AUDIT-02 deliverables were sanitized and ChatGPT's scan found no private path or credential (CG).
8. **Stale statements on `main` (not edited).** (a) NEXT_ACTIONS item 4 says the independent review of REPO-IMPORT-001 is pending: since then FIX-01, AUDIT-02 and their reviews exist on branches, and this closure review is proposed. (b) The "unresolved items of the import" row and item 7 do not mention AUDIT-02. (c) PROVENANCE_REGISTER.md on `main` states ZIP-member equality NOT VERIFIED and still carries the unredacted path. (d) Item 4 and CURRENT_STATE name the 2026-12-16 push checkpoint `cf9c4c4` as a historical checkpoint; it is not the live HEAD. Branch-only evidence does not become `main` history until separately authorized and published.
9. **Closure verdict.** See section 1. Completed: import integrity, FIX-01 content correction, AUDIT-02 source-host reconciliation, ZIP and duplicate reconciliation, metadata of excluded files. Open: ten conflicts, two missing references, publication of FIX-01 (and AUDIT-02) to `main`, stale root documents. Not verified: independent reproduction of source-host hashing; record content against any live system.
10. **Owner-reserved decisions still open (not decided here):** (i) whether `New Text Document.md` and the four archives are ever imported or stay excluded; (ii) how to treat the manifest conflicts and missing references (leave, annotate or accept one side); (iii) any rewrite of Git history to remove the path from older commits (destructive; not authorized); (iv) start of the pre-production security review; (v) optionally, a stored source for DL-015. Publication of the reviewed branches to `main` is a routine publication instruction (DL-016) that ChatGPT or the Owner must issue; it is not decided here.

## 4. Completed / open / not verified
- **Completed:** items listed under "Completed" in answer 9.
- **Open:** conflicts, missing references, publication to `main`, root-document reconciliation, the Owner decisions above.
- **Not verified:** independent source-host recomputation; no second hashing tool; no ChatGPT access to Lab; content correctness of the records.

## 5. Closure recommendation
Mark the documentary verification work of REPO-IMPORT-001 closed **with open exceptions**, keeping every evidence status as it is (no register or manifest status changes, no authoritative side). Recommended follow-ups, each separate and not performed here: publish FIX-01 (and AUDIT-02) by ChatGPT's publication instruction; then a documentation task updates the root documents and records the publication checkpoints; Owner decisions as listed.

## 6. Publication status (read from the remote by Claude)
`main` `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f` (unchanged). Branch-only: FIX-01 `df8011f0a5b6ffaffed63e4e78834cb98a44f796`, AUDIT-02 `0c10e04b1e2f75334658cac012d525625c67b8db`, and this branch (final HEAD in the chat reply). None is an ancestor of `main`. Push times NOT RECORDED. These are historical checkpoints, not necessarily live HEADs.

## 7. Matrix
`REPO-IMPORT-001-AUDIT-03-CLOSURE-MATRIX.csv`: 21 rows; columns area, status, claim, evidence_ref, verification_class, remaining_limit_or_decision.

## 8. Patch
`REPO-IMPORT-001-AUDIT-03-diff.patch` is the diff of the report and the matrix against the task commit (a patch cannot contain itself).

## 9. Checks run by Claude
- `git diff --cached --check` on the staged report and matrix: clean.
- Link check over Markdown outside `history/v3-baseline/` (report staged): 534 links, 0 broken.
- Pattern scan of the report and matrix (addresses, home/mount/tmp paths, key, token, password, secret, service-unit suffix, e-mail-like strings): 1 hit, classified: the word "secrets" in the policy text "actual authentication secrets are never published" (DL-015 wording); no credential, address or path.
- Repository-side recomputation (Python, Git blobs at `main`): 403 blobs, 403 register rows and IDs unique, 403/403 register hashes equal; baseline tree object equal at the import commit, `main`, FIX-01, AUDIT-02 and this branch; FIX-01 register: path 0 occurrences; `main` register: path 403 (CSV) and 1 (Markdown). Ancestry checks: FIX-01 and AUDIT-02 checkpoints are not ancestors of `main`.
- Changed paths of this task after the task commit: only the three deliverables; nothing under `history/` and no root document.

## 10. Deviations and limits
No deviation from the task. One caution: the closure matrix and report cite ChatGPT's verification only as recorded in its review files; they were not re-run by ChatGPT in this task. No Lab access was used in this task (all Lab evidence comes from AUDIT-02). No file under `history/`, no root document, no register or manifest was changed. `main` and every other ref were not changed.
