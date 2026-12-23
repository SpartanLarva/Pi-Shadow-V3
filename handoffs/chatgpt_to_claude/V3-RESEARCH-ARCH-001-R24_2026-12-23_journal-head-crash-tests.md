# V3-RESEARCH-ARCH-001-R24 — Isolated event/head crash-consistency, fencing and rollback tests

**Task ID:** V3-RESEARCH-ARCH-001-R24  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT (within the Owner's explicit R24 authorization and DL-016)  
**Priority:** P0  
**Owner authorization:** Explicit approval in the 2026-12-23 conversation for isolated tests of event/head crash consistency, fencing and rollback in a new Lab scratch directory, without access to existing data or services.

## Objective

Use a newly created, disposable scratch directory on the Lab research computer to compare the minimum test-only mechanics of two checkpoint-journal candidates: (A) one framed append-only event file plus a head record, and (B) immutable per-event records plus a head record. Test event-before-head commit semantics, head publication under process interruption, idempotency, stale-writer fencing and valid-prefix rollback detection.

This is an isolated experiment only. It must not select A or B, choose physical journal/head placement, create a production implementation, or authorize DDL/adapter work.

## Context and governing baseline

Canonical repository: `SpartanLarva/Pi-Shadow-V3`.

- Owner-approved logical authority: [DL-035](../../DECISION_LOG.md) — external append-only checkpoint journal outside the PostgreSQL PITR recovery boundary. It does not require a second disk/server/database; physical placement and failure domain remain open.
- Accepted artifact logical contract: [DL-034](../../DECISION_LOG.md) / R18.
- Research State Store: PostgreSQL under [DL-033](../../DECISION_LOG.md).
- Current logical journal protocol: [R22-R1](../../reviews/V3-RESEARCH-ARCH-001-R22-R1-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md).
- R22-R1 independent review: [R22-R1 review](../../reviews/V3-RESEARCH-ARCH-001-R22-R1-INDEPENDENT-REVIEW.md).
- R23 execution evidence: [R23 report](../../handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R23-REPORT.md).
- R23 independent review: [R23 review](../../reviews/V3-RESEARCH-ARCH-001-R23-INDEPENDENT-REVIEW.md).

R23 established that the R21 PoC did not implement the journal integrity/fencing/head-freshness contract. Pattern B is a reasonable experiment candidate because R21 evidenced no-overwrite publication of new names, but no-overwrite alone does not allocate sequence, fence stale writers or advance a head safely. Pattern A remains eligible for comparison.

## Scope

### 1. Isolation and target verification

1. Confirm the Lab target is the already identified Ubuntu 26.04 LTS research computer.
2. Create exactly one new, uniquely named scratch directory in a user-writable location on the OS volume (the same class of safe scratch location used for R21). Do not write to the existing research data directory or the data volume.
3. Record only the minimum non-sensitive environment facts needed to interpret the result: filesystem type, mount options relevant to durability, whether staging/event/head paths share a filesystem/device, kernel and available primitive support. Sanitize hostnames, usernames, device identifiers, mount source paths and private paths.
4. Use only standard-library/runtime facilities already installed. No package installation, root/sudo, network access or service interaction.
5. Keep all generated scripts, events, heads, snapshots and results inside this one scratch directory. Do not search other Lab locations.

### 2. Compare two test-only candidate layouts

Implement disposable test harnesses, not reusable production modules:

- **A:** one append-only framed event journal plus a separately stored head record.
- **B:** immutable per-event files published under unique sequence/event names with no-overwrite semantics, plus a separately stored head record.

For both candidates, use the same explicit experimental commit predicate:

> An event is committed only when its immutable/durable event representation exists and the durably published head references that exact event sequence, event identity and content digest.

An event present beyond the verified head is pending/orphaned, never committed. A head that references a missing or mismatched event is corruption and must fail closed.

The head is a distinct file from the event representation but remains on the same scratch filesystem/device for this experiment. This can test isolated event-file rollback/corruption while the head survives; it cannot establish protection against whole-device loss or rollback. Do not create or imply a second-device anchor.

For each candidate, record the exact experimental format and primitive. Do not silently turn the experimental format into an architecture decision.

### 3. Event/head crash-consistency matrix

Exercise controlled child-process interruption (SIGKILL or equivalent) at each boundary:

1. before any event bytes are published;
2. during/after a deliberately partial event write for A, and during B staging before immutable publication;
3. after the event representation and its directory entry are durably published, before head update begins;
4. after the temporary head file is written and fsynced, before head replacement;
5. immediately after head replacement, before parent-directory fsync;
6. after head replacement and parent-directory fsync complete.

For every restart, verify:
- the observed head is either the prior valid head or the new valid head under process-crash conditions; no partially parsed head is accepted;
- the event is considered committed only if the verified head references its exact identity and digest;
- an event above the head is classified as orphan/pending;
- a head pointing to absent, partial or digest-mismatched event data fails closed;
- a malformed/torn A tail is handled explicitly as incomplete/uncommitted or causes a documented fail-closed state; it must never be silently skipped and later records accepted as though sequence were contiguous;
- B staging leftovers are never treated as published events.

Report separately what SIGKILL/restart demonstrates and what it cannot demonstrate. SIGKILL does not simulate loss of kernel page cache or power-loss durability. Do not claim power-loss safety.

### 4. Head update and reader behavior

For both A and B:
- demonstrate atomic visibility of head replacement to concurrent readers;
- record the exact write → file fsync → replacement → directory fsync sequence used;
- exercise reader observations during repeated head updates;
- verify that no reader accepts a partially written head;
- inject process termination at the head-update boundaries listed above and verify restart behavior.

The R21 plain-rename negative control is not evidence that a head replacement is durable. Test the actual candidate head-update idiom selected for this experiment. If the available filesystem/runtime does not provide a defensible atomic replacement primitive, report BLOCKED for that property; do not improvise a fallback and call it equivalent.

### 5. Idempotency, concurrency and fencing

Use test-only operation identities, canonical payload digests and a monotonically increasing journal recovery/fencing epoch.

Test:
1. same operation identity + same canonical payload: retry resolves to the already committed event and does not create a second logical event;
2. same operation identity + different payload: explicit conflict; fail closed;
3. two concurrent writers attempting the same next sequence/slot: exactly one valid transition; loser re-reads current head and resolves by idempotency or conflict, not blind retry;
4. stale writer holding an earlier expected head/epoch after a newer writer commits: stale writer is rejected and cannot advance the head;
5. after a simulated journal recovery-epoch change, all pre-recovery writer tokens are rejected;
6. a gap, duplicate sequence, unexpected previous-head digest or event/head digest mismatch is rejected.

If a lock/serialization primitive is used, state exactly what it is and test its behavior. Treat it as an experimental mechanism only; do not select it as the final architecture. No multi-host claim is permitted.

### 6. Valid-prefix rollback and corruption

For both A and B:
1. Create a multi-event valid journal and preserve a separate copy of the current head in a sibling directory within the same scratch filesystem.
2. Simulate rollback of only the event representation to an earlier valid prefix while leaving the current head unchanged.
3. Verify that head-to-event reconciliation detects the missing newer event and fails closed.
4. Simulate truncation/corruption of the event representation and verify detection.
5. Separately demonstrate the limitation: if both event representation and head are restored together to the same older snapshot on the same device, the local design cannot know that a newer history once existed.

Do not describe the sibling head copy as protection against device loss. Do not test or claim whole-device rollback protection; that requires an Owner-reserved independent failure-domain decision.

### 7. Comparison and conclusion

Compare A and B on:
- event durability and framing/torn-tail handling;
- immutable publication and no-overwrite behavior;
- head update complexity and observed crash outcomes;
- concurrent writer serialization and stale-token rejection;
- idempotency and recovery-epoch behavior;
- valid-prefix rollback detection with a separately retained same-device head;
- file-count/metadata overhead at the small test scale;
- untested failure modes.

Give a recommendation only if the measured evidence supports one. Do not choose the journal format, head-anchor placement, cryptographic mechanism, retention, RPO/RTO, backup target, or failure-domain profile.

## Restrictions

- No writes outside the single newly created scratch directory.
- Do not read, modify, rename, delete, hash, back up or otherwise touch existing Lab research data, data-volume contents, databases, PostgreSQL service, configuration, running jobs, V2, Production or bot host.
- No connection to any existing database or service. No database server is to be started for this task.
- No package installation, sudo/root, network access, production code/configuration changes, deployment or external side effects.
- Do not reuse or execute R21 scripts. They are evidence only; R24 creates fresh disposable test harnesses inside its own scratch directory.
- Do not search other Lab directories or inspect unrelated files.
- Do not create a second physical-device copy or external service. Same-device sibling head copy is only a single-file rollback test fixture.
- Do not claim power-loss durability, data-volume device behavior, multi-host fencing, whole-device rollback protection or production readiness.
- Do not select A or B, a physical backend, journal/head location, second device, replication target, schema/DDL, adapter, bot export interface, retention, RPO/RTO or any other Owner-reserved architecture/risk decision.
- Do not update `CURRENT_STATE.md`, `NEXT_ACTIONS.md` or `DECISION_LOG.md` in this task. Publish only the sanitized Channel B report. Do not bypass any pre-commit hook.

## Expected deliverable

One sanitized Channel B report:

`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R24-REPORT.md`

The report must include:
- Task ID, execution status and exact source commit;
- scratch directory created (publish only the placeholder `<R24_SCRATCH>`, never the private path);
- target filesystem facts and confirmation that all writes stayed in the new scratch directory;
- exact experimental formats and operations for A and B;
- complete crash-point matrix with actual observed results for each candidate;
- head reader visibility/replacement results;
- idempotency, concurrency, fencing and recovery-epoch results;
- valid-prefix rollback/corruption results and same-device limitation;
- exact commands and test invocation (replace private paths with `<R24_SCRATCH>`);
- actual test counts, failures and limitations;
- explicit distinction between process-kill tests and power-loss durability;
- no A/B selection or physical failure-domain decision;
- statement that no existing Lab data, services, databases, configuration or packages were changed.

Do not publish test harness source, raw JSON, raw environment output, host/device identifiers, private paths or usernames. Keep the report concise but detailed enough for independent reproduction/review.

## Acceptance criteria

- Exactly one new scratch directory was used; no other Lab location was searched.
- All A/B test files and generated results stayed inside that directory.
- Both candidate patterns were tested against the same commit predicate.
- Every interruption boundary and restart result is reported; no result is inferred from an unexecuted case.
- The head is never treated as committed unless it binds the exact event identity, sequence and digest.
- Orphans, torn records, stale writers, duplicate operations, sequence gaps and mismatched head references are explicitly handled and measured.
- Valid-prefix rollback is tested with the same-device head preserved; whole-device rollback protection is explicitly NOT PROVIDED by this test profile.
- The actual head replacement idiom is tested; no claim is based solely on R21's no-overwrite publish test.
- No power-loss durability or data-volume device claim is made.
- The complete staged diff and public privacy scan are clean.
- Only the sanitized Channel B report is committed/pushed on this task branch.

## Required verification

- Record the exact read-only environment checks and the commands that created/used the scratch directory, with all private paths replaced by `<R24_SCRATCH>`.
- Record test invocations and actual results; include a table of cases × candidate A/B.
- Record the observed filesystem/mount identity only in sanitized form and confirm event/head/staging paths shared the same filesystem/device.
- Confirm no sudo/root, package installation, network access, database connection, service interaction or write outside scratch occurred.
- Confirm the scratch directory contains only R24-created test artifacts and was not mixed with R21 or other project data.
- Run a privacy scan and inspect the complete diff before commit.
