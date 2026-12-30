# V3-RESEARCH-ARCH-001-R59-C1 — Independent review

**Review status: PASS WITH LIMITATIONS — OWNER DECISIONS REQUIRED BEFORE COMPOSITE CONTRACT ACCEPTANCE**

**Reviewed task tip:** `f44d232ab65b7e429b72456e56c01d7e699e4635`  
**Execution-start HEAD:** `3ce74cb0b1983ab1c331125102a98cdc174ee5fe`  
**Compare:** 2 commits ahead, 0 behind; exactly three added files and no modified/deleted files.

## 1. Scope and changed paths

The task delta adds exactly:

- `reviews/V3-RESEARCH-ARCH-001-R59-C1-DL064-WRITER-ERROR-TAXONOMY-CLARIFICATION.md` — blob `7d629617d92658e03436d74714ee498842184ea7`.
- `sql/test_rss_open_conflict_c1.py` — blob `91c56d9c3592d5ada995c52fce15163356bea7fd`.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R59-C1-REPORT.md` — blob `5839f54a9ebf4d2362019db003f9315998e6cc55`.

The F5 SQL source remains blob `91b5a4f3ec0cd9536b3eb296f7d7136cfe05d5f7`; no executable source, schema, role, grant, F4 source/test, decision log or existing evidence was changed. No Lab run was performed. Given that no SQL source changed, not repeating PostgreSQL runtime tests is a defensible scope decision; the runtime evidence remains inherited from R59 and is not independently reproduced by this review.

## 2. Findings

### R59-C1-R01 — DL-064 implementation and clarification are internally consistent, with one Owner-reserved interpretation

**PASS WITH LIMITATION.**

The proposed §7.4 item 4 replacement separates:
- ordinary business outcomes returned through `rss.op_result`;
- contract-named malformed/unsupported invocation arguments that may raise `22023`;
- persisted-data integrity violations that raise class-23 SQLSTATEs.

It preserves P0 barrier precedence before argument validation, locks and writes; it disallows catch-all exception conversion and relabelling unrelated SQL errors. The F5 table correctly identifies the three argument-validation RAISE statements as `invalid_parameter_value` and the five explicit persisted-state RAISE statements as `integrity_constraint_violation`. The source already conforms to the three 22023 cases; no code change was necessary.

The clarification narrows “invalid invocation argument” to cases whose invalidity follows from invocation arguments alone, and treats a refusal dependent on persisted state as a business outcome. This is a plausible, coherent interpretation of DL-064, but the Owner's A2 acceptance did not explicitly state that exact boundary. The document labels it as a proposed reading rather than an accepted quotation. Do not silently promote this sentence to normative accepted text without Owner acceptance.

### R59-C1-R02 — Missing/foreign persisted entities remain materially unclassified (R59-C1-O01)

**OWNER DECISION REQUIRED.**

F5 currently raises SQLSTATE `23000` for:
1. a slot key that has no persisted slot;
2. a requested attempt-to-close ID that has no persisted attempt;
3. an attempt-to-close ID belonging to a different slot.

The F5 contract §7.9 says to lock the slot and, when an attempt ID is supplied, close that attempt if eligible; it does not explicitly define the three missing/foreign-entity cases. DL-064 only assigns class 23 to persisted-data integrity violations where the writer contract defines the integrity violation. Therefore the source's current class-23 behavior is plausible but not yet contract-grounded.

This is material: changing these cases to ordinary business outcomes would require an existing result code or a separately approved taxonomy change; classifying them as invalid invocation arguments would conflict with the proposed arguments-alone boundary because the outcome depends on persisted state. The clarification correctly preserves current source behavior and marks the issue OPEN instead of inventing semantics.

**Recommended Owner choice:** explicitly classify all three as persisted-entity integrity violations and retain class-23 exceptions. A nonexistent slot or close-attempt, or an attempt owned by another slot, is a failed persisted-entity/ownership precondition for this writer rather than an ordinary conflict outcome. This recommendation requires the Owner's explicit acceptance and an append-only clarification to §7.9 / the F5 exception table. If the Owner rejects it, stop and define the alternative contract before changing code.

### R59-C1-R03 — Offline tests are focused source-level checks, not runtime verification

**PASS WITH LIMITATION.**

The new 14 tests check the expected eight explicit RAISE statements, the three 22023 classifications, five class-23 classifications, absence of catch-all handlers and numeric SQLSTATE literals, P0-before-validation/lock/write ordering, returned business outcomes, unchanged argument predicates, pinned blob identities, and the clarification's open-status markers.

The checks are source-text assertions; they do not parse or execute PL/pgSQL and cannot independently establish runtime SQLSTATE behavior. The report accurately says this. R59's earlier Lab run is cited as prior runtime observation, not as a new C1 run. The report's three test suites (18 + 14 + 19 = 51) and four mutation outcomes are implementer-reported; they were not independently rerun in this review.

### R59-C1-R04 — Pre-commit review criterion was not met

**PROCESS DEVIATION — NON-BLOCKING FOR SOURCE CORRECTNESS, MUST NOT BE MISREPORTED.**

The Channel B report states that only the staged stat and first 40 lines of the new test diff were displayed before commit; the remaining lines of the two new files were not displayed again. The full committed clarification and test files were subsequently fetched and inspected for this review. That later inspection does not retroactively satisfy the task's requirement to read the complete staged diff before commit. Preserve the deviation as reported; do not claim the pre-commit criterion passed.

## 3. R59-R02 remains separate and unresolved

The task preserved F5's existing active-hold validation order. It did not resolve whether active-hold detection precedes validation of new incident-only arguments. No approval of that order is inferred here. R59 remains unaccepted and must not be treated as a settled dependency until the Owner resolves R59-R02 and the remaining R59-C1-O01 classification.

## 4. Decision and next steps

R59-C1 has made the requested A2 contract clarification proposal and added focused offline tests without unnecessary source or Lab changes. The implementation is consistent for the three explicit invalid-argument paths. The clarification remains PROPOSED, not an accepted composite-contract successor.

Before acceptance:
1. Owner explicitly decides R59-C1-O01 (recommended: class-23 integrity exception for the three missing/foreign persisted-entity cases).
2. Owner accepts or rejects the proposed arguments-alone boundary for `22023`.
3. Separately, Owner decides R59-R02 (active-hold precedence). This is not answered by DL-064 or this review.

No SQL/Lab/runtime rerun is required merely to settle these documentation questions. If a later decision requires executable behavior changes, issue a separate scoped task and test them.

## 5. Final verdict

**PASS WITH LIMITATIONS — OWNER DECISIONS REQUIRED BEFORE COMPOSITE CONTRACT ACCEPTANCE.**

No defect was found in the existing three 22023 source paths or the focused source-level test logic. The remaining blockers are explicit contract decisions, not a demonstrated runtime defect. Preserve all original R59 and R59-C1 artifacts and evidence.
