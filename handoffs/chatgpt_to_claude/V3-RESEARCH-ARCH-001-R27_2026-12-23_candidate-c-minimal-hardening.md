# V3-RESEARCH-ARCH-001-R27 — Candidate C minimal identity hardening and storage-growth measurement

**Task ID:** V3-RESEARCH-ARCH-001-R27  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT under DL-016, following the Owner's direction to preserve Candidate C's simplicity  
**Priority:** P0  
**Owner direction:** Preserve the simple Candidate C core. Do not add a separate orphan registry, fairness subsystem, garbage collector, second authority, or performance layer unless measured evidence demonstrates a need. This is a technical test task only; it does not select Candidate C or decide any Owner-reserved policy.

## Objective

Test the smallest justified hardening identified in the R26 independent review: use the **full SHA-256 operation-ID digest** in candidate filenames instead of a 16-hex-character prefix, without adding a registry or another identity mechanism.

At the same time, measure synthetic candidate-file storage growth and full-chain verification cost under a bounded workload so that later retention/storage discussion is based on measurements rather than invented thresholds.

This is a focused follow-up, not a new journal architecture. Keep the R26 Candidate C semantics otherwise unchanged.

## Context

- R26 report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R26-REPORT.md`.
- R26 independent review: `reviews/V3-RESEARCH-ARCH-001-R26-INDEPENDENT-REVIEW.md`.
- R26 reported 100/100 six-contender rounds with one winner, 500 unchanged stale orphans, and 38.4 ms per commit at 200 commits (not a controlled A/B comparison).
- R26's candidate filename uses only the first 16 hex characters of SHA-256(operation ID). Review finding R26-R02 recommends the full digest or another collision-safe encoding.
- DL-035 remains the governing logical journal authority decision. Physical location, failure domain, format, retention and implementation remain unselected.
- Owner's current direction is to preserve simplicity. Do not treat this as approval to select C or settle orphan, fairness, anchor or production policy.

## Scope

1. Read-only identify the current Lab OS, kernel, Python version, filesystem/mount options and device identity before any write.
2. Use Claude's existing Lab access. Create exactly one new disposable R27 scratch directory on the same system-volume filesystem profile used by R24/R26 if still available. If it is not the same target profile, stop before writes and report the mismatch.
3. Use only already-installed tools and Python standard library. No sudo/root, packages, network, databases or existing services.
4. Build a minimal synthetic Candidate C reproduction from the R26 report semantics. Change only candidate filename identity from the 16-hex operation hash prefix to the **full 64-hex SHA-256 digest**. Keep parent binding, immutable no-overwrite publication, head-linked commit predicate, single-host lock, and rebuildable index semantics otherwise unchanged.
5. Keep all R27 files and outputs inside the one new scratch directory.

## Required focused tests

### A. Full-digest filename identity

- Confirm the candidate filename includes all 64 hexadecimal characters of the operation-ID SHA-256 digest.
- Add a deterministic test-only fixture with two distinct full digest strings sharing the same first 16 hex characters but differing later. Confirm their candidate filenames are different and neither is adopted as the other operation's candidate.
- Confirm same operation + same payload remains idempotent and same operation + different payload remains a conflict.
- Do not claim that a finite test proves cryptographic collision impossibility. The claim is only that the implementation no longer truncates the digest and the demonstrated 64-bit prefix collision surface is removed from filename construction.

### B. Minimal Candidate C regression

- Run a bounded concurrency test (at least 20 rounds, at least 4 contenders per round) with exactly one winner per parent.
- Confirm a published orphan does not block a different operation and remains byte-identical.
- Confirm stale parent and stale epoch rejection.
- Confirm the derived index rebuilds from the verified chain and is not authoritative.

### C. Storage and verification scaling

Run a synthetic workload at cumulative committed-chain checkpoints of **200, 500 and 1,000 commits**. At each checkpoint report:
- number of committed candidate files;
- number of deliberately retained stale orphan candidate files;
- total candidate count;
- total candidate bytes on disk (and mean bytes/candidate);
- index bytes, reported separately;
- elapsed time for one full-chain verification;
- commit latency distribution for the workload (at minimum median and p95; state the measurement method and sample count).

To make the orphan/storage measurement comparable to R26's observed race ratio, create five stale losing candidates per successful commit where feasible. If that materially changes the runtime or test shape, report the exact alternative ratio and do not hide it.

Do not delete or collect any orphan. Do not invent a storage threshold or retention period. These measurements are descriptive evidence only; no capacity or retention policy is selected.

## Restrictions

- No changes to the repository source code or existing Lab files.
- Do not read, modify, move, rename, delete, clean up or reuse R21/R24/R26 scratch directories or retained evidence.
- Do not write anything outside the one new R27 scratch directory.
- No sudo/root, package installation, network, existing PostgreSQL connection, service interaction, database/DDL, raw or guarded market data, exchange access, V2, bot host, runtime, Production or deployment.
- No power-loss, page-cache-loss, data-volume-device, independent-anchor or whole-device rollback claim.
- No orphan cleanup/GC, retry fairness mechanism, second registry, second authority, segment layer, snapshot layer or cache optimization.
- Do not select Candidate C or any other architecture; do not decide orphan retention, retry fairness, head-anchor failure domain, storage capacity, RPO/RTO, cryptographic key/signature policy or Production behavior.
- If the R26 semantics cannot be reproduced without adding or changing another mechanism, stop and report the exact mismatch rather than silently broadening scope.

## Expected deliverable

Exactly one sanitized Channel B report:
`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R27-REPORT.md`

Keep prototype source, harnesses and machine-readable results in the R27 scratch directory. Do not publish private paths, raw host identifiers, harnesses or raw result files.

The report must include:
- actual environment and filesystem identity (sanitized);
- scratch containment evidence;
- exact filename construction and deterministic prefix-collision fixture result;
- same-operation idempotency/conflict and Candidate C regression results;
- per-checkpoint candidate counts, orphan counts, bytes, index bytes, verification time and latency statistics;
- exact test commands and actual counts/results;
- deviations, limitations and any mismatch from R26 semantics;
- explicit statement that no retention, fairness, head-anchor or architecture decision was made.

## Acceptance criteria

- Full 64-hex operation digest is used in candidate filenames; the deterministic shared-prefix fixture produces distinct names.
- Same-operation idempotency and different-payload conflict are preserved.
- Candidate C regression tests preserve one winner per parent and non-blocking immutable orphan behavior.
- Index rebuild reproduces committed truth and the index is not used as authority.
- Storage and verification measurements are reported at 200, 500 and 1,000 commits, or the exact reason for any uncompleted checkpoint is disclosed.
- No orphan is deleted or modified.
- All writes remain inside one new R27 scratch directory; no existing data/services/configuration/packages are touched.
- Privacy scan and complete staged diff are clean; only the named Channel B report is committed/pushed on the task branch.
- If any criterion fails, report the actual status accurately. Do not force PASS.

## Required verification

- Capture read-only host/filesystem checks before creating the scratch directory.
- Confirm all candidate/head/index/staging paths are beneath the one R27 scratch root and on the intended filesystem/device.
- Confirm the filename contains the complete 64-character digest and run the deterministic prefix-collision fixture.
- Report each test group separately, including failures.
- Record exact candidate counts and bytes at each scaling checkpoint; do not extrapolate beyond measured values.
- Record latency sample count and method; do not compare directly with R24/R26 unless the harness and method are demonstrably identical.
- Confirm no writes outside scratch, no sudo, no package install, no network, no database/service access, and no interaction with previous R21/R24/R26 evidence.
- Run a privacy scan and inspect the complete staged diff before committing.
