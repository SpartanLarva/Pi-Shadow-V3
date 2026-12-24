# V3-RESEARCH-ARCH-001-R31 — Checkpoint reference clarification

**Task ID:** V3-RESEARCH-ARCH-001-R31  
**Date issued:** 2026-12-24  
**Priority:** P1  
**Execution base:** `5172d7d2626842694f27dce219b88fa088d58f56`

## Objective

Correct one low-severity cross-reference imprecision identified in R30 independent review R30-R01. Preserve the existing R30 alignment note as historical text by appending a short clarification at EOF.

## Source and exact issue

Target:
`reviews/V3-RESEARCH-ARCH-001-R20-R22-R1-CHECKPOINT-ALIGNMENT-NOTE.md`

Current §8 groups:
- failed/abandoned checkpoint retry details (checkpoint-ID reuse, event count and sequence);
- physical journal format/serialization/backend/retention/orphan matters;
- references to R22-R1 §14 and NEXT_ACTIONS item 63.

The source scopes are distinct:
- R22-R1 §6 explicitly leaves failed/abandoned checkpoint retry details NOT SPECIFIED.
- R22-R1 §14 lists the remaining physical/operational journal and recovery questions.
- NEXT_ACTIONS item 63 tracks separate Candidate C policy decisions: orphan retention/quarantine/collection, retry fairness/liveness, and head-anchor failure-domain / rollback-loss risk. It does not define checkpoint-ID reuse or checkpoint event count/sequence.

## Required change

Append a dated addendum at EOF to the target note. Do not edit or rewrite existing sections 1–8.

The addendum must make the reference split explicit. Suggested text:

> **Reference clarification (appended 2026-12-24; R31):** Failed or abandoned checkpoint retry details — including checkpoint-ID reuse, event count and event sequence — remain NOT SPECIFIED under R22-R1 §6. The separate physical and operational journal questions (format, serialization, fencing/recovery, retention and recovery arrangements) are listed in R22-R1 §14. NEXT_ACTIONS item 63 concerns the distinct Candidate C policy decisions on orphan retention/quarantine/collection, retry fairness/liveness and head-anchor failure-domain / rollback-loss risk; it does not specify failed-checkpoint retry semantics. This clarification changes no status, policy or decision.

You may adjust only grammar or a factual cross-reference if the source text requires it. Do not expand scope.

## Restrictions

- Do not define or recommend a failed-checkpoint retry policy.
- Do not decide D1 (ATTEMPT relationship), D2 (journal schema) or D3 (failed-checkpoint retry policy).
- Do not change R22-R1, R20, R28, R30 report, R16, Draft 09, DECISION_LOG.md or NEXT_ACTIONS item 63.
- No code, tests, simulations, external retrieval, Lab, database, runtime, guarded-data or Production activity.
- Preserve the original R30 alignment note byte-for-byte before the appended addendum.

## Expected deliverables

Exactly two changed paths relative to the execution base:

1. Modified `reviews/V3-RESEARCH-ARCH-001-R20-R22-R1-CHECKPOINT-ALIGNMENT-NOTE.md`, append-only.
2. Added Channel B report `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R31-REPORT.md`.

## Acceptance criteria

1. Original R30 alignment note content is a byte-identical prefix of the updated file.
2. The appended clarification cites R22-R1 §6 for checkpoint retry semantics and §14 for physical/operational open items.
3. NEXT_ACTIONS item 63 is described only as the separate Candidate C policy scope.
4. No retry policy, schema, Owner-reserved decision or other source document changes.
5. Base-to-HEAD comparison shows exactly the two expected paths.
6. Review the complete diff and run the repository's normal privacy scan/hook; report the actual results. No tests are required or permitted.
