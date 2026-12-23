# V3-RESEARCH-ARCH-001-R24 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R24
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-23
**Source commit before editing:** `64e770a45b55003556e0acdd3a0edcc12795625d` (task branch `task/V3-RESEARCH-ARCH-001-R24-journal-head-crash-tests`)

## Interpretation notes

- All experiments are test-only, with synthetic data. Nothing selects A or B, a journal format, head placement, a failure domain or a lock mechanism.
- The head, the events and the staging area share one filesystem and device (E1). Results cover isolated file damage and process interruption on this host only.
- "Process kill" means `SIGKILL` of a child process. The kernel page cache survives, so these results say nothing about power loss or device-cache loss.

## Deviation

A one-line pointer file (the scratch path) was written to the home directory right after the scratch directory was created, which is outside the single permitted scratch directory. It was removed in the next command and its absence was confirmed. No other write left the scratch directory. No existing file was read, changed or deleted.

## Changes made

Only this report was added. No harness source, JSON results or private paths are published.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R24-REPORT.md
```

## Commit SHA

A report cannot contain its own commit SHA; the SHA is given in the Owner message.

## Environment and isolation (sanitized)

- Scratch directory: `<R24_SCRATCH>`, created with `mktemp -d` in the home directory on the OS volume. It is not the data volume and not the temporary-files mount. Final content: the harness, `results.json` and one `work` tree (656 files, 2.9 MB). It is retained.
- OS: Ubuntu 26.04 LTS, kernel 7.0, Python 3.14 (standard library only). Filesystem: ext4, `rw,relatime`.
- E1: staging, event and head paths of both candidates were on the same device (checked by `st_dev`).
- `renameat2(RENAME_NOREPLACE)` available (used by B event publish).
- No privilege escalation, package installation, network access, database server or connection, or service interaction. No R21 script was reused or run. The Lab user ran `python3 -I journal_tests.py <R24_SCRATCH>` once.
- A final check found no leftover test process, one scratch directory, and nothing else of this task under the home directory.

## Experimental formats (test-only)

**Common.** An event is canonical JSON `{seq, op, type, epoch, pd (payload digest), prev (previous event id), payload}`; event id = SHA-256 of those bytes. Head = canonical JSON `{v, seq, event_id, epoch, end}` plus a self checksum `hc`, in its own file. Genesis head = seq 0, id of 64 zeros, epoch 1.
**Commit predicate (both):** an event is committed only if the verified head references its exact sequence, id and digest. Events above the head are orphans; a head that references a missing or mismatched event is FAIL_CLOSED.
**Head update idiom (both):** write temp file → `fsync(file)` → `rename(2)` over the head → `fsync(directory)`. The writer reads the head first and the events after it.
**Serialization:** `flock(LOCK_EX)` on a lock file, held for the whole read-verify-write-publish cycle. Experimental mechanism only, single host; the kernel released it when a locked child was killed.
**Fencing token:** `(epoch, seq, event_id)` read from the head. A new epoch is itself an ordinary committed event.

- **A:** one file, `journal.log`, frames = `EVT1` + 4-byte length + 32-byte digest of the body + body; one `O_APPEND` write, then `fsync(file)`.
- **B:** `events/<20-digit seq>.evt`, written to a `.evt.stg` staging file (`O_CREAT|O_EXCL`), `fsync`, `renameat2(NOREPLACE)`, `fsync(dir)`.

Reader/loader rules: gap, duplicate sequence, wrong previous id, epoch regression, bad head, head beyond events, head/event id mismatch, corrupt frame or event → FAIL_CLOSED. A torn A tail is reported as incomplete and uncommitted; writers refuse to append until an explicit recovery step truncates it. B staging files are never events.

## Results — 57 cases, 57 PASS, 0 FAIL

### Crash-point matrix (child `SIGKILL`; each case then retried the same operation)

| Boundary | A after kill | B after kill | Retry outcome |
|---|---|---|---|
| P1 before any event bytes | head prior (seq 2), no orphan | same | COMMITTED, 1 event |
| P2 partial event | head prior; **torn tail detected**, not committed | head prior; **staging leftover**, not an event | Writer refused (needs recovery); after explicit recovery COMMITTED, 1 event |
| P3 event durable, before head update | head prior; **1 orphan** | same | ADOPTED_ORPHAN, 1 event |
| P4 temp head fsynced, before replace | head prior; 1 orphan; temp head ignored | same | ADOPTED_ORPHAN, 1 event |
| P5 after head replace, before dir fsync | head new (seq 3), committed | same | IDEMPOTENT, 1 event |
| P6 after dir fsync | head new, committed | same | IDEMPOTENT, 1 event |

In all 12 cases the head was either the prior or the new valid head, the event was committed only when the head bound it, and the final journal had exactly one event for the operation.

### Head injections and rejections (A / B both PASS unless noted)

Half-written head → `head_invalid`; head missing → `head_missing`; head with wrong event digest → `head_event_mismatch`; head beyond events → `head_references_missing_event`; sequence gap → `sequence_gap_or_order`; wrong previous id → `prev_mismatch`; duplicate sequence → A `duplicate_sequence`, B `name_seq_mismatch` (B cannot hold two files for one slot); B staging leftover not an event; A torn tail followed by a later frame → `corrupt_frame` (not silently accepted).

### Head reader visibility

300 commits per candidate with three concurrent readers: A 8,625 and B 6,307 full loads, **0 fail-closed reads and 0 head regressions**. Negative control (in-place `O_TRUNC` rewrite of the head): 77,050 invalid head observations in 28,781 reads. Commit time on this host, with the lock and the fsyncs: A 7.25 ms, B 15.32 ms.

### Idempotency, concurrency, fencing, epoch (A / B)

| Case | A | B |
|---|---|---|
| 8 writers × 10 distinct operations | seq 80, all COMMITTED | seq 80, all COMMITTED |
| Same operation + same payload, 8 concurrent | 1 COMMITTED, 7 IDEMPOTENT, 1 event | same |
| Same operation + different payload, 8 concurrent | 1 COMMITTED, 7 Conflict, 1 event | same |
| Same slot, 8 writers, **no lock** | all 8 appended; journal then FAIL_CLOSED `duplicate_sequence` | 1 OK, 7 `EEXIST`; journal valid |
| Stale writer after a newer commit | rejected `stale_head`; head unchanged | same |
| Pre-recovery tokens after an epoch event | both token kinds rejected `stale_epoch`; new token commits | same |

### Rollback and corruption (head kept, same device)

| Case | A | B |
|---|---|---|
| Events rolled back to a valid prefix, head kept | `head_references_missing_event` | same |
| Newest event truncated mid-record | `head_references_missing_event` | `corrupt_event` |
| Byte flipped in event 3, and in the head-referenced event 6 | `corrupt_frame` (both) | `corrupt_event` (both) |
| **Events and head restored together to an older snapshot** | **NOT DETECTED** (valid seq 4) | **NOT DETECTED** (valid seq 4) |
| Same, compared with a retained sibling head copy | detected (copy seq 6 > live 4) | detected |

The last row only works because the copy was not rolled back; it is on the same device and is not an independent failure domain. Whole-device rollback protection is **NOT PROVIDED** by this profile.

## Comparison (measured only)

| Aspect | A | B |
|---|---|---|
| Torn tail | Needs framing and an explicit recovery step; detected | No torn event (publish is atomic); staging leftovers need cleanup |
| No-overwrite slot claim | None; duplicate frames only caught later by the reader | Provided by `EEXIST` |
| Head update, kill at P4/P5/P6 | prior or new valid head | prior or new valid head |
| Needs a lock for correct fencing | Yes (slot race corrupts the journal) | Yes for fencing and idempotency; slot race alone is safe |
| Files in the journal directory after 300 events | 3 | 302 |
| Commit time here | 7.25 ms | 15.32 ms |
| Rollback detection of the prefix with head kept | yes | yes |

No recommendation is made: the evidence shows both can meet the test commit predicate. B gives a safer slot claim and no torn event; A is simpler in file count and faster here. The choice depends on Owner-reserved matters.

## Tests and their actual results

Single run: 57 cases, 57 PASS, 0 FAIL. Invocation: `python3 -I journal_tests.py <R24_SCRATCH>`. The results are shown in the tables above.

## Evidence

Environment checks (read-only, plus scratch creation): `mktemp -d` in the home directory, `uname -r`, `/etc/os-release`, `findmnt -T <R24_SCRATCH>`, `stat -f`, `df`, `python3 --version`, and an `st_dev` comparison of three probe directories (removed). All paths are sanitized. Privacy scan result: see the Owner message.

## Discovered defects and limits

1. **Orphan blocking (design finding).** An orphan from a crashed writer is only adoptable by a retry with the same operation and payload. A different operation is rejected (`orphan_pending_other_op`) and no explicit orphan resolution was designed or tested, so an abandoned orphan would block both candidates.
2. **Weak corruption probe for B.** The byte flip in B events mostly produced invalid JSON (`corrupt_event`). Corruption that keeps valid JSON and is caught only by the chain or head digest was **not** separately tested.
3. **Recovery steps are destructive** (A truncates a torn tail; B unlinks stale staging). They ran only after the head was verified and only on test data; their authorization is an Owner decision.
4. **Untested:** power loss and page-cache loss; the data-volume device; sub-process crash inside one `write`; many-event scale and long-term staleness; multi-host fencing; the lock under a hung but alive writer; an independent head anchor; key or signature mechanisms.
5. The lock release on kill was observed through the retries and not tested separately.

## Outstanding risks

Power-loss durability NOT VERIFIED. Whole-device rollback NOT PROVIDED. The commit time figures are one run on one host. No claim of production readiness.

## Recommended next step

Independent ChatGPT review. Then an Owner decision on the reserved items (journal format A or B, head-anchor placement and failure domain, orphan-resolution policy). Any power-loss claim needs a separate hardware-level test authorization.
