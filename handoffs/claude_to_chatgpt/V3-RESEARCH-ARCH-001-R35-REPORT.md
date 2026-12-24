# V3-RESEARCH-ARCH-001-R35 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R35
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-24
**Owner authorization:** `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R35-2026-12-24-owner-execution-authorization.md` (Owner "да одобрявам", exact R35 scope).
**Execution-start HEAD:** `2c797cfbc2652e758e6436b99fb1ff18b5411257` (task branch `task/V3-RESEARCH-ARCH-001-R35-coordinated-checkpoint-restore`). The report commit SHA is given in the Owner message, not here.

## Deviations (stated first)

1. **Barrier-release harness bug; stage output lost.** The test barrier was a held transaction with an EXCLUSIVE lock on the finalized-reference table, kept open by a client running a long sleep. After the manifest and the artifact backup were done, my harness killed the client process, but the server session kept sleeping and kept the lock, so the first post-anchor insert blocked and the stage call timed out (the tool call returned a timeout and its printed JSON was lost). I ended the stuck barrier session with `pg_terminate_backend` **inside the disposable cluster** (it rolled back; it had changed nothing), after which the stage completed normally (journal, state file, post-anchor rows). The stage's own `barrier_released` flag was computed before the lock actually went away and is therefore **not relied on**. Instead I verified afterwards, read-only: 0 exclusive locks on the table, 23 rows, and the post-anchor references present. Data written under the barrier is unaffected: the barrier was held for the whole of the base backup, anchor creation, manifest creation and artifact copy.
2. **Results of the lost stage reconstructed read-only.** The lost JSON contained the barrier-blocking flags and verification flags. I read back what persists: the disposable cluster log shows exactly one `canceling statement due to lock timeout` for the test insert made while the barrier was held; that test row (reference 999) is not in the table; the journal and state file show the identities below; `pg_verifybackup` re-run on the same backup returned success; the database-side verification event exists, and the harness appends it only if `pg_verifybackup` returned 0 **and** the restore-point record was found by `pg_waldump` in the archived segment. I did not separately print the `pg_waldump` result; the evidence for it is that code path plus the later successful restore to that exact restore point.
3. **One harness flag is meaningless.** The writer-test output contains `two_verified_orders_both_ok: true`, which was a hard-coded value, not a result. I ignore it. The reversed order of the two side-verification events was tested separately (section 6) and the selector accepted it.
4. **Harness-defined sequence.** To bind every event to the same anchor and manifest (as the task requires), the harness appends `CHECKPOINT_PREPARING` **after** the cut, anchor, manifest and artifact-backup copy exist (all identities known), and the two verification events record the independent verifications. This is a test-harness interpretation of R22-R1 §6, not a selected production ordering.
5. Harness, fixtures, schema and outputs were not committed (per task); they were removed during cleanup.

## 1. Preconditions (read-only, before the first write)

| Item | Result |
|---|---|
| OS / kernel | Ubuntu 26.04, kernel 7.0.0-44-generic |
| Filesystem | ext4, `rw,relatime` (data volume) |
| R33 artifact root | Real directory (not a symlink); owner and group are the Lab account and its primary group; mode 0700; empty (0 entries) |
| Identity | Device number and filesystem identifier equal the R32/R33/R34 values |
| Tools (all found) | `initdb`, `pg_ctl`, `psql`, `pg_basebackup`, `pg_verifybackup`, `pg_controldata`, `pg_waldump`, `pg_resetwal`: all PostgreSQL 18.7 (Ubuntu build 18.7-0ubuntu0.26.04.1) |
| Isolation | TCP listening disabled (`listen_addresses` empty, confirmed in the running cluster); Unix socket directory inside the workspace, mode 0700; every client call used an explicit workspace socket and port; no default connection target; home, temporary-directory and service-file environment variables pointed into the workspace |

No sibling directory or existing research data was listed or inspected. The pre-existing PostgreSQL service was not contacted, inspected or stopped.

## 2. Layout (sanitized, test-only)

One workspace (mode 0700) beneath the R33 root containing: `pgdata` (disposable cluster 1), `walarch` (WAL archive written by `archive_command`), `backup/base` (plain-format `pg_basebackup`, WAL streamed, SHA-256 manifest), `art` (live synthetic objects), `manifest` (immutable manifest), `artbak/<artifact-backup-id>` (artifact backup), `journal` and `anchor` (journal fixture and separate local head-commitment fixture, both outside `pgdata`, `backup` and the WAL archive), `pgdata_restore1`/`pgdata_restore2` (restore clusters), `restore_art1`/`restore_art2`, scratch fixtures, logs, sockets. Disposable cluster: PostgreSQL 18.7, data checksums on, `wal_level=replica`, `archive_mode=on`, one test database and one test role.

## 3. Checkpoint cut, anchor and identities

| Item | Value |
|---|---|
| Synthetic finalized references before the cut | 21 (deterministic payloads, published no-replace, digest and byte length recorded in a test-only table) |
| Barrier | Exclusive table lock held for the whole cut; one insert attempted under it hit the lock timeout (cluster log: one cancelled statement; test row absent). Rows in flight (state other than finalized): 0 |
| Base backup | `pg_basebackup` plain format, exit 0; `pg_verifybackup`: "backup successfully verified" (exit 0), run before the journal verification event and again before RECOVERABLE |
| Recovery anchor | Named restore point `r35_cp_0001` at LSN `0/3000090` in WAL segment `000000010000000000000003` (no wall-clock timestamp used as the anchor); the segment was switched and archived before the barrier was released |
| Manifest | id `manifest-3474ce1013ebb8f7`, 21 references; all 21 source objects verified against digest and length before it was published |
| Artifact backup | id `artbak-83a4e5c8db2d79a3`, 21 objects; id is derived from the object listing and the manifest digest |
| Database backup identity | `dbbak-c4db2c0ad3588f6d` (derived from the SHA-256 of the backup's own manifest); cluster identifier (not published) bound in every event; backup start LSN recorded |
| Post-anchor references | 2 (ids 22 and 23) added after the barrier ended; later WAL switched and archived, so recovery had to stop at the named point rather than run out of WAL. Table then held 23 rows |

## 4. External journal fixture (test-only; no production format selected)

Events (epoch `E1`, fence 1, checkpoint `cp-0001`), each hash-chained to the previous event and carrying the same binding (cluster, database backup identity, anchor name and LSN, manifest id and digest, artifact backup identity):

| Seq | Event |
|---|---|
| 1 | `CHECKPOINT_PREPARING` |
| 2 | `DATABASE_BACKUP_VERIFIED` (`pg_verifybackup` exit 0) |
| 3 | `ARTIFACT_BACKUP_VERIFIED` (21 objects re-read and verified) |
| 4 | `CHECKPOINT_RECOVERABLE` (appended only after both sides were re-verified independently once more and the cluster id, database backup id, manifest and artifact backup identities reconciled) |

A separate local latest-head commitment (epoch, last sequence, last event hash; replaced atomically after each append) is kept in a different directory from the journal file. Writer behavior on a scratch journal: first append accepted; same operation and identical payload returned the existing event with no new line (journal stayed at 1 event); same operation identity with a changed payload rejected (`OP_ID_CONFLICT_CHANGED_PAYLOAD`); `CHECKPOINT_RECOVERABLE` refused before both sides exist and with only the database side (precondition errors); a lower fence rejected (`STALE_FENCE`); a different epoch rejected (`EPOCH_MISMATCH`); sequence 1..4, strictly increasing. The reversed order of the two verification events (artifact first) was accepted by the selector (scratch fixture). After the real run the RECOVERABLE re-append returned the existing event and the journal bytes were unchanged.

## 5. Incomplete and inconsistent states — selector results

Each state was built as its own fixture (fresh journal and head commitment) against the real manifest and artifact backup. The selector must return no checkpoint; a control proves it is not rejecting everything.

| Case | Injected state | Selector result |
|---|---|---|
| D0 | Control: complete valid four-event fixture | Selected `cp-0001` (OK) |
| D1a | Manifest exists, journal empty | None: `NO_CHECKPOINT_RECOVERABLE_EVENT` |
| D1b | No PREPARING (other three events) | None: `MISSING_CHECKPOINT_PREPARING` |
| D2 | Only PREPARING | None: `NO_CHECKPOINT_RECOVERABLE_EVENT` |
| D3 | Only database-side verified | None: `NO_CHECKPOINT_RECOVERABLE_EVENT` |
| D4 | Only artifact-side verified | None: `NO_CHECKPOINT_RECOVERABLE_EVENT` |
| D5 | Both sides verified, RECOVERABLE absent (also the real journal at that moment) | None: `NO_CHECKPOINT_RECOVERABLE_EVENT` (both) |
| D6a | Checkpoint id differs in one event | None: `MISSING_ARTIFACT_BACKUP_VERIFIED` |
| D6b | Fence differs | None: `BINDING_MISMATCH_FENCE` |
| D6c / D6d | Anchor name / anchor LSN differs | None: `BINDING_MISMATCH:anchor_name` / `:anchor_lsn` |
| D6e / D6f | Manifest id / manifest digest differs | None: `BINDING_MISMATCH:manifest_id` / `:manifest_digest` |
| D6g / D6h / D6i | Database backup id / artifact backup id / cluster id differs | None: `BINDING_MISMATCH:db_backup_id` / `:artbak_id` / `:cluster_id` |
| D6j | Epoch differs | None: `EPOCH_CHANGE_AT_3` |
| D7a | Journal tail truncated behind the head commitment | None: `JOURNAL_TRUNCATED_BEHIND_HEAD_COMMITMENT` |
| D7b | Journal prefix removed | None: `SEQ_GAP_AT_1` |
| D7c | Head commitment hash differs | None: `HEAD_HASH_MISMATCH` |
| D7d | Head commitment missing | None: `HEAD_COMMITMENT_MISSING` |
| D7e | Event content altered without rehash | None: `EVENT_HASH_INVALID_AT_2` |
| D8a | Manifest file missing | None: `MANIFEST_MISSING` |
| D8b | Manifest truncated | None: `MANIFEST_DIGEST_INVALID` |
| D8c | Artifact missing from the backup | None: `ARTIFACT_MISSING` |
| D8d | Artifact truncated | None: `ARTIFACT_LENGTH_INVALID` |
| D8e | Artifact same length, one byte flipped | None: `ARTIFACT_DIGEST_INVALID` |
| D8f | Artifact backup directory missing | None: `ARTIFACT_BACKUP_MISSING` |

All 26 non-control states were rejected with no recoverable checkpoint; no failure-event vocabulary was invented (absence of the positive selector plus the checks above is the rejection). D8 states were applied to copies, never the original backup.

## 6. Restore and reconciliation

| Check | Result |
|---|---|
| Selection | From the journal and head commitment (head verified, chain verified, bindings equal across all four events, manifest and artifact backup verified, `pg_verifybackup` and database backup identity re-verified): `cp-0001`, sequence 4. Not selected from a database row or artifact presence |
| Database restore | Copy of the verified base backup, `recovery.signal`, `restore_command` from the workspace WAL archive, `recovery_target_name = r35_cp_0001`, promote; Unix socket only. Log: three segments restored from the archive, "recovery stopping at restore point r35_cp_0001", "archive recovery complete", ready to accept connections |
| Restored reference set | 21 rows, set-equal to the manifest on all six fields; post-anchor references 22 and 23 absent; all rows `FINALIZED` |
| Artifact restore | Fresh workspace-local copy: 21 of 21 objects present with matching digest and length (0 bad) |
| Bindings | Restored cluster identifier equals the bound one; anchor appears in the recovery log; manifest file digest equals the bound digest |
| Journal vs restore | Journal and head-commitment bytes unchanged by the restore; no journal file appears in the restored `pgdata`; selector run again after the restore selected `cp-0001`; with a tampered head-commitment copy it returned `HEAD_HASH_MISMATCH` |
| Negative control | Second, independent restore (cluster 2, artifact copy 2): one object removed (ref 3) and one corrupted (ref 7). Detected `MISSING` and `DIGEST_OR_LENGTH_MISMATCH`; only refs 3 and 7 set to `QUARANTINED` in the disposable restored database (19 remain `FINALIZED`); the other columns unchanged; pristine artifact backup still valid; journal unchanged. No automatic invalidation or recomputation of anything |

## 7. Cleanup and isolation

Disposable clusters: main cluster stopped (exit 0) in the cleanup stage, both restore clusters had been stopped. No R35 process remained (0 before and after). The allow-listed workspace tree (5,396 files) was removed by exact walk rooted at the workspace; the workspace no longer exists, the R33 root has 0 entries, and its owner, group and mode are unchanged (Lab account, its primary group, 0700). Outside-write check by timestamp against a start marker: 0 files newer in the shared temporary directory (owned by the Lab account, depth 2), 0 in the Lab home (depth 3). These are counts, not a proof of no write elsewhere. No sudo, package, service, configuration or network action was used.

## Limitations and risks

- Process-level and logical evidence only on one host: no power-loss, device-cache, reboot, kernel-crash or fault-injection claim; one successful `fsync`, one `pg_verifybackup` and two disposable restores do not prove power-loss durability or production recoverability.
- The journal and head commitment are same-filesystem, same-workspace fixtures: no second failure domain, no host/device-loss protection, no production format, backend, location, retention, RPO/RTO or schedule selected. Candidate C is not selected.
- The harness treats a journal that is ahead of its head commitment (crash between append and commitment update) as fail-closed (`JOURNAL_AHEAD_OF_HEAD_COMMITMENT`). Repair or retry of that window is NOT SPECIFIED and remains an Owner-reserved matter (D3). This was designed, not exercised by a crash.
- The barrier was a table-lock model for a bounded single-writer test; concurrent finalization straddling the cut was not tested. The barrier bug (deviation 1) is a harness defect, not a PostgreSQL defect.
- Reconstruction of the lost stage output (deviation 2) is read-back evidence, not the original run output.
- A single anchor, 21 plus 2 references and small payloads; no scale, performance or retention conclusions.

## Changes made / paths / commit

Added one file: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R35-REPORT.md`. Execution-start HEAD `2c797cfbc2652e758e6436b99fb1ff18b5411257`; the report commit follows and its SHA is given in the Owner message.

## Acceptance criteria

| # | Criterion | Result |
|---|---|---|
| 1 | Preconditions pass before the first write | PASS |
| 2 | One workspace; all writes inside; root empty after cleanup | PASS (outside-write evidence is by timestamp counts) |
| 3 | A specific anchor proven restorable from base backup and WAL archive | PASS |
| 4 | Manifest equals the finalized set at the anchor, digests and lengths verified | PASS |
| 5 | External journal fixture outside PGDATA/PITR binds checkpoint, anchor, manifest, backups | PASS |
| 6 | Four events in order; RECOVERABLE last and only after both sides and reconciliation | PASS |
| 7 | Every incomplete, mismatched, truncated or corrupt state rejected fail-closed | PASS (26 of 26, with a passing control) |
| 8 | Restore reproduces the exact set and artifact bytes; post-anchor references absent | PASS |
| 9 | Negative control quarantines only the affected references | PASS |
| 10 | No existing service, database, data, code, configuration or Production touched | PASS (by design and observed counts) |
| 11 | Exactly one Channel B report added | PASS (this file) |
| 12 | Actual results reported; no power-loss or production guarantee | PASS, with deviations 1–3 |

## Recommended next step

Independent ChatGPT review. Owner decisions on the journal schema (D2), the failed-checkpoint retry and journal-ahead-of-head repair policy (D3) and the ATTEMPT relationship (D1) remain open; any physical placement, second failure domain or power-loss testing needs its own Owner authorization.
