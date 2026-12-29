# V3-RESEARCH-ARCH-001-R58 — Independent review

**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R58-v3-lab-f4-integration`
**Reviewed HEAD:** `4056ed1adc3aac0bbeee6abdc9c540bc5525fc8b`
**Review branch base:** `4056ed1adc3aac0bbeee6abdc9c540bc5525fc8b`
**Verdict:** **FAIL — EVIDENCE PROVENANCE CORRECTION REQUIRED**

## Scope reviewed

Reviewed the R58 Channel A task, the historical BLOCKED report, the follow-up completion report, both sanitized evidence files, the commit ancestry and compare, the R57 source/review, the R56-C2 fixture inputs, and the R56 harness/evidence.

R58 execution/report commits:
- BLOCKED report: `deeb361a59f9ac2cac9602e183c4582bdb376dce`
- evidence: `56594111825478226c14c0f46fc0842a0b77ba91`
- follow-up report / branch tip: `4056ed1adc3aac0bbeee6abdc9c540bc5525fc8b`

The compare from R58 execution-start HEAD `7d7e9a9bfe295b2a303ec999e59ed03ef6c93a84` to final tip shows exactly four added files and no modifications/deletions:
- `evidence/R58/R58_environment_and_load.txt`
- `evidence/R58/R58_harness_stdout.txt`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-REPORT.md` (historical BLOCKED report)
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-REPORT-1.md`

The exact seven pinned source blobs listed in the environment record match the task inputs. The R57 F4 source and R56 harness are the expected pinned versions.

## Findings

### R58-01 — Bounded scope and source pins: PASS

The report and environment record describe the authorized F4 slice only: fixture A, the exact DL-053 parameter grant, fixture B, R57 F4 source, fixture C and synthetic `r56t` helpers. No R37–R39 full DDL or additional writer/runtime component is reported. The pinned source blobs match the task. The DDL order is consistent with DL-053.

### R58-02 — Installation and isolation claims: PASS WITH LIMITATIONS

The report/evidence record PostgreSQL 18.7, a new persistent PGDATA on the dedicated V3 data volume, socket-only port 55433, zero TCP listeners, catalog privilege results, successful stop and retained PG_VERSION. These are coherent and the exact preflight stop condition was respected: the initial attempt stopped, then resumed after the Owner created the target directory.

The review cannot independently access the host or cluster. The host facts and command results remain implementer-reported. Numeric identity comparison against unpublished R32–R35 values remains NOT VERIFIED. The origin of the two `bsu` parameter ACL entries remains NOT VERIFIED and is not inferred here.

### R58-03 — Harness output provenance: FAIL

The published R58 stdout file `evidence/R58/R58_harness_stdout.txt` has blob SHA `8c73ae5bd3e7d488be015d60ba4bb2fc88665886`. The R56 stored harness stdout `evidence/R56/R56_harness_stdout.txt` has the **same exact blob SHA**. GitHub therefore establishes that the two published files are byte-for-byte identical.

The R58 report explicitly says the stored R58 copy was made by copying the R56 stored file, whose hash matched the claimed stripped R58 output. It also says the raw R58 stdout hash equals the raw R56 stdout hash. The output includes a measured concurrency wait duration (C2a) as well as environment and run output. Identical output is possible, but the committed evidence does not establish that the R58 host run produced this output. The claimed raw host file and R58 results JSON are not committed; only their hashes and a hand-assembled summary are present. Hashes without the corresponding run-specific raw artifacts or a run-bound capture record do not independently establish provenance.

Accordingly, the claimed R58 result of 88/88 is plausible and is reported by Claude, but **not independently verified from the published evidence**. The identical stdout is not accepted as R58-specific proof.

### R58-04 — Commit/diff disclosure: PASS WITH DEVIATIONS

The evidence commit message says the full staged diff was read before commit. The follow-up report says the commit occurred before the staged diff was displayed and read; the complete content was inspected afterwards and the commit was not rewritten. This is transparently disclosed, but remains a process deviation. The later report commit says the displayed diff was cut at 160 columns. No content defect was identified in the published files during this review.

### R58-05 — Privacy and retained evidence: PASS WITH LIMITATIONS

The sanitized files avoid publishing the private mount path and account name. The reported privacy grep result is exit 1/no match. Raw command outputs and JSON remain only on the host. The environment file is explicitly hand-assembled, not verbatim. The report correctly distinguishes that evidence from raw outputs and does not claim backup/crash-recovery verification.

## Required correction

Do not recreate the cluster, reload DDL, change F4 source, change the harness, clean up synthetic rows, or touch any other host resource.

Issue a tightly bounded R58-R1 evidence re-verification against the **same existing persistent V3 cluster/database**:
1. Confirm the exact existing PGDATA and database identity, and verify that the cluster is stopped before starting it. Do not inspect or contact the host's separate PostgreSQL service or any V2 resource.
2. Start only this existing cluster manually, socket-only on its existing socket/port settings. Do not initialize, recreate, reload or modify schema/roles/grants/functions.
3. Run the existing pinned R56 harness unchanged against the existing synthetic F4 database. The harness adds synthetic rows; preserve them and do not clean up.
4. Capture stdout directly from this invocation into a newly created, previously nonexistent R58-R1 raw file. Capture stderr, exact command, start/end timestamps, exit status, and the results JSON produced by this invocation. Verify the raw files' hashes immediately. Do not copy or reuse any R56/R58 prior output file.
5. Preserve raw files on the host and publish a sanitized run-bound transcript/summary with hashes. If stdout happens to be byte-identical to R56, retain the independent capture metadata and explain the coincidence; do not present the old R56 file as the R58 capture.
6. Re-run read-only catalog checks and record each command's exit status. Stop only the same V3 cluster and verify the process is gone and PGDATA remains.
7. No source, harness, DDL, decision, production or other Lab changes. Publish one append-only R58-R1 report and evidence files; do not overwrite the original R58 report/evidence.

If the same cluster cannot be safely identified or started, stop and report the exact blocker. No sudo/root or workaround.

## Conclusion

The evidence supports that the persistent V3-only F4 cluster was created and loaded in the approved scope, and that Claude reports a successful 88/88 harness run. However, the published harness stdout is byte-for-byte identical to R56 and was copied from the R56 stored file; the R58-specific raw capture and results JSON are not available for independent inspection. This is a material provenance gap in the core acceptance evidence.

**R58 remains FAIL — EVIDENCE PROVENANCE CORRECTION REQUIRED** until the same-cluster R58-R1 re-verification supplies independently reviewable run-bound evidence. This is not a finding that the F4 integration failed; it is a finding that the current evidence does not independently establish the reported harness execution.
