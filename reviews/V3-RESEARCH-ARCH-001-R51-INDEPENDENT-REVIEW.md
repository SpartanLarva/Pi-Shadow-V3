# V3-RESEARCH-ARCH-001-R51 — Independent review

**Review date:** 2026-12-27  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R51-dl053-installation-sequence-lab-verification`  
**Reviewed task HEAD:** `0c59493ecdf79873ab6bd9ecdd009c99377d6f60`  
**Execution-start HEAD reported by Claude:** `a8f06ab289297626efdf07ab20449690ec23f3df`  
**Verdict:** **PASS WITH LIMITATIONS** — the report provides credible, internally consistent evidence that the bounded DL-053 installation sequence succeeded on one new PostgreSQL 18.7 disposable cluster. Two documentation/evidence qualifications remain: the ACL output includes the bootstrap superuser's own ACL entry, and the cluster commands are summarized rather than verbatim. Neither invalidates the observed grant to `rss_owner` or the successful creation of F4 under that role.

## 1. Scope and evidence reviewed

Reviewed:
- R51 Channel A task and Addendum 01;
- R51 Channel B report, commit and complete report diff;
- R50-C1 successor draft §7.4a;
- unchanged R48 F4 SQL source and its blob identity;
- R49 fixture references and expected blob identities;
- R51 task-branch comparison and the recorded `NEXT_ACTIONS.md` / `CURRENT_STATE.md` state.

This is an independent repository/report review. The reviewer did **not** access the Lab environment, recreate the cluster, rerun SQL, inspect the deleted scratch directory or independently observe the execution. Lab results below are therefore attributed to Claude's report and checked for consistency against the retained task, source and repository evidence.

## 2. Repository topology and scope

GitHub comparison from the stated execution-start HEAD `a8f06ab289297626efdf07ab20449690ec23f3df` to the R51 task branch reports **1 commit ahead, 0 behind**, with exactly one added path:
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R51-REPORT.md`

The report commit is `0c59493ecdf79873ab6bd9ecdd009c99377d6f60`. Its complete commit diff adds the 116-line Channel B report and changes no existing path. The branch base is the stated execution-start HEAD.

The unchanged R48 SQL remains blob `2871feffccf6280d11dfaaa935e536977d56e62b`. The report records fixture 1 and fixture 2 hashes matching the exact R49 fixture blobs. `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`; `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`. Independent GitHub comparisons show both branches identical to those recorded SHAs.

No R48 source, design draft, decision, existing database/service, production resource, `main` or `development/v3-build` change is present in the R51 execution delta.

## 3. Technical review of the installation sequence

The report's chronology is consistent with the task and Addendum 01:

1. A fresh disposable database was created on the new cluster.
2. The two unchanged R49 fixture files were applied in separate sessions. Each left the effective role as `rss_owner`, as the report records.
3. A fresh bootstrap-superuser session was used for the parameter grant. The report records `session_user=bsu` and `current_user=bsu` immediately before the grant, so the grant was not run while `rss_owner` was the effective role. Using a fresh session correctly satisfies Addendum 01's role-reset intent; an explicit `RESET ROLE` was unnecessary.
4. A separate session applied `SET ROLE rss_owner` and loaded the unchanged R48 F4 SQL. The reported supplementary catalog inspection shows owner `rss_owner`, `prosecdef=true`, and the expected pinned search path and writer-context setting.
5. The two prescribed read-only queries were executed in a fresh bootstrap-superuser session.

The report's evidence for the grant and creation order is coherent. Query 1 returned `t`; the ACL row records `rss_owner=s/bsu`, i.e. SET granted by `bsu`, with no grant-option marker. The reported F4 owner and SECURITY DEFINER properties support that the function was created under the intended role. The report also states that the only writer function created was F4 and that it was not invoked, as required.

The report does not claim that R51 retested F4 runtime behavior, the R1–R9 matrix, concurrency, or production role layout. That is correct: those activities were outside R51's authorization.

## 4. Finding R51-F01 — clarify the literal ACL expectation (non-blocking)

R50-C1 §7.4a describes the expected Query 2 result as one row whose ACL "lists only rss_owner". R51 reports the literal result:

```
{bsu=sA/bsu,rss_owner=s/bsu}
```

PostgreSQL 18 documents `s` as the parameter `SET` privilege and `A` as `ALTER SYSTEM`. The catalog is cluster-shared. See:
- https://www.postgresql.org/docs/18/ddl-priv.html
- https://www.postgresql.org/docs/18/catalog-pg-parameter-acl.html

The observed row contains the bootstrap superuser's own ACL entry (`bsu=sA/bsu`) as well as the intended `rss_owner` entry (`rss_owner=s/bsu`). This does **not** show an additional grant to an application role: the report explicitly makes no inference about PUBLIC or `rss_writer`, and no such entry appears in the returned row. The `rss_owner` entry itself has SET only and no grant option.

The test therefore supports DL-053's intended non-superuser owner grant. However, the draft's literal phrase "lists only rss_owner" does not match the observed ACL text. A later documentation-only correction should say that `rss_owner` is the only non-superuser grantee established by this grant, while the bootstrap superuser's own ACL/owner privileges remain visible in the catalog output. Do not alter DL-053 or infer PUBLIC/`rss_writer` privilege state from this one row.

## 5. Evidence limitations

1. **Commands are summarized, not verbatim.** R51 required exact initialization/start/stop command evidence. The report supplies the material flags, sanitized scratch-path placeholders and exit statuses, but explicitly says the commands are summarized. The evidence is sufficient to assess the intended isolation settings, but the exact original command lines cannot be reconstructed from the report.
2. **Raw logs were not retained.** The report transcribes the relevant observations and literal query output. The reviewer cannot independently reproduce the run from retained raw terminal evidence.
3. **Cleanup process scan was not repeated.** The report records the postmaster PID as gone, the socket directory empty, the task-created scratch directory removed, and that the only process-search match was the cleanup command's own `sed`. It explicitly discloses that it did not run a second process check. This is a minor cleanup-evidence limitation, not evidence that a database process remained.
4. **One test fixture and one PostgreSQL version.** The result is limited to one PostgreSQL 18.7 disposable cluster using the R49 test-only fixtures. It does not establish a production role layout or other PostgreSQL versions.

The report is appropriately candid about the absence of a pre-commit hook pass claim. The commit records a privacy grep with no match and a complete staged diff review; the reviewer inspected the complete committed report diff.

## 6. Verdict and next action

**PASS WITH LIMITATIONS.**

R51's bounded technical objective is met: the report credibly records the exact DL-053 grant executed by the disposable bootstrap superuser after `rss_owner` existed, successful creation of the unchanged F4 function as `rss_owner`, and successful read-only verification of the parameter privilege and ACL. No blocking defect is identified in the R51 execution evidence.

The next justified action is a separate, documentation-only task to update the R50-C1 successor draft §7.4a:
- change the query status from `PROPOSED — NOT RUN` to a factual, task-scoped statement that it was run on one PostgreSQL 18.7 disposable cluster under R51;
- record the literal observed ACL output and clarify the bootstrap-superuser ACL entry as in R51-F01;
- cite the R51 report and preserve the distinction between this installation-sequence test and F4 behavioral/runtime validation;
- do not change DL-053, F4 semantics, R48 SQL, any grant in an existing cluster, or any production/database state.

This review does not authorize schema rollout, another Lab run, another writer, deployment or Production activity.
