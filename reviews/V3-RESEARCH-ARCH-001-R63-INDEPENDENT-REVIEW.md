# V3-RESEARCH-ARCH-001-R63 — Independent review of F1 implementation and Lab integration

**Task:** V3-RESEARCH-ARCH-001-R63  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R63-f1-reserve-artifact-attempt-implementation`  
**Reviewed tip:** `d690198c7eadb6a17ff7f12a9a1ae63f99f4d2d3`  
**Source/test/harness commit:** `67ba94885cff9ec800ba2163052921a6dc5c879d`  
**Verdict:** **FAIL — CORRECTION REQUIRED** for F1 contract acceptance. The source and reported Lab integration are substantial progress, but the public F1 behavior is not yet sufficiently specified by Owner-accepted authority and one concrete DL-064/DL-066 mismatch remains.

## 1. Scope and evidence reviewed

Reviewed the complete R63 Channel B report, the F1 SQL source, all 316 lines of its offline test file, the 723-line standalone Lab harness, the sanitized run record and stdout transcription. Compared the task branch from execution-start HEAD `18ead25603ffd68cd355d636cca66afd5cb820fd`: two commits ahead, zero behind, exactly six added paths and no modifications/deletions. Compared the evidence/report commit `d690198c7eadb6a17ff7f12a9a1ae63f99f4d2d3` against source commit `67ba94885cff9ec800ba2163052921a6dc5c879d`: one subsequent commit, adding exactly the two evidence files and the Channel B report.

The report records a 77-test baseline, 103 post-change offline tests, 17 mutation checks, and a Lab harness with 115 entries (106 PASS, 0 FAIL, 1 NOT EXERCISED, 8 OBSERVED). It records F1 installed as `rss_owner`, SECURITY DEFINER with pinned `search_path` and writer context, and an F1-only EXECUTE ACL for `rss_writer`. It also records one added catalog function and no changes to other catalog objects, and a stopped socket-only Lab cluster.

**Evidence limitation:** the raw host stdout/stderr/results JSON and runner are not present in the repository. The repository contains hashes and sanitized, hand-assembled summaries/transcription. The runtime counts, catalog/ACL snapshots and cluster-stop claims are therefore implementer-reported and reviewed for internal consistency; they were not independently reproduced from raw captures or by rerunning the Lab. No independent test execution is claimed by this review.

## 2. Positive findings

1. The source implements only `rss.reserve_artifact_attempt`; no schema, helper, role, F4/F5/F6 source or existing test/harness was changed.
2. P0 `rss.barrier_open()` is the first PL/pgSQL statement, before argument reads or row locks, and there is no second P0 check in F1 itself. This matches DL-063.
3. The implementation uses the approved SECURITY DEFINER owner/configuration and the exact F1-only caller ACL reported by the Lab record. The source does not embed GRANT/REVOKE statements.
4. Requester SPEC checks, parent validation for a new slot, full slot identity comparison, F5 `IDENTITY_CONFLICT` integration, active-hold refusal, idempotency replay, finalized reuse, active attachment and fence increment/new-attempt path are represented in source and the harness.
5. The task branch delta is limited to the six expected R63 implementation, test, harness, evidence and report files. The report/evidence commit is a separate commit after the source/test/harness commit.
6. The omitted active-replacement sub-branch is **not a blocking defect in the initial profile**. DL-044 excludes replacement/supersession, and no F1R/F3R path is granted or implemented. The branch is unreachable under the accepted initial profile. Do not add replacement support or require a new Owner decision for R63; defer any such behavior to a separately approved future replacement design.

## 3. Blocking findings

### R63-IR-01 — F1 exposes native SQLSTATE 22023 without naming the cases in its contract

**Severity: HIGH — correction required.**

DL-064 and DL-066 are Owner-accepted. DL-066 limits 22023 to malformed/unsupported caller-supplied values whose invalidity follows from invocation arguments alone, and requires each such case to be named by the applicable writer contract.

The R63 harness observes:
- X02: non-array `p_parents` → PostgreSQL native 22023 from `jsonb_array_length`;
- X03: malformed hexadecimal in a parent → PostgreSQL native 22023 from `decode`;
- X01: NULL `p_parents` → native 22004.

The F1 source contains no explicit input-shape validation, no `RAISE ... ERRCODE '22023'`, and no named F1 invalid-argument cases. The offline test `test_no_explicit_raise_and_no_22023` asserts that no such handling exists. This directly leaves the observed 22023 cases outside the required DL-066 contract classification.

**Required correction:** add a narrowly scoped, append-only F1 invocation-contract clarification and matching source/tests. At minimum, name the malformed-parent-array cases: `p_parents` NULL or not a JSON array; an array element that is not an object; missing/extra or non-string required fields; empty/invalid role text; and parent key/digest values that are not valid fixed-width hexadecimal byte identities. Validate these explicitly after P0 and before any write, and raise SQLSTATE 22023 for the named cases. Do not use a generic exception handler or relabel unrelated PostgreSQL errors. Keep persisted parent absence/non-finalized status as the existing business rejection. The precise accepted JSON shape and hex width must be stated in the F1 contract clarification, not merely in code comments.

The NULL case should be handled deliberately as part of the same named malformed-parent-array contract rather than leaking 22004.

### R63-IR-02 — Public F1 result contract and parent byte encoding are reference-only

**Severity: HIGH — Owner decision required before F1 acceptance.**

The report correctly acknowledges that the following are derived only from R50-C1 §7.5, which DL-058 approves as the F4 specification only:
- the F1 result-code names and precedence for ordinary rejection branches;
- the `rss.op_result` field-population rules, including the special replay-after-finalization behavior;
- the hex-text representation of the binary parent key and content digest values in `p_parents`;
- whether `detail_code` is always NULL.

These are observable function-interface semantics, not just internal coding style. R18/R20 and the listed accepted decisions establish the underlying lifecycle/identity rules, but the R63 report does not demonstrate Owner-accepted F1 result tokens or a complete output-field mapping. A source-level test that compares against the unapproved R50-C1 F1 reference does not establish normative authority.

**Required Owner decision:** accept or revise one compact F1 API contract package containing:
1. the result-code set and the branch each code represents;
2. exact `rss.op_result` field population for P0, each rejection, conflict hold, replay, finalized reuse, active attach and new reservation;
3. the `p_parents` JSON representation and byte encoding (including exact hex width/case/field requirements);
4. the named 22023 invalid-parent-input cases required by DL-064/DL-066.

Until this is accepted, keep the current function Lab-only and do not treat the result-code names/field population/parent encoding as accepted project contract.

## 4. Non-blocking observations and dispositions

### R63-IR-03 — New slot remains when a previously used idempotency key mismatches

The harness observed that a new artifact key can leave one new publication-slot row (and its parent identity rows, where present) when step 9 returns `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST`. No attempt, idempotency row or conflict hold is created.

This follows the current step order (slot upsert/lock and parent persistence before idempotency lookup). It is a real, durable side effect and must not be described as a no-write rejection. **Architectural recommendation:** do not retain this side effect as the final API contract. When the slot does not yet exist, preflight the idempotency key after parent validation but before inserting the slot: an already-used key with different canonical bytes should return the mismatch result without creating a slot or parent rows. If no row exists, continue with the slot-first locked path. A concurrent same-key race remains protected by the unique idempotency constraint; the losing transaction's 23505 aborts and rolls back its writes. Preserve existing-slot identity-conflict and hold precedence. This is a recommended behavior change, not an accepted decision; the Owner decision package must explicitly accept or revise it. Do not add cleanup/deletion or attempt an in-place repair.

### R63-IR-04 — Concurrent same-key/different-request race returns 23505

The second concurrent transaction reports a unique-constraint violation on the idempotency primary key rather than an `rss.op_result` mismatch. This is an appropriate class-23 integrity failure at the unique-key race boundary and is permitted by DL-064's common taxonomy. The losing transaction aborts, so its earlier slot/attempt writes do not commit. The sequential reuse case still returns the implemented business result. Record this as a concurrency edge, not as evidence of a partial committed write.

### R63-IR-05 — ACCESS-002 status in the R63 report is stale

The R63 report says “ACCESS-002 remains unanswered by the Owner.” This conflicts with the current project records:
- NEXT_ACTIONS item 29: V3-ACCESS-002 DONE — ACCEPTED, PASS WITH LIMITATIONS;
- item 30: R1 DONE — ACCEPTED, F-01 RESOLVED;
- item 105: duplicate task DONE — SUPERSEDED BEFORE EXECUTION.

Real legacy-registry compatibility remains UNKNOWN / NOT VERIFIED, but no ACCESS-002 cancellation decision is pending. Do not ask the Owner to cancel or authorize a duplicate re-verification. Correct the stale sentence in a new append-only follow-up report or state clarification; do not rewrite the existing report.

### R63-IR-06 — Lab evidence provenance limitation

The evidence is clearly labelled sanitized and hand-assembled, which is correct. The run record identifies raw capture hashes and the exact source blobs, but the raw files are not in GitHub. Retain the distinction between implementer-reported Lab results and independently reproduced evidence. Do not repeat the Lab run merely to recreate documentation; preserve the current persistent Lab data and its synthetic fixtures.

## 5. Acceptance status and next action

R63 demonstrates substantial implementation and integration progress, but **F1 is not yet accepted as a completed architectural component**.

1. Owner decision is required only for the public F1 API contract package in R63-IR-02 (including whether the documented slot-only side effect is accepted).
2. In parallel, prepare the bounded DL-064/DL-066 input-validation correction in R63-IR-01. It must preserve P0 precedence, add exact offline tests and verify the corrected function on the same existing Lab cluster/database with synthetic inputs only. No new cluster/database/PGDATA, cleanup, sudo/root, V2, guarded data or Production activity.
3. Keep F2/F3 implementation behind F1 API contract acceptance and the corrected F1 review. Do not open parallel lifecycle components yet.
4. The F1 replacement sub-branch remains excluded under DL-044; no Owner decision is needed for it in the initial profile.

**Final verdict: FAIL — CORRECTION REQUIRED.** This is not a rejection of the integration work or a request to repeat the whole task. The next work is limited to the two findings above, plus the stale ACCESS-002 report correction.


## Owner decision addendum (2026-12-30)

The Owner approved the proposed initial-profile F1 public API contract. The decision is recorded as **DL-070** in the R63-C1 task branch. It accepts the F1 result-code set and exact `rss.op_result` field mapping; the parent JSON shape and lowercase 64-character hexadecimal representation; named malformed parent inputs raising 22023 after P0 and before writes; and no new slot/parent-row side effect on a sequential new-key idempotency mismatch. It preserves existing-slot identity/hold precedence and the class-23 unique-key concurrency boundary.

Accordingly, R63-IR-02 is **resolved by Owner decision**; R63-IR-01 and R63-IR-03 remain implementation findings to be corrected and independently verified. The correction task is R63-C1, branch `task/V3-RESEARCH-ARCH-001-R63-C1-f1-contract-correction`, Channel A commit `1f78a63286e91a152bbf4b2213a403da358525f9`. The original verdict above remains **FAIL — CORRECTION REQUIRED** until the corrected implementation is independently reviewed. No F1 acceptance or F2/F3 work is implied by DL-070 alone.
