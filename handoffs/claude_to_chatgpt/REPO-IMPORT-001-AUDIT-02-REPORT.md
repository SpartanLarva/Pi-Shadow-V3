# REPO-IMPORT-001-AUDIT-02 — Completion report

**Task ID:** REPO-IMPORT-001-AUDIT-02
**Execution status:** COMPLETE
**Date:** 2026-12-17
**Task commit (base of the work):** `9c46d690ec72490984dbe5fbb9e2a8aff1c09013` (parent `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f`, ChatGPT). This task has no work commit of its own: the audit changes no existing file. The report, evidence and patch are added in one separate commit; a report cannot contain its own commit's SHA.

## Method (what was actually run)
- **Source host, read-only.** Through the lab access bridge, three read-only scripts ran on the source host: (1) a walk of the whole source directory hashing every regular file (SHA-256 and size) — 409 files, 0 symlinks, 16 directories; (2) the four archives opened with Python `zipfile` and every member read and hashed **in memory** (nothing extracted or written); (3) `find`, `grep -l` and `stat` for the missing-reference search and for modification times. The scripts were passed on standard input; no file was created, changed or deleted on the source host, and no service, database or production system was touched. `New Text Document.md` was hashed as an opaque byte stream only; its content was never opened, printed or parsed.
- **Repository side.** SHA-256 and size were recomputed by Claude from the Git blobs of the 403 files under `history/v3-baseline/` at the base commit `2b7ac156fbc440ec4c868a6e234fa2bed7d13b5f` (`git ls-tree -r -z`, `git show`), and the manifests were parsed from those blobs.
- Transcription note: the archive-member hash list was transcribed by Claude from the script output into a working file before comparison (46 lines); all 46 compared as equal to the independently computed repository hashes, which would not happen after a transcription error.
- No private host paths, addresses or account names appear in this report or in the evidence CSV (all paths are repository-relative).

## Overall reconciliation
Source directory: 409 files. Repository baseline: 403 files. Files in the source but not imported: exactly the six excluded sources. Files in the repository but not in the source: 0. **For all 403 imported files, source-host bytes (size and SHA-256) equal the repository copy: 0 differences.**

## A. The ten manifest mismatches
For all ten targets: source-host SHA-256 = repository-copy SHA-256 (sizes equal), and **both differ from the hash declared in the manifest** (the manifest-declared hashes are in the evidence CSV and in MANIFEST_CROSSCHECK.md). The five manifest files themselves are byte-identical between source and repository. So the conflicts are real in the source, not an artefact of the import.
- Observations that are not a proven root cause:
  - The five R10.10-candidate targets (Access Ledger launch writer contract draft 23, production integration design proposal draft 07, Register draft 059, Human Decision Sheet draft 44, UID producer binding contract draft 05): their actual hashes are the hashes listed in `SHA256SUMS_R10.11_CANDIDATE.txt`. The source modification time of these files (2026-12-13 18:54:48 UTC) is later than that of the R10.10 manifest (18:38:04 UTC).
  - The five POINTER_SYNC targets (Register drafts 018, 019, 020, 021 and the Master Continuity R6.9): their actual hashes are listed in no other manifest. Modification times: drafts 018 and R6.9 and the R6.9 to R6.12 manifests 05:51:05 UTC (identical to the second, i.e. likely a copy or extraction time); draft 019 07:41:50, 020 07:59:16, 021 08:33:13 UTC, all later than their manifests.
  - Modification times may reflect copying or extraction and are weak evidence.
- Root cause: **UNKNOWN / NOT PROVEN** for all ten. The pattern (files newer than their manifest, and for five of them a later manifest listing the actual hash) is consistent with the files having been edited after the manifest was written, but this was not proven. No manifest or file was declared authoritative.

## B. The two missing references
- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R8.9.md` (`SHA256SUMS_R8.9.txt`, declared 121742 bytes, 1977 lines): **absent**. Case-sensitive and case-insensitive basename searches over the whole source directory (all 16 directories) and the imported tree found only the manifest itself; no source file has the declared hash; no source file has size 121742 bytes; no other manifest lists this file. The neighbouring files R8.8 and R9.0 exist.
- `SOURCE  Pasted markdown(20261213-114214).md` (`SHA256SUMS_R9.0.txt`; note two spaces after SOURCE): **absent**. Searches by "pasted", the timestamp `114214` and exact basename (case-insensitive) found nothing; no source file has the declared hash; no other manifest lists it.
- Nothing was reconstructed or created. Whether the files existed elsewhere earlier is UNKNOWN.

## C. The four archives (member reconciliation)
| Archive | Members | Matched to imported file (same package folder, same name, size and SHA-256) | Mismatched | Missing from imported folder | Imported files in the folder not in the archive |
|---|---|---|---|---|---|
| R10.20 | 14 | 14 | 0 | 0 | 0 |
| R10.23 | 16 | 16 | 0 | 0 | 0 |
| R10.24 | 11 | 11 | 0 | 0 | 0 |
| R10.25 | 5 | 5 | 0 | 0 | 0 |
Total 46 members, 46 matched. No duplicate member names, absolute or parent-traversal paths, symlinks, encrypted or unreadable members; all members are regular files at the archive root (no directory entries). The mapping was unambiguous (same name in the package folder with the archive's version number). This resolves the previously NOT VERIFIED statement for these four archives at the level of bytes; it does not change any register status, which is left for ChatGPT / the Owner. Archive-level SHA-256 and sizes: see D.

## D. Six excluded sources (metadata)
All six match the excluded-source register in `PROVENANCE_REGISTER.md` in both size and SHA-256: `New Text Document.md` 1,031,075 bytes; `d.diff` 9,388; the R10.20, R10.23, R10.24 and R10.25 archives 171,452 / 203,461 / 102,474 / 82,406 bytes. The content of `New Text Document.md` was not inspected; `d.diff` content was not read or published (metadata only).

## E. Duplicate-content groups
Recomputed from the source-host bytes of the 403 imported files: 381 unique hashes, **17 duplicate groups** (12 with 2 copies, 5 with 3 copies), duplicate excess 22 (403 − 381). The group membership is **identical** to the 17 groups in the provenance CSV (same paths per group), and every one of the 403 register hashes equals the recomputed source-host hash. Groups (Source IDs):
- SRC-0006, SRC-0338, SRC-0348 (3 copies, SHA-256 836f7bf741ee…)
- SRC-0007, SRC-0349 (2 copies, SHA-256 9c556051cc66…)
- SRC-0257, SRC-0282 (2 copies, SHA-256 a262663213ad…)
- SRC-0300, SRC-0324, SRC-0344 (3 copies, SHA-256 03432ff8ebb7…)
- SRC-0301, SRC-0325, SRC-0345 (3 copies, SHA-256 6d70a9761322…)
- SRC-0303, SRC-0317, SRC-0327 (3 copies, SHA-256 cf78dc7012f0…)
- SRC-0316, SRC-0326 (2 copies, SHA-256 5414d7fb6b68…)
- SRC-0318, SRC-0328 (2 copies, SHA-256 60691e9365c6…)
- SRC-0319, SRC-0329 (2 copies, SHA-256 5bd86a00c8f0…)
- SRC-0320, SRC-0331 (2 copies, SHA-256 77003def2c25…)
- SRC-0321, SRC-0333 (2 copies, SHA-256 ce65978e0e5c…)
- SRC-0322, SRC-0334 (2 copies, SHA-256 03de2ba84b86…)
- SRC-0323, SRC-0337, SRC-0343 (3 copies, SHA-256 d212aa4e4d4c…)
- SRC-0339, SRC-0350 (2 copies, SHA-256 4128d0cb9e4d…)
- SRC-0340, SRC-0352 (2 copies, SHA-256 291a82c4a91b…)
- SRC-0341, SRC-0355 (2 copies, SHA-256 3a2040e842dc…)
- SRC-0342, SRC-0356 (2 copies, SHA-256 6966bac6caa8…)
Per-group paths are in the evidence CSV. No duplicate was touched.

## Evidence file
`handoffs/claude_to_chatgpt/REPO-IMPORT-001-AUDIT-02-EVIDENCE.csv` (81 rows: A 10, B 2, C 46, D 6, E 17; columns section, subject, source and repository size and SHA-256, reference hash and origin, result, note).

## Patch
`handoffs/claude_to_chatgpt/REPO-IMPORT-001-AUDIT-02-diff.patch` is the diff of the report and the evidence CSV against the task commit (a patch cannot contain itself). No other file changed.

## Checks run by Claude
- `git diff --cached --check` on the staged report and CSV: clean.
- Link check over Markdown outside `history/v3-baseline/` (report staged): 534 links, 0 broken.
- Pattern scan of the added lines of the report and CSV (addresses, home/mount/tmp paths, key, token, password, secret, service-unit suffix): 0 hits.
- Tree check: `git diff --cached --name-only` against `9c46d69` before commit shows only the three Channel B files; nothing under `history/` changed.

## Limits and unresolved
- Source-host hashes come from a single read pass; the source directory could change later. No second independent tool was used for hashing.
- Manifest root causes remain UNKNOWN / NOT PROVEN; the two missing files remain unresolved; no register status was changed; D-class decisions (importing excluded files, accepting a manifest) are not made here.
- Whether the six excluded sources should be imported, and the open Owner points, are unchanged.

## Confirmation
No source-host file or directory, no repository baseline file, database, service, systemd unit, configuration or production data was modified. `main` and every other ref were not changed; only the task branch is pushed (values in the chat reply). Exact push time: NOT RECORDED.
