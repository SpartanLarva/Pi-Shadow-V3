# V3-RESEARCH-ARCH-001-R50-C1 — PostgreSQL Research State Store DDL: F4 contract with the writer-context bootstrap prerequisite (DL-053) and the R47-C2-F1 corrections R01 to R04 carried forward (proposal draft; successor of the R50 draft)

**Current status (DL-058, Owner approval 2026-12-28): OWNER-APPROVED PROJECT SPECIFICATION — NOT IMPLEMENTED; NOT EXECUTED.**

**Historical publication status (2026-12-27): PROPOSED — NOT APPROVED; NOT EXECUTED.** The proposal-status wording carried in the original R50-C1 body records the status before DL-058. DL-058 approves this document as the current project specification for the ordinary initial-profile F4 contract only. It does not authorize implementation, SQL/DDL execution, database/Lab/runtime activity, guarded-data access, migration, rollout, deployment or Production activity. R48 remains an isolated source artifact; R51 verified only the bounded function-creation sequence on one disposable PostgreSQL 18.7 cluster and did not invoke F4.
**Date:** 2026-12-27
**Task:** V3-RESEARCH-ARCH-001-R50-C1 (documentation / design correction only)
**Execution-start HEAD:** `d88c189aab1620677c3d76a78b212dca0cb5cad7` (remote R50-C1 task-branch tip containing the start-HEAD addendum, resolved from GitHub immediately before work). The immutable R50 base named by the task is `148d2d1b44cfc7ed6dc48a5531b5f332e855011b`; the commits between them add only the Channel A task, its addendum and two state-document synchronizations.
**Successor of (append-only; the published R50 draft, the R47-C2 draft, the R47-C2-F1 draft and every other earlier file are not edited):** `reviews/V3-RESEARCH-ARCH-001-R47-C2-D1-F4-WRITER-CONTEXT-BOOTSTRAP-PREREQUISITE.md`, blob `1788aaba24c7ac8cdd1e991d9a6874a9f69ef317` (R50). The corrections R47-C2-R01 to R47-C2-R04 are carried forward in substance from `reviews/V3-RESEARCH-ARCH-001-R47-C2-F1-FINAL-CORRECTED-DRAFT.md`, blob `3eaef3288c6e0e18230dc20d9f1c93eeff028d49`.
**Driven by:** the R50-C1 task (ChatGPT review of R50: the R50 draft omitted the already-reviewed F1 corrections R01 to R04). Governing Owner decisions DL-044 to DL-053 are unchanged; no new decision is made or needed. **It is a proposal / design document. It is not an executable migration and does not authorize any change to a real cluster, database, Lab, runtime or Production resource.**
**Target engine:** PostgreSQL 18 (DL-033)

> **Read this first (R50-C1).** This is a complete successor of the published R50 draft. It changes two things and nothing else: (a) it carries forward the four already-reviewed R47-C2-F1 corrections R01 to R04 (read-first status wording, the DECISION evidence class of §7.9a A, the future reason-extension criterion of §7.9a B, and the wording of matrix row 18), which the R50 draft had omitted by basing itself on the older R47-C2 text; (b) it adds one bounded clarification to §12.B item 11. **The DL-053 bootstrap prerequisite of R50 (§4 preamble, §7.4a, §9.2a, §10, §12, §13) is preserved exactly.** No F4 state transition, check order D-1 to D-9, result R1 to R9, reason policy, lock order, fence/authority rule, transaction boundary, signature, table, type, index, trigger, constraint, `GRANT`/`REVOKE` statement or accepted decision DL-044 to DL-053 is changed, and the R48 source (`sql/rss_transition_artifact_attempt.sql`, blob `2871feffccf6280d11dfaaa935e536977d56e62b`) is not changed. **The ordinary F4 result names (DL-048), the ordinary caller reason rules (DL-047, DL-052) and the other policy choices of DL-049 to DL-051 are OWNER-ACCEPTED; this draft as a whole remains PROPOSED — NOT APPROVED and NOT EXECUTED.** The two paragraphs that follow are carried forward as history: the second is the R50 read-first paragraph, the third is the R47-C2 read-first text as corrected by R47-C2-F1 finding R01; the original R47-C2 wording is preserved only in the published R47-C2 file.

> **[R50-C1 historical note]** The next paragraph is the R50 read-first paragraph as published, carried forward unchanged. Its statement that the paragraph after it is the unchanged R47-C2 text, and its remark that the Owner-reserved wording in that text is merely "historical", were superseded by finding R01 (§0): the paragraph after it is now the F1-corrected text. Its references to "§0" as the R50 change map now mean §0n.

> **Read this first (R50).** This is a complete successor of the R47-C2 draft. Its only substantive change is the incorporation of DL-053: a one-time, cluster-level parameter privilege prerequisite and the order in which `rss_owner` may create SECURITY DEFINER writer functions that carry `SET rss.writer_ctx = 'controlled'` (§0, §4 preamble, §7.4a, §9.2a, §10, §12, §13, §14m). **No F4 state transition, check order D-1 to D-9, result R1 to R9, reason policy, lock order, fence/authority rule, transaction boundary, signature, table, type, index, trigger, constraint, `GRANT`/`REVOKE` statement or accepted decision DL-044 to DL-053 is changed.** The next paragraph is the carried-forward R47-C2 read-first text, unchanged; where it says that result names and reason values are proposed or Owner-reserved, that wording is historical: DL-047 to DL-052 accepted them (as §0m states). In that carried-forward paragraph and elsewhere in the carried-forward text, a reference to “§0” as the R47-C2 change map now means §0m. The F4 behavior in this draft is exactly the R47-C2 behavior, and the R48 source (`sql/rss_transition_artifact_attempt.sql`, blob `2871feffccf6280d11dfaaa935e536977d56e62b`) is not changed.

> **Read this first (R47-C2 text as corrected by R47-C2-F1 finding R01, carried forward by R50-C1).** This is a complete, self-contained draft that descends from the R47-C2 draft (a successor of R47-C1, R47 and R46). It carries R47-C2 forward unchanged except where §0 (R50-C1 change map) and §0n (R50 change map) say otherwise; the R47-C2 change map is carried forward as §0m; the R47-C1 change map is carried forward as §0k, the R47 change map as §0j, the R46 change map as §0i, the R45 change map as §0h, the R44 change map as §0g and the R43 change map as §0f. Everything new in R47 is in §0j and §14j; the R47-C1 corrections are in §0k and §14k; the incorporation of DL-047 to DL-052 is in §0m, the §7.9 F4 bullet and notes, §1a item 1, §7.9a (C, D, E, F, G, H), the §9.2 comment, the P-36 row and §14l; **the ordinary F4 result names (DL-048), the ordinary caller reason rules (DL-047, DL-052) and the other policy choices of DL-049 to DL-051 are OWNER-ACCEPTED; the overall design draft remains PROPOSED — NOT APPROVED and NOT EXECUTED, and no Owner-reserved policy choice from O-1 to O-7 remains open in the current text**. All SQL is proposed text inside a design document. **No SQL was parsed, executed, linted or tested; no database, Lab, runtime or Production resource was touched.** It is not a migration, not implementation-ready and not a complete schema specification (§7.0 states which enforcement paths exist at which level of detail; §12.A lists the implementation blockers). **DL-044 is an initial-profile decision only. It does NOT approve SQL/DDL, implementation, database/Lab/runtime access, deployment or Production action, and nothing in this draft implies that it does.** Under DL-044 the **initial profile** has: no replacement/supersession (P-26), the same-key/different-digest conflict hold unchanged (P-29), and no automatic lease expiry, takeover or reassignment of a stalled attempt (P-19). Replacement-only P-33 and P-36 are deferred; P-37 is a proposal. The replacement design in §7.5R, §7.8, §7.8a and §7.8b is retained **only** as historical / future-option material (§1a). Nothing here is OWNER-ACCEPTED unless it names an accepted decision (DL-nnn).

## 0. R50-C1 change map — carry-forward of the R47-C2-F1 corrections R01 to R04 into the DL-053 successor

R50-C1 is a **documentation / design-correction** successor of the published R50 draft. R50 was deliberately based on the R47-C2 text and therefore omitted the four wording corrections that R47-C2-F1 had applied and that the F1 review had passed. They change no policy semantics. `DECISION_LOG.md` is not edited.

| Finding | Severity | Location (this draft) | Correction (carried from F1, adapted to this numbering) |
|---|---|---|---|
| **R47-C2-R01** | MAJOR | Read-first paragraphs | A new R50-C1 read-first paragraph states the accurate status. The R47-C2 paragraph is replaced by the F1-corrected text: the ordinary F4 result names (DL-048), the ordinary caller reason rules (DL-047, DL-052) and the choices of DL-049 to DL-051 are OWNER-ACCEPTED; the overall draft stays PROPOSED — NOT APPROVED and NOT EXECUTED. The R50 read-first paragraph is kept as history behind a historical note, and section references in the carried text are repointed (R47-C2 map now §0m, R50 map now §0n) |
| **R47-C2-R02** | MAJOR | §7.9a A, evidence class DECISION | "(DL-044, DL-045, DL-046)" becomes "(DL-044 to DL-053; …)" with the role of each decision named; the roles of DL-044 to DL-052 are the F1 wording and DL-053 is added as the writer-function creation prerequisite (not an F4 behavior rule) |
| **R47-C2-R03** | MINOR | §7.9a B, "Consequence for the proposal" | "Owner decision plus a named producer" becomes "an identified producer or consumer need together with a separate Owner decision (DL-047)"; the allow-list is neither narrowed nor expanded |
| **R47-C2-R04** | MINOR | §7.9a F, matrix row 18 | Row 18 now states `p_reason` NULL, so that it is mutually exclusive with row 18a (non-NULL reason, slot in `CONFLICT_HOLD` → R7 because D-6 precedes D-7). Results unchanged: row 18 R8, row 18a R7 |
| **§12.B item 11** | clarification | §12.B item 11 | The inherited sentence is kept; one clarification is appended: it is a statement about this draft and the decisions it cites, a disposable test cluster was authorized for the completed R49 task only, and that authorization is task-bound and not a standing one. No authorization is created or extended |

Other changes: header and title; this §0 and the relabelling of the R50 map as §0n; the §14 heading and §14n. R47-C2-R05 concerned the R47-C2 execution record and is not a draft defect. Statements inside §0m and §0n that the F1 corrections are "not applied" describe the R47-C2 and R50 drafts as published and are superseded by this map.

**Preserved exactly (DL-053).** The §4 preamble statement `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` and its comment lines; §7.4a in full (executor: the bootstrap superuser, after `rss_owner` exists; cluster-level, once per applicable cluster, before the first applicable SECURITY DEFINER writer function is created; then create or replace that function as `rss_owner`; no `ALTER SYSTEM`, no `WITH GRANT OPTION`, nothing for `PUBLIC` or `rss_writer`; the GUC is not an authentication secret and the security boundary stays SECURITY DEFINER ownership plus the absence of direct table DML for the caller); §9.2a; §9.3; §10 step 1; IB-18; §12.B item 14; the §13 row.

**Checked and unchanged.** Every `GRANT` / `REVOKE` statement of §9.2; R1 to R9 names; the reason mappings and allow-list; the check order D-1 to D-9; the F4 first-write edge set; the F5 `CONFLICT_HOLD_OPENED` separation (caller set versus stored set); the D-2 lock sequence; the P-36 exclusion; every table, type, index, trigger and constraint; DL-044 to DL-053.

**Residual.** PROPOSED — NOT APPROVED; NOT EXECUTED. No SQL was parsed or run. The revised bootstrap sequence has not been executed from this text (IB-18).

---

## 0n. R50 change map (carried forward as history from the published R50 draft; relabelled from §0 so that R50-C1 can use §0; lettered n so that §0a to §0m keep their positions) — incorporation of Owner decision DL-053 (R49-D01)

R50 is a **documentation / design-correction** successor. It adds one cluster-bootstrap prerequisite and fixes the order in which it must happen. It does not edit `DECISION_LOG.md` and does not touch the R48 SQL.

| Item | Source | Incorporated as | Where |
|---|---|---|---|
| Exact statement `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;`, executed by the PostgreSQL bootstrap superuser | DL-053; R49 report §§1, 4, 5, 10 (run 1 failed without it, run 2 succeeded with it); R49 review §4 | One new statement, with comment lines, in the §4 preamble between role creation and schema creation | §4 preamble |
| Scope: cluster-level, once per applicable cluster, not database-local, not per function, not repeated | DL-053; R49 review §4 | Stated in a new subsection with the order table | §7.4a items 2 and 3 |
| Order: role exists, then bootstrap-superuser grant, then create or replace SECURITY DEFINER writer functions as `rss_owner` | DL-053; task scope item 3 | Order table; the §10 creation order is reworded to carry it | §7.4a item 3, §10 |
| Limits: only `SET`, only `rss.writer_ctx`, only `rss_owner`; no `ALTER SYSTEM`, no `WITH GRANT OPTION`, nothing for `PUBLIC` or `rss_writer` | DL-053 | Explicit prohibition list | §7.4a item 4 |
| The GUC is not an authentication secret; the security boundary is SECURITY DEFINER ownership plus the absence of direct table DML for the caller | DL-053; R49 review §4 | New explanatory subsection and one added sentence | §7.4a item 5, §9.2a, §9.3 |
| Proposed read-only verification queries (NOT RUN) | R49 review §4 (Option A text) | Two queries, marked PROPOSED, with no claimed result | §7.4a item 6 |
| Cross-references | — | One sentence in §7.4; a DL-053 row in §1; IB-18 in §12.A; item 14 in §12.B; a row in §13; the §14 heading and §14m | §1, §7.4, §12, §13, §14 |

**Checked and unchanged.** The eight `GRANT` / `REVOKE` lines of §9.2 (identical to R47-C2); the `rss_writer` EXECUTE grant on `rss.transition_artifact_attempt`; the F4 first-write edge set; D-1 to D-9; R1 to R9; the reason allow-list (DL-047, DL-051); the D-2 lock sequence (slot, then attempt); the §7.9 / §7.9a text; every table, type, index, trigger and constraint; the exclusion of F1R / F3R and the deferred status of P-36 (DL-044); F5's separate internal write; the CANDIDATE guard limitation (NOT PARSED, NOT EXECUTED). The change-map sections §0f to §0m are carried forward as history.

**Residual.** This draft is PROPOSED — NOT APPROVED; NOT EXECUTED. No SQL in it was parsed or run. The revised sequence has not been executed from this text: R49 exercised the grant and the function creation only inside its test fixture (R49 report §§3 to 5). Whether and when any real cluster is provisioned is not decided here (§12.B item 14). Alternatives B and C of the R49 review were not selected by DL-053 and are not part of this draft.

---

## 0m. R47-C2 change map (carried forward unchanged except for this label; relabelled from §0 so that R50 can use §0; lettered m so that §0a to §0l keep their positions; the R47-C2 independent review and the F1 corrections are not applied here)

R47-C2 is a **documentation / evidence** successor. It incorporates six Owner-accepted policy decisions and nothing else. It changes no function signature, grant, ordinary F4 first-write edge, fence/authority rule, slot/attempt lock sequence, transaction boundary, schema object, index, trigger, SQL/DDL text or accepted decision, and it does not edit `DECISION_LOG.md`. **The draft as a whole remains PROPOSED — NOT APPROVED; NOT EXECUTED.** O-4 stays **withdrawn** (not an Owner decision).

| Decision | Choice | Incorporated as | Current text updated |
|---|---|---|---|
| **DL-047** | O-1: `FAILED` accepts only `EXECUTION_FAILED`; `ABORTED` accepts only `EXECUTION_ABORTED`; neither accepts NULL; `CREATED→RUNNING` carries no reason; finer values need a separate justified proposal and decision | Caller allow-list ACCEPTED with the exact pairing; no extension | §7.9a E.1, E.3, D-6, matrix rows 14 to 17, §G |
| **DL-048** | O-2: R1 `REJECTED_RESTORE_BARRIER`; R2 `REJECTED_NO_SUCH_ATTEMPT`; R3 `STALE_FENCE`; R4 `REPLAYED_TERMINAL_STATE`; R5 `REJECTED_REASON_MISMATCH`; R6 `REJECTED_ILLEGAL_EDGE`; R7 `REJECTED_REASON_NOT_ALLOWED`; R8 `REJECTED_CONFLICT_HOLD`; R9 `TRANSITION_APPLIED` | The two `<...>` placeholders are replaced; all nine names are accepted; R4 (replay, no write) and R9 (new transition, one row) are distinct | §7.9 F4 bullet and note (b), §1a item 1, §7.9a C, D, F, G, §11 P-36 row |
| **DL-049** | O-3: after the normal fence/authority checks the DL-045 predicate is evaluated **before** ordinary reason validation; exact replay is read-only, applies to every terminal state including `SUCCEEDED` with NULL and exact repeats of F5's `CONFLICT_HOLD_OPENED`, and does not make that reason caller-valid for a new transition | Order D-3 → D-4 → D-5 → D-6 confirmed; the "alternative: validate first" is removed from the current text | §7.9a D-4, E.5, F (rows 9, 15a), §G |
| **DL-050** | O-5: reject ordinary F4 `CREATED→RUNNING` while the slot is in `CONFLICT_HOLD` with R8 and no write; closing transitions stay permitted; release stays with F6 | D-7 accepted; the closing-edge rule is unchanged | §7.9a D-7, F (rows 18, 18a, 19), §G |
| **DL-051** | O-6: enforce the caller allow-list **inside the F4 function**; no reference table, no storage CHECK at this stage; F5's separate internal write is unaffected | Selected; the stored set (caller set plus `CONFLICT_HOLD_OPENED`, minus `REPLACEMENT_TARGET_LOST`) remains a description, not a constraint | §7.9a E.2, §G, §H, §9.2 comment |
| **DL-052** | O-7: `CREATED→RUNNING` requires `p_reason IS NULL`; non-NULL returns R7 with no mutation | Accepted | §7.9 F4 bullet, §7.9a D-6, E.3, F (rows 17, 18a), §G |

**Final ordered flow (one place: §7.9a D; summarized in the §7.9 F4 bullet).** D-1 restore barrier (R1); D-2 resolve and lock (R2); D-3 fence (R3); D-4 DL-045 terminal repeat (R4 / R5, read-only, **before** reason validation); D-5 edge validation (R6); D-6 ordinary reason validation (R7; NULL-only for `CREATED→RUNNING`); D-7 `CREATED→RUNNING` Conflict Hold check (R8); D-8 defensive `slot.current_fence` check (R3); D-9 write (R9). No step order was changed from R47-C1; the sequence already matched the accepted decisions.

**Textual corrections required to prevent contradiction (each is identified here).** (1) §7.9 note (c), which said this draft "decides no reason allow-list for ordinary F4", now points to DL-047. (2) §7.9 note (e) and the §7.9a status paragraph, which listed open Owner matters, now state that all of O-1, O-2, O-3, O-5, O-6, O-7 are decided and that the draft remains not approved. (3) The §9.2 comment and the §11 P-36 row no longer say the token is "not prescribed". (4) §7.9a E.2 no longer conditions the stored set on an Owner choice of storage-level enforcement. (5) New matrix rows 15a and 18a record two consequences of the accepted order (a caller-supplied `CONFLICT_HOLD_OPENED` for a **new** closing transition is R7; `CREATED→RUNNING` with a non-NULL reason in a hold is R7 because D-6 precedes D-7). No policy beyond the six decisions was added.

**Checked and unchanged.** Every `GRANT` / `REVOKE` statement; the F4 first-write edge set {`CREATED→RUNNING`, `CREATED→FAILED`, `CREATED→ABORTED`, `RUNNING→FAILED`, `RUNNING→ABORTED`}; the D-2 resolve/lock sequence; the F5 `CONFLICT_HOLD_OPENED` separation (it is in the stored set and not in the caller allow-list; under DL-049 an exact replay of it is still R4); the exclusion and DEFERRED / inactive status of `REPLACEMENT_TARGET_LOST` (DL-044, P-36); the B.R search record (carried forward from R47-C1, **not re-run** for R47-C2); the CANDIDATE guard limitation (NOT PARSED, NOT EXECUTED); the R47-C1 review limitations (raw terminal transcripts are not retained).

**Residual.** No Owner-reserved policy choice from O-1 to O-7 remains in the current text. The ordinary F4 contract is still not an approved or implementation-ready design: independent review of this draft and any further required approval are pending, and no SQL/DDL, implementation or runtime action is authorized.

---

## 0k. R47-C1 change map (carried forward as history; its open Owner choices O-1, O-2, O-3, O-5, O-6, O-7 were decided by DL-047 to DL-052 and are superseded by §0; lettered k so that §0a to §0j keep their positions)

> **R47-C2 note.** This is a historical record. Every Owner choice it lists as open (O-1, O-2, O-3, O-5, O-6, O-7) was decided by DL-047 to DL-052 and is superseded by §0 and §7.9a; O-4 remains withdrawn.

R47-C1 is a **documentation / evidence** correction. It changes no function signature, grant, ordinary state edge (the F4 first-write edge set is unchanged), fence/authority rule, lock, transaction boundary, schema object, index, trigger or accepted decision. DL-044, DL-045 and DL-046 are preserved. **Nothing in this draft is approved.**

| Finding | Disposition | Where |
|---|---|---|
| **R47-R01** (CRITICAL): the R47 replay branch was limited to `FAILED` / `ABORTED` and left `SUCCEEDED` as Owner choice O-4, narrowing DL-045 | **Corrected.** DL-045 is applied to every terminal state with the exact accepted predicate: after the normal fence checks, already in the requested terminal state and recorded reason exactly equal to `p_reason` = successful replay, no write; same terminal state with a different reason = reason mismatch, no write; different terminal target = illegal transition. For `SUCCEEDED` the recorded reason is NULL (F3 writes none), so a `SUCCEEDED` repeat is a replay iff `p_reason` is NULL and a reason mismatch otherwise. **`RUNNING → SUCCEEDED` is not added to F4's write edges** (F3/F3R stay the only success writers; F3R stays excluded under DL-044). O-4 is **withdrawn** (no contradiction in the accepted DL-045 text was found). The replay-success token stays unprescribed (O-2). Rows R4, R5, R6, D-4, D-5, the unambiguity argument, E.5, matrix rows 11/11a/11b, O-3, O-4 and every summary were updated together. | §7.9a C, D, E.5, F, G; §7.9 notes (d), (e) |
| **R47-R02** (MAJOR): D-2 said "Lock slot, locate the attempt", which cannot be done because F4 receives only the attempt id | **Corrected.** D-2 is now a four-part sequence: non-locking read of the attempt's `artifact_key`; lock the slot; lock and re-read the attempt under the slot lock; revalidate. The draft's own guard text makes `artifact_key` immutable (proved in §D-2, with the stated limitation that the guard is CANDIDATE text, NOT PARSED, NOT EXECUTED); no new mechanism is introduced. Unknown attempt and every rejection stay no-write. | §7.9a D (D-2 and D-2 analysis) |
| **R47-R03** (LIMITATION): the "no implemented F4 caller/consumer" claim was not reproducible | **Corrected.** §7.9a B.R records the exact commands, the searched commit, the included file classes, exclusions, limitations and the observed counts; executable-class hits and Markdown/design-only references are separated. The conclusion is unchanged. | §7.9a B, B.R |
| **R47-R04** (MINOR): the Channel B report left post-report checks as NOT YET RUN while a later Owner statement said they were clean | **Handled in the R47-C1 report** (not in this draft's policy text): the report separates what the original execution actually displayed, what was only inferred, what was not performed, and the Owner's later statement. No check is claimed beyond its evidence. | R47-C1 report; §14k |

**Checked and unchanged.** Every `GRANT` / `REVOKE` statement; the F4 first-write edge set {`CREATED→RUNNING`, `CREATED→FAILED`, `CREATED→ABORTED`, `RUNNING→FAILED`, `RUNNING→ABORTED`}; the caller allow-list proposal (E.3); the F5 `CONFLICT_HOLD_OPENED` separation (E.1, E.2); the exclusion of `REPLACEMENT_TARGET_LOST` and all replacement/target-loss closure behavior (DL-044); §8 T2 and the deferred T2c row; §12.A IB-05.

**Not decided (Owner-reserved, still open: O-1, O-2, O-3, O-5, O-6, O-7).** The reason values and their pairing (O-1); the final result vocabulary including both success tokens (O-2); the ordering of the terminal-repeat branch against reason validation (O-3, restated in §G); `CREATED→RUNNING` during `CONFLICT_HOLD` (O-5); the enforcement location of the allow-list (O-6); the reason argument on `→RUNNING` (O-7). **O-4 is withdrawn**, not decided by the Owner: it asked whether to narrow DL-045, which this draft no longer does.

---

## 0j. R47 change map (carried forward unchanged except where §0 supersedes it; DL-045 / DL-046 → bounded F4 policy proposal; lettered j so that §0a to §0i keep their positions)

> **R47-C2 note.** This is a historical record. Every Owner choice it lists as open (O-1, O-2, O-3, O-5, O-6, O-7) was decided by DL-047 to DL-052 and is superseded by §0 and §7.9a; O-4 remains withdrawn.

> **R47-C1 note.** This is the R47 record. Where it says that `SUCCEEDED` is excluded from the replay branch (O-4) or that replay covers only `FAILED` / `ABORTED`, it is superseded by §0 and §7.9a: DL-045 applies to every terminal state and O-4 is withdrawn.

R47 is a **documentation / design-proposal** successor. It changes no function signature, grant, ordinary state edge, fence/authority rule, lock, transaction boundary, schema object, index, trigger or accepted decision. DL-044, DL-045 and DL-046 are preserved. **Nothing in this draft is approved**: DL-046 requires the taxonomy and the allow-list but expressly approves no exact vocabulary.

| Item | Disposition | Where |
|---|---|---|
| **R47-A** DL-046 element 1: explicit, mutually distinguishable rejection taxonomy for ordinary F4 | **Proposed.** One result per meaning, each with its check-order position, write/no-write consequence and retry/inspection implication; every name is a working name; three names already exist in the draft (`REJECTED_RESTORE_BARRIER`, `STALE_FENCE`, `REJECTED_ILLEGAL_EDGE`), `REJECTED_CONFLICT_HOLD` exists for other writers, the rest are new. | §7.9a C, D, F |
| **R47-B** DL-046 element 2: bounded allow-list of caller-supplied ordinary F4 reasons | **Proposed.** Source tracing finds **no implemented producer or caller** anywhere in the repository; the only evidence is contract-level (R18 §13.2 state names, R20 §4.1 item 5). The proposal is therefore deliberately minimal (one value per closing state) and every extension is left to the Owner. | §7.9a B, E |
| **R47-C** DL-045 reconciliation | **Reconciled without a prescribed token.** Exact terminal state + exact recorded reason = successful idempotent replay after the normal fence checks (no write); same terminal state, different reason = rejected, no write; different terminal target = illegal edge. The success-token name stays open (alternatives listed). Three corollaries are surfaced as Owner-confirm items rather than decided (§7.9a G: O-3, O-4). | §7.9a D, F, G |
| **R47-D** separation of reason producers | **Defined.** Caller-supplied F4 reasons, F5's internal `CONFLICT_HOLD_OPENED` write, F3/F3R's internal `SUCCEEDED` write (no reason), F1's initial `CREATED` write (no reason) and deferred P-36 `REPLACEMENT_TARGET_LOST` are distinct. | §7.9a E |
| **R47-E** R46 notes (b), (d), (e) and the R46 "NOT DECIDED" labels in the §7.9 F4 bullet, §1a item 1, the §9.2 comment and the P-36 row | **Updated in place** to say that DL-045 now decides the terminal-repeat semantics (token open) and that the remaining open matters are those of §7.9a G. The R46 wording is preserved in §0i and §14i as history. | §7.9, §1a, §9.2, §11 |

**Checked and unchanged.** Every `GRANT` / `REVOKE` statement; the ordinary F4 transitions; the F4 grant to `rss_writer`; §8 T2 and the deferred T2c row; §8.1; §7.0; §12.A IB-05; the excluded §7.5R, §7.8, §7.8a and §7.8b. `REPLACEMENT_TARGET_LOST` and the replacement-target-loss closure remain DEFERRED / inactive and unavailable in the initial profile.

**Not decided (Owner-reserved, §7.9a G).** The final result vocabulary (including the replay-success token and the first-write success token), the final reason values, whether replay is evaluated before reason validation (O-3), the treatment of `SUCCEEDED` as an F4 target (O-4), `CREATED→RUNNING` during `CONFLICT_HOLD` (O-5), and the enforcement location of the allow-list (O-6).

---

## 0i. R46 change map (carried forward unchanged; R45 review → R46 correction; lettered i so that §0a to §0h keep their positions)

R46 is a **documentation-only** clarification. It changes no function signature, ordinary transition, grant, algorithm, lock, transaction boundary, schema object, index, trigger, state edge, policy or accepted decision. DL-044 and every earlier status are untouched. **No result is selected for the terminal-repeat case.**

| Item | Disposition | Where |
|---|---|---|
| **R46-A** (R45-R01, MEDIUM) after step (3) was marked NOT DECIDED, step (4) ("the edge must be allowed from the latest state (terminal states have none), else `REJECTED_ILLEGAL_EDGE`") still read as the result of an F4 call whose attempt is already in the requested terminal state, contradicting the statement that this case has no selected result | **Clarified.** Step (4) is scoped: its ordinary invalid-edge validation is unchanged for every case outside the terminal-repeat case, and **it does not settle** the outcome of an F4 call that passes the fence check while the attempt's latest state is already terminal and equals `p_to_state`, for as long as step (3) is unresolved. The terminal-repeat case is defined in a new boundary note (d); the historical P-36 match predicate also compares the recorded reason with `p_reason` and that fact is preserved without creating a reason-mismatch policy; note (e) states that an Owner decision is required before an F4 implementation can define this behavior. Neither `ALREADY_TRANSITIONED`, `REJECTED_ILLEGAL_EDGE`, another result nor a fallback is selected. | §7.9 F4 bullet, boundary notes (d) and (e); §1a item 1 |
| **R46-B** §14h claimed that every current F4 reference was consistent after R45 | **Corrected without rewriting the R45 record:** one cross-reference line is added at the top of §14h; the corrected review, with the complete list of current F4 references, is new §14i. | §14h, §14i |

**Checked and unchanged.** The F4 `GRANT` and every `GRANT EXECUTE` line; the ordinary F4 transitions; §8 (T2 and the deferred T2c row); §8.1; §9.2 comments; §7.0; §11 (P-36); §12.A (IB-05). P-36 target-loss closure stays deferred/inactive and unavailable in the initial profile.

**Not decided.** What an F4 call does in the terminal-repeat case (including whether the recorded reason matters); any general F4 rejection policy; any ordinary F4 reason allow-list; any override, recovery, lease, takeover or replacement behavior.

---


## 0h. R45 change map (carried forward unchanged; R44 review → R45 correction; lettered h so that §0a to §0g keep their positions)

R45 is a **documentation-only** clarification. It changes no function signature, ordinary transition, grant, algorithm, lock, transaction boundary, schema object, index, trigger, state edge, policy or accepted decision. DL-044 and every earlier status (P-19, P-26, P-29 decided for the initial profile; P-33, P-35, P-36 deferred/inactive; P-37 proposal) are untouched.

| Item | Disposition | Where |
|---|---|---|
| **R45-A** (R44-R01, MEDIUM) §7.9 presented the P-36 terminal-replay step as a numbered F4 check-order step and described `REPLACEMENT_TARGET_LOST` as an allow-listed F4 reason used to close a replacement attempt, while §1a item 1 and §9.2 say the replay rule is NOT DECIDED and the closure is deferred/inactive | **Clarified.** In the §7.9 F4 bullet: (1) the ordinary transitions, the grant and the checks other than step (3) are carried forward unchanged and are not reclassified; (2) check-order step (3) (terminal replay) is labelled **NOT DECIDED for the initial profile**, kept as historical/proposal text and not adopted as an F4 rule; no alternative replay rule or rejection behavior is chosen; (3) the `REPLACEMENT_TARGET_LOST` reason and the closure of a replacement attempt are labelled deferred/inactive with P-36 and unavailable in the initial profile; the earlier sentence is retained only as quoted historical wording. A boundary note states all three points. | §7.9 F4 bullet, §1a item 1 |
| **R45-B** §14g claimed the §7.9 F4 bullet was "current and consistent" | **Corrected without rewriting the R44 record:** one cross-reference line is added at the top of §14g; the precise residual distinction is recorded in new §14h. | §14g, §14h |

**Checked and unchanged.** §8 (T2 and the deferred T2c row), §8.1 (deferred-replacement note), §9.2 (ordinary F4 `GRANT` and its R44 comment), §7.0 (writer rows), §11 (P-36 row), §12.A (IB-05) are consistent with the new §7.9 wording and were not edited. The F4 `GRANT` statement is byte-for-byte unchanged.

**Not decided.** What an F4 call does when the attempt's latest state already equals the requested state; any F4 rejection behavior; any reason allow-list for ordinary F4; any override, recovery, lease, takeover or replacement behavior.

---


## 0g. R44 change map (carried forward unchanged; R43 review → R44 corrections; lettered g so that §0a to §0f keep their positions)

R44 is a **documentation-only** clarification. It changes no function signature, algorithm, grant, lock, transaction boundary, schema object, index, trigger, state edge, policy or accepted decision. DL-044, P-19, P-26 and P-29 are untouched; P-33, P-35, P-36 and P-37 keep the statuses R43 gave them (deferred / inactive / proposal).

| Item | Disposition | Where |
|---|---|---|
| **R44-A** (R43-R01, MEDIUM) the §9.2 comment said `rss.transition_artifact_attempt` "is the closure path of §7.8b", which can be read as making the replacement-target-loss closure available in the initial profile | **Clarified.** The comment now says: F4 stays granted to `rss_writer` for ordinary artifact-attempt transitions in the initial profile; the specific `REPLACEMENT_TARGET_LOST` closure of §7.8b is deferred/inactive with P-36 and is not initial-profile behavior. The grant statement itself is unchanged. The generic F4 terminal-replay rule is **not** decided (R43 §1a item 1 remains open). | §9.2 |
| **R44-B** (R43-R02, LOW) the §7.0 aggregate row listed F1R and F3R together with active writers under IB-01 to IB-10 before the separate excluded rows | **Clarified.** F1R and F3R are removed from the aggregate row, which now lists only the initial-profile writers (F1, F2, F3, F4, F5, F6, F7, F8, F9) under IB-01 to IB-10, with a pointer to the two dedicated rows. The dedicated F1R and F3R rows and their blocker references (IB-16, IB-17; IB-04, IB-16) are unchanged. | §7.0 |

**Not changed and not decided.** The generic F4 terminal-replay rule (R43 §1a item 1) stays open. No override, recovery, lease, takeover or replacement mechanism is designed. The inert replacement DDL stays as R43 left it. Historical sections (§0a to §0f, §14 to §14f) are not rewritten; in particular the carried-forward §14c and §14d statements that group "F1R, F3R … and all other writers" under IB-01…IB-17 are historical records.

---


## 0f. R43 change map (carried forward unchanged; DL-044 → R43 corrections; placed here directly after §0, lettered f to keep the R42 to R38 maps at §0a to §0e)

R43 is a **documentation/design-alignment** change. It does not change the normative text of F1 (ordinary reuse), F2 (conflict hold), F5, the schema, the fail-closed conflict mechanics, evidence lineage, the fence rules, the R20 physical rules or any accepted decision. It re-labels every current statement that made replacement, supersession or takeover look available, or its governing question look undecided, so that the initial-profile boundary is unambiguous (§1a).

| Item | Disposition | Where |
|---|---|---|
| **R43-A** P-26 was "OWNER DECISION REQUIRED" and F1R/F3R "not grantable until P-26 is decided" | **Aligned with DL-044.** P-26 is decided for the initial profile: replacement/supersession is not part of the implementation; F1R/F3R replacement capability is unavailable and receives no grant. Ordinary R20 §4.1 reuse is unchanged. | §1a, §7.0, §7.4, §9.2, §11 (P-22, P-26), §12 |
| **R43-B** P-29 was "OWNER DECISION REQUIRED" | **Aligned.** For the same `artifact_key` a different `content_digest` remains a fail-closed conflict via the existing path (register-then-hold, F2 step 8 → F5); no different-digest recovery replacement is permitted; candidate and prior evidence are both preserved. | §1a, §7.6 conflict branch, §11 (P-29), §12.B |
| **R43-C** P-19 "Stalled-attempt lease/takeover not specified; Owner-reserved" | **Aligned.** No automatic lease expiry, takeover or reassignment of a stalled attempt in the initial profile; if the holder disappears the current fail-closed state is preserved. DL-044 defines **no** override or recovery procedure and none is designed here. | §1a, §7.5 closing note, §7.8b, §11 (P-19), §12.B |
| **R43-D** P-33 (who may call F1R; authority evidence) and P-36 (target-loss closure) were Owner-reserved / proposals | **Deferred and inactive** with the replacement path, as DL-044 states. Not decided and not asked in the initial profile. P-35 (replacement-operation identity) is likewise inactive because it exists only for F1R; it is not separately decided. | §11, §12 |
| **R43-E** P-37 (F1R requester validation before idempotency) | **Remains a proposal.** It is an F1R-specific rule and is not promoted to a general rule. | §11 |
| **R43-F** §7.5R, §7.8, §7.8a, §7.8b and every row/sentence describing F1R, F3R, `ARTIFACT_REPLACE_RESERVE`, the `replacement_*` columns, the ROR and `REPLACEMENT_TARGET_LOST` | **Re-labelled** "excluded from the initial profile; historical / future-option material". Their algorithms are carried forward byte-for-byte; only headings, banners, status cells and cross-reference sentences changed. | banners in §6.2, §6.7, §7.5R, §7.8, §7.8a, §7.8b, §8, §8.1, §13 |
| **R43-G** consistency search of the complete draft for every reference to P-19, P-26, P-29, P-33, P-36, P-37, F1R, F3R, replacement, supersession, takeover and lease | **Performed; result in §14f and in the R43 report.** | §14f |

**What DL-044 does not decide (kept OPEN, not decided here).** See §1a, "Matters DL-044 leaves open".

**Historical sections.** §0a to §0e (R42 to R38 change maps) and §14 to §14e are historical records. Where they say P-19, P-26, P-29, P-33 or P-36 were Owner-reserved or undecided, that was true when written; **for the current profile §0, §1a, §11 and §12 govern.** They are not rewritten.

**Unchanged, as in R42.** `uuid_send` behavior remains NOT VERIFIED; all SQL, database, Lab, runtime and Production checks remain NOT RUN; F1R and F3R remain granted to no role.

---


## 0a. R42 change map (carried forward unchanged; R41 review → R42 corrections)

R42 is a **documentation-only** correction. The normative F1R algorithm of §7.5R (step 3 slot lock and byte comparison recorded only; step 5 intent completeness; step 6 requester validation for every call; step 6b conditional F5 `IDENTITY_CONFLICT`; step 7 ROR build and idempotency lookup; steps 8–11) is **unchanged**. No schema, policy, grant, lock, transaction boundary, decision or Owner-reserved matter was changed.

| Item | Disposition | Where |
|---|---|---|
| **R42-A** the F5 summary named "F1R (step 3)" as an inline caller, which no longer matches the R41 order (the F5 write is at step 6b) | **Corrected.** Only the F1R call-site reference now reads "step 6b". The other call sites are unchanged: F1 (step 7), F2 (step 8), F3 (step 3). | §7.0, F5 bullet |
| **R42-B** the T1R transaction summary listed "slot lock, ROR build and idempotency lookup, target check, …", implying idempotency right after the slot lock and omitting the requester check | **Corrected.** The row now gives the R41 order: slot lock and canonical-byte comparison → requester validation (step 6) → conditional F5 (step 6b) → ROR build and idempotency lookup (step 7) → allow-list / target / current-attempt checks → attach or reserve. Same single short transaction, committed before file I/O. | §8, transaction table row "Reserve replacement" |
| Consistency search of the complete draft for F1R step references and stale descriptions of the F1R order | **Performed; result in §14e and in the R42 report.** No other current text describes the pre-R41 order. Historical R40 records (§0c, §14c) are carried forward unchanged and remain marked historical. | §14e |

**Decision dependencies (unchanged, none decided here).** P-19, P-26, P-29, P-33 and P-36 remain OWNER DECISION REQUIRED / Owner-reserved; P-37 remains a PROPOSAL only. F1R and F3R remain granted to no role. `uuid_send` behavior remains NOT VERIFIED; all SQL, database, Lab, runtime and Production checks remain NOT RUN.

## 0b. R41 change map (carried forward unchanged; R40 findings → R41 corrections)

| Finding | Severity | Disposition | Where |
|---|---|---|---|
| **R40-R01** F1R returned a same-key replay (step 6) before validating the current caller's research attempt (step 7), so a nonexistent, terminal or SPEC-incompatible requester could receive the recorded attempt and fence | HIGH | **Resolved.** Requester validation (exists; latest state CREATED or RUNNING; SPEC compatibility with the slot — the F1 §7.5 step 4 rule) is now **step 6, before the idempotency lookup (step 7)**, and applies to **every** F1R call: new key, same-key replay, different-key attach. A requester that fails the rule receives only a rejection (`REJECTED_SPEC_MISMATCH` with a detail code) and **no attempt id and no fence**; nothing is written. Requester identity stays **excluded** from the ROR (P-13, DL-040): identity exclusion and eligibility validation are separate. A previously valid requester that has become terminal is rejected on replay, exactly as F1 step 4 precedes F1 step 9. A different valid requester replaying the same key receives the recorded result; the immutable row is not rewritten, and `requesting_research_attempt_id` records **the first accepted requester for that key** — later replay requesters are validated but not recorded, and no audit ledger is introduced. As a necessary consequence, the F1R slot-identity-mismatch write (`IDENTITY_CONFLICT` hold) moved from step 3 to step 6b so that an unvalidated caller cannot open a hold. Replay after replacement completion still works for a currently valid requester, because requester validation precedes the idempotency lookup and the target-state check (step 9) still follows it. | §7.5R (steps 5–11, §7.5R.1, new §7.5R.2 case matrix), §7.8a, §8.1 |
| **R40-R02** ROR frame 3 said "the 16 raw octets" of the target UUID without naming the byte mapping | LOW | **Resolved.** Frame 3 is the 16 octets of the `uuid` value in RFC 9562 / RFC 4122 network (big-endian) byte order, equal to the 32 hexadecimal digits of the canonical text form read as 16 bytes; the builder primitive is `uuid_send(uuid)` (cross-check: hex-decode of the hyphen-free canonical text). The mapping depends only on the 128-bit value, not on input spelling, locale, `client_encoding` or `DateStyle`. IB-17, the field trace and a worked example (§7.5R.3) are updated. Frame count, order, length prefixes, version constant, slot-key frame and all semantic fields are unchanged. | §7.5R, §7.5R.1, §7.5R.3, IB-17 |

**Preserved from R40 (unchanged):** replacement operation identity and the composite FK; NULL-safe CHECKs; F1R and F3R granted to no role; F1 refusal to attach an ordinary caller to a replacement attempt; explicit F4 target-loss closure; append-only lineage; R20 §4.1 ordinary finalized reuse; DL-040 single research parent; the one-FINALIZED index.

**Decision dependencies (unchanged, none decided here).** P-19, P-26, P-29, P-33 and P-36 remain OWNER DECISION REQUIRED / Owner-reserved; the R40 availability gap (vanished fence holder) and the content re-finalization question (§12.B item 13) stay open. **Added by R41 as a proposal only:** P-37 (requester validated before replay; first-accepted-requester semantics). Opaque authority and actor references are audit data and are not proof of authorization.

## 0c. R40 change map (carried forward unchanged; R39 findings → R40 corrections)

| Finding | Severity | Disposition | Where |
|---|---|---|---|
| **R39-R01** F1R idempotency did not bind reason, authority reference and actor reference; same-key replay and attach-to-active compared only the slot bytes and the target | HIGH | **Resolved.** A distinct, database-built *replacement-operation request* (ROR, `replace-op-v1`) covers the artifact slot identity (`artifact_key`) **and** target, reason, authority reference and actor reference in an injective length-prefixed encoding. The slot's own `canonical_request` stays separate and is still verified byte-for-byte against the stored slot (F1R step 3). The idempotency row for the replacement scope stores the ROR bytes and digest and four typed intent columns; a composite FK to the attempt makes "row intent = attempt intent" **declarative**. Same key with any changed field returns `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST`; a different key can attach to an active replacement attempt only when all four intent fields equal the attempt's immutable columns, otherwise `REJECTED_REPLACEMENT_INTENT_MISMATCH` (no write). The requester research attempt is the only excluded field and §7.5R states why. | §6.2, §6.7, §7.5R (incl. §7.5R.1 field trace), §7.8a, §8.1 |
| **R39-R02** the `ARTIFACT_REPLACE_RESERVE` CHECK admitted a NULL `artifact_result_kind` | MEDIUM | **Resolved.** Explicit `artifact_result_kind IS NOT NULL` plus a `COALESCE(… IN (…), false)` form so no conjunct can evaluate to NULL. **All** CHECKs of §§5–6 were re-read under TRUE/FALSE/NULL (§14c); one further three-valued weakness was found and fixed (R40-N01 below). | §6.7, §6.3, §14c |
| **R39-R03** F3R catalogue said `rss_writer`; grants said no role | MEDIUM | **Resolved.** The catalogue row for F3R now reads "no grant until P-26 is decided; grantee Owner-reserved (P-33)", identical to F1R; §7.0, the F3R heading, §9.2 and P-33 agree. No grantee or grant is invented. | §7.0, §7.4, §7.8, §9.2 |
| **R39-R04** target invalidation/quarantine after F2 and before F3R left the replacement attempt current; ordinary F1 could not create a new attempt | MEDIUM | **Resolved.** F3R (and F2) still reject without mutation. The **fence holder** then closes the attempt explicitly through F4 `ABORTED` with reason `REPLACEMENT_TARGET_LOST`; F4 replay is idempotent. Only then can ordinary F1 reserve a new ordinary attempt. Ordinary F1 meeting a still-current replacement attempt now returns `REJECTED_ACTIVE_REPLACEMENT_ATTEMPT` instead of attaching to it. *N* is preserved as an orphan DRAFT with its full lineage. | §7.8a, §7.8b, §7.5, §7.9 |
| **R40-N01** (found by the three-valued re-read; not an R39 finding) completeness CHECK on `artifact_generation` relied on a `seam_reconciliation_result = 'RECONCILED'` comparison that is NULL for a NULL result | LOW | **Fixed** with `IS NOT DISTINCT FROM`. It was already masked by the sibling CHECK that forces a COMPOSED generation to carry a non-NULL result, so no behavior changes; the strengthening makes the CHECK correct on its own. | §6.3, §14c |

**Decision dependencies (kept explicit and unchanged).**
- **P-26 (OWNER DECISION REQUIRED).** Whether identical-content replacement/supersession is permitted at all. If rejected or undecided: F1R and F3R remain ungranted, the `replacement_*` columns stay NULL, and supersession is unavailable; every other part of the design is unaffected.
- **P-29 (OWNER DECISION REQUIRED).** Only the fail-closed conflict mechanics exist; whether a different-digest recovery replacement may ever be accepted is not decided.
- **P-33 (OWNER DECISION REQUIRED).** Who may call F1R and what the authority reference must evidence. The draft records opaque authority and actor references as audit data, **does not verify them, and does not claim that they prove authorization**; F1R and F3R are granted to nobody.

**Added by R40 as proposals only (none is an Owner decision):** P-35 (replacement-operation identity `replace-op-v1` and the attach rule), P-36 (F4 closure reason `REPLACEMENT_TARGET_LOST`, F4 terminal-replay rule, F1 refusal to attach to a replacement attempt); implementation blocker IB-17 (the ROR builder body). §11 and §12 list them.

R39 §K dispositions (P-13 attach-to-active, local non-authoritative restore audit, P-07/P-08/P-11 and other reserved choices provisional, tamper-evidence/roles/lease/migration/deployment out of scope) are preserved unchanged.

## 0d. R39 change map (carried forward unchanged; R38 findings → R39 corrections)

| Finding | Severity | Disposition | Where |
|---|---|---|---|
| **R38-R01** F3R unreachable: F1 step 10 never reserves a replacement attempt | CRITICAL | **Resolved end to end, conditionally.** A new, distinct writer F1R `reserve_replacement_attempt` (own idempotency scope, own immutable `replacement_*` columns on the attempt, no grantee) is the only way to create the current RUNNING attempt that F2/F3R need while a FINALIZED generation exists. F3R accepts only attempts created by F1R; F3 refuses them. The reachability chain F1R → F4 → F2 → F3R is proved state by state, including races with ordinary reuse, another replacement, conflict hold, stale and failed attempts. **The whole path depends on P-26 and is ungranted until the Owner decides**; if P-26 is not approved, supersession is unavailable and nothing else changes. | §7.5R, §7.6, §7.7, §7.8, §7.8a, §6.2, §6.7 |
| **R38-R02** P-29 different-digest conflict could not satisfy the incident FKs | HIGH | **Resolved.** "Register-then-hold": F2 inserts the candidate DRAFT generation (+ its DRAFT transition and parent rows) first, then F5 opens the `CONTENT_DIGEST_MISMATCH` incident naming that new row and the existing reference row, in **one** transaction that commits. The attempt is ABORTED (`CONFLICT_HOLD_OPENED`); the slot enters `CONFLICT_HOLD`; the quarantined generation is never touched; nothing is finalized, adopted, deleted or rewritten. The policy question (P-29) stays open. No schema change. | §7.6 step 8, §7.9 F5, §6.4, §7.10 |
| **R38-R03** `check_slot_state` decoded a jsonb text as hex | MEDIUM | **Fixed.** The initializer is removed; the typed `NEW.artifact_key` is used; the same typed-field correction is applied to the two sibling check functions; attachment and known-weakness text re-checked and updated. Still NOT PARSED / NOT EXECUTED. | §7.1 |
| **R38-R04** replacement intent vs ordinary reuse undefined | MEDIUM | **Resolved.** F1 has no mode and cannot be made to bypass finalized reuse; replacement intent is a different function, a different idempotency scope and a mandatory explicit target generation; requester identity (P-13) and the single research parent (DL-040) are preserved. Authority/role is stated as unresolved, not invented. | §7.5, §7.5R, §6.7 |

**Decision dependencies (kept explicit).**
- **P-26 (OWNER DECISION REQUIRED).** The replacement path presents a *candidate* route for identical-content supersession. If P-26 is rejected or undecided: F1R and F3R remain ungranted, `replacement_*` columns stay NULL, and supersession is unavailable; every other part of the design is unaffected.
- **P-29 (OWNER DECISION REQUIRED).** Only the conservative fail-closed conflict path is made coherent. Whether a different-digest recovery replacement may ever be accepted is not decided; no function in this draft accepts one.
- **P-33 (new).** Who may call F1R and what authority evidence is required is Owner-reserved; the draft records opaque authority/actor references and grants the function to nobody.

R38 §K dispositions (P-13 attach-to-active, local non-authoritative restore audit, P-07/P-08/P-11 and other reserved choices provisional, tamper-evidence/roles/lease/migration/deployment out of scope) are preserved unchanged.

## 0e. R38 change summary (carried forward unchanged; R37 findings → R38 corrections)

| Finding | Severity | Disposition in this draft | Where |
|---|---|---|---|
| R37-R01 supersession impossible under one-FINALIZED index; F3/F8 contradictory | CRITICAL | **Resolved.** F3 only finalizes when no FINALIZED generation exists. A separate slot-locked replacement function (F3R) appends the old row's `FINALIZED → SUPERSEDED` and the successor's `DRAFT → FINALIZED` in one transaction, in an order that never lets two rows be FINALIZED, even inside the transaction. Different-digest successor is a conflict, not a supersession. Proved step by step against the index. | §7.8 (F3R), §7.7 (F3), §7.9 (F8), §6.5 |
| R37-R02 execution SPEC not tied to slot SPEC | HIGH | **Resolved declaratively.** Kind contract declares `spec_binding`; slot and artifact attempt carry it; composite FKs force `(artifact_key, spec_id)` and `(research_attempt_id, spec_id)` agreement; SPEC-less kinds are explicit. | §4.1, §6.1, §6.2 |
| R37-R03 outcome evidence eligibility | HIGH | **Resolved.** `record_outcome` contract specified; evidence must be a FINALIZED generation of an OPEN slot, SPEC/stage compatible, and (declaratively) digest- and SPEC-consistent. Evidence never promotes an artifact. | §5.4, §7.11 (R6) |
| R37-R04 parent list not bound to the canonical request | HIGH | **Trust boundary stated.** Parents are slot-level identity (`artifact_slot_parent`), generation-level rows must equal them declaratively, but equality of the structured list to the hashed canonical bytes is a **trusted-canonicalizer obligation**, not a database check. | §6.1, §6.5, §7.12 |
| R37-R05 adoption predicates incomplete; P-20 | HIGH | **Resolved.** Every R20 §2.2 predicate enumerated with its source (inherited / compared); P-20 **withdrawn**; retry by a later fence is permitted. | §7.10 (F7), §6.3 |
| R37-R06 placeholder triggers/functions | HIGH | **Resolved by split.** Exact `CREATE TRIGGER` attachments; candidate PL/pgSQL for generic guards; full signatures and algorithmic contracts for every writer; function bodies that remain pseudocode are marked **NOT IMPLEMENTED — implementation blocker** (IB-nn). | §7, §12.A |
| R37-R07 cycle freeze stricter than R16 | MEDIUM | **Resolved.** Header frozen at the first `cell_disposition` insert (first candidate evaluated), in the same transaction; pre-freeze amendments audited. R37's stricter rule withdrawn as a default. | §5.1, §5.2 |
| R37-R08 P-17 source misstated | MEDIUM | **Corrected.** R20 §6.2 requires the link; mandatory when a new generation replaces a post-restore QUARANTINED one; column shape remains provisional. | §6.3, §7.6, P-17 |
| R37-R09 `opaque_ref` not a privacy sanitizer | MEDIUM | **Resolved.** `opaque_ref` is a syntactic token only; public incident references are database-generated; public views expose only generated references and allow-listed fields. No privacy guarantee for private refs is claimed. | §4, §6.4, §6.8 |
| R37-R10 P-13 clarification | MEDIUM | **Accepted and clarified:** `requesting_research_attempt_id` records the later requester only and never changes computation provenance. | §6.7, §7.5 |
| R37-R11 idempotency result shape | LOW | **Resolved.** Exact per-scope shape, plus `result_kind` for artifact reservations (attempt XOR generation). | §6.7 |

**Dispositions required by R38 §K (all preserved):** (1) P-13 attach-to-active: the artifact-production ATTEMPT keeps its single original research-execution parent; the later requester is recorded on the idempotency row only; no second computation-provenance parent exists. (2) The three restore-barrier relations are a **local, non-authoritative audit and gating mechanism** for R20 post-restore reconciliation; they do not mirror journal status, do not select checkpoints, do not establish recoverability and do not replace DL-035/DL-042; no PostgreSQL journal or recoverability projection exists. (3) P-07/P-08/P-11 and all other Owner-reserved choices stay provisional. (4) Tamper-evidence, role assignment, lease/takeover policy, migration, deployment and operational recovery are out of scope.

## 1. Purpose, scope and governing decisions

Same scope as R37: candidate PostgreSQL relations, constraints, indexes, guard triggers, controlled-writer functions and transaction boundaries for the **Research State Store metadata only**.

| Source | Status | Used for |
|---|---|---|
| DL-032 | OWNER-ACCEPTED | Separate store; Ledger v3 unchanged. |
| DL-033 | OWNER-ACCEPTED | PostgreSQL holds metadata and references; artifact bytes outside. |
| DL-034 (R18) | OWNER-ACCEPTED | Three identities, exact-match reuse, state machines, fencing, incremental contract, redaction. |
| DL-035, DL-036, DL-037 | OWNER-ACCEPTED | External journal is the authority outside PITR; R20 §§2–6, 11–18; four checkpoint events; distinct attempt identities. |
| DL-040 (D1) | OWNER-ACCEPTED | Cycle-bound research-execution attempt, nullable SPEC for pre-SPEC discovery, 0..N artifact attempts each with exactly one execution parent, `artifact_parent` multi-input lineage, adoption provenance separate, one PROMOTED CELL ⇄ at most one SPEC. |
| DL-041 (D2), DL-042 (D3) | OWNER-ACCEPTED | External journal envelope and fail-closed `RECOVERY_HOLD` — stored **nowhere** in this schema. |
| DL-044 | OWNER-ACCEPTED (initial profile only) | P-26: no finalized-artifact replacement/supersession; F1R/F3R unavailable, no grant. P-29: different digest for the same `artifact_key` stays a fail-closed conflict. P-19: no automatic lease expiry, takeover or reassignment of a stalled attempt. P-33 and P-36 inactive/deferred with the replacement path; P-37 a proposal. Does **not** approve SQL/DDL, implementation, database/Lab/runtime access, deployment or Production action, and changes no other decision. |
| DL-053 | OWNER-ACCEPTED (2026-12-27) | R49-D01, Option A: one-time, cluster-level `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` by the bootstrap superuser after `rss_owner` exists and before `rss_owner` creates SECURITY DEFINER writer functions that carry `SET rss.writer_ctx = 'controlled'`; no `ALTER SYSTEM`, no `WITH GRANT OPTION`, nothing for `PUBLIC` or `rss_writer`; the GUC is not an authentication secret. Incorporated by R50 (§7.4a). Changes no F4 semantics and authorizes no other writer, real database or cluster, Lab execution, deployment or Production action. |
| R16, R20 | R16 PROPOSED (engine text superseded by DL-033); R20 PROPOSED as a whole, §§2–6, 11–18 accepted by DL-036 | Record families; conflict, adoption, restore rules. |

**Not in this store (by decision):** journal events, journal head, checkpoint ledger, recovery epoch or decision, any authoritative or status projection of external checkpoint/journal state, payload bytes, raw or guarded data, access grants, observation-territory authority. The wording "no checkpoint/recoverability projection" means exactly: *no authoritative or status projection of the external journal or checkpoint state*. The local restore-operation audit (§6.6) is a separate R20 requirement and is not such a projection.

## 1a. Initial-profile boundary (DL-044) — what is in and out

**DL-044 is an initial-profile decision, not a permanent prohibition.** A future replacement or takeover extension requires concrete need, evidence, independent review and a separate Owner decision. This section is the single place that states the boundary; every other section defers to it.

| Behavior | Initial profile | Where described |
|---|---|---|
| **Ordinary reuse of an already-finalized matching artifact (R20 §4.1)** | **PRESERVED, unchanged.** F1 step 10 returns the FINALIZED generation; there is no replacement mode, flag or parameter. | §7.5 F1 steps 10–11 |
| **Same-key / different-digest conflict and conflict hold (P-29)** | **PRESERVED, fail-closed.** F2 registers the candidate as DRAFT, then F5 opens the `CONTENT_DIGEST_MISMATCH` incident and the slot enters `CONFLICT_HOLD`; the candidate and the prior (reference) generation are both kept as evidence. **No different-digest recovery replacement is permitted.** | §6.4, §7.6 steps 8, §7.9 (F5, F6) |
| **Replacement / supersession of a FINALIZED generation (P-26)** | **EXCLUDED.** F1R and F3R replacement capability is unavailable and receives no grant. | §7.5R, §7.8, §7.8a, §7.8b (future-option only) |
| **Automatic lease expiry, takeover or reassignment of a stalled artifact attempt (P-19)** | **EXCLUDED.** If the fence holder disappears, the attempt stays current and the fail-closed state is preserved. **No override or recovery procedure is defined by DL-044 or by this draft.** | §7.5 closing note, §7.8b |
| **Replacement-only authorization (P-33) and target-loss closure (P-36)** | **DEFERRED / inactive** with the replacement path. Not decided. | §11 |
| **Replacement-operation identity (P-35)** | **Inactive** (exists only for F1R). Not separately decided. | §7.5R, §11 |
| **Requester validation before idempotency in F1R (P-37)** | **PROPOSAL only.** Not promoted to a general rule. | §11 |
| **Replacement design text** | **Historical / future-option material only.** Not an initial implementation path. | banners in §7.5R, §7.8, §7.8a, §7.8b |

**Consequences for the inert replacement text that remains in the draft.** No function in the initial profile can write a `replacement_*` column, the idempotency scope `ARTIFACT_REPLACE_RESERVE`, the `REPLACEMENT_TARGET_LOST` reason or a `FINALIZED → SUPERSEDED` transition (F1R and F3R are the only writers and are unavailable). The columns, the scope, the composite foreign key, the branches in F1 step 11, F2 steps 6 and 8, and F3 step 2 that test for a replacement attempt, and the supersession trigger and edge text are therefore **inert** in the initial profile: they remain NULL / unreachable and are retained unchanged as part of the future-option record. **Whether an initial DDL should omit the inert columns and branches is not decided here**; R43 makes no schema change.

**Matters DL-044 leaves open (none is decided here).**

1. **F4 terminal-replay rule.** P-36 bundled three proposals, one of which was a generic F4 terminal-replay rule. For the initial profile the terminal-repeat **semantics** are decided by **DL-045 (OWNER-ACCEPTED)**: after the normal fence checks, exact terminal state + exact recorded reason is a successful idempotent replay with no write; same terminal state with a different reason is rejected without mutation; a different terminal target is rejected as an illegal edge. The result vocabulary is accepted by **DL-048**: the replay is `REPLAYED_TERMINAL_STATE` (R4), the reason mismatch `REJECTED_REASON_MISMATCH` (R5), the illegal edge `REJECTED_ILLEGAL_EDGE` (R6); a newly applied transition is `TRANSITION_APPLIED` (R9). **DL-049** places the replay check before ordinary reason validation. The historical name `ALREADY_TRANSITIONED` is **not adopted**. The P-36 elements `REPLACEMENT_TARGET_LOST` and F1's refusal to attach to a replacement attempt stay DEFERRED / inactive. The ordinary rejection taxonomy and caller reason allow-list required by DL-046 are accepted choice by choice in DL-047 to DL-052 (§7.9a); the draft as a whole remains **NOT APPROVED**.
2. **Override or recovery for a stalled attempt.** None exists; none is designed (DL-044 defines none).
3. **Ordinary recovery link (R20 §6.2, P-17).** F2 step 7 (a new ordinary generation after a restore-QUARANTINED generation carries `recovers_generation_id`) is not F1R/F3R and is not addressed by DL-044. It is unchanged and P-17 remains provisional.
4. **Content re-finalization after target loss (§12.B item 13).** Unchanged, OPEN / NOT SPECIFIED.
5. **Inert replacement DDL and branches** (above): retained or omitted in a future initial DDL is not decided.
6. **Everything else Owner-reserved in R42** (P-06, P-07, P-08, P-11, tamper-evidence, roles, migration, deployment) is unchanged.

---


## 2. Reading guide and conventions

- Schema `rss`; names are candidates (P-01). Keys are `uuid` from the PostgreSQL 18 built-in `uuidv7()` (P-02); ordering by id or time is never lifecycle authority — explicit sequence columns are.
- Content addresses are `bytea` + algorithm id; store-level allow-list `sha256` only (P-03), which does **not** select the external journal's digest. The built-in `sha256(bytea)` can check a stored address against its own stored canonical bytes; it cannot check payload digests (bytes are outside the database).
- Canonical bytes are stored opaquely with a profile id; PostgreSQL compares bytes and never parses them (P-04). **Consequence, stated once and applied throughout:** any property that is only visible *inside* canonical bytes (for example the exact parent list) is a **trusted-writer obligation**, never described as database-enforced (§7.12).
- **`opaque_ref` is a syntactic token type only.** Its pattern rejects slash, backslash, whitespace and `@`; it still admits host-like, address-like and host:port-like strings. It is a format check, **not** a privacy sanitizer. Privacy of values placed in private references is a writer-side obligation that the DDL cannot enforce.
- Append-only means: guard triggers reject UPDATE, DELETE and TRUNCATE (also for the owner), and no application role has table DML. A superuser or owner can still disable triggers; the store is **not tamper-evident** (§9.3).
- History tables are the authority for lifecycle; a projection column exists only where an index or constraint needs it, and a deferred trigger forces it to equal the latest history row.
- Isolation `READ COMMITTED` + explicit row locks in a fixed order: slot → attempt → generations ascending by id → barrier (P-05). `serialization_failure`, `deadlock_detected`, `unique_violation` and `lock_not_available` are retryable and re-enter through the idempotent function.

## 3. Relation map

Twenty-five relations (R37's 23 plus `artifact_slot_parent` and `cycle_header_amendment`).

```
RESEARCH LIFECYCLE
  research_cycle ◄── cycle_transition, cycle_header_amendment
        ▲
        ├── candidate_cell ◄── cell_disposition   (first insert freezes the cycle header)
        │          ▲
        │          └── research_spec  (source_cell_id UNIQUE; PK = content address)
        └── research_execution_attempt (cycle_id NOT NULL; spec_id NULL for pre-SPEC discovery)
                   ▲   ▲
                   │   └── research_attempt_transition
                   └── research_outcome ◄── outcome_evidence (→ artifact_generation), outcome_review

ARTIFACT PUBLICATION
  artifact_kind_contract ◄── artifact_publication_slot (PK artifact_key; spec_binding; OPEN / CONFLICT_HOLD; fence counter)
                                  ▲   ▲                  ▲
                                  │   └ artifact_slot_parent (identity-level ordered parents)
                                  │                      └── artifact_conflict_incident ◄── artifact_slot_event
                                  └── artifact_production_attempt (research_attempt_id NOT NULL; SPEC agrees with slot)
                                             ▲  ▲
                                             │  └── artifact_attempt_transition
                                             └── artifact_generation (immutable payload record; state projection)
                                                        ▲  ▲
                                                        │  └── artifact_generation_transition (append-only authority)
                                                        └── artifact_parent (resolved parent generations, must equal slot parents)

IDEMPOTENCY            idempotency_record
RESTORE AUDIT (local, non-authoritative)   restore_barrier ◄── restore_barrier_event, restore_reconciliation_item
```

### 3.1 Cardinalities and how each is carried

| Edge | Cardinality | Carried by |
|---|---|---|
| research attempt → cycle | N : 1 required | NOT NULL FK |
| research attempt → SPEC | N : 0..1; NULL for `DISCOVERY_SCAN`, required for `CONFIRMATION` | CHECK + composite FK `(spec_id, cycle_id)` |
| SPEC → source CELL | exactly 1, PROMOTED, same cycle | NOT NULL composite FK to `cell_disposition` |
| PROMOTED CELL → SPEC | 0..1 | UNIQUE `source_cell_id` |
| research attempt → artifact attempts | 1 : 0..N | NOT NULL FK on the artifact attempt (DL-040) |
| artifact attempt → research attempt | N : exactly 1 | NOT NULL FK; unchanged by attachment |
| artifact attempt SPEC ⇄ slot SPEC ⇄ research attempt SPEC | equal when the kind is SPEC-bound | composite FKs, §6.1–6.2 |
| artifact attempt → slot | N : 1; at most one `is_current` | FK + partial unique index |
| generation → artifact attempt | 1 : 1 | UNIQUE `artifact_attempt_id` |
| slot → FINALIZED generation | 0..1 at every committed and every intra-transaction instant | partial unique index + ordered writes (§7.8) |
| slot → ordered parents | 0..N, identity-level | `artifact_slot_parent` |
| generation → resolved parents | exactly the slot's parents | composite FK + deferred completeness check |
| generation → adoption source | 0..1, same slot | composite self FK |
| generation → recovery predecessor | 0..1, same slot | composite self FK (shape provisional, P-17) |
| outcome → attempt and SPEC | exactly 1 each, SPEC = attempt's SPEC | composite FK |
| outcome evidence → generation | N : 1 with immutable digest | composite FK + `record_outcome` checks |

Distinct edges kept separate: **computation origin** (artifact attempt → research attempt), **publication attempt** (generation → artifact attempt), **adoption source**, **multi-input lineage** (slot parents / `artifact_parent`), **recovery predecessor** and **supersession successor** (a transition-row field, not a generation column).

## 4. DDL draft — preamble, domains, reference relation

```sql
-- PROPOSED DRAFT — NOT EXECUTED — NOT APPROVED.
CREATE ROLE rss_owner             NOLOGIN;   -- owns objects; owns SECURITY DEFINER functions
CREATE ROLE rss_writer            NOLOGIN;   -- EXECUTE on controlled functions only
CREATE ROLE rss_reader            NOLOGIN;   -- SELECT on public views only (not an access grant)
CREATE ROLE rss_conflict_operator NOLOGIN;   -- P-14
CREATE ROLE rss_restore_operator  NOLOGIN;   -- P-14

-- BOOTSTRAP PREREQUISITE (DL-053; see section 7.4a). Run ONCE per applicable PostgreSQL cluster, by the bootstrap superuser,
-- only after rss_owner exists and before rss_owner creates any SECURITY DEFINER writer function whose function configuration
-- contains SET rss.writer_ctx = 'controlled'. Cluster-level parameter ACL (not database-local). Not repeated per function.
-- No ALTER SYSTEM, no WITH GRANT OPTION, nothing for PUBLIC or rss_writer.
GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;

CREATE SCHEMA rss AUTHORIZATION rss_owner;
SET ROLE rss_owner;

-- SYNTACTIC token types only. None of them is a privacy sanitizer (see §2).
CREATE DOMAIN rss.opaque_ref    AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$');
CREATE DOMAIN rss.version_label AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._+-]{0,63}$');
CREATE DOMAIN rss.reason_code   AS text  CHECK (VALUE ~ '^[A-Z][A-Z0-9_]{2,63}$');
CREATE DOMAIN rss.digest_bytes  AS bytea CHECK (octet_length(VALUE) BETWEEN 16 AND 64);
CREATE DOMAIN rss.digest_alg_id AS text  CHECK (VALUE IN ('sha256'));            -- P-03

-- Database-GENERATED public reference (R37-R09). Fixed 4-letter prefix + 32 hex digits of a random UUID.
-- It carries no caller-supplied text, so it cannot contain a host, address or path.
CREATE DOMAIN rss.public_ref AS text CHECK (VALUE ~ '^INC-[0-9a-f]{32}$');
CREATE FUNCTION rss.new_public_incident_ref() RETURNS rss.public_ref LANGUAGE sql VOLATILE
  AS $$ SELECT ('INC-' || replace(gen_random_uuid()::text, '-', ''))::rss.public_ref $$;

-- Result of every controlled writer. Conflict outcomes are RETURNED (so the hold and its incident COMMIT);
-- only integrity violations and programming errors RAISE.
CREATE TYPE rss.op_result AS (
  result_code            text,
  artifact_attempt_id    uuid,
  artifact_generation_id uuid,
  fence_token            bigint,
  incident_id            uuid,
  detail_code            rss.reason_code          -- allow-listed explanation, never free text
);
```

### 4.1 `artifact_kind_contract` — versioned artifact-kind declaration (R18 §13.1, §13.3; R37-R02, R37-R03)

The relation stores only that a declaration exists, its version, whether the kind is stage-bearing, whether it is incremental, **whether it is bound to a SPEC**, and whether it may serve as outcome evidence. The incremental contract's *content* stays in its versioned document; no universal lookback, overlap or retention horizon is defined here.

```sql
CREATE TABLE rss.artifact_kind_contract (
  artifact_kind_id             rss.opaque_ref    NOT NULL,
  contract_version             rss.version_label NOT NULL,
  stage_bearing                boolean           NOT NULL,   -- R18 §13.1
  supports_incremental         boolean           NOT NULL,   -- R18 §13.3
  incremental_contract_version rss.version_label,
  incremental_contract_digest  rss.digest_bytes,
  incremental_digest_alg       rss.digest_alg_id,
  spec_binding                 text              NOT NULL CHECK (spec_binding IN ('SPEC_BOUND','SPEC_NOT_APPLICABLE')),   -- P-26b
  may_be_outcome_evidence      boolean           NOT NULL DEFAULT false,                                                -- P-27
  recorded_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (artifact_kind_id, contract_version),
  UNIQUE (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding),
  CHECK (supports_incremental = (incremental_contract_version IS NOT NULL)),
  CHECK (supports_incremental = (incremental_contract_digest  IS NOT NULL)),
  CHECK (supports_incremental = (incremental_digest_alg       IS NOT NULL))
);
```

`SPEC_NOT_APPLICABLE` is the only way a slot may exist with no SPEC. Which concrete kinds are SPEC-bound is a per-kind contract fact supplied when the kind is declared; this draft does not enumerate kinds.

## 5. DDL draft — research lifecycle (R16 §3, DL-040)

### 5.1 `research_cycle`, `cycle_transition`, `cycle_header_amendment` (R37-R07)

R16 §3.1: cycle-defining fields become immutable **after the first candidate is evaluated**. R37's "immutable from creation" is withdrawn as a default. The first candidate evaluation is recorded by the first `cell_disposition` row of the cycle; the same transaction sets `header_frozen_at`, so freezing and first evaluation are atomic (§5.2, §7.11 R3).

```sql
CREATE TABLE rss.research_cycle (
  cycle_id                          uuid              PRIMARY KEY DEFAULT uuidv7(),
  workflow_grammar_version          rss.version_label NOT NULL,
  research_objective_id             rss.opaque_ref    NOT NULL,
  discovery_period                  tstzrange         NOT NULL,
  data_contract_id                  rss.opaque_ref    NOT NULL,
  code_identity                     rss.opaque_ref    NOT NULL,
  environment_identity              rss.opaque_ref    NOT NULL,
  pre_cycle_history_digest          rss.digest_bytes  NOT NULL,
  pre_cycle_history_alg             rss.digest_alg_id NOT NULL,
  candidate_generation_rule_id      rss.opaque_ref    NOT NULL,
  candidate_generation_rule_version rss.version_label NOT NULL,
  promotion_rule_id                 rss.opaque_ref    NOT NULL,
  promotion_rule_version            rss.version_label NOT NULL,
  header_frozen_at                  timestamptz,                 -- NULL until the first candidate is evaluated; set once, never cleared
  created_at                        timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK (NOT isempty(discovery_period) AND NOT lower_inf(discovery_period) AND NOT upper_inf(discovery_period)
         AND lower_inc(discovery_period) AND NOT upper_inc(discovery_period)),
  UNIQUE (cycle_id, promotion_rule_id, promotion_rule_version)
);

CREATE TABLE rss.cycle_header_amendment (          -- audit of pre-freeze corrections; append-only
  cycle_id        uuid        NOT NULL REFERENCES rss.research_cycle (cycle_id),
  amendment_seq   integer     NOT NULL CHECK (amendment_seq >= 1),
  field_name      text        NOT NULL CHECK (field_name IN
     ('workflow_grammar_version','research_objective_id','discovery_period','data_contract_id','code_identity',
      'environment_identity','pre_cycle_history_digest','pre_cycle_history_alg','candidate_generation_rule_id',
      'candidate_generation_rule_version','promotion_rule_id','promotion_rule_version')),
  prior_value     jsonb       NOT NULL,
  new_value       jsonb       NOT NULL,
  reason_code     rss.reason_code NOT NULL,
  recorded_at     timestamptz NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (cycle_id, amendment_seq, field_name)
);

CREATE TABLE rss.cycle_transition (
  cycle_id             uuid              NOT NULL REFERENCES rss.research_cycle (cycle_id),
  transition_seq       integer           NOT NULL CHECK (transition_seq >= 1),
  from_state           text,
  to_state             text              NOT NULL CHECK (to_state IN ('OPEN','CONFIRMATORY','CLOSED','ABORTED')),
  alpha_allocation_ref rss.opaque_ref,
  reason_code          rss.reason_code,
  recorded_at          timestamptz       NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (cycle_id, transition_seq),
  CHECK ((transition_seq = 1) = (from_state IS NULL)),
  CHECK ((to_state = 'CONFIRMATORY') = (alpha_allocation_ref IS NOT NULL)),
  CHECK (to_state <> 'ABORTED' OR reason_code IS NOT NULL)
);
```

Operational consequence of the R16-aligned rule (stated, not decided): a header can be corrected until the first disposition is recorded; the correction is itself audited. `amend_cycle_header` refuses while any research-execution attempt of the cycle is in state `RUNNING`, because such a run may be evaluating candidates before its disposition rows exist. If the Owner wants the stricter R37 rule, it is a one-line change (P-06, still an open workflow choice).

### 5.2 `candidate_cell` and `cell_disposition`

```sql
CREATE TABLE rss.candidate_cell (
  cell_id                          uuid              PRIMARY KEY DEFAULT uuidv7(),
  cycle_id                         uuid              NOT NULL REFERENCES rss.research_cycle (cycle_id),
  coordinates                      jsonb             NOT NULL CHECK (jsonb_typeof(coordinates) = 'object'),
  coordinates_digest               rss.digest_bytes  NOT NULL,
  coordinates_digest_alg           rss.digest_alg_id NOT NULL,
  evidence_window_ref              rss.opaque_ref,
  generated_by_research_attempt_id uuid,
  created_at                       timestamptz       NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (cell_id, cycle_id),
  UNIQUE (cycle_id, coordinates_digest)
);
CREATE INDEX candidate_cell_cycle_ix ON rss.candidate_cell (cycle_id);

CREATE TABLE rss.cell_disposition (
  cell_id                          uuid              PRIMARY KEY,
  cycle_id                         uuid              NOT NULL,
  disposition                      text              NOT NULL CHECK (disposition IN ('PROMOTED','NOT_PROMOTED','INSUFFICIENT_DATA','EVALUATION_FAILED')),  -- P-07
  reason_code                      rss.reason_code   NOT NULL,
  promotion_rule_id                rss.opaque_ref    NOT NULL,
  promotion_rule_version           rss.version_label NOT NULL,
  sufficiency_status               text              NOT NULL CHECK (sufficiency_status IN ('SUFFICIENT','INSUFFICIENT','NOT_ASSESSED')),
  descriptive_results              jsonb             CHECK (descriptive_results IS NULL OR jsonb_typeof(descriptive_results) = 'object'),
  evaluated_by_research_attempt_id uuid,
  recorded_at                      timestamptz       NOT NULL DEFAULT clock_timestamp(),
  FOREIGN KEY (cell_id, cycle_id) REFERENCES rss.candidate_cell (cell_id, cycle_id),
  FOREIGN KEY (cycle_id, promotion_rule_id, promotion_rule_version)
    REFERENCES rss.research_cycle (cycle_id, promotion_rule_id, promotion_rule_version),
  UNIQUE (cell_id, cycle_id, disposition)
);
```

**Freeze enforcement (R37-R07):** a BEFORE INSERT trigger on `cell_disposition` row-locks the cycle row and sets `header_frozen_at` if it is NULL (candidate function `rss.freeze_cycle_on_first_disposition`, §7.1); a deferred constraint trigger asserts that every cycle having a disposition has `header_frozen_at IS NOT NULL`. `research_cycle` guard (§7.1): header columns may change only while `header_frozen_at IS NULL` and only inside `amend_cycle_header`; `header_frozen_at` may change only NULL → timestamp; all columns are immutable afterwards.

### 5.3 `research_spec` and `research_execution_attempt`

`research_execution_attempt` is the DL-040 general run identity: cycle-bound, purpose-typed, SPEC nullable for pre-SPEC discovery and required for confirmation. Its state history is `research_attempt_transition`.

```sql
CREATE TABLE rss.research_execution_attempt (
  research_attempt_id          uuid              PRIMARY KEY DEFAULT uuidv7(),
  cycle_id                     uuid              NOT NULL REFERENCES rss.research_cycle (cycle_id),
  spec_id                      rss.digest_bytes,                      -- FK added below, after research_spec exists
  purpose                      text              NOT NULL CHECK (purpose IN ('DISCOVERY_SCAN','DISCOVERY_DIAGNOSTIC','CALIBRATION','CONFIRMATION')),  -- P-08
  attempt_no                   integer           CHECK (attempt_no >= 1),                 -- per-SPEC ordinal, CONFIRMATION only
  retry_of_research_attempt_id uuid,
  is_audit_replay              boolean           NOT NULL DEFAULT false,
  protocol_identity            rss.opaque_ref    NOT NULL,
  code_identity                rss.opaque_ref    NOT NULL,
  environment_identity         rss.opaque_ref    NOT NULL,
  requested_data_interval      tstzrange,
  data_role_ref                rss.opaque_ref,                        -- reference only; never an access grant
  reproducibility_inputs       jsonb             CHECK (reproducibility_inputs IS NULL OR jsonb_typeof(reproducibility_inputs) = 'object'),
  created_at                   timestamptz       NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (research_attempt_id, cycle_id),
  UNIQUE (research_attempt_id, spec_id),
  UNIQUE (spec_id, attempt_no),                                       -- NULLs are distinct: only CONFIRMATION rows are constrained
  CHECK (purpose <> 'CONFIRMATION'   OR spec_id IS NOT NULL),         -- DL-040: confirmation requires a SPEC
  CHECK (purpose <> 'DISCOVERY_SCAN' OR spec_id IS NULL),             -- DL-040: pre-SPEC discovery has no SPEC parent
  CHECK ((purpose = 'CONFIRMATION') = (attempt_no IS NOT NULL)),
  CHECK (retry_of_research_attempt_id IS DISTINCT FROM research_attempt_id),
  FOREIGN KEY (retry_of_research_attempt_id, cycle_id)
    REFERENCES rss.research_execution_attempt (research_attempt_id, cycle_id)
);
CREATE INDEX research_attempt_cycle_ix ON rss.research_execution_attempt (cycle_id);
CREATE INDEX research_attempt_spec_ix  ON rss.research_execution_attempt (spec_id) WHERE spec_id IS NOT NULL;

CREATE TABLE rss.research_attempt_transition (
  research_attempt_id uuid            NOT NULL REFERENCES rss.research_execution_attempt (research_attempt_id),
  transition_seq      integer         NOT NULL CHECK (transition_seq >= 1),
  from_state          text,
  to_state            text            NOT NULL CHECK (to_state IN ('CREATED','RUNNING','SUCCEEDED','FAILED','ABORTED')),
  reason_code         rss.reason_code,
  recorded_at         timestamptz     NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (research_attempt_id, transition_seq),
  CHECK ((transition_seq = 1) = (from_state IS NULL)),
  CHECK (to_state NOT IN ('FAILED','ABORTED') OR reason_code IS NOT NULL)
);

CREATE TABLE rss.research_spec (
  spec_id                        rss.digest_bytes  PRIMARY KEY,       -- content address (R16 §3.3)
  spec_digest_alg                text              NOT NULL DEFAULT 'sha256' CHECK (spec_digest_alg = 'sha256'),   -- P-03
  canonical_spec                 bytea             NOT NULL,
  cycle_id                       uuid              NOT NULL REFERENCES rss.research_cycle (cycle_id),
  source_cell_id                 uuid              NOT NULL,
  source_cell_disposition        text              NOT NULL DEFAULT 'PROMOTED' CHECK (source_cell_disposition = 'PROMOTED'),
  hypothesis_family_id           rss.opaque_ref    NOT NULL,
  statistic_id                   rss.opaque_ref    NOT NULL,
  data_contract_id               rss.opaque_ref    NOT NULL,
  territory_manifest_digest      rss.digest_bytes,                    -- identity reference only; get_observation_territory() stays the authority
  territory_manifest_alg         rss.digest_alg_id,
  code_identity                  rss.opaque_ref    NOT NULL,
  protocol_identity              rss.opaque_ref    NOT NULL,
  environment_identity           rss.opaque_ref    NOT NULL,
  selection_rule_version         rss.version_label NOT NULL,
  pre_confirmation_history_digest rss.digest_bytes NOT NULL,
  pre_confirmation_history_alg   rss.digest_alg_id NOT NULL,
  inferential_validity_status    text              NOT NULL CHECK (inferential_validity_status IN ('NOT_ASSESSED','ASSUMPTIONS_UNRESOLVED','ASSUMPTIONS_DECLARED')),   -- P-09: a label, never a validity claim
  assumptions                    jsonb             CHECK (assumptions IS NULL OR jsonb_typeof(assumptions) = 'object'),
  created_at                     timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK (spec_id = sha256(canonical_spec)),
  CHECK ((territory_manifest_digest IS NULL) = (territory_manifest_alg IS NULL)),
  UNIQUE (source_cell_id),                                            -- at most one SPEC per PROMOTED CELL (DL-040)
  UNIQUE (spec_id, cycle_id),
  FOREIGN KEY (source_cell_id, cycle_id, source_cell_disposition)     -- exactly one source CELL; it must be PROMOTED; same cycle
    REFERENCES rss.cell_disposition (cell_id, cycle_id, disposition)
);

ALTER TABLE rss.research_execution_attempt
  ADD FOREIGN KEY (spec_id, cycle_id) REFERENCES rss.research_spec (spec_id, cycle_id);   -- MATCH SIMPLE: skipped when spec_id IS NULL
ALTER TABLE rss.candidate_cell
  ADD FOREIGN KEY (generated_by_research_attempt_id, cycle_id)
      REFERENCES rss.research_execution_attempt (research_attempt_id, cycle_id);
ALTER TABLE rss.cell_disposition
  ADD FOREIGN KEY (evaluated_by_research_attempt_id, cycle_id)
      REFERENCES rss.research_execution_attempt (research_attempt_id, cycle_id);
```

`spec_id` carries R16's content-address rule: `CHECK (spec_id = sha256(canonical_spec))` makes a SPEC row self-verifying. Because the canonical spec bytes must bind the cycle and source cell (otherwise the same bytes in two cycles would collide on the primary key and fail closed), that binding is a writer obligation (P-10).


(§5.3 is carried over from R37 without semantic change. Its FK on `(spec_id, cycle_id)` already guarantees that an attempt's SPEC belongs to the attempt's cycle.)

### 5.4 `research_outcome`, `outcome_evidence`, `outcome_review` (R37-R03)

```sql
CREATE TABLE rss.research_outcome (
  outcome_id                  uuid              PRIMARY KEY DEFAULT uuidv7(),
  research_attempt_id         uuid              NOT NULL,
  spec_id                     rss.digest_bytes  NOT NULL,
  outcome_type                rss.opaque_ref    NOT NULL,
  outcome_status              text              NOT NULL CHECK (outcome_status IN ('VALID','INVALID','INCONCLUSIVE','FAILED')),   -- P-07
  inferential_stage           rss.opaque_ref,                         -- stage this outcome is evidence for; NULL = not stage-specific (P-27)
  result_values               jsonb             NOT NULL CHECK (jsonb_typeof(result_values) = 'object'),
  uncertainty_summary         jsonb             CHECK (uncertainty_summary IS NULL OR jsonb_typeof(uncertainty_summary) = 'object'),
  units_contract_version      rss.version_label NOT NULL,
  inferential_method_id       rss.opaque_ref,
  inferential_method_version  rss.version_label,
  family_adjustment_ref       rss.opaque_ref,
  validity_status             text              NOT NULL CHECK (validity_status IN ('NOT_ASSESSED','DIAGNOSTIC_ONLY','ASSUMPTIONS_UNRESOLVED','ASSUMPTIONS_DECLARED')),
  assumptions                 jsonb             CHECK (assumptions IS NULL OR jsonb_typeof(assumptions) = 'object'),
  supersedes_outcome_id       uuid,
  created_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK ((inferential_method_id IS NULL) = (inferential_method_version IS NULL)),
  CHECK (supersedes_outcome_id IS DISTINCT FROM outcome_id),
  UNIQUE (outcome_id, spec_id),
  UNIQUE (supersedes_outcome_id),
  FOREIGN KEY (research_attempt_id, spec_id) REFERENCES rss.research_execution_attempt (research_attempt_id, spec_id),
  FOREIGN KEY (supersedes_outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id)
);
CREATE INDEX research_outcome_attempt_ix ON rss.research_outcome (research_attempt_id);

-- Evidence rows are written ONLY by record_outcome (§7.11 R6) in the outcome's own transaction.
CREATE TABLE rss.outcome_evidence (
  outcome_id              uuid             NOT NULL REFERENCES rss.research_outcome (outcome_id),
  evidence_ordinal        integer          NOT NULL CHECK (evidence_ordinal >= 1),
  evidence_role           rss.opaque_ref   NOT NULL,
  artifact_generation_id  uuid             NOT NULL,
  artifact_key            rss.digest_bytes NOT NULL,
  artifact_content_digest rss.digest_bytes NOT NULL,            -- immutable digest snapshot, verified by FK
  spec_binding            text             NOT NULL CHECK (spec_binding IN ('SPEC_BOUND','SPEC_NOT_APPLICABLE')),
  spec_id                 rss.digest_bytes,                     -- the outcome's SPEC when the evidence kind is SPEC-bound
  PRIMARY KEY (outcome_id, evidence_ordinal),
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),
  FOREIGN KEY (artifact_generation_id, artifact_key, artifact_content_digest)
    REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key, content_digest),
  FOREIGN KEY (outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id),      -- skipped when spec_id IS NULL
  FOREIGN KEY (artifact_key, spec_binding) REFERENCES rss.artifact_publication_slot (artifact_key, spec_binding),
  FOREIGN KEY (artifact_key, spec_id)      REFERENCES rss.artifact_publication_slot (artifact_key, spec_id)   -- skipped when spec_id IS NULL
);
CREATE INDEX outcome_evidence_generation_ix ON rss.outcome_evidence (artifact_generation_id);

CREATE TABLE rss.outcome_review (
  outcome_id    uuid           NOT NULL REFERENCES rss.research_outcome (outcome_id),
  review_seq    integer        NOT NULL CHECK (review_seq >= 1),
  review_state  text           NOT NULL CHECK (review_state IN ('ACCEPTED','REJECTED','CHANGES_REQUESTED')),
  reviewer_ref  rss.opaque_ref NOT NULL,
  reason_code   rss.reason_code,
  recorded_at   timestamptz    NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (outcome_id, review_seq)
);
```

What is enforced **declaratively** for evidence: the referenced generation exists and its `(artifact_key, content_digest)` equal the stored snapshot; a SPEC-bound evidence row's SPEC equals the outcome's SPEC **and** the slot's SPEC; the slot's SPEC-binding equals the evidence row's. What is **not** declarative and lives in `record_outcome` (CONTRACT ONLY, IB-07): the generation is currently FINALIZED, its slot is OPEN, the restore barrier is closed, the kind may be outcome evidence, and the stage is compatible. A later quarantine or invalidation of the evidence **does not mutate the outcome** (immutable); the view `outcome_evidence_current_standing` (§6.8) shows that the evidence is no longer eligible, so lineage and the historical fact are both preserved.

The vocabulary stays non-promotional: `outcome_status`, `validity_status` and `review_state` never mean validated, economically viable, deployable or production-approved; referencing a generation as evidence never promotes the generation, never changes its state and never makes it a recommendation. Scientific outcome, review acceptance, economic evaluation and production approval remain separate (project rule 4; Human Approval is the only production gate). Whether a SPEC-less discovery execution may create an outcome stays open (P-11); this draft keeps outcomes SPEC-bound.

## 6. DDL draft — artifact identity, publication, lineage, idempotency and restore audit

### 6.1 `artifact_publication_slot` and `artifact_slot_parent` (R37-R02, R37-R04)

The slot is the serialization point for fencing, one active attempt and `CONFLICT_HOLD`. Its identity columns are immutable; only `slot_state` and `current_fence` change, only inside controlled functions. The full canonical request is stored with its digest so identity comparison is by bytes, never by hash alone. The output `content_digest` is outside the key (R18 §13.1); parent keys and digests are inside it, so they are **identity-level** and live on the slot, not per generation.

```sql
CREATE TABLE rss.artifact_publication_slot (
  artifact_key                rss.digest_bytes  PRIMARY KEY,
  artifact_key_alg            rss.digest_alg_id NOT NULL,
  canonicalization_profile_id rss.opaque_ref    NOT NULL,
  identity_contract_version   rss.version_label NOT NULL,
  canonical_request           bytea             NOT NULL,
  artifact_kind_id            rss.opaque_ref    NOT NULL,
  kind_contract_version       rss.version_label NOT NULL,
  stage_bearing               boolean           NOT NULL,
  supports_incremental        boolean           NOT NULL,
  spec_binding                text              NOT NULL,
  inferential_stage           rss.opaque_ref,
  spec_id                     rss.digest_bytes  REFERENCES rss.research_spec (spec_id),
  parent_count                integer           NOT NULL CHECK (parent_count >= 0),
  slot_state                  text              NOT NULL DEFAULT 'OPEN' CHECK (slot_state IN ('OPEN','CONFLICT_HOLD')),
  current_fence               bigint            NOT NULL DEFAULT 0 CHECK (current_fence >= 0),
  created_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK (artifact_key = sha256(canonical_request)),                       -- alg is sha256-only (P-03)
  CHECK (stage_bearing = (inferential_stage IS NOT NULL)),
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),          -- SPEC-less only for kinds that declare it
  UNIQUE (artifact_key, spec_binding),
  UNIQUE (artifact_key, spec_id),
  FOREIGN KEY (artifact_kind_id, kind_contract_version, stage_bearing, supports_incremental, spec_binding)
    REFERENCES rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding)
);
CREATE INDEX artifact_slot_spec_ix ON rss.artifact_publication_slot (spec_id) WHERE spec_id IS NOT NULL;

CREATE TABLE rss.artifact_slot_parent (          -- immutable; written with the slot, in F1's transaction
  artifact_key          rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  parent_ordinal        integer          NOT NULL CHECK (parent_ordinal >= 1),
  parent_role           rss.opaque_ref   NOT NULL,
  parent_artifact_key   rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  parent_content_digest rss.digest_bytes NOT NULL,
  PRIMARY KEY (artifact_key, parent_ordinal),
  UNIQUE (artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest),
  UNIQUE (artifact_key, parent_role, parent_artifact_key, parent_content_digest),
  CHECK (parent_artifact_key <> artifact_key)
);
```

A deferred constraint trigger requires `count(artifact_slot_parent) = parent_count` for every slot at commit. Acyclicity follows from creation order: a parent slot must already exist (FK) and have a FINALIZED generation with the cited digest when the child slot is created (F1 check); rows are immutable.

**What the database does and does not enforce about the parent list (R37-R04):** it enforces (1) `artifact_key = sha256(canonical_request)`; (2) that the structured slot-parent rows exist, are ordered/role-labelled, reference real slots and have the declared count; (3) that every generation-level parent row equals a slot-parent row exactly (§6.5). It does **not** and cannot enforce that the structured slot-parent list equals the list encoded inside `canonical_request`, because the bytes are opaque. That equality is the **trusted-canonicalizer contract** (§7.12), a writer obligation, reported as such.

### 6.2 `artifact_production_attempt` and `artifact_attempt_transition` (R37-R02)

Own PK, own fence token, exactly one research-execution parent (DL-040). The SPEC carried here is a copy that must equal both the slot's SPEC and, for SPEC-bound kinds, the research parent's SPEC.

```sql
CREATE TABLE rss.artifact_production_attempt (
  artifact_attempt_id            uuid             PRIMARY KEY DEFAULT uuidv7(),
  artifact_key                   rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  research_attempt_id            uuid             NOT NULL REFERENCES rss.research_execution_attempt (research_attempt_id),
  spec_binding                   text             NOT NULL,
  spec_id                        rss.digest_bytes,
  fence_token                    bigint           NOT NULL CHECK (fence_token >= 1),
  is_current                     boolean          NOT NULL DEFAULT true,
  retry_of_artifact_attempt_id   uuid,
  -- Replacement intent (R38-R01/R38-R04). All four NULL for an ordinary attempt; all four non-NULL for an attempt
  -- created ONLY by F1R (§7.5R). Immutable. INITIAL PROFILE (DL-044): F1R is unavailable, so these four columns always stay NULL; retained as inert future-option DDL text (§1a). P-33 deferred.
  replacement_target_generation_id uuid,
  replacement_reason             rss.reason_code,
  replacement_authority_ref      rss.opaque_ref,
  replacement_actor_ref          rss.opaque_ref,
  created_at                     timestamptz      NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_attempt_id, artifact_key),
  UNIQUE (artifact_key, fence_token),
  UNIQUE (artifact_attempt_id, artifact_key, replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref),
                                                    -- R40: referenced by the idempotency FK that binds a replacement reservation row to the attempt's immutable intent (§6.7)
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),
  CHECK (num_nonnulls(replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref) IN (0, 4)),
  CHECK (retry_of_artifact_attempt_id IS DISTINCT FROM artifact_attempt_id),
  FOREIGN KEY (artifact_key, spec_binding) REFERENCES rss.artifact_publication_slot (artifact_key, spec_binding),   -- binding equals the slot's
  FOREIGN KEY (artifact_key, spec_id)      REFERENCES rss.artifact_publication_slot (artifact_key, spec_id),        -- skipped when NULL; equals the slot's SPEC
  FOREIGN KEY (research_attempt_id, spec_id) REFERENCES rss.research_execution_attempt (research_attempt_id, spec_id), -- skipped when NULL; execution has that SPEC
  FOREIGN KEY (retry_of_artifact_attempt_id, artifact_key)
    REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key)
);
-- added by ALTER after artifact_generation exists (the two tables reference each other; see §10):
--   ALTER TABLE rss.artifact_production_attempt ADD FOREIGN KEY (replacement_target_generation_id, artifact_key)
--     REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key);     -- target is in the same slot
CREATE UNIQUE INDEX artifact_attempt_one_current_ux ON rss.artifact_production_attempt (artifact_key) WHERE is_current;
CREATE INDEX artifact_attempt_research_ix ON rss.artifact_production_attempt (research_attempt_id);

CREATE TABLE rss.artifact_attempt_transition (
  artifact_attempt_id uuid        NOT NULL REFERENCES rss.artifact_production_attempt (artifact_attempt_id),
  transition_seq      integer     NOT NULL CHECK (transition_seq >= 1),
  from_state          text,
  to_state            text        NOT NULL CHECK (to_state IN ('CREATED','RUNNING','SUCCEEDED','FAILED','ABORTED')),
  reason_code         rss.reason_code,
  recorded_at         timestamptz NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (artifact_attempt_id, transition_seq),
  CHECK ((transition_seq = 1) = (from_state IS NULL)),
  CHECK (to_state NOT IN ('FAILED','ABORTED') OR reason_code IS NOT NULL)
);
```

**The matching rule (R37-R02), exactly:**

| Slot `spec_binding` | Attempt `spec_id` | What the declared keys force |
|---|---|---|
| `SPEC_BOUND` (slot has SPEC *S*) | must be non-NULL (FK to `(artifact_key, spec_binding)` forces `spec_binding = 'SPEC_BOUND'`, CHECK then forces `spec_id IS NOT NULL`) and equal *S* | the research-execution parent must have `spec_id = S`, so an execution for SPEC A cannot publish a slot bound to SPEC B; a pre-SPEC (NULL-SPEC) execution cannot publish a SPEC-bound slot |
| `SPEC_NOT_APPLICABLE` (slot has no SPEC) | NULL | only the existence of the research-execution parent is required; **no** SPEC equality is forced, because the kind says SPEC is not applicable |

The exact-one-parent rule (DL-040), the 0..N relation and the distinct primary identities are unchanged. Attaching a later requester (§7.5, §7.5R) never alters this row. A replacement attempt (non-NULL `replacement_*` columns) still has exactly one research-execution parent, taken from the requester that created it; later requesters that attach are recorded on idempotency rows only.

### 6.3 `artifact_generation` — immutable payload record with a guarded projection (R37-R05, R37-R08)

```sql
CREATE TABLE rss.artifact_generation (
  artifact_generation_id             uuid              PRIMARY KEY DEFAULT uuidv7(),
  artifact_key                       rss.digest_bytes  NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  artifact_attempt_id                uuid              NOT NULL,
  content_digest                     rss.digest_bytes  NOT NULL,
  content_digest_alg                 rss.digest_alg_id NOT NULL,
  byte_length                        bigint            NOT NULL CHECK (byte_length >= 0),
  format_contract_id                 rss.opaque_ref    NOT NULL,
  format_contract_version            rss.version_label NOT NULL,
  payload_locator_ref                rss.opaque_ref    NOT NULL,
  payload_storage_generation         rss.opaque_ref    NOT NULL,
  completeness_class                 text              NOT NULL CHECK (completeness_class IN ('FULL','INCREMENTAL_SEGMENT','COMPOSED','PARTIAL')),
  scope_interval                     tstzrange,
  declared_parent_count              integer           NOT NULL CHECK (declared_parent_count >= 0),
  seam_policy_version                rss.version_label,
  seam_reconciliation_result         text              CHECK (seam_reconciliation_result IN ('RECONCILED','MISMATCH','UNRESOLVED')),
  adopted_payload_from_generation_id uuid,
  recovers_generation_id             uuid,                              -- recovery predecessor; shape provisional (P-17)
  verified_at                        timestamptz       NOT NULL,
  generation_state                   text              NOT NULL DEFAULT 'DRAFT'
                                       CHECK (generation_state IN ('DRAFT','FINALIZED','SUPERSEDED','INVALIDATED','QUARANTINED')),
  created_at                         timestamptz       NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_attempt_id),
  UNIQUE (artifact_generation_id, artifact_key),
  UNIQUE (artifact_generation_id, content_digest),
  UNIQUE (artifact_generation_id, artifact_key, content_digest),
  FOREIGN KEY (artifact_attempt_id, artifact_key) REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key),
  FOREIGN KEY (adopted_payload_from_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),   -- same slot
  FOREIGN KEY (recovers_generation_id, artifact_key)             REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),   -- same slot
  CHECK (adopted_payload_from_generation_id IS DISTINCT FROM artifact_generation_id),
  CHECK (recovers_generation_id             IS DISTINCT FROM artifact_generation_id),
  CHECK ((completeness_class = 'COMPOSED') = (seam_policy_version IS NOT NULL AND seam_reconciliation_result IS NOT NULL)),
  CHECK (completeness_class = 'COMPOSED' OR (seam_policy_version IS NULL AND seam_reconciliation_result IS NULL)),
  CHECK (generation_state <> 'FINALIZED'
         OR (completeness_class <> 'PARTIAL' AND (completeness_class <> 'COMPOSED' OR seam_reconciliation_result IS NOT DISTINCT FROM 'RECONCILED')))   -- R40-N01: NULL-safe; a NULL result is FALSE here, not NULL
);
CREATE UNIQUE INDEX artifact_generation_one_finalized_ux ON rss.artifact_generation (artifact_key) WHERE generation_state = 'FINALIZED';
CREATE UNIQUE INDEX artifact_generation_payload_owner_ux
  ON rss.artifact_generation (payload_locator_ref, payload_storage_generation) WHERE adopted_payload_from_generation_id IS NULL;
CREATE INDEX artifact_generation_key_state_ix ON rss.artifact_generation (artifact_key, generation_state);
CREATE INDEX artifact_generation_adopted_ix   ON rss.artifact_generation (adopted_payload_from_generation_id) WHERE adopted_payload_from_generation_id IS NOT NULL;
CREATE INDEX artifact_generation_recovers_ix  ON rss.artifact_generation (recovers_generation_id)            WHERE recovers_generation_id IS NOT NULL;
```

**P-20 is withdrawn.** There is **no** unique index on `adopted_payload_from_generation_id`. R20 imposes no permanent one-adopter rule, and such a rule would block a later current-fence retry after an earlier adopter failed before finalization. The only adoption-related uniqueness kept is the payload-owner index (one *non-adopting* generation per immutable payload object), which does not restrict how many later generations may reference an eligible DRAFT source. Simultaneous adoption is prevented by the slot lock, the fence and the source-row lock (§7.10), and at most one generation per key can ever be FINALIZED.

**Recovery link (R37-R08).** R20 §6.2 requires a new generation that replaces a restore-QUARANTINED generation to carry an explicit recovery/supersession link; that requirement is source-backed. `recovers_generation_id` is one candidate shape for it (P-17). It is **mandatory** exactly when, after the restore barrier closed, the slot holds a generation whose latest transition is `QUARANTINED` with a non-NULL `restore_operation_id` and that no later generation already recovers; it must then point to that generation (F2 check, §7.6). It is **forbidden** (NULL) otherwise. It differs from (a) ordinary lineage — `artifact_parent` never says "this replaces that" and has different keys — and (b) ordinary supersession — which moves a FINALIZED generation to SUPERSEDED with a successor named on the **old** row's transition, whereas recovery names the old (quarantined) row on the **new** row and the old row stays QUARANTINED forever.

### 6.4 Conflict incident and append-only slot history (R37-R09)

`slot_state` is a projection of `artifact_slot_event`. The public incident reference is **generated by the database** (`DEFAULT rss.new_public_incident_ref()`); no writer function accepts a caller-supplied public reference.

```sql
CREATE TABLE rss.artifact_conflict_incident (
  incident_id               uuid             PRIMARY KEY DEFAULT uuidv7(),
  public_incident_ref       rss.public_ref   NOT NULL UNIQUE DEFAULT rss.new_public_incident_ref(),
  artifact_key              rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  reason_code               rss.reason_code  NOT NULL CHECK (reason_code IN ('IDENTITY_CONFLICT','CONTENT_DIGEST_MISMATCH')),   -- P-12
  observed_generation_id    uuid,
  reference_generation_id   uuid,
  private_evidence_ref      rss.opaque_ref,                           -- PRIVATE; never exposed by any public view
  opened_at                 timestamptz      NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (incident_id, artifact_key),
  CHECK (reason_code <> 'CONTENT_DIGEST_MISMATCH' OR (observed_generation_id IS NOT NULL AND reference_generation_id IS NOT NULL)),
  FOREIGN KEY (observed_generation_id,  artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (reference_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key)
);

CREATE TABLE rss.artifact_slot_event (
  slot_event_id            uuid             PRIMARY KEY DEFAULT uuidv7(),
  artifact_key             rss.digest_bytes NOT NULL,
  event_seq                integer          NOT NULL CHECK (event_seq >= 1),
  event_kind               text             NOT NULL CHECK (event_kind IN ('CONFLICT_HOLD_ENTERED','CONFLICT_HOLD_RELEASED')),
  incident_id              uuid             NOT NULL,
  resolution_reason_code   rss.reason_code,
  resolution_disposition   text             CHECK (resolution_disposition IN ('IDENTITY_DEFECT_CORRECTED_NEW_KEY','NONDETERMINISM_RESOLVED','DOCUMENTED_EXCEPTION')),   -- P-12
  authority_ref            rss.opaque_ref,
  actor_ref                rss.opaque_ref,
  recorded_at              timestamptz      NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_key, event_seq),
  UNIQUE (incident_id, event_kind),
  FOREIGN KEY (incident_id, artifact_key) REFERENCES rss.artifact_conflict_incident (incident_id, artifact_key),
  CHECK ((event_kind = 'CONFLICT_HOLD_RELEASED') =
         (resolution_reason_code IS NOT NULL AND resolution_disposition IS NOT NULL AND authority_ref IS NOT NULL AND actor_ref IS NOT NULL)),
  CHECK (event_kind = 'CONFLICT_HOLD_RELEASED'
         OR (resolution_reason_code IS NULL AND resolution_disposition IS NULL AND authority_ref IS NULL AND actor_ref IS NULL))
);
```

**Incident/FK ordering rule (R38-R02).** An incident with `reason_code = 'CONTENT_DIGEST_MISMATCH'` requires two **existing** generation rows (both FKs are immediate). Therefore every writer that opens such an incident must have **inserted the candidate DRAFT generation earlier in the same transaction** ("register-then-hold", §7.6 step 8, §7.9 F5). No schema change is needed; `IDENTITY_CONFLICT` incidents (no generation yet) leave both columns NULL.

### 6.5 `artifact_generation_transition` and `artifact_parent` (R37-R01, R37-R04)

The transition table is the historical authority for the R18 generation state machine and for the R20 "never FINALIZED" test. It now carries `artifact_key`, so that a supersession successor is **declaratively** in the same slot.

```sql
CREATE TABLE rss.artifact_generation_transition (
  artifact_generation_id  uuid             NOT NULL,
  artifact_key            rss.digest_bytes NOT NULL,
  transition_seq          integer          NOT NULL CHECK (transition_seq >= 1),
  from_state              text,
  to_state                text             NOT NULL CHECK (to_state IN ('DRAFT','FINALIZED','SUPERSEDED','INVALIDATED','QUARANTINED')),
  reason_code             rss.reason_code,
  evidence_ref            rss.opaque_ref,
  successor_generation_id uuid,
  incident_id             uuid,
  restore_operation_id    uuid,
  recorded_at             timestamptz      NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (artifact_generation_id, transition_seq),
  FOREIGN KEY (artifact_generation_id, artifact_key)  REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (successor_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (incident_id, artifact_key) REFERENCES rss.artifact_conflict_incident (incident_id, artifact_key),
  CHECK ((transition_seq = 1) = (from_state IS NULL)),
  CHECK ((to_state = 'SUPERSEDED') = (successor_generation_id IS NOT NULL)),
  CHECK (successor_generation_id IS DISTINCT FROM artifact_generation_id),
  CHECK (to_state NOT IN ('INVALIDATED','QUARANTINED','SUPERSEDED') OR reason_code IS NOT NULL)
);
CREATE INDEX artifact_generation_transition_hist_ix
  ON rss.artifact_generation_transition (artifact_generation_id, to_state) WHERE to_state IN ('FINALIZED','QUARANTINED');
CREATE INDEX artifact_generation_transition_succ_ix
  ON rss.artifact_generation_transition (successor_generation_id) WHERE successor_generation_id IS NOT NULL;

CREATE TABLE rss.artifact_parent (               -- resolved concrete parents of one generation
  child_generation_id    uuid             NOT NULL,
  artifact_key           rss.digest_bytes NOT NULL,
  parent_ordinal         integer          NOT NULL CHECK (parent_ordinal >= 1),
  parent_role            rss.opaque_ref   NOT NULL,
  parent_generation_id   uuid             NOT NULL,
  parent_artifact_key    rss.digest_bytes NOT NULL,
  parent_content_digest  rss.digest_bytes NOT NULL,
  PRIMARY KEY (child_generation_id, parent_ordinal),
  CHECK (parent_generation_id <> child_generation_id),
  FOREIGN KEY (child_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest)
    REFERENCES rss.artifact_slot_parent (artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest),
  FOREIGN KEY (parent_generation_id, parent_artifact_key, parent_content_digest)
    REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key, content_digest)
);
CREATE INDEX artifact_parent_parent_ix ON rss.artifact_parent (parent_generation_id);
```

Generation-level parents therefore cannot differ from the slot's parents in ordinal, role, key or digest (declarative). A deferred trigger requires that, at commit, every generation has exactly `parent_count` rows (one per slot parent) and that each resolved parent generation was FINALIZED when F2 ran. Rows are immutable and written only by F2/F7 in the child's creating transaction.

### 6.6 Restore audit (R20 §6, §15) — local, non-authoritative

```sql
CREATE TABLE rss.restore_barrier (
  restore_operation_id     uuid           PRIMARY KEY DEFAULT uuidv7(),
  external_checkpoint_ref  rss.opaque_ref NOT NULL,       -- opaque audit reference handed in by the external selector
  external_selection_ref   rss.opaque_ref NOT NULL,       -- opaque audit reference; neither is ever read to choose a checkpoint
  opened_at                timestamptz    NOT NULL DEFAULT clock_timestamp()
);

CREATE TABLE rss.restore_barrier_event (
  restore_operation_id uuid           NOT NULL REFERENCES rss.restore_barrier (restore_operation_id),
  event_seq            integer        NOT NULL CHECK (event_seq >= 1),
  event_kind           text           NOT NULL CHECK (event_kind IN ('DATABASE_RESTORE_COMPLETE','ARTIFACT_RESTORE_COMPLETE','RECONCILIATION_CLOSED')),
  evidence_ref         rss.opaque_ref,
  recorded_at          timestamptz    NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (restore_operation_id, event_seq),
  UNIQUE (restore_operation_id, event_kind)
);

CREATE TABLE rss.restore_reconciliation_item (
  item_id                 uuid           PRIMARY KEY DEFAULT uuidv7(),
  restore_operation_id    uuid           NOT NULL REFERENCES rss.restore_barrier (restore_operation_id),
  artifact_generation_id  uuid           REFERENCES rss.artifact_generation (artifact_generation_id),
  orphan_object_ref       rss.opaque_ref,
  outcome                 text           NOT NULL CHECK (outcome IN ('MATCH','MISSING','LENGTH_MISMATCH','DIGEST_MISMATCH','ORPHAN_OBJECT')),
  recorded_at             timestamptz    NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (restore_operation_id, artifact_generation_id),
  UNIQUE (restore_operation_id, orphan_object_ref),
  CHECK ((artifact_generation_id IS NULL) = (orphan_object_ref IS NOT NULL)),
  CHECK ((outcome = 'ORPHAN_OBJECT') = (orphan_object_ref IS NOT NULL))
);

ALTER TABLE rss.artifact_generation_transition
  ADD FOREIGN KEY (restore_operation_id) REFERENCES rss.restore_barrier (restore_operation_id);
```

**What these relations are and are not (R38 §K, R37 review §5).** They record only the *local* restore operation and its reconciliation work, and they gate local writers and reuse until reconciliation is closed. They do **not** mirror journal status, do **not** copy any journal payload, do **not** select a checkpoint, do **not** establish recoverability, do **not** advance or verify the external journal head, and do **not** replace DL-035 or DL-042. No view or function reads them to decide recoverability. The external references are opaque audit strings.

**Limits of database enforcement.** The barrier blocks writers only because every writer function checks `barrier_open()` under the slot lock. That cannot stop a writer already in flight, nor application code that bypasses the functions with a privileged role. The control design must therefore require, as an explicit **procedural** step, that all application writers are stopped before the barrier is opened and are re-enabled only after `RECONCILIATION_CLOSED`. This procedure is an operational control outside the schema and is NOT VERIFIED here.

### 6.7 `idempotency_record` (R18 §8, R20 §4; R37-R10, R37-R11)

One relation serves research creates and artifact reservations. It stores the full canonical request with its digest, so same-key/different-payload is a byte comparison. For artifact reservations `requesting_research_attempt_id` records **who asked** and **never changes computation provenance**: the artifact attempt keeps its single original research-execution parent (P-13, DL-040).

```sql
CREATE TABLE rss.idempotency_record (
  idempotency_scope              text             NOT NULL CHECK (idempotency_scope IN
      ('CYCLE_CREATE','CELL_CREATE','SPEC_CREATE','RESEARCH_ATTEMPT_CREATE','OUTCOME_CREATE',
       'ARTIFACT_RESERVE','ARTIFACT_REPLACE_RESERVE')),   -- P-13; ARTIFACT_REPLACE_RESERVE is P-33 (distinct scope: a replacement key can never alias an ordinary key)
  idempotency_key                rss.opaque_ref   NOT NULL,
  request_alg                    rss.digest_alg_id NOT NULL,
  request_digest                 rss.digest_bytes NOT NULL,
  canonical_request              bytea            NOT NULL,   -- scope-defined: the artifact request for ARTIFACT_RESERVE; the replacement-operation request (ROR, replace-op-v1, §7.5R) for ARTIFACT_REPLACE_RESERVE
  -- result references (exactly the columns of the scope are non-NULL; see CHECK):
  cycle_id                       uuid             REFERENCES rss.research_cycle (cycle_id),
  cell_id                        uuid             REFERENCES rss.candidate_cell (cell_id),
  spec_id                        rss.digest_bytes REFERENCES rss.research_spec (spec_id),
  research_attempt_id            uuid             REFERENCES rss.research_execution_attempt (research_attempt_id),
  outcome_id                     uuid             REFERENCES rss.research_outcome (outcome_id),
  artifact_key                   rss.digest_bytes REFERENCES rss.artifact_publication_slot (artifact_key),
  requesting_research_attempt_id uuid             REFERENCES rss.research_execution_attempt (research_attempt_id),
  artifact_result_kind           text             CHECK (artifact_result_kind IN ('NEW_ATTEMPT','ATTACHED_ACTIVE_ATTEMPT','REUSED_FINALIZED_GENERATION',
                                  'NEW_REPLACEMENT_ATTEMPT','ATTACHED_REPLACEMENT_ATTEMPT')),
  artifact_attempt_id            uuid,
  artifact_generation_id         uuid,
  -- Replacement-operation intent (R40, R39-R01). Non-NULL (all four) only in scope ARTIFACT_REPLACE_RESERVE, otherwise all four NULL.
  -- The slot's own canonical request is NOT copied into this row (the slot holds it; artifact_key references the slot).
  replacement_target_generation_id uuid,
  replacement_reason             rss.reason_code,
  replacement_authority_ref      rss.opaque_ref,   -- opaque audit reference; not proof of authorization
  replacement_actor_ref          rss.opaque_ref,
  recorded_at                    timestamptz      NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (idempotency_scope, idempotency_key),
  CHECK (request_digest = sha256(canonical_request)),
  CHECK (idempotency_scope <> 'CYCLE_CREATE' OR
         (cycle_id IS NOT NULL AND num_nonnulls(cell_id, spec_id, research_attempt_id, outcome_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'CELL_CREATE' OR
         (cell_id IS NOT NULL AND num_nonnulls(cycle_id, spec_id, research_attempt_id, outcome_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'SPEC_CREATE' OR
         (spec_id IS NOT NULL AND num_nonnulls(cycle_id, cell_id, research_attempt_id, outcome_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'RESEARCH_ATTEMPT_CREATE' OR
         (research_attempt_id IS NOT NULL AND num_nonnulls(cycle_id, cell_id, spec_id, outcome_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'OUTCOME_CREATE' OR
         (outcome_id IS NOT NULL AND num_nonnulls(cycle_id, cell_id, spec_id, research_attempt_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'ARTIFACT_RESERVE' OR
         (artifact_key IS NOT NULL AND requesting_research_attempt_id IS NOT NULL AND artifact_result_kind IS NOT NULL
          AND num_nonnulls(cycle_id, cell_id, spec_id, research_attempt_id, outcome_id) = 0
          AND ((artifact_result_kind IN ('NEW_ATTEMPT','ATTACHED_ACTIVE_ATTEMPT')
                 AND artifact_attempt_id IS NOT NULL AND artifact_generation_id IS NULL)
            OR (artifact_result_kind = 'REUSED_FINALIZED_GENERATION'
                 AND artifact_generation_id IS NOT NULL AND artifact_attempt_id IS NULL)))),
  CHECK (idempotency_scope <> 'ARTIFACT_REPLACE_RESERVE' OR       -- exact shape of the replacement scope; three-valued logic made explicit (R39-R02)
         (artifact_key IS NOT NULL AND requesting_research_attempt_id IS NOT NULL
          AND artifact_result_kind IS NOT NULL                     -- a NULL kind must evaluate FALSE: a CHECK that evaluates NULL PASSES
          AND COALESCE(artifact_result_kind IN ('NEW_REPLACEMENT_ATTEMPT','ATTACHED_REPLACEMENT_ATTEMPT'), false)
          AND artifact_attempt_id IS NOT NULL AND artifact_generation_id IS NULL
          AND num_nonnulls(cycle_id, cell_id, spec_id, research_attempt_id, outcome_id) = 0
          AND num_nonnulls(replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref) = 4)),
  CHECK (idempotency_scope = 'ARTIFACT_REPLACE_RESERVE' OR        -- no other scope may carry replacement intent
         num_nonnulls(replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref) = 0),
  CHECK (idempotency_scope = 'ARTIFACT_REPLACE_RESERVE' OR artifact_result_kind IS NULL
         OR COALESCE(artifact_result_kind IN ('NEW_ATTEMPT','ATTACHED_ACTIVE_ATTEMPT','REUSED_FINALIZED_GENERATION'), false)),
  FOREIGN KEY (artifact_attempt_id,    artifact_key) REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key),
  -- R40 (R39-R01): a replacement row can exist ONLY if the attempt it names carries exactly the same four immutable intent values.
  -- MATCH SIMPLE: skipped whenever any referencing column is NULL, i.e. for every non-replacement scope; the CHECK above forces all four NOT NULL
  -- in the replacement scope, so the FK is always enforced there.
  FOREIGN KEY (artifact_attempt_id, artifact_key, replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref)
    REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key, replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref),
  FOREIGN KEY (artifact_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key)
);
CREATE INDEX idempotency_artifact_ix ON rss.idempotency_record (artifact_key) WHERE artifact_key IS NOT NULL;
```

The row is immutable. An ordinary reservation row points to **either** an active (or newly created) attempt **or** a finalized generation, never both; a replacement reservation row (scope `ARTIFACT_REPLACE_RESERVE`) always points to a replacement attempt and never to a generation. On replay of the same key after the attempt has finalized, F1 returns the recorded attempt and resolves the generation through the one-generation-per-attempt `UNIQUE (artifact_attempt_id)`; the row is not rewritten. Different keys with the same canonical request converge on the same slot and therefore on the same attempt or finalized generation, each with its own record.

**Replacement scope (R40) — inert in the initial profile (R43, DL-044; §1a).** In scope `ARTIFACT_REPLACE_RESERVE`, `canonical_request` holds the replacement-operation request (ROR, `replace-op-v1`, §7.5R) and `request_digest` its SHA-256 (the existing CHECK `request_digest = sha256(canonical_request)` applies); the artifact slot's own canonical request is **not** copied and is never conflated with it. The four typed `replacement_*` columns repeat the intent fields in queryable form; the composite FK guarantees they equal the attempt's immutable intent, and F1R guarantees (writer-enforced, IB-17) that they equal the fields encoded in the ROR bytes. A CHECK that recomputes the ROR from the typed columns would be a possible later hardening; it needs the IB-17 builder and is not specified here. The row is immutable (§7.3 list).

### 6.8 Views (read surfaces)

```sql
CREATE VIEW rss.reusable_generation WITH (security_barrier = true) AS
SELECT g.*
FROM rss.artifact_generation g JOIN rss.artifact_publication_slot s ON s.artifact_key = g.artifact_key
WHERE g.generation_state = 'FINALIZED' AND s.slot_state = 'OPEN' AND NOT rss.barrier_open();
-- Does NOT perform R18 §5 steps 7–9 (byte verification, reader contract, independent authorization); those stay outside.

CREATE VIEW rss.orphan_draft_generation AS
SELECT g.artifact_generation_id, g.artifact_key, g.artifact_attempt_id, g.created_at
FROM rss.artifact_generation g JOIN rss.artifact_production_attempt a ON a.artifact_attempt_id = g.artifact_attempt_id
WHERE g.generation_state = 'DRAFT' AND NOT a.is_current;

CREATE VIEW rss.artifact_generation_provenance AS
SELECT g.artifact_generation_id,
       a.research_attempt_id                AS publication_research_attempt_id,
       g.artifact_attempt_id                AS publication_attempt_id,
       g.adopted_payload_from_generation_id AS adoption_source_generation_id,
       src_a.research_attempt_id            AS adoption_source_research_attempt_id,
       (SELECT count(*) FROM rss.artifact_parent p WHERE p.child_generation_id = g.artifact_generation_id) AS parent_count,
       g.recovers_generation_id             AS recovery_predecessor_generation_id,
       (SELECT t.successor_generation_id FROM rss.artifact_generation_transition t
         WHERE t.artifact_generation_id = g.artifact_generation_id AND t.to_state = 'SUPERSEDED') AS supersession_successor_generation_id
FROM rss.artifact_generation g
JOIN rss.artifact_production_attempt a ON a.artifact_attempt_id = g.artifact_attempt_id
LEFT JOIN rss.artifact_generation src ON src.artifact_generation_id = g.adopted_payload_from_generation_id
LEFT JOIN rss.artifact_production_attempt src_a ON src_a.artifact_attempt_id = src.artifact_attempt_id;

-- PUBLIC view: only the database-generated reference and allow-listed coarse fields. No keys, digests, values, locators, evidence refs.
CREATE VIEW rss.artifact_conflict_public_summary AS
SELECT i.public_incident_ref, i.reason_code, i.opened_at,
       CASE WHEN EXISTS (SELECT 1 FROM rss.artifact_slot_event e
                         WHERE e.incident_id = i.incident_id AND e.event_kind = 'CONFLICT_HOLD_RELEASED')
            THEN 'RELEASED' ELSE 'HOLD' END AS coarse_status
FROM rss.artifact_conflict_incident i;

CREATE VIEW rss.cell_current_status AS
SELECT c.cell_id, c.cycle_id, COALESCE(d.disposition, 'UNDISPOSITIONED') AS disposition
FROM rss.candidate_cell c LEFT JOIN rss.cell_disposition d ON d.cell_id = c.cell_id;

-- Historical evidence stays; its CURRENT standing is shown separately (never mutates the outcome).
CREATE VIEW rss.outcome_evidence_current_standing AS
SELECT e.outcome_id, e.evidence_ordinal, g.generation_state, s.slot_state,
       (g.generation_state = 'FINALIZED' AND s.slot_state = 'OPEN') AS evidence_currently_eligible
FROM rss.outcome_evidence e
JOIN rss.artifact_generation g ON g.artifact_generation_id = e.artifact_generation_id
JOIN rss.artifact_publication_slot s ON s.artifact_key = g.artifact_key;
```

**Public-safety claim, exactly:** public views expose only the generated `public_incident_ref`, allow-listed reason codes, a coarse status and timestamps. Private references (`private_evidence_ref`, `payload_locator_ref`, `evidence_ref`, `authority_ref`, `actor_ref`, external restore references) are never selected by a public view. The DDL does **not** guarantee that the *contents* of a private reference are free of private identifiers; that remains a writer obligation (§2).

## 7. Triggers and controlled writer functions

### 7.0 Level of detail — which enforcement path is specified how (R37-R06)

Three levels, used literally in the rest of this section and in the report:

- **DECLARATIVE** — a PRIMARY KEY, UNIQUE, FK, CHECK or index in §§4–6.
- **CANDIDATE PL/pgSQL (NOT PARSED)** — a function body is written out in full in §7.1, but has never been parsed or run; it is a candidate, not a tested mechanism.
- **CONTRACT ONLY — NOT IMPLEMENTED** — the signature, locks, predicates, mutations and result behavior are specified as an algorithm, but **no function body is supplied**. Each such path is an **implementation blocker** (IB-nn, §12.A). The algorithm text in this state is pseudocode, **not** executable DDL, and no database-enforcement claim is made for it until a later, separately authorized task implements and tests it.

| Enforcement point | Level | Blocker |
|---|---|---|
| Immutable / append-only guard (`deny_mutation`) and its attachment | CANDIDATE PL/pgSQL (NOT PARSED) | IB-15 |
| State-edge table (`edge_allowed`), transition-chain guard | CANDIDATE PL/pgSQL (NOT PARSED) | IB-15 |
| Projection guard, projection-equals-history checks, cycle header guard, first-disposition freeze, `barrier_open` | CANDIDATE PL/pgSQL (NOT PARSED) | IB-15 |
| Deferred completeness checks (slot parent count, generation parent completeness, supersession successor FINALIZED at commit, disposition ⇒ frozen header) | CONTRACT ONLY — NOT IMPLEMENTED | IB-12 |
| F1 `reserve_artifact_attempt`, F2 `register_generation`, F3 `finalize_generation`, F4 `transition_artifact_attempt`, F5 `open_conflict`, F6 `release_conflict_hold`, F7 `adopt_orphan_payload`, F8 `transition_generation`, F9 restore functions (initial-profile writers only; F1R and F3R are **not** in this row, see the two dedicated rows below) | CONTRACT ONLY — NOT IMPLEMENTED | IB-01 to IB-10 |
| F1R `reserve_replacement_attempt` | CONTRACT ONLY — NOT IMPLEMENTED; **EXCLUDED from the initial profile (DL-044); unavailable, no grant; historical / future-option text** | IB-16, IB-17 (not part of the initial profile) |
| F3R `replace_finalized_generation` | CONTRACT ONLY — NOT IMPLEMENTED; **EXCLUDED from the initial profile (DL-044); unavailable, no grant; historical / future-option text** | IB-04, IB-16 (not part of the initial profile) |
| Research-lifecycle writers R1–R9 including `record_outcome` | CONTRACT ONLY — NOT IMPLEMENTED | IB-11 |
| Trusted canonicalizer (external component) | CONTRACT ONLY — outside the database | IB-13 |
| Privilege grants | DECLARATIVE text, untested | IB-14 |

### 7.1 Candidate guard functions (CANDIDATE PL/pgSQL — NOT PARSED, NOT EXECUTED)

```sql
-- (a) Append-only / immutable.
CREATE FUNCTION rss.deny_mutation() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'rss: % on %.% is not permitted (append-only)', TG_OP, TG_TABLE_SCHEMA, TG_TABLE_NAME
    USING ERRCODE = 'integrity_constraint_violation';
END $$;

-- (b) Allowed state edges: the ONLY place edges are written down (R18 §13.2 preserved; no edge added or removed).
CREATE FUNCTION rss.edge_allowed(p_family text, p_from text, p_to text) RETURNS boolean
LANGUAGE sql IMMUTABLE AS $$
  SELECT EXISTS (
    SELECT 1 FROM (VALUES
      ('cycle',    NULL,'OPEN'), ('cycle','OPEN','CONFIRMATORY'), ('cycle','OPEN','CLOSED'),
      ('cycle','CONFIRMATORY','CLOSED'), ('cycle','OPEN','ABORTED'), ('cycle','CONFIRMATORY','ABORTED'),
      ('attempt',  NULL,'CREATED'), ('attempt','CREATED','RUNNING'), ('attempt','RUNNING','SUCCEEDED'),
      ('attempt','CREATED','FAILED'), ('attempt','CREATED','ABORTED'),
      ('attempt','RUNNING','FAILED'), ('attempt','RUNNING','ABORTED'),
      ('generation',NULL,'DRAFT'), ('generation','DRAFT','FINALIZED'), ('generation','DRAFT','QUARANTINED'),
      ('generation','DRAFT','INVALIDATED'), ('generation','FINALIZED','SUPERSEDED'),
      ('generation','FINALIZED','INVALIDATED'), ('generation','FINALIZED','QUARANTINED')
    ) AS e(fam, f, t)
    WHERE e.fam = p_family AND e.f IS NOT DISTINCT FROM p_from AND e.t = p_to)
$$;

-- (c) Transition-chain guard. BEFORE INSERT, row level, on each history table.
--     TG_ARGV[0] = family ('cycle'|'attempt'|'generation'); TG_ARGV[1] = parent-id column name.
--     Concurrent inserts for one parent are serialized by the (parent, transition_seq) primary key (the loser
--     gets unique_violation, which is retryable); no advisory lock is used.
CREATE FUNCTION rss.guard_transition_chain() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE
  v_family text := TG_ARGV[0];
  v_idcol  text := TG_ARGV[1];
  v_parent uuid := (to_jsonb(NEW) ->> TG_ARGV[1])::uuid;
  v_seq    int;
  v_state  text;
BEGIN
  EXECUTE format('SELECT transition_seq, to_state FROM %s WHERE %I = $1 ORDER BY transition_seq DESC LIMIT 1',
                 TG_RELID::regclass, v_idcol) INTO v_seq, v_state USING v_parent;
  IF NEW.transition_seq IS DISTINCT FROM COALESCE(v_seq, 0) + 1
     OR NEW.from_state  IS DISTINCT FROM v_state
     OR NOT rss.edge_allowed(v_family, v_state, NEW.to_state) THEN
    RAISE EXCEPTION 'rss: illegal % transition % -> % (seq %)', v_family, v_state, NEW.to_state, NEW.transition_seq
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NEW;
END $$;

-- (d) Projection guard. BEFORE UPDATE on the three guarded-projection tables.
--     Only the controlled functions (which carry SET rss.writer_ctx = 'controlled') may update; no role has table DML.
CREATE FUNCTION rss.guard_projection() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF current_setting('rss.writer_ctx', true) IS DISTINCT FROM 'controlled' THEN
    RAISE EXCEPTION 'rss: direct update of % is not permitted', TG_TABLE_NAME USING ERRCODE = 'insufficient_privilege';
  END IF;
  IF TG_TABLE_NAME = 'artifact_publication_slot' THEN
    IF (to_jsonb(NEW) - 'slot_state' - 'current_fence') <> (to_jsonb(OLD) - 'slot_state' - 'current_fence')
       OR NEW.current_fence < OLD.current_fence THEN
      RAISE EXCEPTION 'rss: slot identity is immutable' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  ELSIF TG_TABLE_NAME = 'artifact_production_attempt' THEN
    IF (to_jsonb(NEW) - 'is_current') <> (to_jsonb(OLD) - 'is_current') OR (NEW.is_current AND NOT OLD.is_current) THEN
      RAISE EXCEPTION 'rss: attempt row is immutable except is_current true->false' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  ELSIF TG_TABLE_NAME = 'artifact_generation' THEN
    IF (to_jsonb(NEW) - 'generation_state') <> (to_jsonb(OLD) - 'generation_state') THEN
      RAISE EXCEPTION 'rss: generation row is immutable except generation_state' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  END IF;
  RETURN NEW;
END $$;

-- (e) Deferred projection == history. Attached as DEFERRABLE INITIALLY DEFERRED constraint triggers (7.3).
--     TG_ARGV: [0]=history table, [1]=parent table, [2]=id column, [3]=projection column (NULL for is_current rule).
CREATE FUNCTION rss.check_generation_projection() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE v_hist text; v_proj text;
BEGIN
  -- Both attachment tables (artifact_generation, artifact_generation_transition) have a typed column
  -- artifact_generation_id, so the typed NEW field is used directly (no jsonb round trip).
  SELECT to_state INTO v_hist FROM rss.artifact_generation_transition
   WHERE artifact_generation_id = NEW.artifact_generation_id ORDER BY transition_seq DESC LIMIT 1;
  SELECT generation_state INTO v_proj FROM rss.artifact_generation WHERE artifact_generation_id = NEW.artifact_generation_id;
  IF v_hist IS DISTINCT FROM v_proj THEN
    RAISE EXCEPTION 'rss: generation projection % differs from history %', v_proj, v_hist USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NULL;
END $$;

CREATE FUNCTION rss.check_attempt_current_flag() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE v_hist text; v_cur boolean;
BEGIN
  -- artifact_production_attempt and artifact_attempt_transition both have a typed artifact_attempt_id.
  SELECT to_state INTO v_hist FROM rss.artifact_attempt_transition WHERE artifact_attempt_id = NEW.artifact_attempt_id ORDER BY transition_seq DESC LIMIT 1;
  SELECT is_current INTO v_cur FROM rss.artifact_production_attempt WHERE artifact_attempt_id = NEW.artifact_attempt_id;
  IF v_cur IS DISTINCT FROM (v_hist IN ('CREATED','RUNNING')) THEN       -- is_current <=> latest state in {CREATED, RUNNING}
    RAISE EXCEPTION 'rss: is_current disagrees with attempt history' USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NULL;
END $$;

-- R38-R03: the R38 initializer decode(to_jsonb(NEW)->>'artifact_key','hex') is REMOVED. The typed NEW.artifact_key is used
-- directly. Both attachment tables (artifact_slot_event, artifact_publication_slot) carry a typed column artifact_key,
-- so one function serves both triggers and no per-table argument contract is needed.
CREATE FUNCTION rss.check_slot_state() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE v_kind text; v_proj text;
BEGIN
  SELECT event_kind INTO v_kind FROM rss.artifact_slot_event WHERE artifact_key = NEW.artifact_key ORDER BY event_seq DESC LIMIT 1;
  SELECT slot_state INTO v_proj FROM rss.artifact_publication_slot WHERE artifact_key = NEW.artifact_key;
  IF v_proj IS DISTINCT FROM CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END THEN
    RAISE EXCEPTION 'rss: slot_state disagrees with slot event history' USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NULL;
END $$;

-- (f) Cycle header guard (R37-R07). BEFORE UPDATE on research_cycle.
CREATE FUNCTION rss.guard_cycle_header() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF OLD.header_frozen_at IS NOT NULL THEN
    RAISE EXCEPTION 'rss: cycle header is frozen' USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF current_setting('rss.writer_ctx', true) IS DISTINCT FROM 'controlled'
     OR NEW.cycle_id <> OLD.cycle_id OR NEW.created_at <> OLD.created_at THEN
    RAISE EXCEPTION 'rss: direct update of research_cycle is not permitted' USING ERRCODE = 'insufficient_privilege';
  END IF;
  RETURN NEW;                       -- header columns may change pre-freeze (audited by amend_cycle_header); header_frozen_at NULL -> value allowed
END $$;

-- (g) First candidate evaluation freezes the header in the SAME transaction (BEFORE INSERT on cell_disposition).
CREATE FUNCTION rss.freeze_cycle_on_first_disposition() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  PERFORM 1 FROM rss.research_cycle WHERE cycle_id = NEW.cycle_id FOR UPDATE;
  UPDATE rss.research_cycle SET header_frozen_at = clock_timestamp()
   WHERE cycle_id = NEW.cycle_id AND header_frozen_at IS NULL;      -- runs under the caller's controlled context
  RETURN NEW;
END $$;

-- (h) Restore gate is a function over audit rows, never a stored flag.
CREATE FUNCTION rss.barrier_open() RETURNS boolean LANGUAGE sql STABLE AS $$
  SELECT EXISTS (SELECT 1 FROM rss.restore_barrier b
                 WHERE NOT EXISTS (SELECT 1 FROM rss.restore_barrier_event e
                                   WHERE e.restore_operation_id = b.restore_operation_id AND e.event_kind = 'RECONCILIATION_CLOSED'))
$$;
```

Known weaknesses of the candidates, stated so they are not mistaken for finished enforcement (R38-R03 update): the three `check_*` functions now read typed `NEW` fields, which depends on the column names `artifact_generation_id`, `artifact_attempt_id` and `artifact_key` existing, with those exact names, on **both** tables each function is attached to (re-checked against §§6.1–6.5 and the attachments in §7.3: they are); no executable `decode(..., 'hex')` of a `to_jsonb` value remains (only a code comment records its removal); `guard_transition_chain` and `guard_projection` still use `to_jsonb(NEW)` for generic column access (casting a uuid text is valid, but the code is unproven) and `guard_projection`'s column-diff comparison via `to_jsonb(...) - 'col'` is unproven; `guard_projection` depends on a session setting that only the `SECURITY DEFINER` functions set (no role has DML, so the setting is a second line of defence, not the primary one); none of them has been parsed.

### 7.2 State edges

**R43 note (DL-044).** The `FINALIZED → SUPERSEDED` edge, the `supersession_successor_finalized` trigger text and the successor FK are carried forward as declarative/candidate text. Their only writer is F3R, which is unavailable in the initial profile, so they are inert there (§1a). They are not removed (no schema change in R43).

The edge set is exactly the `edge_allowed` list above and the table below; terminal states never leave, except the single FINALIZED → {SUPERSEDED, INVALIDATED, QUARANTINED} disposition.

| History relation | Allowed `(from → to)` |
|---|---|
| research / artifact attempt | NULL→CREATED; CREATED→RUNNING; RUNNING→SUCCEEDED; CREATED/RUNNING→FAILED; CREATED/RUNNING→ABORTED |
| generation | NULL→DRAFT; DRAFT→FINALIZED; DRAFT→QUARANTINED; DRAFT→INVALIDATED; FINALIZED→SUPERSEDED; FINALIZED→INVALIDATED; FINALIZED→QUARANTINED |
| cycle | NULL→OPEN; OPEN→CONFIRMATORY; OPEN→CLOSED; CONFIRMATORY→CLOSED; OPEN/CONFIRMATORY→ABORTED |
| slot events | first CONFLICT_HOLD_ENTERED; then strictly alternating ENTERED / RELEASED; each RELEASED names the incident of the most recent ENTERED |

### 7.3 Exact trigger attachments (timing, level, deferral)

```sql
-- 1. Immutable and append-only relations: BEFORE UPDATE OR DELETE (row) and BEFORE TRUNCATE (statement).
DO $$ DECLARE t text; BEGIN
  FOREACH t IN ARRAY ARRAY[
    'cycle_header_amendment','candidate_cell','cell_disposition','research_spec','research_execution_attempt',
    'research_outcome','outcome_evidence','outcome_review','artifact_kind_contract','artifact_slot_parent',
    'artifact_parent','artifact_conflict_incident','restore_barrier','restore_reconciliation_item','idempotency_record',
    'cycle_transition','research_attempt_transition','artifact_attempt_transition','artifact_generation_transition',
    'artifact_slot_event','restore_barrier_event']
  LOOP
    EXECUTE format('CREATE TRIGGER %I BEFORE UPDATE OR DELETE ON rss.%I FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation()', t||'_immut_row', t);
    EXECUTE format('CREATE TRIGGER %I BEFORE TRUNCATE ON rss.%I FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation()', t||'_immut_trunc', t);
  END LOOP;
END $$;

-- 2. Transition-chain guards: BEFORE INSERT, row level.
CREATE TRIGGER cycle_transition_chain      BEFORE INSERT ON rss.cycle_transition             FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('cycle','cycle_id');
CREATE TRIGGER research_attempt_chain      BEFORE INSERT ON rss.research_attempt_transition  FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('attempt','research_attempt_id');
CREATE TRIGGER artifact_attempt_chain      BEFORE INSERT ON rss.artifact_attempt_transition  FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('attempt','artifact_attempt_id');
CREATE TRIGGER artifact_generation_chain   BEFORE INSERT ON rss.artifact_generation_transition FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('generation','artifact_generation_id');

-- 3. Projection guards: BEFORE UPDATE (row); DELETE and TRUNCATE denied by deny_mutation attached as well.
CREATE TRIGGER slot_projection_guard       BEFORE UPDATE ON rss.artifact_publication_slot   FOR EACH ROW EXECUTE FUNCTION rss.guard_projection();
CREATE TRIGGER attempt_projection_guard    BEFORE UPDATE ON rss.artifact_production_attempt FOR EACH ROW EXECUTE FUNCTION rss.guard_projection();
CREATE TRIGGER generation_projection_guard BEFORE UPDATE ON rss.artifact_generation        FOR EACH ROW EXECUTE FUNCTION rss.guard_projection();
CREATE TRIGGER slot_no_delete       BEFORE DELETE ON rss.artifact_publication_slot   FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER attempt_no_delete    BEFORE DELETE ON rss.artifact_production_attempt FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER generation_no_delete BEFORE DELETE ON rss.artifact_generation        FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER slot_no_trunc        BEFORE TRUNCATE ON rss.artifact_publication_slot   FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER attempt_no_trunc     BEFORE TRUNCATE ON rss.artifact_production_attempt FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER generation_no_trunc  BEFORE TRUNCATE ON rss.artifact_generation        FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();

-- 4. Cycle header: BEFORE UPDATE guard; no delete/truncate; first-disposition freeze BEFORE INSERT.
CREATE TRIGGER cycle_header_guard   BEFORE UPDATE ON rss.research_cycle FOR EACH ROW EXECUTE FUNCTION rss.guard_cycle_header();
CREATE TRIGGER cycle_no_delete      BEFORE DELETE ON rss.research_cycle FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER cycle_no_trunc       BEFORE TRUNCATE ON rss.research_cycle FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER disposition_freezes_cycle BEFORE INSERT ON rss.cell_disposition FOR EACH ROW EXECUTE FUNCTION rss.freeze_cycle_on_first_disposition();

-- 5. Deferred projection-equals-history checks: constraint triggers, DEFERRABLE INITIALLY DEFERRED, AFTER, row level.
--    Fired from BOTH the history table (AFTER INSERT) and the projection table (AFTER INSERT OR UPDATE),
--    so that a projection changed without history, or history without projection, both fail at COMMIT.
CREATE CONSTRAINT TRIGGER generation_hist_eq_proj  AFTER INSERT ON rss.artifact_generation_transition DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_generation_projection();
CREATE CONSTRAINT TRIGGER generation_proj_eq_hist  AFTER INSERT OR UPDATE ON rss.artifact_generation DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_generation_projection();
CREATE CONSTRAINT TRIGGER attempt_hist_eq_current  AFTER INSERT ON rss.artifact_attempt_transition DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_attempt_current_flag();
CREATE CONSTRAINT TRIGGER attempt_current_eq_hist  AFTER INSERT OR UPDATE ON rss.artifact_production_attempt DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_attempt_current_flag();
CREATE CONSTRAINT TRIGGER slot_event_eq_state      AFTER INSERT ON rss.artifact_slot_event DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_slot_state();
CREATE CONSTRAINT TRIGGER slot_state_eq_event      AFTER INSERT OR UPDATE ON rss.artifact_publication_slot DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_slot_state();

-- 6. Deferred completeness checks (CONTRACT ONLY — NOT IMPLEMENTED, IB-12). Names and timing fixed here; bodies not supplied:
--    slot_parent_count_complete        AFTER INSERT ON artifact_publication_slot / artifact_slot_parent   DEFERRED  count(slot_parent) = parent_count
--    generation_parents_complete       AFTER INSERT ON artifact_generation / artifact_parent               DEFERRED  one resolved parent per slot parent
--    supersession_successor_finalized  AFTER INSERT ON artifact_generation_transition (to_state='SUPERSEDED') DEFERRED  successor is FINALIZED and in the same slot at COMMIT
--    disposition_implies_frozen        AFTER INSERT ON cell_disposition                                    DEFERRED  cycle.header_frozen_at IS NOT NULL
```

### 7.4 Catalogue and common prologue

All writers are `SECURITY DEFINER`, owned by `rss_owner`, `SET search_path = pg_catalog, rss` and `SET rss.writer_ctx = 'controlled'`; creating a function with that `SET` clause as the non-superuser `rss_owner` depends on the one-time cluster-level prerequisite of §7.4a (DL-053). None performs file I/O, none sleeps, none holds a lock across a caller's external step. Common prologue (P0), applied by every artifact-side function and every research writer that mutates artifact-visible state:

1. `rss.barrier_open()` must be false, else return `REJECTED_RESTORE_BARRIER` (reads only; no mutation). Restore functions F9 are the sole exception.
2. Acquire locks in the global order: slot, then attempt, then generations ascending by id, then barrier rows.
3. Compare fences and states **after** locking, never before.
4. Conflict outcomes are returned (and committed); only integrity violations RAISE.

| # | Function | Signature (all return `rss.op_result` unless noted) | Callable by |
|---|---|---|---|
| F1 | `reserve_artifact_attempt` | §7.5 | `rss_writer` |
| F1R | `reserve_replacement_attempt` | §7.5R | **unavailable in the initial profile (DL-044); no grant; P-33 deferred** |
| F2 | `register_generation` | §7.6 | `rss_writer` |
| F3 | `finalize_generation` | §7.7 | `rss_writer` |
| F3R | `replace_finalized_generation` | §7.8 | **unavailable in the initial profile (DL-044); no grant; P-33 deferred** |
| F4 | `transition_artifact_attempt` | §7.9 | `rss_writer` |
| F5 | `open_conflict` | §7.9 | `rss_writer` |
| F6 | `release_conflict_hold` | §7.9 | `rss_conflict_operator` |
| F7 | `adopt_orphan_payload` | §7.10 | `rss_writer` |
| F8 | `transition_generation` | §7.9 | `rss_writer` |
| F9 | restore functions | §7.13 | `rss_restore_operator` |
| R1–R9 | research-lifecycle writers | §7.11 | `rss_writer` |

### 7.4a Writer-context bootstrap prerequisite (R49-D01; Owner decision DL-053; PROPOSED design text — NOT an executable migration)

**1. Why it exists (failure observed in R49; installation sequence verified in R51).** Every writer carries `SET rss.writer_ctx = 'controlled'` in its function configuration (§7.4), and the R48 F4 source does so. In R49, on PostgreSQL 18.7 in a disposable cluster, loading that function as the non-superuser `rss_owner` failed with `permission denied to set parameter "rss.writer_ctx"` (R49 report §5, run 1). The same load succeeded after `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` had been executed by the bootstrap superuser (run 2). The R47-C2 text never established this privilege. DL-053 accepts it as the resolution. R51 subsequently verified the installation order on one newly initialized PostgreSQL 18.7 disposable Lab cluster using the unchanged R49 test fixtures: `rss_owner` existed as NOLOGIN/non-superuser before the exact grant; the bootstrap superuser executed the grant; and the unchanged R48 F4 function was then created with `rss_owner` as the effective role. R51 did not invoke F4 or retest its runtime behavior; see `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R51-REPORT.md`.

**2. The exact statement and who runs it.**

```sql
-- PROPOSED DESIGN TEXT — NOT AN EXECUTABLE MIGRATION; deployment remains NOT APPROVED. R51 executed this exact statement only on one disposable Lab cluster. Executor: PostgreSQL bootstrap superuser.
GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;
```

It is a **cluster-level** parameter ACL, not a database-local one (the roles themselves are cluster-global). It is performed **once per applicable PostgreSQL cluster** as a bootstrap step. It is **not** a per-function grant and is not repeated when a writer function is created or replaced. `rss_owner` cannot grant it to itself; it is a superuser action.

**3. Order (unambiguous).**

| Step | Action | Executed by |
|---|---|---|
| 1 | `rss_owner` exists as a `NOLOGIN`, non-superuser role (§4 preamble, unchanged) | bootstrap superuser |
| 2 | `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` | bootstrap superuser |
| 3 | schema, domains, types, tables, indexes, guard functions and triggers as in §10 | as §4 / §10 (`SET ROLE rss_owner` after schema creation, unchanged) |
| 4 | `CREATE` or `CREATE OR REPLACE` each SECURITY DEFINER writer function, **as `rss_owner`**, with its unchanged owner, `SET search_path = pg_catalog, rss` and `SET rss.writer_ctx = 'controlled'` | `rss_owner` |
| 5 | `GRANT EXECUTE` on the writer functions to the intended caller roles (§9.2, unchanged) | as §9.2 |

Step 4 must not precede step 2 on the same cluster. A cluster that already carries the ACL entry needs no repeat of step 2.

**4. Limits (nothing broader).** The grant is exactly the one statement above. It must not be widened to: `ALTER SYSTEM` on that parameter; `WITH GRANT OPTION`; any privilege for `PUBLIC`; any privilege for `rss_writer`, `rss_reader`, `rss_conflict_operator` or `rss_restore_operator`; any other parameter; or any other role. No ownership of any function is moved to a superuser by this draft.

**5. What the parameter and its ACL are, and are not.** `rss.writer_ctx` is not an authentication secret. A session can set a custom parameter of this kind for itself, and its value is not hidden from callers. The ACL above only allows the non-superuser `rss_owner` to persist the setting in a function's configuration. It does **not** authorize anyone to write data, and it does not replace the security boundary, which remains: (a) the functions are `SECURITY DEFINER` and owned by the `NOLOGIN` role `rss_owner` with a pinned `search_path`; (b) no application role holds table-level INSERT, UPDATE, DELETE or TRUNCATE (§9.2, last line; §9.1); (c) the guard triggers of §7.1 and §7.3. The guard functions' check for `'controlled'` (§7.1) is a defense against accidental or unprivileged writes by sessions that already have table privileges; it is not authentication. The fence F4 checks remains a staleness guard, not an authorization. As stated in §9.3, none of this protects against a superuser or a table owner.

**6. Read-only verification queries (executed under R51 on one disposable PostgreSQL 18.7 Lab cluster; not a production verification).**

The exact queries were executed after the grant and successful creation of the unchanged R48 F4 function as `rss_owner`:

```sql
SELECT pg_catalog.has_parameter_privilege('rss_owner', 'rss.writer_ctx', 'SET');
SELECT parname, paracl FROM pg_catalog.pg_parameter_acl WHERE parname = 'rss.writer_ctx';
```

**Observed R51 output — Query 1:**

```
 has_parameter_privilege
-------------------------
 t
(1 row)
```

**Observed R51 output — Query 2:**

```
    parname     |            paracl
----------------+------------------------------
 rss.writer_ctx | {bsu=sA/bsu,rss_owner=s/bsu}
(1 row)
```

In PostgreSQL ACL notation, `s` is the parameter `SET` privilege and `A` is `ALTER SYSTEM`. The row contains the bootstrap-superuser ACL entry `bsu=sA/bsu` and the intended owner-role entry `rss_owner=s/bsu`; the latter has SET without a grant-option marker and is granted by `bsu`. The bootstrap-superuser entry is not an additional grant to an application role. No PUBLIC or `rss_writer` entry appears in this returned row; R51 makes no further inference about either role's effective privileges. See the PostgreSQL 18 [privilege abbreviation reference](https://www.postgresql.org/docs/18/ddl-priv.html) and [pg_parameter_acl catalog](https://www.postgresql.org/docs/18/catalog-pg-parameter-acl.html).

**7. Not covered.** R49 exercised the F4 behavior matrix and concurrency checks on PostgreSQL 18.7/READ COMMITTED using its test-only fixture. R51 separately verified only the DL-053 installation sequence on one newly initialized PostgreSQL 18.7 disposable cluster using those R49 fixtures; it did not invoke F4 or retest runtime behavior. Neither task verifies a production role layout or another PostgreSQL version. No real project cluster/database, schema rollout, deployment or Production action is authorized by this section.

### 7.5 F1 — `reserve_artifact_attempt` (CONTRACT ONLY — NOT IMPLEMENTED, IB-01)

```
rss.reserve_artifact_attempt(
  p_idempotency_key            rss.opaque_ref,
  p_artifact_key               rss.digest_bytes,
  p_canonical_request          bytea,
  p_canonicalization_profile_id rss.opaque_ref,
  p_identity_contract_version  rss.version_label,
  p_artifact_kind_id           rss.opaque_ref,
  p_kind_contract_version      rss.version_label,
  p_inferential_stage          rss.opaque_ref,       -- NULL iff kind is not stage-bearing
  p_spec_id                    rss.digest_bytes,     -- NULL iff kind is SPEC_NOT_APPLICABLE
  p_parents                    jsonb,                -- ordered [{role, parent_artifact_key, parent_content_digest}], from the SAME canonical object as p_canonical_request (§7.12)
  p_research_attempt_id        uuid                  -- the REQUESTER's research-execution attempt
) RETURNS rss.op_result
```

Algorithm (pseudocode; each numbered step either returns or continues):

1. **P0.** Barrier closed.
2. `sha256(p_canonical_request) = p_artifact_key`, else `REJECTED_KEY_DIGEST_MISMATCH`.
3. Kind contract `(p_artifact_kind_id, p_kind_contract_version)` exists; `p_inferential_stage IS NOT NULL` ⇔ `stage_bearing`; else `REJECTED_KIND_CONTRACT`.
4. **SPEC rule (R37-R02).** Requester research attempt exists and its latest state is CREATED or RUNNING. If `spec_binding = 'SPEC_BOUND'`: `p_spec_id` non-NULL, the SPEC exists, and `research_execution_attempt.spec_id = p_spec_id`; else `REJECTED_SPEC_MISMATCH`. If `SPEC_NOT_APPLICABLE`: `p_spec_id` NULL, else `REJECTED_SPEC_MISMATCH`. The rule applies to **every requester**, including one that only attaches, so a requester for SPEC A can never attach to a SPEC-B slot.
5. **Parents (new slot only).** For each parent in order: the parent slot exists and has a FINALIZED generation with exactly `(parent_artifact_key, parent_content_digest)`, else `REJECTED_PARENT_NOT_FINALIZED`. Validation is done **before** inserting the slot.
6. `INSERT slot … ON CONFLICT (artifact_key) DO NOTHING`; if inserted also insert `artifact_slot_parent` rows with the validated list. `SELECT slot FOR UPDATE`.
7. **Existing slot.** The stored `canonical_request` bytes, profile, contract version, kind, stage, SPEC, `parent_count` and the stored slot-parent list must **all equal** the supplied values; any inequality for the same `artifact_key` is an identity defect → run F5(`IDENTITY_CONFLICT`, no generation ids, no attempt to close) inline, **commit**, return `CONFLICT_HOLD`. (This catches two calls that disagree; it cannot catch a canonicalizer that is consistently wrong, §7.12.)
8. `slot_state = 'CONFLICT_HOLD'` → `REJECTED_CONFLICT_HOLD` for **every** key; nothing is created.
9. **Idempotency.** Look up `('ARTIFACT_RESERVE', p_idempotency_key)`. Present and canonical bytes equal → return its recorded result, resolving a finalized generation through `UNIQUE(artifact_attempt_id)` if the recorded attempt has since finalized. Present and bytes differ → `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST` (no hold; it is not a content conflict).
10. A FINALIZED generation exists → insert idempotency row `REUSED_FINALIZED_GENERATION`; return `REUSED_FINALIZED` (finalized wins over any DRAFT, R20 §4.1). A different key with the same request converges here. **F1 has no replacement mode, no flag and no parameter that can change this branch (R38-R04).** Replacement is only reachable through F1R (§7.5R), a different function with a different idempotency scope; an ordinary caller can never turn a repeated request into a replacement. **In the initial profile F1R is unavailable (DL-044), so no replacement is reachable at all; this step is the ordinary R20 §4.1 reuse and is preserved unchanged.**
11. A current attempt exists (≤1 by index): if it is an **ordinary** attempt (all four `replacement_*` columns NULL) → insert idempotency row `ATTACHED_ACTIVE_ATTEMPT` with `requesting_research_attempt_id = p_research_attempt_id`; return `ATTACHED_TO_ACTIVE`. **The attempt row is not modified**; its research parent does not change (P-13). **If it carries replacement columns (R40, P-36; inert in the initial profile, since no function can create such an attempt, §1a) → `REJECTED_ACTIVE_REPLACEMENT_ATTEMPT`, nothing written:** an ordinary requester must never be handed an attempt that F3 refuses and that only F3R may complete, and no `ATTACHED_ACTIVE_ATTEMPT` row may point at a replacement attempt. Step 10 returns first whenever a FINALIZED row exists, so this branch is reachable only in the target-loss state S3x of §7.8a, where the replacement attempt must first be closed by its fence holder through F4 (§7.8b); only then can step 12 reserve an ordinary attempt.
12. Otherwise: `current_fence := current_fence + 1`; insert attempt (`research_attempt_id = p_research_attempt_id`, `spec_binding` and `spec_id` copied from the slot, `fence_token = current_fence`, `is_current = true`); insert transition `CREATED`; insert idempotency row `NEW_ATTEMPT`; return `RESERVED` with the fence.

Privilege: `rss_writer`. The caller then does file work **outside** any transaction. **Initial profile (DL-044, P-19):** there is no automatic lease expiry, takeover or reassignment of a stalled attempt; if its holder disappears the attempt stays current and the fail-closed state is preserved. DL-044 defines no override or recovery procedure and none is designed here.

### 7.5R F1R — `reserve_replacement_attempt` (CONTRACT ONLY — NOT IMPLEMENTED; **EXCLUDED FROM THE INITIAL PROFILE — DL-044; historical / future-option; no grantee**)

> **R43 — EXCLUDED FROM THE INITIAL PROFILE (DL-044). Historical / future-option material only.** F1R replacement capability is unavailable and receives no grant; replacement/supersession is not part of the initial implementation (P-26 decided). The text below is carried forward unchanged from R42 as a record of a candidate design. It is **not** an initial-profile implementation path, **not** an authorized work item and must not be read as describing available behavior. Ordinary reuse of an already-finalized matching artifact (F1 step 10, R20 §4.1) and the same-key/different-digest conflict hold (F2 → F5, P-29) are **not** part of this excluded material and are preserved unchanged. P-33 and P-36 are deferred with this path; P-37 is a proposal only; no stalled-attempt override or recovery procedure is defined (P-19).

**Why a separate function.** F1 step 10 returns the finalized generation for every ordinary request and must keep doing so (R20 §4.1: an eligible FINALIZED generation wins). A replacement needs a *new* current attempt next to an existing FINALIZED row. That is a different intent with different authority, different idempotency semantics and different failure behavior, so it is a different writer, not a flag on F1.

```
rss.reserve_replacement_attempt(
  p_idempotency_key       rss.opaque_ref,
  p_artifact_key          rss.digest_bytes,
  p_canonical_request     bytea,                  -- ARTIFACT SLOT identity only: must equal the slot's stored canonical_request. Never the operation identity; never stored in the idempotency row
  p_target_generation_id  uuid,                   -- the slot's CURRENT FINALIZED generation being replaced (explicit, never inferred)
  p_replacement_reason    rss.reason_code,        -- allow-listed (P-26): REPRESENTATION_REPLACEMENT | STORAGE_REPLACEMENT
  p_authority_ref         rss.opaque_ref,         -- opaque audit reference; stored, never interpreted or verified by the database
  p_actor_ref             rss.opaque_ref,         -- opaque audit reference; same
  p_research_attempt_id   uuid                    -- the REQUESTER's research-execution attempt (single research parent if a new attempt is created)
) RETURNS rss.op_result
```

The signature is unchanged from R39. The **operation request is not a parameter**: the database builds it from the typed parameters (below), so a caller cannot supply operation bytes that disagree with its own parameters.

**Intent signal and authorization boundary.** The intent signal is *calling this function* with an explicit target generation, a reason, and non-NULL authority/actor references; no ordinary function accepts any of these. The database's only authorization boundary is **EXECUTE privilege**: in this draft the function is granted to **no role** (§9.2). Who may hold that privilege and what `authority_ref` must evidence are **Owner-reserved and unresolved (P-33)**. The references are audit data that the database neither verifies nor interprets; **opaque references do not prove authorization** and no claim of authorization enforcement beyond the EXECUTE grant is made.

#### Replacement-operation request (ROR) — R39-R01

The idempotency identity of an F1R call is a **replacement-operation request** (`replace-op-v1`), distinct from the artifact slot's canonical request:

- **Encoding.** The ROR is a byte string of exactly six frames in this fixed order; each frame is a 4-byte big-endian unsigned length *n* followed by *n* octets: (1) the ASCII constant `replace-op-v1` (the operation contract version; any change to the field set or encoding must change this constant); (2) the raw octets of `artifact_key`; (3) the **16 octets of the `uuid` value `p_target_generation_id` in RFC 9562 / RFC 4122 network (big-endian) byte order** — exactly the 32 hexadecimal digits of the canonical text form read as 16 bytes, digits 1–2 being octet 0 and digits 31–32 octet 15, no version or variant normalization (see *UUID serialization* below); (4) the UTF-8 octets of `p_replacement_reason`; (5) the UTF-8 octets of `p_authority_ref`; (6) the UTF-8 octets of `p_actor_ref`. Fixed frame count plus length prefixes make the encoding **injective**: two different field tuples can never produce the same bytes. `ror_digest = sha256(ROR)`.
- **Built by the database.** The builder is a function of the typed parameters only (candidate name `rss.replacement_operation_request`, IMMUTABLE, encoding-independent); **its body is not written (IB-17)** and is NOT PARSED. The ROR contains no timestamp, no random value, no requester and no generated identifier.
- **Slot identity stays separate and is verified separately.** `p_canonical_request` is verified against the slot's stored bytes in step 3. The ROR binds the slot only through frame (2), `artifact_key`, which equals `sha256` of those verified bytes (slot CHECK `artifact_key = sha256(canonical_request)`); the slot bytes are **not** copied into the idempotency row.

**UUID serialization (R40-R02).** The mapping from the PostgreSQL `uuid` value to the 16 frame octets is defined by the value, not by any text form. The builder uses the type's binary send function `uuid_send(p_target_generation_id)`, which returns the 16-octet network-order representation (candidate; believed IMMUTABLE and always 16 octets; **NOT VERIFIED against a server**, SQL NOT RUN). Cross-check that must give identical bytes: hex-decode of the canonical text without hyphens (`decode(replace(<uuid>::text, '-', ''), 'hex')`). Consequently the same UUID value always yields the same 16 octets whether it arrived as `018f3c2e-7a41-7b3d-9c0e-5a6b7c8d9e0f`, in upper case, without hyphens or in braces, because the `uuid` input function normalizes all of those to one 128-bit value before the builder sees it; `lc_*` locale settings, `client_encoding`, `DateStyle` and the client library's representation play no part. Frame 3 therefore always has the length prefix `00 00 00 10`. Frames 4–6 are text values of the domains `rss.reason_code` / `rss.opaque_ref`, whose CHECKs restrict them to printable ASCII, so their UTF-8 octets equal their ASCII octets; frame 1 is the 13 ASCII octets of `replace-op-v1`.

**Which inputs are in the identity and why (exhaustive).**

| Input | In ROR identity? | Reason / how recorded |
|---|---|---|
| artifact slot (`artifact_key`; bytes verified against the slot) | **yes** (frame 2) | The same key with another slot is a different request. |
| `p_target_generation_id` | **yes** (frame 3) | The operation names exactly one generation. |
| `p_replacement_reason` | **yes** (frame 4) | A different reason is a different intent. |
| `p_authority_ref` | **yes** (frame 5) | What the caller asserts about its authority is part of the request it is making; a different assertion is a different request. Stored as audit data; **not** proof of authorization. |
| `p_actor_ref` | **yes** (frame 6) | Same. |
| `p_idempotency_key` | no | It is the lookup key, not part of the request. |
| `p_research_attempt_id` (requester) | **no — the only excluded caller field; but always validated (step 6)** | P-13 and DL-040: the requester says *who asked*, not *what operation is requested*, and never changes computation provenance, so it is not part of the identity. **Excluding it from the identity does not exempt it from eligibility validation:** every call, including a same-key replay and a different-key attach, must present a requester that exists, is CREATED/RUNNING and is SPEC-compatible (step 6, the F1 step 4 rule) before any idempotency result can be returned. `requesting_research_attempt_id` of the idempotency row records **the first accepted requester for that key**; a later replay by the same or another valid requester returns the recorded result, does not rewrite the immutable row, and its requester is not recorded anywhere (no audit ledger is introduced). Caller intent about the operation is not misrepresented, because every field of the operation is in the identity. |
| outputs (attempt id, fence, timestamps) | no | They are results, not inputs. |

**Algorithm (pseudocode, in order; each step returns or continues):**

1. **P0** — barrier closed, else `REJECTED_RESTORE_BARRIER`.
2. `sha256(p_canonical_request) = p_artifact_key`, else `REJECTED_KEY_DIGEST_MISMATCH`.
3. `SELECT slot FOR UPDATE`. The slot must exist (F1R never creates one), else `REJECTED_NO_SUCH_SLOT`, no write. Its stored `canonical_request` bytes are compared with `p_canonical_request` **here**, independently of the operation identity; a **mismatch is only recorded, not acted on yet**: the `IDENTITY_CONFLICT` write is performed in step 6b, after the requester has been validated, so that an unvalidated caller can never open a hold (R41; F1 has the same order, its requester step 4 precedes its identity step 7).
4. `slot_state = 'CONFLICT_HOLD'` → `REJECTED_CONFLICT_HOLD` for **every** key.
5. **Intent completeness (input shape only; it must precede idempotency so that the ROR is defined).** `p_target_generation_id`, `p_replacement_reason`, `p_authority_ref` and `p_actor_ref` all non-NULL, else `REJECTED_REPLACEMENT_INTENT`. Reason allow-list membership is checked in step 8, after idempotency, so that replaying an originally accepted request is answered identically.
6. **Requester validation — for EVERY call, before any idempotency result can be returned (R40-R01).** Same rule as F1 §7.5 step 4: the requester's research attempt **exists**; its latest state is **CREATED or RUNNING**; for a SPEC-bound slot its `spec_id` equals the slot's SPEC; for a SPEC-not-applicable slot no SPEC equality is forced. Otherwise return `REJECTED_SPEC_MISMATCH` (the result code F1 uses) with an allow-listed `detail_code` of `REQUESTER_NOT_FOUND`, `REQUESTER_NOT_ACTIVE` or `REQUESTER_SPEC_MISMATCH`; **no `artifact_attempt_id`, no `fence_token`, no write**. This applies equally to a new key, a same-key replay and a different-key attach. **6b.** Only after the requester has passed: if step 3 recorded a byte mismatch, run F5(`IDENTITY_CONFLICT`, no generation ids, nothing to close) inline, **commit**, return `CONFLICT_HOLD`. The requester is **read** (point-in-time, no row lock) exactly as in F1; a requester that becomes terminal immediately after the read does not affect this call's already-validated result, as for F1. A requester that was valid when it first reserved but is terminal now is rejected here on replay; it must use a currently valid requester and may replay the same key to obtain the recorded result.
7. **Operation identity and idempotency (after requester validation; before any target-state check, so a replay by a currently valid requester still works after the replacement completed).** Build `ROR` and `ror_digest`. Look up `('ARTIFACT_REPLACE_RESERVE', p_idempotency_key)`. If present: the stored `canonical_request` equals `ROR` byte for byte (equivalently every one of slot, target, reason, authority reference and actor reference equals the original) → return the recorded result (the attempt and fence; any generation is reached through `UNIQUE(artifact_attempt_id)`), **writing nothing**: the immutable row is not rewritten and the replay's requester is not recorded. If present and the bytes differ in **any** field → `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST`, no write, no hold (it is not a content conflict). By the declarative FK of §6.7 the recorded attempt's immutable intent equals the row's intent, so a replay can never return an attempt that carries a different reason, authority or actor. A replacement key can never alias an ordinary key (different scope). A requester that failed step 6 never reaches this step, so it can never learn whether a key exists or receive an attempt or fence through it.
8. **Allow-list:** `p_replacement_reason` is in the P-26 allow-list, else `REJECTED_REPLACEMENT_INTENT`.
9. **Target check.** Lock the target generation row. It belongs to this slot, its **latest history state is FINALIZED**, and it is the slot's unique FINALIZED row; otherwise `REJECTED_TARGET_NOT_FINALIZED` (covers: superseded by a concurrent replacement, quarantined, invalidated, or never finalized, and any generation id other than the one FINALIZED row). No mutation.
10. **Existing current attempt (R39-R01).** If a current attempt exists:
    - it is an **ordinary** attempt (all four `replacement_*` columns NULL) → `REJECTED_ACTIVE_ATTEMPT_NOT_REPLACEMENT`, no write;
    - it is a replacement attempt and **all four** of its immutable `replacement_target_generation_id`, `replacement_reason`, `replacement_authority_ref`, `replacement_actor_ref` equal `p_target_generation_id`, `p_replacement_reason`, `p_authority_ref`, `p_actor_ref` → insert an idempotency row (`ATTACHED_REPLACEMENT_ATTEMPT`, the ROR bytes and digest, the four typed intent columns, `requesting_research_attempt_id = p_research_attempt_id`), **leave the attempt row untouched**, return `ATTACHED_TO_ACTIVE_REPLACEMENT`;
    - it is a replacement attempt and **any** of the four differs → `REJECTED_REPLACEMENT_INTENT_MISMATCH`, **no write, no idempotency row, no attach**. The caller learns explicitly that an active replacement with a different intent exists and must wait for it to become terminal; the attempt is never made to appear as if it served the caller's different intent.
11. **New replacement attempt.** `current_fence := current_fence + 1`; insert the attempt with `research_attempt_id = p_research_attempt_id` (its **single** research-execution parent, DL-040), `spec_binding`/`spec_id` copied from the slot, `fence_token = current_fence`, `is_current = true`, and the four `replacement_*` columns set (immutable); insert transition `CREATED`; insert the idempotency row `NEW_REPLACEMENT_ATTEMPT` (ROR bytes and digest, four typed intent columns); return `RESERVED_REPLACEMENT` with the fence.

**Result shape.** `op_result.result_code ∈ {RESERVED_REPLACEMENT, ATTACHED_TO_ACTIVE_REPLACEMENT, REJECTED_*, CONFLICT_HOLD, IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST}`; the new rejection codes of R40 are `REJECTED_REPLACEMENT_INTENT_MISMATCH` (step 10); `artifact_attempt_id` and `fence_token` are set on the first two; `artifact_generation_id` is always NULL (a replacement reservation never returns a generation).

**Lock order (re-read after the R41 reordering).** slot (locked in step 3) → requester research-attempt **read, no lock** (step 6; same as F1 step 4) → idempotency lookup (step 7) → target generation (locked in step 9) → (no other generation). The requester read adds no lock, so it cannot invert the global order slot → attempt → generations ascending → barrier (§7.4), and it still happens after the slot lock so that the state it observes cannot change the slot decision made under that lock. The reorder moves a read, not a lock. **Transaction boundary:** one short transaction T1R; no file I/O inside; the caller then proceeds exactly as for an ordinary attempt.

**Retry behavior.** The idempotency row is immutable. After a failed or aborted replacement attempt, the same key replays that terminal attempt; a retry therefore needs a **new** idempotency key (same rule as ordinary F1 step 9). No automatic retry, no takeover (P-19).

**What F1R can never do:** create a slot, change a finalized row, return or finalize a generation, change `slot_state`, create an attempt while a hold is active, create a second research parent, attach a caller to an attempt whose recorded intent differs from the caller's, return an attempt id or fence to a requester that fails the requester rule, or verify that an authority or actor reference authorizes anything.

#### 7.5R.1 Field-by-field trace of the operation identity (R39-R01)

| Input | ROR frame | Idempotency row (scope `ARTIFACT_REPLACE_RESERVE`) | Attempt row | Same-key replay compares | Different-key attach compares |
|---|---|---|---|---|---|
| `p_artifact_key` (slot bytes checked in step 3) | 2 | `artifact_key` (FK to slot) | `artifact_key` | inside the ROR bytes | slot is the same by construction (slot lock; the current attempt belongs to this slot) |
| `p_target_generation_id` | 3 (16 octets, `uuid_send` network order, prefix `00 00 00 10`) | `replacement_target_generation_id` | `replacement_target_generation_id` | inside the ROR bytes | column equality, step 10 |
| `p_replacement_reason` | 4 | `replacement_reason` | `replacement_reason` | inside the ROR bytes | column equality, step 10 |
| `p_authority_ref` | 5 | `replacement_authority_ref` | `replacement_authority_ref` | inside the ROR bytes | column equality, step 10 |
| `p_actor_ref` | 6 | `replacement_actor_ref` | `replacement_actor_ref` | inside the ROR bytes | column equality, step 10 |
| constant `replace-op-v1` | 1 | inside `canonical_request` / `request_digest` | — | inside the ROR bytes | — |
| `p_idempotency_key` | — | `idempotency_key` (lookup key) | — | lookup | — |
| `p_research_attempt_id` | — (**excluded from identity; validated in step 6 on every call**) | `requesting_research_attempt_id` (first accepted requester only; never rewritten) | `research_attempt_id` only for a **new** attempt | validated (step 6) then not compared | validated (step 6) then not compared |

Declarative backstop (§6.7): the composite FK `(artifact_attempt_id, artifact_key, four intent columns) → artifact_production_attempt (same six columns)` means a replacement idempotency row can exist **only** if the attempt it names carries exactly the same four immutable intent values. The function logic (steps 7 and 10) decides what to return; the FK makes a mismatching row impossible to commit, including under a defective future function body.

#### 7.5R.2 F1R case matrix after reordering (R40-R01)

Notation: A₂ = the replacement attempt; *Rq₁* = the first requester; *Rq₂* = another valid requester; row = the `ARTIFACT_REPLACE_RESERVE` idempotency row for the key. "Slot" checks (steps 1–4) pass in every case below; a `CONFLICT_HOLD` slot rejects every case at step 4 with `REJECTED_CONFLICT_HOLD` (no attempt, no fence, nothing written), unchanged from R40.

| # | Case (in the order the task lists them) | Decisive step | Result | Attempt id / fence returned? | Idempotency row |
|---|---|---|---|---|---|
| 1 | Valid original requester *Rq₁*, **new key**, target FINALIZED, no current attempt | 11 | `RESERVED_REPLACEMENT` | yes (new A₂, fence k+1) | **new row written** (first accepted requester = *Rq₁*) |
| 2 | *Rq₁* still CREATED/RUNNING, **same key replay while A₂ is active**, identical fields | 7 | recorded result | yes (A₂ and its recorded fence) | unchanged |
| 3 | Currently valid requester, **same key replay after F3R completed** (target *O* now SUPERSEDED, A₂ SUCCEEDED) | 7 (returns before the target check, step 9) | recorded result | yes (A₂ and its recorded fence; A₂ is no longer current, so F2/F3R/F4 on it are refused by the fence/state rules) | unchanged |
| 4 | **Different valid requester *Rq₂*, same key**, identical fields | 7 | recorded result (the ROR is identical; requester is not part of it) | yes | unchanged; still records *Rq₁*; *Rq₂* is validated but **not recorded** |
| 5 | **Terminal** requester (latest state SUCCEEDED/FAILED/ABORTED), same key — including the original *Rq₁* that has since become terminal | 6 | `REJECTED_SPEC_MISMATCH`, detail `REQUESTER_NOT_ACTIVE` | **no** | unchanged |
| 6 | **Nonexistent** requester id, same key | 6 | `REJECTED_SPEC_MISMATCH`, detail `REQUESTER_NOT_FOUND` | **no** | unchanged |
| 7 | **SPEC-mismatched** requester (SPEC-bound slot, requester's `spec_id` ≠ slot's), same key | 6 | `REJECTED_SPEC_MISMATCH`, detail `REQUESTER_SPEC_MISMATCH` | **no** | unchanged |
| 8 | Valid requester, **different key**, active A₂ with **equal** target, reason, authority and actor | 10 | `ATTACHED_TO_ACTIVE_REPLACEMENT` | yes (A₂ and fence) | **new row for this key** (kind `ATTACHED_REPLACEMENT_ATTEMPT`, this requester recorded as first accepted requester **of this key**); A₂ row untouched; no existing row changes |
| 9 | Valid requester, different key, active A₂ with **any** of target, reason, authority, actor **unequal** | 10 | `REJECTED_REPLACEMENT_INTENT_MISMATCH` | **no** | none written |
| 10 | Valid requester, **same key, a changed field** (slot, target, reason, authority or actor) | 7 | `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST` | **no** | unchanged |
| 11 | **Invalid** requester **and** a changed field, same key | 6 (before 7) | the requester rejection of case 5/6/7 | **no** | unchanged |

Ordering consequence, stated once: the requester rejection (step 6) is evaluated before the idempotency lookup (step 7), so an ineligible caller cannot distinguish "key exists" from "key unknown" and cannot obtain any recorded attempt or fence. The ordinary F1 behaves the same way (step 4 before step 9), so F1 and F1R now apply one requester rule to every caller.

#### 7.5R.3 Worked example of the frame 3 serialization (R40-R02)

The identifier below is invented for illustration; it is not a project identifier. Target `018f3c2e-7a41-7b3d-9c0e-5a6b7c8d9e0f`; the spellings `018F3C2E-7A41-7B3D-9C0E-5A6B7C8D9E0F`, `018f3c2e7a417b3d9c0e5a6b7c8d9e0f` and `{018f3c2e-7a41-7b3d-9c0e-5a6b7c8d9e0f}` are the same `uuid` value. Reading the 32 hexadecimal digits as 16 bytes gives octets `01 8f 3c 2e 7a 41 7b 3d 9c 0e 5a 6b 7c 8d 9e 0f`, so frame 3 (length prefix plus value, 20 octets) is:

```
00 00 00 10  01 8f 3c 2e 7a 41 7b 3d 9c 0e 5a 6b 7c 8d 9e 0f
```

For comparison frame 1 (the constant `replace-op-v1`, 13 ASCII octets) is `00 00 00 0d 72 65 70 6c 61 63 65 2d 6f 70 2d 76 31`. These two frames were derived by hand from the stated rules; **no database or code produced them (NOT RUN)**, and `uuid_send` itself has not been exercised.

### 7.6 F2 — `register_generation` (CONTRACT ONLY — NOT IMPLEMENTED, IB-02)

```
rss.register_generation(
  p_artifact_attempt_id uuid, p_fence_token bigint,
  p_content_digest rss.digest_bytes, p_content_digest_alg rss.digest_alg_id, p_byte_length bigint,
  p_format_contract_id rss.opaque_ref, p_format_contract_version rss.version_label,
  p_payload_locator_ref rss.opaque_ref, p_payload_storage_generation rss.opaque_ref,
  p_completeness_class text, p_scope_interval tstzrange,
  p_seam_policy_version rss.version_label, p_seam_reconciliation_result text,
  p_parent_generation_ids uuid[],        -- ordered; element i resolves slot parent ordinal i
  p_recovers_generation_id uuid,         -- see steps 6-7
  p_verified_at timestamptz              -- read-back verification completed by the caller before this call
) RETURNS rss.op_result
```

1. **P0**; lock slot, attempt.
2. Attempt is current, latest state RUNNING, `fence_token = p_fence_token = slot.current_fence`, slot OPEN; else `STALE_FENCE` / `REJECTED_*`.
3. No generation yet for this attempt (UNIQUE would also fail).
4. **Parents (R37-R04).** `cardinality(p_parent_generation_ids) = slot.parent_count`; for ordinal *i*, generation *g_i* has latest state FINALIZED, belongs to a slot with `parent_artifact_key_i` and `content_digest = parent_content_digest_i` of slot-parent row *i*. Insert one `artifact_parent` row per ordinal, copying role, key and digest **from the slot-parent row**, never from the caller. Mismatch → `REJECTED_PARENT_MISMATCH`.
5. Representation/completeness predicates of the kind (PARTIAL never finalizable; COMPOSED needs seam fields) as declared by the CHECKs.
6. **Replacement attempts (only if `replacement_target_generation_id IS NOT NULL`).** Let *O* be that target. *O* must still be the slot's FINALIZED row and `p_recovers_generation_id` must be NULL; otherwise `REJECTED_TARGET_NOT_FINALIZED` / `REJECTED_RECOVERY_LINK`, no write; after `REJECTED_TARGET_NOT_FINALIZED` the replacement attempt stays current until its fence holder closes it (§7.8b). At least one of {payload locator, payload storage generation, format contract id/version} must differ from *O* (the payload-owner index already refuses an identical object); else `REJECTED_NOT_A_REPLACEMENT`.
7. **Recovery link (R37-R08).** Skipped for replacement attempts. Let *Q* = the generations of this slot whose latest transition is QUARANTINED with non-NULL `restore_operation_id` and that no later generation recovers. If *Q* is non-empty, `p_recovers_generation_id` is **mandatory** and must be the most recently quarantined element *q* of *Q*; if *Q* is empty it must be NULL. Violation → `REJECTED_RECOVERY_LINK`, no write.
8. **Insert (always first), then decide (R38-R02 register-then-hold).** Insert the generation (`DRAFT`, `adopted_payload_from_generation_id` NULL, `recovers_generation_id` as validated), its `artifact_parent` rows and its first transition `DRAFT`; the payload-owner index prevents two non-adopting generations from claiming one payload object. Then, **in the same transaction**, evaluate the digest rules:
   - *Recovery attempt* (*Q* non-empty): if the candidate `content_digest` equals *q*'s → continue (ordinary registration; finalization is F3's job). **If it differs → conflict branch** with reference = *q*.
   - *Replacement attempt*: if the candidate `content_digest` and `byte_length` equal *O*'s → continue. **If either differs → conflict branch** with reference = *O* (a different-digest successor is a same-key/different-digest conflict, never a supersession).
   - *Ordinary attempt, *Q* empty*: continue.
   **Conflict branch** (**P-29 decided for the initial profile by DL-044:** for the same `artifact_key` a different `content_digest` remains a conflict and follows this fail-closed conflict-hold path; no different-digest recovery replacement is permitted; the candidate and the prior/reference generation are both preserved as evidence; the replacement-attempt bullet above is inert in the initial profile, §1a): call F5 inline with `reason = CONTENT_DIGEST_MISMATCH`, `observed = the generation inserted in this transaction`, `reference = q or O`, and `p_close_artifact_attempt_id = this attempt`. Because the candidate row already exists, both incident FKs `(generation, artifact_key)` are satisfied by construction. **Commit** and return `CONFLICT_HOLD`.
9. Otherwise return `REGISTERED`. The caller has already verified the immutable bytes; PostgreSQL only records that it said so (`verified_at`, P-16).

**What the conflict branch commits (exactly, one transaction):** the candidate generation row (state `DRAFT`) and its `DRAFT` transition; its parent rows; the incident (public reference generated, `observed` = candidate, `reference` = *q* or *O*); a `CONFLICT_HOLD_ENTERED` slot event; the slot projection `CONFLICT_HOLD`; the attempt transition `RUNNING → ABORTED` (reason `CONFLICT_HOLD_OPENED`) and `is_current = false`. **What it never does:** change *q* (it stays QUARANTINED) or *O* (it stays FINALIZED); finalize, adopt, delete, invalidate or rewrite anything; auto-recover. The DRAFT candidate stays as append-only evidence; it cannot be adopted (F7 refuses a source named in any incident, §7.10) and cannot be finalized while the hold lasts. Release of the hold (F6) does not finalize or promote it; any later finalization requires a fresh attempt. All of this is deadlock-safe under the global lock order because the slot lock is held before any generation row is touched.

### 7.7 F3 — `finalize_generation` (CONTRACT ONLY — NOT IMPLEMENTED, IB-03; R37-R01)

```
rss.finalize_generation(p_artifact_generation_id uuid, p_fence_token bigint) RETURNS rss.op_result
```

R37's F3 stated "no other FINALIZED generation exists" and then described a branch for one. The corrected F3 is a **single decision tree evaluated in this order**; there is no "precondition" that makes a later branch unreachable:

1. **P0**; lock slot, attempt, generation.
2. Fence, attempt (RUNNING, current), slot OPEN, generation DRAFT, parents complete and FINALIZED, completeness eligible; else the matching rejection. **If the attempt has `replacement_target_generation_id IS NOT NULL`, return `REJECTED_USE_REPLACEMENT_PATH` and write nothing** (a replacement DRAFT can only be finalized by F3R, so F3's "same digest → REUSED_FINALIZED" branch can never strand a replacement attempt).
3. Look up the slot's FINALIZED generation *F* (≤ 1 by index):
   - **No *F*:** append `DRAFT → FINALIZED`, update projection, append attempt `RUNNING → SUCCEEDED`, set `is_current = false`; return `FINALIZED`.
   - ***F* exists, same `content_digest`:** change nothing; return `REUSED_FINALIZED` (the new DRAFT stays for explicit disposition via F8). Replacement of *F* is **not** done here (in the initial profile no replacement exists at all, DL-044; the F3R reference is future-option text); it needs F3R, which the caller must call explicitly.
   - ***F* exists, different `content_digest`:** run F5 inline (`CONTENT_DIGEST_MISMATCH`, observed = this generation, reference = *F*, close this attempt), **commit**, return `CONFLICT_HOLD`. Both generation ids already exist (the candidate was registered by F2), so the incident FKs hold. The candidate stays DRAFT; the attempt is ABORTED with `CONFLICT_HOLD_OPENED` (§7.9 F5).
4. The partial unique index is the last line of defence: a concurrent path that passed step 3 fails with `unique_violation`, rolls back and is retried; two FINALIZED rows can never commit.

### 7.8 F3R — `replace_finalized_generation` (CONTRACT ONLY — NOT IMPLEMENTED; **EXCLUDED FROM THE INITIAL PROFILE — DL-044; historical / future-option; no grantee**)

> **R43 — EXCLUDED FROM THE INITIAL PROFILE (DL-044). Historical / future-option material only.** F3R is unavailable and receives no grant; no `FINALIZED → SUPERSEDED` supersession is performed in the initial profile. The text below is carried forward unchanged from R42 as a record of a candidate design. It is **not** an initial-profile implementation path, **not** an authorized work item and must not be read as describing available behavior. Ordinary reuse of an already-finalized matching artifact (F1 step 10, R20 §4.1) and the same-key/different-digest conflict hold (F2 → F5, P-29) are **not** part of this excluded material and are preserved unchanged. P-33 and P-36 are deferred with this path; P-37 is a proposal only; no stalled-attempt override or recovery procedure is defined (P-19).

```
rss.replace_finalized_generation(
  p_new_generation_id uuid, p_fence_token bigint, p_evidence_ref rss.opaque_ref
) RETURNS rss.op_result
```

(R38's `p_reason` parameter is removed: the reason, authority and actor are the **immutable `replacement_*` columns of the attempt created by F1R**, so an F3R caller cannot choose a different reason or invent intent.)

**What supersession means here (design position, P-26 — OWNER DECISION REQUIRED).** The sources name SUPERSEDED as a terminal disposition of a FINALIZED generation with a linked successor (R18 §13.2; R20 §11.1) but do not enumerate when it is allowed. This draft would permit supersession only as an **identical-content** replacement: same `artifact_key` (same slot), same `content_digest`, same `byte_length`, representation/storage different. A different-digest successor is a same-key/different-digest conflict (R18 §5, R20 §3) and is routed by F2 to register-then-hold. The reason allow-list (`REPRESENTATION_REPLACEMENT`, `STORAGE_REPLACEMENT`) is a proposal only. If the Owner does not approve P-26, F3R and F1R stay ungranted and supersession is unavailable.

**Preconditions (all checked after locking, else a returned rejection and no mutation):** P0; `slot_state = OPEN`; the new generation *N* is `DRAFT` and belongs to an attempt that **has `replacement_target_generation_id = O`**, is current, is `RUNNING`, and whose fence equals `slot.current_fence`; there is exactly one FINALIZED generation and it is *O*; `N.content_digest = O.content_digest` and `N.byte_length = O.byte_length` (F2 already routed any difference to conflict; F3R re-checks); `N` and `O` are different rows; parents complete and FINALIZED; completeness eligible. An attempt **without** replacement columns is refused with `REJECTED_NOT_A_REPLACEMENT_ATTEMPT` — F3R is not a general finalizer.

**Ordered writes, one transaction, slot lock held throughout:**

| Step | Write | State of FINALIZED rows for the key after the step | Index/guard check |
|---|---|---|---|
| 1 | `SELECT slot FOR UPDATE`; `SELECT O, N FOR UPDATE` in ascending id order; verify preconditions | 1 (*O*) | — |
| 2 | INSERT transition on *O*: `FINALIZED → SUPERSEDED`, `successor_generation_id = N`, reason = the attempt's immutable `replacement_reason`, evidence | 1 (*O*) | chain guard: edge allowed; successor same slot (declarative FK incl. `artifact_key`); `N` is DRAFT at this instant |
| 3 | UPDATE *O*.`generation_state = 'SUPERSEDED'` | **0** | partial unique index: nothing FINALIZED, OK |
| 4 | INSERT transition on *N*: `DRAFT → FINALIZED` | 0 | chain guard: edge allowed |
| 5 | UPDATE *N*.`generation_state = 'FINALIZED'` | **1** (*N*) | partial unique index: only *N* is FINALIZED, OK |
| 6 | INSERT attempt transition `RUNNING → SUCCEEDED`; UPDATE attempt `is_current = false` | 1 (*N*) | chain guard; `is_current` rule |
| 7 | COMMIT | 1 (*N*) | deferred checks run: generation projection = history for *O* and *N*; `supersession_successor_finalized` (the successor named on *O* is FINALIZED and in the same slot); exactly one FINALIZED row; attempt flag rule |

**Why this never commits two FINALIZED rows.** The non-deferrable partial unique index is evaluated at each statement; the order *demote the old row (step 3) before promoting the new row (step 5)* means that at no statement are two rows FINALIZED, so no step can violate the index. Other sessions see only committed state (`READ COMMITTED`): they see *O* FINALIZED before the commit and *N* FINALIZED after it, **never** zero or two. The intermediate zero-FINALIZED state exists only inside the transaction and is invisible to others; the slot lock also stops any other writer on the key. The reversed order (promote *N* first) would be rejected by the index, which is exactly why R37's F8 rule ("successor already FINALIZED") was impossible.

**Rollback behavior.** Any failure at any step (guard exception, unique violation, deadlock, lock timeout, connection loss before COMMIT) rolls the entire transaction back: *O* remains FINALIZED, *N* remains DRAFT, no history row and no projection change survives. The function never issues an intermediate COMMIT and never uses a sub-transaction that could leave a half-applied state; F5 inline calls are **only** in branches that return before any supersession write. Retry re-enters through F3R after re-reading state under the lock.

**Reachability (R38-R01).** The ordered-writes proof above assumes a current RUNNING replacement attempt and its DRAFT generation exist next to the FINALIZED *O*. §7.8a proves that F1R → F4 → F2 produces exactly that state and that no other function does.

**Target loss (R39-R04).** If *O* is no longer the slot's FINALIZED row when F3R runs, F3R returns `REJECTED_TARGET_NOT_FINALIZED` and writes nothing; the replacement attempt is then closed by its fence holder through F4 (§7.8b), never by F3R itself.

**Successor references.** The `successor_generation_id` is stored on the **old** row's terminal transition (never on a generation column), declaratively in the same slot, and the deferred check proves the named successor is FINALIZED at commit. Recovery after quarantine is a different mechanism (§6.3, §7.6 rule 6) and does not use F3R.

### 7.8a End-to-end replacement path and reachability proof (R38-R01; extended by R40 for R39-R04) — EXCLUDED FROM THE INITIAL PROFILE (DL-044)

> **R43 — EXCLUDED FROM THE INITIAL PROFILE (DL-044). Historical / future-option material only.** This reachability proof describes a path that is not available in the initial profile; it is kept as a record of the candidate design only. The text below is carried forward unchanged from R42 as a record of a candidate design. It is **not** an initial-profile implementation path, **not** an authorized work item and must not be read as describing available behavior. Ordinary reuse of an already-finalized matching artifact (F1 step 10, R20 §4.1) and the same-key/different-digest conflict hold (F2 → F5, P-29) are **not** part of this excluded material and are preserved unchanged. P-33 and P-36 are deferred with this path; P-37 is a proposal only; no stalled-attempt override or recovery procedure is defined (P-19).

Notation: slot σ, FINALIZED generation *O* (attempt A₁ terminal SUCCEEDED, `is_current = false`), requester research attempt *Rq*, replacement attempt A₂, candidate replacement generation *N*, later ordinary attempt A₃.

| State | Reached by | σ.state | FINALIZED rows | Current attempt | Generations |
|---|---|---|---|---|---|
| **S0** | prior F3 | OPEN | *O* (1) | none (A₁ SUCCEEDED, not current) | *O* |
| **S1** | **F1R** step 11 | OPEN | *O* (1) | A₂: CREATED, current, intent = (*O*, reason, authority, actor), fence k+1, parent *Rq* | *O* |
| **S2** | **F4** CREATED→RUNNING (fence = k+1) | OPEN | *O* (1) | A₂ RUNNING | *O* |
| *(external)* | compute, publish immutable object, read back and verify; **no PG transaction open** | | | | |
| **S3** | **F2** step 8, continue branch (digest and length equal *O*'s) | OPEN | *O* (1) | A₂ RUNNING | *O*, *N* (DRAFT, attempt A₂) |
| **S3c** | **F2** step 8, conflict branch (digest or length differs) | **CONFLICT_HOLD** | *O* (1) | none (A₂ ABORTED) | *O*, *N* (DRAFT, named in incident) — **terminal for this path** |
| **S4** | **F3R** (7 ordered steps, §7.8) | OPEN | *N* (1); *O* SUPERSEDED with successor *N* | none (A₂ SUCCEEDED) | *O* (SUPERSEDED), *N* (FINALIZED) |
| **S3x** *(R40)* | **F8** moves *O* FINALIZED→QUARANTINED/INVALIDATED while A₂ is current (from S1, S2 or S3) | OPEN | **0** | A₂ CREATED/RUNNING, **still current** | *O* (terminal disposition), *N* (DRAFT, if S3 was reached) — **stuck until A₂ is closed (§7.8b)** |
| **S5** *(R40)* | **F4** `→ ABORTED`, reason `REPLACEMENT_TARGET_LOST`, by the fence holder | OPEN | 0 | none (A₂ ABORTED, `is_current = false`) | *O* (terminal), *N* an **orphan DRAFT** with all lineage intact, if it exists |
| **S6** *(R40)* | ordinary **F1** step 12 | OPEN | 0 | A₃ ordinary, CREATED, fence k+2 | as S5; *N* adoptable by F7 under A₃ under F7's unchanged predicates |

**Reachability.** S1 is produced only by F1R; S2 only by F4; S3 only by F2 against a RUNNING current attempt; S4 only by F3R, which requires exactly S3. No other function creates a current attempt while a FINALIZED row exists: F1 returns at step 10 before step 12 (so ordinary requests can never reach S1), F7 requires an existing current ordinary attempt and cannot name a replacement target, and F3 refuses replacement attempts (`REJECTED_USE_REPLACEMENT_PATH`). Conversely F3R refuses non-replacement attempts. Hence **F3R is reachable from a defined controlled writer (F1R) and from nowhere else**, subject to the P-26 decision; the unique-index-safe F3R transaction (§7.8, demote-before-promote) is unchanged. S3x is reachable only through F8 on *O* while A₂ is current; S5 only through F4 (or F5's attempt closure when a hold is opened); S6 only through ordinary F1 after S5.

**Behavior of every writer in S3x (all re-read under the slot lock):**

| Caller | Result in S3x | Writes |
|---|---|---|
| F3R on *N* (S3 origin) | `REJECTED_TARGET_NOT_FINALIZED` | none |
| F2 on A₂ (S1/S2 origin; step 6) | `REJECTED_TARGET_NOT_FINALIZED` | none |
| F3 on A₂ | `REJECTED_USE_REPLACEMENT_PATH` | none |
| F1R, any key | step 9: `REJECTED_TARGET_NOT_FINALIZED` (a same-key replay by a currently valid requester still returns the recorded attempt, step 7; an invalid requester is rejected at step 6) | none |
| ordinary F1 | step 10 finds no FINALIZED row; step 11 finds A₂, a **replacement** attempt → `REJECTED_ACTIVE_REPLACEMENT_ATTEMPT` (new in R40) | none |
| F7 | refuses: no current ordinary adopting attempt exists | none |
| **F4 `→ ABORTED` by the fence holder** | closes A₂ (§7.8b) → **S5** | attempt transition, `is_current = false` |

**Races and failures (all re-read under the slot lock):**

| Situation | Outcome |
|---|---|
| Ordinary F1 for the same request while A₂ is current and *O* is still FINALIZED (S1–S3) | step 10 precedes step 11: `REUSED_FINALIZED` of *O*; ordinary precedence unchanged; A₂ unaffected |
| Second F1R, same target, **same** reason, authority and actor, different key | attaches to A₂ (`ATTACHED_REPLACEMENT_ATTEMPT`); requester on the idempotency row only; A₂'s research parent never changes (P-13, DL-040) |
| Second F1R, same target, **any** of reason / authority / actor different, any key | `REJECTED_REPLACEMENT_INTENT_MISMATCH`; no row, no attach, A₂ untouched |
| Same key replayed with any changed field (slot, target, reason, authority, actor) | `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST`; nothing written |
| Second F1R naming another generation id | step 9: `REJECTED_TARGET_NOT_FINALIZED` (only *O* is FINALIZED) |
| Second F1R while an ordinary attempt is current | `REJECTED_ACTIVE_ATTEMPT_NOT_REPLACEMENT` |
| F1R after F3R committed | target *O* is SUPERSEDED: `REJECTED_TARGET_NOT_FINALIZED`; same-key replay by a currently valid requester returns the recorded A₂; an invalid requester gets no attempt or fence (step 6) |
| Conflict hold entered (S3c, or any F5) | F1R, F2, F3R all return `REJECTED_CONFLICT_HOLD`; *O* stays FINALIZED. F5 closes the named attempt with `CONFLICT_HOLD_OPENED`; F4 closure remains permitted during a hold |
| Stale A₂ token | `STALE_FENCE`; nothing written |
| A₂ fails/aborts before F2 | F4 FAILED/ABORTED, `is_current = false`, state back to S0; retry = new F1R with new key |
| A₂ fails after F2 (S3 then abort) | *N* remains an orphan DRAFT; F7 may adopt it only if F7's predicates hold (never when named in an incident) |
| ***O* is quarantined/invalidated by F8 during S1–S3 (R39-R04)** | S3x. F3R/F2 reject with no mutation and **A₂ remains current**. Ordinary F1 therefore **cannot** reserve (it is refused with `REJECTED_ACTIVE_REPLACEMENT_ATTEMPT`) until A₂ is closed. Cleanup is the explicit F4 abort of §7.8b → S5 → ordinary F1 reserves A₃ → S6. *N* stays an orphan DRAFT and is never deleted, rewritten or promoted by the cleanup |
| F3R transaction fails mid-way | whole rollback: S3 is restored exactly; retry is idempotent |
| Restore barrier open | F1R, F2, F3R and F4 refuse (P0); closure waits for the barrier to close |

**Transaction boundaries:** T1R (F1R), T2 (F4), external work with no PG transaction, T3 or T3C (F2), T4R (F3R), T2c (F4 closure); each short, none spanning file I/O.

### 7.8b Closing a replacement attempt whose target was lost (R39-R04) — EXCLUDED FROM THE INITIAL PROFILE (DL-044; P-36 deferred)

> **R43 — EXCLUDED FROM THE INITIAL PROFILE (DL-044). Historical / future-option material only.** This closure procedure belongs to the deferred P-36 proposal and applies only to a replacement attempt, which cannot exist in the initial profile. It is **not** a stalled-attempt override or recovery procedure and must not be used as one. The text below is carried forward unchanged from R42 as a record of a candidate design. It is **not** an initial-profile implementation path, **not** an authorized work item and must not be read as describing available behavior. Ordinary reuse of an already-finalized matching artifact (F1 step 10, R20 §4.1) and the same-key/different-digest conflict hold (F2 → F5, P-29) are **not** part of this excluded material and are preserved unchanged. P-33 and P-36 are deferred with this path; P-37 is a proposal only; no stalled-attempt override or recovery procedure is defined (P-19).

**Problem.** If F8 moves *O* out of FINALIZED after F1R but before F3R completes, F3R (or F2) must reject, and R39's rejection rule is "no mutation". The replacement attempt A₂ therefore stays RUNNING/CREATED and **current**; the one-current-attempt index then blocks every other reservation. R39's race table claimed that an ordinary F1 could create an ordinary attempt at this point; it cannot. R40 specifies the missing closure.

**Decision (justified equivalent chosen).** Closure is an **explicit, separate, audited F4 transition**, not a hidden write inside F3R/F2. Reason: every rejection in this design means "nothing changed", so a caller can always retry or inspect safely; adding a write to a rejection branch would break that invariant, would need F2 and F3R to carry closure semantics, and would make a rejection and an attempt closure one indivisible event. The cost is one extra caller step, which is stated below.

**Sequence (S3x → S5 → S6).**

1. F8 commits *O* → QUARANTINED or INVALIDATED. F8 does **not** touch attempts (unchanged); A₂ is still current.
2. The holder of A₂ calls F2 or F3R (or has already done so). The call returns `REJECTED_TARGET_NOT_FINALIZED` and writes nothing. If *N* exists it stays DRAFT.
3. **Who initiates:** the **fence holder** of A₂, i.e. the caller that received the rejection and already holds `artifact_attempt_id` and `fence_token`. It calls `rss.transition_artifact_attempt(A₂, fence, 'ABORTED', 'REPLACEMENT_TARGET_LOST')`. `rss_writer` holds F4 (§9.2). The fence is a **staleness guard, not an authorization**; any `rss_writer` caller that supplies A₂'s fence can perform the same closure.
4. F4 (T2c, one short transaction): P0; lock slot, attempt; supplied fence equals A₂'s own fence; A₂'s latest state is CREATED or RUNNING; append `→ ABORTED` with reason `REPLACEMENT_TARGET_LOST`; set `is_current = false`; commit. The closure is permitted whatever `slot_state` is (a hold must not strand an attempt) but never while the restore barrier is open (P0).
5. Result: **S5** — slot OPEN, no FINALIZED row, no current attempt. A₂ is terminal and non-current. *N*, if any, is an **orphan DRAFT** (its attempt is non-current and is not an adopting attempt), with its DRAFT transition, its `artifact_parent` rows, its `artifact_attempt_id = A₂` and all lineage untouched.
6. **Only now** may ordinary F1 reserve: step 10 finds no FINALIZED row, step 11 finds no current attempt, step 12 creates A₃ with `fence = k+2` (**S6**). A₃ may register a new generation (F2, ordinary rules) or adopt *N* through F7 under F7's unchanged predicates (*N* is DRAFT, an orphan, not named in an incident, free of FINALIZED/QUARANTINED/INVALIDATED history). Nothing in this closure deletes, rewrites or promotes *N*; any later finalization of *N*'s content follows the ordinary F3 path with its own checks.

**Idempotency of the closure.** A repeated F4 call for the same attempt, token and reason returns `ALREADY_TRANSITIONED` and writes nothing, also after A₃ has been reserved (rule in §7.9, F4). A repeated call with a different reason on an already-terminal attempt returns `REJECTED_ILLEGAL_EDGE`.

**Stale-fence behavior.** A wrong token returns `STALE_FENCE` and writes nothing. There is no lease and no takeover (P-19, decided for the initial profile by DL-044; nothing here defines an override or recovery): **if the holder disappears after step 2, A₂ stays current**, ordinary F1 and F1R keep refusing, and nothing in this draft clears it automatically. This is an availability gap, not a safety gap (no second FINALIZED row, no lost evidence), and it is carried as an open risk under P-19.

**Other permanent precondition failures.** The same closure (F4 `ABORTED`, an allow-listed reason) applies when F3R's other preconditions can no longer become true for the same attempt (for example *N* is no longer DRAFT); no new mechanism is introduced for them.

**What this does not decide.** *N* is content-identical to the lost *O*. Whether identical content may be finalized again after *O* was quarantined or invalidated for a reason that concerns its **content** is not specified by R18/R20 and is **not decided here** (OPEN, §12.B item 13); the ordinary F2/F3/F7 predicates apply unchanged.

### 7.9 F4, F5, F6, F8 (CONTRACT ONLY — NOT IMPLEMENTED, IB-05, IB-06, IB-09)

```
rss.transition_artifact_attempt(p_artifact_attempt_id uuid, p_fence_token bigint, p_to_state text, p_reason rss.reason_code) RETURNS rss.op_result
rss.open_conflict(p_artifact_key rss.digest_bytes, p_reason rss.reason_code, p_observed_generation_id uuid,
                  p_reference_generation_id uuid, p_private_evidence_ref rss.opaque_ref,
                  p_close_artifact_attempt_id uuid DEFAULT NULL) RETURNS rss.op_result
rss.release_conflict_hold(p_artifact_key rss.digest_bytes, p_incident_id uuid, p_resolution_reason rss.reason_code,
                  p_resolution_disposition text, p_authority_ref rss.opaque_ref, p_actor_ref rss.opaque_ref) RETURNS rss.op_result
rss.transition_generation(p_artifact_generation_id uuid, p_to_state text, p_reason rss.reason_code,
                  p_evidence_ref rss.opaque_ref, p_incident_id uuid) RETURNS rss.op_result
```

- **F4.** Locks slot, attempt. Allowed: CREATED→RUNNING (fence must equal `current_fence`); RUNNING→FAILED/ABORTED and CREATED→FAILED/ABORTED (`is_current := false`; reason required: `EXECUTION_FAILED` for `FAILED`, `EXECUTION_ABORTED` for `ABORTED`, DL-047); CREATED→RUNNING requires `p_reason IS NULL` (DL-052). RUNNING→SUCCEEDED is performed only inside F3/F3R. The `ABORTED` produced by F5's attempt closure (reason `CONFLICT_HOLD_OPENED`) is the same edge, written in F5's transaction. **Check order (R40 text, updated through R47-C2 to DL-045 and DL-047 to DL-052; the complete order and the accepted result taxonomy are in §7.9a):** (1) P0; (2) the supplied fence token must equal the attempt's own `fence_token`, else `STALE_FENCE` and nothing is written; (3) **[DL-045 / DL-048 / DL-049, OWNER-ACCEPTED; the historical name `ALREADY_TRANSITIONED` is not adopted]** *terminal repeat:* if the attempt's latest state already equals `p_to_state` and the recorded reason equals `p_reason` → `REPLAYED_TERMINAL_STATE`, nothing written, evaluated **before** ordinary reason validation (DL-049); if the state matches and the reason differs → `REJECTED_REASON_MISMATCH`, nothing written (§7.9a); (4) the edge must be allowed from the latest state (terminal states have none), else `REJECTED_ILLEGAL_EDGE` **[applies to every call that step (3) did not resolve, including a terminal attempt with a different `p_to_state` and any request for `SUCCEEDED`; see §7.9a D]**; (4a) ordinary reason validation, inside the function (DL-047, DL-051, DL-052): `CREATED→RUNNING` requires NULL, `→FAILED` requires `EXECUTION_FAILED`, `→ABORTED` requires `EXECUTION_ABORTED`, else `REJECTED_REASON_NOT_ALLOWED`, nothing written; (4b) for CREATED→RUNNING only, a slot in `CONFLICT_HOLD` → `REJECTED_CONFLICT_HOLD`, nothing written (DL-050); (5) for CREATED→RUNNING the token must equal `slot.current_fence` (it does for every current attempt). Closing edges (→ FAILED / ABORTED) are permitted when the slot is in `CONFLICT_HOLD`, so that a hold never strands an attempt, and are never performed while the restore barrier is open (P0). Appends the transition; a terminal state clears `is_current`; the success result of a newly applied transition is `TRANSITION_APPLIED`. The fence is a staleness guard, not an authorization.
  **R45 boundary note (DL-044; documentation only).**
  (a) *Ordinary initial-profile F4.* The transitions listed above, the `rss_writer` grant (§9.2) and the checks other than step (3) are carried forward unchanged and are not reclassified by this note.
  (b) *Step (3), terminal repeat (DL-045).* The semantics are decided by DL-045 (OWNER-ACCEPTED) for the initial profile and apply only after the normal fence checks. DL-045 does not prescribe the token; DL-048 accepts `REPLAYED_TERMINAL_STATE` (R4) and DL-049 fixes the replay-first order (§7.9a). The text of R40 step (3) that named `ALREADY_TRANSITIONED` and the words "also when a newer attempt exists" are historical P-36 proposal wording and are not adopted as such; a newer attempt does not change the result because step (2) compares the supplied token with the attempt's **own** `fence_token`.
  (c) *`REPLACEMENT_TARGET_LOST`.* Earlier wording called it "the allow-listed reason … used to close a replacement attempt whose target is no longer FINALIZED (§7.8b)". That reason and that closure are P-36 proposal elements: **DEFERRED / inactive with P-36 and unavailable in the initial profile** (no replacement attempt can exist, §1a). The reason is not available for ordinary attempts. The ordinary F4 caller reason allow-list is decided separately by DL-047 (`EXECUTION_FAILED`, `EXECUTION_ABORTED`; §7.9a E.3) and does not contain this reason. The closure procedure is §7.8b, which is excluded from the initial profile.
  (d) *Terminal-repeat case (R46 definition, kept; resolved by DL-045).* The **terminal-repeat case** is an F4 call that passes the fence check of step (2) while the attempt's latest state is already terminal (`SUCCEEDED`, `FAILED` or `ABORTED`) and equals the requested `p_to_state`. R46 left its outcome undecided; **DL-045 now decides the semantics** as in note (b). Step (4) is unchanged for every other call, including a terminal attempt with a **different** `p_to_state` (illegal edge, DL-045) and every non-terminal edge. The historical P-36 predicate compared the recorded reason with `p_reason`; DL-045 adopts exactly that comparison for the replay/mismatch split and nothing wider. R47-C1: the predicate is applied to every terminal state; for `SUCCEEDED` the recorded reason is NULL, and F4 still never writes `SUCCEEDED`.
  (e) *Owner decisions DL-047 to DL-052 (R47-C2).* DL-045 closes the terminal-repeat semantics for all terminal states. DL-047 (reason values and pairing), DL-048 (result vocabulary), DL-049 (replay before reason validation), DL-050 (`CREATED→RUNNING` rejected in `CONFLICT_HOLD`), DL-051 (allow-list enforced inside F4; no reference table or storage CHECK) and DL-052 (`CREATED→RUNNING` requires NULL) settle the choices listed in §7.9a G. They do not approve this draft as a whole: it remains **PROPOSED — NOT APPROVED**, and no F4 implementation, SQL/DDL or runtime action is authorized.
- **F5.** Lock slot. If a hold is already active for the slot, return the existing incident (idempotent) and still perform the attempt closure below if requested. Else insert the incident (public reference **generated by default**, never supplied), append `CONFLICT_HOLD_ENTERED` with the next `event_seq`, set `slot_state = 'CONFLICT_HOLD'`; **commit and return** `CONFLICT_HOLD`. It never changes any generation. **Incident FK rule (R38-R02):** for `CONTENT_DIGEST_MISMATCH`, `p_observed_generation_id` and `p_reference_generation_id` must name rows that **already exist when F5 runs**, so every caller that has only a candidate must have inserted it first in the same transaction (register-then-hold, §7.6 step 8); for `IDENTITY_CONFLICT` both ids are NULL. **Attempt closure:** when `p_close_artifact_attempt_id` is given and that attempt's latest state is CREATED or RUNNING, F5 appends `→ ABORTED` with reason `CONFLICT_HOLD_OPENED` and sets `is_current = false` in the same transaction, so a hold never leaves a current attempt behind. F5 never touches generations, never finalizes, never deletes. Called inline by F1 (step 7), F1R (step 6b), F2 (step 8) and F3 (step 3); callable directly by `rss_writer`.

- **F6.** Caller must be `rss_conflict_operator`. Lock slot, incident. Requires: slot in `CONFLICT_HOLD`; the incident's `ENTERED` event is the slot's latest event; no earlier `RELEASED` for the incident (unique index); non-NULL `authority_ref` and `actor_ref`; allow-listed disposition. Appends `CONFLICT_HOLD_RELEASED`, sets `slot_state = 'OPEN'` in the same transaction. A bare `UPDATE … slot_state` is impossible (guard + deferred equality). It does not alter generations; the conflicting generation must already have a terminal disposition via F8.
- **F8.** Lock slot, then generation. Allowed: DRAFT→QUARANTINED / INVALIDATED; FINALIZED→INVALIDATED / QUARANTINED; **never** →SUPERSEDED (only F3R, which is unavailable in the initial profile, DL-044; so the initial profile writes no SUPERSEDED transition) and never any edge out of a terminal state. Requires reason (and `incident_id` where the reason is a conflict). Appends transition, updates projection. For a FINALIZED generation it verifies that the row is the slot's FINALIZED row. It does **not** cascade: it returns the set of descendants (from `artifact_parent`) and each descendant disposition is a separate explicit F8 call (R18 §13.4 downstream marking).

### 7.9a Ordinary F4 rejection taxonomy and reason policy (R47; Owner decisions DL-047 to DL-052 incorporated by R47-C2; draft PROPOSED — NOT APPROVED; CONTRACT ONLY — NOT IMPLEMENTED)

**Status and authority.** DL-046 (OWNER-ACCEPTED) requires the ordinary initial-profile F4 contract to define (1) an explicit general rejection taxonomy and (2) a bounded allow-list of reasons accepted for ordinary F4 transitions. DL-046 itself selected neither the vocabulary nor the values; the Owner has since decided the choices proposed here: **DL-047** (reasons and pairing), **DL-048** (nine result names), **DL-049** (replay-first order), **DL-050** (Conflict Hold rule for `CREATED→RUNNING`), **DL-051** (function-internal enforcement), **DL-052** (NULL-only `CREATED→RUNNING`). DL-045 (OWNER-ACCEPTED) fixes the terminal-repeat semantics. Those decisions are **incorporated** in this section; they do not approve the draft as a whole, and nothing here authorizes SQL/DDL, implementation or runtime access. Evidence-based statements (section B) are unchanged. Scope is the ordinary initial-profile F4 only: `transition_artifact_attempt`, granted to `rss_writer` (§9.2, unchanged), edges as in `rss.edge_allowed` (§7.1, unchanged).

#### A. Evidence classes used

| Class | Meaning |
|---|---|
| **IMPLEMENTED** | Executable source or SQL in the repository that produces, calls or consumes the item |
| **DESIGN-ONLY** | Text in a design draft or contract (R16, R18, R20, R37 to R46) |
| **DECISION** | Owner-accepted entry in the decision log (DL-044 to DL-053; for this policy: DL-044 initial profile, DL-045 terminal repeat, DL-046 taxonomy and allow-list requirement, DL-047 reason values, DL-048 result names, DL-049 replay-first order, DL-050 hold rule, DL-051 enforcement location, DL-052 NULL-only start of work; DL-053 is the writer-function creation prerequisite of §7.4a and is not an F4 behavior rule) |

#### B. Source-tracing result (searched at the execution-start HEAD)

1. **Implemented F4 callers, wrappers, producers of transition reasons and consumers: NONE found.** Result of the search record in B.R (tracked files at the execution-start HEAD): **0** matches in the 300 tracked non-Markdown files (105 Python, 1 service unit, 1 timer unit, JSON, CSV, text, log and checksum files; no `.sql` and no `.sh` file is tracked); **23** tracked Markdown files mention F4 or the attempt tables, all design text, tasks, reports, reviews or state documents. The `data_contract` and `protocols` Python modules do not reference the Research State Store. **No call site is claimed for F4.**
2. **Design-only producers of an attempt-transition reason** (the complete list found in the R46 draft and the R16/R18/R20 contracts):
   - F4 `p_reason` for `→ FAILED` / `→ ABORTED` — signature only (§7.9); **no value is named anywhere** for an ordinary attempt.
   - F5 attempt closure: fixed reason `CONFLICT_HOLD_OPENED` (§7.9 F5; §7.6 step 8; P-34), written inside F5's own transaction.
   - F4 closure `REPLACEMENT_TARGET_LOST` (§7.8b; P-36) — DEFERRED / inactive (DL-044).
   - F3 / F3R: `RUNNING → SUCCEEDED` with **no reason** (the table CHECK requires a reason only for `FAILED` / `ABORTED`).
   - F1: the initial `CREATED` transition with **no reason**.
3. **Design-only consumers of an attempt-transition reason or an F4 result:** none found. The only documented dependants on a terminal attempt are state-based (R20 §4.1 item 5: a new attempt may reserve a newer fence when the prior attempt is stale/failed/aborted; §8.1: retry = new attempt) and read the **state**, not the reason. No view in the draft exposes `artifact_attempt_transition.reason_code`; the public conflict summary exposes the **incident** reason, a different column and domain.
4. **Contract-level meaning of the closing states** (R18 §13.2, DESIGN-ONLY): terminal alternatives from `CREATED` or `RUNNING` are `FAILED` or `ABORTED`; terminal states never return to `RUNNING`; a retry is a new attempt. R18 does not define a reason vocabulary for either state.
5. **Vocabulary that must not be reused:** R18 §13 lists `IDENTITY_CONFLICT`, `CONTENT_DIGEST_MISMATCH`, `STALE_FENCE_REJECTED` and `INCOMPLETE_INPUT` as examples of controlled reason codes of a **public conflict record**; §6 constrains incident reasons to `IDENTITY_CONFLICT` / `CONTENT_DIGEST_MISMATCH` (P-12). These are incident reasons, not attempt-transition reasons, and `STALE_FENCE` is a **result** token, not a reason.
6. **Storage facts (DESIGN-ONLY, unchanged):** `rss.reason_code` is a syntactic domain only (`^[A-Z][A-Z0-9_]{2,63}$`), not an allow-list; `artifact_attempt_transition.reason_code` is nullable except that `FAILED` / `ABORTED` require non-NULL; `rss.op_result` carries `result_code text` and `detail_code rss.reason_code` ("allow-listed explanation, never free text"); the closed set of result codes is nowhere enumerated in the draft (each function lists its own).


**B.R Search record (R47-C1, reproducible).** Method: `git grep` over the **tracked** files of the checked-out task branch (content search; binary files skipped with `-I`; no external retrieval). Commit searched: `c7250c4eaf26b91092c606b2a0187161db67bf79` (the execution-start HEAD). Run from the repository root. The commands were run exactly as written; the numbers are the observed output.

| # | Command (search terms in single quotes) | Observed result |
|---|---|---|
| 1 | `git rev-parse HEAD` | `c7250c4eaf26b91092c606b2a0187161db67bf79` |
| 2 | `git ls-files \| wc -l` | 939 tracked files |
| 3 | `git ls-files \| sed -E 's/.*\.([A-Za-z0-9]+)$/\1/;t;s/.*/(none)/' \| sort \| uniq -c \| sort -rn` | md 636, txt 120, py 105, csv 30, log 14, gitkeep 8, sha256 6, runinfo 6, (none) 5, patch 4, timer 1, service 1, json 1, gitignore 1, gitattributes 1 |
| 4 | `git ls-files -- ':!*.md' \| wc -l` | 300 tracked non-Markdown files (the executable/config/data class searched in #5 to #8) |
| 5 | `git grep -n -I -E 'transition_artifact_attempt\|rss\.op_result\|artifact_attempt_transition\|artifact_production_attempt\|rss\.reason_code' -- ':!*.md' \| wc -l` | **0** |
| 6 | `git grep -n -I -E 'EXECUTION_FAILED\|EXECUTION_ABORTED\|CONFLICT_HOLD_OPENED\|REPLACEMENT_TARGET_LOST\|ALREADY_TRANSITIONED\|REJECTED_ILLEGAL_EDGE' -- ':!*.md' \| wc -l` | **0** |
| 7 | `git grep -n -I -E '\brss\b\|CREATE SCHEMA' -- ':!*.md' \| wc -l` | **0** |
| 8 | `git grep -l -I -E 'psycopg\|sqlalchemy\|asyncpg\|psql' -- '*.py' '*.sh' '*.service' '*.timer' \| wc -l` and `git ls-files '*.sql' \| wc -l` and `git ls-files '*.sh' \| wc -l` | 0 files; 0 tracked `.sql`; 0 tracked `.sh` |
| 9 | `git grep -l -I -E '<terms of #5>' -- '*.md' \| wc -l` | **23** Markdown files (design/task/report/review/state): `CURRENT_STATE.md` 1, `NEXT_ACTIONS.md` 1, `handoffs/chatgpt_to_claude` 2, `handoffs/claude_to_chatgpt` 5, `reviews` 14 (counted per directory with `sed` and `uniq -c`) |

**Included file classes.** Python (105), service and timer units (1 and 1), JSON, CSV, text, log, patch, checksum and run-info files, files without extension: all tracked non-Markdown content, and, separately, all tracked Markdown content. **Exclusions and limitations.** (a) Only **tracked** files at that commit are searched; untracked files, other branches and other commits are not. (b) Content search only: a call that builds the name dynamically (string concatenation, configuration indirection) would not match the literal terms; the `rss` schema word (#7) and the database-driver terms (#8) were searched to cover that risk, and also returned no match. (c) No external repositories, deployments, Lab or runtime artifacts were examined (not permitted by the task). (d) The tracked `history/v3-baseline` files are included in the counts and are frozen; none matched. **Distinction.** The 23 Markdown hits are **design-only references** and are never counted as implemented callers, producers or consumers; the executable-class hit count is **0**. **R47-C2:** this record is carried forward from R47-C1 and was **not re-run** for R47-C2; it supports no claim about files added after that commit.

**Consequence for the proposal.** The evidence supports the **shape** of the policy (which transitions need a reason, which writer may write which reason, which results must be distinct) but **not** any particular fine-grained reason. The allow-list in §E is therefore minimal and every enlargement needs an identified producer or consumer need together with a separate Owner decision (DL-047).

#### C. Result taxonomy for ordinary F4 (accepted names, DL-048)

`op_result.result_code` values. "Write" means a row appended to `artifact_attempt_transition` with the matching `is_current` projection update, in the caller's one short transaction (T2, §8). **Every rejection and the replay write nothing.**

| # | Result (accepted, DL-048) | Origin | Meaning (one only) | Check position | Write | Retry / inspection implication |
|---|---|---|---|---|---|---|
| R1 | `REJECTED_RESTORE_BARRIER` | Existing (P0, §7.0); accepted by DL-048 | The restore barrier is open | D-1 | none | Retry only after the barrier closes; nothing to inspect on the attempt |
| R2 | `REJECTED_NO_SUCH_ATTEMPT` | Accepted by DL-048 (analogue of the existing `REJECTED_NO_SUCH_SLOT`) | `p_artifact_attempt_id` names no attempt | D-2 | none | Caller identity error; retry with the same id cannot succeed; inspect the id the caller holds |
| R3 | `STALE_FENCE` | Existing (§7.9 step 2); accepted by DL-048 | The supplied token differs from the attempt's own `fence_token` (also used, defensively, if for `CREATED→RUNNING` the token differs from `slot.current_fence`) | D-3, D-8 | none | The caller no longer holds the right to act; do not retry with the same token; inspect the slot and the attempt's latest state |
| R4 | `REPLAYED_TERMINAL_STATE` | Semantics DL-045; name accepted by DL-048; order DL-049 | Terminal repeat: the attempt is already in the requested terminal state (`SUCCEEDED`, `FAILED` or `ABORTED`) and its recorded reason exactly equals `p_reason` (for `SUCCEEDED` the recorded reason is NULL, so `p_reason` must be NULL; an exact repeat of F5's recorded `CONFLICT_HOLD_OPENED` is also R4) | D-4 | **none** (no state, reason or history change) | Successful; the earlier transition already happened; safe to repeat any number of times; distinct from R9 |
| R5 | `REJECTED_REASON_MISMATCH` | Semantics DL-045 ("rejected as a reason mismatch"); name accepted by DL-048 | Terminal repeat with the same terminal state but a **different** recorded reason: for `FAILED` / `ABORTED`, a different reason (including NULL, or the reason F5 recorded); for `SUCCEEDED`, any non-NULL `p_reason` | D-4 | none | Do not retry with another reason; the recorded reason is final; inspect the attempt's recorded reason |
| R6 | `REJECTED_ILLEGAL_EDGE` | Existing (§7.9 step 4); accepted by DL-048 | The request is neither a terminal repeat (R4/R5) nor an F4 first-write edge (§D-5): a different terminal target (DL-045), any move out of a terminal state, a request for `SUCCEEDED` from a non-`SUCCEEDED` state (F4 never writes `SUCCEEDED`), `CREATED` as a target, a repeat of a non-terminal state, or unknown target text | D-5 | none | Retry cannot succeed; inspect the latest state |
| R7 | `REJECTED_REASON_NOT_ALLOWED` | Accepted by DL-048; rules DL-047, DL-052 | The edge is allowed but `p_reason` does not satisfy the reason rule of the target state: non-NULL for `CREATED→RUNNING` (DL-052); NULL, or any value other than `EXECUTION_FAILED` for `FAILED` or `EXECUTION_ABORTED` for `ABORTED` (DL-047); this includes `CONFLICT_HOLD_OPENED` supplied for a **new** transition | D-6 | none | Retry only with a conforming reason; the attempt is unchanged |
| R8 | `REJECTED_CONFLICT_HOLD` | Token exists for other writers; use for F4 `CREATED→RUNNING` accepted by DL-050 | `CREATED→RUNNING` requested while the slot is in `CONFLICT_HOLD` | D-7 | none | Wait for the audited release (F6) or close the attempt (closing edges stay permitted in a hold) |
| R9 | `TRANSITION_APPLIED` | Accepted by DL-048 (earlier drafts named no success result) | The requested allowed transition was newly appended | D-9 | **one transition row**; `is_current := false` for `FAILED` / `ABORTED` | Done; if the response is lost, a repeat of a closing edge lands on R4 (never R9 again); a repeat of `CREATED→RUNNING` is not a terminal repeat and is R6 under D-5 (`RUNNING→RUNNING`) |

Unambiguity argument: R1 to R3 concern **who/what/when** (barrier, identity, authority); R4 and R5 are the only results that depend on the **recorded** reason and apply only when the latest state is terminal **and equals** `p_to_state`; R6 depends only on the (latest state, target) pair and applies only when that is neither a terminal repeat nor an F4 first-write edge; R7 depends only on the **supplied** reason and only after the edge is legal; R8 only on slot state. No two results share a precondition, because each check runs only if every earlier check passed (§D); in particular a given (latest state, `p_to_state`) pair is either "equal terminal" (R4/R5), or "F4 edge" (D-6 onward), or neither (R6). R4 (replay, no write) and R9 (new transition, one row) are different results by DL-048.

#### D. Check order (accepted for the Owner-decided steps D-4, D-6, D-7; each step runs only if all earlier steps passed)

| Step | Check | On failure / match | Why this position |
|---|---|---|---|
| D-1 | P0: restore barrier closed | R1 | Existing common prologue; reads only |
| D-2 | **Resolve and lock (four parts; analysis below).** (a) Non-locking read of the attempt row by `p_artifact_attempt_id` to obtain its `artifact_key`; no row → R2. (b) Lock that slot. (c) Lock the attempt row and **re-read** it under the slot lock. (d) Revalidate that the re-read attempt's `artifact_key` equals the locked slot's | R2 (only from (a)) | The fence is a property of the attempt, so existence must precede the fence comparison; the slot key can only come from the attempt, and the global lock order is slot → attempt, so the attempt is read without a lock first and locked second (corrects R47-R02) |
| D-3 | Supplied token equals the attempt's own `fence_token` | R3 | Existing step (2); DL-045 applies "after the normal fence/authority checks", so a stale caller never reaches the replay branch. The fence is a staleness guard, not an authorization; **R47 adds no authority check** |
| D-4 | **Terminal-repeat branch (DL-045).** If the latest state is terminal (`SUCCEEDED`, `FAILED` or `ABORTED`) and equals `p_to_state`: recorded reason exactly equal to `p_reason` (null-safe, `IS NOT DISTINCT FROM`) → R4; otherwise → R5. The recorded reason of `SUCCEEDED` is NULL (F3 writes none), so a `SUCCEEDED` repeat is R4 iff `p_reason` is NULL | R4 / R5 | DL-045 wording applied to all terminal states. Placed before edge and reason validation so that the comparison uses only the recorded reason and works for any recorded reason, including one written by F5 (§E; DL-049). A newer attempt does not matter: D-3 used this attempt's own token. **No write in either outcome**; **evaluated before ordinary reason validation (DL-049)**, so replay is read-only and stays valid if the allow-list later changes |
| D-5 | The pair (latest state → `p_to_state`) is in the F4 first-write edge set {`CREATED→RUNNING`, `CREATED→FAILED`, `CREATED→ABORTED`, `RUNNING→FAILED`, `RUNNING→ABORTED`} (**unchanged**) | R6 | Existing step (4). The set is F4's own: `RUNNING→SUCCEEDED` exists in `rss.edge_allowed` but is written only inside F3/F3R, so it is **not** an F4 edge and is **not** added by R47-C1; unknown target text, `CREATED` as a target, `RUNNING→RUNNING`, any move out of a terminal state to a different state (DL-045 illegal transition) and a request for `SUCCEEDED` from a non-`SUCCEEDED` state all fall here |
| D-6 | Ordinary reason validation, **inside the F4 function** (DL-051): `→RUNNING` requires `p_reason IS NULL` (DL-052); `→FAILED` requires `EXECUTION_FAILED` and `→ABORTED` requires `EXECUTION_ABORTED`; NULL is never accepted for a closing state (DL-047) | R7 | DL-046, DL-047, DL-051, DL-052. After the edge check so that an illegal edge is reported as such even with a bad reason; before any write; reached only by calls that D-4 did not resolve |
| D-7 | For `CREATED→RUNNING` only: slot is not in `CONFLICT_HOLD` | R8 | DL-050. Closing transitions are **not** rejected here and stay permitted in a hold; release remains the audited F6 procedure. Reached only after D-6, so a non-NULL reason in a hold is R7 (matrix row 18a) |
| D-8 | For `CREATED→RUNNING` only: token equals `slot.current_fence` | R3 | Existing step (5); unreachable for a current attempt (defensive) |
| D-9 | Append the transition; for a closing edge set `is_current := false`; commit | R9 | Existing behavior, unchanged |

**D-2 analysis (R47-C1: lookup, lock order, immutability).**

1. *The gap.* F4 receives `p_artifact_attempt_id`, `p_fence_token`, `p_to_state` and `p_reason` and **no** `artifact_key` (§7.9 signature). The slot to lock is `artifact_production_attempt.artifact_key`. The attempt therefore has to be read before the slot can be chosen, while the fixed lock order (§2, P-05) is slot → attempt → generations in ascending id → barrier (see also the lock-order re-reads in §14). Locking the attempt first would reverse that order and is **not** proposed.
2. *Proposed sequence.* (a) A plain `SELECT artifact_key` of the attempt by primary key, with **no** row lock (under `READ COMMITTED`, P-05, the read sees one committed state and holds nothing). No row → R2, no write, nothing locked. (b) `SELECT slot FOR UPDATE` on that key. The slot exists by the NOT NULL foreign key and the denied DELETE; an absent slot would be an integrity fault reported as an error with no write, not a result code. (c) `SELECT attempt FOR UPDATE` and re-read the row, its `fence_token`, `is_current` and latest transition under the slot lock. (d) Compare the re-read `artifact_key` with the locked slot's key; a mismatch cannot occur if the attempt row is immutable (below), and would be handled as the same kind of integrity fault (no write). Only after (d) are D-3 and later evaluated, on the values re-read in (c). This is the same pattern in which the existing text already reads the requester's research attempt without a lock and after the slot lock (F1R, §7.5R step 4 and the §14 lock-order notes); no new lock kind or order is introduced, and the transaction boundary T2 (§8) is unchanged.
3. *What the contract proves about the lookup key.* In the draft DDL, `artifact_production_attempt.artifact_key` is `NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key)` (§6.2); the table has `UNIQUE (artifact_attempt_id, artifact_key)`; the CANDIDATE guard `rss.guard_projection` rejects any UPDATE of the attempt row that changes a column other than `is_current` (true→false), the table is classed "guarded projection" in the table classes (§9.1), and `attempt_no_delete` / `attempt_no_trunc` deny deletion. So the attempt→slot reference **is immutable as drafted**. **Limitation:** all of that is CANDIDATE PL/pgSQL, NOT PARSED, NOT EXECUTED (IB-15); it is a property of the draft, not a verified fact. Step (d) is the documented safety net if the guard were not implemented as drafted; it needs no new schema mechanism.
4. *Other functions.* F2 and F3 also receive an attempt id and describe "lock slot, attempt" without stating the lookup (§7.6 and §7.7 text). The same gap exists there. R47-C1 does not change them; it records the observation for a later review.
5. *Rejections.* R2 (from (a)), R1 (D-1, earlier) and every later rejection and the replay write **nothing**; the only write remains step D-9.

#### E. Reason policy

**E.1 Who writes which reason (the five producers are distinct).**

| Producer | Mechanism | Edge(s) | Reason | In the caller allow-list? | Fence-authorized? |
|---|---|---|---|---|---|
| **Caller-supplied ordinary F4** | `p_reason` to `transition_artifact_attempt` | `CREATED/RUNNING → FAILED/ABORTED` | from the allow-list below | **Yes — this is the allow-list** | Yes (D-3) |
| **F4 start of work** | same function | `CREATED → RUNNING` | none (NULL) | n/a | Yes |
| **F5 internal attempt closure** | F5's own transaction, parameter `p_close_artifact_attempt_id`, **no fence parameter** | `CREATED/RUNNING → ABORTED` | fixed `CONFLICT_HOLD_OPENED` | **No** — it is not a caller-supplied value; F5 is not a call to F4 and does not run D-3 to D-9 | No: authorized by the conflict being opened, not by the attempt's fence |
| **F3 / F3R internal success** | inside F3 / F3R (F3R unavailable) | `RUNNING → SUCCEEDED` | none (NULL) | n/a | Yes (F3's own fence check) |
| **P-36 target-loss closure** | deferred F4 closure (§7.8b, excluded) | `→ ABORTED` | `REPLACEMENT_TARGET_LOST` | **No** — DEFERRED / inactive; no replacement attempt can exist (§1a) | n/a |

Evidence for keeping F5 outside the allow-list: F5 takes no fence token (so it cannot satisfy D-3); it has a fixed reason; it is called inline by F1, F1R, F2 and F3 and directly by `rss_writer` to close the attempt it names; it does not return F4 results. A caller that could supply `CONFLICT_HOLD_OPENED` to F4 would be able to forge the audit statement "closed because a conflict hold was opened" without a hold or an incident.

**E.2 Two sets, not one.** To avoid conflating who may write a value with what the table may hold:
- **Caller set (F4 `p_reason`)**: the bounded allow-list below.
- **Stored set (what `artifact_attempt_transition.reason_code` may hold in the initial profile)**: the caller set **plus** `CONFLICT_HOLD_OPENED`, and **not** `REPLACEMENT_TARGET_LOST` (unavailable). This is a **description, not a constraint**: DL-051 selects function-internal enforcement of the caller allow-list and no reference table or storage-level CHECK is added at this stage; a future storage-level form would have to admit the stored set so that F5's write is not rejected, and requires separate evidence and decision.

**E.3 Caller allow-list (ACCEPTED, DL-047; enforced inside F4, DL-051).**

| Target state | Accepted value | Use case (ordinary F4) | Evidence | Status |
|---|---|---|---|---|
| `FAILED` (from `CREATED` or `RUNNING`) | `EXECUTION_FAILED` | The producing execution ended without a usable result and the fence holder records that outcome | DESIGN-ONLY: R18 §13.2 (`FAILED` is a terminal outcome of an attempt), R20 §4.1 item 5 (a failed prior attempt lets a new attempt reserve a newer fence). **No implemented producer or caller.** | **ACCEPTED (DL-047)**; the only value for `FAILED`; NULL is not accepted |
| `ABORTED` (from `CREATED` or `RUNNING`) | `EXECUTION_ABORTED` | The fence holder deliberately stops the attempt before completion | DESIGN-ONLY: R18 §13.2 (`ABORTED` is a terminal alternative), R20 §4.1 item 5. **No implemented producer or caller.** | **ACCEPTED (DL-047)**; the only value for `ABORTED`; NULL is not accepted |
| `RUNNING` | *(no reason; `p_reason` must be NULL)* | Start of work | R18 §13.2; table CHECK (reason only required for closing states) | **ACCEPTED (DL-052)**; non-NULL returns R7, no mutation |

The values satisfy the `rss.reason_code` domain. They are intentionally generic: no evidence in the repository supports a finer class (for example input unavailable, integrity check failed, timeout), no implemented producer would emit one, and no consumer reads the reason. Each is pairing-restricted (a `FAILED` value cannot close an attempt as `ABORTED` and vice versa) so that the reason cannot contradict the state (DL-047). Finer-grained values may be proposed later only with an identified producer/consumer need and a separate Owner decision (DL-047).

**E.4 Explicitly excluded from the caller allow-list.**

| Value / class | Why excluded |
|---|---|
| `CONFLICT_HOLD_OPENED` | F5-internal, fixed, not fence-authorized (E.1); it stays in the stored set only |
| `REPLACEMENT_TARGET_LOST` | P-36, DEFERRED / inactive (DL-044); not for ordinary attempts; not in the stored set |
| `REPRESENTATION_REPLACEMENT`, `STORAGE_REPLACEMENT` | F1R/F3R replacement reasons; those functions are unavailable (P-26) |
| `IDENTITY_CONFLICT`, `CONTENT_DIGEST_MISMATCH` | Conflict-incident reasons (P-12), a different table and writer (F5) |
| `STALE_FENCE_REJECTED`, `INCOMPLETE_INPUT` | R18 examples of a public conflict record; not attempt-transition reasons; stale fence is a result (R3) |
| Any lease-expiry, takeover, reassignment, recovery or override reason | DL-044 (P-19): no automatic expiry, takeover or recovery procedure is defined |
| Generation reasons (F8), research-attempt reasons (R5b), cycle reasons | Different writers and tables; no evidence of use for artifact attempts |
| NULL for `FAILED` / `ABORTED`; any free text | The table requires a reason; reasons are tokens, never free text |

**E.5 Reason validation applies to writes only.** Because D-4 precedes D-6, a terminal repeat is judged only by comparing the recorded and the supplied reason (R4 / R5). Consequences, all accepted by DL-049 (§G): (i) a terminal repeat with a reason that is not in the allow-list is **R5** if it differs from the recorded reason, and **R4** if it equals it — in particular a call that supplies `CONFLICT_HOLD_OPENED` to an attempt F5 already aborted with exactly that reason is a replay (R4), as DL-049 states; this does **not** make it caller-valid for a **new** transition, where it is R7 (matrix row 15a); (ii) `p_reason` NULL on a `FAILED` / `ABORTED` repeat is R5; (iii) a `SUCCEEDED` repeat with `p_reason` NULL is R4 and with any non-NULL `p_reason` is R5 (the recorded reason is NULL); no reason rule (D-6) exists for `SUCCEEDED` because F4 never writes it.

#### F. Result-consistency matrix (each scenario has exactly one result)

| # | Scenario (latest state; call) | Result | First step that decides |
|---|---|---|---|
| 1 | any; restore barrier open | R1 | D-1 |
| 2 | unknown attempt id | R2 | D-2 |
| 3 | `RUNNING`; wrong token | R3 | D-3 |
| 4 | terminal; wrong token, same target and reason | R3 (never reaches replay) | D-3 |
| 5 | `RUNNING`; `→FAILED`, `EXECUTION_FAILED`, right token | R9 | D-9 |
| 6 | `FAILED` (recorded `EXECUTION_FAILED`); repeat `→FAILED`, `EXECUTION_FAILED`, own token, a newer attempt exists | R4 | D-4 |
| 7 | `FAILED` (recorded `EXECUTION_FAILED`); `→FAILED` with `EXECUTION_ABORTED` | R5 | D-4 |
| 8 | `ABORTED` by F5 (recorded `CONFLICT_HOLD_OPENED`); `→ABORTED`, `EXECUTION_ABORTED` | R5 | D-4 |
| 9 | `ABORTED` by F5; `→ABORTED`, `CONFLICT_HOLD_OPENED` | R4 (DL-049: exact replay of an internally recorded reason) | D-4 / D-6 |
| 10 | `FAILED`; `→ABORTED` (different terminal target) | R6 | D-5 |
| 11 | `SUCCEEDED` (recorded reason NULL, written by F3); `→SUCCEEDED` with `p_reason` NULL, own token | R4 (DL-045; no write; F4 still never writes `SUCCEEDED`) | D-4 |
| 11a | `SUCCEEDED`; `→SUCCEEDED` with a non-NULL `p_reason` | R5 | D-4 |
| 11b | `SUCCEEDED`; `→FAILED` or `→ABORTED` (different terminal target) | R6 | D-5 |
| 12 | `RUNNING`; `→SUCCEEDED` | R6 | D-5 |
| 13 | `RUNNING`; `→RUNNING`, or unknown target text | R6 | D-5 |
| 14 | `RUNNING`; `→FAILED` with NULL reason | R7 | D-6 |
| 15 | `RUNNING`; `→FAILED` with `REPLACEMENT_TARGET_LOST` or `CONFLICT_HOLD_OPENED` | R7 | D-6 |
| 15a | `RUNNING`; `→ABORTED` with `CONFLICT_HOLD_OPENED` (new transition; not caller-valid) | R7 | D-6 |
| 16 | `RUNNING`; `→ABORTED` with `EXECUTION_FAILED` (wrong pairing) | R7 (pairing, DL-047) | D-6 |
| 17 | `CREATED`; `→RUNNING` with a non-NULL reason | R7 (DL-052) | D-6 |
| 18 | `CREATED`; `→RUNNING` with `p_reason` NULL, slot in `CONFLICT_HOLD` | R8 (DL-050) | D-7 |
| 18a | `CREATED`; `→RUNNING` with a non-NULL reason, slot in `CONFLICT_HOLD` | R7 (D-6 precedes D-7; no write) | D-6 |
| 19 | `RUNNING`; `→ABORTED`, `EXECUTION_ABORTED`, slot in `CONFLICT_HOLD` | R9 (closing edges stay permitted) | D-9 |
| 20 | `CREATED`; `→RUNNING`, right token, slot `OPEN`, `p_reason` NULL | R9 | D-9 |

#### G. Owner choices O-1 to O-7 — status after DL-047 to DL-052 (R47-C2)

| ID | Choice | Status and where it is incorporated |
|---|---|---|
| **O-1** | Reason vocabulary and pairing | **DECIDED — DL-047 (variant A).** `FAILED` → `EXECUTION_FAILED` only; `ABORTED` → `EXECUTION_ABORTED` only; no NULL for closing states; `CREATED→RUNNING` carries no reason; finer values need a separately justified proposal and decision. Incorporated: E.3, D-6, R7, matrix rows 14 to 16. Superseded text: the R47-C1 "minimal / finer / single shared set" alternatives |
| **O-2** | Result vocabulary | **DECIDED — DL-048.** R1 `REJECTED_RESTORE_BARRIER`; R2 `REJECTED_NO_SUCH_ATTEMPT`; R3 `STALE_FENCE`; R4 `REPLAYED_TERMINAL_STATE`; R5 `REJECTED_REASON_MISMATCH`; R6 `REJECTED_ILLEGAL_EDGE`; R7 `REJECTED_REASON_NOT_ALLOWED`; R8 `REJECTED_CONFLICT_HOLD`; R9 `TRANSITION_APPLIED`. R4 and R9 are distinct. Incorporated: C, D, F, §7.9, §1a, P-36 row. Superseded text: the placeholders `<REPLAY_SUCCESS>` and `<FIRST_WRITE_SUCCESS>` and the options to reuse `ALREADY_TRANSITIONED` or one shared success token |
| **O-3** | Order of the terminal-repeat branch and reason validation | **DECIDED — DL-049 (replay first).** After the normal fence/authority checks the DL-045 predicate runs before ordinary reason validation; exact replay is read-only, applies to every terminal state including `SUCCEEDED` with NULL and exact repeats of F5's recorded `CONFLICT_HOLD_OPENED`, and does not make that reason caller-valid for a new transition. Incorporated: D-4, E.5, matrix rows 9 and 15a. Superseded text: the "validate first" alternative |
| **O-4** | *(withdrawn in R47-C1; remains withdrawn)* Whether `SUCCEEDED` is excluded from the terminal-repeat branch | **Not an Owner choice.** DL-045 does not restrict its terminal-state rule to terminal states that F4 writes; the accepted wording applies to "the requested terminal state". No contradiction in the DL-045 text was found. The case is resolved by applying the exact predicate (R4 / R5 / R6 rows; matrix rows 11, 11a, 11b); F4 still writes only the first-write edge set |
| **O-5** | `CREATED→RUNNING` while the slot is in `CONFLICT_HOLD` | **DECIDED — DL-050.** Reject with R8, no write; closing transitions stay permitted; release stays with F6. Incorporated: D-7, matrix rows 18, 18a, 19. Superseded text: the "permit starting work" alternative |
| **O-6** | Where the allow-list is enforced | **DECIDED — DL-051.** Inside the F4 function; no reference table and no storage-level CHECK at this stage; F5's separate write is unaffected; a future storage-level form needs separate evidence and decision. Incorporated: D-6, E.2. No DDL is added |
| **O-7** | `→RUNNING` with a non-NULL `p_reason` | **DECIDED — DL-052.** `CREATED→RUNNING` requires `p_reason IS NULL`; non-NULL returns R7, no mutation. Incorporated: D-6, E.3, matrix rows 17 and 18a. Superseded text: the "ignore the argument" alternative |

No Owner-reserved policy choice from O-1 to O-7 remains open in the current text. DL-047 to DL-052 do not approve the draft as a whole: it remains **PROPOSED — NOT APPROVED** pending independent review and any further required approval, and no SQL/DDL, implementation, database/Lab/runtime access, test, deployment or Production action is authorized.

#### H. What is not changed

No function signature (`p_reason rss.reason_code` stays), grant, F4 ordinary edge, fence/authority rule, lock, transaction boundary, schema object, index, trigger or accepted decision is changed by this section. The F5 internal write, F3/F3R and F1 internal transition writes are described, not altered. `REPLACEMENT_TARGET_LOST` and the §7.8b closure stay excluded. No DDL, function body or test is added; every statement in this section is paper design (SQL NOT RUN). R47-C2 adds no reference table, storage constraint, function body or DDL; the enforcement decision (DL-051) is a statement of where the rule lives, not a schema change.

### 7.10 F7 — `adopt_orphan_payload` (CONTRACT ONLY — NOT IMPLEMENTED, IB-08; R37-R05)

```
rss.adopt_orphan_payload(
  p_artifact_attempt_id uuid, p_fence_token bigint, p_source_generation_id uuid,
  p_expected_content_digest rss.digest_bytes, p_expected_byte_length bigint,
  p_expected_format_contract_id rss.opaque_ref, p_expected_format_contract_version rss.version_label,
  p_expected_completeness_class text, p_expected_scope_interval tstzrange,
  p_expected_seam_policy_version rss.version_label, p_expected_seam_reconciliation_result text,
  p_expected_declared_parent_count integer,
  p_expected_payload_storage_generation rss.opaque_ref,
  p_read_back_evidence_ref rss.opaque_ref, p_verified_at timestamptz
) RETURNS rss.op_result
```

Procedure: P0; lock slot; lock the adopting attempt; `SELECT source FROM artifact_generation … FOR UPDATE`. The caller has, **before** the call and outside any transaction, read the orphan's bytes back and checked length and digest (that read-back evidence is referenced by `p_read_back_evidence_ref`). The source generation and attempt are never modified; a **new** generation is registered under the new attempt/fence (R20 §2.1).

Every R20 §2.2 predicate, with its source of truth:

| R20 §2.2 dimension | Compared with / inherited from | Check |
|---|---|---|
| Exact `artifact_key` and **full canonical identity** | source row's slot = adopting attempt's slot (same `artifact_key`); stored `canonical_request` bytes are the slot's, so identity is compared by bytes, not hash | source `artifact_key = attempt.artifact_key` |
| Parent identities, digests, order, roles | slot-level `artifact_slot_parent` (identity, shared by every generation of the key); source's `artifact_parent` rows must be the same set; the new generation's parent rows are **copied from the slot-parent rows** and re-resolved | equal ordinals/roles/keys/digests; each resolved parent still FINALIZED |
| Producer, semantic, dependency, environment and deterministic-settings identity | inside the canonical request, hence inside `artifact_key`; equality of key and bytes proves it | covered by the row above |
| Exact `content_digest` and `byte_length` | **compared**: source row vs `p_expected_*` (the current request's verified read-back values) | both equal |
| Artifact kind and representation/format contract | kind via slot (same); format id/version **compared** source row vs `p_expected_format_*` | equal |
| Completeness metadata | class, `scope_interval`, seam policy version, seam result, declared parent count **compared** source row vs `p_expected_*`; PARTIAL refused; COMPOSED needs RECONCILED | equal |
| Immutable storage generation | **compared** source `payload_storage_generation` vs `p_expected_payload_storage_generation`; locator is **inherited** (new generation shares the immutable object) | equal |
| Current fence | adopting attempt current, RUNNING, `fence_token = p_fence_token = slot.current_fence` | equal |
| No hold / invalidation / quarantine | slot `OPEN`; source latest state is **DRAFT**; source's history has **no** FINALIZED, QUARANTINED or INVALIDATED row | history lookup in `artifact_generation_transition` (authority), not the projection column |
| Source is an orphan | source's attempt `is_current = false` and not the adopting attempt (fence advanced) | attempt row |
| Source is not conflict evidence | the source generation is **not** the `observed_generation_id` or `reference_generation_id` of any `artifact_conflict_incident` (a candidate parked by register-then-hold can never be adopted, including after a hold release) | incident table |
| Never adopt an orphan found at restore | `orphan_object_ref` items in `restore_reconciliation_item` are not generations and are never a valid `p_source_generation_id`; a source with any `restore_operation_id` transition is refused | FK shape + history |

**Inherited vs compared, in one line:** inherited from the source are the locator and the immutable payload object; every other representation dimension is **compared** to explicit values supplied for the *current* request, and the parent list is re-derived from the slot, never from the source.

**Effect.** Insert a new generation (`DRAFT`, `adopted_payload_from_generation_id = source`, fresh `artifact_attempt_id` = the adopting attempt, locator and storage generation shared) and its parent rows and first transition `DRAFT`; the source's row, state and attempt are untouched and **not revived**. Finalization then follows F3 (or F3R) under the new fence.

**Retry semantics (P-20 withdrawn).** A failed or abandoned adopting attempt leaves no restriction: the source stays an eligible DRAFT orphan, and a later current-fence attempt can adopt it again. Two adopters never finalize because at most one generation per key can be FINALIZED and simultaneous adoption is serialized by the slot lock, the fence and the source-row lock. Adoption never applies during `CONFLICT_HOLD`.

### 7.11 Research-lifecycle controlled writers R1–R9 (CONTRACT ONLY — NOT IMPLEMENTED, IB-11; R37-R03, R37-R06 / P-25 closed)

Each follows the F1 pattern: P0 where it touches artifact-visible state, lock the parent row, check the idempotency record by `(scope, key)` comparing canonical bytes, insert, return an `rss.op_result`-style code. Signatures:

```
R1  rss.create_cycle(p_idempotency_key rss.opaque_ref, p_canonical_request bytea, p_header jsonb) RETURNS uuid
R2  rss.amend_cycle_header(p_cycle_id uuid, p_field text, p_new_value jsonb, p_reason rss.reason_code) RETURNS rss.op_result
R3  rss.create_cell(p_idempotency_key rss.opaque_ref, p_canonical_request bytea, p_cycle_id uuid, p_coordinates jsonb,
                    p_evidence_window_ref rss.opaque_ref, p_generated_by_research_attempt_id uuid) RETURNS uuid
R3b rss.dispose_cell(p_cell_id uuid, p_disposition text, p_reason rss.reason_code, p_sufficiency text,
                    p_descriptive_results jsonb, p_evaluated_by_research_attempt_id uuid) RETURNS rss.op_result
R4  rss.create_spec(p_idempotency_key rss.opaque_ref, p_canonical_spec bytea, p_cycle_id uuid, p_source_cell_id uuid, p_fields jsonb) RETURNS rss.digest_bytes
R5  rss.create_research_attempt(p_idempotency_key rss.opaque_ref, p_canonical_request bytea, p_cycle_id uuid, p_spec_id rss.digest_bytes,
                    p_purpose text, p_retry_of uuid, p_is_audit_replay boolean, p_protocol_identity rss.opaque_ref, ...) RETURNS uuid
R5b rss.transition_research_attempt(p_research_attempt_id uuid, p_to_state text, p_reason rss.reason_code) RETURNS rss.op_result
R6  rss.record_outcome(p_idempotency_key rss.opaque_ref, p_canonical_request bytea, p_research_attempt_id uuid, p_spec_id rss.digest_bytes,
                    p_outcome_type rss.opaque_ref, p_outcome_status text, p_inferential_stage rss.opaque_ref, p_result_values jsonb,
                    p_units_contract_version rss.version_label, p_validity_status text, p_supersedes_outcome_id uuid,
                    p_evidence jsonb /* ordered [{role, artifact_generation_id}] */, ... ) RETURNS rss.op_result
R7  rss.record_outcome_review(p_outcome_id uuid, p_review_state text, p_reviewer_ref rss.opaque_ref, p_reason rss.reason_code) RETURNS rss.op_result
R8  rss.transition_cycle(p_cycle_id uuid, p_to_state text, p_alpha_allocation_ref rss.opaque_ref, p_reason rss.reason_code) RETURNS rss.op_result
```

- **R2 `amend_cycle_header`:** lock cycle; refuse if `header_frozen_at IS NOT NULL` (`REJECTED_HEADER_FROZEN`) or if any research-execution attempt of the cycle has latest state RUNNING (`REJECTED_RUN_IN_PROGRESS`); append `cycle_header_amendment` (prior and new value); update the column. Refuses after the freeze, so the R16 boundary is enforced by the function **and** by `guard_cycle_header`.
- **R3b `dispose_cell`:** lock cycle, then cell; refuses if a disposition exists; inserts the disposition. The BEFORE INSERT trigger freezes the header in the **same transaction as the first disposition**: no commit exists in which a candidate was evaluated and the header is still amendable (R16 §3.1). If the disposition is `PROMOTED`, `create_spec` may follow.
- **R4 `create_spec`:** lock the cell's disposition; requires `PROMOTED`, same cycle, no SPEC yet for the cell (UNIQUE), and `sha256(p_canonical_spec)` = returned `spec_id` (CHECK). The writer must have bound cycle and source cell into the canonical SPEC bytes (P-10, trusted writer).
- **R5:** enforces purpose/SPEC/`attempt_no` CHECKs; allocates the per-SPEC `attempt_no` for `CONFIRMATION` under a lock on the SPEC row; typed purposes cannot be relabelled (immutable row, R36 §13.4).
- **R6 `record_outcome` (R37-R03).** Checks, in one transaction after locking the research attempt and every evidence generation's slot, then generation, in global lock order:
  1. P0 (barrier closed).
  2. Research attempt exists, has a SPEC, `p_spec_id` equals it, and its latest state is `RUNNING` or `SUCCEEDED` (outcomes are SPEC-bound; P-11).
  3. For each evidence element *k*: generation *g_k* exists; its **latest history state is FINALIZED** (DRAFT, SUPERSEDED, INVALIDATED and QUARANTINED are rejected: `REJECTED_EVIDENCE_NOT_FINALIZED`); its slot is `OPEN`; the stored `(artifact_key, content_digest)` come from the row, never from the caller.
  4. **SPEC compatibility:** if the slot is `SPEC_BOUND`, `slot.spec_id = p_spec_id` (else `REJECTED_EVIDENCE_SPEC_MISMATCH`); the evidence row stores `spec_binding = 'SPEC_BOUND'` and `spec_id = p_spec_id` (declarative FKs then re-prove it). If the slot is `SPEC_NOT_APPLICABLE`, the kind contract must have `may_be_outcome_evidence = true` (P-27), else `REJECTED_EVIDENCE_KIND`.
  5. **Stage compatibility:** if the slot is stage-bearing, the outcome's `p_inferential_stage` must be non-NULL and equal `slot.inferential_stage` (else `REJECTED_EVIDENCE_STAGE_MISMATCH`); a non-stage-bearing kind is accepted with any stage (P-27).
  6. Insert the outcome and the evidence rows with the immutable `(artifact_generation_id, artifact_key, content_digest)` snapshot; insert the idempotency row `OUTCOME_CREATE`.
  7. **Nothing else.** `record_outcome` never writes to any artifact relation: it does not change a generation's state, does not "promote" evidence, creates no recommendation, no economic evaluation and no approval. Outcome status, review acceptance, economic evaluation and production approval stay separate concepts and separate records. A later quarantine of an evidence generation does not alter the outcome; `outcome_evidence_current_standing` reports the changed standing.
- **R7:** appends a review row; `ACCEPTED` means reviewer acceptance of the outcome record only.

### 7.12 Trusted canonicalizer contract (R37-R04; IB-13)

**The problem.** PostgreSQL stores `canonical_request` as opaque bytes and cannot parse them. Parent identities and content digests are part of that identity (R18 §13.1). The database therefore **cannot prove**, by itself, that the structured parent list stored in `artifact_slot_parent` is the list encoded in the bytes whose SHA-256 became `artifact_key`.

**Contract (a trusted-writer obligation, NOT database-enforced):**

1. A single **trusted canonicalizer** component builds one in-memory *canonical request object* for the artifact request, including its ordered, role-labelled parents `(role, parent_artifact_key, parent_content_digest)`.
2. From that **same object** it derives (a) the canonical bytes and (b) the structured parent array passed to F1 as `p_parents`. It never accepts a separately supplied parent list. The canonical byte encoding and the canonicalization profile are **not selected here**; they are whatever the accepted R18 profile later defines.
3. It computes `artifact_key = digest(bytes)` and passes the bytes and key to F1.

**What the database does verify:** key = digest(bytes); the slot-parent list exists, is ordered/labelled, references real FINALIZED parents at creation, and has the declared count; every generation's parent rows equal the slot-parent rows; a **second** call for the same key must repeat the same bytes **and** the same structured list (F1 step 7), otherwise `IDENTITY_CONFLICT`.

**What it cannot verify:** that the list equals the one inside the bytes when a canonicalizer is *consistently* wrong. Mitigations that do not need the database to parse bytes (all optional, none selected): an independent offline verifier that re-parses stored `canonical_request` bytes with the profile and compares them to `artifact_slot_parent`; a canonicalizer conformance test corpus. Both belong to a later task and are listed as IB-13. **No claim of database-enforced lineage identity is made anywhere in this document.**

### 7.13 F9 — restore barrier functions (CONTRACT ONLY — NOT IMPLEMENTED, IB-10; local audit and gating only)

```
rss.open_restore_barrier(p_external_checkpoint_ref rss.opaque_ref, p_external_selection_ref rss.opaque_ref) RETURNS uuid
rss.record_restore_side_complete(p_restore_operation_id uuid, p_event_kind text, p_evidence_ref rss.opaque_ref) RETURNS rss.op_result
rss.record_reconciliation_item(p_restore_operation_id uuid, p_artifact_generation_id uuid, p_orphan_object_ref rss.opaque_ref, p_outcome text) RETURNS rss.op_result
rss.quarantine_unverified_references(p_restore_operation_id uuid, p_batch_size integer DEFAULT 100) RETURNS rss.op_result
rss.close_restore_barrier(p_restore_operation_id uuid) RETURNS rss.op_result
```

1. **Open** — after the database restore and before any application writer is enabled (procedural control, §6.6). While `barrier_open()` is true, F1, F2, F3, F3R, F7 and `record_outcome` refuse.
2. **Both sides complete** — `DATABASE_RESTORE_COMPLETE` and `ARTIFACT_RESTORE_COMPLETE` must both exist before any quarantine (R20 §6). Quarantine is not allowed after only one side.
3. **Enumerate and compare outside the database**, then `record_reconciliation_item` once per generation and once per orphan object. No transaction spans the reconciler's file reads or any backup.
4. **Quarantine** — in batches (default 100, P-23), each its own short transaction: for every item whose outcome is not `MATCH`, append `→ QUARANTINED` with `restore_operation_id`. It never auto-invalidates, never deletes, never adopts an orphan, never changes a `MATCH` generation. DRAFT and FINALIZED generations without an item are treated as unreconciled and block close.
5. **Close** — only when every generation present at opening has exactly one item and none is unresolved; appends `RECONCILIATION_CLOSED`.

None of these functions reads any journal, selects a checkpoint, or decides recoverability; the external references are opaque strings recorded for audit.

## 8. Transaction boundaries

| Step | Where | PG transaction |
|---|---|---|
| Reserve | F1 | **T1**, short: slot upsert/lock, parents, idempotency lookup, attempt + CREATED + fence + idempotency row. Commit before any file I/O. |
| Start work | F4 | **T2**: CREATED → RUNNING. |
| Compute, write temporary object, fsync, verify, publish with no-replace rename, read back | external | **none open.** (R20 §1/§5; R34 evidence is process-level only; power-loss durability NOT VERIFIED.) |
| Register | F2 | **T3**: generation + parent rows + DRAFT transition. |
| Finalize | F3 | **T4**: fence re-check, FINALIZED transition, attempt SUCCEEDED, one transaction. |
| Reserve replacement | F1R | **EXCLUDED from the initial profile (DL-044); historical description:** **T1R**, short, in this order: slot lock and canonical-byte comparison (step 3; a mismatch is only recorded) → requester validation (step 6) → conditional F5 `IDENTITY_CONFLICT` hold (step 6b; only for a recorded byte mismatch and only after the requester passed) → ROR build and idempotency lookup (step 7) → allow-list / target / current-attempt checks (steps 8–10) → attach to the active replacement attempt or reserve a new one (replacement attempt + CREATED + fence + idempotency row, step 11). Commit before any file I/O. |
| Register under conflict (register-then-hold) | F2 | **T3C**: candidate DRAFT + DRAFT transition + parent rows + incident + `CONFLICT_HOLD_ENTERED` + slot projection + attempt ABORTED, **one** transaction, committed. |
| Replace (supersession) | F3R | **EXCLUDED from the initial profile (DL-044); historical description:** **T4R**: the seven ordered steps of §7.8 in one transaction; all-or-nothing. |
| Close replacement attempt after target loss | F4 | **DEFERRED (P-36; DL-044); historical description:** **T2c**, short: slot lock, attempt lock, fence check, one `→ ABORTED` transition with reason `REPLACEMENT_TARGET_LOST` and `is_current = false`; committed before any ordinary F1 can reserve. |
| Conflict | F5 | **T5**: incident + hold event + projection; **committed** even when the calling path reports the conflict. |
| Release | F6 | **T6**: audited release only. |
| Adopt | F7 | **T7**: after the caller verified the orphan outside any transaction. |
| Record outcome | R6 | **T8**: outcome + evidence rows; no artifact write. |
| Reconcile | F9 | one short transaction per batch; none spans file reads or backups. |
| Backup / restore copy | external | **never inside a PG transaction opened by these functions** (R20 §5; R35). |

No function sleeps, uses session advisory locks, or waits for the caller. `lock_timeout` is recommended (P-24; value not chosen).

### 8.1 Concurrency review (reasoned, NOT RUN)

**R43 note (DL-044).** Rows below that mention a replacement attempt, F1R, F3R, supersession, `REPLACEMENT_TARGET_LOST` or a vanished replacement holder describe the **deferred future-option path** (§1a) and are not initial-profile behavior. Rows about ordinary reuse, finalization, conflict hold and fencing are unchanged.

| Race | Resolution by construction |
|---|---|
| Two callers reserve one key | One slot row; `FOR UPDATE` serializes; the second sees the attempt (F1 step 11) or the finalized generation (step 10). |
| Two attempts believe they hold the fence | `UNIQUE (artifact_key, fence_token)`; F2/F3/F3R compare to `current_fence` under the lock → `STALE_FENCE`. |
| Two finalizes, different digests | F3 decision tree → `CONFLICT_HOLD`; partial unique index is the backstop. |
| Finalize racing a supersession | Both take the slot lock; the second re-reads state; at most one FINALIZED row can ever commit. |
| Finalize racing `open_conflict` | Both take the slot lock; the later sees the hold. |
| Adoption racing finalization of the source's own attempt | F7 requires the source attempt `is_current = false` and a history without FINALIZED, observed under the slot lock and `FOR UPDATE` on the source row; the source's attempt cannot finalize afterwards because it is no longer current: a newer attempt holds a larger fence (issued by F1 step 12), so the old attempt's F3 returns `STALE_FENCE`. |
| Two adopters of one source | Serialized by the slot lock; at most one can finalize; the other stays DRAFT or aborts; **no** uniqueness blocks a later retry (P-20 withdrawn). |
| Outcome recorded while evidence is quarantined | `record_outcome` locks slot then generation and checks the state; a quarantine after commit is reported by the standing view and never rewrites the outcome. |
| Ordinary request during a replacement | F1 step 10 precedes step 11: the ordinary request gets `REUSED_FINALIZED` while the replacement attempt is current; ordinary precedence is unchanged. |
| Two replacement requests | Slot lock; the second attaches (`ATTACHED_REPLACEMENT_ATTEMPT`, requester on the idempotency row only) **only when the target, reason, authority reference and actor reference all equal** the current attempt's immutable intent; if any differs `REJECTED_REPLACEMENT_INTENT_MISMATCH` (no write); an ordinary current attempt gives `REJECTED_ACTIVE_ATTEMPT_NOT_REPLACEMENT`. |
| Replacement request vs a completed replacement | After F3R commits, *O* is SUPERSEDED; a later F1R naming *O* returns `REJECTED_TARGET_NOT_FINALIZED` (a replay with the **same key** by a currently valid requester returns the recorded attempt instead; an invalid requester is rejected first). |
| Replacement vs conflict hold | Every step re-reads `slot_state` under the lock; a hold rejects F1R, F2, F3R for all keys. |
| Stale replacement attempt | Fence compare under lock → `STALE_FENCE`; the finalized *O* is untouched. |
| Failed replacement attempt | F4 FAILED/ABORTED clears `is_current`; *O* stays FINALIZED; a DRAFT *N*, if registered, is an orphan; retry = new F1R with a **new** idempotency key. |
| Replacement key replayed by a nonexistent, terminal or SPEC-mismatched requester | Rejected at F1R step 6 with `REJECTED_SPEC_MISMATCH` and a detail code; no attempt id, no fence, no write (R40-R01). A different valid requester gets the recorded result without any row change. |
| Replacement key replayed with any changed field | The stored ROR bytes differ → `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST`; nothing written (R39-R01). |
| Target lost during replacement (F8 between F1R and F3R) | F3R/F2 reject without writing; the replacement attempt stays current; ordinary F1 and F1R refuse; the fence holder closes it with F4 `ABORTED` (§7.8b); then ordinary F1 may reserve. The closure is idempotent (`ALREADY_TRANSITIONED`). A vanished holder leaves the attempt current (P-19). |
| Restore barrier opened with a writer in flight | Not preventable by the database; handled by the procedural writer-stop step (§6.6); every function checks `barrier_open()` under the slot lock. |

## 9. Privileges and immutability boundaries

### 9.1 Table classes

| Class | Relations | Guard |
|---|---|---|
| **Immutable after insert** | `candidate_cell`, `cell_disposition`, `research_spec`, `research_execution_attempt`, `research_outcome`, `outcome_evidence`, `outcome_review`, `artifact_kind_contract`, `artifact_slot_parent`, `artifact_parent`, `artifact_conflict_incident`, `restore_barrier`, `restore_reconciliation_item`, `idempotency_record`, `cycle_header_amendment` | `deny_mutation` (UPDATE/DELETE/TRUNCATE) |
| **Append-only history** | `cycle_transition`, `research_attempt_transition`, `artifact_attempt_transition`, `artifact_generation_transition`, `artifact_slot_event`, `restore_barrier_event` | `deny_mutation` + `guard_transition_chain` on INSERT |
| **Guarded projection** | `artifact_publication_slot` (`slot_state`, `current_fence`), `artifact_production_attempt` (`is_current` true→false), `artifact_generation` (`generation_state`), `research_cycle` (header columns before the freeze; `header_frozen_at` NULL→value) | projection guard + deferred equality to history; no DELETE/TRUNCATE |

### 9.2 Grants (DECLARATIVE text, untested, IB-14)

```sql
REVOKE ALL ON ALL TABLES    IN SCHEMA rss FROM PUBLIC;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA rss FROM PUBLIC;
GRANT USAGE ON SCHEMA rss TO rss_writer, rss_reader, rss_conflict_operator, rss_restore_operator;
GRANT SELECT ON rss.artifact_conflict_public_summary, rss.cell_current_status TO rss_reader;        -- public views only
GRANT SELECT ON rss.reusable_generation, rss.orphan_draft_generation, rss.artifact_generation_provenance,
                rss.outcome_evidence_current_standing TO rss_writer;                                -- internal views (private references visible)
GRANT EXECUTE ON FUNCTION rss.reserve_artifact_attempt, rss.register_generation, rss.finalize_generation,
     rss.transition_artifact_attempt, rss.open_conflict, rss.adopt_orphan_payload,
     rss.transition_generation, rss.create_cycle, rss.amend_cycle_header, rss.create_cell, rss.dispose_cell,
     rss.create_spec, rss.create_research_attempt, rss.transition_research_attempt, rss.record_outcome,
     rss.record_outcome_review, rss.transition_cycle TO rss_writer;
-- rss.reserve_replacement_attempt and rss.replace_finalized_generation are deliberately NOT granted to any role:
-- initial profile (DL-044): replacement/supersession is not part of the implementation, so these functions are unavailable; P-33 (authorization boundary) is deferred with them.
-- rss.transition_artifact_attempt is granted above for ORDINARY artifact-attempt transitions in the initial profile; that grant is unchanged.
-- (R44) The specific REPLACEMENT_TARGET_LOST closure path of §7.8b is deferred/inactive with P-36 (DL-044) and is not an initial-profile behavior; this grant does not make it one.
-- Terminal-repeat semantics are decided by DL-045; the ordinary F4 result names, reason allow-list (enforced inside F4) and check order are decided by DL-047 to DL-052; this draft is still not approved (section 7.9a).
-- The fence F4 checks is a staleness guard, not an authorization.
GRANT EXECUTE ON FUNCTION rss.release_conflict_hold TO rss_conflict_operator;
GRANT EXECUTE ON FUNCTION rss.open_restore_barrier, rss.record_restore_side_complete, rss.record_reconciliation_item,
     rss.quarantine_unverified_references, rss.close_restore_barrier TO rss_restore_operator;
-- No table-level INSERT/UPDATE/DELETE is granted to any non-owner role.
```

### 9.2a Parameter privilege (R50; DL-053) — separate from the grants above

The `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` of §4 / §7.4a is a bootstrap-superuser, cluster-level parameter ACL. It is **not** part of the §9.2 list, it adds no table, schema or function privilege, and none of the §9.2 statements changed. It is held only by `rss_owner` (never by `PUBLIC` or `rss_writer`), carries no grant option and no `ALTER SYSTEM` right. It does not give `rss_owner` or anyone else a new way to write data: callers still hold no table DML, and writes still pass through the SECURITY DEFINER functions and the guard triggers.

### 9.3 What these boundaries do and do not claim

They keep application code and unprivileged operators from rewriting history. They do **not** protect against a superuser, a table owner, or `ALTER TABLE … DISABLE TRIGGER`; the store is **not tamper-evident** and has no hash chain. Tamper-evidence or an independent audit copy of the history tables is an Owner decision outside this draft. Which actors hold `rss_conflict_operator` and `rss_restore_operator` is Owner-reserved (P-14). `search_path` is pinned in every `SECURITY DEFINER` function and the definer role has no login. The writer-context parameter `rss.writer_ctx` is not a secret and is not part of this boundary (§7.4a item 5).

## 10. Proposed creation order

1. roles; **then, once per applicable cluster and only after `rss_owner` exists, the bootstrap-superuser statement `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;` (DL-053, §7.4a), which must precede the creation of any SECURITY DEFINER writer function by `rss_owner`**; then schema, domains, public-ref function, type `op_result`
2. `artifact_kind_contract`
3. `research_cycle`, `cycle_transition`, `cycle_header_amendment`, `candidate_cell`, `cell_disposition`
4. `research_execution_attempt`, `research_attempt_transition`, `research_spec`; then the three deferred `ALTER TABLE … ADD FOREIGN KEY` of §5.3
5. `artifact_publication_slot`, `artifact_slot_parent`, `artifact_production_attempt`, `artifact_attempt_transition`
6. `artifact_generation`, then the `ALTER` that adds `artifact_production_attempt.replacement_target_generation_id` FK (§6.2), then `artifact_conflict_incident`, `artifact_slot_event`, `artifact_generation_transition`, `artifact_parent`
7. `research_outcome`, `outcome_review`, then `outcome_evidence` (references `artifact_generation` and the slot's two unique keys)
8. `restore_barrier`, `restore_barrier_event`, `restore_reconciliation_item`, then the `ALTER` that adds `artifact_generation_transition.restore_operation_id`
9. `idempotency_record` (its composite FK to `artifact_production_attempt` needs the six-column UNIQUE of §6.2, created in step 5)
10. `barrier_open` and other functions, then views, then triggers (§7.3), then grants

(Every FK that points forward in §§5–6 is added by `ALTER TABLE` in this order; the inline forms in the text are for readability.)

## 11. Provisional choices (every one is a proposal; none is an Owner decision)

Status vs R37: **kept**, **changed**, **withdrawn**, **new**.

| ID | Choice | Status vs R37 | Note |
|---|---|---|---|
| P-01 | Schema `rss`; names | kept | Rename freely before any migration. |
| P-02 | `uuid` keys by `uuidv7()`; order by explicit sequence columns | kept | PostgreSQL 18 provides `uuidv7()`. |
| P-03 | Digests `bytea` + algorithm id; store-level allow-list `sha256` | kept | Does not select the journal digest. |
| P-04 | Canonical bytes opaque; DB compares bytes only | kept | Encoding not selected. |
| P-05 | `READ COMMITTED` + fixed lock order; retryable errors | kept | |
| P-06 | Header freezes at the first `cell_disposition` (R16 §3.1); pre-freeze amendments audited | **changed** | R37's "immutable from creation" is withdrawn as default; the stricter rule is an open workflow choice. |
| P-07 | Cell-disposition and outcome status vocabularies | kept | Not sourced from an accepted text. |
| P-08 | Research purposes and `attempt_no` only for `CONFIRMATION` | kept | |
| P-09 | SPEC `inferential_validity_status` as a label only | kept | |
| P-10 | SPEC canonical bytes bind cycle and source cell | kept | Trusted writer. |
| P-11 | Outcomes require a SPEC; discovery yields CELLs and artifacts | kept | Open. |
| P-12 | Conflict reason codes and release dispositions | kept | R20 does not enumerate them. |
| P-13 | Single idempotency relation; attach-to-active records requester only | kept, clarified | Preserved per R38 §K; never changes computation provenance. |
| P-14 | Separate operator roles | kept | Who holds them is Owner-reserved. |
| P-15 | Append-only scope = the §9.1 tables | kept | |
| P-16 | `verified_at` one-time registration read-back; no verification cache | kept | R20 §12. |
| P-17 | `recovers_generation_id` as one candidate shape of the R20 §6.2 recovery link; mandatory exactly after a restore-QUARANTINED generation, forbidden otherwise | **changed** | Existence of the link is source-backed (R20 §6.2); only the column shape is provisional. R37's "not in R18/R20" was wrong. |
| P-18 | `scope_interval` descriptive only | kept | |
| P-19 | Stalled-attempt lease/takeover | **decided for the initial profile (DL-044)** | OWNER-ACCEPTED 2026-12-25: no automatic lease expiry, takeover or reassignment of a stalled artifact attempt; if the holder disappears, the current fail-closed state is preserved. DL-044 defines **no** override or recovery procedure and none is designed here. Initial-profile decision, not a permanent prohibition. |
| P-20 | One-adopter-per-source unique index | **withdrawn** | Not source-mandated; blocked legitimate retries. |
| P-21 | No `ever_finalized` flag; history is authority | kept | |
| P-22 | Supersession executed as one transaction with the successor's finalize | **changed** | Now F3R with proven ordering (§7.8); F3/F8 contradiction removed. **Inactive in the initial profile (DL-044, P-26): F3R is unavailable.** |
| P-23 | Reconciliation batch size default 100 | kept | |
| P-24 | Recommended `lock_timeout` | kept | Value not chosen. |
| P-25 | Research-lifecycle functions only listed | **closed** | Signatures and contracts in §7.11; bodies are IB-11. |
| P-26 | Replacement/supersession of a finalized artifact | **decided for the initial profile (DL-044)** | OWNER-ACCEPTED 2026-12-25: not part of the initial implementation; F1R/F3R replacement capability unavailable, no grant. Ordinary reuse of an already-finalized matching artifact (R20 §4.1) is unchanged. The earlier proposal (identical-content replacement; reasons `REPRESENTATION_REPLACEMENT`, `STORAGE_REPLACEMENT`) is **historical / future-option material only**. A future change needs concrete need, evidence, independent review and a separate Owner decision. |
| P-26b | Kind contract carries `spec_binding` (`SPEC_BOUND` / `SPEC_NOT_APPLICABLE`) | **new** | Needed to state R37-R02 declaratively. |
| P-27 | Evidence eligibility: kind flag `may_be_outcome_evidence` for SPEC-less kinds; stage rule for stage-bearing kinds | **new** | Provisional. |
| P-28 | Parent list bound to bytes by a trusted canonicalizer; optional offline verifier | **new** | Not database-enforced. |
| P-29 | Different digest for the same `artifact_key` | **decided for the initial profile (DL-044)** | OWNER-ACCEPTED 2026-12-25: remains a conflict on the existing fail-closed conflict-hold path (register-then-hold, §7.6 step 8 → F5); no different-digest recovery replacement is permitted; candidate and prior evidence are both preserved. |
| P-30 | Public incident reference generated by the database (`INC-` + 32 hex) | **new** | Format is a proposal. |
| P-31 | Identity-level parents stored on the slot (`artifact_slot_parent`) | **new** | Adds one relation. |
| P-32 | `cycle_header_amendment` audit relation; freeze via `header_frozen_at` | **new** | Adds one relation. |
| P-33 | Explicit replacement path: separate function F1R, separate idempotency scope `ARTIFACT_REPLACE_RESERVE`, four immutable `replacement_*` columns on the artifact attempt, no grantee | new in R39; operation identity added in R40 | **INACTIVE / DEFERRED with the replacement path (DL-044).** The replacement-only authorization question (who may hold EXECUTE; what the authority/actor references evidence) is not decided and is not asked for the initial profile. The references would be opaque audit data that the database does not verify. Future-option material only. |
| P-34 | Register-then-hold: the conflict candidate is inserted as DRAFT, then the incident; the attempt is ABORTED with `CONFLICT_HOLD_OPENED` | **new in R39** | Preserves append-only evidence; no schema change. |
| P-35 | Replacement-operation identity `replace-op-v1`: database-built, injective six-frame encoding of slot key, target, reason, authority reference and actor reference; stored in the replacement-scope idempotency row with four typed intent columns and a composite FK to the attempt; different-key attach only on equality of all four intent fields, otherwise `REJECTED_REPLACEMENT_INTENT_MISMATCH` | **new in R40** | Proposal. The requester research attempt is deliberately excluded (P-13). Alternatives (caller-supplied canonical bytes; a hash of selected fields) were not adopted because they would let bytes and parameters disagree or hide a field. Frame 3 is the 16-octet network-order `uuid_send` value (R41). **INACTIVE in the initial profile** (exists only for F1R, which is unavailable); not separately decided; future-option material only. Depends on the deferred P-33. |
| P-36 | Closure of a replacement attempt after target loss: explicit F4 `ABORTED` by the fence holder with reason `REPLACEMENT_TARGET_LOST`; F4 terminal-replay rule (`ALREADY_TRANSITIONED`); F1 returns `REJECTED_ACTIVE_REPLACEMENT_ATTEMPT` instead of attaching to a replacement attempt | **new in R40** | Proposal. Chosen over an implicit abort inside a rejection branch so that every rejection stays side-effect free. **DEFERRED / inactive with the replacement path (DL-044); not decided.** The F4 terminal-replay element, as generic F4 behavior, is now decided in semantics for the initial profile by DL-045 (result `REPLAYED_TERMINAL_STATE`, DL-048; order DL-049) and is no longer part of the deferred P-36 set (§1a, matter 1; §7.9a). A vanished holder is the stalled-attempt case: DL-044 (P-19) preserves the fail-closed state and defines no override. |
| P-37 | Requester validation (exists; CREATED/RUNNING; SPEC-compatible) precedes the idempotency lookup in F1R, for every call; `requesting_research_attempt_id` records the first accepted requester of a key; later replay requesters are validated but not recorded; no audit ledger | **new in R41** | Proposal; makes F1R match F1 (step 4 before step 9). A replay by a requester that has become terminal is rejected (availability trade-off: another valid requester may replay). **Remains a PROPOSAL only (DL-044); not promoted to a general rule.** It concerns F1R, which is unavailable in the initial profile, so it is inactive. |

## 12. Unresolved items

### 12.A Implementation blockers (enforcement paths not implemented)

| ID | Blocked item |
|---|---|
| IB-01 | F1 `reserve_artifact_attempt` body |
| IB-02 | F2 `register_generation` body |
| IB-03 | F3 `finalize_generation` body |
| IB-04 | F3R `replace_finalized_generation` body — **not part of the initial profile (DL-044); future-option only** (ordering is specified and reasoned in §7.8; body not written) |
| IB-05 | F4 `transition_artifact_attempt` body |
| IB-06 | F5 `open_conflict`, F6 `release_conflict_hold` bodies |
| IB-07 | R6 `record_outcome` body (eligibility checks specified in §7.11) |
| IB-08 | F7 `adopt_orphan_payload` body (predicates specified in §7.10) |
| IB-09 | F8 `transition_generation` body |
| IB-10 | F9 restore functions' bodies |
| IB-11 | Research-lifecycle writers R1–R8 bodies |
| IB-12 | Deferred completeness checks listed in §7.3 item 6 |
| IB-13 | Trusted canonicalizer and any offline parent-list verifier (external, undesigned) |
| IB-14 | Privilege grants never tested against the actual roles |
| IB-15 | No SQL in this document has been parsed or executed, including the candidate PL/pgSQL |
| IB-16 | F1R `reserve_replacement_attempt` body, F3R body, and the whole replacement path's grant/authorization — **not part of the initial profile (DL-044); deferred with P-33; future-option only** |
| IB-17 | **Not part of the initial profile (DL-044); future-option only.** The database-side ROR builder (`rss.replacement_operation_request`, IMMUTABLE): six frames per §7.5R, frame 3 = `uuid_send(target)` (16 octets, network order, prefix `00 00 00 10`), frames 4–6 = ASCII/UTF-8 octets of the domain-restricted text, frame 1 = the 13 octets of `replace-op-v1`; plus the writer-side guarantee that the typed intent columns equal the fields encoded in the ROR bytes. Body not written; `uuid_send` behavior NOT VERIFIED |
| IB-18 | The §7.4a bootstrap sequence (role, bootstrap-superuser parameter grant, function creation as `rss_owner`) and its two verification queries have not been executed from this text; R49 exercised the grant and function creation only inside its test fixture. NOT VERIFIED |

### 12.B Open or Owner-reserved matters (not decided here)

1. Journal physical format, backend, digest algorithm, canonical encoding, cryptography, retention, RPO/RTO, failure domain: **NOT SELECTED**.
2. Stalled-attempt lease/takeover: **decided for the initial profile by DL-044** (none; fail-closed state preserved). Any override or recovery procedure, or a future lease/takeover extension, is **not defined** and needs concrete need, evidence, independent review and a separate Owner decision.
3. Tamper-evidence or an independent audit copy of history tables.
4. Holders of `rss_conflict_operator` and `rss_restore_operator`; what a documented-exception release needs.
5. Research-purpose and outcome vocabularies; whether pre-SPEC discovery may create outcomes (P-07, P-08, P-11).
6. Whether a stricter-than-R16 header freeze is wanted (P-06).
7. **Replacement/supersession: decided for the initial profile by DL-044 (P-26): not permitted; F1R and F3R unavailable, no grant.** Its reason allow-list and the replacement-only authorization (P-33) are deferred and inactive. A future extension needs concrete need, evidence, independent review and a separate Owner decision.
8. Different-digest recovery replacement (P-29): **decided for the initial profile by DL-044: not permitted; conflict hold preserved.** Exact recovery-link column shape (P-17) remains provisional and unaffected.
9. Per-kind incremental contracts and the relation shape of tombstones, revisions and ordered segment digests (R18 §13.3); this draft represents them only through contract references and role-labelled parent edges, which is **not** a semantic decision.
10. Migration, rollout, version table: no migration plan exists.
11. Production deployment, any database connection, Lab work, test cluster: **NOT AUTHORIZED**. *(R50-C1 clarification, not a new authorization: this is a statement about this draft and the decisions it cites, none of which authorizes any of these. A disposable test cluster in Lab was authorized separately for the bounded, completed task R49 only (CURRENT_STATE §20BY); that authorization was task-specific, does not continue, and does not extend to any other cluster, database connection, Lab work, rollout or Production activity, each of which needs its own scoped task.)*
12. Power-loss durability of publication: **NOT VERIFIED**.
13. **Content re-finalization after target loss (R40, OPEN / NOT SPECIFIED).** A replacement candidate *N* is content-identical to the replaced *O*. If *O* is quarantined or invalidated for a reason that concerns its **content**, nothing in R18, R20 or this draft says whether identical content may later be finalized (F2/F3/F7 apply their unchanged predicates). Not decided here.
14. **Cluster provisioning scope (DL-053).** DL-053 fixes the grant and its order for each cluster on which the Research State Store roles are provisioned. Which clusters are applicable, when they are provisioned, and who holds the bootstrap superuser role are not decided here, and no real cluster or database provisioning is authorized by this draft.

## 13. Traceability matrix

| Relation / constraint / function | Source | Decision |
|---|---|---|
| `research_cycle` fields; freeze at first disposition; amendment audit | R16 §3.1 | DL-032 |
| `cycle_transition`; `candidate_cell`; `cell_disposition`; `cell_current_status` | R16 §3.1, §3.2 | DL-032 |
| `research_spec`: content address, `source_cell_id UNIQUE`, composite FK to PROMOTED CELL | R16 §3.3; R36 §13.4 | DL-040 |
| `research_execution_attempt`: `cycle_id NOT NULL`, nullable SPEC, purpose CHECKs, per-SPEC `attempt_no`, retry, replay | R16 §3.4; R36 §13.1, §13.4 | DL-040 |
| `research_outcome`, `outcome_evidence`, `record_outcome` | R16 §3.5, §4 item 12; R18 §13.1 (stage) | DL-040, DL-034 |
| `artifact_kind_contract` incl. `spec_binding` | R18 §13.1, §13.3 | DL-034 (flag is P-26b) |
| `artifact_publication_slot`, `artifact_slot_parent` | R18 §2.1, §3, §13.1; R20 §3, §4.1, §11.2 | DL-034, DL-036 |
| `artifact_production_attempt` with SPEC FKs, NOT NULL execution parent | R18 §13.2; R36 §13.2 | DL-037, DL-040 |
| `artifact_generation`, one-FINALIZED index, adoption edge, completeness gate | R18 §4, §5, §13.2; R20 §2 | DL-034, DL-036 |
| `artifact_generation_transition`; F3, F3R, F8 | R18 §13.2; R20 §11.1 | DL-034, DL-036 |
| F1R, `ARTIFACT_REPLACE_RESERVE`, `replacement_*` columns, ROR `replace-op-v1` | R20 §4.1 (normal precedence preserved); R18 §8 (idempotency key and request identity), §13.2 (SUPERSEDED terminal) | **none — future-option material only; excluded from the initial profile (DL-044: P-26 decided "not included"; P-33, P-35 deferred)** |
| F4 closure `REPLACEMENT_TARGET_LOST`; F1 refusal to attach to a replacement attempt | R18 §13.2 (attempt states, fencing); R20 §4.1 | **none — P-36 proposal; deferred (DL-044)** |
| Register-then-hold; F5 attempt closure | R20 §3; R18 §5 | DL-036 (P-34 proposal) |
| `artifact_parent` equal to slot parents | R18 §2, §13.1; R36 §13.2 | DL-034, DL-040 |
| `recovers_generation_id`; F2 rule 6 | R20 §6.2 | DL-036 (shape P-17) |
| `artifact_conflict_incident`, `artifact_slot_event`, F5, F6 | R20 §3, §11.2 | DL-036 |
| `idempotency_record` exact shape; F1 precedence | R18 §8; R20 §4.1; R16 §4 item 4 | DL-034, DL-036 |
| F7 adoption predicates | R20 §2.1, §2.2, §11.1 | DL-036 |
| Restore audit relations; F9; quarantine-only | R20 §6, §15 | DL-036; journal authority DL-035, DL-042 (external) |
| Exclusion of journal tables and status projection | R20 §13; R22-R1 | DL-035, DL-037, DL-041, DL-042 |
| Artifact bytes outside PG; opaque locators | R18 §4; R20 §1 | DL-033, DL-038 |
| Public views and generated public reference | R18 §13.4 | DL-034 |
| Bootstrap parameter privilege `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;`, its order and limits (§4, §7.4a, §9.2a, §10) | R49-D01; R49 report §§1, 4, 5, 10; R49 independent review §4 | DL-053 |

## 14. Static review performed (R38 items carried forward; R39 items in §14b; R40 items in §14c; R41 items in §14d; R42 items in §14e; R43 items in §14f; R44 items in §14g; R45 items in §14h; R46 items in §14i; R47 items in §14j; R47-C1 items in §14k; R47-C2 items in §14l; R50 items in §14m; R50-C1 items in §14n)

Performed by reading this draft against R16/R18/R20/R36, DL-032 to DL-042 and the R37 review. No SQL was parsed or run.

- **Supersession vs index (R37-R01):** the seven-step table in §7.8 was traced statement by statement against the partial unique index and the chain guard; the count of FINALIZED rows after each step is 1, 1, 0, 0, 1, 1, 1; no step has two. F3 and F3R no longer contradict each other: F3 only finalizes when no FINALIZED row exists, F3R only replaces.
- **Lineage FKs traced:** attempt→slot (`artifact_key`, `spec_binding`, `spec_id`), attempt→research attempt (`spec_id`), evidence→slot and evidence→outcome (`spec_id`, `spec_binding`), `artifact_parent`→`artifact_slot_parent` (ordinal, role, key, digest), generation self FKs carry `artifact_key` (adoption, recovery), transition successor FK carries `artifact_key`. Each referenced column list has a matching PRIMARY KEY/UNIQUE in this document: slot `(artifact_key, spec_binding)` and `(artifact_key, spec_id)`; research attempt `(research_attempt_id, spec_id)`; outcome `(outcome_id, spec_id)`; generation `(artifact_generation_id, artifact_key)`, `(artifact_generation_id, artifact_key, content_digest)`; slot parent 5-column UNIQUE; incident `(incident_id, artifact_key)`; kind contract 5-column UNIQUE.
- **MATCH SIMPLE reliance:** FKs on nullable `spec_id` are skipped when it is NULL; every such case is paired with a CHECK tying NULL-ness to `spec_binding`, so a SPEC-bound slot cannot be bypassed by a NULL.
- **Idempotency shape:** each scope's CHECK was read for exact non-NULL/NULL columns; the artifact scope forbids attempt and generation together.
- **No claim exceeds its level of detail:** every function without a body is labelled CONTRACT ONLY — NOT IMPLEMENTED with an IB-nn; the candidate PL/pgSQL is labelled NOT PARSED; the canonicalizer binding is labelled a trusted obligation.
- **No journal/recoverability projection, no payloads, no paths or hosts, no access grants** in any relation or view; restore relations carry opaque audit references only.
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity.

## 14b. R39 static review performed (paper review only; SQL NOT RUN)

*(Historical R39 record, carried forward. Where §14c differs — notably the replacement-scope idempotency CHECK and the replay/attach comparison — §14c governs.)*

- **Reachability proof F1 → F2 → F3R (R38-R01).** §7.8a lists every state S0…S4 and S3c with its producer. Checked that: F1 cannot reach S1 (step 10 returns first; F1 has no mode); F1R is the only producer of a current attempt next to a FINALIZED row; F3 refuses replacement attempts and F3R refuses ordinary ones, so neither can finalize the other's DRAFT or strand an attempt; the S3→S4 transition is exactly F3R's precondition set.
- **F3R unique-index check, statement by statement (unchanged from R38).** FINALIZED-row count after steps 1–7 of §7.8: 1, 1, 0, 0, 1, 1, 1; no statement sees two FINALIZED rows; the new `replacement_*` preconditions are read-only and add no write.
- **P-29 incident FK proof (R38-R02).** Constraint: `artifact_conflict_incident (observed_generation_id, artifact_key)` and `(reference_generation_id, artifact_key)` → `artifact_generation (artifact_generation_id, artifact_key)`, both immediate row checks, plus `CHECK (reason_code <> 'CONTENT_DIGEST_MISMATCH' OR both ids NOT NULL)`. Order in §7.6 step 8: (1) INSERT candidate generation *N* with `artifact_key` = slot key; (2) INSERT its DRAFT transition and parent rows; (3) F5 INSERT incident with observed = *N* (exists, same key) and reference = *q* or *O* (exist, same slot — checked by the composite FK); (4) INSERT `CONFLICT_HOLD_ENTERED` (its FK `(incident_id, artifact_key)` is satisfied by step 3); (5) UPDATE slot projection; (6) INSERT attempt `ABORTED` transition, UPDATE `is_current = false`. At COMMIT the deferred equality triggers hold: generation projection = `DRAFT` = last transition; slot projection `CONFLICT_HOLD` = last event; `is_current = false` = latest state `ABORTED`. No FK or CHECK is violated at any statement. `IDENTITY_CONFLICT` incidents carry NULL ids and satisfy the CHECK.
- **Idempotency shape re-read.** `ARTIFACT_RESERVE`: kinds {NEW_ATTEMPT, ATTACHED_ACTIVE_ATTEMPT} ⇒ attempt non-NULL, generation NULL; {REUSED_FINALIZED_GENERATION} ⇒ generation non-NULL, attempt NULL. `ARTIFACT_REPLACE_RESERVE`: kinds {NEW_REPLACEMENT_ATTEMPT, ATTACHED_REPLACEMENT_ATTEMPT} ⇒ attempt non-NULL, generation NULL; the other-scope CHECK forbids a replacement kind under any other scope and an ordinary kind under the replacement scope. Non-artifact scopes unchanged (R38).
- **Signatures re-read.** F1 (no mode), F1R (8 params), F2 (unchanged signature; behavior steps 6–9), F3 (unchanged), F3R (`p_reason` removed, three params), F5 (+`p_close_artifact_attempt_id`), F7 (new incident predicate). Grants block updated: F1R and F3R granted to no role.
- **Lock order re-read.** F1R: slot → requester attempt (read) → target generation. F2 conflict branch: slot → attempt → (insert candidate) → incident. F3R: slot → *O*, *N* ascending id. All consistent with slot → attempt → generations ascending → barrier.
- **Trigger attachments re-read (§7.3).** `check_slot_state` is attached to `artifact_slot_event` (AFTER INSERT) and `artifact_publication_slot` (AFTER INSERT OR UPDATE); both have typed `artifact_key`. `check_generation_projection` is attached to `artifact_generation_transition` and `artifact_generation`; both have typed `artifact_generation_id`. `check_attempt_current_flag` is attached to `artifact_attempt_transition` and `artifact_production_attempt`; both have typed `artifact_attempt_id`. The immutable-trigger list is unchanged (the new attempt columns are immutable through the existing projection guard, which allows only `is_current` true→false).
- **New FK order.** `artifact_production_attempt.replacement_target_generation_id` references `artifact_generation`, which references the attempt; the FK is added by `ALTER` after both exist (§6.2, §10).
- **No claim exceeds its level of detail:** F1R, F3R and all other writers are CONTRACT ONLY — NOT IMPLEMENTED (IB-01…IB-16); candidate PL/pgSQL is NOT PARSED.
- **No journal/recoverability projection, payloads, paths, hosts or access grants** were added; the replacement columns hold only opaque references and allow-listed codes.
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity.

## 14c. R40 static review performed (paper review only; SQL NOT RUN)

*(Historical R40 record, carried forward. Where §14d differs — notably the order of requester validation and replay in F1R — §14d governs.)*

- **Field-by-field replacement identity trace (R39-R01).** §7.5R.1 follows each F1R input through the ROR frame, the idempotency columns, the attempt columns, the same-key replay comparison and the different-key attach comparison. Result: every semantic input (slot key, target, reason, authority reference, actor reference) is covered at all four points; the only excluded caller input is the requester research attempt, with the reason stated. Injectivity checked by construction: fixed frame count (six) plus length prefixes means two different field tuples cannot yield the same bytes; the version constant occupies frame 1. Slot identity is verified separately (step 3) against the slot's stored bytes, and the slot bytes are not copied into the idempotency row.
- **Replay and attach cases traced.** Same key, identical fields → recorded result. Same key, changed reason / authority / actor / target / slot → `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST`. Different key, identical intent, active replacement attempt → attach with a row whose four typed columns equal the attempt's (the composite FK would reject any other row). Different key, any intent field different → `REJECTED_REPLACEMENT_INTENT_MISMATCH`, no row. Different key, ordinary attempt current → `REJECTED_ACTIVE_ATTEMPT_NOT_REPLACEMENT`. P-13 (requester only on the row) and DL-040 (one research parent, attempt row untouched on attach) preserved.
- **New FK shape.** `idempotency_record (artifact_attempt_id, artifact_key, four intent columns)` → `artifact_production_attempt` needs a UNIQUE over exactly those six columns, added in §6.2 (`UNIQUE (artifact_attempt_id, artifact_key, replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref)`); column types are the same domains on both sides. MATCH SIMPLE skips the FK whenever one referencing column is NULL: true for every non-replacement scope (CHECK forces the four NULL) and never true for the replacement scope (CHECK forces the four NOT NULL). Creation order: the attempt table (step 5) precedes `idempotency_record` (step 9).
- **Three-valued CHECK re-read (R39-R02).** A CHECK passes when its expression is TRUE **or NULL**; only FALSE rejects. Every CHECK of §§5–6 was read for each nullable operand:
  - *Idempotency `ARTIFACT_REPLACE_RESERVE` (after fix).* `artifact_result_kind` NULL: the explicit `IS NOT NULL` conjunct is FALSE → rejected. Kind outside the pair, including `REUSED_FINALIZED_GENERATION`: `COALESCE(IN, false)` is FALSE → rejected. Attempt NULL, generation non-NULL, any of the five other result columns non-NULL, fewer than four intent columns: the corresponding conjunct is FALSE (all are `IS [NOT] NULL` or `num_nonnulls` tests, which are never NULL) → rejected. All conjuncts TRUE only for the intended shape. R39's version lacked the `IS NOT NULL` conjunct, so with a NULL kind every other conjunct TRUE gave NULL, which passes.
  - *`ARTIFACT_RESERVE`.* Already led with `artifact_result_kind IS NOT NULL`, so a NULL kind is FALSE; the nested `IN` is then evaluated on a non-NULL value. Unchanged and correct.
  - *Other-scope kind CHECK.* For the replacement scope it is TRUE by its first disjunct; for others NULL kind is TRUE (allowed only where the scope CHECK permits NULL) and a non-NULL kind goes through `COALESCE(IN, false)`. New CHECK: replacement intent columns must be all-NULL outside the replacement scope.
  - *Non-artifact scopes (cycle, cell, SPEC, research attempt, outcome).* Each is `scope <> X OR (key IS NOT NULL AND num_nonnulls(…) = 0)`; `scope` is NOT NULL and the inner tests are never NULL → always TRUE or FALSE.
  - *`artifact_generation` completeness CHECK (R40-N01).* `COMPOSED` with a NULL `seam_reconciliation_result` made `result = 'RECONCILED'` NULL and the whole expression NULL (passes). Fixed with `IS NOT DISTINCT FROM`. The sibling CHECK `(completeness_class = 'COMPOSED') = (seam_policy_version IS NOT NULL AND seam_reconciliation_result IS NOT NULL)` already rejected that shape, which is why the flaw was masked.
  - *Other CHECKs.* `(transition_seq = 1) = (from_state IS NULL)`, `(spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)`, `to_state NOT IN (…) OR reason_code IS NOT NULL`, `(to_state = 'SUPERSEDED') = (successor_generation_id IS NOT NULL)`, the conflict-event release shape, `num_nonnulls(…) IN (0, 4)`: every comparison involves a NOT NULL column or an `IS [NOT] NULL` test, so each yields TRUE or FALSE. `IS DISTINCT FROM` checks are NULL-safe by definition. CHECKs on deliberately nullable columns (`seam_reconciliation_result IN (…)`, `resolution_disposition IN (…)`, `attempt_no >= 1`, jsonb object tests written with `IS NULL OR`) rely on NULL passing **on purpose**, and each is paired with a shape CHECK that decides when the column must be non-NULL. No other defect was found.
- **Catalogue, heading and grant reconciliation (R39-R03).** F1R and F3R: §7.0 ("not grantable until P-26 and its authorization are decided"), §7.4 catalogue ("no grant until P-26 is decided; grantee Owner-reserved (P-33)"), the F1R and F3R headings ("no grantee"), the §9.2 grant block (neither function appears in any GRANT) and P-33 all say the same. `rss_writer` is granted F4, F2, F3, F5, F7, F8 and F1 but neither F1R nor F3R.
- **Target-loss trace (R39-R04).** F8 `O → QUARANTINED/INVALIDATED` (commits, touches no attempt) → F3R/F2 reject with no write (S3x; A₂ still current) → ordinary F1: step 10 no FINALIZED, step 11 finds a replacement attempt → `REJECTED_ACTIVE_REPLACEMENT_ATTEMPT`, no write → fence holder calls F4 `ABORTED` / `REPLACEMENT_TARGET_LOST` (attempt transition + `is_current = false`, one transaction) → S5 → ordinary F1 step 12 creates A₃ with the next fence → S6. Checked against the existing guards: the chain guard allows `RUNNING → ABORTED` and `CREATED → ABORTED` and requires a reason (CHECK `to_state NOT IN ('FAILED','ABORTED') OR reason_code IS NOT NULL`); the deferred `is_current = false ⇔ terminal` check holds; the one-current-attempt partial unique index is satisfied after the closure and before A₃ is inserted; *N* is not modified by any step, so its projection equals its history. F4 replay returns `ALREADY_TRANSITIONED` before the edge check, so a repeated closure never raises on the terminal-state chain guard.
- **Preserved invariants.** R20 §4.1: ordinary F1 step 10 still returns `REUSED_FINALIZED`; F1 has no mode; F3 still refuses replacement attempts. DL-040: one research-execution parent per attempt, attach never rewrites the attempt. The F3R seven-step table and its FINALIZED-row counts (1, 1, 0, 0, 1, 1, 1) are unchanged, as is the one-FINALIZED partial unique index. Append-only: no function in this draft deletes or rewrites a history row; the closure adds one transition.
- **No claim exceeds its level of detail:** F1R, F3R, the ROR builder and all other writers are CONTRACT ONLY — NOT IMPLEMENTED (IB-01…IB-17); the candidate PL/pgSQL remains NOT PARSED; opaque authority/actor references are stated not to prove authorization.
- **No journal/recoverability projection, payloads, paths, hosts or access grants** were added; the new columns hold opaque references, an allow-listed code and a generation id.
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity.

## 14d. R41 static review performed (paper review only; SQL NOT RUN)

- **Ordering trace (R40-R01).** F1R now runs: P0 → key digest → slot lock and slot identity → hold check → intent completeness → **requester validation** → ROR build and idempotency lookup → allow-list → target check → current-attempt attach comparison → new attempt. Every path that can return an `artifact_attempt_id` or `fence_token` (replay at step 7, attach at step 10, new attempt at step 11) is after step 6; every earlier return (steps 1–5) returns no attempt or fence. The eleven cases of §7.5R.2 were traced in the task's order; for each the table states the decisive step, whether an attempt/fence is returned and whether any idempotency row changes. No case rewrites an existing row; the only writes are the new row of case 1 and the new row of case 8.
- **Requester excluded from identity, validated always.** The ROR field set is unchanged (still six frames); the requester is not in it, so a valid different requester and a first requester share one ROR, one row and one recorded result. Eligibility is a separate precondition applied before the lookup, so exclusion cannot be used to bypass it. Comparison with F1: F1 step 4 (requester rule, every requester) precedes F1 step 9 (replay); F1R step 6 now precedes F1R step 7, so one rule applies to both functions.
- **Terminal original requester.** Rejected on replay (same as F1). Consequence stated openly: the original requester cannot retrieve the recorded attempt itself once terminal; any currently valid requester can, because the ROR is identical and the fence is a staleness guard, not an authorization. No source requires a different behavior, so none was invented.
- **First-requester audit semantics.** `requesting_research_attempt_id` = the requester accepted when that idempotency row was written. Later same-key replays by the same or another valid requester are validated, receive the recorded result and are not recorded; a different-key attach creates its own row with its own first requester. No ledger, table, column or log was added.
- **Replay after completion.** After F3R commits and *O* is SUPERSEDED, a currently valid requester's same-key replay returns at step 7, before the target check of step 9, so the recorded A₂ is still returned; a new key hits step 9 and gets `REJECTED_TARGET_NOT_FINALIZED`.
- **Identity-conflict write deferred (consequence of the reorder).** In R40 the slot byte mismatch ran F5 at step 3, i.e. before any requester validation, so a caller with an invalid requester could have opened a `CONFLICT_HOLD`. The comparison stays at step 3 but its write moved to step 6b, after the requester rule; a hold already active (step 4) returns no attempt, no fence and writes nothing before the requester is checked. A nonexistent slot returns `REJECTED_NO_SUCH_SLOT` without writing (the R40 text left that case unstated).
- **Lock order and transaction.** No lock was added or moved: the requester read has no row lock and follows the slot lock; the only lock after it is the target generation (step 9). The single transaction T1R is unchanged. The requester state is a point-in-time read under the same isolation assumption as F1.
- **UUID serialization (R40-R02).** The mapping is defined on the 128-bit `uuid` value: RFC network order, 32 hex digits read as 16 bytes, builder primitive `uuid_send`, cross-check by hex decode of the hyphen-free text; spellings, locale, `client_encoding` and `DateStyle` cannot change it. §7.5R.3 traces an invented UUID to its 20-octet frame by hand. Field trace and IB-17 updated; frame count/order/prefix/version/slot-key frame unchanged. `uuid_send` volatility and output length are NOT VERIFIED (no server).
- **R40 corrections intact.** Re-read: replacement idempotency columns, six-column UNIQUE and composite FK (§6.2, §6.7) unchanged; NULL-safe CHECKs unchanged; F1R and F3R still absent from every GRANT and marked "no grant until P-26 is decided; grantee Owner-reserved (P-33)" in §7.0, §7.4, headings and §9.2; F1 step 11 still refuses an ordinary caller on an active replacement attempt; §7.8b closure sequence unchanged; F4 replay rule unchanged. R20 §4.1, DL-040 and the one-FINALIZED index untouched.
- **No claim exceeds its level of detail:** all writers and the ROR builder are CONTRACT ONLY — NOT IMPLEMENTED (IB-01…IB-17); candidate PL/pgSQL NOT PARSED; opaque authority/actor references do not prove authorization.
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity.

## 14e. R42 static review performed (paper review only; SQL NOT RUN)

- **Scope.** Two summary sentences were corrected (§7.0 F5 caller list; §8 T1R row). §7.5R, §7.5R.2, §7.5R.3, §14d and every other normative text are byte-identical to R41 apart from the header, the new §0, the renamed change-map headings and the §14 heading.
- **Consistency search.** Every line of this draft that names an F1R step, an F1R order or T1R was listed and classified. Current and correct: §0 (R42 map), §0b R41 map rows, §6.2/§7.0 pointers to §7.5R, §7.5R steps 3, 5, 6, 6b, 7, 9, 11 and the lock-order paragraph, §7.5R.2 matrix, §7.8a rows (S1 at step 11; step 9 target check; replay at step 7; invalid requester at step 6), the F5 bullet (F1R step 6b), the §8 T1R row, §8.1 row (F1R step 6), P-37, §14d. Historical, not rewritten: §0c (R40 map, including the R40-era step numbers), §14c (R40 review, marked historical with a pointer to §14d), §14b (R39 record). No current text describes the pre-R41 order.
- **Unchanged.** The F1R algorithm, schema, grants (F1R and F3R granted to no role), locks, transaction boundaries, accepted decisions and all Owner-reserved matters (P-19, P-26, P-29, P-33, P-36; P-37 remains a proposal).
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity. `uuid_send` behavior remains NOT VERIFIED.


## 14f. R43 static review performed (paper review only; SQL NOT RUN)

- **Scope.** Documentation/design alignment with DL-044 only. No schema, function algorithm, grant, lock, transaction boundary or accepted decision was changed. The F1R algorithm (§7.5R body), F3R (§7.8 body), §7.8a and §7.8b bodies are carried forward from R42 with only heading and banner changes.
- **Consistency search.** Every line of the complete draft containing P-19, P-26, P-29, P-33, P-35, P-36, P-37, F1R, F3R, replacement, supersession, takeover, lease, "undecided", "unresolved", "OWNER DECISION REQUIRED" or "not grantable until" was listed and classified:
  - *Current and aligned:* header, §0, §1 (DL-044 row), §1a, §6.2 and §6.7 notes, §7.0, §7.2 note, §7.4, §7.5 steps 10–11 and closing note, §7.6 step 8 conflict branch, §7.9 F8 note, §8 rows and §8.1 note, §9.2 comments, §11 (P-19, P-22, P-26, P-29, P-33, P-35, P-36, P-37), §12.A (IB-04, IB-16, IB-17), §12.B (items 2, 7, 8), §13 rows.
  - *Banner-labelled, algorithm unchanged:* §7.5R, §7.8, §7.8a, §7.8b.
  - *Inert declarative/candidate text, covered by §1a:* `replacement_*` columns, the replacement idempotency scope and its CHECKs/FK, the replacement-attempt branches in F1 step 11, F2 steps 6 and 8 and F3 step 2, the `FINALIZED → SUPERSEDED` edge and trigger text, the barrier list naming F3R.
  - *Historical, not rewritten:* §0a to §0e and §14 to §14e (R42 to R38 records).
  - *Not affected by DL-044 and unchanged:* P-26b (`spec_binding`), P-17 recovery link and F2 step 7, §12.B item 13 (content re-finalization), P-14 and the other Owner-reserved items.
- **Preserved explicitly:** ordinary R20 §4.1 reuse (F1 step 10); same-key/different-digest conflict hold and register-then-hold (F2 step 8 → F5, §6.4); append-only history, identity/digest checks, fencing and the R20 physical rules.
- **No new mechanism.** No recovery, override, manual takeover, lease, retry, replacement, authorization or cleanup mechanism was designed (DL-044 defines none).
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity. `uuid_send` behavior remains NOT VERIFIED.


## 14g. R44 static review performed (paper review only; SQL NOT RUN)

> **R45 note.** The classification of the §7.9 F4 bullet as "current and consistent" in the consistency-search bullet below was **not correct** (R44-R01); see §14h. The rest of §14g is preserved as the R44 record.

- **Scope.** Two clarifications only: the §9.2 F4 grant comment and the §7.0 aggregate writer row. Every other line of the draft is identical to R43 except the header, the new §0, the renamed R43 change-map heading (now §0f), the read-first sentence and the §14 heading.
- **Consistency search.** Every line naming `transition_artifact_attempt`, `REPLACEMENT_TARGET_LOST`, "closure path", "terminal replay", IB-01 to IB-10, F1R or F3R was listed and classified. Current and consistent: §0, §0a, §1a item 1, §7.0 (aggregate row and the two dedicated rows), §7.4 catalogue, §7.9 F4 bullet, §8 T2c row, §9.2, §11 (P-36), §12.A. Excluded and banner-labelled: §7.5R, §7.8, §7.8a, §7.8b. Historical, not rewritten: §0b to §0f, §14 to §14f.
- **Unchanged.** The F4 grant to `rss_writer`, the F4 check order including its terminal-replay element, all function algorithms, schema, grants for every other function, locks, transaction boundaries and every accepted decision.
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity. `uuid_send` behavior remains NOT VERIFIED.


## 14h. R45 static review performed (paper review only; SQL NOT RUN)

> **R46 note.** The consistency-search statement below that the F4 references were current and consistent after R45 was **not correct** (R45-R01): step (4) still read as a rejection for the terminal-repeat case that step (3) leaves NOT DECIDED. See §14i. The rest of §14h is preserved as the R45 record.

- **Scope.** One clarification: the §7.9 F4 bullet (check-order step (3) labelled, the `REPLACEMENT_TARGET_LOST` sentence moved into a boundary note) plus the §1a item 1 cross-reference, the §14 heading, the one-line §14g cross-reference, the new §0, the relabelled R44 map (§0g), the header and the read-first sentence. Every other line is identical to R44.
- **Residual issue found by R44-R01 and now recorded precisely.** §14g classified the §7.9 F4 bullet as current and consistent. It was not: the bullet stated the P-36 terminal-replay step as an F4 rule and `REPLACEMENT_TARGET_LOST` as an allow-listed reason, while §1a item 1 and §9.2 said otherwise. The distinction now stated in §7.9: ordinary F4 contract (unchanged) versus P-36-specific elements (step (3) NOT DECIDED; the reason and the replacement closure deferred/inactive).
- **Consistency search.** Every line naming `terminal replay`, `ALREADY_TRANSITIONED`, `REPLACEMENT_TARGET_LOST`, `transition_artifact_attempt`, "allow-listed" or "closure" was listed and classified. Current and consistent after R45: §0, §1a item 1, §7.4 catalogue, §7.9 F4 bullet and boundary note, §8 (T2 row and the deferred T2c row), §8.1 note, §9.2 comment and `GRANT`, §11 (P-36), §12.A (IB-05). Excluded and banner-labelled, text unchanged: §7.5R, §7.8, §7.8a, §7.8b (its own terminal-replay idempotency sentence belongs to the excluded closure). Historical, not rewritten: §0a to §0g, §14 to §14g.
- **Unchanged.** The F4 `GRANT` to `rss_writer` (byte-for-byte), the ordinary F4 transitions, every algorithm, schema object, lock, transaction boundary and accepted decision.
- **Residual and open.** What an F4 call does when the latest state already equals the requested state; any F4 rejection behavior; any ordinary reason allow-list. None is decided here.
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity. `uuid_send` behavior remains NOT VERIFIED.


## 14i. R46 static review performed (paper review only; SQL NOT RUN)

> **R47 note.** The "Residual and open" bullet below, which lists the terminal-repeat behavior as NOT DECIDED, is the R46 record. DL-045 (2026-12-25) has since decided the semantics; the remaining open matters are in §7.9a G and §14j.

- **Scope.** One clarification: the §7.9 F4 bullet (a scoping annotation on step (4) and boundary notes (d) and (e)) plus the §1a item 1 cross-reference, the §14 heading, the one-line §14h cross-reference, the new §0, the relabelled R45 map (§0h), the header and the read-first sentence. Every other line is identical to R45.
- **Residual issue found by R45-R01, recorded precisely.** §14h and the R45 boundary note said the repeat-call case had no selected result, but the unchanged step (4) read literally returned `REJECTED_ILLEGAL_EDGE` for a call on an already-terminal attempt whose requested state equals its latest state whenever step (3) is not adopted. Now: step (4) is scoped and expressly does not settle that case; no result is selected; an Owner decision is stated to be required.
- **Complete list of current F4 references (every line naming F4, `transition_artifact_attempt`, `REJECTED_ILLEGAL_EDGE`, `ALREADY_TRANSITIONED` or terminal replay), classified:**
  - *Current initial-profile contract or summaries, consistent after R46:* §0 and §0h/§0g change maps (their "Not decided" paragraphs); §1a item 1; §7.0 aggregate writer row; §7.4 catalogue row; §7.9 F4 bullet with notes (a) to (e); §8 T2 row ("Start work"); §9.2 `GRANT` and its three comment lines; §11 P-36 row; §12.A IB-05; the P-36 row of the traceability table.
  - *Replacement-path text, excluded and banner-labelled, unchanged:* §7.8a (states S2, S5 and reachability rows naming F4), §7.8b (closure procedure, its F4 step, its repeat-call idempotency sentence and "other permanent precondition failures"), §8 deferred T2c row and transaction-boundary list, §8.1 rows naming F4 `FAILED/ABORTED`.
  - *Mentions inside excluded replacement-path text that define no F4 behavior:* the F1 step 11 sentence (closure of a replacement attempt through F4, §7.8b, in target-loss state S3x) and the replay-matrix row stating that F2/F3R/F4 on a non-current attempt are refused by the fence/state rules.
  - *Historical, not rewritten:* §0a to §0f change maps (R42 to R38 and R43) and §14 to §14h.
- **Unchanged.** Every `GRANT EXECUTE` line (compared with R45), the ordinary F4 transitions, every algorithm, schema object, lock, transaction boundary, state edge and accepted decision.
- **Residual and open.** The terminal-repeat behavior (including the role of the recorded reason), any general F4 rejection policy and any ordinary F4 reason allow-list are NOT DECIDED; an Owner decision is required before F4 implementation.
- `NOT RUN`: syntax check, `psql`, any server, tests, concurrency or performance runs, any Lab or Production activity. `uuid_send` behavior remains NOT VERIFIED.


## 14j. R47 static review performed (paper review only; SQL NOT RUN)

> **R47-C2 note.** This is a historical record. Every Owner choice it lists as open (O-1, O-2, O-3, O-5, O-6, O-7) was decided by DL-047 to DL-052 and is superseded by §0 and §7.9a; O-4 remains withdrawn.

> **R47-C1 note.** This is the R47 record. Its statements on `SUCCEEDED` as a repeat target (O-4) and its "O-1 to O-7" residual are superseded by §14k: open choices are O-1, O-2, O-3, O-5, O-6, O-7.

- **Scope.** The new §7.9a; the §7.9 F4 bullet and notes (b), (d), (e) brought in line with DL-045; the §1a item 1, §9.2 comment and §11 P-36 row wording; the §14 heading; one note at the top of §14i; the new §0 and the relabelled R46 map (§0i); the header and read-first sentence. Every other line is identical to R46.
- **Source tracing.** Searched the repository for `transition_artifact_attempt`, `rss.op_result` and the attempt table names in source files: **no implemented caller, wrapper, producer or consumer exists**; all F4 references are design text. No caller is claimed. Reason producers found in design text are listed in §7.9a B.
- **Consistency of results.** The nine proposed results (R1 to R9) were checked against the ordered table in §7.9a D and the 20-row matrix in §7.9a F: each scenario resolves to exactly one result at the first failing step, and R4/R5 are the only results that read the recorded reason.
- **DL-045 reconciliation.** Exact terminal state + exact reason = replay (no write); same terminal state, different reason = reject, no write; different terminal target = illegal edge; all after the fence check (D-3). The success token is not prescribed. Three corollaries are surfaced for the Owner instead of decided: replay-before-allow-list (O-3), `SUCCEEDED` as a repeat target (O-4), `NULL` reason on a repeat (E.5).
- **Separation checks.** F5's `CONFLICT_HOLD_OPENED` write takes no fence token and is not a caller-supplied F4 reason; F3/F3R and F1 write no reason; `REPLACEMENT_TARGET_LOST` is excluded and not stored in the initial profile.
- **Unchanged (checked).** Every `GRANT` / `REVOKE` statement (compared with R46), the ordinary F4 edges, all algorithms, schema objects, locks, transaction boundaries and accepted decisions.
- **Residual and open.** O-1 to O-7 (§7.9a G). The draft is PROPOSED — NOT APPROVED; NOT EXECUTED.
- `NOT RUN`: SQL parsing or execution, `psql`, any server, tests, any Lab, database or Production activity; no external retrieval.


## 14k. R47-C1 static review performed (paper review only; SQL NOT RUN)

> **R47-C2 note.** This is a historical record. Every Owner choice it lists as open (O-1, O-2, O-3, O-5, O-6, O-7) was decided by DL-047 to DL-052 and is superseded by §0 and §7.9a; O-4 remains withdrawn.

- **Scope.** §0 (R47-C1 change map) and the relabelled R47 map (§0j); the header and read-first sentence; the §7.9 notes (d) and (e) and the step (4) annotation; in §7.9a: item B.1 and the new B.R search record, rows R4, R5, R6, the unambiguity argument, D-2, D-4, D-5 and the new D-2 analysis, E.5, matrix rows 11, 11a, 11b, and G rows O-2 (one phrase), O-3 and O-4. Every other line is identical to the R47 draft.
- **R47-R01.** DL-045's exact predicate (after the normal fence checks: same terminal state and exactly equal recorded reason = replay, no write; same terminal state and different reason = mismatch, no write; different terminal target = illegal transition) is applied to `SUCCEEDED`, `FAILED` and `ABORTED`. For `SUCCEEDED` the recorded reason is NULL (F3 writes none; the table CHECK requires a reason only for `FAILED` / `ABORTED`). F4's first-write edge set is unchanged and `RUNNING → SUCCEEDED` is not added. The replay-success token is not prescribed. O-4 is withdrawn because no contradiction in the accepted DL-045 wording was found.
- **R47-R02.** The attempt→slot reference (`artifact_key`) is NOT NULL, a foreign key, and immutable under the draft's CANDIDATE guard (NOT PARSED, NOT EXECUTED); the lookup/lock/re-read/revalidate sequence preserves the fixed lock order slot → attempt; the same lookup gap in F2 and F3 is recorded, not changed.
- **R47-R03.** B.R preserves the exact commands, the searched commit, the file classes, limitations and observed counts (0 executable-class matches in 300 tracked non-Markdown files; 23 Markdown design/task/report/review/state files).
- **R47-R04.** Handled in the R47-C1 Channel B report, not in policy text.
- **Consistency re-check.** Every row of the R47 taxonomy, check-order table, matrix and §G that mentions terminal repeat, `SUCCEEDED` or O-4 was re-read; the matrix now has 22 rows (1 to 20, 11a, 11b) and each resolves to exactly one result at the first failing step. F5's `CONFLICT_HOLD_OPENED` is still outside the caller allow-list and inside the stored set; `REPLACEMENT_TARGET_LOST` is still excluded and unstored.
- **Unchanged (checked).** Every `GRANT` / `REVOKE` statement (compared with the R47 draft), the ordinary F4 edges, all algorithms, schema objects, locks, transaction boundaries and accepted decisions.
- **Residual and open.** O-1, O-2, O-3, O-5, O-6, O-7 (§7.9a G). The draft is PROPOSED — NOT APPROVED; NOT EXECUTED.
- `NOT RUN`: SQL parsing or execution, `psql`, any server, tests, any Lab, database or Production activity; no external retrieval.


## 14l. R47-C2 static review performed (paper review only; SQL NOT RUN)

- **Scope.** The new §0 and the relabelled R47-C1 map (§0k); notes at the top of §0j, §0k, §14j and §14k; the header and read-first sentence; §1a item 1; the §7.9 F4 bullet and notes (b), (c), (e); §7.9a status paragraph, C (names and rows R1 to R9), D-4, D-6, D-7, E.2, E.3, E.5, matrix rows 9, 16, 17, 18 and new rows 15a and 18a, §G, §H, the B.R carry-forward note; the §9.2 comment; the §11 P-36 row; the §14 heading; this section. Every other line is identical to R47-C1.
- **Decision reconciliation.** DL-047 to DL-052 were read from `DECISION_LOG.md` and compared with the incorporated text: reason values and pairing (DL-047); the nine result names, with R4 and R9 distinct (DL-048); replay-first order, SUCCEEDED with NULL and exact repeats of `CONFLICT_HOLD_OPENED` included, not caller-valid for a new transition (DL-049); `CREATED→RUNNING` rejected with R8 in `CONFLICT_HOLD`, closing edges permitted, release via F6 (DL-050); function-internal enforcement, no reference table, no storage CHECK (DL-051); `CREATED→RUNNING` requires NULL, non-NULL is R7 (DL-052).
- **Ordered flow.** D-1 R1; D-2 R2; D-3 R3; D-4 R4/R5; D-5 R6; D-6 R7; D-7 R8; D-8 R3 (defensive); D-9 R9 — unchanged from R47-C1; consistent with the order demanded by the task: fence/authority, DL-045 branch, edge validation, reason validation (NULL-only `CREATED→RUNNING`), Conflict Hold check, write. Two consequences of this order are recorded as matrix rows, not as new policy: 15a and 18a. One further observation (not a decision): after a `CREATED→RUNNING` is applied, a repeat of the same call is not a terminal repeat and resolves to R6 under D-5; this was already the behavior of the unchanged edge set (matrix row 13) and is stated in the R9 row.
- **Unchanged (checked).** Every `GRANT` / `REVOKE` statement, the ordinary F4 first-write edge set, the D-2 resolve/lock sequence, F5 internal write, F3 and F1 internal writes, the exclusion of `REPLACEMENT_TARGET_LOST` and the DEFERRED / inactive status of P-36, the withdrawal of O-4, the CANDIDATE guard limitation (NOT PARSED, NOT EXECUTED). The B.R search record is carried forward and was not re-run.
- **Residual.** No Owner-reserved choice from O-1 to O-7 remains in the current text. The draft remains PROPOSED — NOT APPROVED; NOT EXECUTED; independent review and any further required approval are pending.
- `NOT RUN`: SQL parsing, linting or execution, `psql`, any server, tests, any Lab, database, runtime, guarded-data or Production activity; no external retrieval.

## 14m. R50 static review performed (paper review only; SQL NOT RUN)

- **Scope.** The header and the new read-first paragraph; the new §0 and the relabelled R47-C2 map (§0m); the DL-053 row in §1; the statement and comment lines added to the §4 preamble; one sentence in §7.4; the new §7.4a; the new §9.2a and one added sentence in §9.3; step 1 of §10; IB-18 in §12.A; item 14 in §12.B; one row in §13; the §14 heading; this section. Every other line is identical to the R47-C2 draft.
- **Decision reconciliation.** DL-053 was read from `DECISION_LOG.md` and compared with the incorporated text: the exact statement; cluster-level, once-per-cluster scope; the order (role exists, bootstrap-superuser grant, then function creation as `rss_owner`); only `SET` on `rss.writer_ctx` for `rss_owner`; no `ALTER SYSTEM`, no `WITH GRANT OPTION`, nothing for `PUBLIC` or `rss_writer`; the GUC is not an authentication secret; the security boundary is SECURITY DEFINER ownership and the absence of direct table DML for the caller.
- **Evidence reconciliation.** The R49 report (run 1 failure text, run 2 success, the fixture that carried the grant) and the R49 independent review §4 (Option A) were read; the new text states only what they record and labels everything else as proposed or NOT RUN.
- **Unchanged (checked).** Every `GRANT` / `REVOKE` statement of §9.2; D-1 to D-9; R1 to R9; the reason policy; the lock order; the F4 edge set; every table, type, index, trigger and constraint; DL-044 to DL-052.
- **Residual.** The revised sequence was not executed from this text (IB-18). Nothing here selects or tests the alternatives not chosen by DL-053.
- `NOT RUN`: SQL parsing, linting or execution, `psql`, any server, tests, any Lab, database, runtime, guarded-data or Production activity; no external retrieval.

## 14n. R50-C1 static review performed (paper review only; SQL NOT RUN)

- **Scope.** Header and title; the new R50-C1 read-first paragraph and historical note; the replaced R47-C2 read-first paragraph (finding R01); §7.9a A DECISION row (R02); §7.9a B consequence sentence (R03); §7.9a F matrix row 18 (R04); the new §0 and the relabelling of the R50 map as §0n; the appended clarification in §12.B item 11; the §14 heading; this section. Every other line is identical to the published R50 draft.
- **Method.** Line diffs against the R50 draft and against the F1 draft, set comparisons and targeted greps; the actual commands and observed results are recorded in the R50-C1 report, not here.
- **Residual.** The draft remains PROPOSED — NOT APPROVED; NOT EXECUTED. No SQL/DDL, implementation, database/Lab/runtime access, test, deployment or Production action is authorized.
- `NOT RUN`: SQL parsing, linting or execution, `psql`, any server, tests, any Lab, database, runtime, guarded-data or Production activity; no external retrieval.
