# V3-RESEARCH-ARCH-001-R28 — Map the proposed journal workload to the existing V3 research lifecycle

**Task ID:** V3-RESEARCH-ARCH-001-R28  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT (architectural integrator)  
**Priority:** P1

## Objective

Produce a bounded, read-only mapping between the R27 synthetic Candidate C journal measurements and the actual checkpoint/event/artifact workload implied by the existing V3 design. Establish what can be counted from accepted/proposed repository contracts, what is not specified, and which real workload inputs would be required before interpreting R27 as a capacity or performance estimate.

## Context

R27's independent review recommends comparing its synthetic workload with the actual expected checkpoint-journal event volume and artifact-generation patterns in the existing V3 design, without inventing a workload model or adding a persistent mechanism.

Governing sources:
- [DL-035 — external append-only checkpoint journal authority](../../DECISION_LOG.md)
- [DL-036 — Owner acceptance of R20 physical design rules](../../DECISION_LOG.md)
- [R22-R1 — external checkpoint journal protocol](../../reviews/V3-RESEARCH-ARCH-001-R22-R1-EXTERNAL-CHECKPOINT-JOURNAL-PROTOCOL.md)
- [R20 — physical risk closure](../../reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md)
- [R18 — artifact identity and compatibility contract](../../reviews/V3-RESEARCH-ARCH-001-R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md)
- [R16 — Research State Store logical contract](../../reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md)
- [R15 — research-only vertical-slice readiness](../../reviews/V3-RESEARCH-ARCH-001-R15-VERTICAL-SLICE-READINESS.md)
- [Draft 09 — proposed autonomous research workflow](../../architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_09.md)
- [R27 report](../claude_to_chatgpt/V3-RESEARCH-ARCH-001-R27-REPORT.md)
- [R27 independent review](../../reviews/V3-RESEARCH-ARCH-001-R27-INDEPENDENT-REVIEW.md)

DL-035 selects the logical external-journal authority model. DL-036 accepts R20's physical design rules with conditions. Neither selects Candidate C, a journal physical backend, checkpoint cadence, retention policy, head-anchor failure domain, RPO/RTO, DDL or implementation.

## Scope

Read-only repository inspection only.

1. Map the exact mandatory journal events for one successful checkpoint under R22-R1. Separate optional failure/abort/quarantine events from the successful baseline.
2. Map the journal's role against the other two checkpoint-bound objects: the PostgreSQL recovery anchor and the artifact manifest/backup. Explain which information is stored as compact journal events and which belongs in the manifest or artifact store.
3. Map the proposed V3 research lifecycle records (CYCLE, CELL, SPEC, ATTEMPT, OUTCOME) to artifact-generation concepts under R16/R18. Do not assume one lifecycle record equals one artifact generation or one journal event.
4. Identify every repository-grounded statement about checkpoint frequency, scheduling, cycle cadence, concurrent checkpoint writers, retry/failure rate, artifact counts, manifest size, artifact sizes, or expected retention. For each, cite the exact source section. If absent, say NOT SPECIFIED.
5. Translate R27's 200/500/1,000 generic commits into checkpoint-event equivalents only under the explicit four-event successful-checkpoint mapping. State the assumptions and do not attach a calendar period or capacity conclusion.
6. Assess R27's synthetic 5:1 stale-orphan-to-winning-candidate workload and ~380-byte payload against the existing design. Explain why these are harness parameters, not measured V3 operating rates or artifact sizes.
7. Provide a small set of formulas/variables that expose the unknowns (for example completed checkpoints, optional failure events, manifest entries per checkpoint, event bytes, orphan candidates per committed event). Do not choose numeric values for unknowns.
8. Conclude whether the current evidence supports any real capacity/performance forecast. Identify the minimum real inputs needed to make one later, without proposing new infrastructure.

## Restrictions

- Do not access Lab, local runtime, databases, filesystems, market data, guarded data, credentials or Production.
- Do not run code, tests, simulations, benchmarks or external web retrieval.
- Do not invent checkpoint cadence, number of cycles/specs/attempts, artifact counts, file sizes, retry rates, concurrency, retention periods, storage capacity or performance thresholds.
- Do not treat Draft 09 or any PROPOSED contract as implemented behavior.
- Do not conflate CYCLE/CELL/SPEC/ATTEMPT/OUTCOME records, artifact generations, manifest entries and journal events.
- Do not choose Candidate C or any other journal design; do not resolve Owner-reserved questions in NEXT_ACTIONS item 63.
- Do not propose or create DDL, an adapter, a writer, registry, cache, compaction, garbage collector, retention mechanism, new architecture layer or new persistent record.
- Do not modify source files, architecture documents, prior reports/reviews, decision records or existing evidence.

## Expected deliverable

One new Channel B file:
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R28-REPORT.md`

The report must include:
- exact source refs/sections and the distinction between facts, proposed contracts and unknowns;
- the event-count mapping and conditional R27 conversion;
- the separation of journal events, manifest entries and artifact generations;
- the synthetic-vs-real workload assessment;
- explicit NOT SPECIFIED items and a concise conclusion.

Do not update CURRENT_STATE.md or NEXT_ACTIONS.md in the execution branch; ChatGPT will do so after independent review.

## Acceptance criteria

1. The four mandatory successful-checkpoint events are correctly enumerated from R22-R1, with optional events clearly separated.
2. The report does not count artifacts or lifecycle records as journal events.
3. Every numeric workload statement is directly sourced or explicitly labelled as a synthetic test parameter/conditional arithmetic.
4. R27's 1,000 commits are not described as 1,000 checkpoints; any 250-checkpoint equivalent is explicitly conditional on exactly four successful events per checkpoint and excludes extra failure events.
5. No real workload cadence, capacity or performance forecast is claimed where source data is absent.
6. The three unresolved Owner choices in NEXT_ACTIONS item 63 remain untouched.
7. Exactly one new report file is added relative to the execution base.

## Required verification

- Record the execution base SHA and final report commit SHA (the report cannot contain its own commit SHA; state the containing commit in the Owner handoff).
- Compare the task branch with its execution base and confirm exactly one added path.
- Review the complete report diff and run the repository's normal privacy scan before commit.
- No tests are required or permitted for this read-only task.
