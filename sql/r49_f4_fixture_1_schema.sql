-- R49 TEST-ONLY FIXTURE, PART 1 (schema, tables, indexes, state-edge table). NOT a rollout, bootstrap or migration of the Research State Store.
-- Statements marked "[contract line N ...]" are copied programmatically from the R47-C2 design text (line numbers refer to
-- reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md). Nothing is invented.
-- Objects that F4 neither reads nor writes are omitted; the omissions are listed in the R49 report.
-- Run only against a disposable cluster, as its bootstrap superuser. Synthetic data only.
\set ON_ERROR_STOP on

CREATE ROLE rss_owner  NOLOGIN;      -- contract section 4 (only the two roles F4 involves)
CREATE ROLE rss_writer NOLOGIN;
CREATE SCHEMA rss AUTHORIZATION rss_owner;
SET ROLE rss_owner;






-- [contract line 348: domain]
CREATE DOMAIN rss.opaque_ref    AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$');
-- [contract line 349: domain]
CREATE DOMAIN rss.version_label AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._+-]{0,63}$');
-- [contract line 350: domain]
CREATE DOMAIN rss.reason_code   AS text  CHECK (VALUE ~ '^[A-Z][A-Z0-9_]{2,63}$');
-- [contract line 351: domain]
CREATE DOMAIN rss.digest_bytes  AS bytea CHECK (octet_length(VALUE) BETWEEN 16 AND 64);
-- [contract line 352: domain]
CREATE DOMAIN rss.digest_alg_id AS text  CHECK (VALUE IN ('sha256'));            -- P-03

-- [contract line 362: type]
CREATE TYPE rss.op_result AS (
  result_code            text,
  artifact_attempt_id    uuid,
  artifact_generation_id uuid,
  fence_token            bigint,
  incident_id            uuid,
  detail_code            rss.reason_code          -- allow-listed explanation, never free text
);

-- [contract line 377: table artifact_kind_contract]
CREATE TABLE rss.artifact_kind_contract (
  artifact_kind_id             rss.opaque_ref    NOT NULL,
  contract_version             rss.version_label NOT NULL,
  stage_bearing                boolean           NOT NULL,   -- R18 §13.1
  supports_incremental         boolean           NOT NULL,   -- R18 §13.3
  incremental_contract_version rss.version_label,
  incremental_contract_digest  rss.digest_bytes,
  incremental_digest_alg       rss.digest_alg_id,
  spec_binding                 text              NOT NULL CHECK (spec_binding IN ('SPEC_BOUND','SPEC_NOT_APPLICABLE')),   -- P-26b
  may_be_outcome_evidence      boolean           NOT NULL DEFAULT false,                                                -- P-27
  recorded_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (artifact_kind_id, contract_version),
  UNIQUE (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding),
  CHECK (supports_incremental = (incremental_contract_version IS NOT NULL)),
  CHECK (supports_incremental = (incremental_contract_digest  IS NOT NULL)),
  CHECK (supports_incremental = (incremental_digest_alg       IS NOT NULL))
);

-- [contract line 405: table research_cycle]
CREATE TABLE rss.research_cycle (
  cycle_id                          uuid              PRIMARY KEY DEFAULT uuidv7(),
  workflow_grammar_version          rss.version_label NOT NULL,
  research_objective_id             rss.opaque_ref    NOT NULL,
  discovery_period                  tstzrange         NOT NULL,
  data_contract_id                  rss.opaque_ref    NOT NULL,
  code_identity                     rss.opaque_ref    NOT NULL,
  environment_identity              rss.opaque_ref    NOT NULL,
  pre_cycle_history_digest          rss.digest_bytes  NOT NULL,
  pre_cycle_history_alg             rss.digest_alg_id NOT NULL,
  candidate_generation_rule_id      rss.opaque_ref    NOT NULL,
  candidate_generation_rule_version rss.version_label NOT NULL,
  promotion_rule_id                 rss.opaque_ref    NOT NULL,
  promotion_rule_version            rss.version_label NOT NULL,
  header_frozen_at                  timestamptz,                 -- NULL until the first candidate is evaluated; set once, never cleared
  created_at                        timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK (NOT isempty(discovery_period) AND NOT lower_inf(discovery_period) AND NOT upper_inf(discovery_period)
         AND lower_inc(discovery_period) AND NOT upper_inc(discovery_period)),
  UNIQUE (cycle_id, promotion_rule_id, promotion_rule_version)
);

-- [contract line 460: table candidate_cell]
CREATE TABLE rss.candidate_cell (
  cell_id                          uuid              PRIMARY KEY DEFAULT uuidv7(),
  cycle_id                         uuid              NOT NULL REFERENCES rss.research_cycle (cycle_id),
  coordinates                      jsonb             NOT NULL CHECK (jsonb_typeof(coordinates) = 'object'),
  coordinates_digest               rss.digest_bytes  NOT NULL,
  coordinates_digest_alg           rss.digest_alg_id NOT NULL,
  evidence_window_ref              rss.opaque_ref,
  generated_by_research_attempt_id uuid,
  created_at                       timestamptz       NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (cell_id, cycle_id),
  UNIQUE (cycle_id, coordinates_digest)
);

-- [contract line 474: table cell_disposition]
CREATE TABLE rss.cell_disposition (
  cell_id                          uuid              PRIMARY KEY,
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
  FOREIGN KEY (cycle_id, promotion_rule_id, promotion_rule_version)
    REFERENCES rss.research_cycle (cycle_id, promotion_rule_id, promotion_rule_version),
  UNIQUE (cell_id, cycle_id, disposition)
);

-- [contract line 499: table research_execution_attempt]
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

-- [contract line 539: table research_spec]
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

-- [contract line 654: table artifact_publication_slot]
CREATE TABLE rss.artifact_publication_slot (
  artifact_key                rss.digest_bytes  PRIMARY KEY,
  artifact_key_alg            rss.digest_alg_id NOT NULL,
  canonicalization_profile_id rss.opaque_ref    NOT NULL,
  identity_contract_version   rss.version_label NOT NULL,
  canonical_request           bytea             NOT NULL,
  artifact_kind_id            rss.opaque_ref    NOT NULL,
  kind_contract_version       rss.version_label NOT NULL,
  stage_bearing               boolean           NOT NULL,
  supports_incremental        boolean           NOT NULL,
  spec_binding                text              NOT NULL,
  inferential_stage           rss.opaque_ref,
  spec_id                     rss.digest_bytes  REFERENCES rss.research_spec (spec_id),
  parent_count                integer           NOT NULL CHECK (parent_count >= 0),
  slot_state                  text              NOT NULL DEFAULT 'OPEN' CHECK (slot_state IN ('OPEN','CONFLICT_HOLD')),
  current_fence               bigint            NOT NULL DEFAULT 0 CHECK (current_fence >= 0),
  created_at                  timestamptz       NOT NULL DEFAULT clock_timestamp(),
  CHECK (artifact_key = sha256(canonical_request)),                       -- alg is sha256-only (P-03)
  CHECK (stage_bearing = (inferential_stage IS NOT NULL)),
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),          -- SPEC-less only for kinds that declare it
  UNIQUE (artifact_key, spec_binding),
  UNIQUE (artifact_key, spec_id),
  FOREIGN KEY (artifact_kind_id, kind_contract_version, stage_bearing, supports_incremental, spec_binding)
    REFERENCES rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding)
);

-- [contract line 703: table artifact_production_attempt]
CREATE TABLE rss.artifact_production_attempt (
  artifact_attempt_id            uuid             PRIMARY KEY DEFAULT uuidv7(),
  artifact_key                   rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  research_attempt_id            uuid             NOT NULL REFERENCES rss.research_execution_attempt (research_attempt_id),
  spec_binding                   text             NOT NULL,
  spec_id                        rss.digest_bytes,
  fence_token                    bigint           NOT NULL CHECK (fence_token >= 1),
  is_current                     boolean          NOT NULL DEFAULT true,
  retry_of_artifact_attempt_id   uuid,
  -- Replacement intent (R38-R01/R38-R04). All four NULL for an ordinary attempt; all four non-NULL for an attempt
  -- created ONLY by F1R (§7.5R). Immutable. INITIAL PROFILE (DL-044): F1R is unavailable, so these four columns always stay NULL; retained as inert future-option DDL text (§1a). P-33 deferred.
  replacement_target_generation_id uuid,
  replacement_reason             rss.reason_code,
  replacement_authority_ref      rss.opaque_ref,
  replacement_actor_ref          rss.opaque_ref,
  created_at                     timestamptz      NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_attempt_id, artifact_key),
  UNIQUE (artifact_key, fence_token),
  UNIQUE (artifact_attempt_id, artifact_key, replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref),
                                                    -- R40: referenced by the idempotency FK that binds a replacement reservation row to the attempt's immutable intent (§6.7)
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),
  CHECK (num_nonnulls(replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref) IN (0, 4)),
  CHECK (retry_of_artifact_attempt_id IS DISTINCT FROM artifact_attempt_id),
  FOREIGN KEY (artifact_key, spec_binding) REFERENCES rss.artifact_publication_slot (artifact_key, spec_binding),   -- binding equals the slot's
  FOREIGN KEY (artifact_key, spec_id)      REFERENCES rss.artifact_publication_slot (artifact_key, spec_id),        -- skipped when NULL; equals the slot's SPEC
  FOREIGN KEY (research_attempt_id, spec_id) REFERENCES rss.research_execution_attempt (research_attempt_id, spec_id), -- skipped when NULL; execution has that SPEC
  FOREIGN KEY (retry_of_artifact_attempt_id, artifact_key)
    REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key)
);

-- [contract line 738: table artifact_attempt_transition]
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

-- [contract line 568: ALTER]
ALTER TABLE rss.research_execution_attempt
  ADD FOREIGN KEY (spec_id, cycle_id) REFERENCES rss.research_spec (spec_id, cycle_id);   -- MATCH SIMPLE: skipped when spec_id IS NULL

-- [contract line 570: ALTER]
ALTER TABLE rss.candidate_cell
  ADD FOREIGN KEY (generated_by_research_attempt_id, cycle_id)
      REFERENCES rss.research_execution_attempt (research_attempt_id, cycle_id);

-- [contract line 573: ALTER]
ALTER TABLE rss.cell_disposition
  ADD FOREIGN KEY (evaluated_by_research_attempt_id, cycle_id)
      REFERENCES rss.research_execution_attempt (research_attempt_id, cycle_id);

-- [contract line 472: index]
CREATE INDEX candidate_cell_cycle_ix ON rss.candidate_cell (cycle_id);

-- [contract line 524: index]
CREATE INDEX research_attempt_cycle_ix ON rss.research_execution_attempt (cycle_id);

-- [contract line 525: index]
CREATE INDEX research_attempt_spec_ix  ON rss.research_execution_attempt (spec_id) WHERE spec_id IS NOT NULL;

-- [contract line 679: index]
CREATE INDEX artifact_slot_spec_ix ON rss.artifact_publication_slot (spec_id) WHERE spec_id IS NOT NULL;

-- [contract line 735: index]
CREATE UNIQUE INDEX artifact_attempt_one_current_ux ON rss.artifact_production_attempt (artifact_key) WHERE is_current;

-- [contract line 736: index]
CREATE INDEX artifact_attempt_research_ix ON rss.artifact_production_attempt (research_attempt_id);
