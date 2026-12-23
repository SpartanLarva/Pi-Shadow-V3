# V3-RESEARCH-ARCH-001-R26 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R26
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-23
**Source commit before editing:** `18d9d28` on `task/V3-RESEARCH-ARCH-001-R26-candidate-c-prototype-tests` (full SHA in the Owner message; the report cannot contain its own commit SHA).

## Interpretation notes and deviations

1. **Sequence semantics (model clarification, not a weakening).** A candidate carries `seq = parent seq + 1`. This is derived from its parent; a candidate does not reserve a global slot, and several candidates with the same `seq` can exist at once under different operations. If this reading is not what R25 intended, say so.
2. **One failed case as executed (I4).** I expected the committing process of 8 concurrent same-operation submissions to report `COMMITTED`. The run reported `ADOPTED_ORPHAN` for the committer (1) and `IDEMPOTENT` for the other 7. The semantic result was correct (one commit, no duplicate), but my literal criterion was wrong, because the committing process may not be the one that created the candidate file. I report it as **FAIL as executed**, not as a pass, and ran a supplementary check **after seeing the result** with a corrected criterion (see I4b). The corrected criterion is a post-hoc decision.
3. **One aborted run.** The first run stopped on a harness error (a keyword name clashing in my result recorder) after 6 cases. Its output was moved inside the same scratch directory (`work_aborted_run1`) and the full suite was rerun from the start. Only the rerun is reported.
4. No other deviation. Nothing was written outside the one scratch directory (the only action there is the directory creation itself); no pointer or helper file exists elsewhere (only one entry named for this task exists in the home directory).

## Changes made

Only this report was added. No harness source, machine-readable result or private path is published.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R26-REPORT.md
```

## Environment and containment (sanitized)

- Identified read-only before any write: Ubuntu 26.04 LTS, kernel 7.0, Python 3.14, ext4 `rw,relatime` on the system volume (same profile as R24), 6 CPUs. The R21 and R24 scratch directories were not touched.
- Scratch: `<R26_SCRATCH>`, created once with `mktemp -d`, path held in a shell variable. Final content: the prototype/test script, a supplementary I4b script, `results.json`, and three work trees (`work`, `work_aborted_run1`, `work_i4b`; 1,770 files). Retained.
- E1: candidate, staging, head and index paths were on one device and under the scratch root.
- Not used: privilege escalation, package installation, network, database or any existing service, any R21/R24 file. No test process remains.

## Prototype (test-only) — Candidate C as built

- **Candidate** (immutable JSON): `{v, type, op, pd (payload digest), parent (parent event id), parent_file, seq, epoch, payload}`. Event id = SHA-256 of the canonical bytes. File name = `<parent id>.<first 16 hex of SHA-256(op)>.cand`, so a candidate is scoped to one (parent, operation) pair.
- **Publication:** staging file (`O_CREAT|O_EXCL`, unique per process) → `fsync` → `renameat2(NOREPLACE)` → `fsync(dir)`. `.stg` files are never candidates. An existing final file with identical bytes = idempotent (`EXISTS_SAME`); a different payload under the same name = Conflict.
- **Commit predicate:** committed only if the verified head references it and the chain validates from the head back to genesis: each step checks file presence, SHA-256 against the expected id, parent id, expected `seq`, name consistency, payload digest, no duplicate operation and non-decreasing epoch. File presence or directory listing never suffices.
- **Head advance:** `flock` (single host, experimental) over verify → fencing checks → head replace. The head is the R24 idiom: write temp → `fsync` → `rename(2)` → `fsync(dir)`. Check order inside the lock: epoch, already-committed operation (idempotent or conflict), parent, then candidate sanity. Stale parent or epoch → rejected; the candidate stays an uncommitted orphan.
- **Orphans:** never deleted, truncated, overwritten or reassigned. A candidate under an older parent does not hold the operation's slot under a newer parent; the retry makes a new candidate bound to the new parent. Unparseable or inconsistent orphans are reported as anomalies and do not affect the committed chain.
- **Index:** `index.json`, a cache bound to the head id, updated incrementally after each commit and rebuilt from the verified chain on loss, corruption or head mismatch. It is never consulted for commit decisions.

## Results — 41 cases as executed: 40 PASS, 1 FAIL (I4, see note 2); plus supplementary I4b

### Concurrent race (G)
100 independent rounds, 6 contenders each, all against one parent per round: **rounds with exactly one winner 100/100**; winners 100; stale-rejected 500; candidates published 600; committed 100; uncommitted orphans 500; orphans with changed bytes 0; chain verified after every round and at the end. 198 contenders were retries of earlier losers; 28 of those won. 302 losing operations were still uncommitted at the end (no retry fairness is provided).
Same-parent same-operation publication, 8 concurrent: same payload → 1 CREATED, 7 EXISTS_SAME; different payload → 1 CREATED, 7 Conflict; no staging leftovers.

### Orphan, idempotency and conflicts
- H1: a killed writer left an orphan under the current parent; a **different** operation then committed; the orphan's digest, size and modification time were unchanged, it stayed uncommitted and became a stale-parent orphan. PASS.
- H2: retry of the killed operation after the parent advanced created a new candidate; X committed once; 2 candidate files for X; the old orphan unchanged. PASS.
- H3: same operation and payload against the still-current parent adopted the orphan (same id, 1 file). PASS.
- I1: same operation, different payload, same parent → conflict. I2: committed operation with different payload → conflict, no new candidate file. I3: committed operation with same payload → idempotent, no new file. PASS.
- **I4: FAIL as executed** (8 concurrent same-operation submissions: 1 ADOPTED_ORPHAN, 7 IDEMPOTENT). **I4b** (post-hoc corrected criterion, 20 rounds × 8): every round had exactly one commit and 7 idempotent results (totals: 20 ADOPTED_ORPHAN, 140 IDEMPOTENT).
- J1: stale parent rejected, head unchanged, candidate kept as orphan. J2: after an epoch event, both a pre-epoch token and an old-epoch token on the current head were rejected `stale_epoch`; new-epoch commit worked. PASS.

### Index
K1: online index equals the rebuild from the verified chain byte-for-byte (20 entries). K2: index deleted → rebuilt, head and chain unchanged. K3: valid-JSON index with a wrong field → rejected and rebuilt, truth unchanged. K4: internally consistent index bound to a wrong head → rejected. K5: garbage index → rebuilt. All PASS.

### Valid-JSON alteration (the file stayed parseable in every case before verification)
Payload changed with its digest left stale; payload and digest both changed; for a middle committed event and the head-referenced tip; and the epoch field of the tip — all rejected with `candidate_digest_mismatch` (or the payload-digest check). PASS (5 cases).
Not tested: an alteration of an **uncommitted orphan** that keeps itself consistent. Its integrity cannot be checked until it is referenced; a retry that compares bytes would see a mismatch and report a conflict (not tested).

### Fail-closed injections (all PASS)
Missing committed candidate → `missing_candidate`; wrong parent id → `candidate_digest_mismatch`; epoch regression → `epoch_regress`; head with wrong digest → `candidate_digest_mismatch`; sequence gap → `sequence_mismatch`; duplicate operation → `duplicate_operation`; wrong payload digest → `payload_digest_mismatch`; half-written head → `head_invalid`; missing head → `head_missing`; staging file never a candidate; invalid orphan reported and not blocking.

### SIGKILL boundaries (process crash only; each followed by a retry of the same operation)

| Point | Authoritative head after kill | State left | Retry |
|---|---|---|---|
| C1 before candidate bytes | prior (seq 2) | nothing | COMMITTED |
| C2 partial staging file | prior | 1 staging leftover (not a candidate, not cleaned) | COMMITTED |
| C3 candidate published, before head advance | prior | 1 orphan | ADOPTED_ORPHAN |
| C4 temp head fsynced, before replace | prior | 1 orphan, temp head ignored | ADOPTED_ORPHAN |
| C5 after head replace, before dir fsync | **new (seq 3)** | index stale → REBUILT | IDEMPOTENT |
| C6 after head dir fsync | **new (seq 3)** | index stale → REBUILT | IDEMPOTENT |

No partial final candidate and no invalid head in any case; each operation was committed exactly once. These results do not describe power loss or page-cache loss.

### Head publication regression (R24 idiom)
200 commits with 3 concurrent readers: 7,811 full verifications, 0 fail-closed reads, 0 head regressions. Commit cost here: 38.4 ms per commit (chain verification under lock plus fsyncs), compared with 7.25 ms (A) and 15.32 ms (B) in R24 — different harnesses, one run, not a controlled comparison.

## Findings against R24's weakness

R24's orphan blocking is resolved at the test level: a killed writer's orphan no longer prevents another operation from committing, and the orphan is preserved unchanged. The cost observed: orphans accumulate (500 orphans for 100 commits in the race test), per-commit verification is linear in chain length, and no orphan retention or collection policy exists or was designed.

## Limitations and remaining risks

- Process-kill only: no power-loss, page-cache or data-volume claim; no independent anchor; a restore of candidates and head together to an older state would again be undetectable on one device (not retested; R24 limitation preserved).
- Single-host `flock` only; no multi-host fencing; behaviour with a hung but alive lock holder untested.
- Scale beyond 200 commits, directory-size effects and retry fairness (302 operations never won) untested.
- The index is a cache only because decisions never consult it; this was a design choice of the test, not independently proven by an adversarial test.
- No selection of C or any other candidate is made.

## Tests and verification record

Invocation: `python3 -I c_tests.py <R26_SCRATCH>` (single clean run after the aborted one) and `python3 -I i4b.py <R26_SCRATCH>`. Counts above are from actual execution. Privacy scan and staged-diff review: see the Owner message.

## Recommended next step

Independent ChatGPT review. If Candidate C is pursued, the Owner-reserved items are orphan retention/collection policy, retry fairness expectation and the head-anchor failure domain; a separate task would then be needed to test those and a power-loss profile.
