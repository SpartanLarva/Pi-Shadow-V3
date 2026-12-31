# R65-R1 independent review — F2/F3 successor contract revision 2

**Review branch:** `review/V3-RESEARCH-ARCH-001-R65-R1-independent-review`  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R65-R1-owner-decisions-and-atomicity-correction`  
**Reviewed HEAD:** `bb9c4dc533666becab1b48094e24c2474b41d49a`  
**Base:** `4bc17cd6c624141d0b48aa94b601d52f831cf676`  
**Verdict:** **BLOCKED — REVISION REQUIRED; ONE OWNER CLARIFICATION PENDING**  
**Scope:** independent source/contract/documentation review only. No repository code, SQL, database, Lab or runtime execution.

## 1. Recovery receipt

- Repository: `SpartanLarva/Pi-Shadow-V3`
- Ref reviewed: R65-R1 task branch at `bb9c4dc533666becab1b48094e24c2474b41d49a`
- Active task: independent review of R65-R1.
- Next concrete action: issue a narrow R65-R2 documentation correction for the DL-059 barrier/drain contradiction and obtain the Owner's exact O-1 reference-selection clarification.
- Material blockers: F2-D-03 currently describes a barrier interleaving prohibited by the accepted DL-059 drain protocol; O-1's deterministic reference set is not fully explicit.

## 2. Change-set and provenance verification

GitHub compare from `4bc17cd6c624141d0b48aa94b601d52f831cf676` to `bb9c4dc533666becab1b48094e24c2474b41d49a` confirms **1 commit ahead, 0 behind**, exactly four changed paths:
- `DECISION_LOG.md`: modified, +1 line;
- `CURRENT_STATE.md`: modified, +9 lines;
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R65-R1-REPORT.md`: added, 107 lines;
- `reviews/V3-RESEARCH-ARCH-001-R65-R1-F2-F3-SUCCESSOR-CONTRACT-2.md`: added, 605 lines.

No `NEXT_ACTIONS.md` change is present. No deletion or unrelated source change is present.

The original R65 contract is byte-identical across its original task branch and R65-R1 (`daac59d49493b1210ddf1f744f31e59c2dde41f1`). DL-073 is appended as one row; DL-072 and earlier decision rows are preserved. CURRENT_STATE §20EF is append-only. The report accurately discloses the NEXT_ACTIONS omission and the pre-commit LINK001 block; no hook bypass is claimed.

## 3. Positive findings

### R65-IR-01 core correction

The successor no longer maps F5's returned `REJECTED_RESTORE_BARRIER` to SQLSTATE 23000/22023. It places the F2 candidate generation, DRAFT transition, parent rows and nested F5 call inside one rollback boundary. The exact barrier result is converted to a private sentinel exception caught by a narrowly scoped exact-SQLSTATE handler; F2 then returns `REJECTED_RESTORE_BARRIER` as an ordinary result. Other exceptions propagate unchanged. No `WHEN OTHERS` handler is proposed.

The central PostgreSQL mechanism is supported by the official PostgreSQL 18 PL/pgSQL documentation: an `EXCEPTION` block rolls back persistent database changes made inside that block when the error is caught, while PL/pgSQL local variables retain their values. See §41.6.8, especially lines 497–509: https://www.postgresql.org/docs/18/plpgsql-control-structures.html . This independently verifies the generic subtransaction/rollback premise that the report left marked NOT VERIFIED. It does **not** verify an eventual F2 implementation, exact sentinel uniqueness, deferred-trigger behavior in this schema, or actual runtime/concurrency behavior.

### F5 source and result path

The actual `sql/rss_open_conflict.sql` source confirms:
- F5's P0 barrier check is its first statement and returns `REJECTED_RESTORE_BARRIER` before locks/writes;
- on an ordinary first-hold path it inserts the incident, ENTERED event, updates the slot projection and closes the optional attempt;
- it returns `CONFLICT_HOLD` on success;
- its other contract-defined failures are raised, not ordinary result codes.

F2's held slot lock and OPEN-slot check make F5's active-hold reuse branch unreachable in the intended F2 path. The stated F5 arguments satisfy its reason/generation-id pairing.

### O-2 evidence disposition

The report and successor correctly leave format validation **BLOCKED**. The repository has no identified trusted publication adapter/caller and no authoritative per-kind format-id/version source. The existing `artifact_kind_contract` source lacks these fields and its observed population sites are test fixtures. No unvalidated caller assertion is promoted to trusted evidence; no new registry/schema is invented.

### Remaining Owner choices

O-3–O-8 and F2/F3 `rss.op_result` field mapping remain explicitly Owner-pending. The successor does not silently adopt the review recommendations as decisions. This is correct.

## 4. Blocking finding R65-R1-IR-01 — F2-D-03 contradicts DL-059 drain protocol

**Severity:** HIGH — contract consistency / testability  
**Locations:** successor §§13.2 and 15.1 case F2-D-03; DL-059 in `DECISION_LOG.md`; common P0 rule DL-063.

DL-059 requires admission of new application-writer operations to stop, every already-started writer transaction to finish (commit or rollback), and only then the restore barrier to open. DL-063 applies P0-before-lock to F1–F8. F2 is one of these writers.

Therefore, in a compliant restore operation, once F2 has passed its P0 and started its transaction, the restore barrier cannot be opened and committed before that F2 transaction finishes. The described schedule — “barrier opened after F2's P0 and before the nested F5 P0” — is not a valid concurrent schedule under the accepted DL-059 operational precondition. A nested F5 barrier refusal is therefore a defensive fail-safe against violation/failure of the drain protocol, not an ordinary reachable concurrency race under the accepted protocol.

The atomic rollback protection itself remains sound and worth retaining. Correct the contract to:
1. preserve the defensive rollback rule if nested F5 nevertheless returns the barrier refusal;
2. state that F2-D-03 is an injected/faulted barrier-state test that deliberately violates or bypasses the DL-059 drain precondition, not a compliant two-session restore schedule;
3. keep the DL-059 writer-drain procedure as the normal guarantee preventing this interleaving;
4. avoid describing a restore-operation commit visible to F5 while F2 remains in flight as an allowed schedule;
5. do not weaken or modify DL-059/DL-063.

The report's suggestion of a controlled two-session schedule is insufficient unless it explains that the schedule is intentionally outside the accepted drain protocol. A test must not normalize an invalid restore sequence as supported operation.

## 5. Owner clarification O-1 — deterministic reference candidate set

DL-073 decides Option B and says the deterministic reference is selected by the smallest `artifact_generation_id`. The successor interprets this as the smallest id **among the generations whose digest differs from the candidate**.

That is a reasonable and evidence-oriented interpretation: the F5 incident's reference id then points to a generation that actually demonstrates the mismatch. But the Owner decision does not explicitly state the candidate set for the minimum. The alternative literal reading is the smallest id among *all* other generations, even if that generation has the same digest as the candidate while a later generation differs.

Example: existing generations `g1=A`, `g2=B`, candidate `A`. Option B requires a hold because `g2` differs. Does the incident reference:
- **A (recommended):** `g2`, the smallest id among the differing generations; or
- **B:** `g1`, the smallest id among all prior generations, even though its digest equals the candidate?

This affects the immutable incident evidence reference, not whether a hold occurs. Do not silently convert the successor's reading into an Owner decision. Obtain the Owner's clarification and record it append-only if it changes/clarifies DL-073.

## 6. Minor consistency issue

§11.2 defines R only from generations whose digest differs from the candidate. F2-15 enters the conflict path whenever R exists. §11.1 nevertheless retains an “if digests are equal, continue as ordinary registration” branch. Under the §11.2 definition that branch is unreachable. Remove it or rewrite §11.1 so the reference-set predicate and conflict decision are expressed once and consistently. This is editorial but should be corrected with R65-R1-IR-01.

## 7. Other limits and status

- O-2 format validation remains blocked until both the trusted adapter/caller and the authoritative kind-contract source are positively identified.
- O-3–O-8 and F2/F3 result-field mapping remain Owner-pending.
- The PL/pgSQL exception-block rollback premise is documentation-verified for PostgreSQL 18; F2/F5 runtime behavior, lock/deferred-trigger effects and sentinel uniqueness remain NOT VERIFIED.
- No tests, SQL parse, PostgreSQL, Lab, runtime or data access were performed in R65-R1 or this review.
- NEXT_ACTIONS item 135 remains stale at this task tip: it still says WAITING FOR OWNER. The Channel B report contains the exact intended status update, but it has not been committed because of the reported LINK001 hook block. Do not claim state synchronization is complete.
- No F2/F3 implementation, DDL, database/Lab, real-data, loader, registry/broker, rollout or Production authorization is granted.

## 8. Required next action

Issue R65-R2 as a documentation-only correction of §4/F2-13…F2-15, §11.1–11.2, §13.2 and F2-D-03:
- retain the defensive F2/F5 rollback boundary;
- reconcile the stated barrier interleaving with DL-059/DL-063;
- remove the unreachable equal-digest branch;
- incorporate the Owner's explicit O-1 reference-selection answer;
- preserve O-2 as BLOCKED and O-3–O-8/field mapping as pending;
- update CURRENT_STATE and NEXT_ACTIONS only when the hook issue is safely resolved; do not bypass the hook or repair unrelated links without a separate bounded scope.

**No implementation-ready acceptance.** R65-R1 has corrected the original R65-IR-01 classification at the contract level, but the successor requires the above correction and Owner clarification before it can pass independent review.
