# REPO-IMPORT-001-RECOVERY-01 — Historical Source and Manifest Evidence Recovery

**Task ID:** REPO-IMPORT-001-RECOVERY-01
**Date:** 2026-12-20
**Priority:** P1 — subtask of NEXT_ACTIONS.md item #7
**Mode:** STRICT READ-ONLY
**Target:** Existing Lab source material only; no V2 runtime investigation.

## Objective

Execute the Lab-first portion of Owner-approved DL-023: locate and verify the four excluded continuity ZIP packages and the source files underlying the five historical manifest-conflict manifests and two missing manifest references. Establish whether the ZIP members are byte-identical to the individually imported historical files, identify any unique members, and report whether any unique material has selective relevance to V3 under current Owner decisions. Preserve all original evidence.

## Context

- Owner decision: [DL-023](../../DECISION_LOG.md).
- Existing cross-check: [history/MANIFEST_CROSSCHECK.md](../../history/MANIFEST_CROSSCHECK.md).
- Provenance register: [history/PROVENANCE_REGISTER.md](../../history/PROVENANCE_REGISTER.md), excluded-source entries.
- The first-chat file `New Text Document.md` has been independently reviewed by ChatGPT. Its source-host SHA-256 is `7a0e55a79188d0386e3958e755ee2cb9589d4748b6f9c27e6fd2b8e4812daa86`, size 1,031,075 bytes. It contains early V3 proposals and later historical discussion. It is not an authority document and none of its proposals is automatically adopted.
- Current Owner boundary [DL-020](../../DECISION_LOG.md): V2 downstream readers, workers and other runtime components are excluded from V3. Only reviewed and adapted collectors are eligible for selective migration. V2 remains Git history only; do not investigate former V2 Lab/runtime.
- DL-023 requires Lab read-only search first, then Owner-held computer copies if Lab lacks the evidence. This task performs only the Lab-first stage.

## Scope

### A. Locate and verify the four ZIP packages

Search only for these exact archive names and verify archive SHA-256 and byte size against the provenance register:

| Source identifier | Expected SHA-256 | Expected size |
|---|---|---:|
| R10.20/PI_SHADOW_V3_R10.20_CONTINUITY_PACKAGE.zip | 6a1dd1ab12d4fb503147253531bc75004f59e67b032cea22545d184b9b0e00a1 | 171452 |
| R10.23/PI_SHADOW_V3_R10.23_CONTINUITY_PACKAGE.zip | 00fdf85b755f1fe585161b04abbdabd3c0baa154b1543e1e4bbda332a3c662ed | 203461 |
| R10.24/PI_SHADOW_V3_R10.24_CONTINUITY_PACKAGE.zip | 5c8c9135601f54f73c94c40eb5dfc2417ec58437e861427fc43681f0e008d2b6 | 102474 |
| R10.25/PI_SHADOW_V3_R10.25_CONTINUITY_PACKAGE.zip | ac9eda08ce5c81991124e49b8b88ddf6c2a42ce4a944e411e4ea5afb8ad7cd73 | 82406 |

For each archive:
1. Record whether found, actual size and actual SHA-256.
2. List member names, uncompressed sizes and CRC/hash evidence.
3. Compare each member against its corresponding individually imported file in `history/v3-baseline/` where a match exists. Verify byte identity using hashes; do not assume archive membership equality.
4. Identify missing, extra, duplicate or differing members.
5. For unique members only, inspect enough content read-only to classify selective relevance to V3. Apply DL-020 and the other current Owner decisions. Distinguish useful historical knowledge from implementation that is eligible for migration. Do not recommend carrying V2 readers, workers, downstream/runtime components or architecture into V3.

### B. Search the five conflict manifests' source entries

Search Lab read-only for the exact filenames below. For each match, compute SHA-256 and compare with both the manifest-listed hash and the imported repository copy. Do not replace or edit anything.

- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_018.md` — listed hash `2fda834844a69f1e1940466c007c013018931158ff6f827a21f355a76c3cf457`
- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-12_R6.9.md` — listed hash `cc9597433967b195439246693b4a026c85d84770fde316e63c4e4855195de0df`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_019.md` — listed hash `4784eb6de26984b2cff5738693db4a36ef34c73cd930f12b48c516c058e9ce19`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_020.md` — listed hash `5ab0ed7827147d1544d30b97abb1e4d5987f557c76667cae0de41f2b2e6b9d58`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_021.md` — listed hash `30d2f46c9c3d7e7cc13480397ddef9fdee2c32dd4ba2881375826da241a34bb8`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_23.md` — listed hash `646dc8f08cbe5777a7a2346eea25b77bd0746835222580f456729c13e714eb2c`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_07.md` — listed hash `fac34e4bd4cf01dfc5db8f02850a7ab3801a2199a8adf96b9af6ada338265399`
- `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_059.md` — listed hash `a095eab107f75dea1ba61264f2664a63a65b31f7fe12e6cbfb1e94f6bc99ceb6`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_44.md` — listed hash `07f296faa8c8ee2fa09b5df7b6ef5cc84616372d8b18d5f51eac69f4af2534cb`
- `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_05.md` — listed hash `e69a319557e14d7f8c16b57985107c89d768cff9f6b38ccc5ddd50bdd0d843bc`

These entries occur in the five manifests `SHA256SUMS_POINTER_SYNC_R6.9.txt`, `SHA256SUMS_POINTER_SYNC_R6.10.txt`, `SHA256SUMS_POINTER_SYNC_R6.11.txt`, `SHA256SUMS_POINTER_SYNC_R6.12.txt` and `SHA256SUMS_R10.10_CANDIDATE.txt`.

### C. Search the two missing manifest references

Search read-only for these exact names and compare any found file against the listed hash:

- `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R8.9.md` — `1c0a539560d066a3ac6a7b62d8d384c4b582fe1355f1d5fb967d7cf28864e8e9`
- `SOURCE  Pasted markdown(20261213-114214).md` — `20a25502e3c520dd5fd5ed8e9e982ce19efbdabcf0794d21a4492fc611e9abc2`

## Restrictions

- READ ONLY: no file creation, deletion, rename, edits, permission changes, service changes, mounts, users, root operations, runtime starts/stops, or configuration changes on Lab.
- Do not inspect unrelated Lab files or broaden into a Lab/runtime audit.
- Do not investigate V2 runtime or downstream components. The only permitted V2-related consideration is whether a located collector source is a candidate for selective review under DL-020; do not execute or migrate it.
- Do not access protected market data or perform exchange/network acquisition.
- Do not extract archives to persistent directories. If member bytes must be read for hashing/comparison, use an in-memory/read-only method or a temporary mechanism that leaves no persistent artefacts; report the method.
- Do not copy any archive, source file, private path, internal address, host/account name, secret, credential or sensitive content into the public repository.
- Preserve all historical manifests, registers, files and lineage unchanged.
- If the exact source cannot be found, report the bounded search locations/method and mark it NOT FOUND IN LAB; do not infer that it is globally unrecoverable. The Owner-held computer-copy search is a later stage.

## Expected deliverables

1. Channel B completion report using the existing report template.
2. Sanitized evidence table for all four ZIPs, all ten conflict entries and both missing references: FOUND / NOT FOUND IN LAB; actual size/hash where found; match/mismatch against expected and imported copy.
3. ZIP member comparison summary, including counts and exact status of equality, missing/extra/differing members.
4. Short relevance assessment of unique archive material against DL-020 and current approved V3 decisions.
5. Explicit list of checks not performed and any access/search limitations.

## Acceptance criteria

- All 4 ZIPs, 10 conflict entries and 2 missing references have an explicit result; no silent omissions.
- Hash and size comparisons are reproducible and based on actual files.
- ZIP member equality is either verified or explicitly left NOT VERIFIED with reason.
- No source evidence, Lab state, permissions, services or historical repository records are changed.
- No V2 downstream/runtime component is proposed for migration.
- No private path, internal address, host/account name, secret or sensitive source content is published.
- The report distinguishes NOT FOUND IN LAB from globally unrecoverable.

## Required verification

- Record exact read-only search commands/methods, searched roots at a sanitized level, file sizes, SHA-256 values and archive member counts.
- Confirm Lab working tree/runtime/configuration was not changed by this task, to the extent verifiable without writing.
- Review the complete report for prohibited private information before committing.
- Commit and push only the sanitized Channel B report and permitted evidence summary on the assigned task branch, following CLAUDE.md. Do not publish source archives or raw source content.

## Recommended next step

Return the Lab search results to ChatGPT for independent review. Only after that review should the Owner-held computer-copy search be considered for any items not found on Lab.
