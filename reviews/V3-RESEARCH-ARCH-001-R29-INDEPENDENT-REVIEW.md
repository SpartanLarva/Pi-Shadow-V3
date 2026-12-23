# V3-RESEARCH-ARCH-001-R29 — Independent review

**Task:** V3-RESEARCH-ARCH-001-R29 — contract consistency mapping  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R29-contract-consistency-mapping`  
**Execution base:** `703ca9585a3add06c76c4037281083c0a6ec6b7d`  
**Execution commit:** `61eacca479c2175fba8f96f10fa7c27d1cf5c691`  
**Review date:** 2026-12-23  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and repository verification

The execution branch was compared directly with its stated execution base:

`703ca9585a3add06c76c4037281083c0a6ec6b7d...61eacca479c2175fba8f96f10fa7c27d1cf5c691`

GitHub comparison reports one commit ahead, zero behind, and exactly one changed path:

- Added: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R29-REPORT.md` (204 lines).

The report was read in full. Relevant source text was independently inspected at the execution commit: R16, R18, R20, R22-R1, Draft 09 and DL-032 through DL-036. R28 report and its independent review were also considered.

The current branch list confirms:
- `main`: `44d82124b77f7e29da50e5b936c2f664dfe47c6e`
- `development/v3-build`: `53e63f9bfcfd5bea0061885a1238e953abba37ad`
- R29 execution branch: `61eacca479c2175fba8f96f10fa7c27d1cf5c691`

The main and development refs match the values reported by the Owner. No project tests or runtime checks were run; R29 is a read-only documentary task and explicitly prohibited them. Claude's privacy-scan result remains implementer-reported; it was not independently rerun.

## 2. Accepted findings

### R29-A01 — ATTEMPT is not safely identifiable as one undifferentiated entity

**PASS.** R16 §3.4 defines a research execution attempt with a SPEC parent and purposes including discovery diagnostics, calibration and confirmation. Draft 09 narrows its proposed ATTEMPT to a confirmatory run associated with one SPEC. R18 §13.2 defines an execution/publication ATTEMPT with a five-state lifecycle, while R20 §4 binds active publication attempts to an artifact-key slot and its fencing/idempotency rules.

The parent, trigger, lifecycle vocabulary and cardinality differ. R18 also distinguishes execution success from artifact finalization/reusability. R20 §2.2 permits an adopting attempt to finalize a new generation from previously computed immutable bytes; this reinforces that producer, adopter and consumer references must not be conflated.

R29 correctly:
- presents shared, containment and linked-distinct alternatives without choosing;
- records the evidence-insufficient position;
- identifies the missing relationship as OWNER-RESERVED;
- avoids one-to-one assumptions in the lineage map;
- notes the additional R16/Draft 09 differences in SPEC-to-CELL cardinality and ATTEMPT purpose.

No current source is sufficient to choose the identity relationship. This is a genuine unresolved design question, not a wording-only correction. No implementation should collapse the two senses until D1 is decided and the affected logical contracts are reconciled.

### R29-A02 — SQLite recommendation is superseded by DL-033

**PASS WITH LIMITATIONS.** DL-033 explicitly selects PostgreSQL and states that SQLite is no longer the selected recommendation. R29 correctly treats the R16 SQLite recommendation and its §8 Owner question as stale documentary text, not an open engine choice. It also correctly preserves the engine-neutral portions of R16 as PROPOSED rather than silently promoting them to accepted requirements.

The proposed append-only addendum is appropriate: it can clarify supersession without rewriting the historical R16 text or changing DL-033.

### R29-A03 — R22-R1 event vocabulary refines, but is not yet the accepted journal schema

**PASS.** DL-035 accepts the external append-only journal as the logical authority for checkpoint preparation and recoverability. DL-036 accepts R20 §§2–6 and §§11–18, including R20 §§15 and 18.2. Neither decision freezes the concrete event vocabulary or physical journal schema.

R20 §18.2's PREPARING and final RECOVERABLE publication points align with R22-R1 §6's first and fourth named events. R22-R1 makes the two backup-side verification states explicit as separate proposed events. This is a refinement in granularity, not a material conflict. R29 correctly distinguishes phases, evidence and durable event names and does not treat the four names as an accepted schema.

The suggested alignment note accurately maps the older “checkpoint record” and “final transaction” language to the journal authority established by DL-035, while keeping the four event names PROPOSED. No additional event type or technology is selected.

### R29-A04 — R28 retry wording correction

**PASS.** The replacement sentence correctly restricts idempotency to repeating an append operation for an already-committed event with identical operation identity and canonical payload. It separately states that checkpoint-ID reuse, event count and sequence for a failed/abandoned checkpoint remain NOT SPECIFIED.

The proposed A3 replacement also avoids implying a failed-checkpoint retry policy. It correctly removes failed/abandoned checkpoint retries from the conditional arithmetic assumptions rather than asserting how such retries behave.

### R29-A05 — Additional CELL and ATTEMPT differences

**PASS.** The report identifies, without resolving:
- R16's “source CELL(s)” versus Draft 09's exactly-one-CELL statement;
- R16's broader ATTEMPT purposes versus Draft 09's confirmatory-only ATTEMPT.

These are material to D1 and should not be silently normalized.

## 3. Finding

### R29-R01 — R16 SQLite addendum proposal omits Option C's SQLite dependency

**Severity: LOW — incomplete correction coverage.**

R29's inventory in §2 correctly identifies R16 §6 Option C (line 172): “unless a concrete requirement rules out SQLite” as a stale SQLite-dependent statement. However, the proposed C2 addendum in §7 lists the header result, §6 Option B, §7 and §8, but omits **§6 Option C**.

The addendum should explicitly state that the SQLite-dependent condition/assessment in §6 Option C is also superseded as an engine recommendation. The historical wording should remain untouched; only the append-only clarification should be expanded. R16 §9's statement about what was or was not found during the original inspection is historical evidence and need not be rewritten.

This is a narrow correction to the proposal, not a reason to reopen DL-033 or the database-engine decision.

## 4. Owner-reserved matters

1. **D1 — ATTEMPT relationship:** genuinely unresolved. The Owner must eventually select or direct the relationship among the research execution ATTEMPT and artifact-production ATTEMPT identities, including the implications for pre-SPEC discovery artifacts, parent rules, status vocabulary and cardinality. R29 correctly does not choose.
2. **D2 — journal event schema:** not required to resolve the current documentary consistency question. It remains reserved for the later schema/implementation decision; the four R22-R1 event names remain PROPOSED.
3. **D3 — failed-checkpoint retry policy:** remains unspecified and is not decided by the idempotent same-event append rule.

No Owner decision is required to record the SQLite supersession or to align R20/R22-R1 wording at the documentary level.

## 5. Disposition and next work

R29 is accepted as **PASS WITH LIMITATIONS**. Its core mapping is accurate, and it correctly separates accepted facts, proposals and Owner-reserved decisions.

The only review correction is R29-R01: expand the proposed R16 addendum to include the SQLite-dependent statement in §6 Option C.

A bounded follow-up documentation task may carry out the append-only corrections:
- issue a separate correction note for R28-R01, covering both the report sentence and A3;
- append the R16 supersession addendum, including Option C;
- add a short R20/R22-R1 alignment note without changing the proposed status of the event vocabulary.

Do not edit historical reports or source contracts in place. Do not select the ATTEMPT relationship as part of this documentation task. Keep D1 visible as an Owner-reserved decision before any schema or implementation relies on one interpretation.

No code, schema, runtime, Lab or Production change is required or authorized by this review. NEXT_ACTIONS item 63 remains untouched.

