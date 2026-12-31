# V3-RESEARCH-ARCH-001-R65 — D3-P-A F2/F3 contract traceability and closure

**Task ID:** V3-RESEARCH-ARCH-001-R65  
**Date issued:** 2026-12-31  
**Issued by:** ChatGPT (architectural integrator)  
**Priority:** P0  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R65-f2-f3-contract-traceability`  
**Base:** latest tip of `decision/R64-D2-D3-writer-contract-proposals` after DL-072 and this Channel A task are published.

## Objective

Produce a complete, source-traced, implementation-ready successor contract for the initial-profile F2 `rss.register_generation` and F3 `rss.finalize_generation` writers. Close the gaps explicitly left open in R64 §3 without changing the accepted D3-P-A direction or inventing unsupported schema/API behavior. This is a documentation/evidence task only.

## Authority and required reading

1. **DL-072** is the Owner-approved D2/D3 decision. Preserve it exactly; do not reopen or silently alter the accepted semantics.
2. **R64 proposal §2–§3** is the accepted contract direction, including `rss-json-utf8-v1`, the trusted canonicalizer boundary, F2/F3 signatures, lock order, replay, parent lineage, publication and conflict behavior.
3. Read the relevant accepted decisions: DL-034 (R18 logical artifact contract), DL-036 (R20 publication/recovery), DL-044 (no initial-profile replacement/supersession), DL-063–DL-070 (writer barrier/error/F1 API rules). Use the exact DECISION_LOG entries.
4. Read the actual F1 SQL and its focused tests, the R63-C1 report and independent review, plus the exact F4/F5/F6 SQL/contracts only where F2/F3 interaction requires them. Trace actual callers, producers and consumers; do not infer them from R43.
5. R43 is **reference-only**. It is not accepted DDL or implementation authority. Where R43 conflicts with DL-072 or accepted decisions, the accepted decisions govern.

## Scope

Deliver a normative successor contract for F2 and F3 covering:

- Exact public signatures and argument/domain types, preserving the R64 proposal unless direct source/decision evidence demonstrates a conflict; report any conflict rather than silently changing the signature.
- Complete result-code taxonomy and exact `rss.op_result` field mapping for every result.
- Complete SQLSTATE matrix, applying DL-063–DL-066 precisely: P0 barrier precedence; named invocation-only invalid arguments (22023); persisted-entity/history integrity violations (class 23); ordinary business outcomes; no generic exception conversion.
- Exact validation and check order, lock order, row re-read/relationship checks, and concurrency behavior. Preserve slot → artifact attempt → generations in ascending ID order unless a proven PostgreSQL/contract conflict is surfaced for Owner decision.
- F2 parent generation ID ordinal mapping to immutable slot-parent rows; count/identity/digest checks; parent FINALIZED requirements; exact copied parent fields; missing/foreign entity classification.
- Artifact-kind format/completeness/scope/seam/payload metadata validation. Derive each allow-list and cross-field predicate from the actual accepted kind contract; if a required source is missing, mark the field NOT DECIDED and identify the exact Owner choice needed.
- R20 publication boundary: no payload I/O inside PostgreSQL; caller performs publication, durability and read-back before F2; state exactly what F2 can and cannot attest.
- R20 recovery lineage and `p_recovers_generation_id` rules, traced to the exact accepted R20 clauses and actual source/schema evidence. Do not invent a “most recent unresolved quarantine” query if the accepted evidence does not define it.
- F2 one-generation-per-artifact-attempt identity and DL-072 exact replay rule: byte/field-exact repeat of the immutable request returns the already registered generation without a second write; any different request returns `REJECTED_GENERATION_ALREADY_REGISTERED` with no mutation. Define the exact compared fields and explain where they are persisted/derivable. If current persistence cannot support the accepted behavior without a schema change, stop and present the precise gap; do not design a new table/column/index.
- F2 different content digest for an existing artifact key: exact F5 call/arguments, transaction behavior, preserved evidence, attempt closure and conflict-hold result fields; same-digest registration behavior.
- F3 first finalization, same-digest reuse, different-digest conflict hold, exact finalized replay, candidate preservation, unique-constraint race and rollback behavior.
- Exact interaction with F1, F4, F5 and F6; do not change their accepted contracts or duplicate their authority.
- A producer/caller/consumer traceability matrix with repository path + symbol/function + evidence line/section for each identity, argument and transition.
- A complete positive, negative, idempotency, no-write and two-session concurrency case matrix.

## Restrictions

- Documentation/evidence only. **No code or SQL edits, no DDL, no SQL parse/execute, no PostgreSQL connection, no Lab/runtime, no tests or mutation runs.**
- No real, market or guarded data reads; no loader-root/configuration changes; no registry/broker wiring.
- No new schema objects, tables, columns, indexes, roles, grants, helper writers, registries or persistence mechanisms.
- No Production code/configuration, deployment, rollout or Production-affecting actions.
- Preserve all historical files and evidence; use append-only successor documents and never overwrite Channel B reports.
- Do not infer unsupported facts. Mark unresolved items NOT DECIDED / NOT VERIFIED and list the exact evidence or Owner decision required.

## Deliverables

1. One append-only successor contract under `reviews/` with complete F2/F3 normative clauses, exact signatures, result/SQLSTATE matrices, check/lock order and case matrix.
2. One Channel B report under `handoffs/claude_to_chatgpt/` using the repository report template, with task start HEAD, commit(s), changed paths, reproducible source-search commands/counts, evidence references, deviations and remaining risks.
3. No edits to `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ChatGPT will independently review and synchronize state.

## Acceptance criteria

- Every normative rule is traceable to DL-072, an earlier accepted decision, or direct current source evidence.
- No rule is silently attributed to R43 where R43 is reference-only.
- F2/F3 signatures, result fields, SQLSTATE mapping, validation/lock order, replay/no-write semantics and concurrency outcomes are complete and internally consistent.
- The F2 exact replay rule is either proven implementable from current persisted state or blocked with a precise, evidence-backed schema/persistence gap; no new mechanism is invented.
- R20 recovery and artifact-kind metadata predicates are source-traced or explicitly left NOT DECIDED.
- F1/F4/F5/F6 integration preserves their accepted contracts and all existing safety invariants.
- No prohibited execution or out-of-scope change occurs.
- ChatGPT independently reviews the complete diff and successor contract before item 134 can be closed or any F2/F3 implementation task is issued.
