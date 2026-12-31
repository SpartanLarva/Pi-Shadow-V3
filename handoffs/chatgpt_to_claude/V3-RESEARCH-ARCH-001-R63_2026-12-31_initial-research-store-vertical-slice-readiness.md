# V3-RESEARCH-ARCH-001-R63 — Minimum research-only vertical-slice implementation readiness

**Task ID:** V3-RESEARCH-ARCH-001-R63  
**Date issued:** 2026-12-31  
**Issued by:** ChatGPT (architectural integrator; within DL-016)  
**Priority:** P0  
**Task branch:** `task/V3-RESEARCH-ARCH-001-R63-initial-research-store-vertical-slice-readiness`  
**Execution base:** state-synchronized R62 review commit `e412fac9296a735c55037c0657f8f2cdc79fa17e`. Verify the actual remote task-branch HEAD immediately before work; do not assume the issuance base is still the tip.

## 1. Objective

Prepare the smallest **implementation-ready, research-only vertical slice** that can become the first working autonomous V3 research cycle without introducing an unapproved schema, weakening scientific validity, or reopening settled decisions.

This is a focused architecture/evidence task, not a general audit. It must turn the existing approved logical contracts and current source/evidence into one exact, reviewable implementation proposal and an ordered execution plan. The proposal must distinguish what can be implemented under existing authorization from what still requires an explicit Owner decision or separate Lab/DB authorization.

The target first slice is a controlled research-only lifecycle, not Production and not guarded confirmation. Do not promise or imply that P1 confirmatory inference is valid: DL-030/DL-031 remain governing, and the current P1 conditional-validity premise remains NOT PROVEN.

## 2. Governing decisions and exact baselines

Read and apply the relevant current entries in `DECISION_LOG.md`, especially:

- DL-016: standing authorization for routine work within already-approved scope; no scope expansion or reserved Owner decision.
- DL-017, DL-018, DL-020, DL-021: V3 source/access boundaries, sole observation-territory authority and V2 downstream exclusions.
- DL-030/DL-031: P1 program-level T-FWER direction and asymptotic conditional-validity standard; no p-value object or inferential method is thereby selected.
- DL-032/DL-033: separate Research State Store and PostgreSQL engine direction; neither approves a physical schema or implementation.
- DL-034: R18 logical artifact identity/compatibility/reuse contract; not physical DDL or runtime approval.
- DL-035/DL-036/DL-038/DL-039: external checkpoint authority, physical publication rules and evidence limits.
- DL-040–DL-044: initial-profile Research State Store decisions, including fail-closed same-key/different-digest conflict and no automatic takeover/replacement.
- DL-054–DL-057: registry/access architecture decisions; they do not authorize loader wiring or guarded reads.
- DL-058–DL-061: current F4 specification and accepted clarifications.
- DL-063–DL-070: F4/F5/F6 writer contracts and evidence, plus evidence-based adaptation principle.

Exact reference materials:
- R16 logical Research State Store contract: `reviews/V3-RESEARCH-ARCH-001-R16-RESEARCH-STORE-CONTRACT.md`.
- R18 accepted artifact identity and compatibility contract: `reviews/V3-RESEARCH-ARCH-001-R18-ARTIFACT-IDENTITY-COMPATIBILITY-CONTRACT.md`.
- R20 accepted physical publication/recovery rules: `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md`.
- R36 PostgreSQL/journal schema design: `reviews/V3-RESEARCH-ARCH-001-R36-POSTGRES-JOURNAL-SCHEMA-DESIGN.md`.
- R43 initial-profile DDL design: `reviews/V3-RESEARCH-ARCH-001-R43-POSTGRES-DDL-INITIAL-PROFILE-DRAFT.md`, **PROPOSED — NOT APPROVED; NOT EXECUTED**.
- R47-C2 Owner-decisions-incorporated F4 design: `reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md`, still a proposal as a whole.
- R50-C1 pinned F4 specification blob: `1f02e3888dd561fd379340296e2847f59d50dd1d`, governed by DL-058–DL-061.
- F5 source `sql/rss_open_conflict.sql`; F6 source `sql/rss_release_conflict_hold.sql`; F4 source `sql/rss_transition_artifact_attempt.sql`.
- R62 independent review: `reviews/V3-RESEARCH-ARCH-001-R62-INDEPENDENT-REVIEW.md`, PASS WITH LIMITATIONS.

## 3. Focused source/evidence inspection

Inspect only the sources necessary to establish the first vertical slice. At minimum trace:

1. Current discovery data access and actual callers in `data_contract/loader.py`, `data_contract/observation_territory.py`, and the relevant EXP-0001/EXP-0002 source paths. Reuse existing loader and territory authority; do not create another data reader or universe source.
2. Current Research State Store and artifact SQL/source inventory. Confirm the exact tracked DDL/source gaps; do not infer that the existing Lab schema is a committed deployable schema.
3. Existing F4/F5/F6 SQL and tests, their actual table/role dependencies, and the accepted specifications. Do not change these writers in this task.
4. Existing R33/R34 artifact-root and POSIX evidence and R35/R36 checkpoint design only where needed to define artifact handling. Do not invent a storage backend or journal implementation.
5. The R14/R15 source-flow/readiness findings only as navigation; do not repeat their broad audit. Update a finding only if current direct source evidence materially changes it.

Record exact file paths and blob identities for every implementation dependency. Trace producers, callers and consumers where their relationship determines the proposed dataflow.

## 4. Required design output

Create one append-only proposal in `reviews/` and a Channel B report. The proposal must answer the following concretely.

### 4.1 First-slice boundary

Define the minimum lifecycle that can actually run research-only:
- inputs and their authorized discovery-period boundary;
- candidate/cell generation and disposition;
- specification freeze and identity;
- execution attempt and result/artifact production;
- durable lineage and exact reuse of artifacts;
- failure, retry, conflict and restart behavior.

Do not silently treat an EXP-0001/2 one-off workflow as a generic engine. State exactly what is reused and what is newly implemented. Identify what is deliberately excluded from the first slice.

### 4.2 Minimal physical schema and DDL proposal

Starting from R16/R18/R20/R43 and the current F4/F5/F6 implementation evidence, specify the smallest complete schema subset required by the proposed first slice.

For each required relation/object, provide:
- exact columns, types, nullability and defaults;
- primary/foreign/unique/check constraints and indexes;
- append-only/current-projection relationship;
- idempotency and canonical identity fields;
- transaction boundary and lock order;
- writer function responsibility, result/error taxonomy and exact role/ACL requirements;
- which DDL/source is already tracked, which is only a design proposal, and which is absent.

Do not add replacement/supersession or automatic takeover to the initial profile. Preserve the accepted P-29 conflict-hold behavior. Do not extend Ledger v3 with research-result record types.

Do not call a design complete if an essential schema, trigger, function, canonicalizer, ACL, recovery or concurrency requirement remains unspecified. Label every such item.

### 4.3 Scientific and access boundary

- Keep discovery, statistical validation, economic evaluation and production decisions separate.
- Keep the confirmation boundary closed until a method and its conditional-validity argument meet DL-030/DL-031; do not use discovery outputs as confirmation.
- Do not use guarded periods, live registries or real access logs.
- Do not wire registry/v2 or the broker in this task; DL-054–DL-057 are architecture decisions, not implementation authorization.
- Preserve the invariant that every observation-aware symbol read is through the existing loader and is within `get_observation_territory()`.
- Do not import V2 readers, workers or downstream runtime components. Only eligible collectors may be considered under DL-027 after a concrete V3 dependency and review.

### 4.4 Owner-reserved choices

List every unresolved Owner decision that materially affects this first slice, with:
- exact alternatives (not a false binary if more exist);
- evidence and consequences;
- Claude/ChatGPT recommendation, clearly labelled as a proposal;
- what can proceed independently without the decision.

In particular inspect R43 §12.B items affecting initial discovery, pre-SPEC outcomes, purpose/outcome vocabularies, schema completeness and artifact lifecycle. Do not decide them on the Owner's behalf. If a choice is not needed for the minimum slice, explicitly defer it with a reason.

### 4.5 Acceptance and measurement

Define objective acceptance criteria and the exact repeated measurements:
- baseline source/test inventory and test command(s);
- expected state/lineage invariants;
- synthetic lifecycle cases and negative/no-write cases;
- restart/idempotency/reuse/conflict cases;
- artifact digest/length/completeness checks;
- territory and access-boundary tests;
- concurrency/locking checks where relevant.

Specify which checks can be offline and which require separate Owner authorization for the existing Lab. Do not claim a test or measurement has run unless it actually ran.

### 4.6 Deadline-aware execution sequence

Give a short, dependency-ordered plan for work through 2027-01-03:
- exact first implementation task after Owner acceptance;
- parallelizable tasks only if independent;
- tests/evidence and independent review;
- explicit gates and what must not be represented as complete by the deadline.

Use the current repository evidence, not speculative staffing or invented completion estimates. Optimize for the earliest reliable research-only working cycle, not maximum feature count.

## 5. Required deliverables

1. One new append-only proposal under `reviews/` with the exact minimum vertical-slice contract and Owner decision package.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R63-REPORT.md` based on the existing report conventions.
3. Complete changed-path list, source blob identities, actual checks run, unresolved questions, risks and next concrete implementation task.
4. No other repository files changed.

## 6. Hard restrictions

- **No source-code changes, no tests, no SQL execution or parsing, no database/Lab/runtime access** in R63.
- No guarded/raw/market data, real registry/access logs, V2, Production, rollout or deployment.
- No new cluster/database/PGDATA, schema/table/role/grant changes, artifact writes or service changes.
- No sudo/root, packages, host/systemd/service/network/listener configuration.
- No edits to F4/F5/F6 source/tests, existing fixture helpers, existing reports/reviews, historical evidence, `CURRENT_STATE.md`, `NEXT_ACTIONS.md` or `DECISION_LOG.md`. ChatGPT handles state synchronization after independent review.
- No new ledger, registry, scheduler, broker, daemon, worker layer or persistence mechanism.
- No automatic research/validation/Factory/Shadow/recommendation deployment or production-affecting action.
- Do not overwrite any existing handoff/review/evidence file. Do not merge or modify `main` or `development/v3-build`.
- Public-repository restrictions in `PISHADOW_V3.md` §6 and operational rules in `CLAUDE.md` remain binding.
- If the exact first-slice design cannot be completed without an Owner decision, stop at the exact decision boundary and present the alternatives; do not fill the gap by assumption.

## 7. Acceptance criteria

R63 is acceptable only if:
1. It defines a genuinely executable research-only first slice, not merely a conceptual S0–S7 diagram.
2. Every required relation, writer, artifact identity, transaction, ACL and failure path is either specified exactly or marked as a concrete blocker.
3. It separates existing verified capabilities, reported Lab evidence, proposed design and unverified assumptions.
4. It does not promote R43 or any other proposal to approved status.
5. It preserves all Owner-approved decisions and the territory/access/Production safety boundaries.
6. It identifies the smallest exact Owner decision package and the first implementation task that can follow immediately after approval.
7. It gives an evidence-backed, dependency-ordered path to the earliest reliable research-only cycle by 2027-01-03, without claiming that statistical confirmation or Production is ready.

**Reporting rule:** report the actual task-branch execution-start HEAD, inspect the complete diff before commit, and publish the Channel B report through the task branch.