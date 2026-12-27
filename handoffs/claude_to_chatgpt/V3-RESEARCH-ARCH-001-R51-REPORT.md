# V3-RESEARCH-ARCH-001-R51 — Completion report (DL-053 installation sequence, Lab verification on one disposable cluster)

**Task ID:** V3-RESEARCH-ARCH-001-R51 (with Addendum 01)
**Execution status:** COMPLETE (every acceptance criterion was observed; limits are listed in section 9)
**Date:** 2026-12-27

Verification-only task. The only repository change is this report. `sql/*`, `DECISION_LOG.md`, `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, all design drafts, earlier reports and reviews, `main` and `development/v3-build` were not touched. The R49 fixtures were retrieved into the scratch directory and were not committed.

## 1. Base and start HEAD

- Execution-start HEAD (remote task branch tip, equal to the local checkout): `a8f06ab289297626efdf07ab20449690ec23f3df`.
- Task base: `6db3dc88aa28327fb1a2211b4b60d60347ce8f04` (R50-C1 remote tip, ancestor of the start HEAD).
- Delta from the base to the start HEAD (verified earlier in the session): `CURRENT_STATE.md` and `NEXT_ACTIONS.md` modified; the R51 task file and Addendum 01 added.
- This report is committed separately; its SHA is given in the Owner message that accompanies it (a report cannot contain its own commit SHA).

## 2. Inputs and blob verification

| Input | Expected git blob | Observed on the verification host (git-blob algorithm over the transferred bytes) | Size |
|---|---|---|---|
| R49 fixture 1 (`sql/r49_f4_fixture_1_schema.sql` at `b48f088425a039bff22684f0908ae82332997b45`) | `838ff80842b6eb66f73ee8a8e95edca6bb5a7e5a` | `838ff80842b6eb66f73ee8a8e95edca6bb5a7e5a` | 17293 bytes, 270 lines |
| R49 fixture 2 (`sql/r49_f4_fixture_2_guards.sql` at the same commit) | `5cb05330a2426fdf1eb7467b800e84ab8c8e3441` | `5cb05330a2426fdf1eb7467b800e84ab8c8e3441` | 9037 bytes, 155 lines |
| R48 SQL (`sql/rss_transition_artifact_attempt.sql`) | `2871feffccf6280d11dfaaa935e536977d56e62b` | `2871feffccf6280d11dfaaa935e536977d56e62b` | 7577 bytes, 147 lines |

The files were extracted from git (`git show <commit>:<path>` for the fixtures; the working-tree copy for the R48 SQL), verified against the expected blobs locally, transferred with the Lab bridge file-put tool, and verified again on the host. All three matched on the first transfer; no transfer was repeated or altered.

## 3. Environment and preflight

- PostgreSQL 18.7 (Ubuntu 18.7-0ubuntu0.26.04.1), x86_64. Binaries in `<PGBIN>` (not on PATH); the client `psql` came from the system path.
- Unprivileged Lab account; home directory writable. No `sudo`, root or escalation was used or needed.
- Scratch directory `<SCRATCH>`: newly created, uniquely named (timestamp plus process id), mode 700, empty at creation. A pointer file in the account's home directory held its path; it was task-created and was removed at cleanup.
- Bridge note: the bridge tool description says state-changing commands need Emo's explicit yes in chat; the Owner's R51 task, which states the bounded authorization, was the yes relied on.

## 4. Cluster creation (commands as summarized; exit statuses as observed)

| Step | Command (summarized, not verbatim) | Exit |
|---|---|---|
| Socket directory | `mkdir -m 700 <SCRATCH>/sock` | 0 |
| initdb | `<PGBIN>/initdb -D <SCRATCH>/pgdata -U bsu --auth-local=trust --auth-host=reject --no-instructions` | 0 |
| start | `<PGBIN>/pg_ctl -D <SCRATCH>/pgdata -l <SCRATCH>/server.log -w -o "-c listen_addresses='' -c unix_socket_directories='<SCRATCH>/sock' -c unix_socket_permissions=0700 -c port=55431" start` | 0 |

`bsu` is the disposable cluster's bootstrap superuser, created by `initdb -U`. Every `psql` call used `-h <SCRATCH>/sock -p 55431 -U bsu`, so default sockets and existing clusters were never addressed. Proof after start: `listen_addresses` is empty; `unix_socket_directories` is `<SCRATCH>/sock`; `port` is 55431; the socket directory is mode 700 and holds only the new socket and its lock file; `current_user` is `bsu` with superuser true.

## 5. Executed order (all `psql` calls used `ON_ERROR_STOP`)

| # | Step | Session | Observed |
|---|---|---|---|
| 1a | `CREATE DATABASE r51db` | bootstrap superuser | exit 0 |
| 1b | fixture 1 | own session (the file sets `ROLE rss_owner` itself) | exit 0; before: `session_user=bsu current_user=bsu`; end: `session_user=bsu current_user=rss_owner` |
| 1c | fixture 2 | own, separate session | exit 0; end: `session_user=bsu current_user=rss_owner` |
| 1d | role check (read-only, bootstrap superuser) | fresh session | `rss_owner|f|f` and `rss_writer|f|f` (rolsuper, rolcanlogin); count of `rss.transition_artifact_attempt` functions before the grant: `0` |
| 2 | exactly `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` | fresh bootstrap-superuser session, no `SET ROLE`; shown `session_user=bsu current_user=bsu` immediately before | exit 0 |
| 3 | `SET ROLE rss_owner`, then load the unchanged R48 SQL | fresh separate session; shown `session_user=bsu current_user=rss_owner` before the load and after it | exit 0; no error output |
| 4 | the two required queries | fresh bootstrap-superuser session; shown `session_user=bsu current_user=bsu` | see section 6 |

Addendum 01 handling: because the fixtures leave the effective role as `rss_owner`, they were run in sessions of their own, and the grant ran in a **separate fresh session** that never had `SET ROLE` applied, so no `RESET ROLE` was needed. The grant therefore never ran while `rss_owner` was the effective role. The order grant-before-function-creation holds by construction: the function was created in step 3, after step 2 returned exit 0.

## 6. Query evidence (literal output, sanitized only by the absence of any path)

Query 1:

```
SELECT pg_catalog.has_parameter_privilege('rss_owner', 'rss.writer_ctx', 'SET');
 has_parameter_privilege
-------------------------
 t
(1 row)
```

Query 2:

```
SELECT parname, paracl FROM pg_catalog.pg_parameter_acl WHERE parname = 'rss.writer_ctx';
    parname     |            paracl
----------------+------------------------------
 rss.writer_ctx | {bsu=sA/bsu,rss_owner=s/bsu}
(1 row)
```

Reported literally. The ACL has two entries: the bootstrap superuser (`bsu`, with `s` and `A`) and `rss_owner` (`s`, granted by `bsu`). No entry for PUBLIC and none for `rss_writer` appears in this row; I draw no further inference.

Supplementary read-only observations (not required by the task):
- `pg_parameter_acl` held exactly 1 row in total.
- `rss.transition_artifact_attempt`: owner `rss_owner`, `prosecdef` true, `proconfig` `{"search_path=pg_catalog, rss",rss.writer_ctx=controlled}`, `proacl` empty (NULL).
- Functions in schema `rss` whose configuration mentions `writer_ctx`: 1. The F4 function is the only writer function created.
- `rss.artifact_attempt_transition` held 0 rows.

## 7. Cleanup

| Step | Result |
|---|---|
| `pg_ctl -D <SCRATCH>/pgdata -m fast -w stop` | exit 0; "server stopped" |
| postmaster (pid recorded from `postmaster.pid` before stopping) | gone (`kill -0` failed) |
| processes referencing `<SCRATCH>` | the only match printed was the `sed` filter of my own cleanup command line, not a database process; I did not run a second check, so this is recorded as observed |
| socket directory after stop | empty (socket and lock file removed by the server) |
| scratch contents before removal | `fx1.log`, `fx2.log`, `initdb.log`, `pgdata`, the three input SQL files, `server.log`, `sock`, `start.out` only (all task-created) |
| `rm -rf` of `<SCRATCH>` | exit 0; directory absent afterwards |
| pointer file in the home directory | removed, exit 0; zero entries matching `r51` remain in the home directory |

Only the process I started was stopped. No other process, cluster or file was touched. The logs were not retained (the scratch directory held only task material, and the evidence is transcribed above).

## 8. What did not happen

No F4 invocation, no R1 to R9 matrix, no concurrency test, no other writer function; no `ALTER SYSTEM`, no `WITH GRANT OPTION`, no grant to PUBLIC or `rss_writer`, no second parameter grant; no connection to, inspection of or change to any existing database, service, cluster, socket or data directory; no package installation or download; no `sudo` and no root access; no persistent service; no network exposure (TCP disabled); no Production action; no change to the R48 SQL, design text, decisions or state documents. No step failed or was aborted, and no step was repeated.

## 9. Limits and risks

- The result covers one cluster of PostgreSQL 18.7 with the R49 test-only fixtures, not a production role layout. The fixtures create `rss_owner` and `rss_writer` as NOLOGIN, non-superuser roles, as observed in step 1d.
- The bootstrap user `bsu` is a disposable superuser of the test cluster; the real bootstrap identity is out of scope.
- F4 was created but never run; this report says nothing about its runtime behavior beyond R49.
- Pre-commit hook: its output is expected to be blank; no hook pass is claimed.
- Command text in section 4 is summarized, not verbatim; the grant text in step 2 and the two queries are exact.
- DL-053's own statements (cluster-level, once per cluster, no secret) are decision text; this run observed only the order and effect, not those claims.

## 10. Recommended next step

ChatGPT review of this evidence. If accepted, the DL-053 installation sequence in the successor draft (§7.4a) can be updated from "not executed" to "verified on one disposable cluster" in a separate documentation task. That change is not made here.
