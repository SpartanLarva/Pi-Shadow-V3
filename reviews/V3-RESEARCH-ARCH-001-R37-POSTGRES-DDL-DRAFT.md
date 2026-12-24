# V3-RESEARCH-ARCH-001-R37 — PostgreSQL Research State Store DDL draft

**Status: PROPOSED — NOT APPROVED; NOT EXECUTED.**
**Date:** 2026-12-24
**Task:** V3-RESEARCH-ARCH-001-R37 (design draft only)
**Execution-start HEAD:** `de61db429cb82c8f54b5f0db4c95c429ea75a689`
**Target engine:** PostgreSQL 18 (DL-033)

> **Read this first.** Everything under "DDL draft" is proposed text inside a design document. It has **not** been parsed, executed, linted or tested against any PostgreSQL server (no database connection of any kind was made). It is not a migration, is not implementation-ready, and nothing here is an Owner-approved decision unless §1 says so by naming a decision. Where this draft makes a candidate choice, it is labelled **P-nn** (provisional) in §11 and must not be read as an approval.

## 1. Purpose, scope and governing decisions

This draft translates the Owner-accepted logical contracts into candidate PostgreSQL relations, exact types, constraints, indexes, guard triggers, controlled-writer functions and transaction boundaries for the **Research State Store metadata only**.

| Source | Status | What this draft takes from it |
|---|---|---|
| DL-032 | OWNER-ACCEPTED | Separate Research State Store; Ledger v3 unchanged and not an artifact catalog. |
| DL-033 | OWNER-ACCEPTED | PostgreSQL holds metadata and references; artifact bytes stay outside the database. |
| DL-034 (R18) | OWNER-ACCEPTED | Three identities, exact-match reuse, separate attempt and generation state machines, fencing, incremental contract, redaction. |
| DL-035 / DL-036 / DL-037 | OWNER-ACCEPTED | External append-only checkpoint journal is authoritative; R20 §§2–6 and 11–18 physical rules; distinct research/artifact attempt identities. |
| DL-040 (D1) | OWNER-ACCEPTED | Cycle-bound research-execution attempt; nullable SPEC for pre-SPEC discovery, required SPEC for confirmation; 0..N artifact-production attempts per execution, each with exactly one execution parent; `artifact_parent` for multi-input lineage; adoption provenance separate; one PROMOTED CELL per SPEC, at most one SPEC per PROMOTED CELL. |
| DL-041 (D2) | OWNER-ACCEPTED | Logical journal envelope — an **external** contract; nothing of it is stored here. |
| DL-042 (D3) | OWNER-ACCEPTED | Fail-closed `RECOVERY_HOLD` and recovery-epoch policy — an **external** contract; nothing of it is stored here. |
| R16, R20 | R16 PROPOSED (engine text superseded by DL-033); R20 PROPOSED as a whole, with §§2–6 and 11–18 accepted by DL-036 | Record families and cross-record invariants; slot `CONFLICT_HOLD`, idempotency precedence, adoption, restore barrier, DDL constraints in R20 §11. |

**Not in this store (by decision, not omission):** no journal event table, no checkpoint or recoverability projection, no journal head, no recovery-epoch or recovery-decision record, no raw or guarded market data, no artifact payloads, no access grants, no observation-territory authority. A PostgreSQL row is never sufficient for recovery selection. The only checkpoint-related structure is the restore barrier (§6.6), which stores opaque references handed in by the external selector and is explicitly non-authoritative.

## 2. Reading guide and conventions

- Schema `rss`. Names are candidates (P-01). Relation and column names are descriptive, not frozen.
- Identifiers: `uuid` primary keys generated with the PostgreSQL 18 built-in `uuidv7()`. Ordering by key or by timestamp is **never** a lifecycle authority; lifecycle order is carried by explicit sequence columns (P-02).
- Content addresses (`spec_id`, `artifact_key`, digests) are `bytea` with an algorithm-identifier column. The algorithm allow-list is `sha256` only, as a provisional store-level choice that does **not** select the external journal's algorithm (P-03). The built-in `sha256(bytea)` lets the database check that a stored content address equals the digest of its own stored canonical bytes; it cannot check output-payload digests (bytes are outside the database).
- Canonical byte encoding is **not selected** by this draft. Canonical request/spec bytes are stored opaquely as `bytea` together with a `canonicalization_profile_id`; the database compares bytes, never parses them (P-04).
- Public-metadata sanitation: locators and references are `opaque_ref` (no slash, backslash, whitespace, `@`, or colon-slash sequences); reason codes are upper-case allow-listed tokens. The tables are the **private runtime record**; the only public-summary surface is the explicit view in §6.8 (R18 §13.4).
- Append-only means: guard triggers reject UPDATE, DELETE and TRUNCATE (for the owner too), and no application role holds direct DML. This defends against bugs and unprivileged misuse. A superuser or table owner can still disable triggers; this store is **not** tamper-evident (§9).
- State: lifecycle history lives in append-only transition tables, which are the authority. A current-state column is kept only where an index or constraint needs it, and a deferred constraint trigger forces it to equal the latest transition (R20 §11.2 projection rule).
- Transaction isolation: `READ COMMITTED` with explicit row locks in a fixed order (slot, then attempt, then generations in `uuid` order) is sufficient for the functions below. Callers must treat `serialization_failure`, `deadlock_detected` and `unique_violation` as retryable and re-enter through the idempotent function (P-05).

## 3. Relation map

Twenty-three relations, in five groups. Arrows read "child → parent".

```
RESEARCH LIFECYCLE
  research_cycle  ◄── cycle_transition
        ▲
        ├── candidate_cell ◄── cell_disposition  (one row per cell; disposition PROMOTED is the SPEC parent)
        │          ▲
        │          └── research_spec  (source_cell_id UNIQUE; PK = content address)
        │                    ▲
        └── research_execution_attempt (cycle_id NOT NULL; spec_id NULL for pre-SPEC discovery)
                   ▲   ▲
                   │   └── research_attempt_transition
                   └── research_outcome ◄── outcome_evidence (→ artifact_generation), outcome_review

ARTIFACT PUBLICATION
  artifact_kind_contract ◄── artifact_publication_slot (PK = artifact_key; OPEN / CONFLICT_HOLD; fence counter)
                                  ▲                ▲
                                  │                └── artifact_conflict_incident ◄── artifact_slot_event
                                  └── artifact_production_attempt (research_attempt_id NOT NULL; fence_token)
                                             ▲  ▲
                                             │  └── artifact_attempt_transition
                                             └── artifact_generation (immutable payload record; state projection)
                                                        ▲  ▲  ▲
                                                        │  │  └── artifact_generation_transition (append-only history)
                                                        │  └── artifact_parent (ordered, role-labelled lineage)
                                                        └── adopted_payload_from_generation_id / recovers_generation_id (self edges)

IDEMPOTENCY
  idempotency_record  (scope + key → canonical request + result references)

RESTORE BARRIER (audit of the post-restore gate; non-authoritative)
  restore_barrier ◄── restore_barrier_event, restore_reconciliation_item (→ artifact_generation)
```

### 3.1 Cardinalities carried by the DDL

| Edge | Cardinality | Where enforced |
|---|---|---|
| execution attempt → cycle | N : 1, required | NOT NULL FK |
| execution attempt → SPEC | N : 0..1; NULL for `DISCOVERY_SCAN`, required for `CONFIRMATION` | CHECK + composite FK `(spec_id, cycle_id)` |
| SPEC → source CELL | exactly 1, and that CELL must be `PROMOTED` in the same cycle | NOT NULL composite FK to `cell_disposition` |
| PROMOTED CELL → SPEC | 0..1 | UNIQUE `source_cell_id` |
| execution attempt → artifact-production attempts | 1 : 0..N | NOT NULL FK on the artifact attempt |
| artifact-production attempt → execution attempt | N : exactly 1 | NOT NULL FK |
| artifact-production attempt → slot | N : exactly 1; at most one `is_current` per slot | FK + partial unique index |
| generation → artifact attempt | 1 : 1 (one generation per attempt) | UNIQUE `artifact_attempt_id` |
| slot → FINALIZED generation | 0..1 | partial unique index |
| generation → parents | 0..N ordered, role-labelled | `artifact_parent` PK `(child, ordinal)` |
| generation → adoption source | 0..1, distinct from lineage | self FK `adopted_payload_from_generation_id` |
| outcome → attempt and SPEC | exactly 1 each, and the SPEC must be the attempt's SPEC | composite FK `(research_attempt_id, spec_id)` |

The four edges that must stay distinct are separate columns or relations: **computation origin** (artifact attempt → research execution), **publication attempt** (generation → artifact attempt), **adoption source** (generation → earlier DRAFT generation) and **multi-input lineage** (`artifact_parent`). A fifth, **recovery link** (`recovers_generation_id`), is a candidate (P-17).

## 4. DDL draft — preamble, domains, reference relation

```sql
-- PROPOSED DRAFT — NOT EXECUTED — NOT APPROVED.
-- Deployment-level objects (roles, schema ownership) are shown only to make the privilege model reviewable.
CREATE ROLE rss_owner             NOLOGIN;   -- owns every object; owns SECURITY DEFINER functions
CREATE ROLE rss_writer            NOLOGIN;   -- EXECUTE on controlled functions only; no table DML
CREATE ROLE rss_reader            NOLOGIN;   -- SELECT on views only (not an access grant to data; see §9)
CREATE ROLE rss_conflict_operator NOLOGIN;   -- P-14: EXECUTE on conflict-release function only
CREATE ROLE rss_restore_operator  NOLOGIN;   -- P-14: EXECUTE on restore-barrier functions only

CREATE SCHEMA rss AUTHORIZATION rss_owner;
SET ROLE rss_owner;

-- Opaque, public-safe reference: no slash, backslash, whitespace or '@' (blocks paths, URIs, hosts, e-mail forms).
CREATE DOMAIN rss.opaque_ref   AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$');
CREATE DOMAIN rss.version_label AS text CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._+-]{0,63}$');
CREATE DOMAIN rss.reason_code  AS text  CHECK (VALUE ~ '^[A-Z][A-Z0-9_]{2,63}$');
CREATE DOMAIN rss.digest_bytes AS bytea CHECK (octet_length(VALUE) BETWEEN 16 AND 64);
CREATE DOMAIN rss.digest_alg_id AS text CHECK (VALUE IN ('sha256'));              -- P-03, provisional allow-list

-- Result of every controlled writer function. Conflict outcomes are RETURNED (so that a hold and its
-- incident COMMIT); only programming errors and integrity violations RAISE (and roll back).
CREATE TYPE rss.op_result AS (
  result_code            text,
  artifact_attempt_id    uuid,
  artifact_generation_id uuid,
  fence_token            bigint,
  incident_id            uuid
);
```

### 4.1 `artifact_kind_contract` — versioned artifact-kind declaration (R18 §3, §13.1, §13.3)

Justification for existence: R18 §13.3 requires each artifact kind that supports incremental production to declare a **versioned** incremental contract before use, and R18 §13.1 requires stage-bearing kinds to carry a stage. The relation records only that the declaration exists, its version and its external digest. It does **not** store the contract's content and does **not** define a universal lookback, overlap or retention horizon; the content lives in the versioned contract document (public repository, sanitized) or private runtime record.

```sql
CREATE TABLE rss.artifact_kind_contract (
  artifact_kind_id             rss.opaque_ref    NOT NULL,
  contract_version             rss.version_label NOT NULL,
  stage_bearing                boolean           NOT NULL,   -- R18 §13.1: stage is inside the key when applicable
  supports_incremental         boolean           NOT NULL,   -- R18 §13.3
  incremental_contract_version rss.version_label,
  incremental_contract_digest  rss.digest_bytes,
  incremental_digest_alg       rss.digest_alg_id,
  recorded_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (artifact_kind_id, contract_version),
  UNIQUE (artifact_kind_id, contract_version, stage_bearing, supports_incremental),
  CHECK (supports_incremental = (incremental_contract_version IS NOT NULL)),
  CHECK (supports_incremental = (incremental_contract_digest  IS NOT NULL)),
  CHECK (supports_incremental = (incremental_digest_alg       IS NOT NULL))
);
```

## 5. DDL draft — research lifecycle (R16 §3, DL-040)

### 5.1 `research_cycle` and `cycle_transition`

The cycle header is immutable from creation (stricter than R16 §3.1, which only requires immutability after the first candidate is evaluated, P-06). Later state is carried by `cycle_transition`.

```sql
CREATE TABLE rss.research_cycle (
  cycle_id                          uuid              PRIMARY KEY DEFAULT uuidv7(),
  workflow_grammar_version          rss.version_label NOT NULL,
  research_objective_id             rss.opaque_ref    NOT NULL,
  discovery_period                  tstzrange         NOT NULL,
  data_contract_id                  rss.opaque_ref    NOT NULL,
  code_identity                     rss.opaque_ref    NOT NULL,
  environment_identity              rss.opaque_ref    NOT NULL,
  pre_cycle_history_digest          rss.digest_bytes  NOT NULL,   -- complete pre-cycle history reference (R16 §3.1, DL-030/031 H_k)
  pre_cycle_history_alg             rss.digest_alg_id NOT NULL,
  candidate_generation_rule_id      rss.opaque_ref    NOT NULL,
  candidate_generation_rule_version rss.version_label NOT NULL,
  promotion_rule_id                 rss.opaque_ref    NOT NULL,
  promotion_rule_version            rss.version_label NOT NULL,
  created_at                        timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK (NOT isempty(discovery_period) AND NOT lower_inf(discovery_period) AND NOT upper_inf(discovery_period)
         AND lower_inc(discovery_period) AND NOT upper_inc(discovery_period)),      -- half-open [start, end)
  UNIQUE (cycle_id, promotion_rule_id, promotion_rule_version)                      -- FK target for cell_disposition
);

CREATE TABLE rss.cycle_transition (
  cycle_id             uuid              NOT NULL REFERENCES rss.research_cycle (cycle_id),
  transition_seq       integer           NOT NULL CHECK (transition_seq >= 1),
  from_state           text,
  to_state             text              NOT NULL CHECK (to_state IN ('OPEN','CONFIRMATORY','CLOSED','ABORTED')),
  alpha_allocation_ref rss.opaque_ref,                               -- R16 §3.1: reference to the pre-confirmation alpha allocation
  reason_code          rss.reason_code,
  recorded_at          timestamptz       NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (cycle_id, transition_seq),
  CHECK ((transition_seq = 1) = (from_state IS NULL)),
  CHECK ((to_state = 'CONFIRMATORY') = (alpha_allocation_ref IS NOT NULL)),
  CHECK (to_state <> 'ABORTED' OR reason_code IS NOT NULL)
);
```

### 5.2 `candidate_cell` and `cell_disposition`

`candidate_cell` records every enumerated candidate (rejected, failed and insufficient cells included). The promotion decision is a separate immutable row, so the enumeration row is never rewritten and the absence of a disposition is made explicit by the view `cell_current_status` (§6.8), never treated as a negative result.

```sql
CREATE TABLE rss.candidate_cell (
  cell_id                          uuid              PRIMARY KEY DEFAULT uuidv7(),
  cycle_id                         uuid              NOT NULL REFERENCES rss.research_cycle (cycle_id),
  coordinates                      jsonb             NOT NULL CHECK (jsonb_typeof(coordinates) = 'object'),
  coordinates_digest               rss.digest_bytes  NOT NULL,
  coordinates_digest_alg           rss.digest_alg_id NOT NULL,
  evidence_window_ref              rss.opaque_ref,
  generated_by_research_attempt_id uuid,                              -- optional link to the discovery execution (R36 §13.4)
  created_at                       timestamptz       NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (cell_id, cycle_id),
  UNIQUE (cycle_id, coordinates_digest)                               -- one row per canonical candidate within a cycle
  -- FK (generated_by_research_attempt_id, cycle_id) -> research_execution_attempt is added after that table exists (§5.3)
);
CREATE INDEX candidate_cell_cycle_ix ON rss.candidate_cell (cycle_id);

CREATE TABLE rss.cell_disposition (
  cell_id                          uuid              PRIMARY KEY,     -- exactly one final disposition per cell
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
  FOREIGN KEY (cycle_id, promotion_rule_id, promotion_rule_version)    -- rule must be the cycle's predeclared rule
    REFERENCES rss.research_cycle (cycle_id, promotion_rule_id, promotion_rule_version),
  UNIQUE (cell_id, cycle_id, disposition)                              -- FK target for research_spec
  -- FK (evaluated_by_research_attempt_id, cycle_id) -> research_execution_attempt is added in §5.3
);
```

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

### 5.4 `research_outcome`, `outcome_evidence`, `outcome_review`

```sql
CREATE TABLE rss.research_outcome (
  outcome_id                  uuid              PRIMARY KEY DEFAULT uuidv7(),
  research_attempt_id         uuid              NOT NULL,
  spec_id                     rss.digest_bytes  NOT NULL,
  outcome_type                rss.opaque_ref    NOT NULL,
  outcome_status              text              NOT NULL CHECK (outcome_status IN ('VALID','INVALID','INCONCLUSIVE','FAILED')),   -- P-07
  result_values               jsonb             NOT NULL CHECK (jsonb_typeof(result_values) = 'object'),
  uncertainty_summary         jsonb             CHECK (uncertainty_summary IS NULL OR jsonb_typeof(uncertainty_summary) = 'object'),
  units_contract_version      rss.version_label NOT NULL,             -- result schema that declares explicit units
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
  UNIQUE (supersedes_outcome_id),                                     -- an outcome is superseded by at most one successor
  FOREIGN KEY (research_attempt_id, spec_id)                          -- the outcome's SPEC is the attempt's SPEC
    REFERENCES rss.research_execution_attempt (research_attempt_id, spec_id),
  FOREIGN KEY (supersedes_outcome_id, spec_id)                        -- correction stays on the same SPEC
    REFERENCES rss.research_outcome (outcome_id, spec_id)
);
CREATE INDEX research_outcome_attempt_ix ON rss.research_outcome (research_attempt_id);

CREATE TABLE rss.outcome_evidence (
  outcome_id              uuid             NOT NULL REFERENCES rss.research_outcome (outcome_id),
  evidence_ordinal        integer          NOT NULL CHECK (evidence_ordinal >= 1),
  artifact_generation_id  uuid             NOT NULL,
  artifact_content_digest rss.digest_bytes NOT NULL,
  PRIMARY KEY (outcome_id, evidence_ordinal),
  FOREIGN KEY (artifact_generation_id, artifact_content_digest)
    REFERENCES rss.artifact_generation (artifact_generation_id, content_digest)   -- FK added after artifact_generation exists (§6)
);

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

An outcome is immutable; a correction is a new row with `supersedes_outcome_id`. `ACCEPTED` here is only reviewer acceptance of a research outcome. The vocabulary deliberately contains no "validated", "economically viable" or "production approved" state (R16 §3.5, §4 item 12; Human Approval remains the only production gate). Whether an outcome may exist for a SPEC-less discovery execution is open (P-11, §12).

## 6. DDL draft — artifact identity, publication, lineage, idempotency and restore barrier

### 6.1 `artifact_publication_slot` — one serialization point per semantic request

The slot row is the serialization authority for fencing, one active attempt and `CONFLICT_HOLD`. `slot_state` and `current_fence` are the only mutable columns, and only through the controlled functions. The full canonical request is stored next to its digest so that R20 §4.1's full-identity comparison is never reduced to hash equality. The output `content_digest` is **not** here (it is outside the key, R18 §13.1); parent digests are inside `canonical_request`.

```sql
CREATE TABLE rss.artifact_publication_slot (
  artifact_key                rss.digest_bytes  PRIMARY KEY,           -- semantic request identity (R18 §2.1)
  artifact_key_alg            rss.digest_alg_id NOT NULL,
  canonicalization_profile_id rss.opaque_ref    NOT NULL,              -- versioned canonicalization (R18 §3); encoding not selected
  identity_contract_version   rss.version_label NOT NULL,
  canonical_request           bytea             NOT NULL,              -- full canonical request identity
  artifact_kind_id            rss.opaque_ref    NOT NULL,
  kind_contract_version       rss.version_label NOT NULL,
  stage_bearing               boolean           NOT NULL,
  supports_incremental        boolean           NOT NULL,
  inferential_stage           rss.opaque_ref,                          -- inside the key when stage-bearing; NULL means explicitly not applicable
  spec_id                     rss.digest_bytes  REFERENCES rss.research_spec (spec_id),   -- NULL for pre-SPEC artifacts
  slot_state                  text              NOT NULL DEFAULT 'OPEN' CHECK (slot_state IN ('OPEN','CONFLICT_HOLD')),
  current_fence               bigint            NOT NULL DEFAULT 0 CHECK (current_fence >= 0),
  created_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK (artifact_key_alg <> 'sha256' OR artifact_key = sha256(canonical_request)),
  CHECK (stage_bearing = (inferential_stage IS NOT NULL)),             -- stage cannot be omitted or invented for the kind
  FOREIGN KEY (artifact_kind_id, kind_contract_version, stage_bearing, supports_incremental)
    REFERENCES rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental)
);
CREATE INDEX artifact_slot_spec_ix ON rss.artifact_publication_slot (spec_id) WHERE spec_id IS NOT NULL;
```

### 6.2 `artifact_production_attempt` and `artifact_attempt_transition` — separate identity, R18 §13.2 state machine

An artifact-production attempt has its own primary key, its own fence token and exactly one research-execution parent (DL-040). Its execution state is `CREATED → RUNNING → SUCCEEDED`, or terminal `FAILED`/`ABORTED`, and is kept in the transition table (authority). `is_current` is the only mutable column.

```sql
CREATE TABLE rss.artifact_production_attempt (
  artifact_attempt_id            uuid           PRIMARY KEY DEFAULT uuidv7(),
  artifact_key                   rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  research_attempt_id            uuid           NOT NULL REFERENCES rss.research_execution_attempt (research_attempt_id),  -- computation origin
  fence_token                    bigint         NOT NULL CHECK (fence_token >= 1),
  is_current                     boolean        NOT NULL DEFAULT true,
  retry_of_artifact_attempt_id   uuid,
  created_at                     timestamptz    NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_attempt_id, artifact_key),
  UNIQUE (artifact_key, fence_token),                                  -- a fence value is issued once per slot
  CHECK (retry_of_artifact_attempt_id IS DISTINCT FROM artifact_attempt_id),
  FOREIGN KEY (retry_of_artifact_attempt_id, artifact_key)
    REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key)
);
CREATE UNIQUE INDEX artifact_attempt_one_current_ux
  ON rss.artifact_production_attempt (artifact_key) WHERE is_current;   -- one active publication attempt per artifact key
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

### 6.3 `artifact_generation` — immutable payload record with a guarded state projection

A generation row is created when an immutable payload has been published outside the database and its digest and length are known (R20 Phase B → registration). It never exists without those facts, so a DRAFT row always carries a digest. Representation metadata (R18 §4) is immutable; only `generation_state` is mutable, and only equal to the latest transition.

```sql
CREATE TABLE rss.artifact_generation (
  artifact_generation_id             uuid              PRIMARY KEY DEFAULT uuidv7(),
  artifact_key                       rss.digest_bytes  NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  artifact_attempt_id                uuid              NOT NULL,        -- publication attempt (not the computation origin)
  content_digest                     rss.digest_bytes  NOT NULL,        -- output identity; outside artifact_key
  content_digest_alg                 rss.digest_alg_id NOT NULL,
  byte_length                        bigint            NOT NULL CHECK (byte_length >= 0),
  format_contract_id                 rss.opaque_ref    NOT NULL,
  format_contract_version            rss.version_label NOT NULL,
  payload_locator_ref                rss.opaque_ref    NOT NULL,        -- opaque; never a path
  payload_storage_generation         rss.opaque_ref    NOT NULL,        -- immutable backend generation/version identifier
  completeness_class                 text              NOT NULL CHECK (completeness_class IN ('FULL','INCREMENTAL_SEGMENT','COMPOSED','PARTIAL')),
  scope_interval                     tstzrange,                         -- descriptive; per-kind contracts own gap/overlap rules (P-18)
  declared_parent_count              integer           NOT NULL CHECK (declared_parent_count >= 0),
  seam_policy_version                rss.version_label,
  seam_reconciliation_result         text              CHECK (seam_reconciliation_result IN ('RECONCILED','MISMATCH','UNRESOLVED')),
  adopted_payload_from_generation_id uuid              REFERENCES rss.artifact_generation (artifact_generation_id),
  recovers_generation_id             uuid              REFERENCES rss.artifact_generation (artifact_generation_id),   -- P-17
  verified_at                        timestamptz       NOT NULL,        -- when the bytes were independently verified at registration; no read-time marker (P-16)
  generation_state                   text              NOT NULL DEFAULT 'DRAFT'
                                       CHECK (generation_state IN ('DRAFT','FINALIZED','SUPERSEDED','INVALIDATED','QUARANTINED')),
  created_at                         timestamptz       NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_attempt_id),                                         -- one generation per publication attempt
  UNIQUE (artifact_generation_id, artifact_key),
  UNIQUE (artifact_generation_id, content_digest),
  UNIQUE (artifact_generation_id, artifact_key, content_digest),
  FOREIGN KEY (artifact_attempt_id, artifact_key)
    REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key),
  CHECK (adopted_payload_from_generation_id IS DISTINCT FROM artifact_generation_id),
  CHECK (recovers_generation_id             IS DISTINCT FROM artifact_generation_id),
  CHECK ((completeness_class = 'COMPOSED') = (seam_policy_version IS NOT NULL AND seam_reconciliation_result IS NOT NULL)),
  CHECK (completeness_class = 'COMPOSED' OR (seam_policy_version IS NULL AND seam_reconciliation_result IS NULL)),
  CHECK (generation_state <> 'FINALIZED'
         OR (completeness_class <> 'PARTIAL' AND (completeness_class <> 'COMPOSED' OR seam_reconciliation_result = 'RECONCILED')))
);
-- at most one eligible generation per key: concurrent writers cannot create an ambiguous current generation
CREATE UNIQUE INDEX artifact_generation_one_finalized_ux
  ON rss.artifact_generation (artifact_key) WHERE generation_state = 'FINALIZED';
-- one owner per immutable payload object; an adopting generation shares its source's object
CREATE UNIQUE INDEX artifact_generation_payload_owner_ux
  ON rss.artifact_generation (payload_locator_ref, payload_storage_generation) WHERE adopted_payload_from_generation_id IS NULL;
CREATE INDEX artifact_generation_key_state_ix ON rss.artifact_generation (artifact_key, generation_state);
CREATE INDEX artifact_generation_adopted_ix   ON rss.artifact_generation (adopted_payload_from_generation_id) WHERE adopted_payload_from_generation_id IS NOT NULL;

ALTER TABLE rss.outcome_evidence                                        -- completes §5.4 (needs artifact_generation)
  ADD FOREIGN KEY (artifact_generation_id, artifact_content_digest)
      REFERENCES rss.artifact_generation (artifact_generation_id, content_digest);
```
(The inline `FOREIGN KEY` in the §5.4 block is shown there for readability; in a real migration only the `ALTER` form can run, because `artifact_generation` does not yet exist at that point. Creation order is listed in §10.)

### 6.4 Conflict incident and append-only slot history

R20 §3 and §11.2: a same-key/different-digest or identity conflict places the **slot** in `CONFLICT_HOLD`; release must be an append-only audited event that references the incident; a bare `UPDATE ... SET slot_state = 'OPEN'` is never the source of truth. `slot_state` here is a projection of `artifact_slot_event`.

```sql
CREATE TABLE rss.artifact_conflict_incident (
  incident_id               uuid           PRIMARY KEY DEFAULT uuidv7(),
  public_incident_ref       rss.opaque_ref NOT NULL UNIQUE,            -- the only identifier that may appear in public summaries
  artifact_key              rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  reason_code               rss.reason_code  NOT NULL CHECK (reason_code IN ('IDENTITY_CONFLICT','CONTENT_DIGEST_MISMATCH')),   -- P-12 allow-list
  observed_generation_id    uuid,
  reference_generation_id   uuid,
  private_evidence_ref      rss.opaque_ref,                            -- pointer into the private runtime record; no values, paths or digests
  opened_at                 timestamptz    NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (incident_id, artifact_key),
  CHECK (reason_code <> 'CONTENT_DIGEST_MISMATCH' OR (observed_generation_id IS NOT NULL AND reference_generation_id IS NOT NULL)),
  FOREIGN KEY (observed_generation_id,  artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (reference_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key)
);

CREATE TABLE rss.artifact_slot_event (
  slot_event_id            uuid           PRIMARY KEY DEFAULT uuidv7(),
  artifact_key             rss.digest_bytes NOT NULL,
  event_seq                integer        NOT NULL CHECK (event_seq >= 1),
  event_kind               text           NOT NULL CHECK (event_kind IN ('CONFLICT_HOLD_ENTERED','CONFLICT_HOLD_RELEASED')),
  incident_id              uuid           NOT NULL,
  resolution_reason_code   rss.reason_code,
  resolution_disposition   text           CHECK (resolution_disposition IN ('IDENTITY_DEFECT_CORRECTED_NEW_KEY','NONDETERMINISM_RESOLVED','DOCUMENTED_EXCEPTION')),   -- P-12
  authority_ref            rss.opaque_ref,
  actor_ref                rss.opaque_ref,
  recorded_at              timestamptz    NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_key, event_seq),
  UNIQUE (incident_id, event_kind),                                    -- one entry and at most one release per incident
  FOREIGN KEY (incident_id, artifact_key) REFERENCES rss.artifact_conflict_incident (incident_id, artifact_key),
  CHECK ((event_kind = 'CONFLICT_HOLD_RELEASED') =
         (resolution_reason_code IS NOT NULL AND resolution_disposition IS NOT NULL
          AND authority_ref IS NOT NULL AND actor_ref IS NOT NULL)),
  CHECK (event_kind = 'CONFLICT_HOLD_RELEASED'
         OR (resolution_reason_code IS NULL AND resolution_disposition IS NULL AND authority_ref IS NULL AND actor_ref IS NULL))
);
```

### 6.5 `artifact_generation_transition` and `artifact_parent`

`artifact_generation_transition` is the historical authority for the R18 §13.2 generation state machine and for the R20 §11.1 "never FINALIZED" test.

```sql
CREATE TABLE rss.artifact_generation_transition (
  artifact_generation_id uuid        NOT NULL REFERENCES rss.artifact_generation (artifact_generation_id),
  transition_seq         integer     NOT NULL CHECK (transition_seq >= 1),
  from_state             text,
  to_state               text        NOT NULL CHECK (to_state IN ('DRAFT','FINALIZED','SUPERSEDED','INVALIDATED','QUARANTINED')),
  reason_code            rss.reason_code,
  evidence_ref           rss.opaque_ref,
  successor_generation_id uuid       REFERENCES rss.artifact_generation (artifact_generation_id),
  incident_id            uuid        REFERENCES rss.artifact_conflict_incident (incident_id),
  restore_operation_id   uuid,                                          -- FK added in §6.6
  recorded_at            timestamptz NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (artifact_generation_id, transition_seq),
  CHECK ((transition_seq = 1) = (from_state IS NULL)),
  CHECK ((to_state = 'SUPERSEDED') = (successor_generation_id IS NOT NULL)),          -- supersession needs an explicit linked successor
  CHECK (successor_generation_id IS DISTINCT FROM artifact_generation_id),
  CHECK (to_state NOT IN ('INVALIDATED','QUARANTINED') OR reason_code IS NOT NULL)
);
CREATE INDEX artifact_generation_transition_hist_ix
  ON rss.artifact_generation_transition (artifact_generation_id, to_state) WHERE to_state IN ('FINALIZED','QUARANTINED');

CREATE TABLE rss.artifact_parent (
  child_generation_id    uuid             NOT NULL REFERENCES rss.artifact_generation (artifact_generation_id),
  parent_ordinal         integer          NOT NULL CHECK (parent_ordinal >= 1),
  parent_role            rss.opaque_ref   NOT NULL,
  parent_generation_id   uuid             NOT NULL,
  parent_artifact_key    rss.digest_bytes NOT NULL,
  parent_content_digest  rss.digest_bytes NOT NULL,
  PRIMARY KEY (child_generation_id, parent_ordinal),
  UNIQUE (child_generation_id, parent_role, parent_generation_id),
  CHECK (parent_generation_id <> child_generation_id),
  FOREIGN KEY (parent_generation_id, parent_artifact_key, parent_content_digest)      -- stored parent identity must equal the real parent
    REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key, content_digest)
);
CREATE INDEX artifact_parent_parent_ix ON rss.artifact_parent (parent_generation_id);   -- downstream invalidation walks this edge
```

Parent lineage is only ever inserted by the registration function in the same transaction that creates the child (§7.3), and the rows are then immutable; together with "parent must already exist and be FINALIZED" this makes lineage cycles impossible.

### 6.6 Restore barrier (R20 §6, §15) — audit of the post-restore gate, non-authoritative

```sql
CREATE TABLE rss.restore_barrier (
  restore_operation_id     uuid           PRIMARY KEY DEFAULT uuidv7(),
  external_checkpoint_ref  rss.opaque_ref NOT NULL,                     -- opaque ID supplied by the external selector; never used for selection
  external_selection_ref   rss.opaque_ref NOT NULL,                     -- opaque ID of the externally selected recoverable event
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
  orphan_object_ref       rss.opaque_ref,                               -- storage object with no restored metadata: retained, never adopted automatically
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

A barrier is **open** while a `restore_barrier` row has no `RECONCILIATION_CLOSED` event (function `rss.barrier_open()`, §7.1). These three relations are an audit trail of what the restored database's own reconciliation did. They are not a checkpoint register: recovery is selected by the external journal only, and nothing in this draft reads these rows to decide recoverability.

### 6.7 `idempotency_record` (R18 §8, R20 §4)

One relation serves both research creates (R16 §4 item 4) and artifact reservations. It stores the **full canonical request** with its digest, so same-key/different-payload is a byte comparison, not a hash comparison. For an artifact reservation it also records who asked (`requesting_research_attempt_id`) so that a caller attached to another caller's active attempt is still traceable, while the artifact attempt keeps exactly one research-execution parent.

```sql
CREATE TABLE rss.idempotency_record (
  idempotency_scope              text             NOT NULL CHECK (idempotency_scope IN
      ('CYCLE_CREATE','CELL_CREATE','SPEC_CREATE','RESEARCH_ATTEMPT_CREATE','OUTCOME_CREATE','ARTIFACT_RESERVE')),   -- P-13
  idempotency_key                rss.opaque_ref   NOT NULL,
  request_alg                    rss.digest_alg_id NOT NULL,
  request_digest                 rss.digest_bytes NOT NULL,
  canonical_request              bytea            NOT NULL,
  requesting_research_attempt_id uuid             REFERENCES rss.research_execution_attempt (research_attempt_id),
  artifact_key                   rss.digest_bytes REFERENCES rss.artifact_publication_slot (artifact_key),
  cycle_id                       uuid             REFERENCES rss.research_cycle (cycle_id),
  cell_id                        uuid             REFERENCES rss.candidate_cell (cell_id),
  spec_id                        rss.digest_bytes REFERENCES rss.research_spec (spec_id),
  research_attempt_id            uuid             REFERENCES rss.research_execution_attempt (research_attempt_id),
  outcome_id                     uuid             REFERENCES rss.research_outcome (outcome_id),
  artifact_attempt_id            uuid,
  artifact_generation_id         uuid,
  recorded_at                    timestamptz      NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (idempotency_scope, idempotency_key),
  CHECK (request_alg <> 'sha256' OR request_digest = sha256(canonical_request)),
  CHECK (CASE idempotency_scope
           WHEN 'CYCLE_CREATE'            THEN cycle_id IS NOT NULL
           WHEN 'CELL_CREATE'             THEN cell_id IS NOT NULL
           WHEN 'SPEC_CREATE'             THEN spec_id IS NOT NULL
           WHEN 'RESEARCH_ATTEMPT_CREATE' THEN research_attempt_id IS NOT NULL
           WHEN 'OUTCOME_CREATE'          THEN outcome_id IS NOT NULL
           WHEN 'ARTIFACT_RESERVE'        THEN artifact_key IS NOT NULL
                                               AND requesting_research_attempt_id IS NOT NULL
                                               AND num_nonnulls(artifact_attempt_id, artifact_generation_id) >= 1
                                               AND num_nonnulls(cycle_id, cell_id, spec_id, research_attempt_id, outcome_id) = 0
         END),
  FOREIGN KEY (artifact_attempt_id,    artifact_key) REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key),
  FOREIGN KEY (artifact_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key)
);
CREATE INDEX idempotency_artifact_ix ON rss.idempotency_record (artifact_key) WHERE artifact_key IS NOT NULL;
```

Different idempotency keys with the identical canonical request converge on one slot, so they resolve to the same FINALIZED generation or attach to the same current attempt (R20 §4.1), each keeping its own record.

### 6.8 Views (read surfaces)

```sql
-- Reuse is resolved by identity and state, never by newest file. This view does NOT perform R18 §5 steps 7–9
-- (byte verification, reader contract, independent authorization); those stay outside the database.
CREATE VIEW rss.reusable_generation WITH (security_barrier = true) AS
SELECT g.*
FROM rss.artifact_generation g
JOIN rss.artifact_publication_slot s ON s.artifact_key = g.artifact_key
WHERE g.generation_state = 'FINALIZED' AND s.slot_state = 'OPEN' AND NOT rss.barrier_open();

-- Orphaned DRAFT payloads stay visible; they are adoption candidates only through rss.adopt_orphan_payload.
CREATE VIEW rss.orphan_draft_generation AS
SELECT g.artifact_generation_id, g.artifact_key, g.artifact_attempt_id, g.created_at
FROM rss.artifact_generation g
JOIN rss.artifact_production_attempt a ON a.artifact_attempt_id = g.artifact_attempt_id
WHERE g.generation_state = 'DRAFT' AND NOT a.is_current;

-- The four distinct provenance edges of a generation.
CREATE VIEW rss.artifact_generation_provenance AS
SELECT g.artifact_generation_id,
       a.research_attempt_id               AS publication_research_attempt_id,    -- computation origin of the publishing attempt
       g.artifact_attempt_id               AS publication_attempt_id,
       g.adopted_payload_from_generation_id AS adoption_source_generation_id,
       src_a.research_attempt_id           AS adoption_source_research_attempt_id,
       (SELECT count(*) FROM rss.artifact_parent p WHERE p.child_generation_id = g.artifact_generation_id) AS parent_count,
       g.recovers_generation_id
FROM rss.artifact_generation g
JOIN rss.artifact_production_attempt a ON a.artifact_attempt_id = g.artifact_attempt_id
LEFT JOIN rss.artifact_generation src ON src.artifact_generation_id = g.adopted_payload_from_generation_id
LEFT JOIN rss.artifact_production_attempt src_a ON src_a.artifact_attempt_id = src.artifact_attempt_id;

-- Allow-listed public conflict summary (R18 §13.4): no keys, digests, values or locators.
CREATE VIEW rss.artifact_conflict_public_summary AS
SELECT i.public_incident_ref, i.reason_code, i.opened_at,
       CASE WHEN EXISTS (SELECT 1 FROM rss.artifact_slot_event e
                         WHERE e.incident_id = i.incident_id AND e.event_kind = 'CONFLICT_HOLD_RELEASED')
            THEN 'RELEASED' ELSE 'HOLD' END AS coarse_status
FROM rss.artifact_conflict_incident i;

-- Absence of a disposition is shown explicitly, never as a negative result (R16 §3.2).
CREATE VIEW rss.cell_current_status AS
SELECT c.cell_id, c.cycle_id, COALESCE(d.disposition, 'UNDISPOSITIONED') AS disposition
FROM rss.candidate_cell c LEFT JOIN rss.cell_disposition d ON d.cell_id = c.cell_id;
```

## 7. Guard triggers and controlled writer functions (proposed)

### 7.1 Generic guards

```sql
-- (a) Append-only / immutable guard. Attached BEFORE UPDATE OR DELETE (row) and BEFORE TRUNCATE (statement)
--     to every relation in the "immutable" and "append-only" lists of §9.1.
CREATE FUNCTION rss.deny_mutation() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'rss: % on %.% is not permitted (append-only)', TG_OP, TG_TABLE_SCHEMA, TG_TABLE_NAME
    USING ERRCODE = 'integrity_constraint_violation';
END $$;

-- (b) Projection guards for the three columns that are mutable by design.
--     artifact_publication_slot: only slot_state and current_fence may change; everything else is frozen.
--     artifact_production_attempt: only is_current may change, and only true -> false.
--     artifact_generation: only generation_state may change.
--     Each guard rejects any other column change, DELETE and TRUNCATE.
--     The guard also requires the transaction-local setting rss.writer_ctx = 'controlled' (see 7.2).
CREATE FUNCTION rss.guard_projection() RETURNS trigger LANGUAGE plpgsql AS $$ /* column allow-list per TG_TABLE_NAME */ $$;

-- (c) Transition-chain guard (per history table: research_attempt_transition, artifact_attempt_transition,
--     artifact_generation_transition, cycle_transition). BEFORE INSERT:
--       * transition_seq = previous seq + 1 (row-locking the parent row first), from_state = previous to_state;
--       * (from_state,to_state) is in the allowed edge list of §7.2;
--       * a terminal previous state admits no successor, EXCEPT the single FINALIZED -> {SUPERSEDED|INVALIDATED|QUARANTINED} edge.
CREATE FUNCTION rss.guard_transition_chain() RETURNS trigger LANGUAGE plpgsql AS $$ /* ... */ $$;

-- (d) Projection equality, DEFERRABLE INITIALLY DEFERRED constraint trigger on each history table:
--     at COMMIT the parent's projected state column must equal the latest to_state, and
--     artifact_publication_slot.slot_state must equal the latest artifact_slot_event kind.
CREATE FUNCTION rss.check_projection_equals_history() RETURNS trigger LANGUAGE plpgsql AS $$ /* ... */ $$;

-- (e) Barrier state is a function over the audit rows, not a stored flag.
CREATE FUNCTION rss.barrier_open() RETURNS boolean LANGUAGE sql STABLE AS $$
  SELECT EXISTS (SELECT 1 FROM rss.restore_barrier b
                 WHERE NOT EXISTS (SELECT 1 FROM rss.restore_barrier_event e
                                   WHERE e.restore_operation_id = b.restore_operation_id
                                     AND e.event_kind = 'RECONCILIATION_CLOSED'))
$$;
```

### 7.2 Allowed state edges (R18 §13.2 preserved; no edge added or removed)

| History relation | Allowed `(from → to)` | Terminal |
|---|---|---|
| `research_attempt_transition` and `artifact_attempt_transition` | NULL→CREATED; CREATED→RUNNING; RUNNING→SUCCEEDED; CREATED→FAILED/ABORTED; RUNNING→FAILED/ABORTED | SUCCEEDED, FAILED, ABORTED: never leave |
| `artifact_generation_transition` | NULL→DRAFT; DRAFT→FINALIZED; DRAFT→QUARANTINED; DRAFT→INVALIDATED; FINALIZED→SUPERSEDED; FINALIZED→INVALIDATED; FINALIZED→QUARANTINED | SUPERSEDED, INVALIDATED, QUARANTINED: never leave; FINALIZED permits exactly one terminal disposition |
| `cycle_transition` | NULL→OPEN; OPEN→CONFIRMATORY; OPEN→CLOSED; CONFIRMATORY→CLOSED; OPEN/CONFIRMATORY→ABORTED | CLOSED, ABORTED |
| `artifact_slot_event` | first event CONFLICT_HOLD_ENTERED; then alternating ENTERED / RELEASED, each RELEASED referencing the incident whose ENTERED opened the current hold | none |

### 7.3 Controlled writer functions

All are `SECURITY DEFINER`, owned by `rss_owner`, with `SET search_path = pg_catalog, rss` and `SET rss.writer_ctx = 'controlled'` as a function setting; `EXECUTE` is granted only as listed in §9.2. None performs file I/O, none sleeps, none holds a lock across a caller's external step.

| # | Function | Purpose | Locks (in order) | Returns |
|---|---|---|---|---|
| F1 | `reserve_artifact_attempt(idem_scope, idem_key, request_alg, request_digest, canonical_request, canonical_identity_fields…, research_attempt_id)` | Idempotent reservation and fence issue | slot (`FOR UPDATE`, inserted `ON CONFLICT DO NOTHING` first), then idempotency row | `op_result` |
| F2 | `register_generation(artifact_attempt_id, fence_token, digest, length, format…, locator, storage_generation, parents[], completeness…)` | Records an already-published, already-verified immutable payload as DRAFT, with parents | slot, attempt | `op_result` |
| F3 | `finalize_generation(artifact_generation_id, fence_token, predicate_evidence_ref)` | DRAFT → FINALIZED, atomically with fence and predicate checks | slot, generation | `op_result` |
| F4 | `finish_artifact_attempt(artifact_attempt_id, to_state, reason_code)` | RUNNING→SUCCEEDED/FAILED/ABORTED; clears `is_current` on failure/abort | slot, attempt | `op_result` |
| F5 | `open_conflict(artifact_key, reason_code, observed_generation_id, reference_generation_id)` | Entering `CONFLICT_HOLD` | slot | `op_result` (incident) |
| F6 | `release_conflict_hold(artifact_key, incident_id, resolution…, authority_ref, actor_ref)` | Append-only release | slot, incident | `op_result` |
| F7 | `adopt_orphan_payload(artifact_attempt_id, fence_token, source_generation_id, expected_content_digest)` | R20 §2 adoption | slot, attempt, source generation (`FOR UPDATE`) | `op_result` |
| F8 | `transition_generation(artifact_generation_id, to_state, reason_code, evidence_ref, successor_generation_id, incident_id)` | FINALIZED → SUPERSEDED/INVALIDATED/QUARANTINED and DRAFT → QUARANTINED/INVALIDATED | slot, generation | `op_result` |
| F9 | `open_restore_barrier`, `record_restore_side_complete`, `record_reconciliation_item`, `quarantine_unverified_references`, `close_restore_barrier` | Restore gate (§7.9) | barrier row | `op_result` |

Locking order is always slot → attempt → generations in ascending `artifact_generation_id` → barrier. Functions that need the barrier read it with `rss.barrier_open()` before touching a slot.

### 7.4 F1 — reserve (idempotency precedence, one active attempt, fencing)

Rules implemented, in the order of R20 §4.1:

1. Reject unless the transaction has `rss.barrier_open() = false` (fail closed during restore reconciliation).
2. `INSERT … ON CONFLICT (artifact_key) DO NOTHING` the slot (identity fields from the caller), then `SELECT … FOR UPDATE` it. A canonical request that differs from the stored `canonical_request` for the same `artifact_key` is a **hash collision or identity defect**, and returns `IDENTITY_CONFLICT` after `open_conflict`.
3. If `slot_state = 'CONFLICT_HOLD'`: return `REJECTED_CONFLICT_HOLD` for **every** idempotency key (R20 §3). Nothing is created.
4. Look up `(idempotency_scope, idempotency_key)`. If present: compare the **full canonical request** bytes. Same → return the recorded result (attempt and/or generation). Different → return `IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST` and record nothing, because it is not a content conflict.
5. If a `FINALIZED` generation exists for the slot: record the idempotency row pointing at it and return `REUSED_FINALIZED` (it wins over any DRAFT, R20 §4.1). A different caller key with the same canonical request converges here.
6. Else if a current attempt exists (partial unique index guarantees ≤ 1): attach — record the idempotency row (requesting research attempt preserved) and return `ATTACHED_TO_ACTIVE`; the artifact attempt keeps its original research-execution parent.
7. Else create an artifact attempt: `current_fence = current_fence + 1`, `fence_token = current_fence`, `is_current = true`, one `CREATED` transition, one idempotency row. Return `RESERVED` with the fence token. The caller then performs file work **outside** any PostgreSQL transaction.

Superseding a stalled current attempt (heartbeat/lease policy) is **not designed here**: the lease or timeout rule is an Owner-reserved operational policy (P-19). The mechanical hook is that F4 can mark the old attempt `ABORTED` and a following F1 issues a larger fence.

### 7.5 F2 and F3 — register and finalize (fencing, atomic publication)

**F2** requires: attempt is `RUNNING` and `is_current`, its `fence_token` equals the caller token **and** the slot's `current_fence`; the slot is `OPEN`; no other generation exists for the attempt (`UNIQUE`); `declared_parent_count` equals the supplied parent count; every parent is `FINALIZED`, belongs to `artifact_parent` with the parent's own recorded `artifact_key` and `content_digest`, and its slot is `OPEN`. It inserts the generation (`DRAFT`), the `artifact_parent` rows and the first transition together. Digest, length and `verified_at` are asserted by the caller **after** the caller has read the bytes back outside the database; the database cannot see them (P-16).

**F3** re-checks, in one transaction while holding the slot lock: fence equality, slot `OPEN`, `barrier_open() = false`, generation is `DRAFT`, parents still `FINALIZED`, completeness class eligible, and that no other `FINALIZED` generation exists for the key. Then, in this order: if a different `FINALIZED` generation exists for the key with a **different** content digest, the function does **not** raise; it calls `open_conflict`, commits the incident, and returns `CONFLICT_HOLD` (R20 §3, R18 §5). Same digest and same key → return `REUSED_FINALIZED` and leave the new DRAFT for explicit quarantine/invalidation (never silently overwritten). Otherwise append the `FINALIZED` transition, update the projection, set the attempt's execution state through F4 semantics, and return `FINALIZED`. The fence is compared **inside this single transaction**, not at the caller (R18 §13.2: a stale writer cannot finalize).

The uniqueness `artifact_generation_one_finalized_ux` is the last line of defence: a concurrent finalize that slipped past a missed check fails with a unique violation and rolls back, never producing two eligible generations.

### 7.6 F5 and F6 — conflict and audited release

**F5** inserts the incident, appends `CONFLICT_HOLD_ENTERED` (next `event_seq` for the slot), and sets the `slot_state` projection, in one transaction that **commits** (the function returns, it does not raise). It never changes a generation's state. Which generation is quarantined/invalidated afterwards is a separate, explicit F8 call under review.

**F6** requires the caller role `rss_conflict_operator`, a slot in `CONFLICT_HOLD`, an incident whose `ENTERED` event is the slot's most recent event, no prior `RELEASED` for that incident (unique), and the allow-listed disposition and non-null `authority_ref` / `actor_ref`. It appends `CONFLICT_HOLD_RELEASED` and updates the projection. Release does not touch generations; any invalidation or quarantine of the conflicting generation must already exist or be performed by F8. The "bare UPDATE" route does not exist: `slot_state` is writable only inside F5/F6 (guard §7.1 b) and the deferred projection equality check (§7.1 d) aborts any commit in which it disagrees with the event history.

### 7.7 F7 — orphan adoption (R20 §2, §11.1)

Preconditions, all verified while holding the slot lock and `FOR UPDATE` on the source generation row:

| Check | Source of truth |
|---|---|
| Adopting attempt: current fence, `RUNNING`, `is_current`, slot `OPEN`, barrier closed | attempt + slot |
| Source generation has the **identical `artifact_key`** (full canonical request compared, not only hash equality) and the identical `content_digest` | `artifact_generation` + slot |
| Source was **never FINALIZED**: no row in `artifact_generation_transition` with `to_state = 'FINALIZED'` for the source | the append-only history (the authority); not the `generation_state` column, which cannot show a past state |
| Source is not `QUARANTINED`, not `INVALIDATED`; slot is not under `CONFLICT_HOLD`; source's own attempt is not the adopter and is no longer current | history + slot + attempt |
| Source not already adopted by another generation | `UNIQUE` partial index on `adopted_payload_from_generation_id` (add: `CREATE UNIQUE INDEX … WHERE adopted_payload_from_generation_id IS NOT NULL`, P-20) |

Effect: a **new** generation (new id, new attempt) is inserted in `DRAFT` with `adopted_payload_from_generation_id = source`, sharing the same opaque locator and storage generation (allowed by the partial owner index), and the source generation is left in its state untouched. The old attempt is **not revived** and its research-execution parent is unchanged. The adoption edge is not an `artifact_parent` row, and the adopted record has its own research-execution lineage via its publishing attempt (R36 §13.2). Byte verification (length and digest read-back) happens in the caller **before** the call, outside the transaction. Adoption never applies during `CONFLICT_HOLD`, never to a quarantined source, and never to orphan objects found at restore (those are retained only, §7.9).

An optional `ever_finalized` boolean is **not** added (P-21): the history lookup above is both sufficient and authoritative; a denormalized flag would add a second authority.

### 7.8 F4/F8 — terminal transitions

F4 and F8 take the slot lock, append the transition (`guard_transition_chain` validates the edge), update the projection, and — for F8 `FINALIZED → X` — verify that the generation is currently the slot's `FINALIZED` row. `SUPERSEDED` requires `successor_generation_id` of the same slot, already `FINALIZED`, with the successor's finalize in the **same** transaction as the supersession (the caller uses F3 with an optional `supersedes_generation_id` argument, P-22). Invalidation of descendants when a parent is invalidated or quarantined is **not** automatic: the function returns the descendant set from `artifact_parent`, and each descendant disposition is an explicit F8 call (R18 §13.4 downstream marking), so no mass update is hidden in one transaction.

### 7.9 Restore barrier and reconciliation (R20 §6, §15; DL-035; DL-042)

Authority for *which* checkpoint is restored, and whether the restore is recoverable, is the **external** journal (DL-035, DL-042). This store only gates itself.

1. **Open.** After the database is restored and **before any application writer is enabled**, an operator-run `open_restore_barrier(external_checkpoint_ref, external_selection_ref)` inserts a `restore_barrier` row. While `barrier_open()` is true F1–F3 and F7 refuse.
2. **Both sides complete.** `record_restore_side_complete('DATABASE_RESTORE_COMPLETE')` and `record_restore_side_complete('ARTIFACT_RESTORE_COMPLETE')`, each carrying an opaque evidence reference; reconciliation functions refuse to **quarantine** until both events exist (R20 §6: quarantine only after both restore sides complete).
3. **Enumerate and compare outside the database.** An external reconciler lists the restored generations and reads the restored objects, then calls `record_reconciliation_item` once per generation and once per orphan object, recording `MATCH`, `MISSING`, `LENGTH_MISMATCH`, `DIGEST_MISMATCH` or `ORPHAN_OBJECT`. No PostgreSQL transaction is held while the objects are read.
4. **Quarantine.** `quarantine_unverified_references(restore_operation_id)` appends `DRAFT/FINALIZED → QUARANTINED` (`reason_code = 'RESTORE_*'`, `restore_operation_id` set) for every item whose outcome is not `MATCH`, in batches of a caller-given size (default 100, P-23), each batch its own short transaction. It **never** auto-invalidates, never deletes, never adopts an orphan, and never changes a `FINALIZED` generation with `MATCH`.
5. **Close.** `close_restore_barrier` requires that every generation present at barrier opening has exactly one item and none is unresolved, then appends `RECONCILIATION_CLOSED`.

Quarantined generations and their descendants stay quarantined until a **new** generation (possibly with `recovers_generation_id` set) is produced under a fresh fence; there is no un-quarantine edge (terminal-state rule). A restored database may pre-date the latest journal checkpoint; whatever the store believes about that is irrelevant to recovery selection, which is external only.

## 8. Transaction boundaries

| Step | Where | PG transaction |
|---|---|---|
| Reserve | F1 | **T1**, short: slot upsert/lock, idempotency lookup, attempt + CREATED + fence + idempotency row. Commit before any file I/O. |
| Start work | F4-like `start_attempt` | **T2**, short: CREATED→RUNNING. |
| Compute and write temp object, fsync, verify, publish with no-replace rename | external | **none open.** (Publication mechanics are R20 §1/§5 and R34 evidence, process-level only; power-loss durability NOT VERIFIED.) |
| Verify read-back | external | **none open** |
| Register | F2 | **T3**: generation + parents + first transition (`DRAFT`). |
| Finalize | F3 | **T4**: fence re-check, predicate check, FINALIZED transition, attempt SUCCEEDED, one transaction. |
| Conflict | F5 | **T5**: incident + hold event + projection; committed even when the calling path then reports the conflict. |
| Release | F6 | **T6**: audited release only. |
| Adopt | F7 | **T7**: after the caller has verified the orphan's bytes outside any transaction. |
| Reconcile | F9 | **T8…**: one short transaction per batch; none spans a reconciler's file reads or any backup. |
| Backup | external | A PG backup, WAL archive step or artifact copy is **never** taken inside a PG transaction opened by these functions; consistency comes from the coordinated checkpoint procedure (R20 §5, R35), not from a long transaction. |

No function sleeps, calls `pg_sleep`, uses advisory locks across calls, or waits for the caller. `lock_timeout` is recommended (P-24) so that a stuck peer produces a retryable error instead of an unbounded wait.

### 8.1 Concurrency review (reasoned, NOT RUN)

| Race | Resolution by construction |
|---|---|
| Two callers reserve the same key | One slot row; `FOR UPDATE` serializes; second sees the current attempt (F1 step 6) or the finalized generation (step 5). |
| Two attempts both believe they hold the fence | Fence value is unique per slot (`UNIQUE (artifact_key, fence_token)`) and F2/F3 compare to `current_fence` under lock; a stale token returns `STALE_FENCE`. |
| Two finalizes of different digests for one key | Second path hits F3's different-digest rule → `CONFLICT_HOLD`; partial unique index is the backstop. |
| Finalize racing with `open_conflict` | Both take the slot lock; hold is observed by whichever runs second. |
| Adoption racing with finalize of the source's own attempt | F7 locks the source generation and sees either `FINALIZED` in history (refuse) or none. The source's attempt cannot finalize afterwards because it is no longer current (fence advanced) — **this relies on F1 clearing `is_current` and bumping the fence before F7 is called**, so F7 checks it explicitly. |
| Restore barrier opened while a writer is mid-flight | Writers check `barrier_open()` under the slot lock at the start of every function; a writer that began before the barrier opened can still commit one statement in flight, which is why the operational procedure disables writers **before** opening the barrier (procedural control, not claimed as enforced). |

## 9. Privileges and immutability boundaries

### 9.1 Table classes

| Class | Relations | Guard |
|---|---|---|
| **Immutable after insert** | `research_cycle`, `candidate_cell`, `cell_disposition`, `research_spec`, `research_execution_attempt`, `research_outcome`, `outcome_evidence`, `outcome_review`, `artifact_kind_contract`, `artifact_parent`, `artifact_conflict_incident`, `restore_barrier`, `restore_reconciliation_item`, `idempotency_record` | `deny_mutation` on UPDATE/DELETE/TRUNCATE |
| **Append-only history** | `cycle_transition`, `research_attempt_transition`, `artifact_attempt_transition`, `artifact_generation_transition`, `artifact_slot_event`, `restore_barrier_event` | `deny_mutation` + `guard_transition_chain` on INSERT |
| **Guarded projection** | `artifact_publication_slot` (`slot_state`, `current_fence`), `artifact_production_attempt` (`is_current` true→false), `artifact_generation` (`generation_state`) | `guard_projection` column allow-list + deferred equality to history |

### 9.2 Grants

```sql
REVOKE ALL ON ALL TABLES    IN SCHEMA rss FROM PUBLIC;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA rss FROM PUBLIC;
GRANT USAGE ON SCHEMA rss TO rss_writer, rss_reader, rss_conflict_operator, rss_restore_operator;
GRANT SELECT ON rss.reusable_generation, rss.orphan_draft_generation, rss.artifact_generation_provenance,
                rss.artifact_conflict_public_summary, rss.cell_current_status TO rss_reader;
GRANT EXECUTE ON FUNCTION rss.reserve_artifact_attempt, rss.register_generation, rss.finalize_generation,
                          rss.finish_artifact_attempt, rss.open_conflict, rss.adopt_orphan_payload,
                          rss.transition_generation TO rss_writer;
GRANT EXECUTE ON FUNCTION rss.release_conflict_hold TO rss_conflict_operator;
GRANT EXECUTE ON FUNCTION rss.open_restore_barrier, rss.record_restore_side_complete, rss.record_reconciliation_item,
                          rss.quarantine_unverified_references, rss.close_restore_barrier TO rss_restore_operator;
-- No table-level INSERT/UPDATE/DELETE is granted to any non-owner role.
```

Research-lifecycle inserts (cycle, cell, SPEC, research attempt, outcome) are also done through controlled insert functions (`create_cycle`, `create_cell`, `dispose_cell`, `create_spec`, `create_research_attempt`, `record_outcome`, plus their transition functions) that follow the same idempotency/lock pattern; they are listed, not elaborated, because they carry no new cross-record invariant beyond the declarative FKs of §5 (P-25).

### 9.3 What these boundaries do and do not claim

They keep application code and unprivileged operators from rewriting history. They do **not** protect against a superuser, a table owner, or `ALTER TABLE … DISABLE TRIGGER`; this store is **not** tamper-evident and has no hash chain. Making the store tamper-evident, or retaining an independent audit copy, is an Owner decision outside this draft (§12). `search_path` is pinned in every `SECURITY DEFINER` function and the definer role has no login.

## 10. Proposed creation order

1. roles, schema, domains, type `op_result`
2. `artifact_kind_contract`
3. `research_cycle`, `cycle_transition`, `candidate_cell`, `cell_disposition`
4. `research_execution_attempt`, `research_attempt_transition`, `research_spec`; then the three deferred `ALTER TABLE … ADD FOREIGN KEY` of §5.3
5. `artifact_publication_slot`, `artifact_production_attempt`, `artifact_attempt_transition`
6. `artifact_generation`, `artifact_conflict_incident`, `artifact_slot_event`, `artifact_generation_transition`, `artifact_parent`
7. `research_outcome`, `outcome_review`, then `outcome_evidence` (references `artifact_generation`)
8. `restore_barrier`, `restore_barrier_event`, `restore_reconciliation_item`, then the `ALTER` that adds `artifact_generation_transition.restore_operation_id`
9. `idempotency_record`
10. functions (`barrier_open` before the views that call it), guard triggers, views, grants

## 11. Provisional choices (every one is a proposal, none is an Owner decision)

| ID | Choice | Alternative / consequence |
|---|---|---|
| P-01 | Schema name `rss`; table and column names | Rename freely before any migration. |
| P-02 | `uuid` keys generated by `uuidv7()`; order carried by explicit sequence columns | `bigint identity` or `uuidv4`. |
| P-03 | Digests: `bytea` plus an algorithm id, store-level allow-list `sha256` only | Does **not** select the external journal digest algorithm; adding an algorithm is a CHECK change. |
| P-04 | Canonical bytes stored opaque with a profile id; database compares bytes only | A canonical encoding is **not selected** here. |
| P-05 | `READ COMMITTED` plus explicit row locks; retry on `serialization_failure`/`deadlock_detected`/`unique_violation` | `SERIALIZABLE` would also work at a performance cost. |
| P-06 | Cycle header immutable from creation | R16 permits mutation until first candidate evaluation. |
| P-07 | Vocabularies: cell dispositions, outcome statuses | Must be reconciled with R16 §3.2/§3.5 wording by the Owner. |
| P-08 | Research purposes `DISCOVERY_SCAN`, `DISCOVERY_DIAGNOSTIC`, `CALIBRATION`, `CONFIRMATION`; only `CONFIRMATION` carries per-SPEC `attempt_no` | R36 §13.4 requires typing and non-relabelability; the exact list is open. |
| P-09 | SPEC `inferential_validity_status` as a label with three values | Neither asserts validity nor claims a method. |
| P-10 | SPEC canonical bytes must bind cycle and source cell | Writer obligation; without it identical bytes in two cycles fail closed on the PK. |
| P-11 | Outcomes require a SPEC (`spec_id NOT NULL`); discovery outputs are CELLs and artifacts, not outcomes | If discovery needs outcomes, the FK shape changes. |
| P-12 | Conflict reason codes and release dispositions are a short allow-list | R20 does not enumerate them. |
| P-13 | Single `idempotency_record` relation with scope enum | Per-family tables alternative. |
| P-14 | Separate operator roles for release and restore | Which actor class holds them is Owner-reserved. |
| P-15 | Guards scope: append-only for the tables of §9.1 only | Others remain writable only through functions. |
| P-16 | `verified_at` records a one-time registration read-back; no read-time verification marker | R20 §12 forbids a persisted verification cache. |
| P-17 | `recovers_generation_id` as an optional self edge | Not in R18/R20; dropped if the Owner prefers no recovery link. |
| P-18 | `scope_interval` is descriptive only | Gap/overlap rules belong to per-kind incremental contracts. |
| P-19 | Stalled-attempt lease / takeover timing is not specified | Owner-reserved operational policy. |
| P-20 | Unique partial index on `adopted_payload_from_generation_id` | Prevents two adopters of one orphan. |
| P-21 | No `ever_finalized` flag; history lookup is authority | R20 §11.1 allows the flag only as a writer-maintained copy. |
| P-22 | Supersession executed with the successor's finalize in one transaction | Else a supersession window exists with two FINALIZED rows blocked by the unique index. |
| P-23 | Reconciliation batch size default 100 | Tunable. |
| P-24 | Recommended `lock_timeout` | Value not chosen. |
| P-25 | Research-lifecycle functions listed, not detailed | Follow-up draft. |

## 12. Unresolved items and Owner-reserved matters (no decision is made here)

1. Journal physical format, backend, digest algorithm, canonical encoding, cryptography, retention, RPO/RTO and failure domain: **NOT SELECTED** (R22-R1 stays PROPOSED; Candidate C NOT SELECTED).
2. Stalled-attempt lease / heartbeat policy and who may take over (P-19).
3. Tamper-evidence for this store, and any independent audit copy of the history tables (§9.3).
4. Which actors hold `rss_conflict_operator` and `rss_restore_operator`; what evidence a documented-exception release needs.
5. The research-purpose and outcome vocabularies (P-07, P-08, P-11), and whether pre-SPEC discovery may produce outcomes.
6. Per-kind incremental contracts, tombstone/revision relation shapes and segment-composition rules. R18 §13.3 requires them to be versioned per kind; this draft stores only the contract reference and the segment/parent edges, so tombstones and revisions are represented as artifacts with explicit `artifact_parent` roles, which is **not** a decision on their semantics.
7. Whether `artifact_generation` needs separate rows for a composed artifact's ordered segment digests beyond `artifact_parent` (segment ids and digests are currently parent rows).
8. Migration, version table and rollout of this DDL: out of scope; no migration plan exists.
9. Production deployment, any connection to Lab, and any test cluster: **NOT AUTHORIZED** by this task.
10. Power-loss durability of publication: **NOT VERIFIED** (R34 is process-level only).

## 13. Traceability matrix

| Relation / constraint | Source | Decision |
|---|---|---|
| `research_cycle` fields, half-open `discovery_period`, `cycle_transition` | R16 §3.1 | DL-032 |
| `candidate_cell`, `cell_disposition`, `cell_current_status` | R16 §3.2 | DL-032 |
| `research_spec`: content address, `spec_id = sha256(canonical_spec)`, `source_cell_id UNIQUE`, composite FK to PROMOTED CELL in the same cycle | R16 §3.3; R36 §13.4 | DL-040 (D1) |
| `research_execution_attempt`: `cycle_id NOT NULL`, nullable SPEC, purpose CHECKs, per-SPEC `attempt_no`, retry link, replay marker | R16 §3.4; R36 §13.1, §13.4 | DL-040 |
| `research_outcome`: composite FK `(attempt, spec)`, supersession on same SPEC, non-promotional vocabulary | R16 §3.5, §4 item 12 | DL-040 |
| `artifact_publication_slot`: key, full canonical request, state, fence | R18 §2.1, §3; R20 §3, §4.1, §11.2 | DL-034, DL-036 |
| `artifact_kind_contract`, `inferential_stage`, `stage_bearing`, incremental contract reference | R18 §13.1, §13.3 | DL-034 |
| `artifact_production_attempt`: separate PK, NOT NULL research-execution FK, `UNIQUE (key, fence)`, one current per slot | R18 §13.2; R36 §13.2 | DL-037, DL-040 |
| `artifact_generation`: immutable representation, one-FINALIZED index, adoption edge, completeness gate | R18 §4, §5, §13.2; R20 §2 | DL-034, DL-036 |
| `artifact_generation_transition`, `artifact_attempt_transition` state edges | R18 §13.2; R20 §11.1 | DL-034, DL-036 |
| `artifact_parent` with parent key and digest | R18 §2, §13.1; R36 §13.2 | DL-034, DL-040 |
| `artifact_conflict_incident`, `artifact_slot_event`, F5/F6 | R20 §3, §11.2 | DL-036 |
| `idempotency_record`, F1 precedence | R18 §8; R20 §4.1; R16 §4 item 4 | DL-034, DL-036 |
| F7 adoption and unique adoption edge | R20 §2, §11.1 | DL-036, DL-040 |
| Restore barrier relations, F9, quarantine-only policy | R20 §6, §15 | DL-036; journal authority DL-035, DL-042 (external) |
| Exclusion of journal tables and recoverability projection | R20 §13; R22-R1 | DL-035, DL-037, DL-041, DL-042 |
| Artifact bytes outside PG; locator is opaque | R18 §4; R20 §1 | DL-033, DL-038 |
| Public-metadata allow-list views and domains | R18 §13.4 | DL-034 |

## 14. Internal consistency review actually performed (paper review only)

Performed by reading this draft against its sources; **no SQL was parsed or run**:

- Every FK target has a matching `PRIMARY KEY` or `UNIQUE` on exactly the referenced column list (checked column by column; composite targets: `(cell_id, cycle_id, disposition)`, `(spec_id, cycle_id)`, `(research_attempt_id, cycle_id)`, `(research_attempt_id, spec_id)`, `(artifact_attempt_id, artifact_key)`, `(artifact_generation_id, artifact_key)`, `(artifact_generation_id, content_digest)`, `(artifact_generation_id, artifact_key, content_digest)`, `(incident_id, artifact_key)`, `(artifact_key, contract_version, stage_bearing, supports_incremental)` as declared).
- FK column types match referenced types (domains `rss.digest_bytes`, `uuid`).
- Partial-index predicates match the state machines: one `is_current` attempt per key, one `FINALIZED` generation per key, one adopter per source.
- No declarative constraint is presented as enforcing a history-dependent rule; those are assigned to the functions in §7 and flagged as non-declarative.
- No relation stores a journal event, journal head, checkpoint ledger, recovery epoch, recoverability projection, payload bytes, host name, path or access grant.
- `NOT RUN`: syntax check, `psql`, any server, any test, any performance claim.
