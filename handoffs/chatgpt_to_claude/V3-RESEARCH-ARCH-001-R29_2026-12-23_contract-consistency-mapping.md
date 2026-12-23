# V3-RESEARCH-ARCH-001-R29 — Research lifecycle and checkpoint contract consistency mapping

**Task ID:** V3-RESEARCH-ARCH-001-R29  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT (architectural integrator)  
**Priority:** P1

## Objective

Resolve, at the documentary-analysis level, three consistency questions surfaced by R28: the meaning and scope of ATTEMPT in the research lifecycle versus artifact production; the stale SQLite recommendation in R16 after DL-033 selected PostgreSQL; and the difference in checkpoint lifecycle granularity between R20 §18.2 and R22-R1 §6.

The deliverable is a source-grounded mapping and a minimal correction proposal. Do not edit the source contracts or make an Owner-reserved architectural choice.

## Context and governing sources

- [R28 independent review](../../reviews/V3-RESEARCH-ARCH-001-R28-INDEPENDENT-REVIEW.md), especially R28-R01 and §4.
- [R28 report](../claude_to_chatgpt/V3-RESEARCH-ARCH-001-R28-REPORT.md).
- [R16 — Research State Store logical contract](../../reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md).
- [R18 — artifact identity and compatibility contract](../../reviews/V3-RESEARCH-ARCH-001-R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md).
- [R20 — physical publication and checkpoint closure](../../reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md).
- [R22-R1 — external checkpoint journal protocol](../../reviews/V3-RESEARCH-ARCH-001-R22-R1-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md).
- [Draft 09 — proposed autonomous research workflow](../../architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_09.md).
- [DECISION_LOG.md](../../DECISION_LOG.md), especially DL-032, DL-033, DL-034, DL-035 and DL-036.

Decision boundaries:
- DL-032 approves a separate Research State Store for CYCLE/CELL/SPEC/ATTEMPT/OUTCOME.
- DL-033 selects PostgreSQL as the database engine and separately managed file artifacts.
- DL-034 accepts R18's logical artifact identity, lifecycle and fencing contract.
- DL-035 accepts the external append-only checkpoint journal as logical authority.
- DL-036 accepts specified R20 physical design rules with stated limitations.
These decisions do not approve schema/DDL, physical implementation, runtime integration or Production activity.

## Scope

Read-only repository inspection and documentary analysis only.

### A. ATTEMPT identity and scope

1. Compare R16 §3.4 and Draft 09 §5.4 with R18 §13.2 and all relevant references in R18.
2. Identify exactly what each ATTEMPT represents, its parent, what triggers creation, its status/state vocabulary, and what outputs or artifact generations it can produce/reference.
3. Determine whether existing text supports:
   - one shared ATTEMPT entity with two descriptions;
   - a research execution ATTEMPT that may contain or produce one or more artifact-production ATTEMPTs;
   - two linked but distinct attempt identities;
   - or whether evidence is insufficient to choose.
4. Trace the minimum lineage needed from CYCLE → CELL → SPEC → research execution → artifact production → artifact generation → OUTCOME, but do not assume that every edge is one-to-one.
5. Present the exact alternatives and their consequences. If the choice changes an accepted contract or cannot be resolved from DL-032/DL-034, mark it OWNER-RESERVED and do not choose.

### B. R16 persistence wording

1. Locate every statement in R16 that names SQLite as a leading/recommended candidate or implies it remains open.
2. Compare with DL-033 and R16's own scope.
3. State whether this is simply stale documentary text superseded by DL-033 or whether any remaining statement creates a genuine unresolved choice.
4. Propose the smallest append-only/documentary correction needed. Do not rewrite R16 or change DL-033.

### C. Checkpoint lifecycle granularity

1. Compare R20 §15 and §18.2, R22-R1 §§4–7, and DL-035/DL-036.
2. Distinguish:
   - logical checkpoint phases;
   - durable journal event types;
   - database/artifact backup completion evidence;
   - the final recoverability selector.
3. Determine whether R22-R1's four named events are a refinement of R20's preparation/final-publication sequence or a material conflict with the accepted R20/DL-036 contract.
4. Identify which statements are Owner-accepted, which are proposed, and whether a further Owner decision is actually necessary. Do not assume that R22-R1's PROPOSED four-event vocabulary is already accepted as the final journal event schema.
5. Provide the minimum wording alignment that would remove ambiguity without selecting journal technology or adding event types.

### D. R28-R01 retry wording

Clarify the distinction between:
- idempotent retry of the same already-committed event append with identical operation identity and canonical payload (R22-R1 §7);
- retry of a failed or abandoned checkpoint, whose checkpoint-ID reuse and event sequence remain unspecified (R22-R1 §6).

Provide a precise replacement sentence. Do not define retry policy.

## Restrictions

- No Lab, runtime, filesystem, database, market data, guarded data, credentials or Production access.
- No external web retrieval, code execution, tests, simulations or benchmarks.
- Do not edit R16, R18, R20, R22-R1, Draft 09, DECISION_LOG.md, NEXT_ACTIONS.md or CURRENT_STATE.md.
- Do not change or reinterpret DL-032 through DL-036.
- Do not choose an ATTEMPT data model, journal schema, event vocabulary, physical backend, retention, retry policy, access policy or production behavior.
- Do not introduce new layers, registries, stores, ledgers or persistent mechanisms.
- Preserve all historical evidence.

## Expected deliverable

One new Channel B file:
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R29-REPORT.md`

The report must include:
- a side-by-side ATTEMPT scope/state/parent/output comparison;
- exact source citations and a lineage/cardinality diagram or concise mapping;
- the disposition of R16's SQLite wording under DL-033;
- a phase-versus-event comparison of R20 and R22-R1;
- the precise R28-R01 retry wording correction;
- exact unresolved Owner decisions, if any, without choosing them;
- a minimal proposed correction list, clearly separated from accepted facts;
- no edits to source contracts or state documents.

## Acceptance criteria

1. No conflation of research execution attempts and artifact-production attempts unless direct source evidence supports it.
2. No assumed one-to-one mapping between attempts, artifact generations, lifecycle records or outputs.
3. R16's SQLite wording is assessed against DL-033 without changing the decision.
4. R20 and R22-R1 are compared at both phase and event levels; proposed R22-R1 event names are not silently promoted to Owner-approved schema.
5. The R28-R01 wording is narrowed to same-operation re-append idempotency and does not imply a failed-checkpoint retry policy.
6. All Owner-reserved alternatives are presented precisely; no decision is made for the Owner.
7. Exactly one new report file is added relative to the execution base.

## Required verification

- Record the execution base SHA and report commit SHA (the report cannot contain its own containing commit SHA; provide it in the Owner handoff).
- Compare the task branch with its execution base and confirm exactly one added path.
- Review the complete report diff and run the repository's normal privacy scan before commit.
- No tests are required or permitted.
