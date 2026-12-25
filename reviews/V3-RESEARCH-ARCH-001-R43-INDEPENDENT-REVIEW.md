# V3-RESEARCH-ARCH-001-R43 — Independent review

**Review status:** PASS WITH LIMITATIONS  
**Review date:** 2026-12-25  
**Reviewed task commit:** `d8c5244551b6e26a359501ff5707760449e66db9`  
**Execution-start HEAD:** `f908f3cfde2220612b8ce92a8baa0e080694912b`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R43-independent-review`

## 1. Executive result

R43 substantially and correctly aligns the PostgreSQL Research State Store design with DL-044. The initial-profile boundary is clear: ordinary matching-finalized reuse remains; same-key/different-digest conflict remains fail-closed; finalized-artifact replacement/supersession and automatic takeover of a stalled attempt are excluded. P-33/P-36 are deferred with the replacement path, P-35 is inactive because it exists only for F1R, and P-37 remains a proposal. R43 does not invent an override or recovery mechanism and does not claim implementation approval.

**Verdict: PASS WITH LIMITATIONS.** The substantive R43 alignment is accepted at the documentary/design level. One current grant comment still describes the deferred P-36 target-loss closure as the purpose of the granted general F4 function without saying that this particular closure path is inactive. A second summary row groups F1R/F3R into the general implementation inventory before separately marking them excluded. Neither changes executable behavior (no SQL was executed), but both should be made unambiguous before the document is used as an implementation reference. A narrowly scoped R44 correction is opened.

This is a paper review only. It does not validate SQL syntax, PostgreSQL behavior, `uuid_send`, concurrency, durability, implementation readiness or runtime behavior.

## 2. Independently verified repository facts

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- R43 branch: `task/V3-RESEARCH-ARCH-001-R43-initial-profile-decision-alignment`.
- R43 commit: `d8c5244551b6e26a359501ff5707760449e66db9`.
- Execution-start HEAD: `f908f3cfde2220612b8ce92a8baa0e080694912b`.
- GitHub compare from the exact execution-start HEAD reports one commit ahead, zero behind, and exactly two added files:
  - `reviews/V3-RESEARCH-ARCH-001-R43-POSTGRES-DDL-INITIAL-PROFILE-DRAFT.md`
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R43-REPORT.md`
- The compare shows no modifications to R37–R42 documents/reviews, task file, state documents, decisions or source code.
- At review time, `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`; `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.
- DL-044 is present and unchanged on the R43 branch.
- Draft status remains **PROPOSED — NOT APPROVED; NOT EXECUTED**.

## 3. Findings

### R43-R01 — §9.2 grant comment does not distinguish ordinary F4 from deferred P-36 closure

**Severity: MEDIUM — documentary clarity / future implementation risk**

At §9.2, immediately after granting `rss.transition_artifact_attempt` to `rss_writer`, the retained R40 comment says:

> `rss.transition_artifact_attempt` is granted above and is the closure path of §7.8b; the fence it checks is a staleness guard, not an authorization.

R43 correctly labels §7.8b as excluded from the initial profile and P-36 as deferred. The granted F4 function remains necessary for ordinary attempt transitions, but the comment can still be read as saying that the replacement-target-loss closure described by §7.8b is available in the initial profile. This is inconsistent with the new §1a boundary and the P-36 status.

**Required correction:** retain the F4 grant for ordinary artifact-attempt transitions, but qualify the comment: the specific `REPLACEMENT_TARGET_LOST` closure path in §7.8b is deferred/inactive with P-36 and is not an initial-profile behavior. Do not remove the ordinary F4 grant or decide a general terminal-replay rule.

### R43-R02 — §7.0 aggregate writer inventory should not list excluded F1R/F3R as undifferentiated initial-profile blockers

**Severity: LOW — summary clarity**

The aggregate row in §7.0 currently groups F1R and F3R together with initial-profile writers under the general IB-01 to IB-10 inventory, followed by separate rows that correctly say F1R/F3R are excluded and unavailable under DL-044. The later rows are authoritative, but the aggregate row is easy to read in isolation as putting F1R/F3R in the active implementation set.

**Required correction:** remove F1R/F3R from the undifferentiated aggregate row or explicitly annotate them there as excluded/future-option only. Keep the dedicated excluded rows and blocker references.

## 4. Accepted R43 work

### R43-A — DL-044 boundary

**PASS.** §1a cleanly separates preserved, excluded, deferred, inactive and proposal-only behaviors. It explicitly states that DL-044 is an initial-profile decision and that future replacement/takeover requires concrete need, evidence, independent review and a separate Owner decision.

### R43-B — ordinary reuse and P-29 conflict path

**PASS.** Ordinary R20 §4.1 matching-finalized reuse remains explicit at §1a and F1 step 10. The same-key/different-digest path remains register-then-hold (F2 step 8 → F5), with both candidate and prior evidence preserved. No different-digest recovery replacement is permitted.

### R43-C — P-19 stalled attempt

**PASS.** R43 correctly states no automatic lease expiry, takeover or reassignment; a disappeared holder leaves the current fail-closed state. No override or recovery procedure is invented.

### R43-D — P-33/P-35/P-36/P-37 statuses

**PASS WITH THE R43-R01 QUALIFICATION.** P-33 and P-36 are deferred/inactive with replacement; P-35 is inactive because it exists only for F1R and is not separately decided; P-37 remains a proposal and is not promoted to a general rule.

### R43-E — retained replacement design

**PASS.** The replacement design is visibly labelled historical/future-option material in the relevant sections. The retained columns, constraints, idempotency scope, supersession edge and branches are explicitly described as inert/unreachable in the initial profile. R43 does not make a schema change or silently delete the future-option record.

### R43-F — matters left open

**PASS.** R43 does not decide whether the generic F4 terminal-replay rule bundled into P-36 belongs in the initial profile. It also leaves the inert-column/schema question, P-17 recovery-link shape and content re-finalization question open. These are accurately identified as outside DL-044.

### R43-G — report and scope

**PASS.** The Channel B report matches the observed two-file diff and correctly distinguishes checks actually performed from checks reported as not yet run at report-writing time. The later privacy scan of the report, staged diff and pre-commit hook are implementer-reported; I did not independently rerun those checks.

## 5. Restrictions and verification limits

- No SQL parsing, linting or execution was performed.
- No PostgreSQL connection, database, Lab, host, runtime, market/guarded data, external retrieval, deployment or Production activity occurred in this review.
- No tests, concurrency tests, performance tests, durability tests or `uuid_send` behavior were verified.
- Claude's privacy scan, staged diff review and pre-commit hook are accepted as implementer-reported evidence only; GitHub independently confirms the exact two-file commit scope.
- No source code or production/development branch was changed.

## 6. Conclusion and next action

R43 correctly implements the substantive DL-044 alignment and meets the core scope restrictions. R43-R01 and R43-R02 are bounded documentation clarifications; they do not justify reopening the underlying architecture or any Owner decision.

**Final verdict: PASS WITH LIMITATIONS.** R44 is opened solely to clarify the F4/P-36 grant comment and the §7.0 aggregate writer inventory. Do not change the F4 ordinary grant, decide the generic terminal-replay rule, modify schema, or perform SQL/database activity.
