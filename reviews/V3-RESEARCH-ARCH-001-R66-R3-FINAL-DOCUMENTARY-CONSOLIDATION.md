# V3-RESEARCH-ARCH-001-R66-R3 — Final documentary consolidation and Owner decision capture

**Task:** V3-RESEARCH-ARCH-001-R66-R3 (Channel A file `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R66-R3_2027-01-01_final-documentary-consolidation.md`)
**Date:** 2027-01-01
**Base / execution-start HEAD:** `e725ed25db6cbcc0f9cbbc3f090e9b6d8613bb37` (task commit; parent and task base `f9701d1ecb9ef20c0e9abc72cdc11506504b3257`, the R66-R2-C3 tip). The remote task-branch tip equalled this value when execution started.
**Status of this document:** a dated, append-only **documentary consolidation**. It is not an Owner decision, edits no accepted decision, and does not accept any recommendation of R66-R2. **O-2 stays BLOCKED.** The R66-R2 proposal stays **PROPOSED**; its historical text is not edited by this task.
**Historical inputs (preserved, unedited by this task):** `reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md`, `reviews/V3-RESEARCH-ARCH-001-R66-R2-INTEGRATED-PUBLICATION-ARCHITECTURE-PROPOSAL.md` (as of R66-R2-C3), `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-R2-REPORT.md`, `reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-5.md`, R18, R20.

Status vocabulary follows `CLAUDE.md` §6 literally. The five classifications required by the task are used **exactly** in §5: OWNER-ACCEPTED WORKING PRINCIPLE, CURRENT ACCEPTED BASELINE, RECOMMENDATION — OWNER DECISION REQUIRED, FUTURE CANDIDATE, BLOCKED PENDING EVIDENCE. Source facts are tagged **[S: path, lines]**, accepted decisions **[D: DL-nnn]**. A claim without a tag is a statement about the proposal itself.

**Provenance of the Owner's instruction.** The R66-R3 task states that the Owner explicitly approved this documentary task and the working principles of §3. The Owner's own message is **not stored in this repository**; its exact wording is NOT VERIFIED here, and the approval is taken only as the task text states it (same handling as DL-073's provenance note).

---

## 1. Executive conclusion

1. **O-2 is not closed and cannot close from documents.** The base has no trusted publication adapter/caller, no F2/F3 source and no F2/F3 EXECUTE grant to any role, no persisted format-contract source and no reviewed writer of kind-contract rows (§2). Closure needs the actual caller, contract resolution, ACL, process/credential boundary, target-host publication durability/read-back and F2/F3 recovery evidence (§7).
2. **First-slice baseline = REP-1.** One semantic `artifact_key` has exactly one physical representation. This is existing, source-backed behavior (F1 reuse, one-FINALIZED index, DL-044 conflict) and is not changed by anything here. Multiple physical representations of one key are a **FUTURE CANDIDATE** that needs a separate identity and lifecycle design (§5, §6).
3. **U-11 has a coherent design recommendation, not an implementation.** Separate the *semantic conformance definition* (immutable, digest-bound, identity-relevant) from *validator implementation, packaging and release identity* (manifest-pinned, identity-neutral). The current schema, F1, F2 and F3 do **not** support this separation today (§4). The recommendation needs an Owner decision and one missing rule (the canonical form of the semantic section), so U-11 is recorded as **resolved as a recommendation with a precise remaining blocker**, not as closed.
4. **None of S-1…S-7 is Owner-accepted.** Each is classified in §5.
5. **Working principles are now recorded.** The seven solution-search and conceptual-reuse principles of §3 are recorded as DL-077 and in the stable instructions, with their limits. They change no safety invariant, policy, scope, risk acceptance or production control.
6. **Delegation wording is clarified, not changed** (§8). Owner-reserved matters are unchanged.
7. **Record synchronization is partial.** `DECISION_LOG.md` and `CURRENT_STATE.md` were updated. `NEXT_ACTIONS.md` could not be committed: the repository pre-commit rule LINK001 blocks any staged change to it because of 14 pre-existing dead links, and the hook must not be bypassed. The exact proposed rows are in §9 so that the update can be applied once the links are handled by a task that is allowed to do so.

---

## 2. Source-traced baseline

Facts below were re-read at the execution-start HEAD in this task (direct reads and searches; nothing was executed).

| # | Fact | Source |
|---|---|---|
| B-1 | R18 lists the artifact kind and the **logical payload/schema contract version** as a semantic identity dimension; "physical format/codec/version", the content digest, byte length and locator are **representation metadata** that do not by themselves define the semantic request; a compression/encoding change may change the digest while preserving the same semantic request; readability is a consumer compatibility check. Reuse requires the same kind and logical contract version and key (§5 items 1–2, 8). | **[S: reviews/V3-RESEARCH-ARCH-001-R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md, lines 37–82]** |
| B-2 | PostgreSQL never reads payload bytes; the publication adapter owns no-replace publication, fsync and read-back. | **[D: DL-036]** (DECISION_LOG line 73); R20 §2.1, §18.1 |
| B-3 | No finalized-artifact replacement in the initial profile; a different digest for the same key remains a conflict. | **[D: DL-044]** (line 86) |
| B-4 | F1 inserts the slot `ON CONFLICT (artifact_key) DO NOTHING`, compares identity fields including `kind_contract_version` against the existing slot (`IDENTITY_CONFLICT` on a difference), returns `REUSED_FINALIZED` for a finalized key, and has no format input. | **[S: sql/rss_reserve_artifact_attempt.sql, lines 186–194, 230–235, 284]** |
| B-5 | At most one FINALIZED generation per key. | **[S: sql/r56c2_f4_fixture_b_tables_functions.sql, line 336]** |
| B-6 | `artifact_kind_contract` has primary key `(artifact_kind_id, contract_version)` and no format or definition-digest column; `artifact_generation` has NOT NULL `format_contract_id` and `format_contract_version`. | **[S: same file, lines 2–16 and 307–308]** |
| B-7 | F2 and F3 have contract text only; no SQL source file mentions `register_generation` or `finalize_generation`. The only `GRANT EXECUTE` of a writer function to `rss_writer` in the installed fixture files is F4's. CONTRACT-5 states a grant intention ("`EXECUTE` granted to `rss_writer` only") that DL-072 did not approve as a grant. | **[S: sql/ (search over the directory); reviews/…CONTRACT-5.md line 85]**; **[D: DL-072]** (line 149) |
| B-8 | F2/F3 signatures, result codes and field mapping are fixed by accepted decisions; O-1 = Option B (every other generation of the key), O-2 = Option C under a strict evidence condition that is currently unmet; reference selection; O-3…O-7 and field mapping; O-8 current-truth replay. | **[D: DL-072, DL-073, DL-074, DL-075, DL-076]** (lines 149–157) |
| B-9 | No trusted publication adapter or caller, no per-kind format-contract source and no production writer of kind-contract rows exists in tracked files (searches recorded in R66 §3). | reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md §3 (historical; not re-run here) |
| B-10 | No persisted mechanism binds a validator build or verdict to a generation: `evidence_ref` on the generation-transition table is nullable and unfilled by F2/F3; research-attempt identities are not adapter-correlated. | R66-R2 proposal §7.4 and B-22 (historical; source lines listed there) |
| B-11 | Standing authorization for routine work within approved scope, and the Owner-reserved list. | **[D: DL-016]** (line 26); PISHADOW_V3.md §3, §5 |

Not re-read in this task: F2-3/F2-6/F2-7/F2-13/F2-14 clause text of CONTRACT-5 and R20 bodies (the R66-R2-C1 trace is relied on, not repeated).

---

## 3. Owner-approved working principles (WP-1…WP-7)

Recorded as **[D: DL-077]** (append-only). Scope: **working/research principles**. They are not permission to change safety invariants, policy, scope, risk acceptance or production controls, they introduce no dependency, service, registry or infrastructure, and they do not accept any technical recommendation of R66-R2.

| ID | Principle | Concise rationale and boundary |
|---|---|---|
| WP-1 | Search for mature, already available solutions before designing new infrastructure. | Avoids reinventing; consistent with "minimal change over new architecture" (PISHADOW_V3 §1). |
| WP-2 | Consider combinations of proven components and patterns from different systems. | A needed property may be covered by combining patterns, not by one product. |
| WP-3 | Full product compatibility is not required for conceptual reuse: a design pattern, protocol, data model, validation method or operational technique may be useful independently. | Example used in R66: the commit authority checks declared identity at commit (Iceberg, delta-rs) without adopting those products. |
| WP-4 | Distinguish conceptual reuse from adopting a dependency, deploying a service or importing an entire product architecture. | Conceptual reuse needs no approval as such; a dependency, service or imported architecture still needs the approvals `CLAUDE.md` §3 requires. |
| WP-5 | Prefer the smallest combination that satisfies the proven requirement; add no registry, broker, service, daemon, queue, credential store, dependency or architectural layer without a demonstrated real gap and any required Owner approval. | Restates PROJECT_INSTRUCTIONS §3 for solution search. |
| WP-6 | Record the selected direction, rationale, rejected alternatives and boundary conditions so the same settled question is not repeatedly debated. | Reviewers and implementers cite the record instead of re-deriving. |
| WP-7 | Reopen a settled technical direction only when new evidence, a demonstrated defect, a materially better solution or a changed constraint justifies it; preserve the prior decision and lineage when superseding. | Reopening is allowed, repetition without cause is not. Superseding an accepted decision remains an Owner matter. |

NOT VERIFIED: that WP-4…WP-7 are worded by the Owner exactly as listed; the task lists all seven as the Owner-approved principles, and that is the only basis.

---

## 4. U-11 and L1/L2/L3 — documentary resolution

### 4.1 What is semantic and immutable, and what is implementation/build metadata (RECOMMENDATION)

| Content | Class | Where it lives in the recommendation | Identity effect |
|---|---|---|---|
| Artifact kind id and logical payload/schema contract version | **Semantic identity** (R18 §3) | Kind-contract row key `(artifact_kind_id, contract_version)` — exists today | A change is a new contract version: new identity and key |
| The **semantic conformance definition**: schema, types, units, completeness and scope rules, the rules that decide which payloads conform, and the validator **contract** id and semantic version that fixes those verdict rules | **Semantic, immutable** | "Semantic section" of the L2 definition; its canonical form is hashed into one `definition_digest` stored in the kind-contract row | A change alters the digest, so it is a new logical contract version (a new kind-contract row) |
| Physical format/codec pair (`format_contract_id`, `format_contract_version`) | **Representation metadata** fixed per kind-contract version under REP-1 | Columns of the kind-contract row (S-2 (i)) | No identity effect; a change for an unchanged key is unavailable under REP-1 (§6) |
| Definition-file metadata, comments, packaging, formatting outside the semantic section | **Non-semantic** | "Non-semantic section" of the L2 file, excluded from the digest | None; the digest is unchanged |
| Validator **build** digest, release identity (repository commit, release manifest) | **Implementation/build** | Adapter release manifest, outside the database | None; the manifest may change without a new contract version, provided the validator semantic version and the semantic section are unchanged |

### 4.2 Digest and version relationships (precise)
1. `artifact_key = sha256(canonical request)` includes kind id and logical contract version (R18 §3); it does **not** include format, the definition digest, a build digest or a release id. **[S: exists]**
2. `definition_digest` = SHA-256 of the **canonical semantic section** of one L2 definition; exactly one per kind-contract row; immutable with the row. **[not implemented]**
3. The adapter recomputes the canonical form of the semantic section from its local definition file and compares it with the row's `definition_digest`; a mismatch or a missing file refuses publication. The non-semantic section is not hashed for this purpose. **[not implemented]**
4. A change confined to the non-semantic section or to a build/release identity leaves `definition_digest` and the contract version unchanged, so it is **not** a semantic contract change (this is the former case C of R66-R2 §5.3). A change to the semantic section changes the digest and is a new logical contract version (former case A). A change of physical format with unchanged semantics is former case B: unavailable under REP-1.
5. A validator change that alters which payloads conform to an unchanged written definition is a defect correction of the validator build: it is a manifest/release matter only if the validator semantic version named in the semantic section is unchanged; if the verdict **rules** change, the semantic version changes, the semantic section changes, and it is a semantic contract change.

### 4.3 What the current repository does and does not support
- **Not supported today:** the kind-contract row has no `definition_digest` or format column (B-6); no L2 file, no canonical form, no manifest and no adapter exist (B-9); F2 has no pair or digest comparison in any source (B-7); F1 is unchanged and needs no change. The separation is therefore a **design recommendation**, not an implemented fact.
- **Conflict with R66-R2 wording to be superseded, not edited:** R66-R2 §4.1–§4.2 describe hashing the **raw bytes** of the L2 file ("no normalization"). Under this recommendation the adapter hashes only the canonical semantic section. If the Owner accepts the recommendation, a successor contract text replaces those two statements; R66-R2 stays as historical record.
- **Approval required (RECOMMENDATION — OWNER DECISION REQUIRED):** S-2 (i) the schema columns and the kind-contract writer path; S-2 (iii) the classification rule above; S-1/S-3 for the contract text; the canonicalization rule in §4.4.

### 4.4 Precise remaining blocker for U-11
The **canonical form of the semantic section** (field ordering, number and string representation, null/not-applicable handling, how the validator semantic version is embedded) is **undefined**. R18 §3 requires canonicalization to be deterministic and versioned; no such rule exists for L2. Until it is defined and accepted, the digest relationship in §4.2 cannot be evaluated. This is the only new item that this consolidation leaves open; it is a documentation task, needs no code, and is listed as NEXT-1 in §9. Secondary assumption: that the validator semantic version belongs to the semantic section (it determines verdict rules). This is a recommendation, not a finding from a source.

---

## 5. Decision / status matrix

| Item | Classification | Basis and reference | What is **not** established |
|---|---|---|---|
| WP-1…WP-7 (§3) | **OWNER-ACCEPTED WORKING PRINCIPLE** | DL-077, taken from the R66-R3 task's statement of the Owner's approval | The Owner's exact wording (NOT VERIFIED); no effect on safety/policy/scope/risk/production |
| REP-1: one physical representation per semantic key | **CURRENT ACCEPTED BASELINE** | B-1, B-3, B-4, B-5; DL-044; R18 §4 | Not a new decision; nothing is changed |
| Alternative representation models (REP-2 treat a physical change as a new kind-contract version; REP-3 representation dimension or record) | **FUTURE CANDIDATE** | R66-R2 §5.4; REP-2 is a policy change to what R18 §4 classes as representation metadata, REP-3 a new identity/lifecycle mechanism | No demonstrated need (U-3); not a first-slice requirement; either needs its own Owner decision (S-2 (ii), S-7) |
| L1 (format pair and definition digest as columns of the immutable kind-contract row) | **RECOMMENDATION — OWNER DECISION REQUIRED** (S-2 (i)) | R66-R2 §4–§5.4; B-6 | Columns do not exist; F2 comparison does not exist |
| L2 (content-addressed definition file) and L3 (validator contract named in L2; builds pinned in the adapter release manifest) | **RECOMMENDATION — OWNER DECISION REQUIRED** | R66-R2 §4; this document §4 | No L2 file, manifest or validator exists |
| U-11: semantic versus implementation/build separation | **RECOMMENDATION — OWNER DECISION REQUIRED** (S-2 (iii)) | §4 | Schema/F2 do not support it today; canonical form undefined (§4.4) |
| Adapter and F2/F3 trust boundary: the publication role is the sole runtime-capable principal for F2 and F3 | **RECOMMENDATION — OWNER DECISION REQUIRED** (S-4) | R66-R2 §1, §6; it differs from CONTRACT-5's stated grant intention (`rss_writer`) (B-7) | No adapter, no role, no grant exists; F2/F3 have no source |
| Existence of a trusted adapter/caller and the runtime principal set | **BLOCKED PENDING EVIDENCE** | DL-073 (2); B-7, B-9 | Cannot be shown by documents |
| F2/F3 signatures, result codes, field mapping, O-1/O-3…O-8 | **CURRENT ACCEPTED BASELINE** | DL-072…DL-076 | Not implemented; F2/F3 source absent |
| Validator identity/provenance limits: validation is a trusted adapter runtime assertion; no per-generation binding exists | **BLOCKED PENDING EVIDENCE** (for any per-generation claim) | B-10; R66-R2 §7.1, §7.4 | That a given generation was validated, by which build, or that the adapter was truthful |
| Stronger provenance persistence (column, defined `evidence_ref`, execution record, sidecar) | **FUTURE CANDIDATE** (S-7) | R66-R2 §7.4 | Not proposed; a new persistence mechanism |
| Attestation/provenance frameworks such as in-toto or SLSA | **FUTURE CANDIDATE**, not retained as a requirement | Not analyzed in R66 or R66-R2 (no mention in either file); named here only as a class of existing solutions WP-1…WP-3 direct a future search to consider | Nothing about their properties or fit is asserted; no dependency or requirement |
| ACL (function ACL, owner, role paths, `PUBLIC`, default privileges, USAGE, administrative powers) | **BLOCKED PENDING EVIDENCE** | R66-R2 §6.4, rows CAT-1a…CAT-4 | Deployed roles and PostgreSQL version UNKNOWN; catalog evidence NOT RUN |
| Host/filesystem: no-replace publication, fsync, read-back, credential custody | **BLOCKED PENDING EVIDENCE** | R66-R2 §7.3, rows HST-1…HST-3; R20 §13, §18.1; DL-036 | No approved non-production host; NOT VERIFIED |
| S-1 supersede only the temporal clause of DL-073 (2) | **RECOMMENDATION — OWNER DECISION REQUIRED** | R66-R2 §3.2, §9 | Not decided; O-2 stays BLOCKED either way |
| S-2 L1/L2 columns and writer path; representation-evolution policy (a)/(b)/(c); U-11 classification | **RECOMMENDATION — OWNER DECISION REQUIRED** | R66-R2 §5.4, §9; this document §4, §6 | Not decided. For the first slice (b)=REP-1 is already the baseline; choosing (a) or (c) is a future-candidate decision |
| S-3 amend DL-072/CONTRACT-5 F2-11 and §7 for the pair comparison | **RECOMMENDATION — OWNER DECISION REQUIRED** | R66-R2 §9 | Depends on S-1 and S-2 (i) |
| S-4 publication role, grants, owner non-login, no membership paths | **RECOMMENDATION — OWNER DECISION REQUIRED** | R66-R2 §6.4, §9 | No role or grant exists |
| S-5 credential/process custody and selection of the approved non-production host | **RECOMMENDATION — OWNER DECISION REQUIRED**; the evidence it enables is **BLOCKED PENDING EVIDENCE** | R66-R2 §9, §11 (U-7) | Host not named or inspected |
| S-6 adopt the O-2 closing standard and accept the reported limitations (CAT-1e, PRV-1) | **RECOMMENDATION — OWNER DECISION REQUIRED** | R66-R2 §8, §9 | Closure itself remains an Owner decision |
| S-7 persistence for provenance, several formats per kind version, or a representation dimension | **FUTURE CANDIDATE** (not proposed) | R66-R2 §9 | Only if a stronger guarantee or real need arises |
| O-2 closure | **BLOCKED PENDING EVIDENCE** | DL-073 (2); §7 | Not closed; not claimed |

Unknowns U-1…U-11 of R66-R2 §11 stay visible and unresolved except as stated in §4 for U-11; none is closed by this document.

---

## 6. First slice versus future candidates

**First slice (what a later task may assume, each item still subject to the Owner decisions marked in §5):**
- REP-1 (current baseline); F1, DL-044 and R18 unchanged.
- One adapter under one publication identity; F2/F3 as fixed by DL-072…DL-076; validation as a trusted adapter runtime assertion; read-back by digest and length (R66-R2 §7.3).
- L1 as one format pair plus a definition digest on the immutable kind-contract row; L2 as a repository definition with a semantic section (§4); L3 named by L2 and pinned by the adapter release manifest — **all** pending the S-1…S-6 decisions.

**Future candidates (not requirements, not dependencies, not implied by anything above):**
- Several physical representations of one semantic key: needs a separate identity and lifecycle design covering key/identity dimension, the one-FINALIZED rule, DL-044 conflict semantics and F1 inputs (REP-2/REP-3, S-2 (ii), S-7).
- Durable per-generation validator provenance (S-7); attestation/provenance frameworks (in-toto, SLSA) — neither analyzed.
- Any several-formats-per-kind-version mechanism.

A future possibility never becomes an implicit dependency: a task that needs one must say so and obtain its own decision.

---

## 7. O-2 evidence matrix and explicit non-closure

Rows are those of R66-R2 §8 (identifiers SRC, CAT, HST, RUN, PRV, REV). Status at this document: **no row has been evidenced.**

| Row group | Class | Status | Blocked by |
|---|---|---|---|
| SRC-1…SRC-5 | Source | **NOT EVIDENCED** | No adapter, F2/F3 source, kind-contract columns or manifest exist |
| CAT-1a…CAT-1e, CAT-2…CAT-4 | Catalog | **NOT RUN** | No roles, grants or columns exist; deployed state UNKNOWN |
| HST-1…HST-3 | Host | **NOT RUN** | No approved non-production host (S-5) |
| RUN-1…RUN-5 | Runtime/test | **NOT RUN** | No implementation |
| PRV-1 | Reported limitation | **Cannot pass** — must be stated and accepted (S-6) | Structural: no per-generation binding |
| REV-1 | Independent review of evidence | **NOT RUN** | No evidence exists |

**Explicit non-closure statement.** O-2 is **BLOCKED**. This consolidation, the R66-R2 proposal, the Channel B reports and any unit tests do not close it. Closure requires the evidence rows above, independent review, and an Owner-recorded decision. No runtime, host, catalog or test evidence was produced or claimed by R66-R3.

---

## 8. Delegation and decision authority — clarification record

Reviewed for wording that makes routine, already-delegated technical choices escalate to the Owner repeatedly:
- **`CLAUDE.md` §3** said Claude must not make "architecture or policy decisions" and must "present options and consequences; wait for the decision" — read alone, it could be taken to cover any technical choice. A clarifying sentence now states that ordinary implementation choices inside the assigned task and its scope are Claude's to make and report, and that the wait-for-decision rule applies to Owner-reserved matters and to matters outside the task's scope.
- **`PROJECT_INSTRUCTIONS.md` §5** said routine work proceeds under DL-016 but did not say who makes routine technical analysis and choices. A clarifying bullet now states the split of ChatGPT (integrates, investigates alternatives, defines and prioritizes tasks, gives a best-supported recommendation), Claude (implements and makes ordinary choices within the task) and the Owner (architecture, policy, priorities, scope, risk acceptance, production approval), and that technical decisions may be improved when evidence supports it with history and dependency impact preserved.

Both edits restate `PISHADOW_V3.md` §2, §3 and §5 and DL-016; neither widens the standing authorization, neither reduces the Owner-reserved list, and `PISHADOW_V3.md` and DL-016 are unchanged. **Exact governance conflict to report for the Owner:** `PROJECT_INSTRUCTIONS.md` §8 says the repository file mirrors the instruction setting installed in ChatGPT, and that the file changes only through an explicit Owner-approved governance update. The task authorizes the mirror edit, but the **installed ChatGPT setting is not changed by this task** and the two now differ until the Owner synchronizes them. The file's version line was left unchanged because an Owner-chosen version is a governance act; whether the edit counts as the §8 "explicit Owner-approved governance update" rests on the task's statement of Owner approval (NOT VERIFIED beyond it).

---

## 9. Record synchronization

| Record | Action in R66-R3 | Note |
|---|---|---|
| `DECISION_LOG.md` | Appended **DL-077**: only the seven working principles | No R66-R2 recommendation is recorded as a decision; DL-016 and all earlier entries untouched |
| `CURRENT_STATE.md` | Appended a new section (after §20EL): documentary status, proposal status, working principles, unresolved decisions, O-2 blocker | Historical checkpoint; no runtime or host verification implied |
| `PROJECT_INSTRUCTIONS.md`, `CLAUDE.md` | Clarifying wording (§8 above); principles pointer | Mirror desynchronization flagged for the Owner |
| `NEXT_ACTIONS.md` | **Not changed — blocked.** The repository pre-commit hook reports LINK001 for 14 lines of this file whenever it is staged (lines 65, 67, 78, 116, 129, 132, 134, 135, 137, 139, 141, 142, 150, 174 at the base). The hook was not bypassed | The items below are proposed text only |

**Proposed `NEXT_ACTIONS.md` text (PROPOSED; not applied).** Item 135 is stale: its "WAITING FOR OWNER" status predates DL-073…DL-076, which resolved O-1 and O-3…O-8 and the field mapping; O-2 remains BLOCKED. Proposed new rows, to be added by a task allowed to resolve the LINK001 findings first:
- **136 — V3-RESEARCH-ARCH-001-R66 series (R66…R66-R3):** trusted-publication-boundary design and integrated proposal; documentary consolidation. Owner of action: ChatGPT (independent review and synchronization). Status: **DONE — DOCUMENTARY CONSOLIDATION PUBLISHED ON TASK BRANCH; independent review of R66-R3 pending.** R66-R2 stays PROPOSED; O-2 BLOCKED. Depends on: this consolidation, DL-073, DL-077.
- **137 — Owner decision package S-1…S-7** (with S-2 (i)–(iii) split as in §5). Owner of action: Owner. Status: **WAITING FOR OWNER.** Depends on: item 136. No implementation, DDL, SQL, tests, host or data activity authorized.
- **NEXT-1 — Define the canonical form of the L2 semantic section** (§4.4): documentation only. Owner of action: ChatGPT (task) / Claude (draft). Status: **OPEN**; depends on the S-2 (iii) decision. It is not started.
- **NEXT-2 — Resolve the 14 LINK001 findings in `NEXT_ACTIONS.md`** so that the file can be staged (a task scoped for it; the findings point to files of other branches, so correcting them rewrites historical rows and was outside R66-R3).

The next bounded action after this task is the independent review of R66-R3, then the Owner decision package (S-1…S-7).

---

## 10. Alternatives considered and rationale

| Alternative | Disposition | Reason |
|---|---|---|
| Format-set revisions pinned into the slot by F1 (R66-R2) | **Withdrawn** in R66-R2-C1; stays withdrawn | F1 reuses the slot and never revisits a value stored at insertion; a later revision cannot serve an existing key; no demonstrated need for several formats per kind version |
| Treat a physical format change as a new kind-contract version (REP-2) | FUTURE CANDIDATE | R18 §4 classes it as representation metadata; adopting it is a policy change, not an existing reading |
| Representation identity dimension or record (REP-3) | FUTURE CANDIDATE | New identity/lifecycle mechanism; touches R18, DL-044 and F1 |
| Database-side payload validation | Rejected | Would make PostgreSQL read payload bytes, contrary to DL-036 and R20 §2.1/§18.1 |
| Caller assertion alone as validation | Rejected | Fixed F2 signature has no proof parameter; DL-073 forbids downgrade to an unvalidated caller assertion |
| Hash the raw L2 bytes (R66-R2 §4.2) | Superseded as a **recommendation** by the semantic-section digest (§4) | Raw-byte hashing cannot separate a semantic change from a packaging change (U-11) |
| Per-generation validator provenance now | FUTURE CANDIDATE (S-7) | Needs a new persistence mechanism; no demonstrated need for the first slice |

**Mature patterns used conceptually (WP-1…WP-4), no dependency or product adopted.** From the R66 comparison of lakeFS, delta-rs and Iceberg (reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md, §5 "Patterns taken"): the committing authority checks the declared identity against its own persisted state instead of trusting the client (Pi Shadow analogue: F2 compares the format pair with the kind-contract row); publication correctness rests on a storage-level no-replace primitive (already required by R20 §18.1); failures are classified by whether a refreshed retry can succeed. Those sources were summarized by fetch tools in R66 and are NOT VERIFIED against raw pages (R66 §10); none shows a commit authority reading payload bytes, so that step remains the adapter's. Content addressing by digest is likewise used as a pattern (the definition digest), not as a dependency.

---

## 11. References and verification record

- Decisions re-read in `DECISION_LOG.md`: DL-016 (line 26), DL-036 (73), DL-044 (86), DL-070 (147), DL-072 (149), DL-073 (150), DL-074 (152), DL-075 (154), DL-076 (157). DL-077 is new in this task.
- Sources re-read: R18 lines 37–82; `sql/rss_reserve_artifact_attempt.sql` lines 186–194, 230–235, 268–269, 284; `sql/r56c2_f4_fixture_b_tables_functions.sql` lines 2–16, 307–308, 336; CONTRACT-5 line 85; `PISHADOW_V3.md` §2–§5; `PROJECT_INSTRUCTIONS.md`; `CLAUDE.md`; `PROJECT_ENTRY.md`; R66 design lines 14–24 and 113–132; the whole R66-R2 proposal and report.
- Decision classifications were checked against the `DECISION_LOG.md` entries above and the Owner's statement in the R66-R3 task; no R66-R2 recommendation appears in the decision log as accepted.
- SHA-256 of historical inputs at the execution-start HEAD (recomputed): R66-R2 proposal `1aa26c34e6bd0fcd…`, R66-R2 report `ebc5c89effc20473…`, R18 `259e475ab9d5fe03…`, CONTRACT-5 `c0cbb97d95cedf8f…` (first 16 hex digits; full values are in the Channel B report).
- Not run: SQL, PostgreSQL, tests, Lab, runtime, host or filesystem inspection, payload or data access, external retrieval.

**Lineage (R66 series, task branches; each commit contains its predecessors):** R66 `732fc22adf88a8c1ab4619c1f02f61c7f8562729`; R66-R1 `bbe505a519bbc5fef2b4b0fb17a9b05a9a6ed334`; R66-R1-C1 `d6ce06a24a4414eb849926570fc89d23afc92c8d`; R66-R1-C2 `0f15144c94dcd45915800d4cbd7c09c1749415a1`; R66-R1-C3 `484db2d4829f4f9888493c7a01021ea3c0e31fae`; R66-R2 `fdfa7677886d19c7b5bccbaa4f771adbdaa1befa`; R66-R2-C1 `812816997e3d11df3ce68e27f0ce23a11ae7f48a`; R66-R2-C2 `b31f1abaa719add4170f0d10b6524a43e004bc46`; R66-R2-C3 `f9701d1ecb9ef20c0e9abc72cdc11506504b3257`. `main` and `development/v3-build` were not changed.

---

## 12. What this document does not do

It creates no schema, relation, column, role, grant, service, registry, adapter, dependency or configuration; records no R66-R2 recommendation as accepted; closes no O-2 gate; changes no signature, result code, lock order, P0 barrier, territory invariant, DSL behavior, Factory role, scientific/economic/production separation, DL-044 behavior, `PISHADOW_V3.md` or DL-016; authorizes no production action; and leaves `main` and `development/v3-build` untouched. R66, R66-R2 and earlier history are preserved.

---

## 13. Addendum 2027-01-01 (R66-R3-C1) — append-only clarifications

Sections 1–12 above are unchanged. This addendum responds to the independent review of R66-R3 (findings R66-R3-IR-01…05) and changes no technical recommendation.

### 13.1 Provenance of WP-1…WP-7 (clarification of §3 and DL-077; no new decision)

DL-077 is preserved as written. Its approval basis is the R66-R3 Channel A task, which is ChatGPT-authored; the Owner's own message is not stored in this repository, so the exact Owner wording remains **NOT VERIFIED here** and the task text is not treated as independent primary evidence for each phrase. The provenance of each principle is therefore classified as follows.

| Principle | Class | Basis |
|---|---|---|
| WP-1 search for mature existing solutions first | Directly stated Owner direction (as relayed in the R66-R3 task, Context) | Not independently verifiable here beyond that relay; also consistent with `PISHADOW_V3.md` §1 "Minimal change over new architecture" |
| WP-2 combine proven components and patterns | Directly stated Owner direction (as relayed) | As above |
| WP-3 conceptual reuse without full product compatibility | Directly stated Owner direction (as relayed) | As above |
| WP-6 preserve settled working decisions so they are not repeatedly debated | Direct in its purpose (as relayed in the C1 task); the listed record contents (rationale, rejected alternatives, boundary conditions) are an operational elaboration | Purpose as relayed; record contents consistent with the existing "record decisions" practice of `DECISION_LOG.md` |
| WP-4 conceptual reuse is not adopting a dependency, service or product architecture | Elaboration restating existing governance | `CLAUDE.md` §3 (Owner-reserved: scope expansion; new persistence or source-of-truth mechanisms) and `PROJECT_INSTRUCTIONS.md` §3 (new mechanism needs a demonstrated gap and Owner approval where it changes architecture) as they stood before R66-R3 |
| WP-5 smallest sufficient combination; no new registry, service or layer without a demonstrated gap | Elaboration restating existing governance | `PROJECT_INSTRUCTIONS.md` §3 and `PISHADOW_V3.md` §1, as they stood before R66-R3 |
| WP-7 conditions for reopening a settled direction | Operational elaboration | Reopening already requires evidence under the project's working method; superseding an accepted decision stays an Owner-reserved matter (`CLAUDE.md` §3, "changes to accepted decisions") |

Unresolved, exactly: whether the Owner separately approved the wording of WP-4, WP-5 and WP-7 and the record contents of WP-6. Their substance restates existing governance and adds no authority, but this is not verified. No new decision-log entry is made and no substance is changed. Item 140 of `NEXT_ACTIONS.md` offers the Owner an optional confirmation or amendment.

### 13.2 Wording: "dead links" means branch-unresolved local links

Where this document, the R66-R3 Channel B report or `CURRENT_STATE.md` §20EM describe the 14 findings of pre-commit rule LINK001 as "dead links", the accurate description is **branch-unresolved local links**: the hook shows that the target paths are not present in the staged tree of the branch, not that they are absent from GitHub. All 11 distinct target files (15 link occurrences on the 14 flagged lines) were verified, at the commit named in each replacement URL, to exist in the repository on a review or task branch of the same repository.

### 13.3 Record synchronization now applied (supersedes the "proposed, not applied" status of §9 for `NEXT_ACTIONS.md`)

`NEXT_ACTIONS.md` item 135 was reconciled with DL-073…DL-076 and `CURRENT_STATE.md` §§20EE–20EL (O-2 remains BLOCKED; `CONTRACT-5` remains PROPOSED). Rows 136–140 were added; they replace the proposed rows 136, 137, NEXT-1 and NEXT-2 of §9 with the following mapping: 136 = R66 series status; 137 = R66-R3-C1; 138 = S-1…S-7 Owner decision package; 139 = L2 canonical form; 140 = Owner synchronization actions. R66-R3 remains PARTIAL — NOT ACCEPTED until independent re-review; R66-R2 remains PROPOSED; S-1…S-7 remain Owner-reserved.

---

## 14. Addendum 2027-01-01 (R66-R3-C1-R1) — clarification of the item 135 quotation

Sections 1–13 above are unchanged. `NEXT_ACTIONS.md` item 135 (reconciled by commit `0f5e52973cd90c6e93e49661a7593b684920d952`) contains the words "Original status text, preserved:" followed by a quotation. That quotation is a **summary, not a verbatim quotation**: it replaces the review-file path with the words "R65 independent review" and omits the final sentence of the original cell.

The exact original status wording, as it stood in `NEXT_ACTIONS.md` at the C1 execution-start tip `38d30e3e797751db04539e85b802d2dac5f1a004`, was:

> **WAITING FOR OWNER — CONTRACT DECISIONS.** Independent review: `reviews/V3-RESEARCH-ARCH-001-R65-INDEPENDENT-REVIEW.md`. Recommended positions are summarized there. No implementation, DDL, SQL, tests, DB/Lab or real-data activity authorized.

The review-file path is retained in the reconciled item 135 cell, under point (c); the final sentence is retained there as "No implementation, DDL, SQL, tests, DB/Lab or real-data activity authorized." Item 135 itself is not edited by this addendum and its lineage is unchanged.

**Historical deviation retained.** The C1 substantive correction commit was made after a pre-commit staged-diff display in which the long `NEXT_ACTIONS.md` rows were truncated; their full text was displayed only after that commit. The independent review of C1 recorded this as blocking finding R66-R3-C1-IR-01. A complete post-commit forensic review (C1-R1 Channel B report) does not repair that sequence and does not make C1 acceptance criterion 6 met before commit.

---

## 15. Addendum 2027-01-01 (R66-R3-C1-R1-C2) — precise row correspondence and criterion 6 interpretation

Sections 1–14 above are unchanged. The description of the row mapping in §13.3 (and the corresponding sentence in the C1 `REPORT-2`) is **historical and loosely worded**. The precise correspondence between the rows proposed in §9 and the rows that exist in `NEXT_ACTIONS.md` is:

| Proposed in §9 | Actual `NEXT_ACTIONS.md` row | Note |
|---|---|---|
| 136 — R66 series status | **136** | Same content (R66 series status). |
| 137 — Owner decision package S-1…S-7 | **138** | Renumbered, because row 137 was used for C1 tracking. |
| NEXT-1 — canonical form of the L2 semantic section | **139** | Same content. |
| NEXT-2 — resolve the 14 LINK001 findings | **no separate row** | The link resolution was performed by C1 as part of the correction scope tracked in row 137. |
| not proposed in §9 | **137** — R66-R3-C1 correction tracking | Additional row; it was not one of the four proposed rows. |
| not proposed in §9 | **140** — Owner synchronization actions | Additional row (installed Project Instructions synchronization; optional WP wording confirmation); it was not one of the four proposed rows. |

Note on the issuing task: the R66-R3-C1-R1-C2 task text lists "NEXT-2" as "Owner synchronization actions". The text of §9 defines NEXT-2 as the LINK001 resolution; the table above follows the §9 text, and the correspondence of row 140 is stated as an additional row.

**Interpretation of the C1 `REPORT-2` criterion 6 statement (`REPORT-2` is not edited).** `REPORT-2` describes criterion 6 (complete staged-diff review before commit) as "met with a deviation". That phrase is **superseded as a current interpretation** by the independent review of C1 (FAIL — CORRECTION REQUIRED, finding C1-IR-01) and the C1-R1 follow-up (PASS WITH LIMITATIONS): the C1 full pre-commit review criterion was **not met before commit**. The post-commit review in C1-R1 is valid post-commit evidence and does not repair that sequence.

---

## 16. Addendum 2027-01-01 (R66-R3-C1-R1-C2-R1) — independent review outcome of C1-R1-C2

Sections 1–15 above are unchanged, and all prior reports (including the C1-R1-C2 report) are unchanged.

**Review.** The independent review of R66-R3-C1-R1-C2 (reviewed tip `59c94e296b9569be0ce72b43e01c2ce93ed1812d`; review commit `149ffa36379e462ac7f58bf3c5e26557fa7e12dc`, file `reviews/V3-RESEARCH-ARCH-001-R66-R3-C1-R1-C2-INDEPENDENT-REVIEW.md`) is **FAIL — CORRECTION REQUIRED**. C1-R1-C2 is **not accepted**.

**Blocking finding C1-R1-C2-IR-01.** The C1-R1-C2 task required the complete staged diff to be reviewed, untruncated, before each commit. The C1-R1-C2 report documents that review for the substantive commit (10,755 bytes / 46 lines). For the separate report commit it lists the hook, privacy scan and whitespace check but does not record a complete staged-diff review before that commit; the complete pre-commit staged-diff review for the report commit is therefore **NOT VERIFIED**. This is not a statement that the review did not occur; the evidence does not show that it did.

**Why a later reading does not repair it.** The control is a pre-commit control: it is defined by its position in the sequence (review, then commit). A reading of the committed report file, whether by the independent reviewer or by the implementer, takes place after the commit and can establish only what the committed content is. It cannot establish what was read before the commit, and it cannot change the order in which the events happened. The evidence gap is therefore retained as a historical fact and is not claimed to be repaired by this addendum or by any post-commit action.

**Non-blocking findings.**
- **C1-R1-C2-IR-02 (NEXT-2 mapping).** The task text and consolidation §9 disagree on the meaning of NEXT-2. Section 15 follows §9, records the discrepancy, and the review accepted this as a conservative resolution with a limitation. The discrepancy remains documented; §15 is not revised here.
- **C1-R1-C2-IR-04 (reported checks).** The reported hook, privacy-scan and whitespace results were treated by the reviewer as reported evidence and were not independently re-run.

**What the review found sound.** The two-commit sequence and ancestry, the changed-path scope (three files in the substantive commit plus one report-only file), the updates of `NEXT_ACTIONS.md` rows 136–137 with row 135 and rows 138–140 untouched, and the append-only §15 and `CURRENT_STATE.md` §20EP.

**Statuses, unchanged by this addendum.** C1 remains FAIL — CORRECTION REQUIRED; C1-R1 remains ACCEPTED — PASS WITH LIMITATIONS within its bounded scope; C1-R1-C2 is FAIL — CORRECTION REQUIRED; R66-R3 remains PARTIAL — NOT ACCEPTED; R66-R2 PROPOSED; S-1…S-7 Owner-reserved and undecided; O-2 BLOCKED; `CONTRACT-5` PROPOSED. This addendum is a record of an outcome; it makes no decision and authorizes no implementation or Production activity.
