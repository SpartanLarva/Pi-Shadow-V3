# V3-RESEARCH-ARCH-001-R66-R2 — Integrated publication architecture proposal

**Task:** V3-RESEARCH-ARCH-001-R66-R2 (Channel A file `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R66-R2_2027-01-01_integrated-publication-architecture-proposal.md`)
**Date:** 2027-01-01
**Base / execution-start HEAD:** `924092e1670d7389a17bddefa7adaa54f155c8e7` (task commit; parent and task base `484db2d4829f4f9888493c7a01021ea3c0e31fae`)
**Status of this document:** PROPOSED. A research/architecture proposal only. It is not an Owner decision, records no accepted decision, edits no accepted contract and authorizes no implementation, SQL/DDL, database, Lab, runtime, test, host inspection or Production activity. O-2 stays **BLOCKED**.
**Predecessors (unchanged, not edited):** `reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md` (R66 and its corrections), R65-R3 CONTRACT-5, R18, R20.

Status vocabulary is used literally: OWNER-ACCEPTED, PROPOSED, NOT DECIDED, VERIFIED (source read at the base), NOT VERIFIED, UNKNOWN, BLOCKED. Source facts are tagged **[S: path, lines/section]**, accepted-decision facts **[D: DL-nnn]**, proposals **[P]**.

**Delegation.** The task text states that the Owner delegated routine technical/architectural analysis and recommendation to ChatGPT and Claude. The Owner's message is not stored in this repository; its wording is NOT VERIFIED here and the delegation is taken only as the task states it. It does not reach the matters reserved in `CLAUDE.md` §3 (architecture/policy changes to accepted decisions, new persistence or source-of-truth mechanisms, production-affecting actions, secrets). Section 9 lists exactly which items remain reserved and why.

---

## 1. Executive recommendation

1. **One logical publication boundary.** A single dedicated publication identity (the "publication role") is the only database principal holding EXECUTE on **both** F2 `rss.register_generation` and F3 `rss.finalize_generation`. The publication adapter runs under that identity. Restricting F2 alone would leave F3 as a second finalization authority (§6). F1, F4, F5 and F6 keep their existing grant intent and are not moved.
2. **Format authority = a bounded extension of the existing kind-contract authority, not a new registry.** Two append-only child relations of `rss.artifact_kind_contract`: an immutable **format-set revision** per `(artifact_kind_id, contract_version)` and its **members** `(format_contract_id, format_contract_version, definition digest)`. The kind-contract row itself is not changed, so R18 semantic identity and `artifact_key` are untouched when a physical representation is added (§5).
3. **F1 pins, F2 checks, no signature changes.** F1 copies the then-latest sealed revision number into the slot row (an immutable internal column); F2 checks exact membership of `(p_format_contract_id, p_format_contract_version)` in the slot's pinned revision and returns the already-defined `REJECTED_FORMAT_CONTRACT` (§5.4). Existing slots cannot be widened or narrowed by later revisions.
4. **L1/L2/L3 form one digest chain with one source of truth per fact (§4).** L1 (allow-list) is the database revision and members. L2 (exact definition) is a content-addressed, versioned repository file; the member row stores its SHA-256, so the definition is identified by content, never by tag or branch. L3 (validator) is named by the L2 file as a validator contract id/semantic version, and the adapter's release manifest pins the allowed validator builds. F2 can check L1 only; L2 and L3 execution cannot be proven to F2 (DL-072 has no proof parameter) and are evidenced adapter-side and at the O-2 gate (§4.4, §8).
5. **Validation (D-5) is syntax, structure, kind-specific semantic conformance to the pinned L2, validator identity, and binding to the exact object generation (§7).** Read-back by digest and length against the validated bytes is sufficient; a second semantic parse is not required (§7.3).
6. **DL-073 successor (§3).** The temporal clause "the trusted adapter/caller already exists, identified from repository evidence" cannot be met and must not be weakened. Propose to supersede only that clause with a controlled development path, keep O-2 BLOCKED until the evidence gate of §8 passes on actual source, catalog, host and runtime evidence, and keep everything else in DL-073 (O-1, DL-074, signatures/result codes, no payload I/O in PostgreSQL, no unvalidated caller assertion, no production authority).
7. **O-2 closing standard (D-7) is an evidence gate (§8)** with four separate evidence classes (source, catalog, host, runtime/test), independent review and preserved raw evidence. Design text or unit tests alone cannot close O-2.
8. **Next action:** one Owner decision package covering the reserved items S-1…S-7 (§9), then bounded non-production work in the order of §10. Nothing is implemented before that.

---

## 2. Source-traced baseline and exact constraints

Read directly at the base commit. Items not re-read are marked.

| # | Fact | Source |
|---|---|---|
| B-1 | F2/F3 signatures and the result-code set are fixed; F2 has no parameter that carries proof of validation, validator identity or a definition digest. | [D: DL-072]; CONTRACT-5 §1, §2 |
| B-2 | O-2 = Option C under a strict evidence condition; the existing adapter/caller and authoritative source must be identified from repository evidence, otherwise format validation stays blocked; no new registry is invented; the condition is "not evidence that an adapter exists". | [D: DL-073 (2)]; CONTRACT-5 §7.2 |
| B-3 | O-1 and the conflict-reference selector are decided (all-state comparison; smallest id among differing-digest generations). | [D: DL-073 (1), DL-074] |
| B-4 | F2 decided details relevant here: native 23505 for the payload-owner index (O-3), recovery link (O-4), scope matrix (O-5), seam version (O-6), F3 unknown id → `REJECTED_NO_SUCH_ATTEMPT` (O-7), field mapping, exact replay returns current persisted truth (O-8). `REJECTED_FORMAT_CONTRACT` is an ordinary refusal row with all other fields NULL. | [D: DL-075, DL-076]; CONTRACT-5 §2.1 line 136 |
| B-5 | F2 order: P0 first; `F2-6` replay before state checks; `F2-11` metadata against the kind contract; format part currently BLOCKED and "not performed or downgraded". | CONTRACT-5 §4 (F2-0…F2-15), §7, §7.2 |
| B-6 | F3 finalizes a DRAFT generation (F3-1…F3-11): fence, exact finalized replay, attempt/slot/generation state, parent lineage, eligibility (PARTIAL/unreconciled COMPOSED refused). F3 relies on the F2 attestation and does not re-verify payload. | CONTRACT-5 §5, §8 last paragraph |
| B-7 | Fence tokens are staleness guards, "not an authorization". | CONTRACT-5 §4 F2-9 |
| B-8 | PostgreSQL never reads payload bytes. Atomic no-overwrite publication (not ordinary `rename(2)`), file and directory fsync and read-back verification belong to the trusted adapter before F2. A stale attempt can never finalize even if its upload succeeded. | [D: DL-036]; R20 §2.1, §13, §18.1; CONTRACT-5 §8 |
| B-9 | R20 adoption of an orphan payload requires exact identity, exact digest, length, kind and representation/format contract, current fence, no hold, never from a QUARANTINED source. Post-restore reconciliation re-verifies digest and length and quarantines mismatches. | R20 §2.2 items 1–7, §6.2 |
| B-10 | DL-044: no finalized-artifact replacement; different digest for the same `artifact_key` is a conflict. | [D: DL-044] |
| B-11 | DL-059/DL-063: P0 `rss.barrier_open()` first; writers are drained before the barrier opens. | [D: DL-059, DL-063] |
| B-12 | R18 §3 lists "artifact kind and contract; logical payload/schema contract version" as a semantic identity dimension; R18 §4 lists physical format/codec/version as representation metadata that does not by itself define the semantic request; R18 §5 reuse requires the kind and logical contract version to match. | R18 §3, §4, §5 item 1 |
| B-13 | `rss.artifact_kind_contract`: PK `(artifact_kind_id, contract_version)`; no format columns; listed in the immutable (`deny_mutation`) table set; no production producer; three test/fixture insert sites. | `sql/r56c2_f4_fixture_b_tables_functions.sql` lines 2–18, 689–699; R66 §3.1 I-2…I-4 (re-read here: lines 2–18 and 693–699) |
| B-14 | `rss.artifact_publication_slot` copies `artifact_kind_id`, `kind_contract_version`, `stage_bearing`, `supports_incremental`, `spec_binding` and has a composite FK to the kind contract; `artifact_key = sha256(canonical_request)`. F1 compares the request against slot columns and opens an `IDENTITY_CONFLICT` hold on any difference (list includes `kind_contract_version`, not any pin). | fixture B lines 214–237; `sql/rss_reserve_artifact_attempt.sql` lines 81–91, 185–194, 225–236 |
| B-15 | `rss.artifact_generation` has NOT NULL `format_contract_id`/`format_contract_version` (domains `opaque_ref`, `version_label`) and no table states which pairs are acceptable. | fixture B lines 300–330; CONTRACT-5 §1 |
| B-16 | The only function-level `GRANT EXECUTE` in the installed fixtures is F4 to `rss_writer`. No source grants F2 or F3 to any role (F2/F3 have no source at all). CONTRACT-5 §1 states a grant intention to `rss_writer` that DL-072 did not approve. | `sql/r49_f4_fixture_3_grants.sql:11`, `sql/r56_f4_fixture_2_grants.sql:10`, `sql/r56c2_f4_fixture_c_grants.sql:9`; R66 §3.1 I-8 |
| B-17 | No adapter, storage abstraction, no-replace publication code or format authority exists in the repository. | R66 §3.1 I-6, I-7, §3.2; CONTRACT-5 §7.2 (not re-searched in this task; no new search was authorized beyond reading) |
| B-18 | Domains: `opaque_ref` `^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$`; `version_label` `^[A-Za-z0-9][A-Za-z0-9._+-]{0,63}$`; `digest_alg_id` only `sha256`; `digest_bytes` 16–64 octets. | `sql/r56c2_f4_fixture_a_roles_schema.sql` lines 17–21 |

**Hard constraints that this proposal keeps:** no signature, result code, lock order, P0 barrier, territory invariant, DSL behavior, Factory role, scientific/economic separation, production gate or DL-044 rule is changed; no payload bytes reach PostgreSQL; no unvalidated caller assertion is accepted as validation; no secret, host, account or path appears in the public repository.

**Not re-read in this task:** R64 §3 (read only by search at line 88), R43 (reference only), earlier superseded F2/F3 drafts.

---

## 3. DL-073 successor proposal (O-2) — nothing here is accepted

### 3.1 The gap
DL-073 (2) makes O-2 conditional on identifying, from repository evidence, an **existing** trusted adapter/caller and an **authoritative kind-contract source**. The base has neither (B-13, B-15, B-16, B-17). The condition cannot be satisfied by design work, and it must not be weakened into a caller assertion. This document claims no existing path.

### 3.2 What a successor would supersede and what stays
| Clause of DL-073 (2) | Proposed disposition |
|---|---|
| "the already-authorized trusted publication adapter/caller must validate the format contract id/version against the actual artifact-kind contract before invoking F2, and F2 records that validated assertion" | **Kept**, strengthened: the validation is against the pinned format-set revision (L1) and its content-addressed definition (L2), and F2 additionally checks L1 membership itself (§5.4). |
| "the existing trusted adapter/caller and the authoritative kind-contract source must be identified from repository evidence; if no such existing path/source can be verified, format validation stays blocked" | **Superseded in its temporal part only.** Replace "already exists and is identified" by: the architecture and contract are approved by a successor decision; the adapter and the authoritative source are then implemented in the approved non-production scope; **O-2 stays BLOCKED** until the §8 evidence gate passes on the actual source, catalog, host and runtime evidence; the existence of files or tests is never itself evidence of completion. |
| "no new registry is invented" | **Interpreted, not removed.** The format-set relations are a bounded child extension of the existing kind-contract authority (keyed by its primary key, written by the same reviewed path, immutable by the same guard). They do not form a general format or schema registry. Whether that interpretation is acceptable is Owner-reserved (S-1, S-2). |
| "must not be downgraded to an unvalidated caller assertion" | **Unchanged.** |
| O-1, DL-074, F2/F3 signatures, DL-072 result-code set, DL-075/DL-076 | **Unchanged.** |
| PostgreSQL never reads payload bytes (DL-036) | **Unchanged.** |
| No production authority; Human Approval and `approve.py` remain the only production gate | **Unchanged.** |

### 3.3 Why this is not pretending
The successor changes the *order* of evidence (design, then implementation, then evidence), not its *standard*. The standard is the O-2 closing gate (§8), which is stricter than "a path exists".

---

## 4. L1 / L2 / L3 — one chain, one source of truth per fact

| Layer | What it is | Where it lives [P] | Single source of truth for | F2 can check from persisted state? |
|---|---|---|---|---|
| **L1** | Accepted `(format_contract_id, format_contract_version)` pairs per kind-contract version | Database: append-only format-set revision and member rows (§5) | Which pairs are acceptable for a slot | **Yes** (exact membership in the slot's pinned revision) |
| **L2** | Exact immutable format definition: structure, types, units, completeness and kind-specific semantic conformance rules | A versioned repository file, identified by its **SHA-256 content digest**, stored in the member row | The *content* of the rules (bytes); the DB holds only the digest | **Only the digest's presence** (F2 knows the member row exists); not that the adapter used it |
| **L3** | Validator implementation permitted to evaluate L2 | The L2 file names a **validator contract id and semantic version** (covered by the L2 digest); the adapter release manifest pins the allowed validator **build digests** for that id/version | Which validator semantics and which builds are permitted | **No** |

### 4.1 Binding L2 to L1 without a second truth
The member row stores `definition_digest` (SHA-256). The digest is the identity of the definition; the file is content-addressed. There is no second authority: the DB says *which digest*, the file supplies the bytes, and a mismatch is a detectable failure, not a conflict between two sources. Editing the definition changes its digest and therefore requires a new member in a new revision (a new format version label); an in-place edit cannot change an accepted pair's meaning because the pair is bound to a digest that the edit would break.

### 4.2 Runtime resolution without network and without mutable tags
The adapter release contains the definition files (a build input of a pinned repository commit). At start-up, and before every publication, the adapter (a) reads the slot's pinned revision and its members from the database, (b) selects the member for the requested pair, (c) opens the local definition file for that pair, (d) computes SHA-256 over the file's raw bytes (no normalization) and (e) compares it with `definition_digest`. Any mismatch, missing file or missing member means the adapter refuses to publish that format (fail closed). No branch, tag, URL or registry lookup takes part.

### 4.3 Where validator identity is pinned
Putting a validator **build digest** inside the L2 file is circular (the build is made from the same repository that contains the file and its digest). The L2 file therefore names only the validator contract (id and semantic version). The **adapter release manifest** (a reviewed repository file shipped with the adapter) lists, per validator id/semantic version, the allowed build digests. A change that can alter a verdict requires a new validator semantic version, hence a new L2 definition, hence a new member and revision (§5.3). A build-only change that cannot alter any verdict is a manifest update and does not touch the database.

### 4.4 What the adapter can and cannot prove
- It can verify, at start-up, that its own validator build digest is in the release manifest for the id/semantic version required by the L2 file, and refuse otherwise.
- That is **self-attestation**. A compromised adapter can lie, and nothing in F2/F3 can detect it (DL-072 has no proof parameter and the generation row has no validator column). The controls that bound this are the process/credential boundary of §6 and the O-2 evidence gate of §8 (independent review, raw evidence of an actual run on the approved non-production host).
- The first slice **does not persist a per-generation validator record**; adding one (a column or a sidecar object) would be a new persistence mechanism and is not proposed (§11, U-5). Consequently, after the fact, "which validator build validated generation G" is answerable only from the adapter release history and `verified_at`, which is a stated weakness, not a hidden one.
- Later integrity is not left to the validator: restore reconciliation re-verifies digest and length (R20 §6.2).

### 4.5 What L2 must not contain
Scientific validity, statistical acceptance, economic criteria (PF, ROI, thresholds), Factory selection, or any Human Approval/production content. L2 states only whether the bytes are a well-formed, complete instance of the representation the kind contract declares. Scientific evidence, economic evaluation and production decision stay in their own layers.

---

## 5. Format-set evolution (critical)

### 5.1 The facts that constrain it
1. Kind-contract rows are immutable (B-13). Anything stored in the row can be changed only by a new `contract_version`.
2. A kind-contract version is part of semantic identity (B-12). A new version therefore yields a different canonical request and a different `artifact_key` (**NOT VERIFIED:** how the trusted canonicalizer composes the request; R18 §3 requires the dimension and F1 only hashes and compares the supplied bytes, B-14).
3. Physical format changes may change `content_digest` for the same semantic request (R18 §4). Under DL-044 a different digest for the same key is a conflict, never a replacement (B-10). A format added later therefore never re-publishes an existing finalized slot; it only makes new slots (new keys) able to use the new representation. This keeps the analysis small: the only existing-slot question is the **OPEN, not yet finalized** slot, and registered generations.
4. F1's idempotency comparison must keep treating the slot by kind and version only (B-14), or a later revision would trigger a spurious `IDENTITY_CONFLICT`.

### 5.2 Alternatives compared
| Criterion | A. Allow-list embedded in the immutable kind-contract row | B. Append-only format-set revisions, slot pins the revision (**recommended**) | C. Append-only members without a pin (F2 checks the current set) |
|---|---|---|---|
| Effect on `artifact_key` / R18 identity | Adding a format needs a new kind-contract version, so (fact 2) a new identity dimension value and new keys, and no reuse of existing finalized artifacts by new requests. A physical representation change is thereby forced into semantic identity, against R18 §4. | None: the kind-contract row and version are untouched; keys do not change. | None. |
| How F1 pins a stable set (no signature change) | Implicit: the pin is the kind-contract version already copied into the slot. | F1 copies the latest sealed `format_set_revision` into a new immutable slot column during the existing slot insert. Signature and result codes unchanged. | No pin. |
| How F2 checks exact membership (no signature or code change) | Reads the slot's kind-contract row. | Reads membership by `(kind, version, slot revision, pair)`. Failure returns the existing `REJECTED_FORMAT_CONTRACT`. | Reads membership in the latest revision or the whole append-only set; result depends on when F2 runs. |
| Atomic publication of a complete set and no later extension | Inherited from the immutable row. | Header (with member count and set digest) and members are written in one transaction; a deferred completeness check at commit; no later insert into a sealed revision; the immutability guard on update/delete/truncate (§5.3). | Members are individually appended; there is no "complete set" unit. |
| Existing slots protected from later additions | Yes, trivially (nothing can be added). | Yes: the slot's accepted set is fixed at creation and can be read from the slot row alone. | **No**: an open slot's accepted set widens when a member is appended, and the set in force when the slot was created is reconstructable only by comparing timestamps across tables. |
| Schema / contract / migration cost | Columns or a list column in the kind row plus a new kind version for every added format. | Two small relations plus one slot column; F1 body copy; F2 clause. No change to existing rows (non-production fixtures only; no production data exists, **NOT VERIFIED** beyond the repository). | Smaller: one relation, no slot column, no F1 change. |
| New registry? | No. | A bounded extension keyed by the existing kind-contract primary key. | Same as B. |
| Identity/evolution verdict | Immutable but not evolvable without identity churn. | Immutable and evolvable. | Evolvable but not slot-immutable. |

**Choice: B.** The only cost over C is one immutable slot column and an F1 copy; the benefit is that a slot's accepted set is a property of the slot row, which the adapter, F2 and an auditor can all read without time reasoning. A (and its single-format variant "two columns on the kind row") is rejected because it ties physical representation to semantic identity. Making the format part of the canonical request is rejected for the same reason and because it would bypass R18 §4. C is rejected because its protection is only temporal.

### 5.3 Required properties of B (mechanism is implementation detail and is NOT VERIFIED; to be proven by evidence in §8)
- **P-1 Completeness:** a revision is visible only when its header's declared member count and set digest match its members, checked at commit.
- **P-2 Sealing:** no member can be inserted, changed or deleted after the creating transaction commits (the same guard class as I-3 plus a rule that members attach only to a header created in the same transaction).
- **P-3 Monotone revisions:** revision `n+1` is a new header with its own full member list; it may repeat members of `n` and add members. Whether it may drop a member is **NOT DECIDED**; B carries no removal mechanism and no revocation (§11, U-3).
- **P-4 Pin stability:** F1 sets the slot's pin only when it inserts the slot. A replay or a later request for the same key never changes it, and the pin is **not** part of F1's identity comparison.
- **P-5 Adapter reads the slot's pinned revision, never "latest".** Otherwise an adapter could validate against a set different from the one F2 enforces.
- **P-6 Same authority path:** sets are published only by the reviewed path that publishes kind-contract rows. No such production path exists (B-13); creating it is part of S-2.

### 5.4 Consequences and edge cases
- **F1 with no sealed set for the kind version.** Proposed: F1 refuses with the existing `REJECTED_KIND_CONTRACT` (a kind contract that accepts no format cannot yield a publishable artifact). This changes the observable F1 behavior in one new case and therefore amends DL-070 (S-3). The alternative (reserve with a NULL pin and fail later in F2) leaves a permanently dead slot and is rejected as not fail-fast. Existing fixtures that insert kind rows without sets would need a set; they are non-production.
- **Stuck open slot.** If the pinned revision contains only formats later found unusable, that open slot can never register. The escape is a new kind-contract version (new key); re-pinning an existing slot is not proposed because it would add a mutation path to an immutable row. This is a deliberate fail-safe trade-off.
- **Registered generations stay valid forever** because members are append-only and sets are sealed: for every generation, its pair belongs to its slot's pinned revision (a catalog-checkable invariant, §8 row C-6).
- **Same key, new format after finalization:** unchanged DL-044/DL-074 behavior (conflict hold on a different digest). No new path.
- **F2 position:** the membership check is part of `F2-11` and returns `REJECTED_FORMAT_CONTRACT` (ordinary refusal, DL-075 mapping). It comes after replay (`F2-6`), so an exact replay is never affected by a later revision.

---

## 6. One trust boundary: D-3 and D-6 together

### 6.1 Both F2 and F3, or F2 only
F3 turns a DRAFT into FINALIZED, which is the moment the artifact becomes eligible (R20 §2.1; B-6). F3 needs a DRAFT row, and only F2 creates one, so a caller of F3 alone cannot publish unvalidated content. But F3-only access still lets a different principal **finalize at a time the adapter did not choose**: the adapter may, after F2, discover a failure and intend to abort through F4; the fence is not an authorization (B-7), so any principal that can read the generation id and attempt fence could finalize first. Finalization authority is therefore publication authority. Two grantees would split one decision between two identities, create a race between "adapter aborts" and "another caller finalizes", and make "sole caller" unprovable by grants alone.

**Recommendation [P]:** the publication role is the sole grantee of F2 **and** F3; `PUBLIC`, `rss_writer` and other roles have no EXECUTE on either; the publication role has no membership in, and is not a member of, any other application role. Cost: the producers that call F1/F4 must hand the attempt id and fence to the adapter; that handoff channel is **UNKNOWN** (§11, U-2) and must carry no payload bytes.

### 6.2 What each control proves and does not prove
| Control | Proves | Does not prove |
|---|---|---|
| PostgreSQL ACL identity (EXECUTE on F2/F3 only for the publication role, revoked from `PUBLIC`, no membership paths) | Only a session authenticated as that role can invoke the function | Which OS process opened the session; that the caller validated anything |
| Operating-system/process identity of the adapter | Which local principal ran the adapter code | Credential secrecy; content correctness |
| Credential custody (how the database credential reaches only that process) | That another local principal cannot trivially reuse the DB identity | That the adapter code is the reviewed build |
| Storage permissions (staging and final store writable only by the adapter identity; consumers read-only) | Other principals cannot alter or replace bytes between validation and publication | That the bytes are valid |
| Adapter release manifest and L2/L3 checks (§4) | Reviewed build intent | Runtime honesty of a compromised adapter |
| F2 membership check (L1) | The supplied pair is in the slot's pinned set | The bytes conform, the object exists, the digest is true |

No daemon, broker, queue, service manager, secret broker, OS account, peer-auth mapping or topology is assumed or proposed. The requirements above are properties to be evidenced on the approved non-production host (§8); host and filesystem selection and any privileged configuration stay outside this task. No credential, account or path is recorded here.

### 6.3 Interaction with the restore barrier
The adapter is an application writer. DL-059 requires admission of all application writers to stop and in-flight transactions to finish before the barrier opens, so the adapter must be stoppable and drainable. An object published but not registered when the barrier opens is an orphan: F2 returns `REJECTED_RESTORE_BARRIER`, the object is retained and handled by R20 §2.2/§6.2, not adopted automatically.

---

## 7. D-5 validation boundary

### 7.1 Definition
"Validated" means, for one object generation, all of:
1. **Syntax/decoding and format integrity** of the representation named by the pair.
2. **Full structural and kind-specific semantic conformance** required by the pinned L2 definition (types, units, completeness and scope rules the kind contract declares).
3. **Exact validator identity**: the validator contract id/semantic version named by L2 and a build digest permitted by the release manifest (§4.3).
4. **Binding to the same immutable object generation F2 records**: locator, storage generation, content digest and byte length. The digest and length used for validation are those computed over the exact bytes the validator consumed.

### 7.2 Separation
Validation stops at conformance of the representation. Scientific validation, economic evaluation and production decisions are separate; a validated object is neither scientifically validated nor economically evaluated nor approved. Factory remains a variant generator and data-sufficiency filter, never an economic selector.

### 7.3 Read-back: digest and length suffice
Order of operations on the adapter [P]: stage bytes under adapter-only storage permission; compute digest and length in the **same pass** the validator reads (or validate a digest-checked snapshot); fsync the file; publish with a tested no-replace primitive (R20 §18.1: `RENAME_NOREPLACE` or a tested `link` fallback, never silent overwrite); fsync the containing directory; **read back** the published object's digest and length and compare them with the validated values; only then call F2.

A second full semantic parse is not required. Reasons: (a) the digest/length match proves the stored bytes equal the validated bytes, and a deterministic validator over identical bytes returns the same verdict; (b) the threats in scope are replacement or corruption between validation and publication and storage-level loss, which digest/length binding detects (R20 §13 item 5, §6.2); (c) a second parse would detect only validator nondeterminism, which is outside the threat model and is covered by validator pinning and review. The read-back digest equalling the validation-time digest also closes a validate-then-swap window even if storage permissions were weaker than intended. **NOT VERIFIED** on any actual host: no-replace behavior, fsync ordering and read-back are unproven until the §8 host evidence exists.

---

## 8. D-7 — O-2 closing standard (an evidence gate)

O-2 may be considered for closure only when **all** rows below are evidenced by the stated class, on the actual source, catalog, approved non-production host and runtime, with raw evidence preserved and independently reviewed. Closure itself is an Owner-recorded decision (S-7); this proposal does not close it.

| ID | Claim | Class | Evidence | Pass criterion | A pass does not prove |
|---|---|---|---|---|---|
| S-1 | A trusted caller path to F2/F3 exists in source | **Source** | Repository path and symbol of the adapter's F2/F3 invocation; F2/F3 SQL source | The only code path calling F2/F3 is the adapter's publication step | That the deployed process is that code |
| S-2 | F2 evaluates L1 membership against the slot's pinned revision | **Source** | F2 source clause; F1 pin copy | Membership check present; pin copied only at slot insert; pin absent from identity comparison | That the catalog matches |
| S-3 | L1/L2/L3 resolve offline from pinned identities | **Source** | Adapter resolution code, definition file digests, release manifest | Resolution uses only the member digest and local files; mismatch fails closed; no tag/branch/network use | That the host holds the same files |
| S-4 | Validation covers the §7.1 boundary and nothing economic/scientific | **Source** | L2 definition review and validator source | Every §7.1 item present; none of §4.5's excluded content | Absence of validator bugs |
| C-1 | Sole-caller ACL for F2 and F3 | **Catalog** | Function ACLs (`proacl`), owners, `SECURITY DEFINER`, `search_path` | Exactly the publication role has EXECUTE on F2 and F3; `PUBLIC` revoked | Which process holds the credential |
| C-2 | No bypass through role membership or shared roles | **Catalog** | Role membership graph, inherit flags, default privileges | The publication role and `rss_writer`/others share no membership path; no inherited path to EXECUTE | Host-level isolation |
| C-3 | Format-set tables immutable and sealed | **Catalog** | Triggers, constraints, grants on the new relations | Update, delete, truncate denied; late member insert denied; completeness check deferred-enforced | That evolution policy is correct |
| C-4 | Adapter's database privileges are minimal | **Catalog** | Grants on tables, schemas | Read-only on slot and format-set relations as needed; no direct write to generation/slot | That no other credential exists |
| C-5 | F1 refuses kind versions with no sealed set | **Catalog + Runtime** | Catalog state and a focused test | `REJECTED_KIND_CONTRACT` in that case only | Other F1 behavior unchanged (needs regression evidence) |
| C-6 | Every generation's pair belongs to its slot's pinned revision | **Catalog** | Integrity query over fixtures/test data | Zero violations | Real-world data (none exists) |
| H-1 | Process and credential isolation | **Host** | Sanitized description of identities and permissions on the approved non-production host | A non-adapter local principal cannot obtain the DB identity or write staging/final storage | Anything about hosts not tested |
| H-2 | No-replace publication and fsync on the actual filesystem | **Host** | Sanitized evidence per R20 §13 items 1–5 and §18.1 | Exactly one concurrent publisher wins; the loser gets an explicit conflict; the winner's bytes unchanged; fsync ordering as tested; no silent fallback to overwriting rename | Power-loss durability unless actually tested (R20 §13 forbids that claim from a process-kill test) |
| H-3 | Read-back digest and length binding | **Host + Runtime** | Run on the real filesystem, including after a controlled restart | Read-back values equal validation values; a tampered staged file is detected | Validator correctness |
| R-1 | F2/F3 ordering and failure windows | **Runtime/test** | Focused tests (crash/refusal at each window) | (a) crash after publish before F2: object retained as orphan, no registration; (b) F2 then crash before F3: DRAFT remains, F3 retry succeeds and is idempotent (F3-4); (c) stale fence: refusal, bytes preserved; (d) barrier open: `REJECTED_RESTORE_BARRIER`, orphan retained | Anything outside tested windows |
| R-2 | Orphan lineage and fencing | **Runtime/test** | Tests of exact-identity/digest adoption, refusal from QUARANTINED, newer fence | Behavior equals R20 §2.2 | Production behavior |
| R-3 | L2/L3 adapter-side checks | **Runtime/test** | Tests with a corrupted definition file, a missing member, a build not in the manifest | Each fails closed before any publication | Honesty of a compromised adapter |
| R-4 | F2 membership refusal | **Runtime/test** | Test with a pair outside the pinned revision, and a revision added after slot creation | `REJECTED_FORMAT_CONTRACT` for the pair absent from the pinned revision even if present in a later revision | — |
| V-1 | Independent review and preserved evidence | **Review** | Review record in `reviews/`; raw evidence retained unaltered | Reviewed by someone other than the author; evidence is not edited after review; lineage kept | — |

**Rules.** A design document, a SQL file or unit tests alone never close O-2. A row passes only with its stated class of evidence. A failed or unknown row keeps O-2 BLOCKED and is reported, not worked around.

---

## 9. Integrated D-1…D-7 decision matrix and reserved decisions

| R66 item | Resolution in this proposal | Depends on | Owner-reserved? |
|---|---|---|---|
| D-1 authority location (L1/L2/L3) | L1 = DB format-set revisions + members; L2 = content-addressed repository file, digest in the member row; L3 = validator contract named in L2, builds pinned in the adapter release manifest (§4) | D-2, D-4, D-5 | **Reserved:** L1 persistence (S-2). L2/L3 placement is a technical recommendation inside the S-2 package |
| D-2 shape and who may create rows | Revision header + members (not single-format columns); written only by the reviewed kind-contract authority path, which does not exist yet (§5.3 P-6) | D-1, §5.2 | **Reserved** (S-2: new persistence, no production path today) |
| D-3 sole caller | Publication role sole grantee of F2 and F3 (§6.1) | D-6 | **Reserved** (S-5: role/grant) |
| D-4 F2 evaluable format check | Yes: membership in the slot's pinned revision, existing result code (§5.4) | D-1, D-2 | **Reserved** (S-4: amends accepted contract text) |
| D-5 meaning of validated | §7.1; read-back by digest/length (§7.3) | D-1, D-6 | Technical recommendation, accepted together with S-1 |
| D-6 adapter identity and process boundary | One logical adapter; requirements, not topology (§6.2); host selection outside | D-3, D-7 | **Reserved** for credential custody and host/process configuration (S-6) |
| D-7 closing standard | The evidence gate of §8 | all | **Reserved** (S-7: closure is an Owner decision) |

**Cross-dependencies resolved or blocked.** (i) The pin (§5) and F1 behavior are required by D-4; (ii) D-3 and D-6 share one boundary, and the adapter's restore-barrier drain (§6.3) depends on D-6; (iii) D-5's validator pinning depends on the manifest location (adapter release manifest, §4.3); (iv) D-7 requires an approved non-production host and filesystem (not selected: **BLOCKED** until the Owner names the environment under existing Lab and host restrictions); (v) the handoff of attempt id and fence to the adapter (U-2) is **not resolved** here.

**Successor decisions required (none is made here):**
| ID | Decision | Why Owner-reserved |
|---|---|---|
| S-1 | Supersede only the temporal clause of DL-073 (2) as in §3.2 | Changes an accepted decision |
| S-2 | Add the two format-set relations, the slot pin column and the set-publication path | New persistence / source-of-truth mechanism (`CLAUDE.md` §3; excluded by DL-063) |
| S-3 | Amend DL-070 (F1): internal pin copy; `REJECTED_KIND_CONTRACT` when no sealed set | Changes an accepted contract's behavior |
| S-4 | Amend DL-072/CONTRACT-5 F2-11 and §7/§7.2: evaluable membership check; the format row no longer BLOCKED once S-1/S-2 are accepted and implemented | Changes accepted contract text (no signature, result code or field mapping change) |
| S-5 | Create the publication role; grant F2 and F3 to it only; revoke from `PUBLIC`/`rss_writer` | Role/grant; security boundary |
| S-6 | Process/credential custody requirements and selection of the approved non-production host/filesystem | Credentials, host configuration; outside documentation |
| S-7 | Adopt the §8 closing standard and keep closure itself an Owner decision | Governance |

---

## 10. End-to-end sequence and rollout (non-production only)

### 10.1 Sequence [P]
1. **Producer** calls F1 (as today, `rss_writer`). F1 inserts the slot and its pin (§5) or refuses (`REJECTED_KIND_CONTRACT`).
2. The producer hands the **attempt id, fence and slot key** to the adapter (channel UNKNOWN, U-2; no payload).
3. **Adapter** reads the slot's pinned revision and members; resolves L2 by digest and checks the validator build (§4.2–§4.3). Failure: stop, no publication.
4. Adapter stages, validates, publishes (no-replace), fsyncs and reads back (§7.3).
5. Adapter calls **F2** under the publication role: P0 barrier, fence, replay, metadata and **membership** (§5.4), parents, recovery link, conflict predicate, DRAFT insert (CONTRACT-5 §4).
6. Adapter calls **F3**: fence, state, lineage, eligibility, FINALIZED (CONTRACT-5 §5).
7. Failure windows follow §8 row R-1; orphan bytes are never silently adopted or deleted.

### 10.2 Rollout order (each step a separate task with its own review)
1. Owner decision package S-1…S-7 (this proposal as input). No work before it.
2. One documentation task: successor contract (F1/F2 text, format-set definition, DDL proposal, role/grant proposal, closing standard). No SQL execution.
3. SQL source and offline checks for the relations, F1/F2/F3 in a disposable fixture environment under DL-063's staged non-production authorization, only if the Owner accepts S-2…S-5.
4. Adapter library skeleton, L2 definition files for the first kind(s) and release manifest, with unit tests that need no host.
5. Host evidence task on the Owner-approved non-production host/filesystem (S-6): §8 rows H-1…H-3.
6. Integration and failure-window tests (§8 R-1…R-4).
7. Independent review and Owner decision on closing O-2 (S-7). Production remains out of scope throughout; Human Approval and `approve.py` are untouched.

---

## 11. Open unknowns and non-decisions

| ID | Item | Status |
|---|---|---|
| U-1 | How the trusted canonicalizer composes the canonical request (whether kind contract version is included as R18 §3 requires) | NOT VERIFIED; F1 only hashes and compares supplied bytes |
| U-2 | Handoff of attempt id and fence from producers to the adapter; who may invoke the adapter | UNKNOWN |
| U-3 | Whether a revision may drop a member; revocation of a defective format; behavior of open slots pinned to a revoked revision | NOT DECIDED; not proposed |
| U-4 | The reviewed authority path that writes kind-contract rows and format-set revisions (none exists) | UNKNOWN; part of S-2 |
| U-5 | Per-generation persistence of validator identity (column or sidecar object) | NOT PROPOSED; would be a new persistence mechanism |
| U-6 | Whether kinds with several completeness classes need different format sets | UNKNOWN; not analyzed |
| U-7 | Actual host, filesystem, no-replace primitive support, fsync behavior, credential custody mechanism | UNKNOWN; not inspected (documentation task) |
| U-8 | Whether the deferred completeness check and the "same-transaction member insert" rule can be expressed as required in PostgreSQL | NOT VERIFIED; no SQL was parsed or run |
| U-9 | Exact wording of the Owner's delegation | NOT VERIFIED here (not stored in the repository) |

---

## 12. What this document does not do

It creates no schema, relation, column, role, grant, credential, service, daemon, broker, queue, registry, adapter or configuration; edits no signature, result code, lock order, P0 barrier, territory invariant, DSL behavior, Factory role, scientific/economic separation, production gate or DL-044 rule; records no decision and edits no accepted decision, `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ran no code, SQL, PostgreSQL, Lab, runtime, test or benchmark, inspected no host or filesystem, read no payload bytes, real, guarded or market data; and does not mark O-2 closed or F2/F3 implementation-ready. R66, R65 CONTRACT-5, R18, R20 and earlier history are preserved and unedited.
