# V3-RESEARCH-ARCH-001-R23 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R23
**Execution status:** COMPLETE
**Date:** 2026-12-23

## Interpretation notes

- Task text read from Channel A on `task/V3-RESEARCH-ARCH-001-R23-journal-implementation-evidence`. **Source commit before editing:** `502c96820ee1ed7170032c704b8718e7e79573eb`. R22-R1 protocol and review were read from `review/V3-RESEARCH-ARCH-001-R22-R1-independent-review` (tip `f08c52b41c0e3abdcbe7093971567a32c91eb1f8`).
- The retained directory was identified from the exact location used in the R21 execution session; no other Lab location was listed, searched or read. Its path is not published (`<R21_RETAINED>`).
- Statements below about the PoC come from the retained source and JSON, with line numbers in `checkpoint_poc.py` (CP) and `posix_tests.py` (PT). Statements marked **INFERENCE** are not demonstrated by any retained test. Phase 2 and Phase 3 are analysis only and select nothing.

## Changes made

Only this report was added. No script, JSON, path or raw output is published. `CURRENT_STATE.md` and `NEXT_ACTIONS.md` were not touched, as instructed.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R23-REPORT.md
```

## Commit SHA

The work is this report alone, so there is no earlier work commit. A report cannot contain the SHA of its own commit; the SHA is given in the Owner message. Source commit before editing: `502c968` (above).

## Phase 1 — retained evidence located and verified

- Directory located: **YES**. It contains exactly **4 files**: 2 scripts and 2 JSON result files (about 31.5 KB of files; the directory entry itself is 44 KB with its block overhead). No other entries.
- SHA-256 recomputed:

| File | Computed SHA-256 | Published prefix | Match |
|---|---|---|---|
| `posix_tests.py` (209 lines) | `234a20d3def10a72339ca8672a920f3335544c35b975aadfffe01b2792876f98` | `234a20d3def10a72` | YES |
| `checkpoint_poc.py` (212 lines) | `eb6f1a37ae0930ed25ec42c29a7ab021c5777ca27e090fc3061b40b6bcfc5e24` | `eb6f1a37ae0930ed` | YES |

## What the R21 register actually implemented

Register = one JSON-lines file in the scratch directory next to manifests and backups (CP 8).

| Property | Observed (CP unless noted) |
|---|---|
| Framing / serialization | One JSON object per line, `json.dumps(sort_keys=True)` + newline (35). No length prefix, no per-record digest, no version field. |
| Event fields | PREPARING: `checkpoint_id, state, anchor, manifest_digest, base_backup` (87). RECOVERABLE: `checkpoint_id, state, manifest_digest` (112). **No** sequence number, operation id, writer/fence/barrier epoch, journal id, timestamp, previous-event link. |
| Event vocabulary | Only PREPARING and RECOVERABLE. **No** DATABASE_BACKUP_VERIFIED / ARTIFACT_BACKUP_VERIFIED events; the two sides are plain marker files `db_side.done` / `artifact_side.done` in the backup directory (98, 106), not journal events. No ABORTED/QUARANTINED checkpoint events. |
| Append | `open(O_CREAT|O_APPEND|O_WRONLY, 0o640)`, a single `os.write`, `fsync(file)`, `close`, then `fsync(directory)` (35). Opened and closed on every append. |
| Head pointer / anchor | **None exists.** Head is implicitly "last line of the file". |
| Chain digest | **None.** |
| Recovery epoch | **None.** |
| Selector | `selectable()` (42-48): the last record for the checkpoint must be `RECOVERABLE`; the manifest file must exist and its digest must equal `st[0]["manifest_digest"]` (the *first* record); both side-marker files must merely exist. |
| Selector gaps (observed in code) | (a) The `manifest_digest` inside the RECOVERABLE record is never compared with the PREPARING one. (b) Marker file *contents* are not verified at selection; the cross-check happens only in the writer (109-110). (c) The anchor is not re-checked. (d) No freshness check of the journal. |
| Torn / incomplete trailing record | **Not handled and not tested.** `reg_read()` (36-37) calls `json.loads` on every line; a torn last line would raise an exception. **INFERENCE:** this fails closed by accident (crash), not by design. |
| Operation identity / idempotency | **None.** Re-running `checkpoint()` with the same id would append another PREPARING; only the immutable manifest publish (no-overwrite, and `O_EXCL` staging) would reject it. |
| Fencing / writer serialization | **None.** No lock, no compare-and-append, no writer token. Single process only; concurrent appenders untested. |
| Barrier | A PostgreSQL transaction takes `LOCK TABLE ... SHARE ROW EXCLUSIVE`, reads the finalized set, calls `pg_create_restore_point`, sleeps 1.0 s and commits (58-63). A concurrent insert was observed waiting (`finalizer_blocked_during_barrier = "1"`). **The barrier is released at that commit, before the manifest is published (84) and before PREPARING (87)** — unlike R22-R1 §4 steps 5-7, which hold it until PREPARING is durable. The barrier epoch is not recorded. **INFERENCE:** the lock's wait-for-in-flight-writers behaviour is PostgreSQL lock semantics, not separately tested. |
| Journal outside the PITR boundary | Trivially true in the PoC (a file, not a database row). The restore drill used the live register; the register was never restored from a backup, and no journal backup exists. |
| Publish primitive for manifest and artifacts | Staging with `O_CREAT|O_EXCL`, write, `fsync`, `renameat2(RENAME_NOREPLACE)`, `fsync(dir)` (21-25). The register itself does **not** use this primitive. |

### Interruption points exercised

| Case | Kill point (CP) | Register after | Selectable |
|---|---|---|---|
| c1 | `F1` before manifest rename, after staged fsync (24, 84) | none; staging leftover | no |
| c2 | `F2` right after PREPARING append returns (88) | PREPARING | no |
| c3 / c4 | `F3` after the first side (107), both orders | PREPARING | no |
| c5 | `F4` after cross-check, before RECOVERABLE (111) | PREPARING | no |
| c6 | none | PREPARING, RECOVERABLE | yes |

**Not exercised:** a kill inside `reg_append` (between write, fsync and dir fsync), a torn append, a kill after RECOVERABLE before its fsync completes, concurrent writers, a stale writer, a rolled-back or truncated register, power loss. All kills are process `SIGKILL` (kernel page cache survives); fsync ordering is checked by `strace` (PT 142-155) not by loss of cached data.

### Usable primitive evidence for later (PT, Phase 1 JSON, all PASS)

- No-overwrite publish of a *new* name is atomic and race-safe (T2, T3: 300 rounds × 8 publishers, exactly one winner each time; T4: no partial reads).
- A plain `rename(2)` control overwrote its destination (T2c). **Atomic *replace* of an existing name was therefore never evidenced as a durable, crash-safe operation** — only its unsafe default behaviour was observed. This matters for any mutable head file.

## Phase 2 — protocol comparison (analysis only, nothing selected)

### Pattern definitions
- **A:** one append-only journal file with framed records and an independently stored committed-head/high-water record.
- **B:** immutable per-event records published without overwrite, plus a separately advanced committed-head pointer/anchor.

| Aspect | A: single file + head record | B: immutable events + head pointer |
|---|---|---|
| Commit point of an event | Event fully framed, durable in the file, **and** the head record advanced to cover it (otherwise only "appended"). | Event object durably published under its sequence name **and** the head pointer advanced to cover it. |
| Orphan / uncommitted event | Bytes beyond the head's covered offset/sequence. Torn tail = incomplete frame. | Event object whose sequence is above the head. Staging leftovers are never events. |
| Torn-write risk | Must be handled by framing and length/digest; not evidenced in R21. | Avoided per event by the evidenced publish primitive (T2-T6). |
| Same-op, same-payload retry | Scan/index by operation id; return existing event. Needs a serialization point. | Same, plus the sequence-name no-overwrite publish gives compare-and-append for free (loser gets `EEXIST`, T3). |
| Same-op, different payload | Fail closed on payload digest mismatch. | Same. |
| Writer fencing | Needs a lock or token outside the file; not evidenced. | Sequence-name `EEXIST` rejects a duplicate slot but **not** a stale writer that is simply further behind or ahead after a rollback; a fencing/epoch token is still needed. |
| Internal chain integrity | Previous-digest in each frame. | Previous-digest in each event object. |
| Latest-head / rollback detection | Needs the head anchor to be held outside the file copy being checked. | Same. A chain alone cannot detect truncation to a valid prefix (R22-R1 §8). |
| Mutable state | The head record (replace-in-place). | The head pointer (replace-in-place). Many small files. |
| Fit with evidenced primitives | Append + fsync was run once per record, but record-level durability was not stress- or crash-tested at sub-record points. | Directly reuses the Phase 1 publish primitive. |

### Crash-point / commit-state matrix (both patterns; "H" = head anchor)

| Crash point | State left | Correct reading | Result required |
|---|---|---|---|
| Before event durable | No event (A: maybe torn tail; B: staging file) | Not committed | Ignore/cleanup after H verified |
| Event durable, H not advanced | Event beyond H | **Orphan / pending** | Must not be selected as committed; must be retriable idempotently |
| H advanced, event not durable | H ahead of event | **Corrupt/inconsistent** | Only possible if H is written first. Forbidden by order: **event first, then H** |
| Event durable, H advanced | Both | Committed | Selectable |
| Crash during H replace | Old H, new H, or **neither** if not an atomic durable replace | Unproven | Atomic durable replace of H is **not evidenced** (see above) |

### The event/head atomicity gap — assessment

- Writing the event and advancing H are two separate durable operations on one device. A crash between them cannot be made atomic by ordering alone; it can only be made **unambiguous**: event-then-H means "event beyond H" is always read as *not committed*, never as committed. This satisfies "never accepted as committed by one component but absent from the other" **only if the commit predicate is defined as H covers the event** and every reader uses H, not the event file, as authority.
- Consequence: the event file alone is **never** the authority, and the "journal said RECOVERABLE" fact exists only after H is durable. A writer that returns success before H is durable would violate the rule.
- If H is co-located with the journal, a crash cannot split them in a way that is undetectable, but a whole-device rollback restores both to the same earlier state. The gap is then not atomicity but *freshness*, which needs an anchor outside that device (below).
- The rule **cannot** be met without an additional unresolved authority if the design wants H to be both independent of the device and updated synchronously with each event: that needs a second durable store and a defined recovery between two stores. This is an **OWNER-RESERVED** placement question, not decided here.

### What the minimum independent anchor must protect against

- Must detect: truncation or rollback of the journal to an earlier but valid prefix; loss of the tail after the last committed event; substitution of a whole older journal copy.
- Cannot protect against, if on the same device: loss of that device, a device-level snapshot rollback restoring journal and anchor together, or a compromised host that rewrites both.
- Required for the "no stale writer after rollback" rule: a journal recovery epoch and fencing token stored with, or checked against, that anchor (R22-R1 §7). Neither exists in the PoC.

## Phase 3 — recommendation and gaps (recommendation only)

**Recommendation (not a decision):** pattern **B**, because it reuses the only primitive that R21 actually evidenced (no-overwrite publish, race-safe with exactly one winner, atomic visibility) and gives sequence-slot compare-and-append without a lock. It needs few resources: small files on the existing host, no new service. Its open item is the head pointer: it must be a defined, durable, crash-safe update. **A cannot be ruled out**; its framing/torn-tail handling is simply unevidenced.

### Protection by failure domain, for the recommended candidate

| Failure domain | Protected? | Basis |
|---|---|---|
| PostgreSQL PITR rollback while the journal remains available | **Yes, by construction** if the journal and H are outside the database. | The PoC register already lives outside PostgreSQL; the R21 restore drill showed the database restore does not contain later register records. Journal freshness was not tested. |
| Accidental corruption or truncation of the journal file | **Partly.** Detectable only with a per-event digest plus an independent H; a co-located H detects isolated damage to one file. | Chain/digest/H do not exist in the PoC. **NOT PROVEN.** |
| Rollback or loss of the whole physical device | **No**, when journal and H are on that device. | Requires a copy and an anchor outside the device. Provisioning is OWNER-RESERVED. |

### Already evidenced by R21
Immutable no-overwrite publish, concurrent single-winner, reader atomicity, write-fsync-publish-dirfsync order (strace), SIGKILL survival at four boundaries, manifest-before-PREPARING and RECOVERABLE-last non-selectability under five injected process kills, PITR restore to a named restore point matching the manifest set, quarantine reconciliation in a disposable database.

### Needs new isolated tests before any adapter
1. Append and head update crash-safety, including a kill between event durable and H durable, and a torn or truncated event (the kill points above that R21 did not exercise).
2. A durable, atomic replace of H, or an alternative H design that never overwrites.
3. Duplicate-operation and stale-writer behaviour: same-op-same-payload, same-op-different-payload, concurrent appenders, rollback then resume with an epoch.
4. Journal truncation and valid-prefix rollback against an independent H, and the fail-closed read-only state.
5. Barrier held until PREPARING is durable (R22-R1 §4) — the PoC releases it earlier — and a drain test with a finalization in flight.
6. Selector comparing the RECOVERABLE and PREPARING bindings, verifying both side-verification events and the anchor, with journal freshness.
7. Target-device behaviour and power-loss durability (still NOT VERIFIED).

### Owner-reserved choices still needed (not made here)
Physical journal placement and format; location and failure domain of the head anchor and of the journal's own backup; whether device-loss protection is claimed; cryptographic mechanism; retention; RPO/RTO. Also still OPEN: DL-029 NOT VERIFIED.

## Tests and their actual results

| Item | Result |
|---|---|
| Script execution (`posix_tests.py`, `checkpoint_poc.py`) | **NOT RUN** |
| Any test, database operation, service interaction | **NOT RUN** |
| Write to Lab (any file, directory, process) | **NONE** |
| Privacy scan of this report | see Evidence |

## Evidence

Read-only Lab commands used (path replaced):

```
cd <R21_RETAINED> && ls -la && sha256sum posix_tests.py checkpoint_poc.py && wc -l *.py *.json
cd <R21_RETAINED> && cat -n checkpoint_poc.py
cd <R21_RETAINED> && cat phase2_results.json && grep -nE "def |renameat2|O_APPEND|fsync|SIGKILL|crash" posix_tests.py
cd <R21_RETAINED> && cat -n posix_tests.py (lines 1-60 and 156-209) ; grep of result names in phase1_results.json
```

Confirmed: the retained directory was not modified (read-only commands only; no scripts run) and no other Lab location was searched. `posix_tests.py` lines 61-155 were reviewed only through the pattern search above and the published R21 matrix, not read line by line; they cover T2-T5 and do not touch any register logic.

## Discovered defects

1. **Barrier released early in the PoC** relative to R22-R1 §4 (before manifest publication and PREPARING).
2. **Selector checks only the PREPARING manifest digest**, not the RECOVERABLE record's, not the marker contents, and not the anchor (CP 47-48).
3. **PoC lacks every R22-R1 §§5-8 journal property** (sequence, operation id, epoch, chain, head anchor). The R21 evidence supports the *ordering* of the checkpoint lifecycle, not the journal integrity model; the public R21 summary must not be read as evidence for the latter.
4. A torn trailing register line would crash the reader rather than be classified as incomplete (INFERENCE, untested).
5. The pre-existing pre-commit link-check failure on `CURRENT_STATE.md` / `NEXT_ACTIONS.md` is unchanged and did not affect this task.

## Outstanding risks

Power-loss and target-device durability remain NOT VERIFIED. Atomic durable replace of a head record is NOT PROVEN. Any claim of rollback/truncation detection is NOT PROVEN until a head anchor exists. Whole-device protection depends on an OWNER-RESERVED placement decision.

## Recommended next step

Independent ChatGPT review of this report. Then, if the Owner authorizes isolated tests, a single task covering test items 1-4 above (append/head crash points, head replace, duplicate and stale writers, valid-prefix rollback) on a new scratch directory, before any journal format or adapter is chosen.
