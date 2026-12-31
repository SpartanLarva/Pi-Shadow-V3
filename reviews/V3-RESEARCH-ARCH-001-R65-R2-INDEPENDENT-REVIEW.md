# R65-R2 independent review — F2/F3 successor contract revision 3

**Review branch:** `review/V3-RESEARCH-ARCH-001-R65-R2-independent-review`  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R65-R2-o1-reference-and-barrier-consistency`  
**Reviewed task HEAD:** `4f0f7a89a173c3d266b8fad698685037ec8b0727`  
**Execution-start HEAD:** `5a652c4f298319f71e54c538c8ef173973db53b2`  
**Verdict:** **PASS WITH LIMITATIONS — DOCUMENTATION CONTRACT CORRECTION ACCEPTED FOR THIS REVIEW SCOPE**  
**Scope:** independent documentation, decision-traceability and Git change-set review only. No SQL parsing/execution, tests, PostgreSQL, Lab, runtime or data access.

## 1. Recovery receipt

- Repository: `SpartanLarva/Pi-Shadow-V3`
- Active task: independent review of R65-R2.
- Next concrete action: reconcile the small R65-R2 change-record/report inconsistency identified in §5; then continue with the separate Owner decisions for O-3–O-8 and F2/F3 `rss.op_result` field mapping.
- Material limitations: O-2 remains BLOCKED; the F2/F5 PL/pgSQL rollback mechanism and sentinel uniqueness remain NOT VERIFIED in the target schema/runtime; NEXT_ACTIONS item 135 remains stale because of the reported LINK001 hook block.

## 2. Change-set and provenance verification

GitHub compare from R65-R2 execution-start HEAD `5a652c4f298319f71e54c538c8ef173973db53b2` to task HEAD `4f0f7a89a173c3d266b8fad698685037ec8b0727` confirms **1 commit ahead, 0 behind**, exactly three changed paths:

- `CURRENT_STATE.md`: modified, +8 lines;
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R65-R2-REPORT.md`: added, 56 lines;
- `reviews/V3-RESEARCH-ARCH-001-R65-R2-F2-F3-SUCCESSOR-CONTRACT-3.md`: added, 625 lines.

The task commit is `4f0f7a89a173c3d266b8fad698685037ec8b0727`, parent `5a652c4f298319f71e54c538c8ef173973db53b2`.

The earlier R65 contract is unchanged at blob `daac59d49493b1210ddf1f744f31e59c2dde41f1`; the R65-R1 successor is unchanged at blob `96efb2118a2abeaff5e1ef9dec5d24badc30c154`. The current R65-R2 successor blob is `5f99b30ad3f747f4277a315b29f1166d2c6bc172`; the Channel B report blob is `dafb3018a5e04cdbc65e8afe398df8ffc72305e7`.

A line-based comparison of CONTRACT-3 against the R65-R1 successor yields 25 change hunks. The observed changes correspond to the revision header/provenance, R65-R2 change record, DL-074 predicate/reference selection, removal of the unreachable equal-digest branch, DL-059/DL-063 barrier clarification, F2/F3 fault-state case wording, and Owner-status update. No unrelated code, SQL, schema or decision-log change is present in the R65-R2 task commit.

## 3. Positive findings

### DL-074 and O-1

The successor correctly applies DL-074:

- Compare the candidate digest against every other persisted generation of the same `artifact_key`, regardless of generation state.
- Any differing digest triggers F5 conflict hold.
- The reference is the smallest `artifact_generation_id` **among the differing-digest generations only**.
- Same-digest generations are excluded from the reference minimum.
- The example `g1=A, g2=B, candidate=A` correctly selects `g2`.

The predicate is coherently defined in §11.2 and is reused in F2-13/F2-14/F2-15 and the case matrix. §11.1 no longer repeats a second digest comparison or retains the unreachable equal-digest continuation. This resolves the O-1 ambiguity and the prior minor consistency finding.

### DL-059 / DL-063 and F2-D-03

The successor correctly treats the DL-059 writer-drain protocol as the normal guarantee: admission stops, already-started writer transactions finish, then the barrier opens. It correctly notes that DL-063 places P0 at function entry for F1–F8.

The previously described barrier-open-between-F2-P0-and-F5-P0 sequence is no longer represented as a supported compliant concurrency schedule. F2-D-03 is explicitly a fault-injection / drain-violation test. The F2/F5 atomic rollback boundary and exact public `REJECTED_RESTORE_BARRIER` result are retained as a defensive fail-safe. DL-059 and DL-063 are not changed.

The parallel F3 wording in §12.5 was also corrected so it does not retain the old invalid concurrency narrative. F3's behavior is unchanged: it writes nothing before F5 and returns the F5 refusal unchanged.

### Scope and remaining decisions

- O-2 correctly remains **BLOCKED** under DL-073's strict evidence condition. The successor does not invent an adapter, trusted caller, kind-contract source, registry, schema field or trust boundary.
- O-3–O-8 and F2/F3 `rss.op_result` field mapping remain explicitly Owner-pending; recommendations are not silently promoted to decisions.
- No SQL, DDL, tests, database, Lab, runtime, real-data or Production activity is claimed or authorized by R65-R2.
- NEXT_ACTIONS item 135 remains stale. The task report accurately discloses the LINK001 blocker and does not claim the file was updated or the hook bypassed.

## 4. Verification limits

This review independently verified the GitHub compare, changed paths, parent/HEAD relationship, decision text and prior-contract blob identities. It reviewed the relevant successor clauses and the report.

No SQL parse, test, PostgreSQL, Lab, runtime, concurrency, real-data or Production action was performed. In particular:

- PL/pgSQL sub-block rollback semantics have not been verified in this exact schema/function implementation;
- lock-release behavior, deferred-trigger effects and sequence/UUID-default effects for the proposed rollback boundary remain NOT VERIFIED;
- uniqueness/non-collision of the private sentinel SQLSTATE remains NOT VERIFIED;
- no F2/F3 implementation exists or is accepted as implementation-ready;
- O-2 remains BLOCKED.

The prior R65-R1 independent review documented the general PostgreSQL 18 PL/pgSQL exception-block rollback premise from official documentation; that documentation-level basis does not verify the exact future F2 implementation or runtime effects listed above.

## 5. Non-blocking finding R65-R2-IR-01 — F3 textual correction omitted from change record

**Severity:** LOW — documentation traceability / report consistency  
**Locations:**
- CONTRACT-3 line 23: R65-R2 change-record row “everything else” says F3 interaction is unchanged.
- CONTRACT-3 line 37: carried R65-R1 “everything else” row says F3 interaction text is unchanged.
- CONTRACT-3 §12.5 (around line 455): the F3 sentence was in fact changed from “only possible if the barrier opened between P0 and the F5 call” to “only possible in a faulted or drain-violating barrier state … not a supported schedule under DL-059.”
- Channel B report line 12 correctly records the additional §12.5 textual change, but report line 19 again says “F3 … text” is unchanged.

This is not a behavioral defect: §12.5's F3 behavior remains the same and the textual correction is appropriate. However, the change record and report contradict their own explanation. Correct the R65-R2 change record to list §12.5 as an additional textual correction and replace “F3 text unchanged” with “F3 behavior unchanged; §12.5 wording corrected for DL-059 consistency.” Make the same distinction in the Channel B report. Do not alter the F3 decision tree or behavior.

This finding is non-blocking for the substantive R65-R2 contract correction but should be reconciled before the successor is used as a clean implementation handoff.

## 6. Verdict and next action

**PASS WITH LIMITATIONS** for the R65-R2 documentation correction:

- DL-074 reference selection is correctly applied.
- The single conflict predicate and removal of the unreachable branch are correct.
- F2-D-03 is correctly classified as fault injection outside the compliant DL-059 drain protocol.
- The defensive F2/F5 rollback boundary and public P0 result are preserved.
- O-2 and the remaining Owner-pending items retain their correct status.

One low-severity documentation traceability correction remains (R65-R2-IR-01). No implementation-ready acceptance is granted. After that wording correction, the next architectural gate remains Owner decisions on O-3–O-8 and the F2/F3 `rss.op_result` field mapping, while O-2 stays blocked until its strict evidence condition is positively met.

No main/development merge or Production approval is made.


## 7. R65-R2-C1 follow-up — R65-R2-IR-01 closed

**Reviewed task HEAD:** `81961b79855ffd8a5bbd18cda881f0a9438e29c2`  
**Follow-up commit:** `81961b79855ffd8a5bbd18cda881f0a9438e29c2` (parent `071bfa50cf38d7fefc5f28ac79f8473cf34c21f7`)

The follow-up compare from the R65-R2 task tip `4f0f7a89a173c3d266b8fad698685037ec8b0727` to `81961b79855ffd8a5bbd18cda881f0a9438e29c2` confirms **2 commits ahead, 0 behind** from the original R65-R2 execution-start HEAD, with the C1 commit changing exactly three paths:

- CONTRACT-3 successor: +2 / -1 lines; adds §12.5 as change-record row 4 and precisely describes F3 behavior/decision tree as unchanged while §12.5 wording differs.
- R65-R2 Channel B report: +1 / -1 line; makes the same distinction in item 5, consistent with the existing Interpretation Notes disclosure.
- New R65-R2-C1 Channel B report: 28 lines.

The commit patch was independently inspected. It contains only the two intended traceability edits and the new report. It does not modify §12 or §13, DL-059/DL-063, decision records, F3 decision logic, signatures, result codes, SQLSTATE mapping or test cases. The R65-R1 historical change record remains untouched. The C1 report's exact changed-path list matches the compare result.

**Finding R65-R2-IR-01: CLOSED.** The change record and report now distinguish textual correction from unchanged F3 behavior. No residual issue remains within this finding. The prior **PASS WITH LIMITATIONS** verdict for the R65-R2 documentation contract is therefore retained and the audit-trail correction is accepted within the documentation-only scope.

**Limits unchanged:** no SQL parse, tests, PostgreSQL, Lab, runtime, concurrency, real-data or Production verification was performed. PL/pgSQL rollback behavior in the exact schema, lock/deferred-trigger effects and sentinel SQLSTATE uniqueness remain NOT VERIFIED. O-2 remains BLOCKED; O-3–O-8 and F2/F3 `rss.op_result` field mapping remain Owner-pending. No implementation-ready acceptance, merge or Production approval is granted.
