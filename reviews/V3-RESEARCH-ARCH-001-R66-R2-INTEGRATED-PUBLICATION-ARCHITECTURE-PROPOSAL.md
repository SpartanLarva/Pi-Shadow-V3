# V3-RESEARCH-ARCH-001-R66-R2 — Integrated publication architecture proposal

**Task:** V3-RESEARCH-ARCH-001-R66-R2 (Channel A file `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R66-R2_2027-01-01_integrated-publication-architecture-proposal.md`)
**Date:** 2027-01-01
**Base / execution-start HEAD:** `924092e1670d7389a17bddefa7adaa54f155c8e7` (task commit; parent and task base `484db2d4829f4f9888493c7a01021ea3c0e31fae`)
**Status of this document:** PROPOSED. A research/architecture proposal only. It is not an Owner decision, records no accepted decision, edits no accepted contract and authorizes no implementation, SQL/DDL, database, Lab, runtime, test, host inspection or Production activity. O-2 stays **BLOCKED**.
**Predecessors (unchanged, not edited):** `reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md` (R66 and its corrections), R65-R3 CONTRACT-5, R18, R20.

**Revision R66-R2-C1 (2027-01-01, base `fdfa7677886d19c7b5bccbaa4f771adbdaa1befa`).** Corrects three findings of the independent review of R66-R2 (dispositions in §12): (1) the format-set-revision-plus-pin recommendation is **withdrawn**: tracing F1 source shows it does not give physical-format evolution for an unchanged `artifact_key`, and the accepted rules give one physical representation per semantic key (§5); (2) the catalog gate now distinguishes runtime-capable principals, the function owner and administrative powers (§6.4, §8); (3) validator identity is no longer described as per-generation verified: the first slice has no auditable per-generation binding and the guarantee is narrowed (§7.4, §8). Nothing is decided; O-2 stays BLOCKED; no accepted record, F1/F2/F3 signature or result code is changed.

**Revision R66-R2-C2 (2027-01-01, base `812816997e3d11df3ce68e27f0ce23a11ae7f48a`; execution-start HEAD `a8bf46c4568492fb59597c6d5482ad2d93223de4`, the task commit).** Resolves two remaining internal inconsistencies (dispositions in §12). (1) §5 now separates three change cases: a logical payload/schema change, a physical format/codec change with unchanged logical semantics, and an L2 definition change that is only metadata, validator reference or packaging. A new kind-contract version is the R18-supported consequence only for the first case; it is no longer presented as an existing or the only path for physical-format evolution, which the accepted rules leave unavailable and which needs an explicit Owner decision (S-2 alternatives (a)–(c)); the third case is recorded as an unresolved gap (U-11). (2) Validation-evidence language is split into source intent, controlled-test-run evidence and per-generation provenance (§7.1, §7.4, §8); "validated" is a trusted adapter runtime assertion in the first slice. The evidence-gate row identifiers are renamed (SRC, CAT, HST, RUN, PRV, REV) so they no longer collide with the reserved decisions S-1…S-7. The revision-pin design stays withdrawn. Nothing is decided; O-2 stays BLOCKED; no accepted record, F1/F2/F3 signature or result code is changed.

Status vocabulary is used literally: OWNER-ACCEPTED, PROPOSED, NOT DECIDED, VERIFIED (source read at the base), NOT VERIFIED, UNKNOWN, OPEN, BLOCKED. Source facts are tagged **[S: path, lines/section]**, accepted-decision facts **[D: DL-nnn]**, proposals **[P]**.

**Delegation.** The task text states that the Owner delegated routine technical/architectural analysis and recommendation to ChatGPT and Claude. The Owner's message is not stored in this repository; its wording is NOT VERIFIED here and the delegation is taken only as the task states it. It does not reach the matters reserved in `CLAUDE.md` §3 (architecture/policy changes to accepted decisions, new persistence or source-of-truth mechanisms, production-affecting actions, secrets). Section 9 lists exactly which items remain reserved and why.

---

## 1. Executive recommendation

1. **One logical publication boundary.** A single dedicated publication identity (the "publication role") is the only **runtime-capable** database principal for **both** F2 `rss.register_generation` and F3 `rss.finalize_generation`, and the adapter runs under it. Restricting F2 alone would leave F3 as a second finalization authority (§6.1). "Runtime-capable" is not the same as "listed in the function ACL": the function owner and administrative powers also exist and are handled separately (§6.4). F1, F4, F5 and F6 keep their existing grant intent.
2. **Under the accepted rules one semantic `artifact_key` has exactly one physical representation (§5).** F1 reuses the slot for the same canonical request, format is not an F1 input, at most one generation per key can be FINALIZED, and a different digest for the same key is a conflict (DL-044). R18 §4 classes physical format/codec/version as representation metadata that does not by itself define the semantic request, so a physical-format change alone neither changes the key nor can the same key serve it. The R66-R2 recommendation (append-only format-set revisions pinned into the slot by F1) is **withdrawn** and stays withdrawn (§5.3).
3. **Format authority [P].** L1 is one accepted `(format_contract_id, format_contract_version)` pair plus the SHA-256 of its definition (L2), stored as columns of the immutable kind-contract row. F2 compares the supplied pair with the row its slot already references; F1 and the slot are unchanged; no new relation. **Three change cases are kept apart (§5.3).** (A) A change of the logical payload/schema semantics is, under R18 §3, a new logical contract version and therefore a new identity and key. (B) A physical format/codec change with unchanged logical semantics is representation metadata under R18 §4: the current R18/DL-044/F1 rules leave same-key representation evolution **unavailable**, and making it available needs an explicit Owner decision and, if necessary, a successor to R18/DL-044/F1 (S-2 alternatives (a)–(c), none selected). (C) An L2 definition change that is only metadata, validator reference or packaging cannot be classified by the digest binding without changing identity: **unresolved** (U-11). Several formats per kind version, or a representation dimension or record, are not proposed.
4. **L1/L2/L3 remain one digest chain (§4).** L2 is a content-addressed repository definition bound to the kind-contract row by digest; L3 is named by L2 and pinned by the adapter release manifest. F2 checks L1 only.
5. **Validation (D-5) in the first slice is a trusted adapter runtime assertion (§7.1):** before it calls F2 the adapter asserts syntax, structure, kind-specific semantic conformance to L2 and binding to the exact object generation. Read-back by digest and length is sufficient (§7.3). It is **not** an independently auditable per-generation fact: no existing mechanism records validator identity or the verdict per generation, and adding one is a separate reserved persistence decision (§7.4, S-7).
6. **DL-073 successor (§3)** supersedes only the temporal clause; O-2 stays BLOCKED until the §8 evidence gate passes. The gate keeps source-level intent, controlled-test-run evidence and reported limitations apart; it proves the runtime boundary as catalogued and reports administrative powers (CAT-1e) and the provenance limitation (PRV-1) instead of claiming them away. A catalog query cannot remove superuser authority, and no row proves that a given persisted generation was validated by a given build.
7. **Next action:** one Owner decision package on the reserved items S-1…S-7 (§9), then bounded non-production work in the order of §10. Nothing is implemented before that.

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
| B-19 | **F1 trace.** Slot identity is `artifact_key`; F1 inserts the slot with `ON CONFLICT (artifact_key) DO NOTHING` (Step 6); for an existing slot it compares canonical request, profile, identity version, kind id, **kind contract version**, stage, spec, parent count and parents and opens `IDENTITY_CONFLICT` on any difference (Step 7); an active hold refuses (Step 8); idempotent replay (Step 9); a FINALIZED generation wins: `REUSED_FINALIZED` (Step 10, "no replacement mode"); a current attempt is shared: `ATTACHED_TO_ACTIVE` (Step 11); otherwise a new attempt is created (Step 12). **Format is not an F1 input or comparison field.** | `sql/rss_reserve_artifact_attempt.sql` lines 183–194, 210–236, 240–243, 245–272, 273–286, 287–300, 301 ff. |
| B-20 | At most one FINALIZED generation per `artifact_key`. | fixture B line 336 (`artifact_generation_one_finalized_ux`) |
| B-21 | F2 refuses a second registration for an attempt unless it is an exact replay (F2-6), refuses a non-RUNNING attempt (F2-7), and a generation whose digest differs from any other generation of the key (any state) enters the F5 conflict hold (F2-13/F2-15). | CONTRACT-5 §4 F2-6, F2-7, F2-13, F2-15 |
| B-22 | `artifact_generation_transition.evidence_ref` (`opaque_ref`, nullable) exists, but F2 (F2-14 (b)) inserts the DRAFT transition row and F3 takes no evidence argument; no F2/F3 contract row populates `evidence_ref`. `research_execution_attempt` carries `code_identity` and `environment_identity` for research attempts only (not generation- or adapter-correlated). `artifact_production_attempt` and `artifact_attempt_transition` carry no validator or build field. | fixture B lines 100–127, 253–298, 398–412; CONTRACT-5 §4 F2-14 |
| B-23 | F2 already reads the slot's `artifact_kind_id` and `kind_contract_version` (F2-3) and the slot has a composite FK to the kind-contract row. | CONTRACT-5 §4 F2-3; fixture B lines 214–237 |

**Hard constraints that this proposal keeps:** no signature, result code, lock order, P0 barrier, territory invariant, DSL behavior, Factory role, scientific/economic separation, production gate or DL-044 rule is changed; no payload bytes reach PostgreSQL; no unvalidated caller assertion is accepted as validation; no secret, host, account or path appears in the public repository.

**Not re-read in this task:** R64 §3 (read only by search at line 88), R43 (reference only), earlier superseded F2/F3 drafts.

---

## 3. DL-073 successor proposal (O-2) — nothing here is accepted

### 3.1 The gap
DL-073 (2) makes O-2 conditional on identifying, from repository evidence, an **existing** trusted adapter/caller and an **authoritative kind-contract source**. The base has neither (B-13, B-15, B-16, B-17). The condition cannot be satisfied by design work, and it must not be weakened into a caller assertion. This document claims no existing path.

### 3.2 What a successor would supersede and what stays
| Clause of DL-073 (2) | Proposed disposition |
|---|---|
| "the already-authorized trusted publication adapter/caller must validate the format contract id/version against the actual artifact-kind contract before invoking F2, and F2 records that validated assertion" | **Kept**, strengthened: the validation is against the pair stored in the slot's kind-contract row (L1) and its content-addressed definition (L2), and F2 additionally compares the pair itself (§5.4). |
| "the existing trusted adapter/caller and the authoritative kind-contract source must be identified from repository evidence; if no such existing path/source can be verified, format validation stays blocked" | **Superseded in its temporal part only.** Replace "already exists and is identified" by: the architecture and contract are approved by a successor decision; the adapter and the authoritative source are then implemented in the approved non-production scope; **O-2 stays BLOCKED** until the §8 evidence gate passes on the actual source, catalog, host and runtime evidence; the existence of files or tests is never itself evidence of completion. |
| "no new registry is invented" | **Interpreted, not removed.** The L1 proposal adds format columns to the existing immutable kind-contract row (no new relation, no registry, no pin). Whether even that extension is acceptable is Owner-reserved (S-1, S-2). The extension does not itself change identity; what a physical-format change means for identity is the separate, unselected policy question of §5.3–§5.4 (S-2). |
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
| **L1** | The accepted `(format_contract_id, format_contract_version)` pair of a kind-contract version | Database: columns of the immutable kind-contract row (§5.4) | Which representation a kind-contract version produces | **Yes**: exact equality with the row its slot references |
| **L2** | Exact immutable format definition: structure, types, units, completeness and kind-specific semantic conformance rules | A versioned repository file identified by its **SHA-256 content digest**, stored in the same kind-contract row | The *content* of the rules (bytes); the DB holds only the digest | Only the digest's presence; not that the adapter used it |
| **L3** | Validator implementation permitted to evaluate L2 | The L2 file names a **validator contract id and semantic version** (covered by the L2 digest); the adapter release manifest pins allowed validator **build digests** | Which validator semantics and builds are permitted | **No** |

### 4.1 Binding L2 to L1 without a second truth
The kind-contract row stores `definition_digest` (SHA-256). The digest is the identity of the definition bytes; the file is content-addressed. The DB says *which digest*, the file supplies the bytes, and a mismatch is a detectable failure, not a conflict between two sources. Because the row is immutable, a different definition digest cannot replace it in place. What a change of the definition bytes **means for semantic identity** depends on the kind of change and is classified in §5.3 (cases A–C); the digest alone cannot tell them apart, and that gap is **unresolved** for case C (U-11). A pair cannot silently denote different rules.

### 4.2 Runtime resolution without network and without mutable tags
The adapter release contains the definition files (a build input of a pinned repository commit). Before every publication the adapter (a) reads the slot's kind-contract row, (b) opens the local definition file for the row's pair, (c) computes SHA-256 over its raw bytes (no normalization) and (d) compares it with `definition_digest`. A mismatch, a missing file or a missing pair means the adapter refuses to publish (fail closed). No branch, tag, URL or registry lookup takes part.

### 4.3 Where validator identity is pinned
Putting a validator **build digest** inside the L2 file is circular. The L2 file therefore names only the validator contract (id and semantic version). The **adapter release manifest** (a reviewed repository file shipped with the adapter) lists, per validator id/semantic version, the allowed build digests. A validator change that alters which payloads conform changes the conformance rules and so the L2 bytes; whether that is a logical-semantics change (§5.3 case A) or only an implementation change (case C) is not decided by the digest and is not assumed here. A build change that leaves the L2 bytes and the validator semantic version unchanged is a manifest update only.

### 4.4 What the adapter can and cannot prove
- The adapter can check, at run time, that its own validator build digest is in the manifest for the id/semantic version the L2 file requires, and refuse otherwise. That is **self-attestation by the component being trusted, not independent proof**.
- A compromised adapter can lie and nothing in F2/F3 can detect it; the bounds on that risk are the boundary of §6 and the O-2 gate of §8.
- **No per-generation binding of validator identity exists in the first slice** (§7.4). The release manifest and `verified_at` do not uniquely bind a generation to a build when rollouts overlap or the manifest history changes. Any statement that "generation G was validated by build X" is therefore **not established** by this design.
- Later integrity does not depend on the validator: restore reconciliation re-verifies digest and length (R20 §6.2).

### 4.5 What L2 must not contain
Scientific validity, statistical acceptance, economic criteria (PF, ROI, thresholds), Factory selection, or any Human Approval/production content. L2 states only whether the bytes are a well-formed, complete instance of the representation the kind contract declares. Scientific evidence, economic evaluation and production decision stay in their own layers.

---

## 5. Format evolution, slot identity and R18/DL-044 (corrected in R66-R2-C1 and R66-R2-C2)

### 5.1 Source trace
1. **F1 (B-19).** The slot is keyed by `artifact_key`. A repeat of the same canonical request inserts nothing (`DO NOTHING`), compares the supplied values with the existing slot (including the kind contract version) and then returns `REUSED_FINALIZED`, `ATTACHED_TO_ACTIVE` or a new attempt on the **same slot**. Any value stored on the slot at insertion time (such as a pin) is never revisited. Format is not an F1 input.
2. **R18.** The kind and logical contract version are semantic identity dimensions (R18 §3); physical format/codec/version is listed among the representation metadata that "do not by themselves define the semantic request" (R18 §4); reuse requires the same kind and logical contract version (R18 §5 item 1). A format-only change therefore does **not** change `artifact_key`.
3. **DL-044 and the schema (B-10, B-20, B-21).** No replacement of a finalized artifact; one FINALIZED generation per key; a different digest for the same key is a conflict hold. A different physical encoding of the same semantic request normally yields a different digest, so it is a conflict, not a second representation.

### 5.2 Concrete lifecycle (kind version `k1`; request `R`; key `K = sha256(canonical R)`)
| Step | Event | Exact result from the sources |
|---|---|---|
| 1 | F1 for `R` under kind version `k1`, whose accepted format is A (under the withdrawn design: revision A of the accepted set) | New slot for `K`; new attempt 1; `RESERVED` (Step 12). Under the withdrawn pin design the slot would pin A. |
| 2 | Adapter publishes format-A bytes; F2, then F3 | `REGISTERED`, then `FINALIZED`; attempt 1 `SUCCEEDED`. |
| 3 | Format B becomes acceptable for kind `k1` by any mechanism (under the withdrawn design: a later revision B); the same semantic request `R` is submitted again | F1: same `K`, existing slot, identity comparison passes, **Step 10 returns `REUSED_FINALIZED`**. No new slot, no new attempt, the pin (if any) stays A, format B is never consulted. |
| 4 | A caller holding attempt 1 and format-B bytes (digest `dB` ≠ `dA`) calls F2 | F2-5 fence passes; F2-6: attempt 1 already has a generation and the request differs → `REJECTED_GENERATION_ALREADY_REGISTERED`, no write (F2-7 is not reached). |
| 5 | Slot `K` is still OPEN with a DRAFT of `dA` (attempt 1 ended, not finalized) and a new attempt 2 registers `dB` | F2-13: another generation of the key has a different digest, so the conflict predicate holds → F5 → `CONFLICT_HOLD` and slot hold (DL-044; reference = smallest id among differing-digest generations, DL-074). Format A versus B is irrelevant; the digest difference alone conflicts. |

This lifecycle is **case B** of §5.3 (a different physical representation of an unchanged semantic request). Step 3 exposes the defect of the withdrawn design: a later revision is unreachable by the same semantic key, and steps 4–5 show the different-representation attempt cannot become a second generation.

### 5.3 Change cases and what the accepted sources support (rewritten in R66-R2-C2)
Three kinds of change are kept apart. They are not interchangeable, and none of them is resolved by the withdrawn format-set-pin design.

| Case | What changes | Consequence supported by the accepted sources | Status |
|---|---|---|---|
| **A. Logical payload/schema semantics** | The logical payload/schema contract of the artifact kind changes: fields, types, units or declared meaning that define what the artifact *is* | R18 §3 lists the artifact kind and the **logical payload/schema contract version** as a semantic identity dimension, and R18 §5 item 1 requires them to match for reuse. A new logical contract version is therefore a new kind-contract version and, through the canonical request, a new `artifact_key` (**if** the trusted canonicalizer includes the version as R18 §3 requires; if it does not, F1 Step 7 compares the version separately and a same-request/new-version call raises `IDENTITY_CONFLICT`: the same key does not migrate either way). Children re-key (R18 §13.1); old finalized artifacts are not reused by new requests | **R18-supported.** U-1 (canonicalizer) NOT VERIFIED |
| **B. Physical format/codec/encoding; logical semantics unchanged** | Same meaning, different bytes: another serialization, codec, compression or container | R18 §4 lists the physical format/codec/version and the content digest as representation metadata that does not by itself define the semantic request, and says a change of compression or physical encoding may change the digest while preserving the same semantic request. Reuse is decided by kind, logical contract version and key (R18 §5 items 1–2), so the **key does not change**. R18 treats readability as a consumer compatibility check (R18 §4 last sentence, §5 item 8); it defines no way to store a second representation of one key. In the accepted persistence design F1 reuses the slot and returns `REUSED_FINALIZED` for a finalized key, at most one generation per key is FINALIZED and a different digest for the same key is a conflict (DL-044; B-19…B-21; §5.2). **This is not a new kind-contract version under R18:** R18 §4 classes a physical change as representation metadata, and relabelling it as a logical contract change would change the accepted identity rules | **Unavailable under the current R18/DL-044/F1.** Making it available needs an explicit Owner decision and, if necessary, a successor to R18/DL-044/F1 (§5.4). No representation key, table or dimension is chosen here |
| **C. L2 definition bytes change, no semantic change** | The L2 file changes only in metadata, validator reference or packaging; the set of payloads that conform and the logical semantics are unchanged | **None stated.** Any byte change changes the L2 digest (§4.1), and the kind-contract row that holds the digest is immutable (B-13), so the row cannot take the new digest in place. The sources do not say whether such a change is a "logical payload/schema contract version" change (R18 §3). The digest binding cannot tell the two classes below apart: treating the change as semantic forces a new kind-contract version, identity and key for a change that altered no semantics; treating it as non-semantic leaves nowhere to record the new digest without changing the immutable row | **Unresolved gap (U-11).** It is not claimed that a new kind-contract version is automatically correct |

**Classes used in this proposal (definitions, not decisions).** A digest change of L2 is a **semantic contract change** if it alters the logical payload/schema contract or the set of payloads the contract accepts as conforming; it is an **implementation/package change** if it alters neither (metadata, a re-worded or relocated validator reference, packaging). The current binding records only the digest, so it cannot distinguish the classes. A validator change that alters which payloads conform belongs to the semantic class; one that does not is case C. Case C therefore stays open. Any mechanism that would let a non-semantic revision be recorded without an identity change (for example an update path for the immutable row, or several digests per version) would be a new persistence mechanism and is **not proposed**.

### 5.4 Resolution alternatives for case B and recommendation [P]
| Option | What it means | Impact | Status |
|---|---|---|---|
| **REP-1. One physical representation per semantic key** | Keep the accepted rules; case B stays unavailable | None on R18, DL-044, F1, F2, F3. The kind-contract row fixes the representation for the life of a kind-contract version | **Current behavior** (VERIFIED by source). S-2 alternative **(b)** |
| **REP-2. Deliberate identity-policy change** | Decide that a physical-format change of an unchanged request is to be treated as a change of the logical contract version: a new kind-contract version, new identity and key | **Not supported by R18 §4 as written:** it changes what R18 classes as representation metadata, so it is a policy change and a successor to R18 §4, not an interpretation. Consequences as in case A: re-key, children re-key (R18 §13.1), no reuse of old finalized artifacts, U-1 | **Owner-reserved**; an alternative, not selected. S-2 alternative **(a)** |
| **REP-3. Separately scoped representation-identity design** | One semantic artifact with several physical representations, through a representation dimension or a separate representation key/record | Would amend R18 §2/§4, the one-finalized rule, DL-044's conflict semantics and F1's inputs; a new architectural and persistence mechanism; the L1 placement below would need revisiting | **Not proposed**; needs a commissioned design and its own decision (S-7). S-2 alternative **(c)** |
| **Withdrawn: format-set revisions pinned by F1** | Append-only sets per kind version, pin at slot creation | Only changes which formats a **new key** of that kind version may use; cannot affect an existing key (§5.2 steps 3–5) | **Withdrawn** (R66-R2-C1); stays withdrawn |

**Recommendation [P].** Carry **REP-1** as the first-slice behavior, because it is what the accepted rules already give and it needs no identity-policy change, and leave the choice among REP-1, REP-2 and REP-3 to the Owner (S-2 (a)–(c)). This proposal recommends neither REP-2 nor REP-3 and chooses no key, table or dimension. The L1 specification below fits REP-1 and REP-2; it would have to be revisited under REP-3.
- The immutable kind-contract row gains `format_contract_id`, `format_contract_version` and `definition_digest` (+ algorithm id), NOT NULL in the successor DDL. The row is already guarded immutable (B-13), so the slot's existing reference to it fixes the format for life; **no pin column, no set relation, no F1 change, no change to DL-070**.
- F2-11 compares `(p_format_contract_id, p_format_contract_version)` with the row of the slot's kind version (B-23) and returns the existing `REJECTED_FORMAT_CONTRACT` on any difference. It comes after replay (F2-6), so replay is unaffected.
- **Consequences under REP-1, stated plainly:** existing finalized artifacts are never re-encoded; a producer has no path to a new encoding of the same request; a logical schema change (case A) re-keys under R18 §3; consumers of old artifacts keep reading them (compatibility is a consumer concern, R18 §4 last sentence).
- Reserved (S-2): the schema change, the reviewed path that writes kind-contract rows (none exists), the choice among (a)–(c), and the classification of case C.
- Unknowns that remain: whether one pair per kind version suffices across completeness classes (U-6); whether the trusted canonicalizer includes the kind version (U-1); the case C classification (U-11).

---

## 6. One trust boundary: D-3 and D-6 together

### 6.1 Both F2 and F3, or F2 only
F3 turns a DRAFT into FINALIZED, which is the moment the artifact becomes eligible (R20 §2.1; B-6). F3 needs a DRAFT row, and only F2 creates one, so a caller of F3 alone cannot publish unvalidated content. But F3-only access still lets a different principal **finalize at a time the adapter did not choose**: the adapter may, after F2, discover a failure and intend to abort through F4; the fence is not an authorization (B-7), so any principal that can read the generation id and attempt fence could finalize first. Finalization authority is therefore publication authority. Two grantees would split one decision between two identities, create a race between "adapter aborts" and "another caller finalizes", and make "sole caller" unprovable by grants alone.

**Recommendation [P]:** the publication role is the sole grantee of F2 **and** F3; `PUBLIC`, `rss_writer` and other roles have no EXECUTE on either; the publication role has no membership in, and is not a member of, any other application role. Cost: the producers that call F1/F4 must hand the attempt id and fence to the adapter; that handoff channel is **UNKNOWN** (§11, U-2) and must carry no payload bytes.

### 6.2 What each control proves and does not prove
| Control | Proves | Does not prove |
|---|---|---|
| PostgreSQL privileges (function ACL, owner non-login, membership and `SET ROLE` paths, `PUBLIC`, default privileges, schema USAGE: §6.4) | That among **application principals** only a session authenticated as the publication role can invoke F2/F3 | Which OS process opened the session; that the caller validated anything; anything about superusers and other administrative powers |
| Operating-system/process identity of the adapter | Which local principal ran the adapter code | Credential secrecy; content correctness |
| Credential custody (how the database credential reaches only that process) | That another local principal cannot trivially reuse the DB identity | That the adapter code is the reviewed build |
| Storage permissions (staging and final store writable only by the adapter identity; consumers read-only) | Other principals cannot alter or replace bytes between validation and publication | That the bytes are valid |
| Adapter release manifest and L2/L3 checks (§4) | Reviewed build intent | Runtime honesty of a compromised adapter; which build validated a given generation (§7.4) |
| F2 pair check (L1) | The supplied pair equals the pair of the slot's kind-contract row | The bytes conform, the object exists, the digest is true |

No daemon, broker, queue, service manager, secret broker, OS account, peer-auth mapping or topology is assumed or proposed. The requirements above are properties to be evidenced on the approved non-production host (§8); host and filesystem selection and any privileged configuration stay outside this task. No credential, account or path is recorded here.

### 6.3 Interaction with the restore barrier
The adapter is an application writer. DL-059 requires admission of all application writers to stop and in-flight transactions to finish before the barrier opens, so the adapter must be stoppable and drainable. An object published but not registered when the barrier opens is an orphan: F2 returns `REJECTED_RESTORE_BARRIER`, the object is retained and handled by R20 §2.2/§6.2, not adopted automatically.

### 6.4 PostgreSQL function owner and effective principals (corrected in R66-R2-C1)
F2 and F3 are specified `SECURITY DEFINER` owned by `rss_owner` (CONTRACT-5 §1; B-16: no grant of F2/F3 to any role is established). A function ACL entry is not the set of principals that can run the function. The boundary must be stated over **effective** principals:

| Class | Why it can run or alter F2/F3 | Treatment [P] |
|---|---|---|
| **Runtime-capable application principals** | EXECUTE granted explicitly, to `PUBLIC`, or through an inherited role membership; plus USAGE on the schema | Exactly one: the publication role. Every other application principal has no path. |
| **Function owner (`rss_owner`)** | An owner has inherent privileges on its object and can re-grant to itself or others, whatever the ACL shows | The owner role is non-login and not a superuser; no application principal is a member of it or can `SET ROLE` to it, directly or transitively. It is an object-authority role, not a runtime caller. |
| **Roles that can become the owner** | Membership (with inheritance) or a permitted `SET ROLE` path; the `ADMIN` option on the owner role lets a holder grant themselves membership | Enumerate; require none among application principals; report any that exist as administrative (below). |
| **`PUBLIC`** | New functions are executable by `PUBLIC` unless revoked or default privileges are changed | No `PUBLIC` entry on F2/F3; default privileges for functions in the schema do not re-grant to `PUBLIC`. |
| **Explicit and inherited grants to other roles** | A grant to `rss_writer`; a role of which the publication role is a member; a role that is a member of the publication role | None; the publication role is not a member of any application role and no application role is a member of it (both directions, including inherit and set options). |
| **Schema USAGE and default privileges** | Without schema USAGE a role cannot resolve the function; default privileges can silently re-create grants | USAGE only for principals that need it; default privileges reviewed. USAGE is a secondary control and is not relied on alone. |
| **Administrative powers (unavoidable)** | Superusers, holders of role-creation or role-administration rights, owners of the schema or database, and anyone who can change ownership or ACLs can obtain EXECUTE or act as the owner | **Not removed by any catalog query.** Reported separately in the gate (row CAT-1e) with an explicit accepted-administrative-authority statement; controlled by operational measures outside this task. |

Because the functions run with the owner's privileges, the owner's table privileges define the blast radius of any caller; that privilege set is a gate item (CAT-2). Membership and `SET ROLE` semantics differ between PostgreSQL versions (for example whether a set option exists), and the version in use is **UNKNOWN** here, so the gate queries must be written for the version actually used. This section chooses no credential, account, host or deployed role state and assumes none.

---

## 7. D-5 validation boundary

### 7.1 Definition
**Terminology.** In the first slice, "validated" means a **trusted adapter runtime assertion**: the adapter asserts that, before it calls F2, it performed checks 1–4 below on the bytes it published. It is a contract on the adapter's behavior. It is **not** an independently auditable per-generation fact: neither F2/F3 nor any persisted state lets a reviewer confirm afterwards that a given generation was validated, by which validator build, or with what verdict (§7.4, B-22), and the adapter's assertion is not independently proven (§4.4). A stronger statement needs a new persistence mechanism (S-7).

The adapter asserts, for one object generation, all of:
1. **Syntax/decoding and format integrity** of the representation named by the pair.
2. **Full structural and kind-specific semantic conformance** required by the pinned L2 definition (types, units, completeness and scope rules the kind contract declares).
3. **Required validator identity (a run-time requirement on the adapter, not a per-generation recorded fact)**: the validator contract id/semantic version named by L2 and a build digest permitted by the release manifest (§4.3). The adapter refuses to validate with anything else. That the named build validated *a given generation* is **not** established by the first slice or by closing O-2 (§7.4).
4. **Binding to the same immutable object generation F2 records**: locator, storage generation, content digest and byte length. The digest and length used for validation are those computed over the exact bytes the validator consumed.

### 7.2 Separation
Validation stops at conformance of the representation. Scientific validation, economic evaluation and production decisions are separate; a validated object is neither scientifically validated nor economically evaluated nor approved. Factory remains a variant generator and data-sufficiency filter, never an economic selector.

### 7.3 Read-back: digest and length suffice
Order of operations on the adapter [P]: stage bytes under adapter-only storage permission; compute digest and length in the **same pass** the validator reads (or validate a digest-checked snapshot); fsync the file; publish with a tested no-replace primitive (R20 §18.1: `RENAME_NOREPLACE` or a tested `link` fallback, never silent overwrite); fsync the containing directory; **read back** the published object's digest and length and compare them with the validated values; only then call F2.

A second full semantic parse is not required. Reasons: (a) the digest/length match proves the stored bytes equal the validated bytes, and a deterministic validator over identical bytes returns the same verdict; (b) the threats in scope are replacement or corruption between validation and publication and storage-level loss, which digest/length binding detects (R20 §13 item 5, §6.2); (c) a second parse would detect only validator nondeterminism, which is outside the threat model and is covered by validator pinning and review. The read-back digest equalling the validation-time digest also closes a validate-then-swap window even if storage permissions were weaker than intended. **NOT VERIFIED** on any actual host: no-replace behavior, fsync ordering and read-back are unproven until the §8 host evidence exists.

### 7.4 Validator provenance per generation and the limits of O-2 evidence (added in R66-R2-C1; evidence tiers added in R66-R2-C2)
**Traced mechanisms.** (a) R18's producer-identity dimension (code identity in the key) concerns the *producer* of an artifact, not the adapter's validator (R18 §3). (b) `research_execution_attempt` carries `code_identity` and `environment_identity`, but for research attempts, written by research writers, and not correlated with a generation or the adapter (B-22). (c) `artifact_production_attempt` and `artifact_attempt_transition` carry no validator or build field (B-22). (d) `artifact_generation_transition.evidence_ref` is an existing nullable opaque reference, but F2's DRAFT transition row and F3 have no input to fill it and no contract row defines it as validator evidence; using it would need a change to the F2/F3 contract (signatures are fixed by DL-072) and a defined meaning (B-22). (e) `artifact_conflict_incident.private_evidence_ref` is conflict-specific (F5). (f) R20 names no validation-evidence record.

**Can a release manifest plus an existing record establish the link?** No. The manifest identifies builds, not which build ran for an attempt; `verified_at` is the caller's own assertion and, with overlapping rollouts or a changed manifest history, does not select one build; and no existing durable, immutable, attempt-correlated execution record exists.

**What a real binding would require (not added here, not selected).** One of: a column or columns on the generation; use of `evidence_ref` with a defined, reviewed meaning (needs an F2/F3 contract amendment); an append-only adapter execution record keyed by attempt or generation (a new table, role and grant); or a sidecar object in the artifact store. Each is a **new persistence mechanism** and a separate Owner-reserved decision (S-7). Even the strongest of them records the **adapter's own claim**: it makes the claim durable, immutable and correlatable, not independently true.

**What each kind of evidence can and cannot establish.** The §8 gate mixes three kinds of evidence that must not be read as one another:

| Evidence | Can establish | Cannot establish |
|---|---|---|
| **Source-level review** (class Source: SRC rows) | The **intended** behavior of the adapter and definitions as written: that the code refuses a definition whose digest differs from the row, refuses a validator build not listed in the manifest, follows the §7.3 order and calls F2/F3 only after its checks | That the deployed process is that code; that any execution behaved as the source reads; anything about a persisted generation |
| **A controlled non-production test run** (class Runtime/test and Host: RUN and HST rows) | For **that run only**, bound to the preserved test evidence and to the named test object(s) and run: that the code under test, on those inputs, failed closed in the refusal cases and, for a named conformant test object, accepted it and completed F2/F3 for the **test generation**. A success is stated only in that form ("test run T accepted test object X; build as recorded in T's evidence") | Anything about other runs, builds, objects or generations, or about the deployed process; whether the build recorded in the test evidence is the build that runs elsewhere |
| **Nothing in the first slice** (an arbitrary persisted generation, examined after the fact) | — | That generation G was validated; by which validator build; with what verdict; that the adapter's assertion was true |

Without a durable attempt- or generation-correlated record (mechanisms (a)–(f) above provide none), O-2 **cannot** establish that a specific persisted generation was validated by a specific build, and it cannot independently prove the adapter's assertion. Self-attestation is not presented as independent proof anywhere in this proposal, and a passed gate is never to be read as "every generation is validated".

**Separation preserved.** None of these statements is scientific validation, economic evaluation or production approval. Format conformance, scientific validation, economic evaluation and Human Approval stay separate (§7.2, §4.5); a generation that conforms is not thereby scientifically validated, economically evaluated or approved.

---

## 8. D-7 — O-2 closing standard (an evidence gate)

O-2 may be considered for closure only when every **evidence row** below (SRC, CAT, HST, RUN, REV) passes by its stated class, on the actual source, catalog, approved non-production host and runtime, with raw evidence preserved and independently reviewed, **and** the limitation rows (CAT-1e, PRV-1) are reported in the evidence package. Closure itself is an Owner-recorded decision (S-6); this proposal does not close it. Unavoidable administrative powers and the narrowed validator-provenance guarantee are **reported**, not claimed away.

**Identifiers (R66-R2-C2).** SRC = source, CAT = catalog, HST = host, RUN = runtime/test, PRV = provenance limitation, REV = review. They no longer share names with the reserved decisions S-1…S-7 of §9. Mapping from the identifiers used in R66-R2 and R66-R2-C1: S-1…S-5 → SRC-1…SRC-5; C-1a…C-1e → CAT-1a…CAT-1e; C-2…C-4 → CAT-2…CAT-4; H-1…H-3 → HST-1…HST-3; R-1…R-5 → RUN-1…RUN-5; P-1 → PRV-1; V-1 → REV-1.

| ID | Claim | Class | Evidence | Pass criterion | A pass does not prove |
|---|---|---|---|---|---|
| SRC-1 | A trusted caller path to F2/F3 exists in source | **Source** | Repository path and symbol of the adapter's F2/F3 invocation; F2/F3 SQL source | The only code path calling F2/F3 is the adapter's publication step | That the deployed process is that code |
| SRC-2 | F2 compares the supplied pair with the row of the slot's kind contract | **Source** | F2 source clause; kind-contract DDL with the L1/L2 columns | Comparison present after replay (F2-6); F1 unchanged; no pin or set relation | That the catalog matches |
| SRC-3 | L1/L2/L3 resolve offline from pinned identities | **Source** | Adapter resolution code, definition file digests, release manifest | Resolution uses only the row's digest and local files; mismatch fails closed; no tag, branch or network use | That the host holds the same files |
| SRC-4 | The designed validation covers the §7.1 boundary and nothing economic or scientific | **Source** | L2 definition review and validator source | Every §7.1 item (1–4) is present in the designed adapter behavior; none of §4.5's excluded content | Absence of validator bugs; that the deployed adapter is this source; that any persisted generation was validated |
| SRC-5 | Adapter source states the run-time validator-identity check | **Source** | Adapter source and release manifest | The source shows refusal when the build is not listed for the id/semantic version the L2 file requires (intended behavior only) | That the check ran in any execution; that any particular generation was validated by a listed build (§7.4) |
| CAT-1a | Function ACL | **Catalog** | Function ACLs (`proacl`), `SECURITY DEFINER`, `search_path`, owner | No `PUBLIC` entry; exactly the publication role has an explicit EXECUTE entry other than the owner's own | That no other path exists (see CAT-1b to CAT-1e) |
| CAT-1b | Function owner is not a runtime principal | **Catalog** | Owner role attributes: login, superuser, inherit, password | Owner is non-login and not a superuser | That no one can act as the owner (CAT-1c) |
| CAT-1c | No application path to the owner or to the publication role's privileges | **Catalog** | Full role-membership graph in both directions with inherit and set options for the version in use; admin options on the owner role | No application principal other than the publication role can reach EXECUTE by inheritance, membership or `SET ROLE`; the publication role has no membership in or of an application role | Host or credential isolation |
| CAT-1d | `PUBLIC`, default privileges and schema USAGE | **Catalog** | Default ACL entries for the schema and function-creating roles; schema ACL | No default grant of EXECUTE to `PUBLIC` or other roles; schema USAGE limited as in §6.4 | That USAGE is sufficient as a control (it is secondary) |
| CAT-1e | Administrative powers (reported, not eliminated) | **Catalog** | List of superusers and of roles with role-creation or role-administration rights, schema and database owners, holders of admin options | The list is produced, each entry named in the evidence as **accepted administrative authority**, and no entry is an application principal | That administrative authority is absent: it is not, and a catalog query cannot remove it |
| CAT-2 | Adapter database privileges minimal; owner's privileges bounded | **Catalog** | Table, schema and sequence grants of the publication role and of the owner | Publication role: read on the slot and kind-contract rows it needs, EXECUTE on F2/F3, no direct write to generation or slot; owner privileges listed and justified by F2/F3 needs | Correctness of function bodies |
| CAT-3 | Kind-contract L1/L2 columns present, NOT NULL, immutable | **Catalog** | Column definitions, immutability guard on the table | Guard denies update, delete and truncate; columns NOT NULL | That evolution policy is correct |
| CAT-4 | Every generation's pair equals its slot's kind-contract pair | **Catalog** | Integrity query over fixtures/test data | Zero violations | Real-world data (none exists) |
| HST-1 | Process and credential isolation | **Host** | Sanitized description of identities and permissions on the approved non-production host | A non-adapter local principal cannot obtain the DB identity or write staging or final storage | Anything about hosts not tested |
| HST-2 | No-replace publication and fsync on the actual filesystem | **Host** | Sanitized evidence per R20 §13 items 1–5 and §18.1 | Exactly one concurrent publisher wins; the loser gets an explicit conflict; the winner's bytes unchanged; fsync ordering as tested; no silent fallback to overwriting rename | Power-loss durability unless actually tested (R20 §13 forbids that claim from a process-kill test) |
| HST-3 | Read-back digest and length binding | **Host + Runtime** | Run on the real filesystem, including after a controlled restart | Read-back values equal validation values; a tampered staged file is detected | Validator correctness |
| RUN-1 | F2/F3 ordering and failure windows | **Runtime/test** | Focused tests (crash or refusal at each window) | (a) crash after publish before F2: object retained as orphan, no registration; (b) F2 then crash before F3: DRAFT remains, F3 retry succeeds and is idempotent (F3-4); (c) stale fence: refusal, bytes preserved; (d) barrier open: `REJECTED_RESTORE_BARRIER`, orphan retained | Anything outside tested windows |
| RUN-2 | Orphan lineage and fencing | **Runtime/test** | Tests of exact-identity and exact-digest adoption, refusal from QUARANTINED, newer fence | Behavior equals R20 §2.2 | Production behavior |
| RUN-3 | Adapter L2/L3 checks fail closed in a controlled run | **Runtime/test** | Tests with a corrupted definition file, a missing pair, a build not in the manifest, with preserved test evidence naming the run, the test objects and the build under test | Each case fails closed before any publication, **in the named run** | Behavior outside that run and those objects; honesty of a compromised adapter; which build validated any persisted generation (§7.4) |
| RUN-4 | F2 pair refusal | **Runtime/test** | Test with a pair different from the slot's kind-contract row | `REJECTED_FORMAT_CONTRACT`, no write | — |
| RUN-5 | Same-request repeat after a definition change | **Runtime/test** | Test of the §5.2 steps 3–5 behavior against the fixture | Repeat returns `REUSED_FINALIZED`; a different-digest attempt yields `REJECTED_GENERATION_ALREADY_REGISTERED` or `CONFLICT_HOLD` as in §5.2 | That a new representation is possible for the same key (it is not) |
| PRV-1 | Validator provenance per generation is not established (**reported limitation**) | **Report (limitation)** | Statement in the evidence package | Not a pass/fail item. The statement must be present and must say that no per-generation validator binding exists unless S-7 was decided and implemented, that the SRC and RUN rows concern intended behavior and named test runs only, and that self-attestation is not independent proof | Nothing: it is not evidence and cannot pass; its presence shows only that the limitation was reported |
| REV-1 | Independent review and preserved evidence | **Review** | Review record in `reviews/`; raw evidence retained unaltered | Reviewed by someone other than the author; evidence not edited after review; lineage kept | — |

**Rules.** A design document, a SQL file or unit tests alone never close O-2. An evidence row passes only with its stated class of evidence. A failed or unknown evidence row keeps O-2 BLOCKED and is reported, not worked around. CAT-1e and PRV-1 are reported limitations: PRV-1 cannot pass and is not a closing criterion in its own right, and CAT-1e evidences only that the list of administrative powers was produced. Both must be present in the evidence package and accepted explicitly by the Owner when deciding closure (S-6); acceptance is not proof that the limitation is absent.

---

## 9. Integrated D-1…D-7 decision matrix and reserved decisions

| R66 item | Resolution in this proposal (after R66-R2-C2) | Depends on | Owner-reserved? |
|---|---|---|---|
| D-1 authority location (L1/L2/L3) | L1 = one pair + definition digest as columns of the immutable kind-contract row; L2 = content-addressed repository file; L3 = validator contract named in L2, builds pinned in the adapter release manifest (§4, §5.4) | D-2, D-4, D-5 | **Reserved:** L1 schema change (S-2). L2/L3 placement is a technical recommendation inside the same package |
| D-2 shape and who may create rows | One pair per kind-contract version as columns, written by the reviewed kind-contract authority path, which does not exist yet (§5.4). A new **logical** contract version (case A) is a new kind-contract version; physical-format evolution of an unchanged key is not available under the accepted rules and is not selected here | D-1 | **Reserved** (S-2) |
| D-3 sole caller | Publication role is the sole runtime-capable principal for F2 **and** F3, with owner, membership and administrative powers accounted for (§6.1, §6.4) | D-6 | **Reserved** (S-4: role/grant) |
| D-4 F2 evaluable format check | Yes: equality with the slot's kind-contract row; existing `REJECTED_FORMAT_CONTRACT`; no F1 change (§5.4) | D-1, D-2 | **Reserved** (S-3: amends accepted contract text) |
| D-5 meaning of validated | §7.1 (a trusted adapter runtime assertion in the first slice); read-back by digest and length (§7.3); validator identity is a run-time requirement, not a per-generation fact (§7.4) | D-1, D-6 | Technical recommendation; the narrowed provenance guarantee needs explicit acceptance (S-6), a stronger one needs S-7 |
| D-6 adapter identity and process boundary | One logical adapter; requirements, not topology (§6.2); host selection outside | D-3, D-7 | **Reserved** for credential custody and host/process configuration (S-5) |
| D-7 closing standard | The evidence gate of §8, including the administrative-power (CAT-1e) and provenance (PRV-1) limitation rows | all | **Reserved** (S-6: closure is an Owner decision) |

**Cross-dependencies resolved or blocked.** (i) D-4 depends on the corrected L1 placement; because it needs no pin or F1 change, the DL-070 amendment of the earlier version is no longer required. (ii) D-3 and D-6 share one boundary; the adapter's restore-barrier drain (§6.3) depends on D-6. (iii) D-5's validator pinning depends on the manifest location (§4.3) and its per-generation weakness is carried into D-7 as reported limitation PRV-1. (iv) D-7 needs an approved non-production host and filesystem (not selected: **BLOCKED** until the Owner names the environment under existing Lab and host restrictions). (v) The handoff of attempt id and fence to the adapter (U-2) is **not resolved** here. (vi) Evolution of a **physical** representation for an unchanged semantic request is **not available** under the accepted rules (§5.3 case B). It needs an explicit Owner decision among the S-2 alternatives: (a) a deliberate identity-policy change, (b) keeping one representation per key, or (c) a separately scoped representation-identity design; none is selected. A **logical** schema change (case A) already re-keys under R18 §3. An L2 change that alters no semantics (case C) is an unresolved gap (U-11).

**Successor decisions required (none is made here):**
| ID | Decision | Why Owner-reserved |
|---|---|---|
| S-1 | Supersede only the temporal clause of DL-073 (2) as in §3.2 | Changes an accepted decision |
| S-2 | (i) Add the L1/L2 columns to the immutable kind-contract row and create the reviewed path that writes kind-contract rows. (ii) Decide the policy for a **physical-format change of an unchanged semantic request**, choosing among: **(a)** approve a deliberate identity-policy change (treat such a change as a new kind-contract version, new identity and key: a change to what R18 §4 classifies as representation metadata, not an interpretation R18 already supports); **(b)** keep one physical representation per semantic key and accept the limitation (the current behavior); **(c)** commission a separately scoped representation-identity design. (iii) Classify, or leave unresolved, an L2 change that alters no semantics (case C, U-11) | Schema change to the accepted kind contract, a possible change to the semantic-identity rules of R18 §3/§4, and a new write path (`CLAUDE.md` §3) |
| S-3 | Amend DL-072/CONTRACT-5 F2-11 and §7/§7.2: the evaluable pair comparison; the format row stops being BLOCKED once S-1 and S-2 (i) are accepted and implemented | Changes accepted contract text (no signature, result code or field-mapping change) |
| S-4 | Create the publication role; grant F2 and F3 to it only; revoke from `PUBLIC`/`rss_writer`; require a non-login, non-invokable owner and no membership paths (§6.4) | Role/grant; security boundary |
| S-5 | Process/credential custody requirements and selection of the approved non-production host/filesystem | Credentials, host configuration; outside documentation |
| S-6 | Adopt the §8 closing standard, accept the reported limitations CAT-1e and PRV-1 (reported, not passable as proof), and keep closure itself an Owner decision | Governance |
| S-7 | **Not proposed; only if a stronger guarantee or a real need arises:** persistence for per-generation validator provenance (column, defined `evidence_ref`, adapter execution record or sidecar), several formats per kind version (set relations), or a representation identity dimension/record (S-2 alternative (c)) | Each is a new persistence or architectural mechanism and would touch accepted contracts |

---

## 10. End-to-end sequence and rollout (non-production only)

### 10.1 Sequence [P]
1. **Producer** calls F1 (as today, `rss_writer`), unchanged. F1 inserts the slot or reuses it; for a finalized key it returns `REUSED_FINALIZED` and the flow ends (§5.2).
2. The producer hands the **attempt id, fence and slot key** to the adapter (channel UNKNOWN, U-2; no payload).
3. **Adapter** reads the slot's kind-contract row (pair and definition digest); resolves L2 by digest and checks the validator build (§4.2–§4.3). Failure: stop, no publication.
4. Adapter stages, validates, publishes (no-replace), fsyncs and reads back (§7.3).
5. Adapter calls **F2** under the publication role: P0 barrier, fence, replay, metadata and the **pair comparison** (§5.4), parents, recovery link, conflict predicate, DRAFT insert (CONTRACT-5 §4).
6. Adapter calls **F3**: fence, state, lineage, eligibility, FINALIZED (CONTRACT-5 §5).
7. Failure windows follow §8 row RUN-1; orphan bytes are never silently adopted or deleted.

### 10.2 Rollout order (each step a separate task with its own review)
1. Owner decision package S-1…S-7 (this proposal as input). No work before it.
2. One documentation task: successor contract (F2 text, kind-contract column proposal, DDL proposal, role/grant proposal with owner and membership constraints, closing standard). No SQL execution.
3. SQL source and offline checks for the kind-contract columns and F2/F3 in a disposable fixture environment under DL-063's staged non-production authorization, only if the Owner accepts S-2…S-4.
4. Adapter library skeleton, L2 definition files for the first kind(s) and release manifest, with unit tests that need no host.
5. Host evidence task on the Owner-approved non-production host/filesystem (S-5): §8 rows HST-1…HST-3.
6. Integration and failure-window tests (§8 RUN-1…RUN-5).
7. Independent review and Owner decision on closing O-2 (S-6). Production remains out of scope throughout; Human Approval and `approve.py` are untouched.

---

## 11. Open unknowns and non-decisions

| ID | Item | Status |
|---|---|---|
| U-1 | Whether the trusted canonicalizer includes the kind contract version in the canonical request (R18 §3 requires it); it decides whether a new kind version yields a new key or an `IDENTITY_CONFLICT` for the same bytes | NOT VERIFIED; F1 only hashes and compares supplied bytes |
| U-2 | Handoff of attempt id and fence from producers to the adapter; who may invoke the adapter | UNKNOWN |
| U-3 | Need for physical-format evolution of an unchanged semantic request (case B), for several concurrently acceptable formats per kind version, or for several representations of one semantic artifact | UNKNOWN; no demonstrated need; the policy choice is S-2 (a)–(c); any multi-representation mechanism is S-7 |
| U-4 | The reviewed authority path that writes kind-contract rows (none exists) | UNKNOWN; part of S-2 |
| U-5 | Per-generation validator provenance persistence | NOT PROPOSED; a new mechanism (S-7); the first slice carries only the limits stated in §7.4 |
| U-6 | Whether kinds with several completeness classes need different formats | UNKNOWN; not analyzed |
| U-7 | Actual host, filesystem, no-replace primitive support, fsync behavior, credential custody mechanism | UNKNOWN; not inspected |
| U-8 | Deployed role state, PostgreSQL version and its membership/`SET ROLE` semantics | UNKNOWN; not inspected; gate queries must match the version in use |
| U-9 | Exact wording of the Owner's delegation | NOT VERIFIED here (not stored in the repository) |
| U-10 | How administrative powers are controlled operationally | UNKNOWN; outside this task; reported in CAT-1e |
| U-11 | Classification of an L2 definition change that alters no logical semantics (metadata, validator reference, packaging) as a semantic contract change or an implementation/package change; the digest binding cannot distinguish them without changing identity (§5.3 case C) | OPEN (unresolved); no mechanism proposed; a kind-contract-authority and Owner matter (S-2 (iii)) |

---

## 12. Independent-review findings disposition (R66-R2-C1 and R66-R2-C2)

**R66-R2-C1 disposition.**

| Finding | Evidence | Status |
|---|---|---|
| **1. Format-set revision, slot identity, R18/DL-044** (blocking) | F1 source lines 183–194, 210–236, 273–286 (B-19): same request reuses the slot, the only insertion point for a pin is the first insert, `REUSED_FINALIZED` ends the flow; R18 §3/§4/§5; DL-044 and the one-finalized index (B-20, B-21); lifecycle in §5.2 | **Corrected in R66-R2-C1:** the pin design is withdrawn and one physical representation per key (REP-1) is stated as current behavior. **Superseded in part by R66-R2-C2 (C2-1):** the C1 statement that a new kind-contract version is the only evolution path is withdrawn for physical-format changes. F1 and DL-070 are unchanged; R18 and DL-044 are preserved, not reinterpreted. **Residual:** U-1, U-3, U-11 |
| **2. Function owner and ACL semantics** (blocking for D-3/D-7) | CONTRACT-5 §1 (`SECURITY DEFINER`, owner `rss_owner`); B-16; PostgreSQL owner semantics as described in §6.4 (stated as general behavior, NOT VERIFIED against a server here) | **Corrected.** §6.4 separates runtime-capable principals, the owner, role paths, `PUBLIC`/default privileges/USAGE and administrative powers; §8 rows CAT-1a…CAT-1e, CAT-2 (identifiers as renamed in R66-R2-C2) replace the former single ACL row and report administrative powers separately. **Residual:** U-8, U-10 |
| **3. Per-generation validator provenance** (material contract gap) | §7.4 trace: R18 §3 (producer identity only), B-22 (`evidence_ref` unfilled by F2/F3; research-attempt identities; no validator field), R20 (no record) | **Narrowed, unresolved.** No existing mechanism binds validator build to a generation; §4.4, §7.1 item 3, §8 (SRC-5, RUN-3, PRV-1) and U-5 now say so; self-attestation is not described as independent proof. A stronger guarantee needs a new persistence mechanism (S-7, not proposed). **Residual:** S-7 |

**R66-R2-C2 disposition (added in R66-R2-C2).**

| Finding | Evidence | Status |
|---|---|---|
| **C2-1. Option R-2 of R66-R2-C1 contradicted R18 §4** | R18 §3 (logical contract version is an identity dimension), R18 §4 (physical format/codec/version is representation metadata), R18 §5 items 1, 2, 8; F1 Step 10; DL-044; §5.2 lifecycle | **Corrected.** §5.3 separates case A (new logical contract version: the R18-supported identity consequence), case B (physical change: same key, unavailable under the current R18/DL-044/F1, needs an explicit Owner decision and possibly a successor; no key, table or dimension chosen) and case C (L2 change with no semantic change: the digest binding cannot classify it without changing identity; unresolved). "A new kind-contract version is the only path" is withdrawn for case B. S-2 lists alternatives (a)–(c) honestly, (a) being a policy change and not an existing R18 reading. The revision-pin design stays withdrawn. **Residual:** U-1, U-3, U-11, S-2 |
| **C2-2. O-2 evidence language overstated per-generation validation** | §7.1 item 3 against §7.4; B-22 | **Corrected.** "Validated" is defined as a trusted adapter runtime assertion; §7.4 separates source intent, controlled-test-run evidence bound to its test object and run, and what cannot be established for a persisted generation; SRC-4, SRC-5, RUN-3 and PRV-1 carry the same limit, and PRV-1 is a reported limitation that cannot pass. Format conformance, scientific validation, economic evaluation and production approval stay separate. **Residual:** S-7 (not proposed) |
| **C2-3. Identifier collision** | §8 against §9 | **Corrected.** Gate rows are renamed SRC, CAT, HST, RUN, PRV, REV with a mapping in §8; the reserved decisions S-1…S-7 are unchanged; cross-references are updated, including a stale reference in §6.4 that pointed to C-4 (the pair-integrity row) for the owner-privilege set, which is row C-2 (now CAT-2). Option labels of §5.4 use REP-1…REP-3 so they do not collide with the runtime rows either |

---

## 13. What this document does not do

It creates no schema, relation, column, role, grant, credential, service, daemon, broker, queue, registry, sidecar, adapter or configuration; edits no signature, result code, lock order, P0 barrier, territory invariant, DSL behavior, Factory role, scientific/economic separation, production gate or DL-044 rule; records no decision and edits no accepted decision, `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ran no code, SQL, PostgreSQL, Lab, runtime, test or benchmark, inspected no host or filesystem, read no payload bytes, real, guarded or market data; and does not mark O-2 closed or F2/F3 implementation-ready. R66, R65 CONTRACT-5, R18, R20 and earlier history are preserved and unedited.
