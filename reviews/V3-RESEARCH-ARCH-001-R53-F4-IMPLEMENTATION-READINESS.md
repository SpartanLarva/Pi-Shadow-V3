# V3-RESEARCH-ARCH-001-R53 — F4 implementation-readiness assessment

**Task ID:** V3-RESEARCH-ARCH-001-R53  
**Date:** 2026-12-28  
**Role:** ChatGPT — architectural integrator / independent reviewer  
**Repository:** SpartanLarva/Pi-Shadow-V3  
**Execution branch:** task/V3-RESEARCH-ARCH-001-R53-f4-implementation-readiness  
**Base / execution-start HEAD:** 5b66a2464ee079aceec951c249390ad18a47385f  
**Assessment type:** repository/source/documentation review only; no implementation, SQL execution, database, Lab or runtime access.

## 1. Executive result

**Specification status: OWNER-APPROVED (DL-058).**  
**Implementation readiness: NOT READY for an F4 integration or behavioral-verification task.**

The Owner-approved R50-C1 document is the current normative specification for the ordinary initial-profile F4 contract. The R48 SQL source exists and its source-level tests have been reported passing. R51 also provides credible, independently reviewed evidence that the unchanged R48 F4 function could be created as rss_owner on one fresh disposable PostgreSQL 18.7 cluster after the DL-053 bootstrap grant.

Those facts do not establish that F4 is integrated with the complete approved schema, that its runtime behavior matches every R1–R9 matrix case, or that its trigger/deferred-constraint interactions are correct. R51 did not invoke F4. The R48 offline tests are static source checks, not SQL behavior tests.

This assessment identifies the minimum evidence and corrections required before a separately authorized F4 behavioral-verification task can be considered ready. It does not authorize implementation, database/Lab activity or execution.

## 2. Authoritative inputs and verified identities

| Artifact | Current identity / evidence | Relevance |
|---|---|---|
| Owner-approved R50-C1 specification | reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md, blob 1f02e3888dd561fd379340296e2847f59d50dd1d | Current normative F4 specification under DL-058; includes DL-053 and R51 §7.4a reconciliation. |
| R48 F4 SQL source | sql/rss_transition_artifact_attempt.sql, blob 2871feffccf6280d11dfaaa935e536977d56e62b | Isolated source artifact for the ordinary initial-profile F4 function. |
| R48 offline tests | sql/test_rss_transition_artifact_attempt.py, blob 02518470239f2118b9b81a52f16b755a4e7ad146 | 19 source-level tests reported by R48; not behavioral tests. |
| Historical R47-C2 contract still referenced by R48 | reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md, blob e97b952c315ebde26c43cba6b4a4babfff537ee8 | Superseded as current specification by R50-C1; remains preserved historical evidence. |
| R48 completion report | handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R48-REPORT.md, blob d6b083eed0b058f1753f3c00b47a195cdb6a0120 | Reports 19 offline tests and explicitly lists unverified runtime properties. |
| R48 independent review | reviews/V3-RESEARCH-ARCH-001-R48-INDEPENDENT-REVIEW.md, blob bf74ac629e0927c4bd09d4e024d6d1b777037ed4 on review/V3-RESEARCH-ARCH-001-R48-independent-review | PASS WITH LIMITATIONS; five findings/limitations below. |
| R51 completion report | handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R51-REPORT.md, blob 460af4549ed86310aeb8d3ca76e89026a8edd7e8 | Reports one disposable PostgreSQL 18.7 cluster; exact R48 SQL and R49 fixtures. |
| R51 independent review | reviews/V3-RESEARCH-ARCH-001-R51-INDEPENDENT-REVIEW.md, blob e9d75e4a37d098a2a8d4d2528decb471f0f176d5 on review/V3-RESEARCH-ARCH-001-R51-independent-review | PASS WITH LIMITATIONS; reviewer did not independently access Lab or rerun SQL. |

The current R50-C1 specification's status header was clarified after DL-058: **OWNER-APPROVED PROJECT SPECIFICATION — NOT IMPLEMENTED; NOT EXECUTED**. The historical proposal-status wording is explicitly distinguished from the current Owner-approved specification status. This status clarification does not change F4 semantics or grant execution permission.

## 3. What is actually established

### 3.1 Contract and source

- R50-C1 carries forward F4 decisions DL-044–DL-053 and the F1 corrections R01–R04. DL-058 approves it as the current project specification.
- R48 supplies one isolated function source file, not a migration or complete schema.
- The R48 offline test file reports 19 passing source-level tests and five mutation sanity checks in the R48 report. The R48 independent reviewer did not rerun them.
- The offline tests strip SQL line comments and inspect source text. They check signature, result vocabulary, D-1–D-9 textual order, selected lock/fence/replay/reason/write patterns and prohibited constructs. They do not prove PL/pgSQL runtime behavior, trigger behavior, actual row locking, matrix results or grants.

### 3.2 PostgreSQL creation evidence

- R51 reports that the exact, unchanged R48 F4 SQL was created as effective role rss_owner on one newly initialized disposable PostgreSQL 18.7 cluster after the bootstrap-superuser grant required by DL-053.
- The R51 independent reviewer found the chronology and recorded outputs internally consistent and issued PASS WITH LIMITATIONS.
- F4 was not invoked. No R1–R9 behavior matrix, concurrency test or trigger/deferred-constraint interaction was run.
- R51 is one-cluster, test-fixture evidence. It does not establish a production role layout or generalize to other clusters.

### 3.3 Ownership prerequisite

R48-L01's creation-owner precondition is supported by R51's reported creation of the function under rss_owner on the one disposable cluster. It is not evidence that a complete production schema or migration exists, and it does not authorize another cluster operation.

## 4. Concrete readiness findings

### R53-F01 — HIGH: R48 source and tests still cite a superseded contract

Both sql/rss_transition_artifact_attempt.sql and sql/test_rss_transition_artifact_attempt.py refer to the older R47-C2 draft, not the current R50-C1 specification. The test file's CONTRACT_PATH points to the old draft and reads the function signature and R1–R9 result names from that file.

A direct comparison of those specific extracted tokens shows that the old and current documents currently contain the same F4 signature and the same nine result tokens. This is evidence that the presently tested tokens have not drifted; it does not make the old document the current authority, nor does it mean the tests cover all current R50-C1 requirements.

**Required before a future implementation task:** update the SQL source traceability comment and the offline test's contract path to the exact current R50-C1 file; keep the tests source-only; add assertions for the current DL-053 ownership/bootstrap prerequisite only if they are genuinely source properties and do not misrepresent runtime verification. Re-run the same 19-test baseline after this reference-only change and confirm no SQL behavior/source body changed.

### R53-F02 — HIGH: R50-C1 implementation-status inventory is stale for F4

R50-C1 §12.A lists IB-05 as “F4 transition_artifact_attempt body”. That was accurate before R48. R48 has since added an isolated SQL source artifact, and R51 created that function in a disposable cluster. IB-05 must no longer imply that no F4 body/source exists.

**Required before claiming implementation readiness:** update the status description to distinguish:
1. isolated F4 SQL source exists (R48);
2. function creation was observed under rss_owner on one disposable PG 18.7 cluster (R51);
3. complete-schema integration, function invocation, behavior matrix, concurrency and trigger/deferred-constraint validation remain unverified.

This is a factual status reconciliation, not a change to the approved F4 behavior contract. Preserve the existing IB-15 distinction: the entire design document's candidate DDL is not thereby parsed or executed as a complete schema.

### R53-F03 — HIGH: R48-L04 restore-barrier wording conflict remains

The R48 independent review identifies an inherited inconsistency: R50-C1 §7.4 P0 and §7.9a D-1 place the barrier read before lock acquisition, while §§6.6 and 8.1 also describe the barrier as checked under the slot lock. R48 follows the explicit D-1 ordering.

The implementation task must not silently choose or alter semantics. Before runtime/concurrency claims are made, the contract wording and intended serialization guarantee need one consistent, reviewed statement. If resolving it changes architecture, concurrency or risk semantics, present the exact alternatives to the Owner rather than deciding in implementation.

### R53-F04 — HIGH: R48-L05 D-2 does not re-read is_current

The contract's D-2 analysis describes re-reading artifact_key, fence_token, is_current and latest transition under the slot lock. R48 re-reads artifact_key and fence_token and reads the latest transition, but does not select is_current.

The R48 reviewer did not invent a predicate to fill the gap. A future task must inspect the actual schema/projection trigger and deferred check_attempt_current_flag contract to determine whether this omission is harmless, requires a read, or exposes a consistency defect. Do not add a predicate without evidence or an Owner decision if it changes semantics.

### R53-F05 — MEDIUM: op_result payload remains a provisional implementation choice

R48 populates result_code for all results and echoes artifact_attempt_id for R3–R9; other fields are NULL. R48-L02 records that the design fixes result codes but not all composite payload fields, and no implemented F4 consumer was found in the cited source trace.

Before integration, either preserve this explicitly provisional behavior with a documented caller contract, or trace an actual producer/consumer need and prepare a separate proposal. Do not present the payload shape as an Owner-approved API decision.

### R53-F06 — MEDIUM: defensive integrity exceptions need schema-level verification

R48 raises integrity exceptions for four conditions: missing slot, attempt disappearing after the initial lookup, attempt/slot relationship mismatch, and missing transition history. The reviewer considered the additional defensive cases plausible, but they are not all separately enumerated as contract cases.

A future PostgreSQL verification must establish which cases are impossible under the approved constraints/locks and which are intended integrity-fault paths. Do not convert them to ordinary R1–R9 results without a contract decision.

### R53-F07 — HIGH: no F4 runtime behavior evidence exists

R51 proves neither that the F4 function can be invoked successfully nor that any R1–R9 branch produces the correct result and mutation count. The R48 offline tests explicitly do not check the full matrix (including rows 11a, 11b, 15a and 18a), PL/pgSQL runtime behavior, actual lock interactions, triggers, deferred constraints or grants.

A future behavioral-verification task must use a fresh, isolated disposable PostgreSQL cluster and test-only fixtures, and must define the exact same measurements before and after any source change. It must not access existing services, real registry/guarded data, market data or Production. It requires a separate explicit Owner authorization; R49 and R51 authorizations are completed and cannot be reused.

## 5. R48 review findings — current disposition

| R48 finding | R53 disposition |
|---|---|
| L01 — SECURITY DEFINER ownership is a creation precondition | Narrowly supported by R51: F4 was reportedly created as rss_owner on one disposable PG 18.7 cluster. Full-schema integration remains unverified. |
| L02 — op_result payload fields provisional | Remains open/provisional; no consumer evidence justifies expanding the contract. |
| L03 — no parser/runtime evidence | Partially superseded only for function creation: R51 reports successful CREATE as rss_owner. F4 invocation and behavior remain NOT VERIFIED. |
| L04 — restore-barrier prose inconsistency | Remains open; do not silently alter order or semantics. |
| L05 — D-2 omits is_current projection | Remains open; inspect projection/trigger contract before deciding whether a change is required. |

R51's limitations remain: one PostgreSQL 18.7 disposable cluster, test-only fixtures, summarized rather than verbatim commands, no retained raw logs, and no F4 invocation. The independent reviewer did not rerun the Lab work.

## 6. Proposed bounded work sequence

The following sequence separates source hygiene, contract reconciliation and runtime verification. None of the later steps is authorized by DL-058 alone.

### R54 — source/contract reference alignment (non-behavioral)

**Purpose:** make R48 source and offline tests point to the current R50-C1 specification, not the superseded R47-C2 document.

**Allowed scope:** update the source comment in sql/rss_transition_artifact_attempt.sql; update CONTRACT_PATH in sql/test_rss_transition_artifact_attempt.py; add only source-level assertions directly justified by R50-C1 and DL-053 if needed.

**Restrictions:** no change to the PL/pgSQL body, function signature, result mapping, locks, predicates, grants, schema, role or runtime behavior; no database/Lab/runtime access; no real data; no Production.

**Acceptance:** complete diff touches only those two existing files; SQL function body is byte-identical; current spec path resolves; the same offline test command passes; any new source assertions are traceable to R50-C1; report includes before/after blob hashes and exact commands. This is a source-reference/test-oracle correction, not implementation approval.

### R55 — bounded contract-to-source reconciliation

**Purpose:** resolve R53-F02 through R53-F06 without silently changing Owner-approved behavior.

**Allowed scope:** evidence trace and documentation only. Compare the approved R50-C1 D-1–D-9 and schema/trigger invariants with the R48 SQL and current source. Present alternatives for the restore-barrier ordering and is_current discrepancy if evidence does not settle them.

**Restrictions:** no SQL/source behavior change, no new schema, no database/Lab/runtime, no guarded data or Production. Owner-reserved semantic changes remain for Owner decision.

**Acceptance:** each finding has a source-backed disposition (resolved, remains a limitation, or exact Owner choice required); no claim is promoted from design to implementation without evidence.

### R56 — F4 disposable-cluster behavioral verification (Owner authorization required)

**Purpose:** verify the integrated F4 function against the full approved R1–R9 behavior matrix and relevant locking/trigger/deferred-constraint interactions.

**Prerequisites:** R54 and R55 accepted; test fixture completeness reviewed; exact PostgreSQL version and environment isolation defined; exact pre/post measurements and cleanup evidence defined.

**Restrictions:** only one new disposable cluster with synthetic/test-only data; no existing DB/service, guarded data, real registry, market data, production configuration or Production; no sudo. If sudo unexpectedly appears necessary, stop and give the exact command and intended effect to the Owner.

**Acceptance:** all matrix cases and relevant mutation/log/history assertions pass; actual PostgreSQL version, commands, outputs and cleanup are retained; complete diff and evidence independently reviewed. A separate explicit Owner authorization is required before starting this task. DL-053/R51 is not that authorization.

## 7. Readiness decision and next action

**R50-C1 is approved as the F4 project specification. R48 is an existing isolated source artifact. F4 is not yet ready to be treated as an integrated, behaviorally verified implementation.**

The smallest safe next action is R54, the non-behavioral source/contract reference alignment. It is deliberately separated from R55's contract questions and R56's database-backed verification. No source or runtime change is made by this R53 assessment.

## 8. Work performed and limitations

- Read the current R50-C1 specification, R48 SQL and offline test source, R48 report and independent review, R51 report and independent review, relevant project instructions and task/report templates.
- Compared the current R50-C1 specification with the historical R47-C2 contract for the F4 signature and R1–R9 result tokens. Those extracted values match exactly.
- Verified that both R48 source and test still reference the older R47-C2 contract path.
- Did not run pytest, parse or execute SQL, access a database/Lab/runtime, read real registry/guarded data, or change any source code.
- No production code/configuration, existing database/service or Production state was accessed or changed.
