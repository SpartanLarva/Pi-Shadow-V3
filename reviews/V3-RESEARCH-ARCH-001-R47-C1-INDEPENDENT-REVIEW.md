# V3-RESEARCH-ARCH-001-R47-C1 — Independent Review

**Review status:** PASS WITH LIMITATIONS  
**Reviewed task commit:** `5a0945f480a4e01df3fb20eb41882312d7f76c33`  
**Execution-start HEAD:** `c7250c4eaf26b91092c606b2a0187161db67bf79`  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R47-C1-f4-policy-corrections`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R47-C1-independent-review`  
**Scope:** R47-C1 corrected design draft and Channel B report; documentary/design review only.

## 1. Executive finding

R47-C1 resolves the four blocking/evidence findings from the R47 independent review. The corrected draft now applies DL-045 consistently to all terminal states, gives a feasible slot/attempt lookup and lock sequence, makes the source search reproducible, and distinguishes retained evidence from session-only or Owner-reported check status.

**Verdict: PASS WITH LIMITATIONS.** The corrected draft is suitable to proceed to the remaining Owner decisions. It remains **PROPOSED — NOT APPROVED**. This review does not approve any result token, reason value, schema choice, implementation, SQL/DDL, database access, Lab/runtime activity, deployment or Production action.

## 2. Commit and scope verification

GitHub compare from the exact execution-start HEAD `c7250c4eaf26b91092c606b2a0187161db67bf79` to task commit `5a0945f480a4e01df3fb20eb41882312d7f76c33` returned:

- 1 commit ahead, 0 behind;
- exactly two paths, both `added`:
  - `reviews/V3-RESEARCH-ARCH-001-R47-C1-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-CORRECTED-DRAFT.md` (2301 lines);
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C1-REPORT.md` (108 lines).

A compare from the execution-start HEAD to the current task-branch ref returned the same one-commit/two-path result. Since both deliverables are additions, no existing task-branch file was modified by this task commit. This includes the original R47 draft/report, R46 draft, task file and decision log.

The task branch was not merged. No change was made to `main` or `development/v3-build` by this review. Their exact live heads were not independently established by this compare and are not asserted here.

## 3. Findings against R47-R01–R47-R04

### R47-R01 — DL-045 applies to every terminal state

**Resolved.**

The corrected taxonomy and check order explicitly apply the DL-045 predicate to `SUCCEEDED`, `FAILED` and `ABORTED`, after the normal fence check:

- same terminal target and null-safe exact reason equality → R4 replay, no write;
- same terminal target but different reason → R5 reason mismatch, no write;
- a different terminal target → R6 illegal edge, no write.

For `SUCCEEDED`, the recorded reason is NULL because F3 writes no reason; therefore `SUCCEEDED → SUCCEEDED` with `p_reason = NULL` is the replay, while a non-NULL supplied reason is a mismatch. A request to move a `SUCCEEDED` attempt to another terminal state is an illegal transition.

The F4 first-write edge set remains exactly:
`CREATED→RUNNING`, `CREATED→FAILED`, `CREATED→ABORTED`, `RUNNING→FAILED`, `RUNNING→ABORTED`.
`RUNNING→SUCCEEDED` is not added to F4. The replay-success token remains unprescribed, as DL-045 requires. O-4 is withdrawn; the historical R47 O-4 wording is explicitly superseded in the carried-forward R47 history sections.

### R47-R02 — feasible slot/attempt lookup and lock order

**Resolved with a design-level limitation.**

D-2 now specifies:
1. non-locking lookup of the attempt's `artifact_key` by attempt ID;
2. lock the slot;
3. lock and re-read the attempt under the slot lock;
4. revalidate that the re-read attempt still references the locked slot.

The sequence preserves the stated `READ COMMITTED` and global slot → attempt → generations → barrier lock order. Unknown attempt returns R2 without a write. A missing referenced slot or an impossible relationship mismatch is treated as an integrity fault, not silently mapped to a normal result. The fence and state checks use the re-read attempt.

The draft's basis for immutable `artifact_key` is specific: NOT NULL FK to the slot, the guarded-projection trigger rejects changes to every attempt column other than the allowed `is_current` true→false update, and deletion/truncation are denied. This establishes immutability **as drafted**, not as a verified running database property. The guard remains CANDIDATE PL/pgSQL, NOT PARSED and NOT EXECUTED (IB-15). The corrected draft states that limitation accurately and does not invent a new schema mechanism.

The same unstated attempt-ID lookup gap in F2 and F3 is disclosed but left unchanged, consistent with R47-C1's bounded scope.

### R47-R03 — reproducible source-search record

**Resolved as a documentary evidence requirement.**

§7.9a B.R identifies the searched commit, exact `git grep`/inventory commands, file classes, exclusions, limitations and observed counts. It distinguishes 0 executable/non-Markdown matches across 300 tracked non-Markdown files from 23 Markdown design/task/report/review/state references. The record also states that there are no tracked `.sql` or `.sh` files and qualifies the limitation of literal-term searches and tracked-file-only scope.

The search is reproducible from the named commit. The report preserves the observed counts and command record, but not a raw terminal transcript; the actual execution of those commands is therefore reported by Claude rather than independently re-run from this review environment.

### R47-R04 — original R47 post-report check evidence

**Resolved with explicit evidence qualifications.**

The R47-C1 report separates:
- privacy-scan outputs it says were displayed in the original R47 session (session record only, not committed);
- the two-path listing shown in that session (path-list evidence only);
- the original R47 full staged-content review, which was NOT RUN;
- the original R47 pre-commit hook, which is INFERRED from the configured hook path and successful non-bypass commit, not directly evidenced by retained hook output;
- the Owner's later status statement, which is not counted as command evidence.

This is the correct treatment: it does not rewrite the original R47 report or upgrade an inference into a verified check.

For R47-C1's own final checks, the Channel B report accurately says they had not yet run when it was written and points to the accompanying Owner message. The Owner subsequently reports clean privacy scans for both files, review of the draft delta and staged-diff metadata (`--name-status` and `--stat`), and a pre-commit hook pass without bypass. Those outcomes are Owner-reported; raw command output is not retained in the repository. The message does not establish that the full `git diff --cached` content was reviewed before the commit. The draft-to-draft content delta was reported as fully read before staging. This remains a minor process-evidence limitation under `CLAUDE.md` §3, not a defect in the F4 policy semantics.

## 4. Policy and boundary checks

The corrected draft preserves the governing decisions:

- **DL-044:** no replacement/supersession, different-digest recovery replacement, automatic lease expiry, takeover or reassignment in the initial profile; P-33/P-36 remain deferred/inactive and P-37 remains a proposal.
- **DL-045:** exact terminal-state-and-reason replay semantics; no new history event; result token unprescribed.
- **DL-046:** both a general rejection taxonomy and bounded ordinary F4 reason allow-list are required, but exact vocabularies remain unapproved.

The caller-supplied F4 allow-list remains distinct from F5's internal `CONFLICT_HOLD_OPENED` write. `CONFLICT_HOLD_OPENED` remains in the stored reason set but outside the caller allow-list. `REPLACEMENT_TARGET_LOST` remains excluded from the caller and stored sets in the initial profile. No unsupported fine-grained producer reason is invented; the proposed ordinary values are minimal and explicitly Owner-reserved.

The draft and report state that SQL parsing/execution, database activity, tests, Lab, runtime, guarded-data access, external retrieval and Production activity were NOT RUN / NOT ACCESSED. Nothing in this review changes that boundary.

## 5. Minor report issue and remaining Owner decisions

**R47-C1-R01 — MINOR: next-step wording overstates dependency between Owner choices.**

The report recommends an Owner decision on O-1, O-2 and O-3, then says “the others follow from them.” That is not established. O-5 (`CREATED→RUNNING` during `CONFLICT_HOLD`) and O-7 (whether `→RUNNING` accepts only NULL reason) are independent policy choices. O-6 (allow-list enforcement location) is a separate schema/enforcement choice informed by the caller/stored sets, but is not automatically settled by O-1–O-3.

This does not undermine the corrected draft: all six genuinely open choices are listed with alternatives/consequences in §7.9a G. The next Owner decision package should keep O-1, O-2, O-3, O-5, O-6 and O-7 explicitly visible, even if they are decided in stages.

The current choices are:
- **O-1:** exact ordinary reason values and whether values are paired to FAILED/ABORTED;
- **O-2:** names and distinction (or deliberate sharing) of replay-success and first-write-success result tokens, plus proposed rejection names;
- **O-3:** replay-before-reason-validation (the proposal, which preserves DL-045) versus validation-first (which narrows DL-045 unless DL-045 is amended);
- **O-5:** reject or permit `CREATED→RUNNING` while the slot is in `CONFLICT_HOLD`;
- **O-6:** function-internal versus storage-level allow-list enforcement, with the stored set including F5's internal reason if storage-level enforcement is selected;
- **O-7:** require NULL for `p_reason` on `CREATED→RUNNING` versus ignoring a non-NULL value.

No choice is made by this review.

## 6. Conclusion and next action

R47-C1 satisfies the substantive correction criteria and is accepted as a **PASS WITH LIMITATIONS** documentary successor to R47. The remaining limitations are explicit and do not authorize implementation:

1. `artifact_key` immutability depends on candidate guard text that has not been parsed or executed;
2. source-search counts and local check outcomes are reported, but raw terminal outputs are not retained in the repository;
3. the full staged-content review before the R47-C1 commit is not evidenced by the Owner's described `--name-status`/`--stat` checks;
4. O-1, O-2, O-3, O-5, O-6 and O-7 remain Owner-reserved.

**Next action:** present the six open choices as one bounded Owner decision package (or explicitly stage them without implying that O-5/O-7 follow from O-1–O-3). Only after the required decisions and a separate authorization may a later task consider implementation. No implementation or production-affecting action is authorized by this review.

## 7. Non-activity

This review is documentary only. It changes no task-branch file, accepted decision, SQL, schema, grant, source code, database, Lab, runtime, guarded data, deployment or Production state. No tests were run.
