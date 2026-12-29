# V3-RESEARCH-ARCH-001-R58-R1 — Independent review

**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R58-R1-harness-evidence-reverification`  
**Reviewed HEAD:** `53921707ce1f760675062991c7b28ec9375cf343`  
**Execution-start HEAD:** `7ae4ae37331b841b3fcaad858076f328dc7bf8bd`  
**Verdict:** **PASS WITH LIMITATIONS**

## Scope and repository delta

Reviewed the R58-R1 Channel A task, R58 and R58-R1 reports, sanitized run record, published stdout transcription, exact pinned harness and catalog SQL, previous R58 environment evidence, and Git commit/diff.

Claude's R58-R1 commit is `53921707ce1f760675062991c7b28ec9375cf343`, parent `7ae4ae37331b841b3fcaad858076f328dc7bf8bd`. Git compare shows exactly one commit ahead, zero behind, and exactly three added files:
- `evidence/R58-R1/R58R1_run_record.txt`
- `evidence/R58-R1/R58R1_harness_stdout_stripped_transcription.txt`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-R1-REPORT.md`

No existing files were modified or deleted. No source, harness, helper, DDL, state document or decision file changed. The commit message accurately discloses that only staged diff lines 95–256 were displayed in full and the stdout transcription lines 1–94 were verified by a host SHA-256 comparison rather than visually inspected. This is a deviation from a full visual review of the staged diff, but the exact published file content and scope were independently inspected after publication. Privacy grep is reported as exit 1/no match; no hook pass is claimed.

## Findings

### R58-R1-01 — Same-cluster rerun and isolation: PASS WITH LIMITATIONS

The run record reports that the same persistent PGDATA was identified read-only, was not a symlink, remained mode 0700, was on the dedicated data volume and separate from the artifact root, had PostgreSQL 18's `PG_VERSION`, and was stopped before the run. The same database `pi_shadow_v3_f4_lab` was used. The recorded sequence is start, identity/isolation checks, harness, row counts, catalog checks, TCP check, and stop. No DDL reload, schema/role/grant/function change, new cluster, database cleanup or V2/host-service contact is reported.

Socket-only settings and zero TCP listeners are reported before and after the harness. The same cluster was stopped with exit 0; postmaster PID 3318399 was gone and PGDATA persisted. These host facts cannot be independently queried by this reviewer and remain implementer-reported.

### R58-R1-02 — Harness and JSON reconciliation: PASS WITH LIMITATIONS

The pinned harness blob is `7b91370585cf6b332db6275839308f58cff06926`; the helper blob is `7b7bb18d19bd2a28168ee2248b85a4fdbbd0c6b2`; the catalog SQL blob is `a5a651f2a6fe658c7a3e5585b9ef34aafda9e301`. They match the R58-R1 task pins. The harness source writes the results JSON to the path supplied by `R56_OUT` and derives the final summary from the same `RESULTS` collection. The published record reports a fresh invocation with exit 0, stderr 0 bytes, 88 JSON entries, 88 passed, 0 failed, and a matching stdout summary.

The new JSON raw SHA-256 `99bc43665997f7742d14bf87d39ff55efccf9c8e90097091f0143ee9e4896fea` differs from the R58 raw JSON SHA-256 `61c635abffcfbe7f58959ea6bc302f04ef64468619baad5cff4e6874f37c0e7b`. The new minified JSON SHA-256 also differs from the R58 value. The raw JSON is not committed; the reviewer cannot independently recompute these hashes or parse the host JSON. The reported parse/count reconciliation therefore remains implementer-reported, but is internally consistent.

### R58-R1-03 — Same stdout hash: resolved as a provenance concern, with a reporting correction

The R58-R1 raw stdout hash is reported as `21e69ba48739b372c56706bdc11491d0a319c2a1fbff8bcee72b794994089eb8`, identical to the R56/R58 raw stdout. The published transcription also has the same Git blob as the earlier stdout files. This is no longer the sole evidence of execution: the run record contains a new run's timestamps/status and a different JSON hash, and the same database's recorded row counts doubled (for example `artifact_attempt_transition` 142→284 and `artifact_production_attempt` 66→132). These are mutually consistent indicators of a second full harness execution.

One statement in the R58-R1 report/run record is inaccurate: it says the harness prints no run-specific values. The pinned harness source at the C2a check formats the observed lock-wait duration using `%.2fs`; the published transcription includes `0.07s`. That value is run-dependent, although rounded timing can coincidentally match between runs. Therefore identical stdout is possible, but it is not guaranteed by a wholly invariant output format. This does not overturn the rerun evidence because the new JSON hash and doubled row counts are separate reported run-bound indicators. Record this as a non-blocking report wording deviation; do not infer copying solely from the identical stdout hash.

### R58-R1-04 — Catalog and privilege boundary: PASS WITH LIMITATIONS

The pinned read-only catalog SQL is unchanged. The run record reports exit 0 and the expected owner `rss_owner`, SECURITY DEFINER, `search_path=pg_catalog, rss`, `rss.writer_ctx=controlled`, EXECUTE for `rss_writer`, none for PUBLIC, and zero `rss_writer` table privileges. Role flags and parameter ACL are recorded. The origin of the two `bsu` ACL rows remains explicitly NOT VERIFIED and is not inferred. Catalog output and exit status are host-reported, not independently rerun.

### R58-R1-05 — Evidence custody and limitations

The run record is explicitly hand-assembled and sanitized, not a raw capture. It lists hashes for raw stdout, stderr, metadata, JSON and other host outputs. Raw captures remain only on the Lab host and are not backed up. The stdout transcription is hand-typed and its reported SHA-256 is said to match the host-computed stripped stdout. The reviewer can verify that the published transcription is byte-identical to earlier published transcription content, but cannot independently access the host raw capture or re-compute the reported SHA-256. This is a residual evidence-custody limitation, not a reason to reject the reported rerun given the additional run-specific JSON hash and database count deltas.

## Conclusion

R58-R1 meets its bounded objective on the evidence available: it reports a fresh execution of the unchanged harness on the same persistent V3 cluster/database, a reconciled 88/88 result, read-only catalog checks, and a clean stop with PGDATA preserved. No new source or schema changes were made. The prior R58 provenance gap is sufficiently addressed by the distinct run-specific JSON hash, run metadata, and doubled row counts, although those raw host artifacts remain unavailable for independent recomputation.

**R58-R1: PASS WITH LIMITATIONS.**  
**R58: DONE WITH DEVIATIONS / PASS WITH LIMITATIONS**, subject to the original R58 limitations and the residual R58-R1 host-evidence custody limitation. The inaccurate “no run-specific values” wording should be corrected in any future consolidated report; it does not require another Lab run.

No Production approval, rollout, broader Research State Store integration or additional writer is granted by this review.
