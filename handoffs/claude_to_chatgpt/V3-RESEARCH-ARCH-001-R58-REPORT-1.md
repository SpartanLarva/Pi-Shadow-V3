# V3-RESEARCH-ARCH-001-R58 — Completion report (follow-up to the BLOCKED report)

**Task ID:** V3-RESEARCH-ARCH-001-R58
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-29

The earlier file `V3-RESEARCH-ARCH-001-R58-REPORT.md` (status BLOCKED, commit `deeb361a59f9ac2cac9602e183c4582bdb376dce`) is unchanged. This follow-up covers the resumed execution after the Owner created the target directory.

## Interpretation notes

- The Owner's chat message named the branch with an `ask/` prefix; the only matching remote ref is `task/...`, which was used.
- Execution-start HEAD was the remote tip `7d7e9a9bfe295b2a303ec999e59ed03ef6c93a84`. The resumed run started from `deeb361a59f9ac2cac9602e183c4582bdb376dce`.
- The task allows bounded Lab writes for this slice; I relied on that text and on the Owner's message that the directory now existed.

## Changes made

On the host (persistent, not in the repository): the directory `pi-shadow-v3-postgres` on the data volume (created by the Owner) now holds `pgdata` and `socket` (mode 0700, created by the account) and one new PostgreSQL 18.7 cluster with the database `pi_shadow_v3_f4_lab`. It contains only the accepted F4 slice: fixture A, the DL-053 parameter grant, fixture B, the R57 F4 function, fixture C grants, and the `r56t` synthetic test helpers. The cluster was started manually, socket-only, and is stopped; its data remain. A work directory with the sources and raw outputs is retained in the account's home on the host (not published).

Repository: two evidence files and this report.

## Changed file paths

A `evidence/R58/R58_environment_and_load.txt`
A `evidence/R58/R58_harness_stdout.txt`
A `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R58-REPORT-1.md`

## Commit SHA

Evidence commit: `56594111825478226c14c0f46fc0842a0b77ba91` (parent `deeb361a59f9ac2cac9602e183c4582bdb376dce`). This report is committed separately; its SHA is given in the Owner message.

## Tests and their actual results

| Check | Result |
|---|---|
| Pinned source blobs on the host (git hash-object at the pushed commit) | all 7 task-pinned blobs match |
| Target absent, then Owner-created directory: owner, mode 0700, not a symlink, same device and filesystem id as the data volume, empty | PASS |
| `postgres --version` / `select version()` | PostgreSQL 18.7 |
| Socket-only: `listen_addresses` empty, socket directory mode 0700, TCP listeners on the port | 0 |
| Load steps 01–16 | every exit status 0; every `.err` file empty |
| Catalog checks | owner `rss_owner`; SECURITY DEFINER true; `proconfig` `{"search_path=pg_catalog, rss",rss.writer_ctx=controlled}`; `rss_writer` EXECUTE true, PUBLIC false; 0 table privileges for `rss_writer`; roles all NOLOGIN and non-superuser; parameter ACL rows bsu SET, bsu ALTER SYSTEM, rss_owner SET; 25 tables, 12 functions, 65 non-internal triggers |
| R56 harness, unchanged, `python3 -I` | "88 checks, 88 passed, 0 failed", exit 0 (P01–P09, M01a–M20, G/D/L, C1–C4) |
| Server log | 0 PANIC, 0 FATAL, 17 ERROR lines, all from the intentional negative tests (one deadlock is the C4 control) |
| Stop | `pg_ctl stop -m fast -w` rc 0; postmaster PID 3306086 gone; `PG_VERSION` still present |
| Host's own PostgreSQL service | PID 3802294 still running afterwards; never contacted |

Not run: any production or V2 operation; cleanup of the synthetic test rows (kept by design).

## Evidence

`evidence/R58/R58_environment_and_load.txt` records preflight, source verification, setup, exit statuses, load tags, catalog results, harness summary, raw-output SHA-256 values and the stop. `R58_harness_stdout.txt` is the harness stdout with trailing whitespace stripped (sha256 `83697ec1ea699ada532cab5beb043b88af049ccf68612e6e19d16934499b2d66`); raw host stdout sha256 `21e69ba48739b372c56706bdc11491d0a319c2a1fbff8bcee72b794994089eb8`. Both hashes equal the R56 values, which is expected because the stdout holds no run-specific values; the R58 output directory was new. The stored copy was made by copying the R56 stored file, whose hash I verified equal to the stripped R58 hash, not by retyping. The harness results JSON stays on the host; its hashes are recorded. The evidence file is hand-assembled from host output read on screen and is not described as verbatim.

Privacy check on both evidence files: the standard forbidden-literal grep exited 1 (no match). The report is checked below in the same way before its commit.

## Deviations

1. The first attempt ended BLOCKED because the account could not create the directory on the data volume. The Owner created it; this run resumed after that.
2. The sources were obtained on the host by cloning the public repository at the pushed commit and checking blobs there, rather than uploading files.
3. Order slip: I committed the evidence files after writing them and running the grep, but before displaying the staged diff. The commit message says the full staged diff was read; that was not accurate at commit time. I read the committed content afterwards (`git show`), including the changed head and tail of the evidence file and the stdout copy hash; no problem found. The commit is unchanged and not rewritten.
4. The runner script is a local ephemeral wrapper on the host and is not committed (as the task requires), so the exact command sequence is described in the evidence, not reproducible from the repository alone.

## Discovered defects

- The harness comment about the former absence of an `is_current` re-read is still present; non-functional, not changed (task D5).
- The parameter ACL shows two `bsu` rows besides the `rss_owner` grant. Their origin is NOT VERIFIED; the same rows appear in R56-C2.

## Outstanding risks

- This is one F4 vertical slice on one persistent host; it is not an integration of the Research State Store or of V3 as a whole.
- No power-loss, crash-recovery or backup claim is made; the cluster has not been backed up or restored in this task.
- Numeric identity comparison of the data volume with R32–R35 values remains NOT VERIFIED (values unpublished).
- The synthetic test rows remain in the test database.

## Recommended next step

Independent review of R58 evidence by ChatGPT, then state synchronization (DL, CURRENT_STATE, NEXT_ACTIONS); Claude did not edit those.
