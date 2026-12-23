# V3-RESEARCH-ARCH-001-R27 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R27
**Execution status:** COMPLETE
**Date:** 2026-12-23
**Source commit before editing:** `5189202` on `task/V3-RESEARCH-ARCH-001-R27-candidate-c-minimal-hardening` (full SHA in the Owner message; a report cannot contain its own commit SHA).

## Interpretation notes

- The R26 prototype was **not** read or reused from its scratch directory (forbidden). It was re-authored from the R26 report semantics in a fresh harness. The only intentional change is the candidate filename: `<parent id, 64 hex>.<SHA-256(operation ID), full 64 hex>.cand`. Parent binding, no-overwrite publication, head-linked commit predicate, single-host `flock`, head replace idiom and rebuildable index are as in R26. No mismatch with the R26 semantics was found.
- The R26 crash-boundary matrix, index-corruption variants and valid-JSON alteration tests were not repeated (not requested).
- No deviation. One harness run per group; no aborted run.

## Environment and containment (sanitized)

- Identified read-only before any write: Ubuntu 26.04 LTS, kernel 7.0, Python 3.14, ext4 `rw,relatime` on the system volume. This is the same profile as R24/R26.
- One new scratch directory `<R27_SCRATCH>`, created once with `mktemp -d`; the path was held in a shell variable. Final content: the harness, two result files and two work trees (6,197 files). No staging leftovers and no running test process. Only one entry for this task exists in the home directory. Candidate, head, index and staging paths shared one device under the scratch root (checked by `st_dev`).
- Not used: privilege escalation, package installation, network, databases or any existing service. R21/R24/R26 scratch directories and evidence were not touched.

## Changes made

Only this report was added. No harness source, result files or private paths are published.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R27-REPORT.md
```

## Group A — full-digest filename identity (all PASS)

- A1: the candidate name has the form `<parent64>.<opdigest64>.cand`; the second field is exactly 64 hex characters and equals SHA-256 of the operation ID.
- A2 (deterministic fixture): two operations whose full digest strings were set to share the same first 16 hex characters and differ afterwards produced **different** filenames. Both published as CREATED and neither was adopted as the other (each file holds its own operation).
- A3: the fixture operation P1 committed (adopting its orphan) while P2 stayed an uncommitted orphan.
- A4 (demonstration only): with the filename truncated back to 16 hex on the same fixture, the second operation collided with the first and was reported as a payload conflict. This shows the removed surface; it is not part of the R27 prototype.
- A5: same operation, different payload, same parent → conflict. A6: a committed operation with a different payload → conflict, with a same payload → idempotent, with no new candidate file. A7: same operation and same payload published twice → CREATED then EXISTS_SAME with the same id.
- Claim limited as instructed: the implementation no longer truncates the digest in filename construction, so the demonstrated 64-bit prefix surface is gone from the name. A finite test does not prove that collisions are impossible.

## Group B — Candidate C regression (all PASS)

- B1: 20 rounds × 6 contenders against one parent each: 20/20 rounds with exactly one winner; 20 winners; 100 stale-rejected; 100 stale orphans; 0 orphans with changed bytes; the chain verified after every round.
- B2: a published orphan did not block a different operation; its digest, size and modification time were unchanged; it stayed uncommitted.
- B3: stale parent rejected, head unchanged. B4: a pre-epoch token and an old-epoch token on the current head were both rejected as stale epoch.
- B5: the online index equals the rebuild from the verified chain byte-for-byte (20 entries); after deletion and after a valid-JSON corruption it was rebuilt and the head and chain did not change.
- B6: an operation listed only in a forged index entry was still committed as new from the chain, so the index is not consulted for decisions.

Group counts: A 7 cases (7 PASS), B 6 cases (6 PASS), C 1 case (PASS); 14 total, 0 FAIL.

## Group C — storage and verification scaling (descriptive, one run)

Workload: per commit, 5 stale losing candidates were published against the current parent and then one winner was published and advanced (ratio 5:1, as in R26). Payloads were small (about 380 bytes per candidate file). No orphan was deleted or modified. Wall time 157 s.

| Commits | Committed files | Stale orphans | Total candidates | Apparent bytes (mean/candidate) | Allocated bytes on disk (mean/candidate) | Index bytes |
|---|---|---|---|---|---|---|
| 200 | 200 | 1,000 | 1,200 | 455,064 (379.2) | 4,915,200 (4,096) | 61,748 |
| 500 | 500 | 2,500 | 3,000 | 1,141,764 (380.6) | 12,288,000 (4,096) | 154,448 |
| 1,000 | 1,000 | 5,000 | 6,000 | 2,286,282 (381.0) | 24,576,000 (4,096) | 308,950 |

Allocated size is dominated by the filesystem block size; every candidate occupied one 4 KiB block. These numbers depend on the synthetic payload size and are not a capacity estimate.

Verification time (warm page cache, 5 repetitions per checkpoint; cold cache not measured):

| Commits | Full verify incl. orphan inventory, median (min) | Chain-only verify, median (min) |
|---|---|---|
| 200 | 43.0 ms (42.1) | 7.8 ms (7.7) |
| 500 | 103.6 ms (102.3) | 18.5 ms (18.4) |
| 1,000 | 216.5 ms (213.5) | 38.5 ms (38.1) |

Commit latency: the wall time of publishing the winning candidate plus the advance call, one sample per commit (losing-candidate publication excluded). The advance includes a full verification with orphan inventory under the lock. Nearest-rank p95.

| Window | Samples | Median | p95 |
|---|---|---|---|
| Commits 1–200 | 200 | 34.92 ms | 54.13 ms |
| Commits 201–500 | 300 | 94.28 ms | 121.74 ms |
| Commits 501–1,000 | 500 | 180.84 ms | 238.41 ms |
| Cumulative to 200 / 500 / 1,000 | 200 / 500 / 1,000 | 34.92 / 69.83 / 126.72 ms | 54.13 / 120.10 / 232.53 ms |

Observation only: in this harness, verification time and commit latency grew roughly in proportion to the number of retained files. The commit path re-verifies the whole chain and scans every retained orphan on each commit. These measurements are not compared with R24/R26 (different harness and workload). No threshold, capacity or retention policy is derived or selected.

## Tests and verification record

Commands (private path replaced): `python3 -I c27.py <R27_SCRATCH> reg` and `python3 -I c27.py <R27_SCRATCH> scale`, each run once. Results above are from those runs. Privacy scan and staged-diff review: see the Owner message.

## Limitations

Single host, single `flock`; process-level tests only; no power-loss, page-cache-loss, data-volume, independent-anchor or whole-device claims; warm-cache timings from one run; synthetic small payloads; scale only to 1,000 commits and 6,000 candidates.

## Decisions

No retention, orphan-collection, retry-fairness, head-anchor, capacity or architecture decision was made, and Candidate C is not selected. All such matters remain Owner-reserved.

## Recommended next step

Independent ChatGPT review. If an orphan-inventory scan on every commit is considered a concern, that is a design question for the Owner and reviewers; this report only records that the orphan inventory made full verification about 5.6 times slower than chain-only verification at 1,000 commits (216.5 ms against 38.5 ms), and no performance layer was added.
