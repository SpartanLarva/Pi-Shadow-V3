# V3-RESEARCH-ARCH-001-R55 — Completion report (F4 contract-to-source and status reconciliation)

**Task ID:** V3-RESEARCH-ARCH-001-R55
**Execution status:** COMPLETE WITH DEVIATIONS (all seven findings have a disposition; the deviations are the start-HEAD reading in section 1 and the R49 discrepancy in section 2, which changes how finding 1 and two comment lines are worded)
**Date:** 2026-12-28

Evidence and documentation task. No SQL was parsed or executed; no database, PostgreSQL cluster, Lab, runtime service, guarded data, real registry, market data, `sudo`, deployment or Production activity took place. The R50-C1 specification (blob `1f02e3888dd561fd379340296e2847f59d50dd1d`), `DECISION_LOG.md`, `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, the offline tests, all earlier reports and reviews, `main` and `development/v3-build` were not touched. The one source change is a comment-only edit of the leading comments of the R48 SQL (section 5).

## 1. Base and evidence identities

- Execution-start HEAD (remote tip of the R55 branch, equal to the local checkout): **`059e6f780aa175d7dfc62ea76a4c4cc08e6dc87e`**. The task names `be8d60f1a9a73f224c10b49676268ae186d7a87f` as the branch creation base; it is an ancestor of the start HEAD, and the delta from it to the start HEAD is one path, the R55 task file (changed by ChatGPT's two clarifying commits).
- Code commit: `e09893d8a739dbd7010d8e0320328613fe1122f0`, parent `059e6f780aa175d7dfc62ea76a4c4cc08e6dc87e`. This report is committed separately; its SHA is given in the Owner message that accompanies it.

| Artifact | Identity read at the start HEAD |
|---|---|
| R50-C1 specification (DL-058) | blob `1f02e3888dd561fd379340296e2847f59d50dd1d` (equal to the task and DL-058) |
| R48 SQL, post-R54 | `73f06530ff1c1e6df21ed74e6ac63b5817bc4123` (equal to the task) |
| R48 offline tests, post-R54 | `fa24aab4405594386629ad897567bb2b1815d624` (equal to the task) |
| R53 readiness assessment | `reviews/V3-RESEARCH-ARCH-001-R53-F4-IMPLEMENTATION-READINESS.md`, 166 lines, read in full |
| R54 independent review | `reviews/V3-RESEARCH-ARCH-001-R54-INDEPENDENT-REVIEW.md`, 102 lines, read in full |
| R48 independent review | blob `bf74ac629e0927c4bd09d4e024d6d1b777037ed4` on `review/V3-RESEARCH-ARCH-001-R48-independent-review`; L01 to L05 read |
| R49 report | `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R49-REPORT.md` (192 lines), sections 5 to 10 read |
| R49 independent review | blob `58cbb945e2d23d3dbbf8a65a59dc532f8bba33db` on `review/V3-RESEARCH-ARCH-001-R49-independent-review`; verdict, limitations and section 5 read by keyword search, not read end to end |
| R51 report | `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R51-REPORT.md` (written by me; not re-read in full) |
| R51 independent review | not read in this task; R53 section 2 cites it (blob `e9d75e4a37d098a2a8d4d2528decb471f0f176d5`); I did not verify that blob |

All specification clause references below are to the R50-C1 file and give its line numbers at this blob. All line numbers for the R48 SQL in sections 4.4 to 4.7 refer to the start-HEAD file (blob `73f06530ff1c1e6df21ed74e6ac63b5817bc4123`, before this task's comment edit, which adds six lines above the function).

## 2. Interpretation notes and the R49 discrepancy (read first)

1. **Base wording.** See section 1.
2. **R49 runtime evidence versus R53-F07 and the task wording.** R53-F07 states "no F4 runtime behavior evidence exists", R53 section 5 marks R48-L03 as "partially superseded only for function creation", and this task says R51 was "function creation evidence only". For R51 that is correct. But the repository also holds the R49 report: on one disposable PostgreSQL 18.7 cluster, with a reduced test-only fixture, it reports executing the **unchanged R48 function** against the full R1 to R9 matrix including rows 11a, 11b, 15a and 18a, real overlapping-session concurrency checks, ownership and privilege checks, and the contract's own candidate guard and deferred-constraint triggers (final run 88 of 88 checks; two mutated copies produced 10 and 2 failures; report sections 5 to 8). Its independent review gave PASS WITH LIMITATIONS. The pinned specification itself says so (§7.4a item 7, line 1461: "R49 exercised the F4 behavior matrix and concurrency checks on PostgreSQL 18.7/READ COMMITTED using its test-only fixture"). R53 does not mention R49 in its readiness table, and its F07 and L03 statements are therefore incomplete.
   I did not treat that as permission to widen the task. I report the discrepancy, I use R49 as retained reported evidence where it answers a finding (not as verified fact: raw output was not retained, and I did not rerun anything), and the SQL comment (section 5) says only what the reports say. This differs from the task's instruction "do not claim runtime behavior was tested": I make no claim of my own; I cite the R49 report and its review status. If ChatGPT disagrees with naming R49 in the source comment, the two lines are easy to drop in a follow-up.
3. **What R49 does not cover (unchanged).** The fixture is a subset; the complete schema, `artifact_slot_event` and `check_slot_state`, F1 to F3 and F5, other PostgreSQL versions, isolation levels other than READ COMMITTED, and a production role layout are NOT VERIFIED (R49 report §10; review §5).

## 3. Findings table

| # | Finding | Disposition | One-line basis |
|---|---|---|---|
| 1 | R53-F02 / R54-L02: F4 implementation/status inventory | **Resolved by existing evidence for the inventory; append-only status clarification recommended** | R48 source exists; R49 reports fixture execution; R51 reports creation only; IB-05 and IB-18 are historical snapshots (section 4.1) |
| 2 | R54-L01: SQL comment omits §7.4a, §9.2a, §10 | **Resolved** by comment-only edit | Comment now names the three sections (section 5) |
| 3 | R54-L02: historical NOT PARSED / NOT EXECUTED comment | **Resolved** by comment-only edit | Original line kept, dated and scoped; R49 and R51 cited as reported evidence; limits stated (section 5) |
| 4 | R53-F03 / R48-L04: restore-barrier ordering | **Not a documentation clarification: requires a clearly framed Owner decision** | The contract states two different serialization guarantees (section 4.4) |
| 5 | R53-F04 / R48-L05: D-2 omits an `is_current` re-read | **Remains a bounded limitation; harmless under the contract's own invariant; no demonstrable defect** | No decision step uses it; deferred check enforces the equality; R49 L05 observation (section 4.5) |
| 6 | R53-F05: `op_result` payload | **Remains a bounded limitation (provisional implementation choice)** | Only `result_code` is contractually fixed for F4; no consumer outside the test harness (section 4.6) |
| 7 | R53-F06: defensive integrity exceptions | **Mapped: three impossible-by-contract plus one contract-specified safety net; none exercised by R49** | Section 4.7 |

## 4. Dispositions in detail

### 4.1 Finding 1 — F4 status inventory (R53-F02, R54-L02)

What exists, and what each piece establishes:

| Item | Exists | Establishes | Does not establish |
|---|---|---|---|
| R50-C1 specification | OWNER-APPROVED (DL-058) | the current normative contract | implementation or execution (DL-058 and the document header say so) |
| R48 SQL `sql/rss_transition_artifact_attempt.sql` | yes; 148 lines at the start HEAD; executable text 131 lines, sha256 `285b44ce5a4060f37439744b3405a56e8b22e5264e31d901cf724ed6ff9fb76c` | an isolated function source | a migration or a complete schema |
| R48 offline tests | 19 tests, run by me after the R55 comment edit: 19 passed | static source properties; comments are stripped before every check (test file lines 7 to 8, 34, 51) | PL/pgSQL behavior |
| R49 | reported (88 of 88; matrix; concurrency; guards) | fixture-subset behavior on one PG 18.7 cluster, READ COMMITTED | full schema, F1 to F3 and F5, other versions or isolation levels; raw output not retained |
| R51 | reported (order; both queries literal; cleanup) | the DL-053 sequence, and creation as `rss_owner`, on one cluster | invocation, behavior, other clusters |

Specification lines that are historical snapshots and must not be silently superseded (the blob is pinned by DL-058): §12.A IB-05 (line 2249: "F4 `transition_artifact_attempt` body"), IB-15 (line 2259) and IB-18 (line 2262: "…have not been executed from this text; R49 exercised the grant and function creation only inside its test fixture. NOT VERIFIED"). IB-18 also pre-dates R51.

**Recommendation (append-only, not applied).** ChatGPT records, in the existing state records or a new reviewed status note, one status sentence per row of the table above, with the exact limits, and states that §12.A is a status snapshot as of its publication. I did not edit `CURRENT_STATE.md`, `NEXT_ACTIONS.md`, `DECISION_LOG.md` or the specification.

### 4.2 Finding 2 — section traceability (R54-L01)

Appropriate as a comment-only change, because the three sections exist and carry the DL-053 text: §7.4a (line 1403), §9.2a (line 2171) and §10 (line 2179, creation-order step 1). Applied; see section 5.

### 4.3 Finding 3 — historical status comment (R54-L02)

Appropriate as a comment-only change. The R48 statement was true when written (R48 report, date 2026-12-27, "NOT PARSED and NOT EXECUTED"). The original line is kept, labelled historical and dated, and a separate update states R49 and R51 as reported evidence and their limits. Applied; see section 5.

### 4.4 Finding 4 — restore-barrier ordering (R53-F03, R48-L04)

**Clauses, with the R48 source order.**

| Clause | Text (paraphrase of the cited line) | Barrier relative to locks |
|---|---|---|
| §7.4 P0 item 1 (line 1383) | `rss.barrier_open()` must be false, else `REJECTED_RESTORE_BARRIER`; "reads only" | before item 2 (line 1384, acquire locks) |
| §7.9a D-1 (line 1871) | "P0: restore barrier closed → R1; Existing common prologue; reads only" | before D-2 (resolve and lock) |
| §7.9a F matrix row 1 (line 1936) | "any; restore barrier open → R1, first step that decides D-1" | applies to every attempt id, including an unknown one (M01b, M01c) |
| §3 lock order (line 327) and §7.4 item 2 | slot → attempt → generations ascending by id → barrier rows | barrier rows last |
| §6.6 (line 1002) | the barrier blocks writers "only because every writer function checks `barrier_open()` under the slot lock" | under the slot lock |
| §8.1 (line 2133) | "every function checks `barrier_open()` under the slot lock" | under the slot lock |
| §7.13 / §6.6 | opening the barrier needs a procedural writer-stop; the database cannot stop a writer already in flight | |
| R6 `record_outcome` (line 2046) | P0 listed as step 1 of checks run "after locking" the evidence slots | after locking |

R48 source: the barrier is the first statement (file line 42, `IF rss.barrier_open() THEN`); the first lock is the slot `FOR UPDATE` at lines 55 to 58. `barrier_open()` is a plain read in the contract (line 1300; it takes no lock).

**Can it be reconciled by documentation alone?** No. The accepted D-1 order and matrix row 1 fix the observable result for "barrier open and unknown attempt" (R1, not R2), and R49 confirmed that behavior in a single session (M01a to M01c). The §6.6 and §8.1 prose would, read literally, describe a check made after the slot lock. These are different serialization guarantees, not two spellings of one. Which one is intended is the architecture/concurrency question the task reserves for the Owner. I do not choose.

**Exact alternatives (for the Owner; I recommend none):**

| | Meaning | Effect on results and matrix | Effect on the contract text |
|---|---|---|---|
| **A** | Keep D-1 first and no second check. The barrier is a start-of-call gate; writers already in flight are covered only by the procedural writer-stop of §6.6. | none (R48 and R49 unchanged) | amend §6.6 and §8.1 so they no longer say "under the slot lock" |
| **B** | Check the barrier only after the slot lock | `REJECTED_RESTORE_BARRIER` can no longer be returned for an unknown attempt id (R2 comes first), so matrix row 1 and rows M01b, M01c change | amend D-1 and P0 order; R48 would need a source change |
| **C** | Keep D-1 and repeat the check under the slot lock | results unchanged (both checks return R1); one extra read | add a step to D-1 to D-9; R48 would need a source change |

Points bearing on the choice (not a recommendation; the first is reasoned from the isolation level, not tested): at READ COMMITTED a barrier opened and committed after F4's first read and before F4 commits is not seen under A; R49 tested the barrier only inside rolled-back transactions and did not test a barrier opened while F4 waits for the slot lock (R49 report §10; review §5 item 5).

**Minimal Owner question.** "Is the restore barrier a start-of-call gate (A), or must it also be observed under the slot lock (B or C)?" Until it is answered no concurrency claim should say that the barrier serializes with F4.

### 4.5 Finding 5 — D-2 `is_current` re-read (R53-F04, R48-L05)

**Clauses.** §7.9a D-2 analysis item 2(c) (line 1884): the attempt is locked "and re-read … its `fence_token`, `is_current` and latest transition under the slot lock". R48 (file lines 65 to 68) selects `artifact_key` and `fence_token`; the latest transition is read at lines 80 to 84; `is_current` is not selected.

**Where `is_current` is used by F4 decisions.** Nowhere. D-3 compares the fence (line 1873), D-4 and D-5 use the latest state, D-6 the supplied reason, D-7 the slot state, D-8 the slot fence, D-9 writes. The only use is the write at D-9 (`is_current := false` for a closing edge, R48 lines 140 to 144).

**Invariant that makes the re-read redundant.** `check_attempt_current_flag` (lines 1251 to 1261) raises unless `is_current` equals "latest history state is `CREATED` or `RUNNING`". It is attached as a deferred constraint trigger to both the attempt table (`AFTER INSERT OR UPDATE`) and the history table (`AFTER INSERT`) (§7.3 lines 1367 and 1368; R49 D01). `guard_projection` (lines 1224 to 1226) allows only `is_current` true to false. So in any committed state the flag is derivable from the latest state that R48 already reads. The unique index `artifact_attempt_one_current_ux` (line 792) is a separate guarantee.

**Retained runtime observation.** R49 L05: "a committed state with latest state in {CREATED, RUNNING} and `is_current` false cannot be created (deferred check rejects it)", with the explicit proviso "this holds only while the deferred checks are installed". R49 also reports checks G06, G07 and D02 to D05 on the deferred path.

**Classification.** Not a demonstrable defect; harmless under an existing invariant; the invariant is a candidate trigger design (IB-15) exercised by R49 only in a reduced fixture. I did not invent a predicate. The text discrepancy (D-2(c) names a read that no step uses) can be closed by an append-only clarification that the `is_current` re-read is non-decisional; whether to add it is ChatGPT's call. No Owner decision is needed unless a future change makes F4 depend on `is_current`.

### 4.6 Finding 6 — `op_result` payload (R53-F05)

**Contractually fixed (specification).** The composite type has six fields (line 419 to 426: `result_code`, `artifact_attempt_id`, `artifact_generation_id`, `fence_token`, `incident_id`, `detail_code`, the last "allow-listed explanation, never free text"); "conflict outcomes are RETURNED; only integrity violations … RAISE" (the type comment and §7.4 item 4); and, for F4, the nine `result_code` values R1 to R9 (§7.9a C, DL-048). Nothing in §7.9 or §7.9a states which of the other five fields F4 populates (searched: `detail_code`, `echo`, `payload`).

**Repository producers and consumers (current HEAD `059e6f7…`, tracked files).** Searched with `git grep -n -I -E 'rss\.op_result|op_result' -- ':!*.md'` and `git grep -l -I 'transition_artifact_attempt' -- ':!*.md'`:

- Producer: `sql/rss_transition_artifact_attempt.sql` only (ten `RETURN ROW(…)::rss.op_result` statements; lines 43 to 146).
- Test/consumer-like files: `sql/test_rss_transition_artifact_attempt.py` (static: line 137 asserts every return is a full six-field row), `sql/r49_f4_pg_lab_harness.py` (reads `result_code` and `artifact_attempt_id`, lines 82 and 88), `sql/r49_f4_fixture_1_schema.sql` (defines the type) and `sql/r49_f4_fixture_3_grants.sql` (grant).
- No production-code consumer: no match in any other tracked non-Markdown file, and the 38 tracked Markdown files that mention the function are design text, tasks, reports, reviews or state documents (design-only references, not callers). The earlier B.R search record in the specification (0 executable matches at its own commit) is consistent but was not re-run by it for this commit; mine is the current-HEAD search.

**Observed shape (R49 §6, reported).** R1 and R2 return only `result_code`; R3 to R9 return `result_code` and the attempt id echo; the other four fields were NULL in every observed row.

**Classification.** `result_code` is fixed; the rest is a provisional R48 implementation choice (R48-L02, restated in the SQL header lines 15 to 16). No consumer need was demonstrated, so no expansion is proposed and none needs an Owner decision now. Before a real caller is written, either the shape is documented as a caller contract or a consumer-driven proposal is prepared.

### 4.7 Finding 7 — defensive integrity exceptions (R53-F06)

R48 raises `integrity_constraint_violation` in four places. None is exercised by R49 (a search of the harness for integrity, missing or disappearing rows finds only a setup-query failure at line 46), so each classification rests on contract text and the candidate DDL, not on a runtime run.

| R48 lines | Condition | Invariants that exclude it | Classification |
|---|---|---|---|
| 59 to 62 | slot row missing after the attempt row was found | `artifact_production_attempt.artifact_key` is `NOT NULL` with a foreign key to the slot (§6.2); `slot_no_delete` and `slot_no_trunc` (§7.3, lines 1349 and 1352) deny DELETE and TRUNCATE | **impossible-by-contract** while those are installed; the contract itself names an absent slot "an integrity fault reported as an error with no write, not a result code" (D-2 analysis 2(b), line 1884) |
| 69 to 72 | attempt row gone between the unlocked read (D-2(a)) and the locked re-read (D-2(c)) | `attempt_no_delete` and `attempt_no_trunc` (lines 1350, 1353); history rows reference the attempt | **impossible-by-contract** while installed. The contract does not separately name this outcome for (c); R48 handles it as an integrity fault, in line with the "same kind of integrity fault" wording used for (d) |
| 75 to 78 | re-read attempt's `artifact_key` differs from the locked slot's | `guard_projection` forbids any update of the attempt other than `is_current` true to false (lines 1224 to 1226); D-2(d) (line 1884) | **intentional integrity-fault handling**, explicitly specified as the "documented safety net if the guard were not implemented as drafted" |
| 85 to 88 | no history row for the attempt | F1 step 12 inserts the attempt and its `CREATED` transition together (line 1494); with the deferred check, an attempt row with no history makes `v_hist` NULL, so `v_cur IS DISTINCT FROM (NULL IN (…))` is true and the commit raises (lines 1255 to 1257, reasoning from the function text; not run by me) | **impossible-by-contract** if F1 is implemented as specified and the deferred trigger is installed; reachable only through an out-of-band insert or a missing trigger. F1 is IB-01 (not implemented), so the first half of that premise is design-only |

I do not convert any of them to an R1 to R9 result. "Not decidable from current design evidence" applies to one thing only: the exact set of conditions under which the guards would be absent in a real installation, which depends on the complete schema (IB-12, IB-15).

## 5. Source change (comment only)

File: `sql/rss_transition_artifact_attempt.sql` (leading comment only).

| | Blob |
|---|---|
| before (`059e6f7…`) | `73f06530ff1c1e6df21ed74e6ac63b5817bc4123` |
| after (`e09893d…`) | `12b193169ea1f2f18292cf64cbeb1372e73d4aab` |

Changed lines (before to after): old line 3 (one comment line) became new lines 3 and 4; old line 5 (the `STATUS:` line) became new lines 6 to 11 (the original sentence kept, prefixed "STATUS (historical, as written by R48 on 2026-12-27)", followed by a five-line "STATUS update (R55, 2026-12-28 …)" block). The section list now includes §7.4a, §9.2a and §10 and says they hold the DL-053 bootstrap prerequisite. Totals: 8 insertions, 2 deletions. The update block says that R49 reports fixture execution of this unchanged function (independent review PASS WITH LIMITATIONS), that R51 reports creation as `rss_owner` after the DL-053 grant without invocation, that neither establishes the complete schema, F1 to F3 and F5, another PostgreSQL version or a production role layout, and that the evidence was not re-run. It points at the two reports by path.

**Executable body identity (compared by hash and size, not by eye).** Text from the line starting `CREATE OR REPLACE FUNCTION` to the end of the file:

| Version | Lines, bytes | sha256 |
|---|---|---|
| `HEAD` before (`059e6f7`) | 131, 6078 | `285b44ce5a4060f37439744b3405a56e8b22e5264e31d901cf724ed6ff9fb76c` |
| working tree after | 131, 6078 | `285b44ce5a4060f37439744b3405a56e8b22e5264e31d901cf724ed6ff9fb76c` |

Additionally, `diff <(git show HEAD:… | grep -v '^--') <(grep -v '^--' …)` printed nothing: every line not starting with `--` is identical.

**Existing offline test command (allowed because the change touches comments that the tests strip):** `python3 -m pytest -q -p no:cacheprovider sql/test_rss_transition_artifact_attempt.py` run once, after the edit: `19 passed in 0.02s`, exit 0. No baseline run before the edit was made in this task (the identical file text below the header was already established by R54's two runs, 19 passed each); no assertion was changed or added.

## 6. Diff scope and checks

- Code commit `e09893d…`: one path, `sql/rss_transition_artifact_attempt.sql`, status `M`. Its complete staged diff (21 lines) was displayed untruncated and read in one range, 1 to 21.
- This report is the only other path; it was added in the next commit.
- Privacy grep (standard forbidden-literal list) on the SQL file: no match, exit 1; the same on this report before commit (see the Owner message).
- No other source, test, state, decision or design file changed.

## 7. Unavailable evidence and limitations

- No raw output of R49, R51 or the offline tests from earlier runs is retained; the R49 and R51 results are Claude-reported with independent report review (PASS WITH LIMITATIONS), not independently reproduced. This report does not repeat them as verified facts.
- I did not read the R51 independent review or R49 review end to end (section 1); the R51 independent review blob in section 1 is as cited by R53, not verified.
- Line numbers cited for the specification refer to blob `1f02e388…` as read here; they are not stable if the document changes.
- Finding 7's fourth row and the IB-01 premise rest on reasoning from candidate DDL and design text.
- The pre-commit hook printed no visible result; no hook pass is claimed.
- Nothing here approves deployment or execution (DL-058 approves the specification only). No database, Lab or runtime step was taken, and none is authorized by this task.

## 8. Next safe action

1. ChatGPT independent review of this report and the one comment-only commit; decide whether the R49 sentence in the SQL comment stays.
2. ChatGPT records the append-only status clarification of finding 1 (including R49), outside the pinned specification.
3. **Owner question (single, framed above):** barrier as start-of-call gate (A), or also observed under the slot lock (B, C)?
4. Only after that, and only with a separate explicit Owner authorization (R49 and R51 authorizations ended), would an R56 behavioral task be defined; it is not started here.
