# V3-RESEARCH-ARCH-001-R58-R1 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R58-R1
**Execution status:** COMPLETE
**Date:** 2026-12-29

## Interpretation notes

- Execution-start HEAD: remote task-branch tip `7ae4ae37331b841b3fcaad858076f328dc7bf8bd` (the task names issuance HEAD `b6415c4ff60ac4f9bd971527588e02ae98a1c0eb`; the actual tip is a later documentation state).
- The independent review finding is accepted as stated: the published R58 stdout had the same blob as the R56 file and was made by copying, so it did not by itself show that R58 produced it.
- One host-side comparison against the earlier R58 raw stdout was run once, after this run's capture, to answer whether the new output equals the old one. The old file was not an input or template of the run.

## Changes made

Host: the existing persistent V3-only cluster was started, the unchanged harness ran once against `pi_shadow_v3_f4_lab`, the read-only catalog checks ran, and the same cluster was stopped. No new cluster, directory, database, DDL, role, grant, function or configuration. The harness adds synthetic rows by design; nothing was cleaned up. Raw captures are in a new directory in the Lab account's work area and stay there.

Repository: a run record, a stdout transcription and this report.

## Changed file paths

A `evidence/R58-R1/R58R1_run_record.txt`
A `evidence/R58-R1/R58R1_harness_stdout_stripped_transcription.txt`
A `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-R1-REPORT.md`

## Commit SHA

The evidence commit SHA is given in the Owner message; this report is committed together with the evidence in one commit, so it cannot contain that SHA. Parent: `7ae4ae37331b841b3fcaad858076f328dc7bf8bd`.

## Tests and their actual results

| Check | Result |
|---|---|
| Harness, helper and catalog SQL blobs (task branch, and re-hashed on the host) | `7b913705…`, `7b7bb18d…`, `a5a651f2…`: all equal the pins |
| Same cluster identified: PGDATA exists, not a symlink, owner the Lab account, mode 0700, same volume as the artifact root and a different directory, `PG_VERSION` 18, no postmaster.pid, port 55433 free, database `pi_shadow_v3_f4_lab` present after start | PASS |
| Start and isolation: `listen_addresses` empty, port 55433, socket permissions 0700, TCP listeners 0 (before and after the run) | PASS |
| Harness `python3 -I`, unchanged, new files for stdout, stderr and JSON | exit 0; stderr 0 bytes; "88 checks, 88 passed, 0 failed"; 20:52:38Z to 20:52:53Z |
| Results JSON parsed | 88 entries, 88 passed, 0 failed (reconciles with the summary line) |
| Row counts before and after | the large tables doubled (for example `artifact_attempt_transition` 142 to 284), consistent with a second full execution on the same database |
| Catalog checks, exit 0 | owner `rss_owner`; SECURITY DEFINER; `proconfig` `{"search_path=pg_catalog, rss",rss.writer_ctx=controlled}`; `rss_writer` EXECUTE yes, PUBLIC no; 0 table privileges; five roles NOLOGIN, non-superuser; parameter ACL bsu SET, bsu ALTER SYSTEM, rss_owner SET; 25 tables, 12 functions, 65 triggers |
| Stop | `pg_ctl stop -m fast -w` exit 0; postmaster PID 3318399 gone; `PG_VERSION` 18 present |
| Host's own PostgreSQL service | not contacted |
| Server log (cumulative) | 0 PANIC/FATAL; ERROR lines 17 to 34 (17 new, matching the intentional negative tests) |

Not run: any V2 or production operation, DDL, cleanup, second invocation of the harness.

## Evidence

`evidence/R58-R1/R58R1_run_record.txt` is a hand-assembled, sanitized record: pins, preflight, per-step UTC times and exit statuses, the exact sanitized command and environment, JSON reconciliation, row counts, catalog results, stop, and SHA-256 of every raw host file (stdout, stderr, meta, JSON). Raw captures stay on the host and are not published.

`R58R1_harness_stdout_stripped_transcription.txt` is a hand transcription, typed from this run's stripped stdout shown on screen. Its sha256 `83697ec1ea699ada532cab5beb043b88af049ccf68612e6e19d16934499b2d66` equals the host-computed sha256 of this run's stripped stdout.

Raw stdout `10_harness.out` sha256 `21e69ba48739b372c56706bdc11491d0a319c2a1fbff8bcee72b794994089eb8` is identical to the R56 and R58 raw stdout. The harness output has no run-specific values, so this is expected. Provenance of the new run rests on its own start/end timestamps and exit status, the new results JSON (raw sha256 `99bc43665997f7742d14bf87d39ff55efccf9c8e90097091f0143ee9e4896fea`, different from the R58 JSON), and the doubled row counts.

Privacy check: the standard forbidden-literal grep over `evidence/R58-R1/*` exited 1 (no match); it is repeated over this report and the whole staged set before the commit (result in the Owner message). I did not observe any hook output and make no claim about a hook.

## Discovered defects

None new. The harness comment about the former absence of an `is_current` re-read remains, non-functional. The origin of the two `bsu` ACL rows stays uninferred.

## Outstanding risks

- The published stdout is a transcription; its exactness rests on the hash match, not on a raw file in the repository.
- Raw captures exist only on one host and are not backed up.
- Still one F4 slice on one host; no power-loss, crash or backup claim.
- Synthetic rows keep accumulating with each harness execution.

## Recommended next step

Independent review of the R58-R1 run record against the raw hashes, then state synchronization by ChatGPT.
