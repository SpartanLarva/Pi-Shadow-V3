# V3-RESEARCH-ARCH-001-R41 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R41
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-25

No acceptance criterion is reported unmet. The deviations are listed below. Every SQL, database, Lab, runtime, concurrency and performance check is NOT RUN because the task forbids it.

## Interpretation notes and deviations

- Execution-start HEAD: `d7682c7f294227fb0d1722f3d462b03d3ae0599a` (branch `task/V3-RESEARCH-ARCH-001-R41-requester-replay-validation-corrections`). Task text read from Channel A; the R40 independent review (commit `422d33a564295bd655b41f8105a52971110504ef`) read in full.
- P-19, P-26, P-29, P-33 and P-36 are **not decided** and stay Owner-reserved; the R40 availability gap (vanished fence holder) and the content re-finalization question remain open. F1R and F3R remain granted to no role. No audit ledger, table, column or log was added.
- **Deviation 1 (consequence of the reordering, not a listed finding).** In R40, F1R step 3 ran the `IDENTITY_CONFLICT` hold write on a slot byte mismatch before any requester validation. After moving requester validation ahead of the idempotency lookup, that write would still have been reachable by an unvalidated caller. R41 keeps the byte comparison at step 3 but performs the F5 write at step 6b, after the requester passes (the order F1 already has). A nonexistent slot now has a stated result (`REJECTED_NO_SUCH_SLOT`, no write); R40 left it unstated.
- **Deviation 2 (additive detail).** Requester failures return the F1 result code `REJECTED_SPEC_MISMATCH` with new allow-listed detail codes `REQUESTER_NOT_FOUND`, `REQUESTER_NOT_ACTIVE`, `REQUESTER_SPEC_MISMATCH`. F1 itself is unchanged.
- **Interpretation of the terminal-requester rule.** No governing source requires a replay exception, so F1's rule is preserved: a requester that became terminal is rejected on replay (the original requester included); any currently valid requester gets the recorded result because the ROR is identical. The availability consequence is stated in the draft.
- **UUID primitive.** The builder is specified as `uuid_send(uuid)` with a hex-decode cross-check. Its volatility and 16-octet output are **NOT VERIFIED** (no server). The byte mapping itself is defined on the 128-bit value in RFC network order, independent of the primitive.
- The R41 draft is a complete copy of R40 with targeted edits, built by a scratch script that is not part of the deliverables. Nothing in R37 to R40 or their reports and reviews was edited.

## Changes made

Added `reviews/V3-RESEARCH-ARCH-001-R41-POSTGRES-DDL-REQUESTER-REPLAY-CORRECTED-DRAFT.md` (1,875 lines) and this report.

- **R40-R01 (HIGH).** F1R steps reordered: intent completeness (5), requester validation for every call (6, plus 6b), then ROR build and idempotency (7). The requester stays out of the ROR. A rejected requester receives no attempt id and no fence. First-accepted-requester semantics are stated and immutable rows are never rewritten. The lock-order paragraph was re-read. New §7.5R.2 case matrix (eleven cases in the task's order, each with decisive step, attempt/fence returned, row change). §7.8a, §8.1, P-37 (new proposal) and §14d updated.
- **R40-R02 (LOW).** Frame 3 is defined as the 16 octets of the `uuid` value in RFC network byte order (`uuid_send`; hex-decode cross-check). Input spelling, locale, `client_encoding` and `DateStyle` cannot change it. New §7.5R.3 worked example with an invented UUID traced by hand to its 20-octet frame. IB-17, P-35 and the field trace updated. Other frame and field definitions are unchanged.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R41-POSTGRES-DDL-REQUESTER-REPLAY-CORRECTED-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R41-REPORT.md
```

## Commit SHA

One commit is intended to contain both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report. Base (execution-start) HEAD: `d7682c7f294227fb0d1722f3d462b03d3ae0599a`.

## Source sections used

R40 draft and report; R40 independent review (both findings); R39, R38, R37 drafts as carried forward; F1 §7.5 step 4 and step 9 (requester rule and replay order); R20 §4.1; R18 §8; DL-032 to DL-042 (unchanged); the R41 task text.

## Checks and their actual results

Results reflect what had been run when this report was written.

| Check | Result |
|---|---|
| SQL syntax check, `psql`, any PostgreSQL server, DDL or function execution | NOT RUN (forbidden) |
| Test cluster, migration, deployment, Lab, runtime, Production | NOT RUN |
| Concurrency, crash, restore and performance behavior | NOT RUN; reasoned in the draft only |
| Eleven F1R cases traced by reading, in the task's order (valid original + new key; valid replay while active; valid replay after F3R completion; different valid requester; terminal; nonexistent; SPEC-mismatched; attach with equal and unequal intent; changed-field replay; invalid requester with changed field) | PERFORMED as a paper trace (draft §7.5R.2, §14d) |
| Lock-order and transaction re-read after reordering | PERFORMED as a paper review (no lock added or moved) |
| UUID value to 16-octet frame trace (invented UUID, by hand) | PERFORMED by reading only; no code or database produced the bytes; `uuid_send` NOT VERIFIED |
| Search of the draft for stale step references | PERFORMED; remaining old references are in historical R40 records, and the §14c record is marked historical |
| Privacy scan of the draft for internal-address, host, account, path and device-name patterns | PERFORMED; clean |
| Privacy scan of this report | NOT YET RUN when this report was written; its result is given in the Owner message |
| Staged diff review; diff limited to the two allowed paths against the start HEAD | NOT YET RUN when this report was written; result in the Owner message |
| Pre-commit hook (no bypass) | NOT YET RUN when this report was written; result in the Owner message |

## Evidence

- Start HEAD confirmed after checkout: `d7682c7f294227fb0d1722f3d462b03d3ae0599a`.
- Draft status: PROPOSED — NOT APPROVED; NOT EXECUTED; Owner-reserved items named in its header and §0.
- No runtime artifacts exist; nothing was executed.

## Discovered defects

1. R40-R01 and R40-R02 as described in the review.
2. Slot-identity mismatch write reachable before requester validation (Deviation 1), handled by step 6b.
3. R40 left the nonexistent-slot case unstated; it is stated now.

## Outstanding risks

- Nothing in the DDL, candidate PL/pgSQL or ROR builder has been parsed or run; `uuid_send` behavior and the six-column FK/CHECK behavior are NOT VERIFIED.
- The replacement path remains blocked on Owner decisions P-26 and P-33; P-29, P-19 and P-36 are undecided; implementation blockers IB-01 to IB-17 remain.
- A terminal original requester cannot itself replay to retrieve its attempt (another valid requester can); a vanished fence holder leaves a replacement attempt current (P-19).
- Later same-key replay requesters are not recorded (no ledger, by instruction); content re-finalization after target loss (§12.B item 13) is still OPEN.

## Recommended next step

ChatGPT independent review of R41, focusing on §7.5R steps 3–7 and 6b, §7.5R.2, §7.5R.3 and §14d. The Owner decisions on P-26, P-29, P-33 (and P-19, P-36) remain the gate before any implementation task.
