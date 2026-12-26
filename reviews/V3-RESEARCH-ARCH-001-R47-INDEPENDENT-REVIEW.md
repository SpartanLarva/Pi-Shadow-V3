# V3-RESEARCH-ARCH-001-R47 — Independent Review

**Review status:** FAIL — CORRECTION REQUIRED  
**Reviewed task commit:** `eb78d7ed2563d9dad7797ba5ca995251cdc3d6fa`  
**Execution-start HEAD:** `b24ed978250a2782cf0da50bc38d556e3a43313f`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R47-independent-review`  
**Scope:** R47 draft and Channel B report only; documentary/design review. No SQL, database, Lab, runtime, tests, implementation or Production activity.

## 1. Executive finding

R47 is a substantial and mostly coherent proposal. It keeps the caller-supplied F4 reason domain separate from the F5 internal `CONFLICT_HOLD_OPENED` write, excludes the deferred P-36 `REPLACEMENT_TARGET_LOST` path, avoids inventing source-backed reason producers, and presents an explicit ordered result taxonomy and 20-scenario matrix.

However, the draft does not fully preserve the already accepted DL-045 semantics. This is a blocking contract inconsistency. The draft also leaves the F4 lock/lookup sequence underspecified in a way that cannot be implemented literally. R47 should be corrected and re-reviewed before any Owner decision on the proposed vocabulary or any implementation task.

## 2. Findings

### R47-R01 — DL-045 terminal replay is narrowed without authority

**Severity:** CRITICAL — blocks acceptance.

**Locations:** §7.9a C (R4), §7.9a D-4/D-5, §7.9a F (scenarios 10–11), §7.9a G (O-4).

DL-045 states that, after the normal fence/authority checks:
- if the attempt is already in the requested terminal state and its recorded reason exactly equals `p_reason`, the call is a successful replay with no write;
- if the terminal state matches but the reason differs, reject as a reason mismatch;
- if the current terminal state differs from the requested terminal state, reject as an illegal transition.

The accepted wording does not restrict this semantic rule to terminal states that F4 itself originally writes. R47 D-4 limits replay to `FAILED` and `ABORTED`, while O-4 leaves the `SUCCEEDED` case Owner-reserved and scenario 11 classifies `SUCCEEDED → SUCCEEDED` as R6.

That is not a neutral open choice: it narrows DL-045. The R47 draft itself says F3/F3R writes `RUNNING → SUCCEEDED` with no reason, and the transition table permits a NULL reason for that state. Therefore, for an already-`SUCCEEDED` attempt, a request for `SUCCEEDED` with `p_reason = NULL` meets DL-045's exact-state/exact-reason replay condition. A non-NULL supplied reason should be the reason-mismatch case. A request to move a `SUCCEEDED` attempt to a different terminal state remains an illegal edge. None of this adds `RUNNING → SUCCEEDED` to F4's write edges.

**Required correction:** Reconcile D-4, R4/R5, the scenario matrix and O-4 with DL-045. Do not leave O-4 as an Owner-reserved choice unless the Owner explicitly changes DL-045. The first-write F4 edge set must remain unchanged.

### R47-R02 — D-2 does not define a feasible lock/lookup order

**Severity:** MAJOR — correction required for an implementable contract.

**Location:** §7.9a D-2.

D-2 currently says: “Lock slot, locate the attempt.” F4 receives only `p_artifact_attempt_id`; the slot identity is obtained from the attempt's `artifact_key`. The slot therefore cannot be selected for locking until the attempt has first been located/read. At the same time, the common lock order requires slot before attempt, so locking the attempt first is not an acceptable interpretation.

**Required correction:** State the sequence explicitly: perform the minimum non-locking lookup needed to resolve the attempt's immutable slot/key reference; lock the slot; then lock and re-read the attempt under that slot lock; revalidate the attempt-to-slot relationship before evaluating the fence and state. If the existing contract prescribes another safe sequence, cite it and show how it avoids reversing the global lock order. Keep the unknown-attempt result R2 and all rejection branches no-write.

### R47-R03 — Source-tracing conclusion is not independently reproducible from the report

**Severity:** LIMITATION — evidence quality, not a finding that the conclusion is false.

**Locations:** §7.9a B.1 and Channel B report, “Tests and their actual results”.

The draft and report assert that repository searches across Python, SQL, shell and service files found no implemented F4 caller, wrapper, reason producer or consumer. This is a plausible and appropriately conservative conclusion, but the report does not preserve the exact search terms/commands, searched path inventory or result manifest. It also does not identify which file classes were actually enumerated versus searched by content.

**Recommended correction:** Add a compact, reproducible search record (exact terms and search method; included path/file classes; exclusions; result count or explicit no-match result). Do not manufacture callsites or claim that a design-only reference is executable evidence. This does not require adding a new process or ledger.


### R47-R04 — Final-check evidence in Channel B report is stale/incomplete

**Severity:** MINOR — report correction required for evidence completeness.

**Location:** Channel B report, “Tests and their actual results”.

The report records the privacy scan of the R47 draft as PASS, but says the privacy scan of the report, staged diff, exactly-two-path check and pre-commit hook were “NOT YET RUN when this report was written.” The Owner's accompanying status message says the pre-commit hook subsequently passed without bypass and that privacy checks were clean. That later status is not reflected in the committed report, and no check output or post-report evidence is included in the repository record available for this review.

**Required correction:** If these checks were run after the report was written, update the report with the actual results and evidence/commit context; if not, retain NOT RUN and do not treat the later summary as a recorded test result. Do not rerun checks merely to recreate already-existing evidence.

## 3. Checks that passed

1. **Commit boundary:** comparison from Start HEAD `b24ed978250a2782cf0da50bc38d556e3a43313f` to R47 commit `eb78d7ed2563d9dad7797ba5ca995251cdc3d6fa` reports exactly one commit ahead, zero behind, and exactly two added files:
   - `reviews/V3-RESEARCH-ARCH-001-R47-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-DRAFT.md`
   - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-REPORT.md`
2. **Scope discipline:** R47 does not change signatures, grants, state edges, schema objects, locks or transaction boundaries. The task remains documentary/design-only.
3. **Reason-domain separation:** the proposal correctly keeps F5's internal `CONFLICT_HOLD_OPENED` outside the caller-supplied F4 allow-list while retaining it in the stored reason set; it excludes `REPLACEMENT_TARGET_LOST` under DL-044.
4. **No invented producer evidence:** the proposal explicitly labels the suggested ordinary reasons as contract-derived working values, not implemented producer outputs.
5. **DL-045 core cases:** exact matching reason replay and same-state/different-reason rejection are represented correctly for the FAILED/ABORTED cases; the problem is the unapproved exclusion of SUCCEEDED.
6. **No execution overclaim:** the report correctly says SQL parsing/execution, database, Lab, tests and Production were NOT RUN.

## 4. Required next action

Return R47 to Claude for a bounded documentation-only correction:
- resolve R47-R01 against DL-045 without changing F4's ordinary write edges;
- make the lookup/lock/re-read sequence explicit (R47-R02);
- make the source-search evidence reproducible (R47-R03).

Then ChatGPT should independently review the corrected diff. Until that review passes and the Owner resolves the remaining genuinely reserved choices, the R47 policy remains **PROPOSED — NOT APPROVED**. No SQL/DDL or implementation is authorized by this review.

## 5. Non-activity statement

This review changed no task-branch files, accepted decisions, SQL, schema, grants, source code, runtime, database, Lab or Production state. No tests were run. The review is a documentary assessment only.
