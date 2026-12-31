# V3-RESEARCH-ARCH-001-R66 — Trusted publication boundary and artifact-kind format-contract source: design and evidence

**Status:** PROPOSED design/evidence document. It is NOT an Owner decision, NOT an acceptance of anything, and does NOT close DL-073 O-2. It authorizes no implementation, schema, role, grant or configuration.
**Task:** V3-RESEARCH-ARCH-001-R66 (documentation/design only; no code, SQL, database, Lab, runtime or test activity).
**Execution-start HEAD:** `2b699fbae941929c19e3f38610079ce8c60d7299` (parent `561b32db7fe3f6955f2e29ed1f2e6707d4e07920`, the base named in the task; the task file is the added commit).
**Authority read:** DL-072, DL-073, DL-036, DL-044, DL-059, DL-063; R20 §§2.1, 2.2, 18.1; R18 (artifact-kind identity dimension, line 43); R65-R3 CONTRACT-5 §§1, 7, 7.2, 8; SQL fixture and F1 source named below. R43 is reference-only and is not used as a source.

Status vocabulary is used literally: OWNER-ACCEPTED, PROPOSED, NOT DECIDED, VERIFIED (source read), NOT VERIFIED, UNKNOWN, OPEN, BLOCKED.

---

## 1. Executive finding

1. **O-2 stays BLOCKED.** At the start HEAD there is no trusted publication adapter or caller, no persisted format id/version authority, no enforceable F2 access boundary and no production producer of kind-contract rows (§3). This report designs one path; designing it does not satisfy DL-073's evidence condition. Only repository evidence of an existing adapter/caller and source would, and none exists.
2. **The smallest design that can meet DL-073 has three parts, and all three need an Owner decision because each is a new mechanism** (§7): (a) the accepted `artifact_kind_contract` is extended so it states which format contract id/version a kind-contract version accepts; (b) the adapter is made the only holder of EXECUTE on F2 by a database privilege, not by a convention; (c) the adapter validates the bytes it actually published and passes the matching digest, length, locator and storage generation to F2.
3. **Caller assertion alone cannot satisfy the condition.** F2's fixed signature (DL-072) has no proof parameter, and every writer function is granted to one shared role. F2 therefore cannot tell the adapter from any other holder of that role (§6, option C3).
4. **Database-side payload validation is not viable.** It would make PostgreSQL read payload bytes, which R20 §2.1/§18.1 and DL-036 forbid (§6, option C4).
5. **External practice supports the shape, not the answer.** Iceberg and delta-rs show the authority checking declared identity and requirements at commit and relying on atomic storage; lakeFS shows an authority-side pre-commit gate (a proposal, not shipped behavior). None of the three validates payload bytes against a registered format contract inside the commit authority (§5). That last point is this author's reading of the sources, not a statement in them.
6. **Recommended next action:** Owner decisions D-1 to D-7 (§9), then one bounded contract-revision task. No implementation task before that.

---

## 2. Method and limits

- Repository searches were run with `git grep` at the start HEAD over tracked files, excluding `history/` (the frozen baseline). Commands and counts are in §3.2 and in the Channel B report.
- An import, document reference or fixture helper is not treated as proof of a runtime caller.
- External pages were read with a fetch tool that returns a **model-written summary of each page, not the raw text**. Statements in §5 are therefore as summarized and are NOT VERIFIED against the full source text. Where a page was truncated or silent on a point, §5 says so. Some pages were read through the raw-content host of the same repository at the same pinned commit because the primary host was rate-limited; the commit is identical.
- Commit authors and dates for the three pinned commits could not be retrieved in this session (the repository-API route was not available and was not enabled for this task). They are marked UNKNOWN. Issue and pull-request authors/dates come from the issue and PR pages.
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
| I-8 | Is there a trusted DB identity separate from other callers? | **No.** Fixture roles are `rss_owner`, `rss_writer`, `rss_reader`, `rss_conflict_operator`, `rss_restore_operator`, all `NOLOGIN`. The only function grant in the fixture grants F4 to `rss_writer`. Every writer in the accepted design is `EXECUTE`-granted to `rss_writer` (CONTRACT-5 §1). No adapter role, login or credential is defined anywhere. | `sql/r56c2_f4_fixture_a_roles_schema.sql` lines 2–6; `sql/r56c2_f4_fixture_c_grants.sql` lines 5–10; CONTRACT-5 §1 |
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
| E-1 | lakeFS `design/open/zero-deployment-hooks.md` @ `d373230b…` | **PROPOSAL** ("open" directory; the page itself shows no author or date) | UNKNOWN (not shown; commit metadata not retrievable) | `pre` hooks validate metadata/schema before commit or merge; validation runs inside the server in a sandboxed embedded Lua VM; external execution was rejected for operational and security reasons. | Not evidence that the mechanism shipped. The page does not address client bypass or define failure semantics (per the fetched summary). |
| E-2 | lakeFS `examples/hooks/commit_metadata_validator.lua` @ `d373230b…` | **IMPL (example script)** | UNKNOWN | Checks that named commit-metadata keys exist and match a regular expression; fails by raising an error; its contract (keys, patterns) comes from a hook declaration in the repository. It checks metadata only, not object bytes. | An example, not proof of production behavior. |
| E-3 | delta-rs `crates/core/src/operations/update_table_metadata.rs` @ `1ac7f082…` | **IMPL** | UNKNOWN | Validation (name 1–255 chars, description ≤ 4000, at least one field) runs before any action is planned or committed; failure returns an error and writes nothing; commit goes through a shared commit routine. | Validates two simple fields; says nothing about format contracts. Conflict handling is not visible in this file. |
| E-4 | delta-rs `crates/core/src/logstore/mod.rs` @ `1ac7f082…` | **IMPL (with doc comments)** | UNKNOWN | Correctness is stated to depend on the backend providing atomic visibility, mutual exclusion on version creation, and consistent listing. The default commit path moves a temporary file into place with "rename if not exists" and turns failure into "version already exists"; stores with atomic put-if-absent use a conditional put. | Commit-level retry logic is not described in this file (only abort retries). |
| E-5 | Apache Iceberg `format/spec.md` @ `f7ea0116…` | **SPEC** | UNKNOWN (project spec) | A commit atomically swaps the table metadata pointer; writers are optimistic and must re-validate on a changed base; schema changes get unique schema ids; files are immutable once written. | The page was cut at 100000 of 322373 characters; manifest content-hash/size fields were not confirmed. Put-if-absent is not discussed in the visible part. |
| E-6 | Iceberg `docs/docs/rest-protocol.md` @ `f7ea0116…` | **DOC/SPEC** | UNKNOWN | A commit carries **requirements** (what must still hold) and **updates**; the server checks every requirement against current metadata and applies updates only if all hold. Optional idempotency key lets a retry after a lost response return the original outcome. | Error-code names (409/5xx) and `assert-*` names were not in the fetched view; not confirmed. |
| E-7 | Iceberg `docs/docs/reliability.md` @ `f7ea0116…` | **DOC** | UNKNOWN | Commit = atomic replace of the metadata path; on a lost race the writer rebuilds from current state and, if its stated assumptions still hold, re-applies; otherwise the operation fails. | The ambiguous "commit state unknown" case is not addressed on this page. |
| E-8 | Iceberg issue #15001 | **ISSUE** | opened by `agnes-xinyi-lu`, 2026-01-08; state open (per the page); reported against Iceberg 1.6.1 with Spark | Concurrent commits to different branches/WAP writes through a REST catalog hit a **validation error that clients do not retry** (sequence number conflict), because no requirement guarded the shared sequence counter and the check ran after requirement checks passed. Proposed fix: a new requirement so the conflict surfaces as a retryable commit failure. No maintainer reply was visible on the page. | A contributor report; not independently reproduced. |
| E-9 | Iceberg PR #15002 (linked from E-8) | **PR** | `agnes-xinyi-lu`, 2026-01-08; **closed** (per the page) | Adds a last-sequence-number requirement so the conflict is classified as retryable; adds a concurrency test of 50 commits over 5 branches. On 2026-01-16 reviewer Russell Spitzer asked for a mailing-list thread on the spec change; on 2026-01-17 the author replied none existed yet and sought maintainer opinion. | Closed, so not evidence of adopted behavior. This is the concrete contributor-authored discussion required by the task; its outcome beyond the page is UNKNOWN. |

**Comparison by the task's questions** (this is the author's synthesis of E-1…E-9):

| Question | lakeFS (E-1, E-2) | delta-rs (E-3, E-4) | Iceberg (E-5…E-9) |
|---|---|---|---|
| Validation location and authority | In the server, before commit (proposal) | In the client library, before the commit routine | In the catalog/commit authority, as requirements checked at commit |
| Source of contract identity/version | Hook declaration in the repository | Table metadata and protocol in the log | Unique schema ids and metadata in the table metadata file |
| Preventing bypass by untrusted clients | Not addressed in the proposal | The library is the validator; a different writer is trusted only if it follows the protocol (store-level atomicity still protects log versions) | Server checks requirements; the client cannot skip them |
| Tie of validated data to committed identity | Not shown | Commit actions bound to a log version created exclusively | Metadata pointer swap commits the exact metadata tree; files immutable |
| Atomic publication / concurrent writers | Not shown | Atomic visibility + mutual exclusion per version | Atomic pointer swap, optimistic retry with re-validation |
| Failure classification | Hook error | Metadata error before any write; "version already exists" on collision | Conflict (retryable) versus validation error (not retried); E-8/E-9 show a misclassification cost |
| Cost / tradeoff | Sandbox and scripting burden | Correctness depends on store guarantees | Requirement design must anticipate shared counters |

**Patterns taken (as evidence, not authority over Pi Shadow):**
1. The authority that commits checks the *declared identity* against its own state at commit time instead of trusting the client (E-6, E-7). Pi Shadow's analogue is F2 checking the format identity against the persisted kind contract.
2. Correctness of publication rests on a storage-level exclusive/no-replace primitive (E-4, E-5). Pi Shadow already requires this (R20 §18.1).
3. Retry classification matters: a rejection that can never succeed on retry must not look like a retryable conflict (E-8, E-9). Pi Shadow's analogue: `REJECTED_FORMAT_CONTRACT` and a stale-fence refusal are not transient and the adapter must not blindly retry them.
4. None of E-1…E-9 shows the commit authority reading payload bytes to check a registered format. Reading bytes is a client/adapter job in these systems, if done at all.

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

- **Authority:** the accepted `artifact_kind_contract` (immutable in the fixture, I-3), extended. **Verification point:** inside F2 (membership of the supplied pair) and in ADP (byte validation) — two different things.
- **Trust boundary:** DB checks acceptability itself; only byte conformance and digest/length truth rest on ADP.
- **Failure modes:** unknown/unaccepted pair → `REJECTED_FORMAT_CONTRACT` (code already fixed by DL-072; today it has no evaluable condition). Kind version with no format rows → every F2 call for it is rejected (fail closed).
- **Concurrency:** the slot already pins `kind_contract_version` (I-1); a newer kind version cannot alter a reserved slot. Rows are append-only, so a read never races an update.
- **Changes needed:** (i) schema addition: either two columns on the kind-contract table (if exactly one format per kind-contract version) or one append-only child relation keyed to the kind-contract primary key (if several); (ii) a production path to create kind-contract rows (none exists, I-4); (iii) F2 gains one evaluable check — a **change to the F2 contract text** (CONTRACT-5 §7 row "Format contract id/version"), not to its signature or result codes.
- **Operational cost:** one small table or two columns; no new service; migration only for new kind-contract versions (existing rows are immutable and carry no format; they would have to be re-issued as new versions, not edited).
- **Signature compatibility:** preserved (DL-072).
- **Needs a new persistence/security mechanism?** A schema extension of an accepted source of truth, not a second source. Still reserved to the Owner (new persistence, change to accepted contract).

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
any rss_writer holder --F2(args incl. format id/version)--> DB   (no way to tell ADP from others)
```

- **Authority:** none persisted. **Verification point:** none in DB.
- **Trust enforcement required:** F2 has no proof parameter (DL-072) and all writers share `rss_writer` (I-8). The only enforcement available without changing the signature is a **database privilege boundary**: a dedicated role that alone holds EXECUTE on F2, whose login is held only by ADP, with `rss_writer` revoked from F2. That is a new role/grant and an operational credential — **a new security mechanism**, and nothing in the repository defines the adapter process that would hold it.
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
| Needs role/grant change | for sole-caller enforcement | for sole-caller enforcement | **required and insufficient** | yes |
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
  | 1 read slot's pinned kind contract + its accepted format id/version   |
  | 2 write object to staging (ADP-exclusive area)                        |
  | 3 validate the staged bytes against that format contract              |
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
| How is that enforced? | By **database privilege**: EXECUTE on F2 held by one dedicated role used only by ADP, and not by `rss_writer`. An in-function membership check could be added as a second line; it is NOT VERIFIED and optional. The signature cannot carry a proof (DL-072). The repository defines no adapter process or login today, so the enforcement has nothing to attach to yet. |
| Which contract is authoritative? | The persisted kind contract for the **slot's pinned** `(artifact_kind_id, kind_contract_version)`, extended with the accepted format contract id/version (C1). Not "latest" and not a repository file. |
| How is a contract version immutable? | The table is already append-only in the fixture (`deny_mutation`, I-3); format data added to it or to a child relation would be appended under the same guard. A changed format rule is a **new** kind-contract version; the slot's pinned version never changes. |
| How does validation bind to the published bytes? | ADP validates the object it will register, hashes the same bytes, publishes it immutably, reads it back and re-hashes it; F2 receives that digest/length with the locator and storage generation. The binding is **by ADP's discipline and by object immutability**; PostgreSQL cannot verify it (I-10). Restore-time re-verification (R20 §6.2) is the independent check and is outside F2/F3. |
| What does F2 add beyond recording? | One evaluable check: the supplied format pair must be accepted by the pinned kind contract, else `REJECTED_FORMAT_CONTRACT`. This turns the reserved code into a real result and needs no new code or argument. |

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
| Direct DB caller bypassing ADP | Prevented only if F2 EXECUTE is held by the dedicated role alone (privilege). A holder of the shared writer role cannot call F2. | Depends on D-3 being decided and implemented; **today no such boundary exists**. A superuser or the object owner is outside this control. |
| Stale or wrong contract version | F2 checks against the slot's pinned version; ADP must read the pinned version, not the latest. | ADP bug reading "latest" would be caught only if the pair mismatches the pinned row. |
| Wrong format id/version in the call | `REJECTED_FORMAT_CONTRACT` from F2's own check. | None for acceptability; bytes may still not conform if ADP is wrong. |
| Payload substituted after validation | No-replace publication plus immutable objects; ADP validates and hashes the published read-back object. A storage generation change must produce a new locator/generation pair. | Storage guarantees are NOT VERIFIED on the target host (R20 §18.1 test requirement). |
| Digest or length mismatch | ADP computes both over the same read-back bytes; F2 records them. | F2 cannot detect a false digest (I-10); restore-time re-verification is the check. |
| Publication race (two publishers, same name) | No-replace primitive: one succeeds, the other gets an explicit conflict (R20 §18.1). | Needs the actual-host test. |
| Concurrent F2 attempts for one slot | Slot lock and fence (F1/F2 lock order); stale fence cannot register (R20 §2.1). The payload-owner index catches an identical locator pair registered twice (SQLSTATE 23505, CONTRACT-5 §3.2). | Same bytes under different locators are not detected. |
| Adapter crash between publish and F2 | The object exists and is unregistered (orphan); R20 §2.1 allows later bounded adoption only after independent re-verification. Retrying F2 with the same arguments follows the DL-072 replay rule. | Orphan cleanup policy is not defined here (UNKNOWN). |
| Adapter retry after a non-retryable result | Per E-8/E-9: the adapter must treat `REJECTED_FORMAT_CONTRACT`, stale-fence and conflict-hold results as non-transient and must not loop. | An adapter retry policy is an implementation topic, not specified. |
| Kind version with no accepted format | F2 rejects every call for it; no silent default. | A kind contract must be issued before use (D-2). |

---

## 9. Open questions and Owner decision list (all reserved; none is decided here)

| ID | Decision | Options / note |
|---|---|---|
| D-1 | Authority location for accepted format id/version | C1 (extend the accepted kind contract) as recommended, or a different location. Note C2 creates a second source of truth. |
| D-2 | Shape of the extension and who may create kind-contract rows | Exactly one format per kind-contract version (two columns) or several (append-only child relation). Also: there is **no production path** that creates kind-contract rows today (I-4); who creates them, by which reviewed path? |
| D-3 | Sole-caller enforcement | Approve a dedicated role holding EXECUTE on F2 alone, with F2 revoked from the shared writer role; decide whether F3/F1/F4 also move to it. This is a new role/grant and a credential custody question. |
| D-4 | Does F2 gain the evaluable format check (changing CONTRACT-5 §7 for that row)? | Without it, the DB records an unverifiable pair and DL-073's "validate against the actual contract" rests on the adapter alone. |
| D-5 | Meaning of "validated" per kind | Full parse against the format contract, or a weaker structural check; who defines it per kind. Not defined anywhere in the repository. |
| D-6 | Adapter identity and process boundary | Which component is the adapter, who may run it, how its credential is held. The repository defines none. Host or filesystem choice stays outside this task and DL-036. |
| D-7 | Evidence required to close O-2 | What counts as "positively identified from repository evidence" once a design is chosen: an implemented adapter path, a catalog/grant check, and an actual-host publication test? |

Questions that need an Owner decision before any implementation: D-1 to D-6. D-7 fixes the closing standard.

---

## 10. Claims that remain NOT VERIFIED

1. Every statement in §5 is as summarized by the fetch tool and is NOT VERIFIED against the raw page text; commit authors/dates of E-1…E-7 are UNKNOWN; Iceberg spec content past character 100000 was not read.
2. That the lakeFS hook mechanism in E-1 ever shipped as described.
3. Whether the target filesystem supports the required no-replace publication and fsync ordering (R20 §18.1; no actual-host test exists in the repository).
4. Whether an in-function role-membership check is workable inside the SECURITY DEFINER writers.
5. Whether a kind needs more than one accepted format per contract version.
6. PL/pgSQL, locking and deferred-trigger behavior referenced from CONTRACT-5 are unchanged from its own NOT VERIFIED items; this report adds none.
7. That the fixture's immutability guard on the kind-contract table is present in any installed schema beyond the fixture and the Lab cluster loaded from it.
8. Whether any component outside the repository (not tracked, not documented here) already plays the adapter role. The O-2 condition requires repository evidence; none was found.

---

## 11. What this document does not do

It creates no schema, table, column, role, grant, credential, service, adapter, registry or configuration; edits no F2/F3 signature, result code or accepted decision (DL-072, DL-073, DL-059, DL-063 untouched); changes no state or decision document; ran no code, SQL, database, Lab, runtime or test; read no payload bytes or private data; and does not mark O-2 closed or F2/F3 implementation-ready. It has not been independently reviewed.

**Recommended next action:** the Owner answers D-1 to D-6; then one bounded documentation task revises the F2 contract text (§7 row, if D-4 is approved) and records the sole-caller boundary. No implementation before then.
