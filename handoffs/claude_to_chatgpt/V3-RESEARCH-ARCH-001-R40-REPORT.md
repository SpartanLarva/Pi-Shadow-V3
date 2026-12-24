# V3-RESEARCH-ARCH-001-R40 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R40
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-25

The deviations are listed under "Interpretation notes and deviations". No acceptance criterion is reported unmet; every SQL, database, Lab, runtime, concurrency and performance check is NOT RUN because the task forbids it.

## Interpretation notes and deviations

- Execution-start HEAD: `624c2ec961cea21c00d92ed2795b6aab15a5f564` (branch `task/V3-RESEARCH-ARCH-001-R40-replacement-idempotency-corrections`). Task text read from Channel A; the R39 independent review (commit `1b92ef6a463ff5c144b439c84002dca664bc0f69`) read in full from its review branch.
- P-26, P-29 and P-33 are **not decided**; they remain OWNER DECISION REQUIRED. F1R and F3R remain granted to no role. No grantee, authority policy or role was invented. Authority and actor references are stated not to prove authorization.
- **Deviation 1 (additive, outside the four listed findings).** The three-valued re-read required by the task found one further weakness: the `artifact_generation` completeness CHECK compared a nullable column with `=`. Fixed with `IS NOT DISTINCT FROM` and labelled R40-N01. It was masked by a sibling CHECK, so no behavior changes.
- **Deviation 2 (necessary consequence of finding R39-R04).** Ordinary F1 step 11 formerly attached an ordinary requester to *any* current attempt. In the target-loss state that would hand an ordinary caller a replacement attempt that F3 refuses and only F3R can complete, and would record an `ATTACHED_ACTIVE_ATTEMPT` row pointing at a replacement attempt. R40 makes F1 return `REJECTED_ACTIVE_REPLACEMENT_ATTEMPT` with no write in that case. The review described the attach as the current behavior; I changed it and flag it for review (P-36).
- **Deviation 3 (clarification needed to answer "idempotency and stale-fence behavior").** F4 terminal-replay check order is now stated (own-fence check, then `ALREADY_TRANSITIONED` replay, then edge check), and closing edges are stated to be permitted during a conflict hold. Both are proposals (P-36), not accepted decisions.
- **Design choice for R39-R04.** The task allowed an explicit abort "or a justified equivalent". I chose an explicit F4 abort by the fence holder rather than an implicit abort inside the F3R/F2 rejection branch, so that every rejection stays side-effect free. The cost (a vanished holder leaves the attempt current) is the existing unresolved lease/takeover gap P-19 and is stated as an open risk.
- **Design choice for R39-R01.** The operation request is **built by the database from typed parameters** (not caller-supplied bytes) in an injective six-frame length-prefixed encoding (`replace-op-v1`). The requester research attempt is the only excluded caller input, with the reason stated (P-13, DL-040). The builder body is not written (IB-17).
- The R40 draft is a complete copy of R39 with targeted edits (built mechanically by a scratch script that is not part of the deliverables); nothing in R37, R38, R39 or their reports/reviews was edited.

## Changes made

Added `reviews/V3-RESEARCH-ARCH-001-R40-POSTGRES-DDL-REPLACEMENT-IDEMPOTENCY-CORRECTED-DRAFT.md` (about 1,800 lines) and this report.

- **R39-R01 (HIGH).** New F1R operation identity (ROR) with a field-by-field trace (§7.5R.1); new typed intent columns and a composite FK on `idempotency_record` bound to a new six-column UNIQUE on `artifact_production_attempt` (§6.2, §6.7); F1R steps reordered (intent completeness, ROR build and idempotency before state checks, explicit intent comparison on attach) with new result `REJECTED_REPLACEMENT_INTENT_MISMATCH`.
- **R39-R02 (MEDIUM).** Replacement-scope CHECK made NULL-safe (`IS NOT NULL` plus `COALESCE`), a new CHECK forbidding replacement intent outside its scope, and a full three-valued re-read of every CHECK in §§5–6 (§14c).
- **R39-R03 (MEDIUM).** F3R catalogue row, §7.0 table, F3R heading, §9.2 and P-33 reconciled: neither F1R nor F3R is granted.
- **R39-R04 (MEDIUM).** New states S3x, S5, S6, a per-writer behavior table for the stuck state, new §7.8b (closure sequence, initiator, idempotency, stale fence, resulting state), refined F4 and F1 step 11, updated §8 and §8.1.
- Register: P-33 rewritten; P-35 and P-36 added; IB-16 reworded; IB-17 added; §12.B item 13 added (OPEN / NOT SPECIFIED); traceability and §14c added.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R40-POSTGRES-DDL-REPLACEMENT-IDEMPOTENCY-CORRECTED-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R40-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; that SHA is given in the Owner message that accompanies this report. Base (execution-start) HEAD: `624c2ec961cea21c00d92ed2795b6aab15a5f564`.

## Source sections used

R39 draft and report; R39 independent review (all four findings); R38 and R37 drafts as carried forward through R39; R20 §§2–4.1, 6, 11; R18 §§5, 8, 13.2; R16 (unchanged parts); DL-032 to DL-042 (unchanged). The R40 task text defines the scope.

## Tests and their actual results

| Check | Result |
|---|---|
| SQL syntax check, `psql`, any PostgreSQL server, DDL or function execution | NOT RUN (forbidden) |
| Test cluster, migration, deployment, adapter, journal writer, packages, Lab, Production | NOT RUN |
| Concurrency, crash, restore and performance behavior | NOT RUN; reasoned in the draft (§7.8a, §7.8b, §8.1) only |
| Field-by-field replacement identity trace (inputs → ROR → idempotency row → attempt row → replay → attach) | PERFORMED (draft §7.5R.1, §14c) |
| Replay and attach case matrix (same key changed field; different key equal / different intent; ordinary attempt current) | PERFORMED (§7.5R steps 6 and 10, §7.8a, §14c) |
| CHECK expressions re-evaluated under TRUE / FALSE / NULL for every CHECK in §§5–6 | PERFORMED (§14c); one defect fixed (R40-N01), the R39-R02 defect fixed |
| Target-loss trace F8 → F3R rejection → F4 closure → ordinary F1 reservation, against the chain guard, the `is_current` rule and the one-current index | PERFORMED (§7.8b, §14c) |
| Catalogue / heading / grant reconciliation for F1R and F3R | PERFORMED (§7.0, §7.4, §7.8, §9.2, P-33) |
| Search of the draft for stale text (`rss_writer` next to F3R, old step numbers, defective initializer) | PERFORMED; only historical R39/R38 records mention old behavior, and §14b is marked historical |
| Privacy scan of both new files for internal-address, host, account, path and device-name patterns | PERFORMED before commit; clean |
| Complete staged diff review; diff limited to the two allowed paths against the start HEAD | PERFORMED before commit |
| Pre-commit hook | run without bypass; result given in the Owner message |

## Evidence

- Start HEAD confirmed after checkout: `624c2ec961cea21c00d92ed2795b6aab15a5f564`.
- Draft status line: PROPOSED — NOT APPROVED; NOT EXECUTED; P-26, P-29 and P-33 marked OWNER DECISION REQUIRED in its header and §0.
- The defective initializer from R38 is still absent: a search for `decode(` finds only the explanatory comment and weakness text.
- No runtime artifacts exist; nothing was executed.

## Discovered defects

1. R39 F1R compared slot bytes and target only (R39-R01); the same gap applied to the active-attempt attach.
2. R39's replacement-scope CHECK admitted a NULL result kind (R39-R02).
3. R39's F3R catalogue row contradicted its grants (R39-R03).
4. R39's race table promised an ordinary reservation that the one-current-attempt index makes impossible (R39-R04); the stuck state also exposed that ordinary F1 could attach to a replacement attempt (Deviation 2).
5. R40-N01 (masked CHECK weakness, fixed).
6. Observation, **not decided:** a replacement candidate is content-identical to the replaced generation. Whether identical content may be finalized again after the replaced generation was quarantined or invalidated for a content reason is not specified by R18/R20 or this draft (§12.B item 13).

## Outstanding risks

- Nothing in the DDL or candidate PL/pgSQL has been parsed or run. New DDL (six-column UNIQUE, six-column composite FK relying on MATCH SIMPLE, `COALESCE` CHECKs) and the ROR builder are NOT VERIFIED and NOT PARSED; domain-type compatibility of the FK columns was checked by reading only.
- The replacement path is design-only and blocked on Owner decisions P-26 and P-33; P-29 is undecided. Implementation blockers IB-01 to IB-17 remain; the document is not a migration starting point.
- A vanished fence holder leaves a replacement attempt current (P-19, lease/takeover not designed); ordinary F1 and F1R refuse until it is closed. Availability, not safety.
- The typed intent columns equal the ROR bytes by writer logic (IB-17), not by a database CHECK.
- The store is not tamper-evident; power-loss durability NOT VERIFIED; parent-list/canonical-bytes equality remains a trusted-canonicalizer obligation (IB-13).

## Recommended next step

ChatGPT independent review of R40, focusing on §7.5R (ROR definition, steps 5–10, §7.5R.1), the §6.7 CHECKs and FK, §7.8a/§7.8b (closure sequence and the F1 step 11 change) and §14c. Separately, the Owner decides P-26, P-29 and P-33; only after that is a separately authorized implement-and-test task for IB-01 to IB-17 meaningful.
