# REPO-IMPORT-001-RECOVERY-01 — Independent Review

**Review date:** 2026-12-20  
**Reviewed report:** `handoffs/claude_to_chatgpt/REPO-IMPORT-001-RECOVERY-01-REPORT.md`  
**Report commit:** `9328af017f1c7d325d6170f2655905125c141344`  
**Review status:** **PASS WITH LIMITATIONS — Lab-first stage accepted; recovery is not closed.**

## 1. Scope and method

Reviewed the assigned task, its acceptance criteria, the complete Channel B report, the preserved historical manifest cross-check and the first-chat independent review. Confirmed the report commit is the current `development/v3-build` head at review time and has parent `74bceebc6cf7142b82664c4e5acfe29b59da1e0d`. The report commit changes only the report file, consistent with the task's documentation-only publication scope.

This is an independent documentary/evidence review of Claude's reported Lab checks. I did not access Lab or independently recompute Lab file/archive hashes.

## 2. Findings

### F1 — Four ZIP archives and their member sets

**ACCEPTED WITH LIMITATIONS.** All four archive sizes and SHA-256 values in the report match the expected values copied into the assigned task. The report states that all 46 members (14 + 16 + 11 + 5) match the corresponding imported files byte-for-byte, with no missing, extra, differing or duplicate members. This supports the conclusion that the four ZIP packages contain no unique historical material relative to the imported folders, if the reported member-level comparisons were performed as described.

**Limitation:** the public report gives aggregate counts only. It does not publish the member-name/size/hash or CRC comparison rows needed to independently reproduce all 46 comparisons. The task requested member names, uncompressed sizes and CRC/hash evidence. The report states that these values were recorded on Lab but does not include a sanitized member-level evidence table. No source content needs to be published; a compact table of member path (sanitized if necessary), size and comparison result/hash prefix would be sufficient. This is an evidence-presentation gap, not evidence that the comparison is wrong.

### F2 — Ten entries across five conflict manifests

**ACCEPTED.** The report accounts for all ten names and provides actual Lab size and SHA-256 for each. In every case the Lab file is reported byte-identical to the imported repository copy and mismatched against the manifest-listed hash. This agrees with the preserved `history/MANIFEST_CROSSCHECK.md` entries.

The result establishes only that the exact-name Lab files found in the searched roots do not resolve the historical mismatch. It does not identify why the manifest hash differs, nor establish whether a file with the listed hash exists under another name or elsewhere. No hash-based search across unrelated Lab files was authorized or performed; do not infer a cause.

### F3 — Two missing manifest references

**ACCEPTED.** Both references are explicitly reported `NOT FOUND IN LAB` under the bounded exact-name/pattern search. This is not global unavailability and does not satisfy the later Owner-held-copy stage in DL-023.

### F4 — Lab search boundaries and staging-directory count

**ACCEPTED WITH LIMITATIONS.** The searched roots and non-elevated, exact-name approach are stated. The staging area count of 282 versus 280 imported baseline files is disclosed but not enumerated. The report correctly does not assert that the two-entry difference is meaningful. It remains unexplained and outside the named-file search; do not broaden the investigation merely to account for it absent a specific need.

### F5 — Preservation and scope

**ACCEPTED AS REPORTED.** The report states that no Lab writes, archive extraction, service/configuration changes, source publication or historical register/manifest changes occurred. Its single repository change is the sanitized report. No V2 downstream/runtime component is proposed for migration. The ZIP comparison found no unique material to classify or migrate.

## 3. Overall disposition

The Lab-first stage meets the core acceptance criteria: all four ZIPs, ten conflict entries and two missing references have explicit outcomes; actual sizes/hashes are reported for the located files; missing references are not misrepresented as globally unrecoverable; and no V2 runtime carry-forward is proposed.

The review is **PASS WITH LIMITATIONS** because the report omits the member-level evidence table requested by the task, preventing independent reproduction of the 46-member ZIP equality claim from the published report alone. The 282-versus-280 staging count also remains unexplained, but is appropriately disclosed and is not a reason to expand scope.

## 4. Required next actions under DL-023

1. **Owner-held computer-copy search remains outstanding** for the ten conflict-entry source files / manifest-listed content and the two missing references. Search should be limited to the Owner-held copies identified for this recovery; compare actual SHA-256 with both the manifest-listed value and the imported copy. Do not search unrelated files by hashing an unrestricted filesystem.
2. If the Owner-held copies are absent, record each item as unrecoverable only after that stage is completed, preserving the historical manifests, registers and lineage unchanged.
3. Claude may append the sanitized ZIP member-level comparison evidence to the existing report as a never-overwrite follow-up only if the underlying recorded results are available. Do not repeat Lab work solely to improve presentation unless the original evidence cannot be recovered.
4. The bounded security/publication review under DL-024 remains a separate outstanding part of NEXT_ACTIONS item #7.

No architecture, policy, source-code, Lab or Production change is approved by this review.
