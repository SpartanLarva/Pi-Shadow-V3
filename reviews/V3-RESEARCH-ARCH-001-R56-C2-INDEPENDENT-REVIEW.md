# V3-RESEARCH-ARCH-001-R56-C2 — Independent review

**Review date:** 2026-12-29  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R56-C2-exact-accepted-ddl-lab-verification`  
**Reviewed task HEAD:** `fad1f6ed9fffccb84e8359249aea94765b095bbe`  
**Execution-start HEAD:** `1afc4d66d8057dc3eefe0f54268716b6481e34df`  
**Verdict:** **PASS WITH LIMITATIONS — the exact accepted DDL correction and unchanged F4 function are credibly reported as loaded on one disposable PostgreSQL 18.7 cluster; R56-C2 should be recorded COMPLETE WITH DEVIATIONS, not unqualified COMPLETE.**

## 1. Scope and evidence reviewed

Reviewed the complete R56-C2 task delta, Channel B report, R56-C2 builder, all three fixture SQL files, catalog-check SQL, execution wrapper, deterministic comparison and retained run-output evidence. Checked the exact R57 F4 SQL blob, the accepted R56-C1 proposal, DL-061 and the pinned baseline/clarification references.

The reviewer did not access the Lab host or disposable cluster and did not rerun PostgreSQL. Runtime and cleanup statements remain attributed to Claude's report and the retained evidence. This review independently checks repository content, source transformations, consistency and the reported output; it does not claim independent observation of the Lab execution.

## 2. Repository scope and lineage

GitHub compare from execution-start HEAD `1afc4d66d8057dc3eefe0f54268716b6481e34df` to task HEAD `fad1f6ed9fffccb84e8359249aea94765b095bbe` reports **2 commits ahead, 0 behind**, exactly nine added paths and no modified or deleted paths:

- `sql/r56c2_build_fixture.py`
- `sql/r56c2_f4_fixture_a_roles_schema.sql`
- `sql/r56c2_f4_fixture_b_tables_functions.sql`
- `sql/r56c2_f4_fixture_c_grants.sql`
- `sql/r56c2_catalog_checks.sql`
- `sql/r56c2_run.sh`
- `evidence/R56-C2/R56C2_deterministic_comparison.txt`
- `evidence/R56-C2/R56C2_run_output.txt`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-C2-REPORT.md`

The execution-code commit is `6d87582d4604004d523c14b3945e1bb7816b5cdc`; the report/evidence commit is task HEAD `fad1f6ed9fffccb84e8359249aea94765b095bbe`. The branch delta is append-only. No R56/R56-C1/R57 source or prior evidence file is changed.

The R57 F4 source fetched from the task branch has the exact expected blob `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c`. The accepted R56-C1 proposal is blob `7c601dc4570cbf35a7ed01d72b0acbc0cbee8d70`; the report identifies the DL-058 baseline blob `1f02e3888dd561fd379340296e2847f59d50dd1d` and DL-060 clarification blob `aa18e0b0ead23dc5264064fef6c0684be90bf619`. DL-061 authorizes precisely the two corrections applied here.

## 3. Exact accepted DDL transformation

The builder's source ranges and transformations were inspected against the accepted proposal:

- F01 extracts only the comment/table/index unit at baseline lines 669–687 from the §5.4 fence. It leaves `research_outcome` and `outcome_review` in place and appends the extracted unit after the last `artifact_generation` index in §6.3.
- F02 replaces only the specified `IF` line in `rss.check_slot_state` by parenthesizing the existing CASE expression. The CASE branches and comparison are unchanged.
- The DL-053 GRANT is omitted from the fixture's role/schema part and executed separately as the bootstrap-superuser step, as required. This is installation sequencing, not a normative DDL edit.
- The deterministic comparison records the one GRANT-line removal, the 19-line unit relocation plus its preceding blank line, and the one IF-line replacement. It reports equality of the remaining line multiset, correct placement after the final artifact-generation index, and unchanged order/placement of `research_outcome` and `outcome_review`.

This is consistent with the exact accepted DL-061 scope. The previous R56 whole-fence reorder was not repeated. The builder is a text transformation and does not itself parse SQL; the reported PostgreSQL load supplies the execution evidence.

## 4. Reported disposable-cluster and load evidence

The retained run-output record reports:

- PostgreSQL binary and SQL server version both 18.7 (Ubuntu 18.7-0ubuntu0.26.04.1).
- `listen_addresses` empty; a private Unix socket directory with mode 0700; zero TCP listeners reported on the selected port.
- Fourteen listed execution steps with return code 0; all corresponding `.err` files reported empty.
- DL-053 grant executed once, after role creation and before F4 creation.
- Schema parts, the unchanged R57 F4 function and the applicable grants loaded in the stated order.
- Read-only catalog results: F4 owner `rss_owner`, SECURITY DEFINER true, `search_path=pg_catalog, rss`, `rss.writer_ctx=controlled`; `rss_writer` EXECUTE true; PUBLIC EXECUTE false; zero of the checked table privileges granted to `rss_writer` across the 25 `rss` tables.
- The role query reports the five `rss_* ` roles as NOLOGIN and non-superuser. The parameter ACL output shows the `rss_owner` SET entry and bootstrap-superuser entries; it does not show a PUBLIC or `rss_writer` grant.
- No F4 invocation, behavior matrix, concurrency testing or other writer.

The report's scope is appropriately limited. The query reports 65 non-internal triggers, but this count was not analyzed and must not be used as evidence of trigger completeness or correctness.

The reviewer cannot independently verify the one-cluster, socket-only, no-existing-service-access or cleanup claims from the repository alone. They remain Claude-reported Lab facts, supported by the retained run record, not reviewer-observed facts.

## 5. Findings and limitations

### R56-C2-01 — Run-output evidence is a transcription, not a verbatim capture

The report explicitly says `R56C2_run_output.txt` was transcribed from the host's output files; the account name in the `initdb` output was manually replaced, and host hashes of the small `.out` files were not retained. The evidence file's opening sentence nevertheless calls its contents “Verbatim command-tag and query output.” That wording is inaccurate and conflicts with the report's more careful disclosure.

The report's disclosure is the controlling qualification: this is a manually transcribed/sanitized record, not byte-exact stdout/stderr. Do not describe the original raw output as preserved, do not claim independent byte comparison, and do not attempt to reconstruct missing raw bytes. The manual redaction is appropriate for the public repository, but it prevents byte-exact verification. This is a material evidence limitation, not evidence that the DDL load failed.

### R56-C2-02 — Wrapper does not propagate catalog-check failure to its final exit status

In `sql/r56c2_run.sh`, the catalog step is invoked as:

```bash
STEP=15_catalog_checks; step "read-only catalog checks" $P -f "$SRC/r56c2_catalog_checks.sql"
```

Unlike the earlier required steps, it is not followed by `|| exit 1`. If the catalog-check command returned non-zero, the wrapper would continue to stop and remove the cluster and could finish with a successful final shell status. The retained `00_exit_codes.txt` reports `15_catalog_checks rc=0` for this run, so this defect does not contradict the observed run record. It does mean the wrapper's overall exit status is not a reliable acceptance signal for the catalog-check step and must be corrected before any reuse. This review does not authorize another Lab run.

### R56-C2-03 — Exact command transcript is not retained

The Channel A task required retention of exact commands as well as output. The wrapper source shows the command construction and the output record shows step names/return codes, but the committed evidence does not preserve a complete executed-argv/command transcript for the actual run. The report's disclosure that the output files were transcribed further limits reconstruction. Record this as a deviation; do not claim the exact command log was retained.

### Other boundaries

- The catalog privilege query covers ordinary table relations and the named table privileges. It does not establish a broader view/sequence privilege audit; the bounded task did not require a complete role-layout audit.
- The views and unrelated §9.2 grants are excluded, as declared. No full-schema, other-writer or Production-readiness conclusion follows.
- F4 behavior on this exact narrow-F01 fixture remains NOT VERIFIED. R56's earlier behavior matrix used the broader whole-fence reorder. Any behavior rerun requires a separate scoped task and authorization.
- No claim is made that the procedural restore-barrier drain mechanism is implemented or enforced.

## 6. Verdict

**PASS WITH LIMITATIONS.** The exact DL-061 F01/F02 transformation is consistent with the accepted proposal, the unchanged R57 F4 source blob is confirmed in the task branch, and Claude's retained record reports successful schema/function loading and read-only catalog checks on one isolated PostgreSQL 18.7 cluster. No evidence contradicts the reported successful load.

R56-C2 is **COMPLETE WITH DEVIATIONS**, not unqualified COMPLETE, because the exact command transcript and byte-exact raw stdout/stderr were not retained, the evidence file's “Verbatim” label is inaccurate, and the wrapper does not propagate a catalog-check failure to its final exit status. Preserve these limitations. Do not rewrite or replace the historical run evidence.

No SQL, database, Lab, runtime, sudo, rollout, deployment or Production action was performed by this reviewer.

## 7. Recommended next step

Record R56-C2 as DONE WITH DEVIATIONS / PASS WITH LIMITATIONS. Correct the misleading “Verbatim” label only in a new append-only explanatory note or follow-up report if needed; do not rewrite the run evidence. Fix the wrapper's catalog-step exit propagation before any future reuse. Keep a behavior rerun on this exact fixture as a separate Owner-scoped decision/task; it is not necessary to validate the narrow DDL load result reviewed here.
