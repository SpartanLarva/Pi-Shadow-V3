# V3-RESEARCH-ARCH-001-R55 — F4 contract-to-source and status reconciliation

**Task ID:** V3-RESEARCH-ARCH-001-R55  
**Date issued:** 2026-12-28  
**Issued by:** ChatGPT  
**Priority:** P0  
**Execution branch:** task/V3-RESEARCH-ARCH-001-R55-f4-contract-source-reconciliation  
**Branch creation base:** `be8d60f1a9a73f224c10b49676268ae186d7a87f` (R54 reviewed task-branch HEAD). **Execution-start HEAD:** resolve and record the current R55 branch tip immediately before starting work.

## Objective

Reconcile the remaining R53/R54 F4 readiness findings against the current Owner-approved R50-C1 specification, R48 F4 source and retained R48/R51 evidence. Produce a source-backed disposition for each finding and identify any exact Owner decision required before further F4 implementation or behavioral verification.

This is an evidence/documentation task. It does not implement F4 or verify runtime behavior.

## Authoritative inputs

- Current Owner-approved specification under DL-058:
  reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md
  blob \`1f02e3888dd561fd379340296e2847f59d50dd1d\`.
- R48 SQL: sql/rss_transition_artifact_attempt.sql (current post-R54 blob \`73f06530ff1c1e6df21ed74e6ac63b5817bc4123\`).
- R48 offline tests: sql/test_rss_transition_artifact_attempt.py (current post-R54 blob \`fa24aab4405594386629ad897567bb2b1815d624\`).
- R48 report and independent review.
- R51 report and independent review (one disposable PostgreSQL 18.7 cluster; function creation evidence only; no F4 invocation).
- R53 readiness assessment: reviews/V3-RESEARCH-ARCH-001-R53-F4-IMPLEMENTATION-READINESS.md.
- R54 independent review: reviews/V3-RESEARCH-ARCH-001-R54-INDEPENDENT-REVIEW.md.

## Required findings to reconcile

1. **R53-F02 / R54-L02 — F4 implementation/status inventory.** Explain precisely what R48 source exists, what R51 CREATE evidence establishes, and what remains unverified. Do not equate function creation with invocation, behavior verification or complete-schema integration. The R50-C1 §12.A IB-05 text is a historical status snapshot; do not edit the DL-058-pinned specification blob or silently supersede it. Recommend an append-only status clarification in the existing state/report records.
2. **R54-L01 — SQL source-comment section traceability.** The current comment cites §7.4 and §§9.1–9.2 and DL-044–DL-053, but omits the dedicated DL-053 sections §7.4a, §9.2a and proposed creation order §10. Determine whether a comment-only clarification is appropriate. If yes, update only the leading SQL comment; preserve every executable byte.
3. **R54-L02 — historical NOT PARSED / NOT EXECUTED comment.** Reconcile the original R48 status statement with R51's reported successful function creation as \`rss_owner\` on one disposable PG 18.7 cluster. If changing the comment, clearly date/scope the R48 statement and distinguish R51 function creation from F4 invocation/runtime verification. Do not claim runtime behavior was tested.
4. **R53-F03 / R48-L04 — restore-barrier ordering.** Trace the exact contract clauses and R48 source order. Determine whether the text can be reconciled as a documentation clarification without changing the approved concurrency/serialization semantics. If not, present the exact competing interpretations and the smallest Owner decision needed. Do not choose or change semantics.
5. **R53-F04 / R48-L05 — D-2 \`is_current\` re-read.** Trace the approved projection, transition-history, trigger and deferred-constraint design text relevant to \`is_current\`. Determine whether R48's omission is a demonstrable defect, harmless under an existing invariant, or unresolved because the full schema is not implemented. Do not invent a predicate or infer behavior from absent DDL.
6. **R53-F05 — \`op_result\` payload.** Trace actual repository producers/consumers. Confirm which fields are contractually fixed and which remain an R48 implementation choice. Do not expand the API without demonstrated consumer need and Owner decision.
7. **R53-F06 — defensive integrity exceptions.** Map each R48 exception condition to the approved relationship, lock, uniqueness, FK, trigger or deferred-constraint invariants. Classify as impossible-by-contract, intentional integrity-fault handling, or not decidable from current design evidence. Do not convert exceptions to ordinary R1–R9 results.

## Allowed changes

- One append-only Channel B report.
- If justified by findings 2 or 3, comment-only edits to the leading comments in \`sql/rss_transition_artifact_attempt.sql\`.
- State-record updates are ChatGPT's responsibility after independent review; do not edit \`CURRENT_STATE.md\`, \`NEXT_ACTIONS.md\` or \`DECISION_LOG.md\`.
- No edit to the DL-058-pinned R50-C1 specification blob.
- No changes to executable SQL, function body, signature, result mapping, locks, predicates, exception behavior, Python tests/assertions, schema, role, grants or permissions.

## Restrictions

- No SQL parse/execute, database connection, PostgreSQL cluster, Lab, runtime service, guarded data, real registry, market data, deployment or Production activity.
- No sudo or privileged command. If unexpectedly required, stop and report the exact command and intended effect; do not execute or work around it.
- Do not create a new schema, migration, test fixture, parser, abstraction, registry, ledger or process.
- Do not alter Owner-approved semantics. If an interpretation requires an Owner decision, state the exact alternatives and stop short of choosing.
- Do not claim R51 independently observed by the reviewer; it is retained Claude-reported evidence with an independent repository/report review.
- Do not run or modify the R48 offline tests unless a concrete documentation/source-comment change makes the same existing test command useful; if run, report exact command and output. No new assertions.

## Acceptance criteria

1. Each of the seven findings above has a source-backed disposition: resolved by existing evidence, remains a bounded limitation, or requires a clearly framed Owner decision.
2. R48-L04 and R48-L05 are traced to exact clauses/source lines; no silent semantic change.
3. \`op_result\` and defensive exception classifications are supported by actual current repository evidence, not inference.
4. If SQL comments change, the complete executable SQL body is byte-for-byte identical; report before/after blob hashes and exact proof.
5. The R50-C1 blob pinned by DL-058 remains unchanged.
6. Complete diff contains only the permitted comment-only SQL change and one new report; no other source changes.
7. The report states all unavailable evidence explicitly and does not claim database/runtime tests.
8. Any unresolved Owner choice is presented as exact alternatives and the minimal question, without proceeding into R56.

## Expected deliverable

\`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R55-REPORT.md\`

The report must include the actual execution-start HEAD, changed paths, commit, evidence identities, exact clause/source references, findings table, comment-body identity proof if applicable, limitations, and the next safe action.

## Authorization boundary

This task is authorized as a bounded evidence/documentation reconciliation under DL-016. It is not F4 implementation or runtime verification. DL-058 approves the specification only. No Lab/DB/runtime authorization is granted. Any future PostgreSQL behavioral-verification task requires separate explicit Owner authorization; R49 and R51 authorizations have ended and cannot be reused.
