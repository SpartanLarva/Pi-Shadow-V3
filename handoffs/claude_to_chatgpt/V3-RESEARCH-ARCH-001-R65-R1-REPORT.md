# V3-RESEARCH-ARCH-001-R65-R1 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R65-R1 (Owner decisions and F2/F5 atomicity correction)
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-31

Deviations: (0) **the `NEXT_ACTIONS.md` update required by task §4 is NOT done**: the repository pre-commit hook blocks any commit that stages that file, because of 14 pre-existing dead Markdown links in it (rule LINK001, lines 65, 67, 78, 116, 129, 132, 134, 135, 137, 139, 141, 142, 150, 174; their targets, such as the R47-C2, R55 and R62 independent-review files, are not present on this branch). The hook was not bypassed and unrelated links were not edited (task: no broad state cleanup). The intended replacement is given under Changes made. (1) the task's O-2 condition could not be satisfied from repository evidence, so format validation is reported BLOCKED rather than specified; (2) the base HEAD named in the task differs from the real start HEAD (see Interpretation notes). Neither is a failure to deliver a task item: both are the outcomes the task prescribes or reports.

## Interpretation notes
- **Start HEAD.** Remote task-branch tip at start: `4bc17cd6c624141d0b48aa94b601d52f831cf676` ("R65-R1: assign Owner decision and F2 atomicity contract correction"). The task text names "Base HEAD" `1aa79cf7602cd0718e37fdb68481caf758951033`; that commit is the parent of the start HEAD (verified with `git merge-base --is-ancestor`), the task file being the only commit on top. Work was based on the real tip.
- **Owner approval wording.** The task relays that the Owner confirmed both recommendations on 2026-12-31 but does not quote the message. DL-073 says so and marks the exact wording/time NOT VERIFIED rather than inventing a quote.
- **O-1 reading.** The Owner decision says "smallest `artifact_generation_id`". The successor reads it as the smallest id among the other generations whose digest *differs* from the candidate's (a reference with an equal digest would not evidence the mismatch). This is flagged in the contract for the reviewer; the hold is entered in either reading.
- **Rollback boundary placement.** To keep the boundary narrow, the successor moves the conflict-reference selection (read-only, under the slot lock) before any F2 insert, so only the conflict path needs the insert + nested-F5 sub-operation. This reorders internal F2 steps (F2-13…F2-15) but not the signature, result-code set, or outcomes.
- The task's "do not mark the R65 contract accepted or implementation-ready" was followed: the successor and state texts say not reviewed / not implementation-ready.

## Changes made
1. **DL-073** appended to `DECISION_LOG.md` (one added row; no existing row changed). It records O-1 = Option B and O-2 = Option C with the strict evidence condition, states that the condition is not evidence an adapter exists, and grants no implementation/DDL/DB/Lab/real-data/Production authorization.
2. **Successor contract** `reviews/V3-RESEARCH-ARCH-001-R65-R1-F2-F3-SUCCESSOR-CONTRACT-2.md`, a full append-only copy of the R65 contract with a change record. The original R65 contract and the independent review were not modified.
3. **State synchronization:** `CURRENT_STATE.md` section 20EF appended. **`NEXT_ACTIONS.md` NOT changed** (hook block above). Intended edit, for ChatGPT or the Owner to apply by a route that does not run this local hook: replace the item 135 status cell beginning `**WAITING FOR OWNER — CONTRACT DECISIONS.**` with: `**PARTLY DECIDED — O-1 and O-2 decided (DL-073, 2026-12-31): O-1 = Option B; O-2 = Option C under a strict evidence condition that is NOT met at the R65-R1 start HEAD (no trusted publication adapter or per-kind format source identified), so format validation remains BLOCKED.** The R65-IR-01 correction is being completed by task R65-R1 (successor contract reviews/V3-RESEARCH-ARCH-001-R65-R1-F2-F3-SUCCESSOR-CONTRACT-2.md, NOT independently reviewed). **Still pending (Owner): O-3 to O-8 and the F2/F3 rss.op_result field mapping.** No implementation-ready acceptance of the R65 contract yet.` The alternative is a separate task that repairs or removes those 14 dead links.
4. This report.

### Successor contract sections changed
| Section | Change |
|---|---|
| Header, change record | Revision note, new start HEAD, DL-073 in authority list, change table |
| §0 | Status rows for O-1, F5 interaction, Owner items; blocked/not-blocked paragraph |
| §2.1 | `REJECTED_FORMAT_CONTRACT` row wording (no evaluable condition) |
| §3.2 | The class-23 row for nested F5 removed and replaced by a pointer: the barrier refusal is not an integrity violation |
| §4 | F2-11 (format part blocked); F2-13 conflict reference (read-only), F2-14 ordinary registration, F2-15 conflict sub-operation, replacing the old F2-13/F2-14 |
| §7, §7.1, new §7.2 | O-2 decided as Option C conditional; evidence search and outcome: condition NOT met, BLOCKED; evidence required to unblock |
| §11.1, §11.2 | F5 call placed inside the rollback boundary; O-1 Option B with reference selection |
| §13.2 | Rewritten: atomic rollback boundary, public `REJECTED_RESTORE_BARRIER`, no SQLSTATE |
| §15 | F2-R-11 blocked; F2-D-02 split into a–e; F2-D-03 corrected, F2-D-03a/b added |
| §16 | Status table: O-1/O-2 decided; O-3…O-8 and field mapping Owner-pending |
| Unchanged | Signatures, result-code sets, F3 (including §12.5), §§5, 6, 8, 9, 10, 12, 14 and all other cases |

### How R65-IR-01 now preserves the P0 result and atomic no-write behavior
- Nested F5 returns `REJECTED_RESTORE_BARRIER` → every write of the F2 sub-operation (candidate generation, its `DRAFT` transition, its parent rows) is rolled back, F5 itself having written nothing, and F2 returns `REJECTED_RESTORE_BARRIER`, result_code only, as a normal return value (§13.2 rule 2).
- No SQLSTATE 23000 or 22023, no generic or `OTHERS` handler; unrelated errors (for example 23505 from the payload-owner index) propagate unchanged (rule 4, case F2-D-03b).
- The PL/pgSQL sub-block with a private sentinel and an exact handler is given as one possible technique, not a mandate. The PostgreSQL facts it relies on (sub-block = subtransaction, caught error rolls back the block's database changes, local variables kept) are marked **NOT VERIFIED**: not executed and the documentation was not re-fetched in this task. Lock, deferred-trigger-queue and default-value details, and sentinel SQLSTATE uniqueness, are also marked NOT VERIFIED.
- Any other F5 result code is outside the accepted F5 contract; the successor does not invent handling and flags it as an open item for the implementation task (rule 3).
- Search of the successor for the words `23000`/`class 23`: remaining occurrences are the unrelated persisted-entity cases, the change record, the removed-row pointer and the §13.2 text that says the barrier is not class 23; none maps the nested barrier result to class 23 (command below).

## Changed file paths
```
M CURRENT_STATE.md
M DECISION_LOG.md
A handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R65-R1-REPORT.md
A reviews/V3-RESEARCH-ARCH-001-R65-R1-F2-F3-SUCCESSOR-CONTRACT-2.md
```
Diff summary of the two modified files: `CURRENT_STATE.md` +8, `DECISION_LOG.md` +1.

## Commit SHA
All five paths are committed together in one commit. A report cannot contain its own commit's SHA; the SHA, its parent (`4bc17cd6c624141d0b48aa94b601d52f831cf676`) and the before/after remote-ref checks are given in the message to the Owner.

## Tests and their actual results
No test, SQL parse or execution, database, Lab or runtime step was run (forbidden by the task). Checks actually run, from the repository root:

| Check | Command | Result |
|---|---|---|
| Remote tip at start | `git ls-remote origin 'refs/heads/*R65-R1*'` | `4bc17cd6c624141d0b48aa94b601d52f831cf676` |
| Base relation | `git merge-base --is-ancestor 1aa79cf7602cd0718e37fdb68481caf758951033 HEAD` | true (ancestor) |
| Original contract unchanged | `git hash-object reviews/V3-RESEARCH-ARCH-001-R65-F2-F3-SUCCESSOR-CONTRACT.md` | `daac59d49493b1210ddf1f744f31e59c2dde41f1` (equals the blob the independent review reviewed) |
| Class-23 wording scan | `grep -n "23000\|class 23\|class-23"` on the successor | 21 lines, all inspected: unrelated persisted-entity cases (§3.2 rows, F2-3/F2-4/F3-9, §6, F2-I-01/F3-I-01), the change record, the removed-row pointer, and §13.2; none ties the nested barrier result to class 23 |
| O-2 evidence searches at start HEAD | see next table | all as listed |
| Privacy scan of new/changed text | standard repository privacy grep on the successor and this report | no match (exit status 1); the three state files and the DL-073 row were written without paths/addresses and scanned in the staged diff |
| Commit attempt with `NEXT_ACTIONS.md` staged | `git commit` (hook `.githooks/pre-commit`) | blocked: 14 LINK001 findings, all in `NEXT_ACTIONS.md`; `CURRENT_STATE.md`, `DECISION_LOG.md` and the new files raised none. Nothing was committed or pushed by that attempt. |
| Staged diff review | `git diff --cached` | see Evidence for exactly what was displayed |

O-2 evidence searches (`git grep -il <term>` against start HEAD `4bc17cd6…`, excluding `history/`):

| Term | Matching code files (`*.py *.sh *.service *.json`) | Matching files in `sql/` | Matching `*.md` files |
|---|---|---|---|
| `publication adapter` | 0 | 0 | 3 |
| `storage adapter` | 0 | 0 | 8 |
| `renameat2` | 0 | 0 | 19 |
| `format_contract` | 0 | 3 (schema/fixture files defining the generation column) | 18 |

Further: `INSERT INTO rss.artifact_kind_contract` outside `history/`, `reviews/`, `handoffs/`: 3 sites (`sql/r49_f4_fixture_4_helpers.sql` line 10, `sql/r56_f4_fixture_3_helpers.sql` line 11, `sql/r63_f1_pg_lab_harness.py` line 186), each inserting five columns, none a format field. Files other than documents that mention `register_generation` or `finalize_generation`: 0.

## Evidence
### O-2 trusted adapter and kind-contract source (the strict condition)
- **Trusted publication adapter/caller: NOT FOUND, condition UNVERIFIED/BLOCKED.** No implementation in any tracked non-history code file (counts above). Accepted documents describe it only as a role and a recommended-but-unselected component: R20 §2.2 and §18.1, `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md` line 226 ("private local POSIX filesystem, accessed only through the storage adapter", locking conditional on verification), `CURRENT_STATE.md` line 472; DL-036 states it does not select the storage adapter. No caller of F2 or F3 exists.
- **Authoritative per-kind format source: NOT FOUND.** The only persisted kind contract is `rss.artifact_kind_contract` in `sql/r56c2_f4_fixture_b_tables_functions.sql` lines 2–18, with no format, completeness, scope or seam columns; its rows exist only in test fixtures. R20 line 36 and 103 list format contract version as a reuse/identity dimension but define no valid values.
- Consequence recorded in contract §7.2 and DL-073: format validation stays blocked; no downgrade to an unvalidated assertion; no registry invented; unblock evidence listed (adapter path+symbol and the interface by which F2 learns validation occurred, and the authoritative format source).

### DL-073 append-only preservation
`git diff` on `DECISION_LOG.md` shows 1 added line and 0 removed lines; DL-072 and all earlier rows are byte-identical. `NEXT_ACTIONS.md` is unchanged (see above). `CURRENT_STATE.md` is a pure append.

### Staged diff review (honest scope)
The two new documents were written in this session and were not redisplayed in full from `git diff --cached`; their staged content was checked by the stat, the privacy scan and targeted greps. The two modified state files' diffs are small (9 added lines) and were printed as the diff before staging.

## Discovered defects
1. The task names a base HEAD that is the parent, not the tip (reported in Interpretation notes; harmless).
2. The original R65 contract's §13.2 error classification (corrected here). No other defect found in sources.
3. The O-1 wording "smallest `artifact_generation_id`" is ambiguous between "smallest of all others" and "smallest of those that differ"; a reading is proposed.
4. The R65 independent review and the task call the trusted adapter "already-authorized", but no repository evidence shows it exists as an artifact; DL-073 states the condition is not such evidence.

## Outstanding risks
- The corrected contract has not been independently reviewed and is not implementation-ready.
- PostgreSQL sub-transaction/rollback semantics in §13.2 are NOT VERIFIED (no execution, documentation not re-checked); a later verification task or independent review must confirm them before any implementation relies on them.
- O-2 format validation is BLOCKED; O-3…O-8 and the F2/F3 field mapping are Owner-pending, with provisional drafting defaults that are not adopted.
- Producing the F2-D-03 interleaving in a test needs an injection hook or controlled schedule; the method is not specified.
- Option B makes any earlier differing DRAFT hold the slot; operational consequences (F6 release, new key) are recorded but not evaluated.

## Recommended next step
Independent review of the successor contract (especially §13.2 and the O-1 reading), and in parallel an Owner decision on O-3…O-8 and the field mapping, plus a decision on how to obtain the O-2 evidence (identify or create the trusted publication adapter and kind-contract source through a separately scoped task).
