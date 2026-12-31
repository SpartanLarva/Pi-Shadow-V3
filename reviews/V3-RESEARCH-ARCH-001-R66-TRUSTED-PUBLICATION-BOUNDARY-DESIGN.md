# V3-RESEARCH-ARCH-001-R66 — Trusted publication boundary and artifact-kind format-contract source: design and evidence

**Status:** PROPOSED design/evidence document. It is NOT an Owner decision, NOT an acceptance of anything, and does NOT close DL-073 O-2. It authorizes no implementation, schema, role, grant or configuration.
**Task:** V3-RESEARCH-ARCH-001-R66, revised by V3-RESEARCH-ARCH-001-R66-R1 (documentation/design only; no code, SQL, database, Lab, runtime or test activity).
**Revision R66-R1:** this file was edited in place on the R66-R1 task branch (base: `732fc22adf88a8c1ab4619c1f02f61c7f8562729`, the R66 commit; earlier history is preserved in git). Changes: (1) the F2/F3 grant claim is corrected (§3.1 I-8, §6 C3, §7.2, §8, §9 D-3); (2) the kind-to-format allow-list, the immutable format definition and the validator implementation are separated, with what F2 can and cannot check (new §6A, §7.2, §9); (3) the Iceberg evidence is corrected to the actual issue/PR lifecycle, with the merged implementation PR #15126 added as E-10 (§5); (4) author/date metadata for the pinned commits is updated; (5) the NOT VERIFIED list and executive finding are updated. The recommendation stays PROPOSED, D-1…D-7 stay Owner-reserved and O-2 stays BLOCKED.
**Revision R66-R1-C1:** evidence finalization only (base `bbe505a519bbc5fef2b4b0fb17a9b05a9a6ed334`): E-5, E-8, E-10, the comparison heading and the NOT VERIFIED list now record what the independent review of R66-R1 verified directly; E-9 remains unmerged and E-10 remains the merged implementation. No change to the design, recommendation, D-1…D-7 or O-2.
**Execution-start HEAD:** `2b699fbae941929c19e3f38610079ce8c60d7299` (parent `561b32db7fe3f6955f2e29ed1f2e6707d4e07920`, the base named in the task; the task file is the added commit).
**Authority read:** DL-072, DL-073, DL-036, DL-044, DL-059, DL-063; R20 §§2.1, 2.2, 18.1; R18 (artifact-kind identity dimension, line 43); R65-R3 CONTRACT-5 §§1, 7, 7.2, 8; SQL fixture and F1 source named below. R43 is reference-only and is not used as a source.

Status vocabulary is used literally: OWNER-ACCEPTED, PROPOSED, NOT DECIDED, VERIFIED (source read), NOT VERIFIED, UNKNOWN, OPEN, BLOCKED.

---

## 1. Executive finding

1. **O-2 stays BLOCKED.** At the start HEAD there is no trusted publication adapter or caller, no persisted format id/version authority, no enforceable F2 access boundary and no production producer of kind-contract rows (§3). This report designs one path; designing it does not satisfy DL-073's evidence condition. Only repository evidence of an existing adapter/caller and source would, and none exists.
2. **The smallest design that can meet DL-073 has three parts, and all three need an Owner decision because each is a new mechanism** (§7): (a) the accepted `artifact_kind_contract` is extended so it states which format contract id/version a kind-contract version accepts (and the Owner decides separately where the exact format definition and the validator identity are pinned, §6A, because an identifier pair alone proves neither); (b) the adapter is made the only holder of EXECUTE on F2 by a database privilege, not by a convention; (c) the adapter validates the bytes it actually published and passes the matching digest, length, locator and storage generation to F2.
3. **Caller assertion alone cannot satisfy the condition.** F2's fixed signature (DL-072) has no proof parameter, and no source in the repository establishes an F2 or F3 EXECUTE grant to any role: the installed-fixture grant files grant only F4 to `rss_writer`; F2/F3 grants appear only in superseded or reference-only DDL drafts, and CONTRACT-5 states a grant intention that DL-072 did not approve (§3.1 I-8). F2 therefore has no established way to tell the adapter from another caller (§6, option C3).
4. **Database-side payload validation is not viable.** It would make PostgreSQL read payload bytes, which R20 §2.1/§18.1 and DL-036 forbid (§6, option C4).
5. **External practice supports the shape, not the answer.** Iceberg and delta-rs show the authority checking declared identity and requirements at commit and relying on atomic storage; lakeFS shows an authority-side pre-commit gate (a proposal, not shipped behavior). None of the three validates payload bytes against a registered format contract inside the commit authority (§5). That last point is this author's reading of the sources, not a statement in them.
6. **Recommended next action:** Owner decisions D-1 to D-7 (§9), then one bounded contract-revision task. No implementation task before that.

---

## 2. Method and limits

- Repository searches were run with `git grep` at the start HEAD over tracked files, excluding `history/` (the frozen baseline). Commands and counts are in §3.2 and in the Channel B report.
- An import, document reference or fixture helper is not treated as proof of a runtime caller.
- External pages were read with a fetch tool that returns a **model-written summary of each page, not the raw text**. Statements in §5 are therefore as summarized and are NOT VERIFIED against the full source text. Where a page was truncated or silent on a point, §5 says so. Some pages were read through the raw-content host of the same repository at the same pinned commit because the primary host was rate-limited; the commit is identical.
- Commit authors and dates for the pinned commits: the implementer (R66-R1) read lakeFS and delta-rs author name, login and timestamp through the public commit API, and the Iceberg author login from the commit page. The independent review of R66-R1 then directly retrieved the Iceberg commit record, issue #15001 and PR #15126 (records and source files) from the public GitHub API and recorded them in the task R66-R1-C1; those items are marked below as verified by the independent review, not by the implementer's own checks. Issue and PR metadata and the E-8 comments were otherwise read by the implementer through the public API as summarized by the fetch tool.
- No payload bytes, private storage or real/guarded data were touched. No SQL was parsed or executed.

---

## 3. Internal source trace (Pi Shadow)

### 3.1 Traceability matrix

| # | Question | Finding | Source |
|---|---|---|---|
| I-1 | Where does artifact-kind identity/version originate? | It is an **input of F1**: `p_artifact_kind_id`, `p_kind_contract_version` (caller-supplied). F1 requires a matching row in `rss.artifact_kind_contract`; otherwise `REJECTED_KIND_CONTRACT`. The slot copies kind id, kind contract version, `stage_bearing`, `supports_incremental`, `spec_binding`. R18 lists the artifact kind and its "logical payload/schema contract version" as an identity dimension. | `sql/rss_reserve_artifact_attempt.sql` lines 45–46, 85–91, 186–193, 229–230; fixture B `artifact_publication_slot` (lines 214–237); R18 line 43 |
| I-2 | What does `artifact_kind_contract` persist? | Only: `artifact_kind_id`, `contract_version`, `stage_bearing`, `supports_incremental`, three incremental-contract fields, `spec_binding`, `may_be_outcome_evidence`, `recorded_at`. **No format contract id/version, no completeness/scope/seam allow-list, no locator rule.** Primary key `(artifact_kind_id, contract_version)`. | fixture B lines 2–18 |
| I-3 | Is a kind-contract row immutable? | In the **fixture**, the table is in the immutable/append-only list guarded by `rss.deny_mutation()` (BEFORE UPDATE OR DELETE and TRUNCATE). | fixture B lines 689–699 |
| I-4 | Who writes kind-contract rows? | **No production producer.** Rows are inserted only by test helpers and a Lab harness (3 sites: `sql/r49_f4_fixture_4_helpers.sql` line 10, `sql/r56_f4_fixture_3_helpers.sql` line 11, `sql/r63_f1_pg_lab_harness.py` line 186), each with five columns, none with a format field. 0 grants name the table. | §3.2 search S-8, S-9 |
| I-5 | Where do format id/version enter the model? | Only as **F2 arguments** `p_format_contract_id`, `p_format_contract_version` and the generation columns `format_contract_id`, `format_contract_version` (both NOT NULL, domain types `opaque_ref`, `version_label`). No table states which values are acceptable. | CONTRACT-5 §1; fixture B `artifact_generation` (lines 300–330) |
| I-6 | Is there an F2/F3 source or caller? | **No.** `register_generation` and `finalize_generation` appear in 0 `.sql`/`.py` files and in 26 `.md` files. F2/F3 exist only as contract text (DL-072, CONTRACT-5). | §3.2 S-1, S-2, S-11 |
| I-7 | Is there an adapter, storage abstraction or no-replace publication code? | **No.** 0 code/SQL files mention `publication adapter`, `storage adapter`, `renameat2` or `RENAME_NOREPLACE`. The adapter is described only as a role in R20 §2.2/§18.1 and DL-036, which states it does not select the backend. | §3.2 S-5…S-7; R20 §18.1; DL-036 |
| I-8 | What does the repository establish about role/grant for F2/F3, and is there a trusted DB identity separate from other callers? | **Fixture roles** (`NOLOGIN`): `rss_owner`, `rss_writer`, `rss_reader`, `rss_conflict_operator`, `rss_restore_operator`. **Fixture function grants:** the only function-level `GRANT EXECUTE` in the three fixture grant files is `rss.transition_artifact_attempt` (F4) to `rss_writer`; the other grant lines grant `USAGE` on the schema. **No SQL source grants F2 or F3 to any role.** The F1, F4 and F5 source headers say the EXECUTE grant to `rss_writer` is an existing declaration or applied by an integration task, and the F6 header names `rss_conflict_operator`; these are comments, not grants. F2/F3 are granted to `rss_writer` only in superseded DDL drafts (R37, R38, R39) and in the **reference-only** R43 catalogue, which CONTRACT-5 cites as `[T: R43 §7.4 catalogue (reference)]`; CONTRACT-5 §1 states an intention ("`EXECUTE` granted to `rss_writer` only") that this document does not treat as an implemented grant, and **DL-072 approved no F2/F3 role or grant**. Whether any installed schema grants F2/F3 is UNKNOWN: F2/F3 have no source file. No adapter role, login or credential is defined anywhere. | `sql/r56c2_f4_fixture_a_roles_schema.sql` lines 2–6; `sql/r56c2_f4_fixture_c_grants.sql` lines 5–10 (same F4 grant in `sql/r49_f4_fixture_3_grants.sql` line 11 and `sql/r56_f4_fixture_2_grants.sql` line 10); headers of `sql/rss_open_conflict.sql` line 9, `sql/rss_release_conflict_hold.sql` line 8, `sql/rss_reserve_artifact_attempt.sql` line 10, `sql/rss_transition_artifact_attempt.sql` line 19; R37 line 879, R38 line 1359, R39 line 1499 (GRANT lists naming F1–F3); R43 catalogue lines 1223–1232; CONTRACT-5 §1 line 85; DL-072 text (no grant) |
| I-9 | Does any non-SQL code touch the RSS schema? | **No.** 0 `.py`/`.sh` files outside `sql/` reference `rss.`. | §3.2 S-10 |
| I-10 | What does F2 attest, and what can it not? | It records the caller's digest, length, locator, storage generation, format identity and `verified_at` under a current fence. It cannot attest that the object exists, is durable, has the stated digest/length, or was published no-replace. PostgreSQL never reads payload bytes. | CONTRACT-5 §8; R20 §§2.1, 2.2, 18.1; DL-036 |
| I-11 | Is the payload identity bound across generations? | A global payload-owner index on `(payload_locator_ref, payload_storage_generation)` (non-adopting generations) catches an identical pair registered twice; it does not detect the same bytes under different locators. | CONTRACT-5 §3.2, §8 |

### 3.2 Reproducible searches (start HEAD, tracked files, `history/` excluded)

Code-type globs: `*.py *.sh *.service *.json *.toml *.yaml *.yml *.cfg *.ini *.sql`. Counts are files with at least one fixed-string match.

| ID | Term | Code+SQL files | `*.md` files |
|---|---|---:|---:|
| S-1 | `register_generation` | 0 | 26 |
| S-2 | `finalize_generation` | 0 | 26 |
| S-3 | `artifact_kind_contract` | 9 | 28 |
| S-4 | `format_contract` | 3 | 23 |
| S-5 | `renameat2` | 0 | 24 |
| S-6 | `RENAME_NOREPLACE` | 0 | 21 |
| S-7 | `publication adapter` / `storage adapter` | 0 / 0 | 12 / 13 |
| S-8 | extended-regexp `GRANT[^;]*artifact_kind_contract` in `.sql`/`.py` | 0 | — |
| S-9 | `INSERT INTO rss.artifact_kind_contract` | 3 sites (fixtures/harness only) | — |
| S-10 | extended-regexp `\brss\.` in `.py`/`.sh` outside `sql/` | 0 | — |
| S-11 | extended-regexp `register_generation\|finalize_generation` in `.sql`/`.py` | 0 | — |

The three `format_contract` code/SQL files are the fixture/schema files that define the generation column (S-4). `rss_writer` appears in 17 and `rss_owner` in 22 code/SQL files; all are fixtures, harnesses or tests.

### 3.3 What positive repository evidence is absent

1. An existing component that publishes artifact payloads and calls F2 (no caller, no adapter, no process boundary).
2. A trusted identity for such a component (no role, login, grant or credential).
3. An authority that states which format contract id/versions are valid for a kind (no column, table, file or document defines them).
4. Any production path that creates kind-contract rows.
5. A tested no-replace publication primitive on the target filesystem (DL-036/R20 §18.1 require actual-host tests; none exists in the repository).

This matches CONTRACT-5 §7.2 and extends it with items 2, 4 and 5.

---

## 4. What a satisfying design must achieve (from DL-073 and R20)

- R-A: validation happens **before F2**, by the trusted publication adapter/caller, against the **actual artifact-kind contract**, never against a caller's own claim (DL-073).
- R-B: PostgreSQL never reads payload bytes (R20 §2.1, §18.1; DL-036).
- R-C: F2 signature, result-code set, replay, lock and publication rules are unchanged (DL-072).
- R-D: the validated assertion refers to the **same immutable payload, digest, length, locator and storage generation** that F2 registers.
- R-E: no unvalidated assertion is presented as validated; no invented registry (DL-073).
- R-F: DL-044 (no replacement), DL-059/DL-063 (barrier/drain, P0) are untouched.

---

## 5. External practitioner evidence

Evidence classes: **SPEC** normative specification; **IMPL** implementation source; **PROPOSAL** open design proposal; **DOC** project documentation; **ISSUE/PR** contributor report or change request (a report, not a verified fact).

| ID | Source and pinned ref | Class | Author / date | What it shows relevant to O-2 | Limits |
|---|---|---|---|---|---|
| E-1 | lakeFS `design/open/zero-deployment-hooks.md` @ `d373230b…` | **PROPOSAL** ("open" directory; the page itself shows no author or date) | pinned commit `d373230b…`: author Yiğitcan Öztürk (`yigitcan-ozturk`), 2026-12-27T16:45:29Z (VERIFIED, commit API; first line of that commit message concerns Spark integration test setup, so it identifies the snapshot, **not** the proposal's authorship; proposal author/date UNKNOWN) | `pre` hooks validate metadata/schema before commit or merge; validation runs inside the server in a sandboxed embedded Lua VM; external execution was rejected for operational and security reasons. | Not evidence that the mechanism shipped. The page does not address client bypass or define failure semantics (per the fetched summary). |
| E-2 | lakeFS `examples/hooks/commit_metadata_validator.lua` @ `d373230b…` | **IMPL (example script)** | same pinned commit as E-1 (metadata above); script authorship UNKNOWN | Checks that named commit-metadata keys exist and match a regular expression; fails by raising an error; its contract (keys, patterns) comes from a hook declaration in the repository. It checks metadata only, not object bytes. | An example, not proof of production behavior. |
| E-3 | delta-rs `crates/core/src/operations/update_table_metadata.rs` @ `1ac7f082…` | **IMPL** | pinned commit `1ac7f082…`: author R. Tyler Croy (`rtyler`), 2026-12-31T15:00:55Z (VERIFIED, commit API; a merge commit, so it identifies the snapshot, not the file's authorship); file authorship UNKNOWN | Validation (name 1–255 chars, description ≤ 4000, at least one field) runs before any action is planned or committed; failure returns an error and writes nothing; commit goes through a shared commit routine. | Validates two simple fields; says nothing about format contracts. Conflict handling is not visible in this file. |
| E-4 | delta-rs `crates/core/src/logstore/mod.rs` @ `1ac7f082…` | **IMPL (with doc comments)** | same pinned commit as E-3 (metadata above); file authorship UNKNOWN | Correctness is stated to depend on the backend providing atomic visibility, mutual exclusion on version creation, and consistent listing. The default commit path moves a temporary file into place with "rename if not exists" and turns failure into "version already exists"; stores with atomic put-if-absent use a conditional put. | Commit-level retry logic is not described in this file (only abort retries). |
| E-5 | Apache Iceberg `format/spec.md` @ `f7ea0116…` | **SPEC** | pinned commit `f7ea0116…`: author FNU Aditya Ranjan (`adiranjan25`), author timestamp 2026-12-30T09:18:43Z (VERIFIED from the commit API by the independent review of R66-R1; the implementer had confirmed only the login from the commit page); the commit is an unrelated Flink change, so it identifies the snapshot only; proposal/spec/page authorship stays UNKNOWN | A commit atomically swaps the table metadata pointer; writers are optimistic and must re-validate on a changed base; schema changes get unique schema ids; files are immutable once written. | The page was cut at 100000 of 322373 characters; manifest content-hash/size fields were not confirmed. Put-if-absent is not discussed in the visible part. |
| E-6 | Iceberg `docs/docs/rest-protocol.md` @ `f7ea0116…` | **DOC/SPEC** | same pinned commit as E-5; page authorship UNKNOWN | A commit carries **requirements** (what must still hold) and **updates**; the server checks every requirement against current metadata and applies updates only if all hold. Optional idempotency key lets a retry after a lost response return the original outcome. | Error-code names (409/5xx) and `assert-*` names were not in the fetched view; not confirmed. |
| E-7 | Iceberg `docs/docs/reliability.md` @ `f7ea0116…` | **DOC** | same pinned commit as E-5; page authorship UNKNOWN | Commit = atomic replace of the metadata path; on a lost race the writer rebuilds from current state and, if its stated assumptions still hold, re-applies; otherwise the operation fails. | The ambiguous "commit state unknown" case is not addressed on this page. |
| E-8 | Iceberg issue #15001, "[iceberg-core] Rest Catalog Concurrent Commit Race Condition" (`https://github.com/apache/iceberg/issues/15001`) | **ISSUE REPORT** (a contributor report, not a decision) | opened by `agnes-xinyi-lu`, 2026-01-08 (VERIFIED, issue page and comments API). State **closed**; `closed_at` 2026-07-29T23:12:33Z; `closed_by` `agnes-xinyi-lu` (the issue author); `state_reason` `completed` (VERIFIED from the issue API record by the independent review of R66-R1; the implementer could not read this record). Nothing further is inferred about why it was closed: the API fields give only the state, time, closer and reason code. The comments API also shows an automated stale notice dated 2026-07-23 | Concurrent commits to different branches or WAP branches of one table through a REST catalog could fail with a non-retryable sequence-number validation error instead of a retryable commit failure, because the table-level counter is shared and no requirement guarded it. The report proposed a new `AssertLastSequenceNumber` update requirement (a REST spec change). Comments (comments API): the author on 2026-01-08 cc'd three people; maintainer `rdblue` on 2026-01-22 agreed a sequence-number conflict should be retryable, **rejected the new assertion** (it would force retries even when the metadata is valid, and the same would apply to row-id counters) and preferred wrapping validation failures from snapshot addition in a commit-failed error, possibly through a new retryable validation exception, so no new spec requirement is needed; the author on 2026-01-23 said PR #15126 implements one of those suggestions. | Reported against Iceberg 1.6.1 with Spark; not reproduced here. |
| E-9 | Iceberg PR #15002, "Core: Add AssertLastSequenceNumber in UpdateRequirements for addSnapshot" (`https://github.com/apache/iceberg/pull/15002`) | **UNMERGED PROPOSAL** (closed without merge) | `agnes-xinyi-lu`; opened 2026-01-08T20:54:07Z; closed 2026-02-22T00:04:13Z; `merged: false` (VERIFIED, pull-request API); head `981b36f7…`; 6 files, +365/−6 | Implemented the assertion-based approach that E-8's maintainer comment rejected. Reviewer Russell Spitzer asked on 2026-01-16 for a mailing-list thread on the spec change, and the author replied on 2026-01-17 that none existed yet (PR page, cached copy). | **Not adopted through this PR.** Its approach is not Iceberg behavior. |
| E-10 | Iceberg PR #15126, "Core: Make sequence number conflicts retryable in concurrent commits" (`https://github.com/apache/iceberg/pull/15126`), merge commit `1d6c685c1391df604d59f3335a1fba7a1af2c25f` | **MERGED IMPLEMENTATION** | `agnes-xinyi-lu`; opened 2026-01-23T18:52:37Z; merged 2026-03-10T16:00:11Z by `amogh-jahagirdar`; 5 files, +197/−3 (VERIFIED, pull-request API and PR files API; merge commit `1d6c685c1391df604d59f3335a1fba7a1af2c25f`, merged at 2026-03-10T16:00:11Z, confirmed again by the independent review) | Changed paths: `core/src/main/java/org/apache/iceberg/RetryableValidationException.java` (added; read at the merge commit: a `ValidationException` subclass, javadoc states it is for stale values a refreshed retry can fix and is "specifically not a conflict"; two constructors and a static `check`); `core/src/main/java/org/apache/iceberg/TableMetadata.java` (in `Builder.addSnapshot` the stale sequence-number check and the first-row-id-behind-next check use the new exception; read at the merge commit); `core/src/main/java/org/apache/iceberg/rest/CatalogHandlers.java` (in `commit`, applying updates is wrapped so that the new exception becomes a `CommitFailedException` the client can retry with refreshed metadata, with a code comment that a server-side retry would not help because the stale values are in the request; read at the merge commit); tests `core/src/test/java/org/apache/iceberg/TestTableMetadata.java` (tests both the stale sequence number and the stale first-row-id case) and `core/src/test/java/org/apache/iceberg/rest/TestRESTCatalog.java` (contains `testSequenceNumberConflictThrowsCommitFailed`). The two main-source behaviors and both test files with the named cases were directly read at the merge SHA by the independent review of R66-R1; the implementer read only the three main-source files at that SHA and the test file list from the PR files API. | Line numbers were not available in the implementer's fetched text. The implementer could not read the merge commit's own page or commit API entry; the source was read at that SHA through the raw-content host. This is the **adopted** implementation for the problem in E-8; it is an external project's approach, not Pi Shadow authority. |

**Comparison by the task's questions** (this is the author's synthesis of E-1…E-10):

| Question | lakeFS (E-1, E-2) | delta-rs (E-3, E-4) | Iceberg (E-5…E-10) |
|---|---|---|---|
| Validation location and authority | In the server, before commit (proposal) | In the client library, before the commit routine | In the catalog/commit authority, as requirements checked at commit |
| Source of contract identity/version | Hook declaration in the repository | Table metadata and protocol in the log | Unique schema ids and metadata in the table metadata file |
| Preventing bypass by untrusted clients | Not addressed in the proposal | The library is the validator; a different writer is trusted only if it follows the protocol (store-level atomicity still protects log versions) | Server checks requirements; the client cannot skip them |
| Tie of validated data to committed identity | Not shown | Commit actions bound to a log version created exclusively | Metadata pointer swap commits the exact metadata tree; files immutable |
| Atomic publication / concurrent writers | Not shown | Atomic visibility + mutual exclusion per version | Atomic pointer swap, optimistic retry with re-validation |
| Failure classification | Hook error | Metadata error before any write; "version already exists" on collision | A stale-value validation failure that a refreshed retry can fix is returned to the client as a retryable commit failure (E-10, after the report E-8; the assertion-based alternative E-9 was not merged) |
| Cost / tradeoff | Sandbox and scripting burden | Correctness depends on store guarantees | Requirement design must anticipate shared counters |

**Patterns taken (as evidence, not authority over Pi Shadow):**
1. The authority that commits checks the *declared identity* against its own state at commit time instead of trusting the client (E-6, E-7). Pi Shadow's analogue is F2 checking the format identity against the persisted kind contract.
2. Correctness of publication rests on a storage-level exclusive/no-replace primitive (E-4, E-5). Pi Shadow already requires this (R20 §18.1).
3. Failure classification should follow whether a retry with refreshed state can succeed (E-8, E-10): Iceberg's merged change makes a stale-value failure retryable by the client and avoids a server-side retry with the same stale request, while the assertion-based alternative (E-9) was not merged. Pi Shadow's analogue, offered as a design consideration and not as a rule from Iceberg: results that a refreshed retry can resolve (for example a stale fence) are distinguished from results that the same input can never resolve (`REJECTED_FORMAT_CONTRACT`, a conflict hold), and the adapter must not loop on the latter.
4. None of E-1…E-10 shows the commit authority reading payload bytes to check a registered format. Reading bytes is a client/adapter job in these systems, if done at all.

---

## 6. Design alternatives

Notation: **ADP** the trusted publication adapter process; **DB** PostgreSQL with F1–F6 (F2/F3 per contract); **STORE** the payload store.

### C1. Existing kind-contract row as the authority (extended)

```
ADP --read--> kind-contract row (kind, contract_version) --> format id/version it accepts
ADP --stage/validate/publish/read-back--> STORE  (bytes never enter DB)
ADP --F2(args incl. format id/version, digest, length, locator, storage gen)--> DB
DB: F2 re-reads the same row via the slot's pinned (kind, contract_version); compares pair
```

- **Authority:** for **L1 only** (the allow-list): the accepted `artifact_kind_contract` (immutable in the fixture, I-3), extended. C1 does **not** by itself place the exact format definition (L2) or the validator (L3); see §6A. **Verification point:** inside F2 (membership of the supplied pair) and in ADP (byte validation) — two different things.
- **Trust boundary:** DB checks acceptability itself; only byte conformance and digest/length truth rest on ADP.
- **Failure modes:** unknown/unaccepted pair → `REJECTED_FORMAT_CONTRACT` (code already fixed by DL-072; today it has no evaluable condition). Kind version with no format rows → every F2 call for it is rejected (fail closed).
- **Concurrency:** the slot already pins `kind_contract_version` (I-1); a newer kind version cannot alter a reserved slot. Rows are append-only, so a read never races an update.
- **Changes needed:** (i) schema addition: either two columns on the kind-contract table (if exactly one format per kind-contract version) or one append-only child relation keyed to the kind-contract primary key (if several); (ii) a production path to create kind-contract rows (none exists, I-4); (iii) F2 gains one evaluable check — a **change to the F2 contract text** (CONTRACT-5 §7 row "Format contract id/version"), not to its signature or result codes.
- **Operational cost:** one small table or two columns; no new service; migration only for new kind-contract versions (existing rows are immutable and carry no format; they would have to be re-issued as new versions, not edited).
- **Signature compatibility:** preserved (DL-072).
- **Needs a new persistence/security mechanism?** A schema extension of an accepted source of truth, not a second source. Still reserved to the Owner (new persistence, change to accepted contract).

### 6A. What a format identifier pair does and does not pin (R66-R1)

C1 above fixes only one of three different things. They must not be conflated, and the repository does not place any of them:

| Layer | What it is | What must be pinned to keep meaning stable | Where it could live (alternatives only; **not decided**) | Can F2 check it from persisted state, without payload I/O? | What only the adapter can prove |
|---|---|---|---|---|---|
| **L1 allow-list** | Kind-contract version → accepted `format_contract_id` / `format_contract_version` | The accepted pair(s) per `(artifact_kind_id, contract_version)`; append-only | extended kind-contract row, or an append-only child relation of it (C1); a repository file (C2, second source of truth) | **Yes**: membership of the supplied pair in the slot's pinned kind-contract version. Needs the schema/F2 text change of D-2/D-4. | Nothing: it is persisted state. |
| **L2 immutable format definition** | The exact rules the pair denotes (structure, units, completeness semantics) | The exact content, or a canonical digest of it, plus the version, so a pair can never denote different rules later | an append-only definition relation in the database that holds the content or its canonical digest; a versioned repository file referenced by digest; a published external specification identified by version | **Only if the definition (or its digest) is persisted** where F2 can read it: F2 could confirm the pair has exactly one persisted definition record (fail closed when absent). F2 cannot confirm the adapter *used* that definition: no argument carries a definition digest and DL-072 fixes the signature. | That the bytes conform to that definition. |
| **L3 validator implementation** | The program/version/build that evaluates bytes against L2 | The validator identity, version and, where needed, an immutable build or source identity, tied to the format version it is allowed to evaluate | in the adapter's own release record; in the format definition (the definition names the validator constraint it requires); in a separate adapter evidence record | **No.** F2 has no argument for it and its row has no column for it; nothing F2 can read states which validator ran. A validator upgrade changes behavior without any F2-visible change. | Which validator ran, that it was the required one, and its result. |

**An identifier pair alone proves neither the exact rules nor the validator.** `(format_contract_id, format_contract_version)` is a name. If the definition behind a name can be edited, or the validator behind a name can be upgraded in place, an already accepted format version silently changes meaning. To prevent that, three conditions would have to hold, and none is established by the repository:
1. **Name-to-definition immutability:** a pair denotes exactly one L2 definition forever; a changed rule is a new version (the same discipline the kind-contract table already has, I-3).
2. **Validator pinning:** the validator allowed to evaluate a given format version is itself identified by an immutable version/build, and an upgrade that could change a verdict requires a new format version (or an explicit compatibility statement recorded with the format version).
3. **Binding to the object generation:** validation runs over the same immutable object generation (locator + storage generation + digest + length) that F2 registers (§7.1).

**Division of proof.** F2 can check, without reading payload bytes: the pair is well-formed (domain types), the pair belongs to the slot's pinned kind-contract version (L1), and — only if the Owner chooses to persist L2 where F2 can read it — that the pair resolves to exactly one recorded definition. F2 cannot prove: that the object exists or is durable, that the digest and length are true, that publication was no-replace, that the bytes conform, which definition or validator the adapter used, or that `verified_at` is truthful. Those rest on the adapter and on later re-verification (R20 §6.2). An L2/L3 pinning that needs an F2 argument or an F2-written column would need a signature or schema change that DL-072 does not allow without a new decision.

**What the evidence does not settle.** Nothing in the repository, R18, R20 or the external sources chooses where L2 or L3 live or who is authorized to publish a format definition. This document therefore does not choose; the choice is Owner-reserved (D-1, D-5). No registry, catalogue, role or configuration is created or implied.

### C2. Versioned repository contract source (files outside the database)

```
ADP --resolve contract file by (kind, version), pin by digest--> repo contract
ADP --F2(args)--> DB   (DB cannot read the repo; cannot verify the claim)
```

- **Authority:** immutable, versioned contract files in the repository. **Verification point:** only in ADP.
- **Problem:** the kind id/version live in the DB (I-1) and the format rules would live in files: **two sources of truth**, which the project rules forbid unless proven necessary. F2 still cannot verify the claim unless a contract digest is also persisted — which is C1 plus a file.
- **Concurrency:** repository changes are not tied to slot pinning unless a digest is recorded per kind version (again a DB column).
- **Verdict:** adds a second authority without removing the need for a DB field. Not recommended.

### C3. Adapter-only validation with a caller assertion

```
any holder of whatever EXECUTE privilege on F2 is eventually granted --F2(args)--> DB   (no way to tell ADP from others)
```

- **Authority:** none persisted. **Verification point:** none in DB.
- **Trust enforcement required (proposed, not existing):** F2 has no proof parameter (DL-072) and no source establishes who may call F2: the CONTRACT-5 text states an intention of a shared `rss_writer` grant that no source implements (I-8). The only enforcement available without changing the signature is a **database privilege boundary**: a dedicated role that alone holds EXECUTE on F2, whose login is held only by ADP, and with F2 not granted to `rss_writer` (no such grant is established today, so the proposal is to *not create* it rather than to revoke it). That is a new role/grant and an operational credential — **a new security mechanism**, and nothing in the repository defines the adapter process that would hold it.
- **Even then:** the DB would trust ADP's statement of both the acceptable format and the byte conformance, and a compromise or bug in ADP is undetectable by F2. DL-073's text requires validation "against the actual artifact-kind contract"; without a persisted contract, there is nothing to validate against.
- **Verdict:** cannot satisfy DL-073 alone. It becomes acceptable only as the *enforcement half* of C1 (§7).

### C4. Database-side payload validation

```
DB --reads payload bytes from STORE--> validates
```

- **Violates R20 §2.1/§18.1 and DL-036** (PostgreSQL never touches payload bytes). It would also need server-side file access or an extension and elevated privileges inside a SECURITY DEFINER writer, and would make F2 depend on storage availability and durability. Not viable.

### Comparison matrix

| Criterion | C1 extended row | C2 repo files | C3 assertion only | C4 DB reads bytes |
|---|---|---|---|---|
| Authoritative source | existing contract table (extended) | files (+ DB id) | none | n/a |
| Who can verify the format pair | **DB (F2)** and ADP | ADP only | nobody | DB |
| Bytes read by PostgreSQL | no | no | no | **yes (forbidden)** |
| Second source of truth | no | **yes** | n/a | n/a |
| Needs F2 contract-text change | yes (one check) | no | no | yes |
| Needs schema change | yes | yes (digest column) | no | yes |
| Needs a new role/grant (none exists for F2) | for sole-caller enforcement | for sole-caller enforcement | **required and insufficient** | yes |
| DL-072 signature kept | yes | yes | yes | yes |
| Meets DL-073 trust condition | **only with sole-caller enforcement** | only with enforcement + DB field | no | violates R20 |

---

## 7. Recommended minimum design (PROPOSED; every element reserved to the Owner)

**Separation of statements.** *Facts* are §3. *Recommendation* is this section. *Reserved decisions* are §9.

### 7.1 Components and order of operations

```
          Producer (not in scope)
                |  request attempt (F1)  -> slot pins (kind, kind_contract_version)
                v
  +---------------------- ADP (the only F2 caller) ----------------------+
  | 1 read slot's pinned kind contract, its accepted format id/version,   |
  |   and (if the Owner pins them, 6A) the exact definition + validator   |
  | 2 write object to staging (ADP-exclusive area)                        |
  | 3 validate the staged bytes against that exact definition with the    |
  |   pinned validator (adapter assertion; F2 cannot see this)            |
  | 4 compute digest + length over the same bytes                         |
  | 5 publish no-replace (R20 18.1), fsync file + directory               |
  | 6 read back the published immutable object; recompute digest/length   |
  |   (and re-run the format check on the read-back object)               |
  | 7 verified_at = end of step 6                                         |
  +---------------------------------+------------------------------------+
                                    | F2(args from steps 1,4,5,6,7)
                                    v
  +--------------------------- PostgreSQL ------------------------------+
  | P0 barrier; fence/attempt checks; F2 checks the supplied format pair  |
  | against the pinned kind-contract row; records the row (DRAFT)         |
  +----------------------------------------------------------------------+
  Trust boundary 1: producer -> ADP (producer cannot call F2)
  Trust boundary 2: ADP -> DB (privilege on F2, not an argument)
  Trust boundary 3: ADP -> STORE (no-replace, immutable objects)
```

### 7.2 The answers the task requires

| Question | Recommendation |
|---|---|
| Is the adapter the only permitted F2 caller? | **Yes.** Without that, the DL-073 condition cannot be shown (C3). |
| How is that enforced? | PROPOSED: by **database privilege**: EXECUTE on F2 held by one dedicated role used only by ADP, and not granted to the shared writer role. No F2/F3 grant exists in any source today (I-8), so this is a design for a grant that has not been approved or written. An in-function membership check could be added as a second line; it is NOT VERIFIED and optional. The signature cannot carry a proof (DL-072). The repository defines no adapter process or login today, so the enforcement has nothing to attach to yet. |
| Which contract is authoritative? | **For the allow-list (L1):** the persisted kind contract for the **slot's pinned** `(artifact_kind_id, kind_contract_version)`, extended with the accepted format contract id/version (C1); not "latest". **For the exact definition (L2) and the validator (L3): not decided** (§6A). A repository file as L2/L3 would be a second source of truth and is an alternative only. |
| How is a contract version immutable? | The table is already append-only in the fixture (`deny_mutation`, I-3); format data added to it or to a child relation would be appended under the same guard. A changed format rule is a **new** kind-contract version; the slot's pinned version never changes. |
| How does validation bind to the published bytes? | ADP validates the object it will register, hashes the same bytes, publishes it immutably, reads it back and re-hashes it; F2 receives that digest/length with the locator and storage generation. The binding is **by ADP's discipline and by object immutability**; PostgreSQL cannot verify it (I-10). Restore-time re-verification (R20 §6.2) is the independent check and is outside F2/F3. |
| What does F2 add beyond recording? | One evaluable check: the supplied format pair must be accepted by the pinned kind contract, else `REJECTED_FORMAT_CONTRACT`. This turns the reserved code into a real result and needs no new code or argument. It proves **membership of a name, not the rules behind the name and not that any validator ran** (§6A). |

### 7.3 Rejected alternatives and why

- C2: a second source of truth that F2 cannot read.
- C3 alone: no persisted contract to validate against; no way for F2 to distinguish callers without a privilege boundary, and then still unverifiable.
- C4: forbidden by R20/DL-036.
- A new generic registry or framework: not shown to be needed; the existing kind-contract table already holds the stage/incremental/spec facts for the same `(kind, version)` key.

### 7.4 What this recommendation does not claim

It does not claim O-2 is closed, that any component exists, that the extension is accepted, or that the byte-level validation can be performed for every kind. It selects no storage backend, filesystem or process host (DL-036), and it names no private location.

---

## 8. Threat and bypass analysis

| Threat | Under the recommended design | Residual |
|---|---|---|
| Direct DB caller bypassing ADP | Prevented only if F2 EXECUTE is held by a dedicated role alone (privilege). No F2/F3 grant is established today, so the prevention depends on a grant that has to be decided and created. | Depends on D-3 being decided and implemented; **today no such boundary exists**. A superuser or the object owner is outside this control. |
| Stale or wrong contract version | F2 checks against the slot's pinned version; ADP must read the pinned version, not the latest. | ADP bug reading "latest" would be caught only if the pair mismatches the pinned row. |
| Wrong format id/version in the call | `REJECTED_FORMAT_CONTRACT` from F2's own check. | None for acceptability; bytes may still not conform if ADP is wrong. |
| Payload substituted after validation | No-replace publication plus immutable objects; ADP validates and hashes the published read-back object. A storage generation change must produce a new locator/generation pair. | Storage guarantees are NOT VERIFIED on the target host (R20 §18.1 test requirement). |
| Digest or length mismatch | ADP computes both over the same read-back bytes; F2 records them. | F2 cannot detect a false digest (I-10); restore-time re-verification is the check. |
| Publication race (two publishers, same name) | No-replace primitive: one succeeds, the other gets an explicit conflict (R20 §18.1). | Needs the actual-host test. |
| Concurrent F2 attempts for one slot | Slot lock and fence (F1/F2 lock order); stale fence cannot register (R20 §2.1). The payload-owner index catches an identical locator pair registered twice (SQLSTATE 23505, CONTRACT-5 §3.2). | Same bytes under different locators are not detected. |
| Adapter crash between publish and F2 | The object exists and is unregistered (orphan); R20 §2.1 allows later bounded adoption only after independent re-verification. Retrying F2 with the same arguments follows the DL-072 replay rule. | Orphan cleanup policy is not defined here (UNKNOWN). |
| Adapter retry after a result that the same input cannot fix | By analogy with E-8/E-10 (not an Iceberg rule): the adapter retries only results that refreshed state can resolve and must treat `REJECTED_FORMAT_CONTRACT` and conflict-hold results as non-transient, without looping. | An adapter retry policy is an implementation topic, not specified. |
| Kind version with no accepted format | F2 rejects every call for it; no silent default. | A kind contract must be issued before use (D-2). |

---

## 9. Open questions and Owner decision list (all reserved; none is decided here)

| ID | Decision | Options / note |
|---|---|---|
| D-1 | Authority location for (a) the kind-to-format allow-list L1, (b) the immutable format definition L2, (c) the validator identity/version L3 | PROPOSED for L1: extend the accepted kind contract (C1). L2 and L3 are **not recommended to a location**: alternatives are in §6A; the repository evidence does not decide them. C2 would add a second source of truth. |
| D-2 | Shape of the extension and who may create kind-contract rows | Exactly one format per kind-contract version (two columns) or several (append-only child relation). Also: there is **no production path** that creates kind-contract rows today (I-4); who creates them, by which reviewed path? |
| D-3 | Sole-caller enforcement | Decide the F2/F3 grant at all (none is approved or implemented), and whether a dedicated role holds EXECUTE on F2 alone instead of the shared writer role; decide whether F3 and the other writers also move to it. This is a new role/grant and a credential custody question. |
| D-4 | Does F2 gain the evaluable format check (changing CONTRACT-5 §7 for that row)? | Without it, the DB records an unverifiable pair and DL-073's "validate against the actual contract" rests on the adapter alone. |
| D-5 | Meaning of "validated" per kind, and how a validator change is versioned | Full parse against the format definition, or a weaker structural check; who defines it per kind; whether a validator upgrade that could change a verdict requires a new format version. Not defined anywhere in the repository. |
| D-6 | Adapter identity and process boundary | Which component is the adapter, who may run it, how its credential is held. The repository defines none. Host or filesystem choice stays outside this task and DL-036. |
| D-7 | Evidence required to close O-2 | What counts as "positively identified from repository evidence" once a design is chosen: an implemented adapter path, a catalog/grant check, and an actual-host publication test? |

Questions that need an Owner decision before any implementation: D-1 to D-6. D-7 fixes the closing standard.

---

## 10. Claims that remain NOT VERIFIED

1. Statements in §5 for E-1…E-7 are as summarized by the fetch tool and are NOT VERIFIED against raw page text; E-3/E-4 source files were read through the raw-content host at the pinned SHA, still as tool summaries; Iceberg spec content past character 100000 was not read. Verified by the independent review of R66-R1 (not by the implementer): issue #15001 state, closure time, closer and reason; the Iceberg pinned commit's author name and timestamp; PR #15126 merge data, the five changed paths and the exact source and test reads at the merge SHA (E-10). Metadata for E-9 and E-10 and the comments in E-8 were also read by the implementer through the public API, as summarized by the fetch tool.
2. That the lakeFS hook mechanism in E-1 ever shipped as described.
3. Whether the target filesystem supports the required no-replace publication and fsync ordering (R20 §18.1; no actual-host test exists in the repository).
4. Whether an in-function role-membership check is workable inside the SECURITY DEFINER writers.
5. Whether a kind needs more than one accepted format per contract version.
6. PL/pgSQL, locking and deferred-trigger behavior referenced from CONTRACT-5 are unchanged from its own NOT VERIFIED items; this report adds none.
7. That the fixture's immutability guard on the kind-contract table is present in any installed schema beyond the fixture and the Lab cluster loaded from it.
8. Whether any installed RSS schema grants F2/F3 to any role (no F2/F3 source exists; I-8).
9. Where the exact format definition (L2) and the validator identity (L3) should live and be pinned, and whether any location could be enforced without a signature or schema change (§6A).
10. Whether any component outside the repository (not tracked, not documented here) already plays the adapter role. The O-2 condition requires repository evidence; none was found.

---

## 11. What this document does not do

It creates no schema, table, column, role, grant, credential, service, adapter, registry or configuration; edits no F2/F3 signature, result code or accepted decision (DL-072, DL-073, DL-059, DL-063 untouched); changes no state or decision document; ran no code, SQL, database, Lab, runtime or test; read no payload bytes or private data; and does not mark O-2 closed or F2/F3 implementation-ready. The design has received independent review by ChatGPT (R66-R1 and R66-R1-C1, as recorded in the revision notes at the top); that review is not Owner acceptance, does not close O-2 and is not production approval. The recommendation stays PROPOSED and D-1 to D-7 stay Owner-reserved.

**Recommended next action:** the Owner answers D-1 to D-6 and fixes the D-7 closing standard; then one bounded documentation task revises the F2 contract text (§7 row, if D-4 is approved) and records the sole-caller boundary. No implementation before then.
