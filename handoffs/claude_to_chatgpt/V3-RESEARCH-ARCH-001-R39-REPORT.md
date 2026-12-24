# V3-RESEARCH-ARCH-001-R39 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R39
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-24

The deviations: the replacement path (F1R/F3R) is specified end to end but is **conditional on the unresolved Owner decision P-26** and is granted to no role; all writer bodies remain contract-only implementation blockers (IB-01 to IB-16). Every runtime check is NOT RUN.

## Interpretation notes

- Execution-start HEAD: `3ace190d04db397a1a05a581aefbd6681021d1bf`. Branch `task/V3-RESEARCH-ARCH-001-R39-supersession-recovery-corrections`.
- Task text read from Channel A; the R38 independent review (commit `c4c34f8e864c1d9d9e0f0d813145b4536686de35`) read in full from its review branch.
- **R38-R01/R04 route chosen.** The task allowed either a gated replacement path or marking supersession blocked. I specified a candidate path (new function F1R, scope `ARTIFACT_REPLACE_RESERVE`, immutable `replacement_*` columns on the attempt) **and** made it inert until P-26 is decided: no grantee, no role invented. If P-26 is rejected, nothing else in the design changes.
- **R38-R02.** I chose "register-then-hold" (insert the candidate DRAFT first, then the incident) rather than a new incident form; no schema change is needed. The policy question P-29 is left open; the draft only makes the conservative conflict mechanics coherent.
- F3R's `p_reason` parameter was removed; reason/authority/actor now come from the immutable attempt columns written by F1R, so F3R cannot be called with invented intent. This is a signature change from R38.
- The document is a complete copy of R38 with targeted edits (built mechanically from R38 plus new sections), not an overwrite of R37/R38.

## Changes made

Added `reviews/V3-RESEARCH-ARCH-001-R39-POSTGRES-DDL-REACHABILITY-CORRECTED-DRAFT.md` (R38 carried forward; change map for R38-R01…R38-R04; F1R contract; state-by-state reachability proof F1R → F4 → F2 → F3R with race/failure table; register-then-hold conflict path with an FK-order proof; fixed `check_slot_state` and its two siblings; updated idempotency scope and result-kind CHECKs; attempt `replacement_*` columns; updated grants, register (P-26/P-29 OWNER DECISION REQUIRED; P-33, P-34 new; IB-16 new), traceability and static review §14b) and this report.

No existing file was modified. R16, R18, R20, R36, DL-032 to DL-042, R37, R38, their reports and reviews are untouched.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R39-POSTGRES-DDL-REACHABILITY-CORRECTED-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R39-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report. Base (execution-start) HEAD: `3ace190d04db397a1a05a581aefbd6681021d1bf`.

## Source sections used

R38 draft and report; R38 independent review (all findings); R37 review (context); R20 §§2–4.1, 6, 11; R18 §§5, 13.2; R16 (unchanged parts); DL-032 to DL-042 (unchanged). No new source passage was needed beyond those carried in R38.

## Tests and their actual results

| Check | Result |
|---|---|
| SQL syntax check, `psql`, any server, DDL or function execution | NOT RUN (forbidden) |
| Test cluster, migration, deployment, adapter, journal writer, packages, Lab, Production | NOT RUN |
| Concurrency/crash/restore/performance behavior | NOT RUN; reasoned in draft §7.8a and §8.1 only |
| State-path reachability proof F1 → F2 → F3R | PERFORMED (draft §7.8a, §14b) |
| F3R statement-by-statement unique-index check | PERFORMED (FINALIZED rows after steps 1–7: 1,1,0,0,1,1,1) |
| P-29 incident FK/CHECK/transaction-order proof | PERFORMED (draft §14b) |
| Static re-read of affected signatures, idempotency shapes, lock order, trigger attachments | PERFORMED (draft §14b) |
| Privacy scan of both new files (internal-address/path/device-name patterns) | PERFORMED before commit; result in Evidence |
| Complete staged diff review; diff limited to the two allowed paths vs start HEAD | PERFORMED before commit |
| Pre-commit hook | run without bypass; result in the Owner message |

## Evidence

- Draft length at completion: about 1,660 lines.
- Start HEAD confirmed with `git rev-parse HEAD` after checkout: `3ace190d04db397a1a05a581aefbd6681021d1bf`.
- Draft privacy scan clean before the report was written; final scan of both files before commit.
- A search of the draft for `decode(` finds only a code comment recording the removal of the defective initializer.
- No runtime artifacts exist; nothing was executed.

## Discovered defects

1. R38's F3 "different digest → conflict" branch had the same missing-observed-row shape as the F2 recovery branch (the candidate must already exist); both are now covered by the register-then-hold rule and the F5 FK rule.
2. R38 left the fate of the attempt after a conflict unspecified (a hold could leave a current attempt behind). Now: F5 closes it as ABORTED with `CONFLICT_HOLD_OPENED`.
3. R38 allowed F3 to be called on a would-be replacement DRAFT, which would have returned REUSED_FINALIZED and stranded the attempt; F3 now refuses replacement attempts.
4. R38's F7 would have allowed a parked conflict candidate to be adopted after a hold release; F7 now refuses any generation named in an incident.
5. R38 omitted the cross-reference between the attempt and generation tables in the creation order; added.

## Outstanding risks

- Nothing in the DDL or candidate PL/pgSQL has been parsed or run; the three typed-field check functions rely on column names matching on both attachment tables (re-checked by reading, not by a parser). Composite-FK `MATCH SIMPLE` behavior, `to_jsonb` column-diff guards and `uuidv7()` availability remain NOT VERIFIED.
- The replacement path is design-only and **blocked pending Owner decisions P-26 and P-33**; if P-26 is approved, authority evidence semantics for F1R still need defining.
- P-29 policy is undecided; only fail-closed mechanics exist.
- Implementation blockers IB-01 to IB-16 remain; the document is not a migration starting point.
- Parent-list/canonical-bytes equality remains a trusted-canonicalizer obligation; the store is not tamper-evident; power-loss durability NOT VERIFIED.

## Recommended next step

ChatGPT independent review of R39, focusing on the §7.8a state table and race table, the register-then-hold transaction (§7.6 step 8 and §7.9 F5) and the new idempotency CHECKs. In parallel the Owner can decide P-26 (permit identical-content replacement at all, and by whom) and P-29; only after that is a separately authorized implement-and-test task for IB-01 to IB-16 meaningful.
