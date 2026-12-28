# V3-RESEARCH-ARCH-001-R55 — Independent review

**Review date:** 2026-12-28  
**Reviewed task branch:** task/V3-RESEARCH-ARCH-001-R55-f4-contract-source-reconciliation  
**Execution-start HEAD:** 059e6f780aa175d7dfc62ea76a4c4cc08e6dc87e  
**Code commit:** e09893d8a739dbd7010d8e0320328613fe1122f0  
**Report commit / reviewed task HEAD:** 0f8286c7c4cf8301b6ed6c07bf34e989b136e185  
**Verdict:** **PASS WITH LIMITATIONS** — R55 completes the authorized evidence/documentation reconciliation and correctly identifies the restore-barrier question that requires the Owner. The executable F4 body is byte-for-byte identical, the change is limited to leading SQL comments plus the report, and the R49/R51 evidence is correctly attributed as reported evidence rather than reviewer-run evidence. Two comment qualifications and one contract-conformance qualification should be carried into the next bounded documentation/source decision; none authorizes a behavior change in this task.

## 1. Scope and repository topology

Reviewed:
- R55 Channel A task and complete Channel B report;
- complete R55 code commit patch and report commit metadata;
- before/after R48 SQL source fetched at the exact execution-start HEAD and R55 task tip;
- current DL-058-pinned R50-C1 specification;
- complete R49 report and R49 independent review;
- R51 report and R51 independent review;
- R53 readiness assessment and R54 independent review.

GitHub comparison from execution-start HEAD 059e6f780aa175d7dfc62ea76a4c4cc08e6dc87e to task tip 0f8286c7c4cf8301b6ed6c07bf34e989b136e185 reports **2 commits ahead, 0 behind**, exactly:
- modified sql/rss_transition_artifact_attempt.sql;
- added handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R55-REPORT.md.

Code commit e09893d8a739dbd7010d8e0320328613fe1122f0 has the stated execution-start HEAD as its parent. Report commit 0f8286c7c4cf8301b6ed6c07bf34e989b136e185 follows it. The R50-C1 specification remains blob 1f02e3888dd561fd379340296e2847f59d50dd1d.

## 2. Source verification

The SQL blob changes from 73f06530ff1c1e6df21ed74e6ac63b5817bc4123 to 12b193169ea1f2f18292cf64cbeb1372e73d4aab.

I fetched both versions and compared the complete substring from CREATE OR REPLACE FUNCTION through the end of the file.

**Result: exact string equality — PASS.** Both executable bodies are 6,078 bytes. This independently confirms that the function signature, attributes, PL/pgSQL statements, predicates, locks, return mapping and exception behavior were not changed.

The commit patch modifies only the leading SQL comments. The report is the only other added path. No test, schema, decision, specification or state file was changed by Claude's R55 task delta.

Claude reports that the existing offline command was run once after the comment edit and returned 19 passed, exit 0. I did not rerun pytest; this remains Claude-reported evidence. The test file was not changed.

## 3. R49 evidence: correction to R53-F07, with strict limits

The R55 report correctly identifies an important omission in R53-F07. R49 did more than create F4: its report says the unchanged R48 function was executed on one disposable PostgreSQL 18.7 cluster, READ COMMITTED, using a reduced test fixture. It reports:
- the R1–R9 behavioral matrix plus rows 11a, 11b, 15a and 18a;
- 88/88 checks in the final harness run;
- separate-session lock waits and overlapping-call outcomes;
- candidate projection/transition/deferred-current guards;
- two negative-control mutations;
- 19 unchanged offline tests.

The R49 independent review verdict is **PASS WITH LIMITATIONS**, but explicitly says it did not access Lab, recreate the cluster, rerun SQL or independently observe the 88-check run. It accepts the execution as credible and internally consistent with the retained fixture/harness, not reproducible raw evidence. The report itself says raw terminal output and harness JSON were deleted with the scratch directory.

**Critical scope qualification:** R49's fixture was derived from the predecessor R47-C2 specification, before R50-C1/DL-058. It omitted artifact_slot_event and check_slot_state, omitted F1–F3/F5 and other writers, and directly seeded some slot/attempt states. R50-C1 §7.4a itself records R49 as bounded fixture evidence. Therefore:
- R53's unqualified statement “no F4 runtime behavior evidence exists” is inaccurate and should be corrected append-only;
- the accurate status is that **reported, independently reviewed-with-limitations fixture-level F4 execution evidence exists from R49**, while complete-schema integration, F5/other-writer interaction, production role layout, other PostgreSQL versions and other isolation levels remain unverified;
- R49 is not proof that the full current R50-C1 design or complete schema was executed.

R51 is separate: its report and independent review establish only reported DL-053 installation-sequence evidence and successful creation of F4 as rss_owner on one disposable PG 18.7 cluster. R51 did not invoke F4 or rerun the R49 behavior matrix. The R55 report keeps this distinction.

## 4. Findings review

### R55-F1 — status inventory

**Accepted with qualification.** R55 correctly identifies R53-F07 as incomplete and recommends append-only state clarification without editing the DL-058-pinned specification. The update must preserve the R49 predecessor-fixture qualification above and distinguish R49 behavior execution from R51 function creation. Do not rewrite §12.A IB-05/IB-18 in the approved specification.

### R55-F2/F3 — SQL comment traceability and historical status

**Substantively correct, but a small comment correction remains.**

The new comment appropriately:
- adds §§7.4a, 9.2a and §10;
- dates and scopes the original R48 NOT PARSED / NOT EXECUTED statement as historical;
- distinguishes R49's reported fixture execution from R51's reported creation-only result;
- states that the evidence was not rerun here.

Two qualifications:
1. The R49 fixture was derived from the predecessor R47-C2 design. The comment should say so explicitly, to avoid implying that R49 executed the entire current R50-C1 specification or DL-058 design.
2. The R51 report reference is malformed: the comment ends with ...-R51-REPORT.md, which is not a repository path. The exact path is handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R51-REPORT.md. The R49 path is exact.

These are comment-only corrections. They do not invalidate the body-identity result, but should be fixed in a narrowly scoped follow-up before relying on the SQL comment as complete traceability.

### R55-F4 — restore-barrier ordering

**Accepted; Owner decision required.**

The report accurately identifies the conflict:
- §7.4 P0 / §7.9a D-1 place the initial barrier check before D-2 locks;
- §6.6 and §8.1 describe every writer checking under the slot lock;
- R48 performs the barrier check before acquiring the slot lock;
- R49's barrier matrix cases ran inside rolled-back transactions and did not test a barrier opened while F4 waits for the slot lock.

The three alternatives are useful and correctly left undecided. One additional technical qualification: the contract's barrier_open() is a STABLE SQL function using a plain EXISTS query over barrier/event rows; it does not itself acquire a row lock. Therefore a second read while holding the slot lock (option C) is not, by itself, an atomic lock-based serialization with the barrier-opening transaction. It changes the observation point and may narrow a race window, but must not be described as a full serialization guarantee absent an explicit shared-lock protocol or the procedural writer-stop control.

The Owner question is genuinely reserved. Do not change D-1–D-9, the matrix, R48 executable code or the barrier semantics before the Owner selects the intended contract.

### R55-F5 — D-2 is_current re-read

**Accepted as a bounded issue, but the report's “harmless” conclusion needs precision.**

The contract's D-2(c) explicitly says to re-read is_current; R48 does not select it. The deferred check_attempt_current_flag candidate trigger makes the value derivable from latest history in a committed state, and R49 reports exercising that trigger in the reduced fixture. This supports the conclusion that the omitted read is not shown to cause an observable behavior defect under that invariant.

However, this is still a literal source-to-contract conformance deviation: the approved sequence names the read, and the source omits it. The invariant is candidate design and has not been integrated into a complete schema. Record it as **behaviorally redundant under the candidate deferred invariant, but a textual D-2(c) conformance gap pending Owner-approved disposition**. A future task must either add the read-only projection fetch to the source under an authorized scope or obtain an Owner-approved contract clarification. Do not silently call the approved requirement optional.

### R55-F6 — op_result

**Accepted.** The report distinguishes the six-field composite type from the per-function result contract. F4's R1–R9 result_code values are fixed; the population of the other fields remains an R48 implementation choice. The current repository search shows no production caller/consumer; the R49 harness reads only the result code and attempt id. No API expansion is justified.

### R55-F7 — defensive integrity exceptions

**Accepted with design-evidence limitation.** The four exception branches are mapped to the FK, no-delete/no-truncate triggers, projection guard and history/projection deferred check. The report correctly does not convert them to R1–R9 results and says R49 did not exercise these exception paths. “Impossible-by-contract” remains conditional on the candidate guards/triggers being installed as designed; the full schema is not implemented or verified.

## 5. Final assessment

**R55: PASS WITH LIMITATIONS.** All seven requested findings have a disposition, the barrier ambiguity is correctly reserved for the Owner, and the one source change is comment-only with independently confirmed executable-body identity.

Carry forward:
- correct the malformed R51 report path and explicitly identify R49's R47-C2 predecessor fixture in the SQL comment;
- append an accurate status update that R49 supplies bounded reported fixture-level behavior evidence and R51 supplies creation-only evidence;
- retain the D-2(c) is_current omission as a contract-conformance gap, even if redundant under the candidate deferred invariant;
- obtain the Owner's choice on restore-barrier semantics before any semantic or source change.

No SQL execution, Lab, database, runtime, rollout or Production activity is authorized by this review.
