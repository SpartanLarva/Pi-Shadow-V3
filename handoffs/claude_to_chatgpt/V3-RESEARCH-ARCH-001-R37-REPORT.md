# V3-RESEARCH-ARCH-001-R37 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R37
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-24

The deviations are limited to the items listed under "Discovered defects" (gaps and contradictions in the sources that this draft had to bridge with provisional choices). All acceptance criteria that can be met by a design-only task are met; every runtime check is NOT RUN as the task requires.

## Interpretation notes

- Execution-start HEAD: `de61db429cb82c8f54b5f0db4c95c429ea75a689`. The branch is `task/V3-RESEARCH-ARCH-001-R37-postgres-ddl-draft`.
- Task text read from Channel A: `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R37_2026-12-24_postgres-ddl-design-draft.md`.
- The task is design-only. SQL appears only inside the Markdown draft, labelled PROPOSED — NOT APPROVED; NOT EXECUTED. No standalone `.sql` file exists.
- I read "journal tables and checkpoint/recoverability projection must not exist in PostgreSQL" strictly. The only checkpoint-adjacent relations are the three restore-barrier audit relations, which store opaque references supplied by the external selector, are never read for recovery selection, and are documented as non-authoritative. If ChatGPT or the Owner reads the restriction more strictly, those three relations (and function group F9) can be dropped without affecting the rest. This is flagged in the draft §6.6 and §7.9.
- DL-040 states the artifact-production attempt has exactly one research-execution parent. For a caller that attaches to another caller's active attempt (R20 §4.1), the draft keeps the original parent on the attempt and records the requesting research attempt on the idempotency row. This is a provisional reading (P-13) and is stated in §6.7.

## Changes made

Added a PostgreSQL 18 DDL design draft for the Research State Store: 23 relations in five groups (research lifecycle; artifact publication; idempotency; restore barrier audit; kind contract), five read views, guard-trigger and controlled-function designs (F1–F9), transaction boundaries, privilege model, creation order, a provisional-choice register (P-01 to P-25), an unresolved/Owner-reserved list, and a traceability matrix. Added this report.

No existing file was modified. R16, R18, R20, R22-R1, `DECISION_LOG.md` and accepted decisions are untouched.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R37-POSTGRES-DDL-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R37-REPORT.md
```

## Commit SHA

One commit contains both files. A report cannot contain the SHA of the commit that contains it; the commit SHA is given in the Owner message that accompanies this report. Base (execution-start) HEAD: `de61db429cb82c8f54b5f0db4c95c429ea75a689`.

## Source sections used

- R16: §§3.1–3.5 (record families), §4 (cross-record invariants, including item 4 idempotency and item 12 non-promotional outcome vocabulary).
- R18: §2 (three identities), §3 (canonicalization), §4 (representation metadata), §5 (exact-match reuse), §8 (idempotency), §13.1–13.4 (key contents and stage, attempt and generation state machines, incremental contract, redaction).
- R20: §1 and §5 (publication and checkpoint context, read for boundaries only), §2 (orphan adoption), §3 (CONFLICT_HOLD), §4.1 (idempotency precedence), §6 and §15 (restore barrier and reconciliation), §11.1–11.2 (history authority, slot projection), §12 (no persisted verification cache), §13 (journal excluded).
- R36: §13.1, §13.2, §13.4 (research attempt, three separate relationships, confirmatory/diagnostic typing), §14 (journal envelope, external).
- DECISION_LOG: DL-040, DL-041, DL-042 (rows read directly); DL-032 to DL-039 as summarized in the task and earlier reports.
- NOT read for this task: R22-R1 body (boundary only), Draft 09 (not needed).

## Tests and their actual results

| Check | Result |
|---|---|
| SQL syntax check, `psql`, any PostgreSQL server, any DDL execution | NOT RUN (forbidden by the task; no database connection was made) |
| Test cluster, migration, deployment, adapter, journal writer | NOT RUN |
| Lab access | NOT RUN (none used; no Lab command was issued for R37) |
| Concurrency, crash, restore or performance behaviour | NOT RUN; §8.1 is reasoned analysis only |
| Paper review: every FK target has a matching PK/UNIQUE on exactly the referenced columns | PERFORMED (column by column, listed in draft §14) |
| Paper review: FK column types match referenced types | PERFORMED |
| Paper review: partial-index predicates against state machines (one current attempt, one FINALIZED generation, one adopter) | PERFORMED |
| Paper review: no history-dependent rule claimed as declaratively enforced | PERFORMED |
| Paper review: no journal tables, no checkpoint/recoverability projection, no payloads, paths, hosts or grants | PERFORMED |
| Privacy scan of the new draft for the forbidden literal set (internal address and path patterns, device names) | PERFORMED on the draft before this report was written: no matches. The report was scanned again before commit (see Evidence). |
| Complete staged diff reviewed (`git diff --cached`) | PERFORMED before commit |
| Diff against start HEAD limited to the two allowed paths | PERFORMED before commit |
| Pre-commit hook | run without bypass; result recorded in the Owner message |

## Evidence

- Draft line count at completion of drafting: 982 lines.
- Start HEAD verified with `git rev-parse HEAD` immediately before writing the report: `de61db429cb82c8f54b5f0db4c95c429ea75a689`.
- Working tree before staging contained exactly one untracked path (the draft).
- No hashes of runtime artifacts exist for this task, because nothing was executed.

## Discovered defects

1. **R16 §3.1 versus a cycle header that is immutable from creation.** R16 permits header mutation until the first candidate is evaluated. The draft chose stricter immutability (P-06). Needs an Owner/ChatGPT reading.
2. **R16 vocabularies versus an append-only disposition row.** R16 describes cell outcomes in prose; the draft invents the allow-listed vocabularies (P-07, P-08). They are not sourced from an accepted text.
3. **R20 §4.1 attach semantics versus DL-040 "exactly one research-execution parent".** The two are reconciled only by recording the requester on the idempotency row (P-13). This is a gap in the accepted text, not an error in it.
4. **R20 §11.1 allows an optional `ever_finalized` flag; R20 §2 requires "never FINALIZED".** The draft uses the append-only history and omits the flag (P-21). Both readings are permitted by R20.
5. **R18 does not enumerate conflict reason codes or release dispositions.** The draft supplies two reason codes and three dispositions (P-12) as proposals.
6. **Restore reconciliation and the journal.** R20 §6/§15 describe quarantine-after-both-sides-complete, while DL-035/DL-042 place all recovery selection outside PostgreSQL. The draft reconciles them with a non-authoritative audit trail (see Interpretation notes).
7. **Incremental seams.** R18 §13.3 requires a versioned per-kind incremental contract with revisions and tombstones as explicit inputs but defines no relation shape. The draft stores the contract reference and models revisions and tombstones as artifacts with role-labelled `artifact_parent` edges, without deciding their semantics (draft §12 item 6).
8. **Self-inflicted note:** the §5.4 `outcome_evidence` block shows an inline FK to `artifact_generation` for readability although that table is created later. The draft states that only the `ALTER` form can run and gives the creation order (§6.3, §10). No other forward references remain unexplained.

## Outstanding risks

- The DDL has never been parsed or executed. Syntax errors, domain-versus-CHECK interactions, composite-FK `MATCH SIMPLE` behaviour for nullable columns, and `uuidv7()` availability in the target build are all NOT VERIFIED.
- Controlled-function bodies for the guard triggers are specified as rules and signatures, not as full code (several are shown as `/* ... */`). They are the least mature part of the draft.
- Store is not tamper-evident (draft §9.3); a superuser or table owner can bypass guards.
- Concurrency claims in §8.1 are reasoning only; the adoption race depends on F1 clearing `is_current` and advancing the fence before F7 runs, which must be proven by tests in a later, separately authorized task.
- The restore-barrier procedure relies on a procedural step (writers disabled before the barrier opens) that the database cannot enforce.
- Power-loss durability of artifact publication remains NOT VERIFIED (R34 is process-level only).
- Nothing in this draft is OWNER-ACCEPTED; every P-nn choice is PROPOSED.

## Recommended next step

ChatGPT independent review of the draft, focusing on: (a) the reading of DL-040 for attach-to-active attempts (P-13), (b) whether the three restore-barrier audit relations are acceptable under the "no recoverability projection in PostgreSQL" rule, and (c) the vocabulary choices P-07, P-08, P-11. Owner decisions on the §12 items are then needed before any executable DDL, test-cluster task or migration plan is authorized.
