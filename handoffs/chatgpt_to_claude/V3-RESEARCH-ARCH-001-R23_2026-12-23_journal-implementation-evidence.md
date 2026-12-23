# V3-RESEARCH-ARCH-001-R23 — Read-only assessment of the minimal checkpoint-journal commit protocol

**Task ID:** V3-RESEARCH-ARCH-001-R23  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT (within the Owner-approved DL-035 direction and DL-016 standing authorization)  
**Priority:** P0

## Objective

Inspect only the small R21 test scripts and machine-readable result files retained from the R21 Lab run, read-only, to establish exactly what the checkpoint-register proof of concept implemented and what it did not. Use that direct evidence to assess the smallest coherent journal-event/head-anchor commit protocol consistent with DL-035 and R22-R1, without selecting a physical backend or implementing anything.

## Context

Canonical repository: `SpartanLarva/Pi-Shadow-V3`.

- Owner-approved logical authority: DL-035 — external append-only checkpoint journal outside the PostgreSQL PITR recovery boundary. “External” does not require another physical disk/server/database.
- Accepted logical artifact contract: DL-034 / R18.
- PostgreSQL Research State Store direction: DL-033.
- R21 test evidence: `reviews/V3-RESEARCH-ARCH-001-R21-POSIX-AND-CHECKPOINT-EVIDENCE.md` on `task/V3-RESEARCH-ARCH-001-R21-physical-backend-tests`.
- R21 report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R21-REPORT.md` on the same task branch.
- Current proposed journal protocol: `reviews/V3-RESEARCH-ARCH-001-R22-R1-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md` on `review/V3-RESEARCH-ARCH-001-R22-R1-independent-review`.
- R22-R1 independent review: `reviews/V3-RESEARCH-ARCH-001-R22-R1-INDEPENDENT-REVIEW.md` on that review branch.
- The R21 evidence reports a small retained Lab directory containing two test scripts and two JSON result files (about 44 KB total). The public report intentionally does not disclose its private path. Do not expose that path in the public report.

## Scope

### Phase 1 — bounded read-only inspection of R21 retained evidence

1. Locate the exact R21 task-created retained directory using the exact location already known from the R21 execution session. Do not search broadly across Lab or other directories.
2. Confirm that it contains only the two R21 scripts and two R21 JSON result files described in the R21 report. If contents differ, do not inspect unrelated files.
3. Compute SHA-256 for the two scripts and compare against the published prefixes:
   - `posix_tests.py`: `234a20d3def10a72`
   - `checkpoint_poc.py`: `eb6f1a37ae0930ed`
4. Read the scripts and JSON results as text/data only. Do not execute them.
5. Extract the actual checkpoint-register implementation details:
   - record framing/serialization and event fields;
   - append/open flags and write ordering;
   - file and directory fsync behavior;
   - whether a separate head pointer/anchor exists;
   - how the selector determines the last committed state;
   - torn/incomplete trailing-record handling;
   - operation identity/idempotency behavior;
   - fencing or writer serialization;
   - recovery after interruption at each register write boundary;
   - whether any chain digest, external head commitment or journal recovery epoch exists.
6. Distinguish exact observed implementation from pseudocode in the published evidence. Do not infer a feature merely because the test harness passed its selection cases.

If the exact retained directory is no longer available from the prior execution context, report BLOCKED and stop. Do not perform a broad filesystem search or recreate the scripts.

### Phase 2 — bounded protocol comparison (analysis only)

Compare these logical candidate patterns, without choosing one:

A. Single append-only journal file with framed records and an independently stored committed-head/high-water record.

B. Immutable per-event records published without overwrite, with a separately advanced committed-head pointer/anchor.

For each pattern, describe:
- the commit point and exact meaning of “event committed”;
- recovery behavior if interrupted before/after event durability and before/after head-anchor durability;
- how an orphan/uncommitted event is distinguished from a committed event;
- how same-operation/same-payload retries and same-operation/different-payload conflicts behave;
- how fencing and journal recovery epochs prevent stale writers after rollback;
- how internal chain integrity differs from latest-head/rollback detection;
- what the minimum independent anchor must protect against, and what it cannot protect against if co-located on the same device.

Specifically assess the atomicity gap between writing an event and advancing its independent head anchor. A crash in between must never leave a state where the event is accepted as committed by one component but absent from the authoritative head, or vice versa. If the candidate cannot meet that rule without another unresolved authority, state so.

### Phase 3 — recommendation and evidence gaps

1. Recommend the smallest coherent candidate consistent with the Owner's low-resource preference, but label it a recommendation only.
2. State separately what the candidate protects against:
   - PostgreSQL PITR rollback while the journal remains available;
   - accidental corruption/truncation of the journal file;
   - rollback/loss of the entire physical device.
3. Identify which guarantees are already evidenced by R21 and which require new isolated tests before any adapter implementation.
4. Identify any Owner-reserved choice that would still be needed. Do not make that choice.

## Restrictions

- Strictly read-only Lab inspection. No writes, test execution, process launch, package installation, root/sudo, database connection, service interaction or configuration changes.
- Do not inspect any other Lab/project/data directories beyond the exact retained R21 task-created directory.
- Do not read market data, guarded data, credentials, secrets, existing database rows or unrelated Lab files.
- Do not publish the retained private path, host/device identifiers, usernames, account names, mount source paths or raw environment data.
- Do not modify the R21 scripts/results or recreate/delete any files.
- No DDL, production adapter, journal writer, backup implementation, Lab changes, deployment, bot-plane interface or Production actions.
- Do not select journal format, physical placement, replication target, failure-domain profile, cryptographic mechanism, retention, RPO/RTO or extra hardware. These remain Owner-reserved where they change architecture/risk.
- Do not update `CURRENT_STATE.md` or `NEXT_ACTIONS.md` in this task. R21 reports a pre-existing pre-commit link-check blocker affecting those files; do not bypass the hook. Report this only if it affects task completion.

## Expected deliverable

One sanitized Channel B report:

`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R23-REPORT.md`

The report must include:
- execution status and exact source commit;
- whether the retained files were located and their count;
- actual script hashes/prefix matches;
- precise observed R21 register behavior, with source-file/function/line references where possible;
- a candidate comparison table for A and B;
- crash-point/commit-state matrix;
- separate guarantees and limitations by failure domain;
- a minimal recommendation and what remains unproven;
- explicit statement that no scripts were executed and no Lab writes occurred.

No raw scripts, JSON result files or private paths may be added to GitHub. Commit only the sanitized report on this task branch.

## Acceptance criteria

- The retained R21 artifacts are either identified exactly and read-only, or the task is reported BLOCKED without broad search.
- Script hashes are recomputed and compared with the published prefixes.
- Every statement about the existing PoC is grounded in the actual retained source/results, not only the public summary.
- The report clearly distinguishes implemented behavior from proposed behavior.
- Both candidate patterns are evaluated against the R22-R1 requirements, including event/head atomicity and rollback recovery.
- No new storage or architecture decision is made on behalf of the Owner.
- No Lab or project state is changed beyond the single sanitized Channel B report on this task branch.
- The complete diff and public privacy scan are reviewed before commit.

## Required verification

- Record the exact read-only commands used, with private paths replaced by `<R21_RETAINED>`.
- Record actual SHA-256 values or, if publishing full hashes would create unnecessary disclosure, at least enough prefix to verify the published identity.
- Provide line/function references for append, fsync, selector and failure-injection behavior.
- Record `NOT RUN` for script execution, tests, database operations and any write attempt.
- Confirm the task-created retained directory was not modified and no other Lab location was searched.
- Run a privacy scan on the report and inspect the complete diff.
