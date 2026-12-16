# REPO-IMPORT-001 — Completion Report

- **Task ID:** REPO-IMPORT-001 ([task](../chatgpt_to_claude/REPO-IMPORT-001_2026-12-16_import-v3-historical-baseline.md), stored verbatim from the pasted text)
- **Execution status:** `COMPLETE WITH DEVIATIONS` — all deliverables exist and all required checks were run; deviations and open points are listed in sections 6 and 9 (6 of 409 examined sources not imported; conflicts in historical manifests preserved; a proposed note added to `PISHADOW_V3.md` §6 that needs Owner confirmation).
- **Date:** 2026-12-16
- **Work commit SHA:** `34276c3baf5a434468a8e11a67a5a9175dde042b` (message first line `REPO-IMPORT-001: import V3 historical baseline (403 original records) with provenance register`).
- **This report** is committed separately after the work commit; it cannot contain its own commit SHA (CLAUDE.md §4). Its SHA is the repository HEAD after the report commit; read it with `git log -1 -- handoffs/claude_to_chatgpt/REPO-IMPORT-001-REPORT.md`.
- **Push:** NOT performed. Push authorization is `NOT AUTHORIZED` until the Owner explicitly authorizes it.

## 1. Source records examined

Source: the project's continuity working directory on the Lab host (read-only access through the lab bridge). 409 files, 21 MB: 354 `.md`, plus `.txt` manifests/diffs, one `.diff` and four `.zip`. Structure: top-level project files `00`–`04`, 61 Master Continuity revisions (2026-12-11 … R10.25), Draft series (Register 01–060 with gaps, Contract 01–24, Human Decision Sheet, Per-Class, D09/D10, task briefs, reviews, adjudications), and package folders `Instruction`, `DRAFT_03_STAGED`, `DRAFT_04_STAGED`, `R10.12` … `R10.25`. Gaps in draft numbering exist in the source (not all drafts are present); this is reported, not filled.

## 2. Records imported

403 files, byte-identical, under `history/v3-baseline/` with the original folder structure and file names (including 3 names with spaces/em-dash). Each has one entry (SRC-0001 … SRC-0403) in [PROVENANCE_REGISTER.md](../../history/PROVENANCE_REGISTER.md) / [.csv](../../history/PROVENANCE_REGISTER.csv). Category counts (file-name pattern only): Master 61, Register drafts 49, Contract/feasibility drafts 52, hash manifests 44, owner decision records 14, Current State 13, package READMEs 8, project instruction/protocol 6, diffs/change maps 5, other phase drafts/supporting documents 151.

## 3. Records not imported and reasons

| Source | Reason |
|---|---|
| `New Text Document.md` (1,031,075 B) | Unstructured working conversation text, not a project continuity record; not reviewed line by line for publication. **Owner decision needed** if it is to be imported. |
| `d.diff` | Tooling by-product; both compared files are imported as originals. |
| 4 × `R10.20/.23/.24/.25 …CONTINUITY_PACKAGE.zip` | Derived archives; members imported individually. Whether ZIP members equal the imported files: `NOT VERIFIED`. |

Hashes of the six are in the register. Not claimed as imported.

## 4. Provenance and hash verification

- SHA-256 of every source file was recalculated on the source host from the actual file; the same value was recalculated from the repository working copy and from the staged git blobs: **403/403 equal**, sizes equal. No hash was taken from a manifest.
- Transfer method: compressed tar of the 403 files on the source host, transferred as text and re-hashed (archive SHA-256 `261f243e1dd8de082dce368b0a0473f33762d2a5f7eb8c822e13eca2479e37a0` equal on both sides), then every extracted file compared to the source-host hash list.
- The task text was stored as `handoffs/chatgpt_to_claude/REPO-IMPORT-001_2026-12-16_import-v3-historical-baseline.md` exactly as received (SHA-256 `37a0583517d4930fb83bee92711c5d8ab78fbf820ea6ec9609939b11204f9700`).
- The register's "Source version/date" is a file-name hint only; no internal dates or revision labels were re-derived.

## 5. Checks performed and results

| Check | Result |
|---|---|
| Every imported record has a provenance entry | 403 imported, 403 register rows (md and csv) |
| Source hashes recalculated | 403/403 equal (source host vs repository vs staged blobs) |
| Duplicate / conflicting records | 17 groups of identical content at more than one path (package re-copies, all kept for package lineage); same file name with different content: none; 381 distinct hashes |
| Historical manifest cross-check (44 manifests, not part of the task's minimum, done to detect conflicts) | 37 consistent; **5 contain entries whose hash differs from the imported file** (`SHA256SUMS_POINTER_SYNC_R6.9/6.10/6.11/6.12`, `SHA256SUMS_R10.10_CANDIDATE`: 10 entries); 2 list one file absent from the source (`SHA256SUMS_R8.9` → Master R8.9; `SHA256SUMS_R9.0` → a "SOURCE Pasted markdown" file). Details in [MANIFEST_CROSSCHECK.md](../../history/MANIFEST_CROSSCHECK.md). Cause `UNKNOWN` / `NOT PROVEN`; not resolved |
| Secret scan of imported files (private-key blocks, common token prefixes, `password/api key/secret/token = value` assignments) | 0 findings. Limits: pattern-based, not a guarantee; contents were not read in full |
| Internal identifiers in imported files (info, policy-accepted) | 66 files contain the two LAN addresses of the Lab/production hosts (67 and 65 occurrences) and 145 files a private home-directory path (458 occurrences); no e-mail addresses (matches are systemd unit examples) |
| Markdown links in repository documents outside `history/v3-baseline/` | see section 5a |
| Git diff review | 413 files staged: 403 imports + `.gitattributes`, task file, 4 history documents, and 4 modified documents (`README.md`, `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, `PISHADOW_V3.md`); no deletions of imported content (6 deleted lines are in the 4 modified documents) |
| No implementation/config/runtime files modified | confirmed: only `.md`, `.txt`, `.csv`, `.gitattributes` added; no code, config, DB or service files exist in the repository |
| Existing handoff records not overwritten | the 3 BOOTSTRAP-001 reports, the BOOTSTRAP-001 task and templates are not in the diff (0 files) |
| Existing commit history | unchanged; one new commit on top of `846dcc8`; nothing rewritten |
| Not performed | no link check inside the 403 imported originals (their links point to the original private working directory and are not expected to resolve); no content review of the originals; no comparison of ZIP members; no push |

## 5a. Link check

Run on the 17 `.md` files outside `history/v3-baseline/` (including this report): 464 relative links, 0 broken (links in code blocks and external URLs excluded).

## 6. Conflicts, uncertainties, deviations

1. **Public-safety wording conflict (mine).** `PISHADOW_V3.md` §6 (written by BOOTSTRAP-001) forbade internal addresses/host names/private paths; the Owner's REPO-IMPORT-001 decision permits publishing historical documentation while forbidding actual secrets. The imported originals contain such identifiers and were **not altered**. I added a clearly marked scope note to §6 (`PROPOSED — Owner to confirm`); `CLAUDE.md` §3 still carries the stricter sentence for new documents. Needs Owner confirmation or a different wording.
2. Five historical manifests do not match the files they name; two name files that are not in the source. Preserved, no side declared correct (section 5).
3. Source draft numbering has gaps (Register draft numbers 9, 10, 12, 13, 15, 29, 30, 31, 34, 42, 43 are absent from the top-level source directory; 060 is in `R10.12`); the missing ones were not searched for elsewhere. Statement that they are absent from the examined directory only.
4. All imported Masters and Current State files carry the status words of their own date; several earlier Masters describe OPEN items later superseded. This import does not reconcile them; the latest authority record found is Master R10.25.
5. `New Text Document.md` not imported (section 3).
6. The task's "repository stays public / security review before deployment" policy is recorded only in the task text; I did not add it to `DECISION_LOG.md` as a numbered decision (no decision ID was assigned by the Owner or ChatGPT). Proposal: ChatGPT/Owner assign a decision ID if wanted.
7. Imported project instruction files (`00`–`04`, `Instruction/`) are historical copies; they are **not** installed or activated by this import. Collaboration Protocol 2.1 `DRAFT / NOT ACTIVE` and Project Instructions Draft 02 `PROPOSED / NOT INSTALLED` remain as their own records state.

## 7. Files added / modified

Added: `.gitattributes`; `history/README.md`; `history/PROVENANCE_REGISTER.md`; `history/PROVENANCE_REGISTER.csv`; `history/MANIFEST_CROSSCHECK.md`; `history/v3-baseline/**` (403 files); `handoffs/chatgpt_to_claude/REPO-IMPORT-001_2026-12-16_import-v3-historical-baseline.md`; this report (separate commit).
Modified: `README.md` (navigation, status line); `CURRENT_STATE.md` (import row, history paragraph); `NEXT_ACTIONS.md` (item 3 note, item 4 DONE locally, new item 7, next-task paragraph); `PISHADOW_V3.md` (§6 scope note, `PROPOSED`).
`DECISION_LOG.md`: not modified. No gate, authorization status, accepted decision or OPEN item was changed.

## 8. Commit

Work commit `34276c3baf5a434468a8e11a67a5a9175dde042b`; report commit follows (see header). Not pushed.

## 9. Decisions requiring Owner review

1. Authorize (or not) the push of the REPO-IMPORT-001 commits to GitHub.
2. Confirm or reword the `PISHADOW_V3.md` §6 scope note (and whether `CLAUDE.md` §3 should be aligned).
3. Whether `New Text Document.md` (private working conversation, 1 MB) and the four ZIP packages should be imported, after a publication review.
4. How the five manifest/file mismatches and the two missing files should be treated (accept as historical, or investigate on the source host).
5. Whether the publication policy of the task should be recorded in `DECISION_LOG.md` with an ID.
6. Notice: once pushed, the imported files, including internal host addresses and a private home-directory path, become public and permanent in practice; the planned security and publication review before deployment is an Owner/ChatGPT item.
