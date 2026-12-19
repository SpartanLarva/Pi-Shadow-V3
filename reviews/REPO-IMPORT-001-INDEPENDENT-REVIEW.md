# REPO-IMPORT-001 — Independent review of the published import

**Review date:** 2026-12-19  
**Reviewed publication:** `main` at `affc7c1268dbfc30466ddf64bbcec0813d775284`  
**Disposition:** **NOT ACCEPTED PENDING REPO-IMPORT-001-FIX-02 — current public provenance-register content still violates the narrow DL-015 / CLAUDE.md §3 path restriction.**

## Scope and evidence reviewed

Reviewed the original REPO-IMPORT-001 task, both Channel B reports, the current `main` state and decision records, the provenance register, manifest cross-check, and the existing FIX-01 task, report and independent review on its task branch.

## Verified import structure

- GitHub recursive tree at the reviewed `main` SHA contains exactly 403 blobs under `history/v3-baseline/`.
- `history/PROVENANCE_REGISTER.csv` contains 403 data rows, 403 unique ordered Source IDs (`SRC-0001` through `SRC-0403`), and 64-character lowercase hexadecimal SHA-256 values.
- `history/PROVENANCE_REGISTER.md` contains 403 provenance rows.
- The register contains 381 unique SHA-256 values and 17 repeated-content groups, consistent with the report.
- The manifest cross-check records 44 manifests: 37 consistent, five with ten differing entries, and two missing references. These discrepancies remain explicitly unresolved, not silently reconciled.
- Six examined sources remain unimported, including the excluded conversation file and four ZIP packages. Their contents were not opened or treated as imported evidence in this review.

## Finding R1 — Public provenance register contains private source-host path data

**Severity: MAJOR — policy conformance failure in the current published `main` contents.**

The current `main` CSV contains the private source-host directory prefix in the Changes/notes field of all 403 rows. The Markdown register also contains it in its closing note. These are newly created provenance documents, not members of the 403 original files under `history/v3-baseline/`.

DL-015's exception is limited to the 403 original historical records. `PISHADOW_V3.md` §6 and `CLAUDE.md` §3 continue to prohibit private filesystem paths in new documents and future commits. Therefore, the current public register does not conform to the accepted policy.

The correction already exists on `docs/REPO-IMPORT-001-PROVENANCE-REGISTER-REDACTION` and was independently accepted with documented deviations in `reviews/REPO-IMPORT-001-FIX-01-INDEPENDENT-REVIEW.md`. I independently checked that branch's current CSV and Markdown register: 403 rows remain, the private path is absent, IDs and SHA-256 formats are preserved, and the duplicate-hash grouping remains 17 groups / 381 unique hashes.

However, that branch is not integrated into current `main`: it is 4 commits ahead and 15 behind, with merge base `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`. Its FIX-01 task explicitly prohibited merge or branch-ref changes. The accepted task-branch correction therefore does not correct the current public `main` contents. A fresh, narrowly scoped task based on current `main` is required. No merge, cherry-pick or publication to `main` is authorized by this review.

The private path also remains visible in older public Git history and in deletion-side diffs. No history rewrite is proposed or authorized. The immediate corrective objective is to remove it from the current provenance-register contents without altering the 403 original historical blobs.

## Other findings and verification limits

1. **Import completeness and provenance structure:** counts and register shape are independently confirmed from GitHub. The historical source-host SHA-256 recomputation (403/403) is reported in Claude's reports, but cannot be independently rerun from this review because the source host and its original files are not available here. Git blob/tree identity is not a substitute for source-host hash verification.
2. **Manifest conflicts and missing references:** confirmed in `history/MANIFEST_CROSSCHECK.md`; they remain unresolved with cause `UNKNOWN` / `NOT PROVEN`. This review does not choose which side is correct.
3. **Excluded sources:** the report's exclusion and ZIP-member limitations are preserved. No excluded file was imported or inspected here.
4. **Security scan:** Claude reports zero findings from a pattern-based scan, with the stated limitations. ChatGPT's narrow GitHub searches for common private-key and token signatures returned no matches, but these searches are not a comprehensive secret or personal-data audit. The separate pre-deployment security review remains `NOT STARTED`, as DL-015 requires.
5. **Current-state separation:** the reports and register correctly distinguish historical documentation from current runtime/production truth; importing the records does not validate their content against a live system.

## Conclusion

The import structure, preservation of unresolved manifest evidence, and distinction between historical and current state are adequately documented, subject to the source-host verification limitation above. However, the current public `main` provenance register still contains private source-host path data outside the narrow DL-015 exception.

**REPO-IMPORT-001 independent review is NOT ACCEPTED pending FIX-02.** The already accepted FIX-01 task-branch result is valid evidence and should be reused; the minimal next action is to reproduce its two-file correction on a fresh branch based on the current `main` SHA, independently review that result, and only then consider a fast-forward publication under the existing procedure. This review does not authorize publication to `main`, change DL-015, resolve manifest discrepancies, or approve any production action.
