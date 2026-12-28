# V3-RESEARCH-ARCH-001-R55-C2 — DL-059 restore-barrier contract clarification

**Task ID:** V3-RESEARCH-ARCH-001-R55-C2  
**Date issued:** 2026-12-28  
**Issued by:** ChatGPT  
**Priority:** P1  
**Execution branch:** task/V3-RESEARCH-ARCH-001-R55-C2-dl059-restore-barrier-contract-clarification  
**Branch base:** 4d96a6023a28f5c9ef4c03b844c52788a5e2f371 (R55-C1-R1 independently reviewed and state-synchronized task tip).  
**Claude execution-start HEAD:** resolve the exact remote tip immediately before work and record it in Channel B. Do not overwrite or amend prior commits.

## Objective

Prepare one bounded, append-only/successor contract-documentation clarification that reconciles the contradictory restore-barrier timing statements in the DL-058-pinned R50-C1 specification with Owner-approved DL-059.

DL-059 selects alternative A for F4:
- F4's restore-barrier gate is a start-of-call check in D-1, before slot or attempt locks.
- If the barrier is open, R1 takes precedence, including for an unknown attempt ID.
- F4 performs no second barrier check under the slot lock.
- Before opening the barrier, application-writer admission must be stopped and every already-started writer transaction must be drained to commit or rollback.
- Application writers remain stopped until RECONCILIATION_CLOSED, then are re-enabled.
- The concrete mechanism that stops admission and proves the drain is NOT SELECTED and NOT VERIFIED.

The Owner-approved decision is recorded in DECISION_LOG.md as DL-059. This task documents that decision; it does not make a new architectural decision.

## Required source reading

Read and reconcile only:
- DECISION_LOG.md — exact DL-059 row and relevant DL-058 context.
- The DL-058-pinned R50-C1 specification at blob 1f02e3888dd561fd379340296e2847f59d50dd1d:
  - §6.6 (restore audit and procedural writer-stop control);
  - §7.4 (common prologue, P0);
  - §7.9a D-1 and the R1 result precedence;
  - §8.1 (restore-barrier concurrency row);
  - any immediately adjacent text required to preserve exact meaning.
- R55 report and R55 independent review §4.4.
- R55-C1-R1 independent review and NEXT_ACTIONS item 111.

Do not broaden into a review of unrelated F4 decisions or other writers.

## Scope

Create exactly one new successor/addendum document, proposed and not yet a replacement for the DL-058-pinned baseline, at:

reviews/V3-RESEARCH-ARCH-001-R50-C1-DL059-RESTORE-BARRIER-CLARIFICATION.md

The document must:
1. State its status prominently: PROPOSED SUCCESSOR CLARIFICATION — NOT YET APPROVED AS A REPLACEMENT FOR THE DL-058-PINNED BASELINE.
2. Identify DL-058 and the exact pinned baseline blob; preserve the original baseline unchanged.
3. Quote or precisely identify the conflicting statements in §6.6 and §8.1 and the governing D-1/common-prologue wording in §7.4 and §7.9a.
4. State the Owner-approved F4 rule exactly as DL-059, including R1 precedence, no second check under slot lock, and start-of-call position before locks.
5. Specify the operational sequence:
   a. stop admission of new application-writer operations;
   b. wait until every already-started application-writer transaction has committed or rolled back;
   c. only then open the restore barrier;
   d. keep application writers stopped throughout restore/reconciliation;
   e. after RECONCILIATION_CLOSED, re-enable application writers.
6. Explain that this sequence is procedural and outside the database barrier check itself. Do not claim that rss.barrier_open(), a slot lock, or a second read provides writer-drain serialization.
7. Mark the concrete admission-stop/drain/re-enable mechanism, observability, timeout/failure handling and operational enforcement as NOT SELECTED / NOT VERIFIED. Do not invent a service manager, queue control, lock protocol, maintenance switch, deployment process or automation.
8. Preserve the F4 lock order (slot then attempt), R1–R9 taxonomy, D-1–D-9 sequence and all other accepted decisions.
9. Keep DL-059 narrowly scoped to F4's ordering decision. Do not create a new decision about other writer functions. Explain that this clarification does not extend or alter DL-059 for F1–F3/F5/F6/F7/F8 or research-lifecycle writers; their existing contract provisions remain as-is and any further reconciliation requires separate evidence/decision.
10. Explicitly distinguish:
   - the common prologue's existing §7.4 pre-lock check;
   - DL-059's explicit Owner decision for F4;
   - the erroneous contrary “under the slot lock / every function” statements in §§6.6 and 8.1 as they purport to describe F4.
   Do not infer a new ordering decision for other writers merely from this F4-specific addendum.
11. Include a precise proposed replacement text for the relevant §6.6 and §8.1 passages, plus a short compatibility note for §7.4 / §7.9a. Make it clear these are proposed text, not yet merged into the pinned baseline.
12. Include a traceability table mapping each clarification back to DL-059 and the exact source section.

## Restrictions

- Do not modify the DL-058-pinned R50-C1 specification or its blob.
- Do not modify DECISION_LOG.md, CURRENT_STATE.md, NEXT_ACTIONS.md, SQL, tests, schemas, task/report/review files or any other existing file.
- Do not change any executable SQL, database behavior, locks, predicates, result codes or writer implementation.
- No SQL parse/execute, PostgreSQL, DB, Lab, runtime, sudo, deployment or Production activity.
- No automation, new operational mechanism or implementation proposal beyond explicitly marking the mechanism as unselected/unverified.
- No generalization of DL-059 to writers other than F4.
- Do not call the draft Owner-approved merely because DL-059 is Owner-accepted. DL-059 is accepted; the exact successor document text remains proposed pending independent review and any required Owner acceptance.

## Expected deliverables

1. Exactly one new proposed successor clarification document at the path above.
2. One new Channel B report:
   handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R55-C2-REPORT.md
3. No other paths in Claude's task delta.

## Acceptance criteria

- The document accurately and narrowly reflects DL-059.
- The §6.6/§8.1 contradiction as it applies to F4 is resolved in the proposed text without changing the pinned baseline.
- §7.4 and §7.9a D-1 remain consistent and unchanged in meaning.
- F4's R1 precedence, pre-lock timing, no-second-check rule, and slot→attempt lock order are explicit.
- The full stop-admission → drain → open barrier → keep stopped through RECONCILIATION_CLOSED → re-enable sequence is present.
- The concrete operational mechanism and its enforcement are explicitly NOT SELECTED / NOT VERIFIED.
- No new decision is made for other writers.
- The exact DL-058-pinned baseline blob is independently fetched and confirmed unchanged.
- Complete task compare from execution-start HEAD contains exactly the one new document and one report.
- Full staged diff is read before each commit; privacy/publication check results are recorded exactly; no silent hook pass is claimed.
- Channel B report states exact execution-start HEAD, code/document commit, report commit, paths, checks actually run and not run, deviations and remaining risks.

## Authorization boundary

This is bounded contract-documentation work authorized by DL-059 and DL-016. It authorizes preparation of a proposed successor clarification only. It does not approve the document as a replacement, alter the accepted baseline, authorize implementation, or authorize SQL/DB/Lab/runtime/Production activity.
