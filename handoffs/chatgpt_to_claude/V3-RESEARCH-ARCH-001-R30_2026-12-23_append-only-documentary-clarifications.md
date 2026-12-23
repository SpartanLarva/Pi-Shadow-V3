# V3-RESEARCH-ARCH-001-R30 — Append-only documentary clarifications

**Task ID:** V3-RESEARCH-ARCH-001-R30  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT (architectural integrator)  
**Priority:** P1

## Objective

Implement three bounded documentary clarifications supported by R29 and its independent review. Preserve all historical wording and evidence. This task is documentation-only; it does not select architecture, schema, policy or runtime behavior.

## Governing sources

- [R29 independent review](../../reviews/V3-RESEARCH-ARCH-001-R29-INDEPENDENT-REVIEW.md).
- [R29 report](../claude_to_chatgpt/V3-RESEARCH-ARCH-001-R29-REPORT.md).
- [R28 report](../claude_to_chatgpt/V3-RESEARCH-ARCH-001-R28-REPORT.md).
- [R16](../../reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md).
- [R20](../../reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md).
- [R22-R1](../../reviews/V3-RESEARCH-ARCH-001-R22-R1-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md).
- DL-032, DL-033, DL-034, DL-035 and DL-036.

## Scope and required changes

### A. R28 retry wording correction — new note only

Create:
`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R28-RETRY-WORDING-CORRECTION.md`

Do not edit or rewrite the R28 report.

Include both exact clarifications:

1. Replacement for R28 report's same-operation retry sentence:

> A repeated append of an already-committed event operation, with the same operation identity and identical canonical payload, returns or references the existing event and adds no second logical event (R22-R1 §7); this does not describe retrying a failed or abandoned checkpoint, whose checkpoint-ID reuse, event count and event sequence are NOT SPECIFIED (R22-R1 §6).

2. Replacement for R28 report assumption A3:

> A3: the equivalent workload contains no failed or abandoned checkpoints, no optional failure or abandonment events and no epoch/recovery events (`E_x = 0`); retries of failed or abandoned checkpoints are therefore not part of this conditional arithmetic.

State explicitly that these are wording corrections only. They do not define failed-checkpoint retry behavior or change the conditional arithmetic assumptions.

### B. R16 SQLite supersession addendum — append only

Append a dated addendum to the end of:
`reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md`

Do not edit, delete, reorder or rewrite any existing R16 text.

The addendum must state:
- DL-033 selected PostgreSQL as the Research State Store engine and explicitly says SQLite is no longer the selected recommendation.
- The SQLite-specific header result, §6 Option B, **§6 Option C**, §7 and §8 recommendations/questions are superseded as engine-selection guidance.
- In particular, §6 Option C's condition “unless a concrete requirement rules out SQLite” is no longer an open route to select SQLite under the current decision.
- Engine-neutral logical requirements remain PROPOSED and are not promoted to accepted status by this addendum.
- The SQLite database-file and WAL/journal-mode suggestions do not apply to the selected PostgreSQL direction.
- Historical statements in §9 describing what was or was not inspected at the time remain historical evidence and are not rewritten.

Do not modify DL-033 or claim that PostgreSQL schema, DDL, deployment, transaction protocol, backup, runtime integration or artifact storage details are approved.

### C. R20/R22-R1 checkpoint alignment note — new note only

Create:
`reviews/V3-RESEARCH-ARCH-001-R20-R22-R1-CHECKPOINT-ALIGNMENT-NOTE.md`

Do not edit R20, R22-R1, DL-035 or DL-036.

The note must:
- distinguish logical checkpoint phases from journal event names;
- state that under DL-035 the R20 “checkpoint record” is interpreted as the external journal record, and R20's final “transaction” is the final journal publication/append in the logical model;
- map the two backup-side completion/verification states described by R20 to the two separately named events in R22-R1 §6;
- state that the four named R22-R1 events remain PROPOSED and are not an Owner-approved/frozen journal schema;
- preserve the final RECOVERABLE event/record as the sole positive selector under the proposed sequence;
- avoid adding event types, selecting journal technology/format/serialization, deciding retry policy or specifying restore-test mechanics;
- retain the unresolved question of what evidence constitutes “independently verified as capable of restoring” if neither source defines a specific test procedure.

## Explicit non-goals and restrictions

- Do not decide or recommend a resolution of the research ATTEMPT versus artifact-production ATTEMPT relationship. D1 remains OWNER-RESERVED.
- Do not define failed/abandoned checkpoint retry policy (checkpoint-ID reuse, event count or sequence).
- Do not freeze or approve the journal event schema.
- Do not change any decision in DL-032..DL-036.
- Do not edit R28, R20, R22-R1 or Draft 09.
- No code, tests, simulations, benchmarks, external retrieval, Lab, runtime, filesystem, database, market/guarded data, credentials or Production access.
- Do not add a new ledger, registry, store, infrastructure or process.
- Preserve all historical evidence and lineage.

## Expected deliverables

Exactly three changed paths relative to the execution base:

1. Added `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R28-RETRY-WORDING-CORRECTION.md`.
2. Modified `reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md` by appending only the dated supersession addendum.
3. Added `reviews/V3-RESEARCH-ARCH-001-R20-R22-R1-CHECKPOINT-ALIGNMENT-NOTE.md`.

Add one new Channel B completion report:
`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R30-REPORT.md`

The report is the fourth changed path. It must state the execution base, changed paths, exact append-only nature of the R16 change, checks performed, privacy-scan result, and any deviation.

## Acceptance criteria

1. R28 historical report remains byte-for-byte unchanged; correction note contains both replacement statements accurately.
2. R16 is modified only by an appended addendum; all pre-existing bytes/lines remain unchanged.
3. The addendum explicitly covers Option C as well as Option B, header, §7 and §8.
4. No engine-neutral R16 proposal is promoted to accepted status.
5. The R20/R22-R1 note aligns phase/event wording without promoting the four proposed event names to an accepted schema.
6. No source decision, Owner-reserved matter, retry policy or physical implementation choice is changed.
7. Exactly the four deliverable paths listed above change relative to the execution base.

## Required verification

- Record the execution base SHA and report commit SHA (the report cannot contain its own containing commit SHA; provide it in the Owner handoff).
- Compare the task branch with its execution base and confirm exactly four changed paths.
- For R16, verify that the diff consists solely of appended lines at EOF and that all existing content is unchanged.
- Verify that R28, R20, R22-R1, Draft 09 and DECISION_LOG.md are unchanged.
- Review the complete diff and run the repository's normal privacy scan before commit.
- No tests are required or permitted.
