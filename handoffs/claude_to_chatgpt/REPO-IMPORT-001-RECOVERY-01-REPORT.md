# REPO-IMPORT-001-RECOVERY-01 — Completion report

**Task ID:** REPO-IMPORT-001-RECOVERY-01
**Execution status:** COMPLETE (Lab-first stage only; the Owner-held computer-copy stage was not part of this task)
**Date:** 2026-12-20

## Interpretation notes

Starting branch `development/v3-build`, starting commit `74bceebc6cf7142b82664c4e5acfe29b59da1e0d` (the remote head at the start; `main` is `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`). Strict read-only on Lab. Lab locations are given at a sanitized level: "Lab staging area" is a single directory under the system temporary area that holds 282 entries; its real path, host and account names are not published. No archive or source content was copied into the repository; only names, sizes and SHA-256 values are recorded. "Imported copy" means the file under `history/v3-baseline/` at the starting commit.

## Changes made

Only this report is added. No Lab, repository-history, manifest or register file was changed.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/REPO-IMPORT-001-RECOVERY-01-REPORT.md
```

## Commit SHA

The report is committed alone; its SHA is read from the branch (a report cannot contain its own commit SHA). No source commit exists for this task.

## Tests and their actual results

No tests apply (evidence recovery). Checks run, all read-only:

1. **Name search on Lab:** `find <root> -xdev -type f ( -name <exact name> -o ... ) -printf size/date/path` for the 4 archive names, the 10 conflict names, the 2 missing-reference names, plus the patterns `*Pasted*markdown*20261213-114214*` and `*CONTINUITY_PACKAGE*`. Roots searched (sanitized): the Lab user's home, the system temporary area, `/mnt`, `/srv`, `/opt`. `/data` does not exist. Hits occurred only in the temporary area, in one staging directory (4 ZIPs in per-release subfolders, 10 conflict files at its top level).
2. **Hashing:** one Python process on Lab read each found file and each ZIP member into memory (`zipfile.read`, `hashlib.sha256`), printed name/size/CRC/SHA-256, and wrote nothing (no extraction, no temporary files). `ZipFile.testzip()` returned `None` (no corrupt member) for all four.
3. **Comparison against the repository:** locally, SHA-256 of every file under `history/v3-baseline/` was computed and compared with the Lab values and with the manifest-listed values.

## Evidence

### 1. The four ZIP packages — all FOUND, all match the register

| Archive | Result | Actual size | Size match | Actual SHA-256 | Match to register |
|---|---|---:|---|---|---|
| R10.20 package | FOUND | 171,452 | yes | `6a1dd1ab12d4fb503147253531bc75004f59e67b032cea22545d184b9b0e00a1` | yes |
| R10.23 package | FOUND | 203,461 | yes | `00fdf85b755f1fe585161b04abbdabd3c0baa154b1543e1e4bbda332a3c662ed` | yes |
| R10.24 package | FOUND | 102,474 | yes | `5c8c9135601f54f73c94c40eb5dfc2417ec58437e861427fc43681f0e008d2b6` | yes |
| R10.25 package | FOUND | 82,406 | yes | `ac9eda08ce5c81991124e49b8b88ddf6c2a42ce4a944e411e4ea5afb8ad7cd73` | yes |

### 2. ZIP member comparison — VERIFIED by hash, not by name

| Archive | Members | Identical to the same-named imported file in the matching `v3-baseline/R10.xx/` folder | Missing in repo | Extra in ZIP (not imported) | Differing | Duplicate names |
|---|---:|---:|---:|---:|---:|---:|
| R10.20 | 14 | 14 | 0 | 0 | 0 | 0 |
| R10.23 | 16 | 16 | 0 | 0 | 0 | 0 |
| R10.24 | 11 | 11 | 0 | 0 | 0 | 0 |
| R10.25 | 5 | 5 | 0 | 0 | 0 | 0 |
| **Total** | **46** | **46** | **0** | **0** | **0** | **0** |

The matching imported folders contain exactly 14, 16, 11 and 5 files, so no imported file in those folders is absent from its ZIP either. Every member SHA-256 equals the SHA-256 of the imported file; CRC-32 values were recorded on Lab and are consistent with a clean `testzip`. Result: **no unique members exist**.

### 3. The ten manifest-conflict entries — all FOUND on Lab; none matches the listed hash

| Entry | Size (Lab = imported) | Lab SHA-256 (= imported copy) | Listed hash | Lab vs listed | Lab vs imported |
|---|---:|---|---|---|---|
| D6_6b_G0 REGISTER DRAFT_018 | 55,204 | `80886efd84b7a2fc07e3a6aa95460f00effd099135bbb629693b71663822c5de` | `2fda834844a69f1e1940466c007c013018931158ff6f827a21f355a76c3cf457` | MISMATCH | identical |
| MASTER_CONTINUITY …2026-12-12_R6.9 | 50,572 | `0fc214c1c841502b3f9e26e85e0445050b1aabdb1c3f47695be8fa7fa1188baa` | `cc9597433967b195439246693b4a026c85d84770fde316e63c4e4855195de0df` | MISMATCH | identical |
| D6_6b_G0 REGISTER DRAFT_019 | 58,470 | `59c8ec6a41ac437380ee8aa3eda3a1318045c2c91719b3d95a9e6ca61a82b610` | `4784eb6de26984b2cff5738693db4a36ef34c73cd930f12b48c516c058e9ce19` | MISMATCH | identical |
| D6_6b_G0 REGISTER DRAFT_020 | 59,439 | `d82138d96028ed9f5edcfff24c68f8b4f20e7ed3470abe1dff316cfcedb51df6` | `5ab0ed7827147d1544d30b97abb1e4d5987f557c76667cae0de41f2b2e6b9d58` | MISMATCH | identical |
| D6_6b_G0 REGISTER DRAFT_021 | 62,613 | `19ea547195e9febdb5b0cae47594d54fb93274bcdf2b2f3a0a2eea4ae8bbfef7` | `30d2f46c9c3d7e7cc13480397ddef9fdee2c32dd4ba2881375826da241a34bb8` | MISMATCH | identical |
| E2_D04 ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT DRAFT_23 | 99,085 | `d2703776885ce2c853358dd3db02594df9f81077555e43bc1d076559fbbd9be3` | `646dc8f08cbe5777a7a2346eea25b77bd0746835222580f456729c13e714eb2c` | MISMATCH | identical |
| E2_D04 PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL DRAFT_07 | 37,330 | `6310bbd23cd8c297233d8a8315ab1fc551a72dd1663c0fecf4b19256a5a58d67` | `fac34e4bd4cf01dfc5db8f02850a7ab3801a2199a8adf96b9af6ada338265399` | MISMATCH | identical |
| D6_6b_G0 REGISTER DRAFT_059 | 175,180 | `60a3c22dbd6c083be86ad241e5707fa09ae1dd25c14ffe4cdc9d3324896df141` | `a095eab107f75dea1ba61264f2664a63a65b31f7fe12e6cbfb1e94f6bc99ceb6` | MISMATCH | identical |
| E2 HUMAN_DECISION_SHEET DRAFT_44 | 69,753 | `37ee297aae22d7deb8a895f27455266b769919d05b9b22ceb4ee20430a03e7c0` | `07f296faa8c8ee2fa09b5df7b6ef5cc84616372d8b18d5f51eac69f4af2534cb` | MISMATCH | identical |
| E2_D04 V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT DRAFT_05 | 13,578 | `c30a74c9fddfaa1f3b849338c679f48b46afbaf71b769a3f62e8092333ff98af` | `e69a319557e14d7f8c16b57985107c89d768cff9f6b38ccc5ddd50bdd0d843bc` | MISMATCH | identical |

Reading: on Lab, the file bearing each listed name is byte-identical to the file already imported, and neither equals the hash in the manifest. The manifest conflicts therefore persist; Lab does not contain a file with the listed content under that name. Whether another file on Lab or elsewhere has the listed hash was **not tested** (it would require hashing unrelated files, outside scope).

### 4. The two missing manifest references — NOT FOUND IN LAB

| Reference | Listed hash | Result |
|---|---|---|
| `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R8.9.md` | `1c0a539560d066a3ac6a7b62d8d384c4b582fe1355f1d5fb967d7cf28864e8e9` | NOT FOUND IN LAB (exact name and the roots in section "Tests", item 1) |
| `SOURCE  Pasted markdown(20261213-114214).md` | `20a25502e3c520dd5fd5ed8e9e982ce19efbdabcf0794d21a4492fc611e9abc2` | NOT FOUND IN LAB (exact name and pattern `*Pasted*markdown*20261213-114214*`) |

NOT FOUND IN LAB is a statement about the bounded search only. It does not establish that either file is globally unrecoverable.

### 5. Relevance of unique archive material

None exists: all 46 members are byte-identical to files already imported, so the four ZIPs add no historical content. There is therefore nothing to classify against DL-020, no collector code, and no V2 reader, worker or runtime component to consider. No migration is proposed.

## Discovered defects

- The listed hashes of ten manifest entries match no file found on Lab; the Lab file under each name equals the imported one. This leaves the "differs" status in `history/MANIFEST_CROSSCHECK.md` unexplained by Lab evidence.
- The Lab staging area holds 282 entries versus 280 files under `history/v3-baseline/`; the difference was not enumerated (outside the named-file scope) and is not asserted to be meaningful.

## Outstanding risks

- The two missing references and the explanation for the ten hash differences remain unresolved; the Owner-held computer-copy stage (DL-023) is the next place to look.
- The search was by exact name in five bounded roots without elevated rights. Other locations (for example other users' homes, `/var`, `/usr/local`, removable media) and content-based (hash) search were not performed.
- Lab state "not changed" is verified only to the extent possible without writing: no write, extraction or service command was issued, and the single script wrote only to standard output.

## Recommended next step

ChatGPT independent review of this report; then, for the two missing references only, the Owner-held computer-copy search.
