# V3-RESEARCH-ARCH-001-R38 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R38
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-24

The deviations are the implementation blockers listed below: function bodies for the controlled writers are specified as contracts, not implemented, as R38 §F permits. All other acceptance criteria that a design-only task can meet are met; every runtime check is NOT RUN.

## Interpretation notes

- Execution-start HEAD: `753f19010c23b379badc91b0c995d6862b41ba07`. Branch `task/V3-RESEARCH-ARCH-001-R38-postgres-ddl-corrections`.
- Task text read from Channel A (`handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R38_2026-12-24_postgres-ddl-corrections.md`). The R37 independent review was read in full from its review branch (commit named in the task).
- **Supersession reading (R37-R01).** The sources name SUPERSEDED as a terminal disposition with a linked successor but do not say when supersession is allowed. I specified it only as an identical-content replacement (same key, digest, length), and routed a different-digest successor to the conflict path (P-26). This is a provisional design position, not a decision; its reason allow-list is proposal only.
- **SPEC binding (R37-R02).** To state "only artifact kinds where SPEC is explicitly not applicable may be SPEC-less" declaratively, I added `spec_binding` to the kind contract (P-26b). This is a design addition, flagged.
- **Parent lineage (R37-R04).** Because parent identities are inside the artifact key, I moved identity-level parents to a new `artifact_slot_parent` relation and made generation-level `artifact_parent` rows declaratively equal to it (P-31, +1 relation). Equality with the hashed bytes remains a trusted-canonicalizer obligation and is reported as such.
- **Cycle freeze (R37-R07).** First candidate evaluation is operationally defined as the first `cell_disposition` insert (P-06/P-32, +1 audit relation `cycle_header_amendment`). A residual window (evaluation running before its disposition is written) is closed only by a function-level refusal of amendments while a run is RUNNING; this is stated in the draft.
- The three restore-barrier relations are kept as a local, non-authoritative audit/gating mechanism (R38 §K); wording clarified so that "no checkpoint/recoverability projection" means no authoritative or status projection of external journal state.

## Changes made

Added a complete corrected draft (25 relations, up from 23) that supersedes R37 as the current design baseline proposal without editing R37. It resolves R37-R01 to R37-R11 (change-summary table in the draft §0), adds exact trigger attachments, candidate guard code, full signatures and algorithmic contracts for F1–F9 plus F3R and R1–R8 (including `record_outcome`), a step-by-step supersession proof, the R20 §2.2 adoption predicate table, the trusted-canonicalizer contract, an updated provisional-choice register (P-20 withdrawn; P-06, P-17, P-22 changed; P-25 closed; P-26 to P-32 new), an implementation-blocker list, traceability and a static review. Added this report.

No existing file was modified. R16, R18, R20, R22-R1, R36, DL-032 to DL-042, the R37 draft, report and review are untouched.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R38-POSTGRES-DDL-CORRECTED-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R38-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report. Base (execution-start) HEAD: `753f19010c23b379badc91b0c995d6862b41ba07`.

## Source sections used

R16 §§3.1–3.5, §4; R18 §§2–5, 8, 13.1–13.4; R20 §§1–6, 11.1–11.2, 12, 13, 15; R36 §§13.1, 13.2, 13.4, 14; DL-032 to DL-042 (DL-040/041/042 rows read directly; others as summarized in the task and earlier reports); the R37 independent review in full; R37 draft and report. Not re-read: R22-R1 body (boundary only), Draft 09.

## Tests and their actual results

| Check | Result |
|---|---|
| SQL syntax check, `psql`, any PostgreSQL server, DDL or function execution | NOT RUN (forbidden) |
| Test cluster, migration, deployment, adapter, journal writer, packages | NOT RUN |
| Lab access / database connection / runtime / Production | NOT RUN (none made) |
| Concurrency, crash, restore or performance behavior | NOT RUN; reasoned in draft §8.1 only |
| Static review: supersession transaction against the one-FINALIZED partial unique index, statement by statement | PERFORMED (draft §7.8 and §14; FINALIZED-row count after each step 1,1,0,0,1,1,1) |
| Static review: every lineage FK traced to a matching PK/UNIQUE; nullable-SPEC FKs paired with CHECKs | PERFORMED (draft §14) |
| Static review: each idempotency-scope CHECK read for exact non-NULL/NULL columns | PERFORMED |
| Static review: every claim of enforcement matched to its level (DECLARATIVE / CANDIDATE NOT PARSED / CONTRACT ONLY) | PERFORMED (draft §7.0) |
| Privacy scan of both new files for internal-address, path and device-name patterns | PERFORMED before commit; result recorded in Evidence |
| Complete staged diff review (`git diff --cached`) | PERFORMED before commit |
| Diff against start HEAD limited to the two allowed paths | PERFORMED before commit |
| Pre-commit hook | run without bypass; result in the Owner message |

## Evidence

- Draft length at completion: 1500 lines (before the one-sentence wording fix in §8.1).
- Start HEAD confirmed with `git rev-parse HEAD` after checkout: `753f19010c23b379badc91b0c995d6862b41ba07`.
- Privacy scan of the draft: clean at the time of the last scan; the final scan of both files is run before commit.
- No runtime artifacts, hashes or database output exist, because nothing was executed.

## Discovered defects

1. **R20 §2.2 does not say which adoption fields are inherited versus compared.** The draft proposes: locator and payload object inherited; every other representation dimension compared with explicit current-request values; parents re-derived from the slot (draft §7.10). This is a reading, not source text.
2. **R18/R20 give no rule for when supersession is legitimate.** Filled by P-26 (provisional).
3. **R20 §6.2 does not say whether a recovery replacement must keep the same digest.** Left open (P-29); conservative default routes a differing digest to conflict.
4. **Residual freeze window** (cycle header): R16's "first candidate evaluated" is not tied to a persisted event other than the disposition row; the draft states the residual window and its function-level mitigation.
5. **The candidate PL/pgSQL has known weaknesses** (draft §7.1): `check_slot_state` and `check_generation_projection` read keys via `to_jsonb` and need per-table argument handling not yet written; they have never been parsed.

## Outstanding risks

- Nothing in the DDL or the candidate guard code has been parsed or run. Composite-FK `MATCH SIMPLE` behavior, domain/CHECK interaction, the `to_jsonb` column-diff approach in the projection guard and `uuidv7()` availability in the target build are NOT VERIFIED.
- Fifteen implementation blockers (IB-01 to IB-15, draft §12.A) remain; the writer bodies and deferred completeness checks are NOT IMPLEMENTED. This document is not a migration starting point and not a complete schema specification.
- Parent-list/canonical-bytes equality is a trusted-canonicalizer obligation and is NOT database-enforced (draft §7.12).
- The store is not tamper-evident; the restore-barrier writer-stop step is procedural and NOT VERIFIED.
- Power-loss durability of artifact publication remains NOT VERIFIED (R34 is process-level only).
- Every P-nn choice is PROPOSED; nothing is OWNER-ACCEPTED by this report.

## Recommended next step

ChatGPT independent review of the corrected draft, with particular attention to (a) the §7.8 ordering and the P-26 supersession position, (b) the new `spec_binding` / `artifact_slot_parent` additions, and (c) the P-29 and P-06 open choices. After that, a separately authorized task should implement and test the IB-01 to IB-15 enforcement paths in a disposable environment before any schema proposal is made.
