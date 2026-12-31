# V3-RESEARCH-ARCH-001-R66 — Trusted publication boundary and artifact-kind format contract design

**Task ID:** V3-RESEARCH-ARCH-001-R66  
**Date issued:** 2026-12-31  
**Issued by:** ChatGPT (within scope explicitly authorized by the Owner)  
**Priority:** P0  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R66-publication-boundary-design`  
**Base:** `561b32db7fe3f6955f2e29ed1f2e6707d4e07920` — R65-R3-C1 independent-review branch tip.

## Objective

Produce an evidence-backed, implementation-independent design for the smallest safe trusted publication adapter/caller and authoritative artifact-kind format-contract source needed to satisfy DL-073 O-2. Compare the design with real engineering practice in lakeFS, Delta Lake and Apache Iceberg, and recommend a bounded path for Owner decision without changing accepted architecture or writer contracts.

## Context and governing authority

1. **DL-073 O-2** is the governing Owner decision: the already-authorized trusted publication adapter/caller must validate format contract id/version against the actual artifact-kind contract before F2; F2 records that validated assertion. The existing trusted path and authoritative contract source must be positively identified from repository evidence. If absent, the condition remains blocked. No unvalidated caller assertion or invented registry is acceptable.
2. **DL-072** fixes the D2/D3-P-A F2/F3 signatures and semantics. Do not alter the F2 signature, result-code set or accepted replay/lock/publication rules.
3. **R65-R3 CONTRACT-5 §7.2** documents why O-2 remains blocked: no existing adapter/caller and no persisted format id/version authority was identified. §8 defines the R20 publication boundary: PostgreSQL does not read payload bytes; publication, durability and read-back are caller/adapter responsibilities.
4. Preserve **R20 §§2.1, 2.2, 18.1**, **DL-036**, **DL-044**, **DL-063–DL-076**, and all project safety invariants. R43 remains reference-only.
5. The task is authorized by the Owner's explicit approval in the 2026-12-31 conversation to design a new trusted publication adapter and authoritative kind-contract source, after comparison with real systems. This is **design/research authorization only**, not implementation or schema authorization.

### External primary sources to examine

Use these pinned source revisions as entry points, then follow relevant linked source/tests/issues only where they materially support a design claim:

- lakeFS hook design proposal, commit `d373230b124869b10eb6e38f7b2f7c7e491b62a2`: https://github.com/treeverse/lakeFS/blob/d373230b124869b10eb6e38f7b2f7c7e491b62a2/design/open/zero-deployment-hooks.md
- lakeFS metadata validator example, same commit: https://github.com/treeverse/lakeFS/blob/d373230b124869b10eb6e38f7b2f7c7e491b62a2/examples/hooks/commit_metadata_validator.lua
- Delta-rs metadata update validation, commit `1ac7f082972e333da1fe25633d0833f8bb65e953`: https://github.com/delta-io/delta-rs/blob/1ac7f082972e333da1fe25633d0833f8bb65e953/crates/core/src/operations/update_table_metadata.rs
- Delta-rs LogStore/ObjectStore boundary and stated atomicity/durability assumptions, same commit: https://github.com/delta-io/delta-rs/blob/1ac7f082972e333da1fe25633d0833f8bb65e953/crates/core/src/logstore/mod.rs
- Apache Iceberg format spec and optimistic commit requirements, commit `f7ea01160a741f49f429ecc1e3a88f702d302562`: https://github.com/apache/iceberg/blob/f7ea01160a741f49f429ecc1e3a88f702d302562/format/spec.md
- Apache Iceberg REST commit protocol, same commit: https://github.com/apache/iceberg/blob/f7ea01160a741f49f429ecc1e3a88f702d302562/docs/docs/rest-protocol.md
- Apache Iceberg reliability and retry validation, same commit: https://github.com/apache/iceberg/blob/f7ea01160a741f49f429ecc1e3a88f702d302562/docs/docs/reliability.md
- Practitioner-reported concurrent commit classification issue #15001: https://github.com/apache/iceberg/issues/15001 (opened by contributor agnes-xinyi-lu; inspect its discussion and linked PR #15002 if accessible). Treat issue statements as contributor reports, not automatically verified facts.

**Evidence classification:** distinguish adopted production behavior, implementation source, normative specification, open design proposal, issue report and personal engineering opinion. Do not present lakeFS's open design proposal as proof that the proposed embedded hook mechanism shipped. Cite exact source paths/sections, commit IDs, author/contributor and dates where available. Do not quote more than needed.

## Scope

### A. Internal Pi Shadow source trace

Trace the current relevant producer/caller/consumer path and identify precisely:

- where artifact-kind identity and version originate and how they reach F1/F2;
- current persisted fields and constraints in `rss.artifact_kind_contract`, slot and generation;
- whether any current adapter, caller, storage abstraction, validator, process boundary, DB role/grant or trusted execution identity can be reused;
- how F2 can distinguish a validation performed by the trusted adapter from an arbitrary caller assertion while retaining the DL-072 signature;
- how the adapter can obtain the authoritative kind contract, validate the actual published bytes, and bind the result to the same immutable payload/digest/locator/storage-generation later registered by F2;
- how validation is performed before F2, while preserving the R20 no-payload-I/O-in-PostgreSQL boundary and publication/read-back ordering;
- what exact positive repository evidence is currently absent.

An import, document reference or fixture helper is not proof of a runtime caller. Do not infer runtime roles, grants, adapter identity or data flow from documentation.

### B. Practitioner evidence and comparison

For each external system, inspect primary implementation/specification and relevant developer issue/PR discussion where possible. Extract only patterns relevant to O-2:

- validation location and authority;
- source of format/schema contract identity and version;
- how untrusted clients are prevented from bypassing validation;
- how validated bytes/metadata are tied to the committed identity;
- atomic publication/commit and concurrent-writer behavior;
- failure classification, retry/no-retry and evidence preservation;
- operational complexity and known tradeoffs.

Include at least one concrete contributor-authored engineering discussion/postmortem or issue thread, not only polished vendor documentation. If the discussion is not accessible, state that explicitly.

### C. Pi Shadow design alternatives

Compare at least these options, plus any materially better evidence-supported alternative:

1. **Existing kind-contract row as the authority:** evaluate whether extending the existing `artifact_kind_contract` is the smallest durable source for format id/version and how the adapter and F2 would read/compare it.
2. **Versioned repository contract source:** evaluate immutable, versioned contract definitions outside the database, including how the adapter resolves and pins them, and how F2 can verify the caller's claim without creating a second source of truth.
3. **Adapter-only validation with caller assertion:** assess whether this can satisfy DL-073's trust condition and what execution/DB permission boundary would be required. Do not assume it is acceptable.
4. **Database-side payload validation:** explain whether this violates R20 and why it is or is not viable.

For each option provide a data-flow diagram, trust boundary, authoritative source, exact verification point, failure modes, concurrency implications, schema/role/config changes, operational cost, migration impact and compatibility with the fixed F2 signature. Identify any requirement that cannot be met without a new persistence/security mechanism.

### D. Recommendation and Owner decision package

Recommend one minimum design, or state that evidence is insufficient. Separate:
- facts established from current source;
- design recommendation;
- decisions reserved to the Owner;
- questions that require an Owner decision before implementation.

The recommendation must explicitly state whether the trusted adapter is the only permitted F2 caller, how this is enforced, what exact contract is authoritative, how a contract version is immutable, and how validation binds to the published bytes. Do not claim O-2 is closed merely because a design is proposed.

## Restrictions

- **No implementation, code edits, SQL edits, DDL, database connection, SQL parse/execute, PostgreSQL, Lab, runtime or tests.**
- No access to real, market, guarded or private data. Do not inspect payload bytes or private storage.
- No changes to F2/F3 signatures, result codes, DL-072 or any accepted decision.
- No schema, table, column, index, registry, role, grant, credential, service, adapter, persistence or configuration creation.
- No changes to `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ChatGPT will independently review and synchronize records only after evidence and Owner decisions.
- No deployment, rollout, production configuration or production-affecting actions.
- Do not use the external systems as authority over Pi Shadow. Their patterns are comparative evidence only.
- Preserve all historical evidence and files. No overwrites or destructive cleanup.
- Public repository restrictions in `PISHADOW_V3.md` §6 remain mandatory. Do not include private infrastructure details, credentials, internal addresses or private paths.
- Do not create a new generic registry or framework merely to make the design appear complete. Demonstrate why existing structures cannot serve the need before proposing a new mechanism.

## Expected deliverables

1. Append-only design/evidence report:
   `reviews/V3-RESEARCH-ARCH-001-R66-TRUSTED-PUBLICATION-BOUNDARY-DESIGN.md`
2. Channel B completion report:
   `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-REPORT.md`

The design report must include:
- concise executive finding and O-2 status;
- internal source traceability matrix with exact paths/symbols/sections;
- external practitioner evidence table with pinned refs, authors/dates and evidence classification;
- comparison matrix for the alternatives;
- data-flow/trust-boundary diagram(s);
- recommended minimal design and rejected alternatives with reasons;
- threat/bypass analysis (direct DB caller, stale contract, wrong format id/version, payload substitution after validation, digest/length mismatch, publication race, adapter crash/retry, concurrent F2 attempts);
- explicit open questions and Owner decision list;
- a list of claims that remain NOT VERIFIED.

The Channel B report must use `handoffs/templates/REPORT_TEMPLATE.md`, identify start HEAD, commit(s), changed paths, source-search commands and counts, and state that no prohibited execution occurred.

## Acceptance criteria

- Every Pi Shadow claim is traced to the exact current source or accepted decision; all unknowns remain explicitly unknown.
- The report positively verifies or disproves the existence of reusable adapter/caller, authoritative kind-contract source, trusted identity and enforceable F2 access boundary. Search scope and commands/counts are reproducible.
- External evidence includes primary implementation/spec sources from at least two independent projects and at least one concrete practitioner issue/PR discussion; source status and limitations are classified correctly.
- The comparison explains how trust is enforced, not merely where validation code runs.
- The proposed design preserves the R20 publication boundary, DL-072 fixed F2 signature and DL-073 O-2 condition, or clearly identifies the exact Owner decision/change required.
- No unapproved schema, role/grant, persistence, architecture or policy choice is presented as accepted.
- No implementation or prohibited execution occurs.
- The report recommends one next action and does not mark O-2 closed.

## Required verification

- Record the exact task start HEAD and verify the task branch base before work.
- Use reproducible repository searches to trace all relevant callers, definitions, grants/roles and contract metadata; provide commands and counts.
- Verify every cited external file/issue at the pinned revision and record author/date/status where available.
- Inspect the complete diff and run the repository's applicable documentation/privacy checks only; report exact commands and actual results. Do not bypass hooks.
- Do not run code, SQL, database, Lab, runtime or data tests under this task.
