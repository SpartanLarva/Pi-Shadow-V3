# V3-RESEARCH-ARCH-001-R49 — Independent review

**Review date:** 2026-12-27  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R49-f4-postgresql-lab-verification`  
**Reviewed task HEAD:** `b48f088425a039bff22684f0908ae82332997b45`  
**Execution-start HEAD reported by Claude:** `2664c469b29e54527edc5e821665b87b713e179f`  
**Verdict:** **PASS WITH LIMITATIONS** — the bounded Lab verification is credible and the reported final test run is consistent with the inspected source, but the report's evidence is not independently reproducible from retained raw output, R49-D01 remains an Owner decision, and the fixture does not establish full-schema/F5 integration.

## 1. Scope and evidence reviewed

Reviewed the R49 Channel A task, R49 Channel B report, all seven new R49 files, the unchanged R48 F4 SQL source, the R47-C2 F4 contract and relevant DL-044–DL-052 decisions. Inspected the R49 commit sequence and GitHub compare metadata. Consulted PostgreSQL 18 documentation and source for parameter ACLs, function ownership and SECURITY DEFINER execution.

This is an independent source/repository review. The reviewer did **not** access Lab, recreate the cluster, rerun the harness, execute SQL, or independently observe the 88-check run. Execution results below are therefore attributed to Claude's report and checked for consistency against the retained harness and fixture source; they are not reviewer-run results.

## 2. Repository topology and scope

GitHub comparison from the stated execution-start HEAD `2664c469b29e54527edc5e821665b87b713e179f` to the R49 task branch reports **5 commits ahead, 0 behind**, with exactly seven added paths and no modified/deleted paths:

- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R49-REPORT.md`
- `sql/r49_f4_pg_lab_harness.py`
- `sql/r49_f4_fixture_1_schema.sql`
- `sql/r49_f4_fixture_2_guards.sql`
- `sql/r49_f4_fixture_2b_parameter_grant.sql`
- `sql/r49_f4_fixture_3_grants.sql`
- `sql/r49_f4_fixture_4_helpers.sql`

The report commit `b48f088425a039bff22684f0908ae82332997b45` adds only the Channel B report; its reported parent is `5018063f8232485b49d4ee036efa5ed64f65e1f4`. R48's SQL source remains unchanged at the reported blob `2871feffccf6280d11dfaaa935e536977d56e62b`. Independent branch comparisons confirm `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e` and `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.

No scope expansion, production action, existing database/service use, or mutation of R48 source is evidenced in the repository diff.

## 3. Technical review of R49 verification

### 3.1 Fixture fidelity and scope

The fixture extracts the relevant F4 tables, domains, result type, restore-barrier dependencies, transition-chain/projection/deferred-current guards, and the R48 function prerequisites from the named R47-C2 sections. The source markers make the derivation reviewable. The omitted generation, slot-event and unrelated writer objects do not appear in the R48 F4 function's direct read/write path. The omission of `artifact_slot_event` and `check_slot_state` is nevertheless material to the meaning of the seeded `CONFLICT_HOLD` cases: R49 tests F4's reaction to the slot projection value, not the complete F5/slot-event invariant.

Direct privileged seeding of `CONFLICT_HOLD` and an F5-style closed attempt is acceptable for isolated F4 branch tests, provided it is not represented as testing F5 integration. The report correctly marks F1–F3/F5 interaction and complete-schema behavior NOT VERIFIED.

### 3.2 Contract matrix and runtime claims

The harness source covers the R47-C2 §7.9a matrix rows 1–20 and the additional 11a, 11b, 15a and 18a cases. It checks R1–R8 result codes and logical snapshots, and R9 result/history/projection shape. The concurrency harness uses separate psql processes and monitors `pg_stat_activity` for lock waits; this is materially stronger than sequential-call evidence. The reported outcomes (one R9 and one R6 for duplicate start; post-lock R8 when the slot changes to CONFLICT_HOLD; R9/R4 for duplicate terminal close) are consistent with the R48 D-2 lock/re-read sequence and D-4 replay ordering.

The 88/88 final run, 19 unchanged R48 offline tests, and two negative-control mutations are **reported**, not independently rerun. The retained harness source is consistent with those claims, but the raw terminal output and JSON were deleted with the scratch directory. The report correctly discloses this.

### 3.3 Harness assertion qualification

The harness's R9 state-shape check verifies that the expected transition appears in the post-state prefix and that the projection/slot prefix is correct. Its `record()` check only requires that the snapshot changed. It does not programmatically assert the exact delta of the global history row count; the `rows=` suffix is captured but not compared. The R48 function source itself contains one explicit history INSERT on the sole R9 path and no loop or nested writer call, so source inspection supports the one-append design. However, the report's claim that the harness independently asserted an exact one-row delta is stronger than the retained assertion code proves. Treat exact one-row verification as source-supported and report-observed, not fully enforced by this harness assertion.

Some guard checks also assert only that a statement fails rather than asserting the precise SQLSTATE/message. They are useful negative controls but should not be described as exhaustive classification of guard failure causes.

### 3.4 Execution evidence and hygiene

The report explicitly discloses that the full staged diff of the four interim commits was not printed in full at execution time, the pre-commit hook emitted no visible output, and raw run output was not retained. These are evidence limitations, not grounds to invent a successful hook result or reconstruct missing output. The report commit's full staged diff was reviewed according to the report. The repository compare shows only the seven intended additions; no prior source was overwritten.

The reported isolated-cluster setup (fresh scratch directory, Unix socket only, TCP disabled, synthetic data, no sudo/package installation, no connection to the existing cluster) and cleanup are internally consistent with the recorded commands and restrictions. They remain Claude-reported Lab observations, not reviewer-observed facts.

## 4. Finding R49-D01 — confirmed contract gap

R49-D01 is valid and blocks creating the F4 source exactly as the current contract instructs on the tested PostgreSQL 18.7 system.

R48's function carries:

```sql
SET rss.writer_ctx = 'controlled'
```

The R47-C2 contract makes `rss_owner` a non-superuser owner and describes the writer grants, but does not establish the required parameter ACL before the function is created. The first R49 creation attempt as `rss_owner` failed with the reported permission error. Adding the test-only statement

```sql
GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;
```

allowed the unchanged F4 source to be created by `rss_owner`, and the final run then verified that the function's owner was `rss_owner`, it was SECURITY DEFINER, its pinned `search_path` and function-local setting were present, and `rss_writer` had EXECUTE but no direct table DML.

Relevant PostgreSQL facts:

- Parameter ACLs are **cluster-wide, not per database** (PostgreSQL's original parameter-privilege implementation notes this explicitly).
- PostgreSQL treats configuration parameters as owned by the bootstrap superuser for GRANT processing; the PostgreSQL 18 source sets `ownerId = BOOTSTRAP_SUPERUSERID` in `ExecGrant_Parameter`. Therefore the parameter grant is an administrative/bootstrap action, not something `rss_owner` can self-grant.
- The privilege needed here is only `SET` on this one parameter. Do not grant `ALTER SYSTEM`, `WITH GRANT OPTION`, `PUBLIC`, or `rss_writer`.
- `rss_owner` is NOLOGIN in the contract. The grant should remain attached only to that dedicated owner role.
- A custom GUC placeholder remains user-settable at ordinary session level; the parameter ACL required to persist the setting in function `proconfig` does not turn `rss.writer_ctx` into an authentication secret. The security boundary must continue to rely on the absence of direct DML grants and the SECURITY DEFINER owner, not on secrecy of the GUC value.

### Available resolution paths (Owner decision required)

**A. Explicit parameter privilege (recommended).** Add a narrowly scoped cluster-bootstrap prerequisite, executed by the bootstrap superuser after role creation and before writer-function creation:

```sql
GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;
```

Keep all writer functions owned by the non-superuser NOLOGIN `rss_owner`; continue to grant EXECUTE only to the intended caller roles; do not grant the parameter privilege to `rss_writer` or PUBLIC. Record that this is a cluster-wide administrative ACL and include a verification query for `has_parameter_privilege('rss_owner', 'rss.writer_ctx', 'SET')`. This is the smallest change to the existing ownership/deployment model and is the only resolution path exercised successfully by R49.

**B. Superuser creation followed by ownership transfer.** Have a bootstrap superuser create the function with its `SET` clause and then `ALTER FUNCTION ... OWNER TO rss_owner`. PostgreSQL's SECURITY DEFINER call path switches to the function owner before applying `proconfig`; the current custom placeholder is applied as a USERSET setting for a non-superuser definer. This path is plausible, but R49 did not test it. It also makes every writer-function create/replace operation a superuser-controlled deployment step and should not be selected without a separate Lab test proving execution, replacement and ownership behavior.

**C. Redesign the writer-context mechanism.** Remove reliance on a function-level custom GUC and use a different explicit guard mechanism. This is the broadest change and would need a new technical proposal and evidence; it is not justified while A is available and consistent with the existing model.

**Reviewer recommendation:** choose A unless the Owner has a deliberate policy against cluster-level parameter ACLs. It preserves the intended `rss_owner` model, avoids making routine writer DDL superuser-owned, and has already passed the relevant creation and execution path in R49's disposable cluster. This is a recommendation, not an Owner decision.

## 5. Remaining limitations

1. R49's fixture is intentionally a subset; complete-schema interaction remains NOT VERIFIED.
2. Actual F5/F1–F3 integration and slot-event invariant behavior remain NOT VERIFIED.
3. Only PostgreSQL 18.7 and READ COMMITTED were tested.
4. Crash/restart, replication, backup/restore, disconnect-mid-transaction, SERIALIZABLE and performance/scale behavior remain NOT VERIFIED.
5. The restore-barrier test used a rolled-back transaction; durable operational barrier sequencing was not exercised.
6. Raw terminal output and harness JSON are not retained; interim full staged diffs and hook output are unavailable.
7. The exact one-row delta is not fully asserted by the retained harness code, although the F4 source has one explicit append path.
8. R48-L02 `op_result` fields beyond `result_code` remain a provisional implementation choice, not an Owner-approved API contract.

## 6. Conclusion and next action

R49 provides credible bounded PostgreSQL execution evidence for the unchanged R48 F4 function on the stated PG 18.7 disposable cluster. The final run is reported as 88/88 passing, with the offline 19-test suite unchanged and real overlapping-session waits observed. This is **not** full-schema integration, proof of F5/other-writer behavior, or Production readiness.

The substantive R49-D01 contract gap is confirmed. Do not proceed to the next writer or declare the writer-function creation process complete until the Owner selects the resolution path. If the Owner accepts option A, the next task should amend the existing R47-C2 contract and creation order to add the narrowly scoped cluster-bootstrap parameter grant, independently review that amendment, and perform a focused PostgreSQL Lab verification of the revised installation sequence. Do not alter the accepted F4 transition semantics, R48 function body, or Production configuration as part of that correction.
