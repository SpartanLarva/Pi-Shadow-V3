# V3-RESEARCH-ARCH-001-R41 — Independent review

**Review status:** FAIL — REVISION REQUIRED  
**Review date:** 2026-12-25  
**Reviewed task commit:** 8a2dfd352202452d8a8dd9b068372a8f3e5b6c42  
**Execution-start HEAD:** d7682c7f294227fb0d1722f3d462b03d3ae0599a  
**Review branch:** review/V3-RESEARCH-ARCH-001-R41-independent-review

## 1. Executive result

R41 corrects the substantive R40 requester-replay defect. F1R now validates the current research requester (existence, CREATED/RUNNING state and SPEC compatibility) at step 6 before the idempotency lookup at step 7. The requester remains excluded from the six-frame ROR identity, terminal requesters are rejected, valid different requesters may replay without mutating the immutable idempotency row, and the first accepted requester is explicitly identified. The slot identity-conflict write is deferred to step 6b, after requester validation. The eleven-case matrix covers the required cases and the UUID frame is now specified as 16 network-order octets with a hand-worked example.

One current, non-historical summary still contradicts that corrected algorithm: the F5 caller list says F1R invokes F5 at step 3, even though R41 moved that F5 call to step 6b. The transaction-boundary summary also omits requester validation and still describes ROR/idempotency as the first F1R work after the slot lock. These are not merely stale historical notes: they are current design summaries and could lead a later implementer to reintroduce the exact pre-validation conflict-hold path R41 was intended to remove.

**Verdict: FAIL — REVISION REQUIRED**, limited to a small append-only consistency correction. No new architecture decision or database activity is needed.

## 2. Independently verified repository facts

- Repository: SpartanLarva/Pi-Shadow-V3.
- R41 task branch HEAD is exactly 8a2dfd352202452d8a8dd9b068372a8f3e5b6c42.
- Compare from execution-start HEAD d7682c7f294227fb0d1722f3d462b03d3ae0599a reports one commit ahead, zero behind, and exactly two added files:
  - reviews/V3-RESEARCH-ARCH-001-R41-POSTGRES-DDL-REQUESTER-REPLAY-CORRECTED-DRAFT.md
  - handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R41-REPORT.md
- R41 draft is PROPOSED — NOT APPROVED; NOT EXECUTED.
- main remains 44d82124b77f7e29da50e5b936c2f664dfe47c6e.
- development/v3-build remains 53e63f9bfcfd5bea0061885a1238e953abba37ad.
- The complete R40 and R41 drafts were compared. The 1,875-line R41 deliverable carries the R40 design forward; the changed hunks are confined to R41 metadata/change maps, UUID frame specification, requester validation/idempotency order, the case matrix and field trace, dependent summaries, P-37/IB-17, and the R41 static-review section. No unrelated schema redesign was observed.
- SQL parsing/execution, PostgreSQL, Lab, runtime and Production remain NOT RUN. The report explicitly marks uuid_send NOT VERIFIED. Implementer-reported privacy scan and hook results were not independently rerun.

## 3. Finding

### R41-R01 — MEDIUM: current F5 and transaction-boundary summaries retain the pre-R41 order

**Locations:**
- §7.0 F5 description, current draft line 1491: “Called inline by F1 (step 7), F1R (step 3), F2 (step 8) and F3 (step 3)”.
- §8 transaction-boundary table, current draft line 1614: “Reserve replacement | F1R | T1R ... slot lock, ROR build and idempotency lookup, target check, intent comparison ...”.

R41's actual F1R algorithm is clear:
- step 3 locks the slot and records (but does not act on) a canonical-byte mismatch;
- step 6 validates the requester;
- step 6b invokes F5 for IDENTITY_CONFLICT only after the requester passes;
- step 7 builds the ROR and performs idempotency lookup.

§14d correctly describes the new order, but §7.0 still says F1R calls F5 at step 3. §8 omits the requester validation and presents ROR/idempotency immediately after the slot lock. These current summaries conflict with the normative algorithm and with §14d. The report says the stale-reference search found only historical R40 references, but this §7.0 reference is not marked historical.

**Required correction:**
1. Change the F5 caller list to F1R step 6b (retain the other caller references unchanged).
2. Update the T1R transaction-boundary summary to include requester validation before ROR/idempotency and the conditional F5 identity-conflict action after requester validation. The summary must reflect the actual order: slot lock/identity comparison → requester validation → conditional F5 at 6b → ROR/idempotency at 7 → allow-list/target/current-attempt checks → attach or reserve.
3. Re-run a focused search for stale F1R step references and compare the current summaries with §7.5R and §14d. Do not rewrite historical R40 records; leave explicitly historical records unchanged.

## 4. Positive findings and accepted corrections

- **R40-R01:** resolved in the normative algorithm. Current requester existence/state/SPEC validation precedes any same-key replay, different-key attach or new attempt result. Invalid requesters receive no attempt ID, no fence and no write.
- Requester identity remains excluded from ROR; first-accepted-requester semantics are explicit; subsequent valid replay requesters do not mutate the idempotency row and no audit ledger is introduced.
- Terminal original requester replay is rejected consistently with F1. A currently valid requester can replay after F3R completion because idempotency lookup remains before target-state validation.
- The R41 `IDENTITY_CONFLICT` F5 write is correctly deferred to step 6b, so an invalid requester cannot open the hold. Missing slot is explicitly rejected without a write.
- The eleven cases in §7.5R.2 cover new reservation, active replay, post-completion replay, another valid requester, terminal/nonexistent/SPEC-mismatched requester, equal/unequal different-key attach, changed-field replay, and invalid requester with changed field.
- **R40-R02:** the frame contract now defines the UUID value as 16 RFC network-order octets; the hand-worked example and 4-byte length prefix are internally correct. The proposed `uuid_send` primitive remains explicitly NOT VERIFIED and IB-17 remains a blocker; this is accurately disclosed and is not a design-review failure.
- The six-frame ROR field set, intent columns/composite FK, NULL-safe CHECKs, no-grant status for F1R/F3R, F1 ordinary-caller rejection, F4 target-loss closure, append-only lineage, R20 §4.1 ordinary reuse and DL-040 single-parent invariant are preserved.
- P-19, P-26, P-29, P-33 and P-36 remain Owner-reserved. P-37 is marked proposal only, not an Owner decision.

## 5. Evidence and limitations

- The GitHub compare confirms exactly two added deliverables relative to the stated execution base; main and development/v3-build are unchanged.
- The commit message reports a staged-diff review, while the accompanying Owner evidence specifically confirms the two staged paths by name/status. The full content was independently reviewed here and compared against R40; the implementer's full-content staged review is not separately evidenced in the supplied report.
- The privacy scan and pre-commit hook are implementer-reported. No local execution was performed by this review.
- `uuid_send` binary output, volatility and SQL-callability remain NOT VERIFIED because no PostgreSQL server was run, as required by the task.

## 6. Required next step

Open a narrowly scoped R42 documentary correction on a new task branch from R41 commit 8a2dfd352202452d8a8dd9b068372a8f3e5b6c42. Correct only the current §7.0 F5 caller reference and §8 T1R summary; add a small change note and Channel B report. Preserve historical R40 records, all Owner-reserved decisions and the design-only restriction. No SQL, database, Lab, runtime or Production activity.

**Final verdict: FAIL — REVISION REQUIRED.** R41 resolves the substantive requester-replay defect, but the current F5 and transaction-boundary summaries must be aligned with the corrected step 6/6b/7 order before the design is accepted.