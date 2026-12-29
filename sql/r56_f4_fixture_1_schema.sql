-- R56 TEST-ONLY FIXTURE, generated verbatim from the pinned R50-C1 specification fences. NOT a rollout or migration.
-- Run only against a disposable cluster, as its bootstrap superuser, in its own session. Synthetic data only.
\set ON_ERROR_STOP on
-- ---- spec fence lines 387-427 ----
-- PROPOSED DRAFT — NOT EXECUTED — NOT APPROVED.
CREATE ROLE rss_owner             NOLOGIN;   -- owns objects; owns SECURITY DEFINER functions
CREATE ROLE rss_writer            NOLOGIN;   -- EXECUTE on controlled functions only
CREATE ROLE rss_reader            NOLOGIN;   -- SELECT on public views only (not an access grant)
CREATE ROLE rss_conflict_operator NOLOGIN;   -- P-14
CREATE ROLE rss_restore_operator  NOLOGIN;   -- P-14

-- BOOTSTRAP PREREQUISITE (DL-053; see section 7.4a). Run ONCE per applicable PostgreSQL cluster, by the bootstrap superuser,
-- only after rss_owner exists and before rss_owner creates any SECURITY DEFINER writer function whose function configuration
-- contains SET rss.writer_ctx = 'controlled'. Cluster-level parameter ACL (not database-local). Not repeated per function.
-- No ALTER SYSTEM, no WITH GRANT OPTION, nothing for PUBLIC or rss_writer.
-- (DL-053 GRANT omitted from this file; applied separately by the bootstrap superuser)

CREATE SCHEMA rss AUTHORIZATION rss_owner;
SET ROLE rss_owner;

-- SYNTACTIC token types only. None of them is a privacy sanitizer (see §2).
CREATE DOMAIN rss.opaque_ref    AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$');
CREATE DOMAIN rss.version_label AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._+-]{0,63}$');
CREATE DOMAIN rss.reason_code   AS text  CHECK (VALUE ~ '^[A-Z][A-Z0-9_]{2,63}$');
CREATE DOMAIN rss.digest_bytes  AS bytea CHECK (octet_length(VALUE) BETWEEN 16 AND 64);
CREATE DOMAIN rss.digest_alg_id AS text  CHECK (VALUE IN ('sha256'));            -- P-03

-- Database-GENERATED public reference (R37-R09). Fixed 4-letter prefix + 32 hex digits of a random UUID.
-- It carries no caller-supplied text, so it cannot contain a host, address or path.
CREATE DOMAIN rss.public_ref AS text CHECK (VALUE ~ '^INC-[0-9a-f]{32}$');
CREATE FUNCTION rss.new_public_incident_ref() RETURNS rss.public_ref LANGUAGE sql VOLATILE
  AS $$ SELECT ('INC-' || replace(gen_random_uuid()::text, '-', ''))::rss.public_ref $$;

-- Result of every controlled writer. Conflict outcomes are RETURNED (so the hold and its incident COMMIT);
-- only integrity violations and programming errors RAISE.
CREATE TYPE rss.op_result AS (
  result_code            text,
  artifact_attempt_id    uuid,
  artifact_generation_id uuid,
  fence_token            bigint,
  incident_id            uuid,
  detail_code            rss.reason_code          -- allow-listed explanation, never free text
);
-- ---- spec fence lines 433-451 ----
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
-- ---- spec fence lines 461-510 ----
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

CREATE TABLE rss.cycle_header_amendment (          -- audit of pre-freeze corrections; append-only
  cycle_id        uuid        NOT NULL REFERENCES rss.research_cycle (cycle_id),
  amendment_seq   integer     NOT NULL CHECK (amendment_seq >= 1),
  field_name      text        NOT NULL CHECK (field_name IN
     ('workflow_grammar_version','research_objective_id','discovery_period','data_contract_id','code_identity',
      'environment_identity','pre_cycle_history_digest','pre_cycle_history_alg','candidate_generation_rule_id',
      'candidate_generation_rule_version','promotion_rule_id','promotion_rule_version')),
  prior_value     jsonb       NOT NULL,
  new_value       jsonb       NOT NULL,
  reason_code     rss.reason_code NOT NULL,
  recorded_at     timestamptz NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (cycle_id, amendment_seq, field_name)
);

CREATE TABLE rss.cycle_transition (
  cycle_id             uuid              NOT NULL REFERENCES rss.research_cycle (cycle_id),
  transition_seq       integer           NOT NULL CHECK (transition_seq >= 1),
  from_state           text,
  to_state             text              NOT NULL CHECK (to_state IN ('OPEN','CONFIRMATORY','CLOSED','ABORTED')),
  alpha_allocation_ref rss.opaque_ref,
  reason_code          rss.reason_code,
  recorded_at          timestamptz       NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (cycle_id, transition_seq),
  CHECK ((transition_seq = 1) = (from_state IS NULL)),
  CHECK ((to_state = 'CONFIRMATORY') = (alpha_allocation_ref IS NOT NULL)),
  CHECK (to_state <> 'ABORTED' OR reason_code IS NOT NULL)
);
-- ---- spec fence lines 516-547 ----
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
CREATE INDEX candidate_cell_cycle_ix ON rss.candidate_cell (cycle_id);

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
-- ---- spec fence lines 555-633 ----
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
-- ---- spec fence lines 710-749 ----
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
CREATE INDEX artifact_slot_spec_ix ON rss.artifact_publication_slot (spec_id) WHERE spec_id IS NOT NULL;

CREATE TABLE rss.artifact_slot_parent (          -- immutable; written with the slot, in F1's transaction
  artifact_key          rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  parent_ordinal        integer          NOT NULL CHECK (parent_ordinal >= 1),
  parent_role           rss.opaque_ref   NOT NULL,
  parent_artifact_key   rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  parent_content_digest rss.digest_bytes NOT NULL,
  PRIMARY KEY (artifact_key, parent_ordinal),
  UNIQUE (artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest),
  UNIQUE (artifact_key, parent_role, parent_artifact_key, parent_content_digest),
  CHECK (parent_artifact_key <> artifact_key)
);
-- ---- spec fence lines 759-806 ----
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
-- added by ALTER after artifact_generation exists (the two tables reference each other; see §10):
--   ALTER TABLE rss.artifact_production_attempt ADD FOREIGN KEY (replacement_target_generation_id, artifact_key)
--     REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key);     -- target is in the same slot
CREATE UNIQUE INDEX artifact_attempt_one_current_ux ON rss.artifact_production_attempt (artifact_key) WHERE is_current;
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
-- ---- spec fence lines 819-862 ----
CREATE TABLE rss.artifact_generation (
  artifact_generation_id             uuid              PRIMARY KEY DEFAULT uuidv7(),
  artifact_key                       rss.digest_bytes  NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  artifact_attempt_id                uuid              NOT NULL,
  content_digest                     rss.digest_bytes  NOT NULL,
  content_digest_alg                 rss.digest_alg_id NOT NULL,
  byte_length                        bigint            NOT NULL CHECK (byte_length >= 0),
  format_contract_id                 rss.opaque_ref    NOT NULL,
  format_contract_version            rss.version_label NOT NULL,
  payload_locator_ref                rss.opaque_ref    NOT NULL,
  payload_storage_generation         rss.opaque_ref    NOT NULL,
  completeness_class                 text              NOT NULL CHECK (completeness_class IN ('FULL','INCREMENTAL_SEGMENT','COMPOSED','PARTIAL')),
  scope_interval                     tstzrange,
  declared_parent_count              integer           NOT NULL CHECK (declared_parent_count >= 0),
  seam_policy_version                rss.version_label,
  seam_reconciliation_result         text              CHECK (seam_reconciliation_result IN ('RECONCILED','MISMATCH','UNRESOLVED')),
  adopted_payload_from_generation_id uuid,
  recovers_generation_id             uuid,                              -- recovery predecessor; shape provisional (P-17)
  verified_at                        timestamptz       NOT NULL,
  generation_state                   text              NOT NULL DEFAULT 'DRAFT'
                                       CHECK (generation_state IN ('DRAFT','FINALIZED','SUPERSEDED','INVALIDATED','QUARANTINED')),
  created_at                         timestamptz       NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_attempt_id),
  UNIQUE (artifact_generation_id, artifact_key),
  UNIQUE (artifact_generation_id, content_digest),
  UNIQUE (artifact_generation_id, artifact_key, content_digest),
  FOREIGN KEY (artifact_attempt_id, artifact_key) REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key),
  FOREIGN KEY (adopted_payload_from_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),   -- same slot
  FOREIGN KEY (recovers_generation_id, artifact_key)             REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),   -- same slot
  CHECK (adopted_payload_from_generation_id IS DISTINCT FROM artifact_generation_id),
  CHECK (recovers_generation_id             IS DISTINCT FROM artifact_generation_id),
  CHECK ((completeness_class = 'COMPOSED') = (seam_policy_version IS NOT NULL AND seam_reconciliation_result IS NOT NULL)),
  CHECK (completeness_class = 'COMPOSED' OR (seam_policy_version IS NULL AND seam_reconciliation_result IS NULL)),
  CHECK (generation_state <> 'FINALIZED'
         OR (completeness_class <> 'PARTIAL' AND (completeness_class <> 'COMPOSED' OR seam_reconciliation_result IS NOT DISTINCT FROM 'RECONCILED')))   -- R40-N01: NULL-safe; a NULL result is FALSE here, not NULL
);
CREATE UNIQUE INDEX artifact_generation_one_finalized_ux ON rss.artifact_generation (artifact_key) WHERE generation_state = 'FINALIZED';
CREATE UNIQUE INDEX artifact_generation_payload_owner_ux
  ON rss.artifact_generation (payload_locator_ref, payload_storage_generation) WHERE adopted_payload_from_generation_id IS NULL;
CREATE INDEX artifact_generation_key_state_ix ON rss.artifact_generation (artifact_key, generation_state);
CREATE INDEX artifact_generation_adopted_ix   ON rss.artifact_generation (adopted_payload_from_generation_id) WHERE adopted_payload_from_generation_id IS NOT NULL;
CREATE INDEX artifact_generation_recovers_ix  ON rss.artifact_generation (recovers_generation_id)            WHERE recovers_generation_id IS NOT NULL;
-- ---- spec fence lines 642-698 ----
CREATE TABLE rss.research_outcome (
  outcome_id                  uuid              PRIMARY KEY DEFAULT uuidv7(),
  research_attempt_id         uuid              NOT NULL,
  spec_id                     rss.digest_bytes  NOT NULL,
  outcome_type                rss.opaque_ref    NOT NULL,
  outcome_status              text              NOT NULL CHECK (outcome_status IN ('VALID','INVALID','INCONCLUSIVE','FAILED')),   -- P-07
  inferential_stage           rss.opaque_ref,                         -- stage this outcome is evidence for; NULL = not stage-specific (P-27)
  result_values               jsonb             NOT NULL CHECK (jsonb_typeof(result_values) = 'object'),
  uncertainty_summary         jsonb             CHECK (uncertainty_summary IS NULL OR jsonb_typeof(uncertainty_summary) = 'object'),
  units_contract_version      rss.version_label NOT NULL,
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
  UNIQUE (supersedes_outcome_id),
  FOREIGN KEY (research_attempt_id, spec_id) REFERENCES rss.research_execution_attempt (research_attempt_id, spec_id),
  FOREIGN KEY (supersedes_outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id)
);
CREATE INDEX research_outcome_attempt_ix ON rss.research_outcome (research_attempt_id);

-- Evidence rows are written ONLY by record_outcome (§7.11 R6) in the outcome's own transaction.
CREATE TABLE rss.outcome_evidence (
  outcome_id              uuid             NOT NULL REFERENCES rss.research_outcome (outcome_id),
  evidence_ordinal        integer          NOT NULL CHECK (evidence_ordinal >= 1),
  evidence_role           rss.opaque_ref   NOT NULL,
  artifact_generation_id  uuid             NOT NULL,
  artifact_key            rss.digest_bytes NOT NULL,
  artifact_content_digest rss.digest_bytes NOT NULL,            -- immutable digest snapshot, verified by FK
  spec_binding            text             NOT NULL CHECK (spec_binding IN ('SPEC_BOUND','SPEC_NOT_APPLICABLE')),
  spec_id                 rss.digest_bytes,                     -- the outcome's SPEC when the evidence kind is SPEC-bound
  PRIMARY KEY (outcome_id, evidence_ordinal),
  CHECK ((spec_binding = 'SPEC_BOUND') = (spec_id IS NOT NULL)),
  FOREIGN KEY (artifact_generation_id, artifact_key, artifact_content_digest)
    REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key, content_digest),
  FOREIGN KEY (outcome_id, spec_id) REFERENCES rss.research_outcome (outcome_id, spec_id),      -- skipped when spec_id IS NULL
  FOREIGN KEY (artifact_key, spec_binding) REFERENCES rss.artifact_publication_slot (artifact_key, spec_binding),
  FOREIGN KEY (artifact_key, spec_id)      REFERENCES rss.artifact_publication_slot (artifact_key, spec_id)   -- skipped when spec_id IS NULL
);
CREATE INDEX outcome_evidence_generation_ix ON rss.outcome_evidence (artifact_generation_id);

CREATE TABLE rss.outcome_review (
  outcome_id    uuid           NOT NULL REFERENCES rss.research_outcome (outcome_id),
  review_seq    integer        NOT NULL CHECK (review_seq >= 1),
  review_state  text           NOT NULL CHECK (review_state IN ('ACCEPTED','REJECTED','CHANGES_REQUESTED')),
  reviewer_ref  rss.opaque_ref NOT NULL,
  reason_code   rss.reason_code,
  recorded_at   timestamptz    NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (outcome_id, review_seq)
);
-- ---- spec fence lines 872-907 ----
CREATE TABLE rss.artifact_conflict_incident (
  incident_id               uuid             PRIMARY KEY DEFAULT uuidv7(),
  public_incident_ref       rss.public_ref   NOT NULL UNIQUE DEFAULT rss.new_public_incident_ref(),
  artifact_key              rss.digest_bytes NOT NULL REFERENCES rss.artifact_publication_slot (artifact_key),
  reason_code               rss.reason_code  NOT NULL CHECK (reason_code IN ('IDENTITY_CONFLICT','CONTENT_DIGEST_MISMATCH')),   -- P-12
  observed_generation_id    uuid,
  reference_generation_id   uuid,
  private_evidence_ref      rss.opaque_ref,                           -- PRIVATE; never exposed by any public view
  opened_at                 timestamptz      NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (incident_id, artifact_key),
  CHECK (reason_code <> 'CONTENT_DIGEST_MISMATCH' OR (observed_generation_id IS NOT NULL AND reference_generation_id IS NOT NULL)),
  FOREIGN KEY (observed_generation_id,  artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (reference_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key)
);

CREATE TABLE rss.artifact_slot_event (
  slot_event_id            uuid             PRIMARY KEY DEFAULT uuidv7(),
  artifact_key             rss.digest_bytes NOT NULL,
  event_seq                integer          NOT NULL CHECK (event_seq >= 1),
  event_kind               text             NOT NULL CHECK (event_kind IN ('CONFLICT_HOLD_ENTERED','CONFLICT_HOLD_RELEASED')),
  incident_id              uuid             NOT NULL,
  resolution_reason_code   rss.reason_code,
  resolution_disposition   text             CHECK (resolution_disposition IN ('IDENTITY_DEFECT_CORRECTED_NEW_KEY','NONDETERMINISM_RESOLVED','DOCUMENTED_EXCEPTION')),   -- P-12
  authority_ref            rss.opaque_ref,
  actor_ref                rss.opaque_ref,
  recorded_at              timestamptz      NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (artifact_key, event_seq),
  UNIQUE (incident_id, event_kind),
  FOREIGN KEY (incident_id, artifact_key) REFERENCES rss.artifact_conflict_incident (incident_id, artifact_key),
  CHECK ((event_kind = 'CONFLICT_HOLD_RELEASED') =
         (resolution_reason_code IS NOT NULL AND resolution_disposition IS NOT NULL AND authority_ref IS NOT NULL AND actor_ref IS NOT NULL)),
  CHECK (event_kind = 'CONFLICT_HOLD_RELEASED'
         OR (resolution_reason_code IS NULL AND resolution_disposition IS NULL AND authority_ref IS NULL AND actor_ref IS NULL))
);
-- ---- spec fence lines 915-959 ----
CREATE TABLE rss.artifact_generation_transition (
  artifact_generation_id  uuid             NOT NULL,
  artifact_key            rss.digest_bytes NOT NULL,
  transition_seq          integer          NOT NULL CHECK (transition_seq >= 1),
  from_state              text,
  to_state                text             NOT NULL CHECK (to_state IN ('DRAFT','FINALIZED','SUPERSEDED','INVALIDATED','QUARANTINED')),
  reason_code             rss.reason_code,
  evidence_ref            rss.opaque_ref,
  successor_generation_id uuid,
  incident_id             uuid,
  restore_operation_id    uuid,
  recorded_at             timestamptz      NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (artifact_generation_id, transition_seq),
  FOREIGN KEY (artifact_generation_id, artifact_key)  REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (successor_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (incident_id, artifact_key) REFERENCES rss.artifact_conflict_incident (incident_id, artifact_key),
  CHECK ((transition_seq = 1) = (from_state IS NULL)),
  CHECK ((to_state = 'SUPERSEDED') = (successor_generation_id IS NOT NULL)),
  CHECK (successor_generation_id IS DISTINCT FROM artifact_generation_id),
  CHECK (to_state NOT IN ('INVALIDATED','QUARANTINED','SUPERSEDED') OR reason_code IS NOT NULL)
);
CREATE INDEX artifact_generation_transition_hist_ix
  ON rss.artifact_generation_transition (artifact_generation_id, to_state) WHERE to_state IN ('FINALIZED','QUARANTINED');
CREATE INDEX artifact_generation_transition_succ_ix
  ON rss.artifact_generation_transition (successor_generation_id) WHERE successor_generation_id IS NOT NULL;

CREATE TABLE rss.artifact_parent (               -- resolved concrete parents of one generation
  child_generation_id    uuid             NOT NULL,
  artifact_key           rss.digest_bytes NOT NULL,
  parent_ordinal         integer          NOT NULL CHECK (parent_ordinal >= 1),
  parent_role            rss.opaque_ref   NOT NULL,
  parent_generation_id   uuid             NOT NULL,
  parent_artifact_key    rss.digest_bytes NOT NULL,
  parent_content_digest  rss.digest_bytes NOT NULL,
  PRIMARY KEY (child_generation_id, parent_ordinal),
  CHECK (parent_generation_id <> child_generation_id),
  FOREIGN KEY (child_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key),
  FOREIGN KEY (artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest)
    REFERENCES rss.artifact_slot_parent (artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest),
  FOREIGN KEY (parent_generation_id, parent_artifact_key, parent_content_digest)
    REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key, content_digest)
);
CREATE INDEX artifact_parent_parent_ix ON rss.artifact_parent (parent_generation_id);
-- ---- spec fence lines 965-998 ----
CREATE TABLE rss.restore_barrier (
  restore_operation_id     uuid           PRIMARY KEY DEFAULT uuidv7(),
  external_checkpoint_ref  rss.opaque_ref NOT NULL,       -- opaque audit reference handed in by the external selector
  external_selection_ref   rss.opaque_ref NOT NULL,       -- opaque audit reference; neither is ever read to choose a checkpoint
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
  orphan_object_ref       rss.opaque_ref,
  outcome                 text           NOT NULL CHECK (outcome IN ('MATCH','MISSING','LENGTH_MISMATCH','DIGEST_MISMATCH','ORPHAN_OBJECT')),
  recorded_at             timestamptz    NOT NULL DEFAULT clock_timestamp(),
  UNIQUE (restore_operation_id, artifact_generation_id),
  UNIQUE (restore_operation_id, orphan_object_ref),
  CHECK ((artifact_generation_id IS NULL) = (orphan_object_ref IS NOT NULL)),
  CHECK ((outcome = 'ORPHAN_OBJECT') = (orphan_object_ref IS NOT NULL))
);

ALTER TABLE rss.artifact_generation_transition
  ADD FOREIGN KEY (restore_operation_id) REFERENCES rss.restore_barrier (restore_operation_id);
-- ---- spec fence lines 1008-1080 ----
CREATE TABLE rss.idempotency_record (
  idempotency_scope              text             NOT NULL CHECK (idempotency_scope IN
      ('CYCLE_CREATE','CELL_CREATE','SPEC_CREATE','RESEARCH_ATTEMPT_CREATE','OUTCOME_CREATE',
       'ARTIFACT_RESERVE','ARTIFACT_REPLACE_RESERVE')),   -- P-13; ARTIFACT_REPLACE_RESERVE is P-33 (distinct scope: a replacement key can never alias an ordinary key)
  idempotency_key                rss.opaque_ref   NOT NULL,
  request_alg                    rss.digest_alg_id NOT NULL,
  request_digest                 rss.digest_bytes NOT NULL,
  canonical_request              bytea            NOT NULL,   -- scope-defined: the artifact request for ARTIFACT_RESERVE; the replacement-operation request (ROR, replace-op-v1, §7.5R) for ARTIFACT_REPLACE_RESERVE
  -- result references (exactly the columns of the scope are non-NULL; see CHECK):
  cycle_id                       uuid             REFERENCES rss.research_cycle (cycle_id),
  cell_id                        uuid             REFERENCES rss.candidate_cell (cell_id),
  spec_id                        rss.digest_bytes REFERENCES rss.research_spec (spec_id),
  research_attempt_id            uuid             REFERENCES rss.research_execution_attempt (research_attempt_id),
  outcome_id                     uuid             REFERENCES rss.research_outcome (outcome_id),
  artifact_key                   rss.digest_bytes REFERENCES rss.artifact_publication_slot (artifact_key),
  requesting_research_attempt_id uuid             REFERENCES rss.research_execution_attempt (research_attempt_id),
  artifact_result_kind           text             CHECK (artifact_result_kind IN ('NEW_ATTEMPT','ATTACHED_ACTIVE_ATTEMPT','REUSED_FINALIZED_GENERATION',
                                  'NEW_REPLACEMENT_ATTEMPT','ATTACHED_REPLACEMENT_ATTEMPT')),
  artifact_attempt_id            uuid,
  artifact_generation_id         uuid,
  -- Replacement-operation intent (R40, R39-R01). Non-NULL (all four) only in scope ARTIFACT_REPLACE_RESERVE, otherwise all four NULL.
  -- The slot's own canonical request is NOT copied into this row (the slot holds it; artifact_key references the slot).
  replacement_target_generation_id uuid,
  replacement_reason             rss.reason_code,
  replacement_authority_ref      rss.opaque_ref,   -- opaque audit reference; not proof of authorization
  replacement_actor_ref          rss.opaque_ref,
  recorded_at                    timestamptz      NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (idempotency_scope, idempotency_key),
  CHECK (request_digest = sha256(canonical_request)),
  CHECK (idempotency_scope <> 'CYCLE_CREATE' OR
         (cycle_id IS NOT NULL AND num_nonnulls(cell_id, spec_id, research_attempt_id, outcome_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'CELL_CREATE' OR
         (cell_id IS NOT NULL AND num_nonnulls(cycle_id, spec_id, research_attempt_id, outcome_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'SPEC_CREATE' OR
         (spec_id IS NOT NULL AND num_nonnulls(cycle_id, cell_id, research_attempt_id, outcome_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'RESEARCH_ATTEMPT_CREATE' OR
         (research_attempt_id IS NOT NULL AND num_nonnulls(cycle_id, cell_id, spec_id, outcome_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'OUTCOME_CREATE' OR
         (outcome_id IS NOT NULL AND num_nonnulls(cycle_id, cell_id, spec_id, research_attempt_id, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id, artifact_generation_id) = 0)),
  CHECK (idempotency_scope <> 'ARTIFACT_RESERVE' OR
         (artifact_key IS NOT NULL AND requesting_research_attempt_id IS NOT NULL AND artifact_result_kind IS NOT NULL
          AND num_nonnulls(cycle_id, cell_id, spec_id, research_attempt_id, outcome_id) = 0
          AND ((artifact_result_kind IN ('NEW_ATTEMPT','ATTACHED_ACTIVE_ATTEMPT')
                 AND artifact_attempt_id IS NOT NULL AND artifact_generation_id IS NULL)
            OR (artifact_result_kind = 'REUSED_FINALIZED_GENERATION'
                 AND artifact_generation_id IS NOT NULL AND artifact_attempt_id IS NULL)))),
  CHECK (idempotency_scope <> 'ARTIFACT_REPLACE_RESERVE' OR       -- exact shape of the replacement scope; three-valued logic made explicit (R39-R02)
         (artifact_key IS NOT NULL AND requesting_research_attempt_id IS NOT NULL
          AND artifact_result_kind IS NOT NULL                     -- a NULL kind must evaluate FALSE: a CHECK that evaluates NULL PASSES
          AND COALESCE(artifact_result_kind IN ('NEW_REPLACEMENT_ATTEMPT','ATTACHED_REPLACEMENT_ATTEMPT'), false)
          AND artifact_attempt_id IS NOT NULL AND artifact_generation_id IS NULL
          AND num_nonnulls(cycle_id, cell_id, spec_id, research_attempt_id, outcome_id) = 0
          AND num_nonnulls(replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref) = 4)),
  CHECK (idempotency_scope = 'ARTIFACT_REPLACE_RESERVE' OR        -- no other scope may carry replacement intent
         num_nonnulls(replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref) = 0),
  CHECK (idempotency_scope = 'ARTIFACT_REPLACE_RESERVE' OR artifact_result_kind IS NULL
         OR COALESCE(artifact_result_kind IN ('NEW_ATTEMPT','ATTACHED_ACTIVE_ATTEMPT','REUSED_FINALIZED_GENERATION'), false)),
  FOREIGN KEY (artifact_attempt_id,    artifact_key) REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key),
  -- R40 (R39-R01): a replacement row can exist ONLY if the attempt it names carries exactly the same four immutable intent values.
  -- MATCH SIMPLE: skipped whenever any referencing column is NULL, i.e. for every non-replacement scope; the CHECK above forces all four NOT NULL
  -- in the replacement scope, so the FK is always enforced there.
  FOREIGN KEY (artifact_attempt_id, artifact_key, replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref)
    REFERENCES rss.artifact_production_attempt (artifact_attempt_id, artifact_key, replacement_target_generation_id, replacement_reason, replacement_authority_ref, replacement_actor_ref),
  FOREIGN KEY (artifact_generation_id, artifact_key) REFERENCES rss.artifact_generation (artifact_generation_id, artifact_key)
);
CREATE INDEX idempotency_artifact_ix ON rss.idempotency_record (artifact_key) WHERE artifact_key IS NOT NULL;
-- ---- spec fence lines 1163-1305 ----
-- (a) Append-only / immutable.
CREATE FUNCTION rss.deny_mutation() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'rss: % on %.% is not permitted (append-only)', TG_OP, TG_TABLE_SCHEMA, TG_TABLE_NAME
    USING ERRCODE = 'integrity_constraint_violation';
END $$;

-- (b) Allowed state edges: the ONLY place edges are written down (R18 §13.2 preserved; no edge added or removed).
CREATE FUNCTION rss.edge_allowed(p_family text, p_from text, p_to text) RETURNS boolean
LANGUAGE sql IMMUTABLE AS $$
  SELECT EXISTS (
    SELECT 1 FROM (VALUES
      ('cycle',    NULL,'OPEN'), ('cycle','OPEN','CONFIRMATORY'), ('cycle','OPEN','CLOSED'),
      ('cycle','CONFIRMATORY','CLOSED'), ('cycle','OPEN','ABORTED'), ('cycle','CONFIRMATORY','ABORTED'),
      ('attempt',  NULL,'CREATED'), ('attempt','CREATED','RUNNING'), ('attempt','RUNNING','SUCCEEDED'),
      ('attempt','CREATED','FAILED'), ('attempt','CREATED','ABORTED'),
      ('attempt','RUNNING','FAILED'), ('attempt','RUNNING','ABORTED'),
      ('generation',NULL,'DRAFT'), ('generation','DRAFT','FINALIZED'), ('generation','DRAFT','QUARANTINED'),
      ('generation','DRAFT','INVALIDATED'), ('generation','FINALIZED','SUPERSEDED'),
      ('generation','FINALIZED','INVALIDATED'), ('generation','FINALIZED','QUARANTINED')
    ) AS e(fam, f, t)
    WHERE e.fam = p_family AND e.f IS NOT DISTINCT FROM p_from AND e.t = p_to)
$$;

-- (c) Transition-chain guard. BEFORE INSERT, row level, on each history table.
--     TG_ARGV[0] = family ('cycle'|'attempt'|'generation'); TG_ARGV[1] = parent-id column name.
--     Concurrent inserts for one parent are serialized by the (parent, transition_seq) primary key (the loser
--     gets unique_violation, which is retryable); no advisory lock is used.
CREATE FUNCTION rss.guard_transition_chain() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE
  v_family text := TG_ARGV[0];
  v_idcol  text := TG_ARGV[1];
  v_parent uuid := (to_jsonb(NEW) ->> TG_ARGV[1])::uuid;
  v_seq    int;
  v_state  text;
BEGIN
  EXECUTE format('SELECT transition_seq, to_state FROM %s WHERE %I = $1 ORDER BY transition_seq DESC LIMIT 1',
                 TG_RELID::regclass, v_idcol) INTO v_seq, v_state USING v_parent;
  IF NEW.transition_seq IS DISTINCT FROM COALESCE(v_seq, 0) + 1
     OR NEW.from_state  IS DISTINCT FROM v_state
     OR NOT rss.edge_allowed(v_family, v_state, NEW.to_state) THEN
    RAISE EXCEPTION 'rss: illegal % transition % -> % (seq %)', v_family, v_state, NEW.to_state, NEW.transition_seq
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NEW;
END $$;

-- (d) Projection guard. BEFORE UPDATE on the three guarded-projection tables.
--     Only the controlled functions (which carry SET rss.writer_ctx = 'controlled') may update; no role has table DML.
CREATE FUNCTION rss.guard_projection() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF current_setting('rss.writer_ctx', true) IS DISTINCT FROM 'controlled' THEN
    RAISE EXCEPTION 'rss: direct update of % is not permitted', TG_TABLE_NAME USING ERRCODE = 'insufficient_privilege';
  END IF;
  IF TG_TABLE_NAME = 'artifact_publication_slot' THEN
    IF (to_jsonb(NEW) - 'slot_state' - 'current_fence') <> (to_jsonb(OLD) - 'slot_state' - 'current_fence')
       OR NEW.current_fence < OLD.current_fence THEN
      RAISE EXCEPTION 'rss: slot identity is immutable' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  ELSIF TG_TABLE_NAME = 'artifact_production_attempt' THEN
    IF (to_jsonb(NEW) - 'is_current') <> (to_jsonb(OLD) - 'is_current') OR (NEW.is_current AND NOT OLD.is_current) THEN
      RAISE EXCEPTION 'rss: attempt row is immutable except is_current true->false' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  ELSIF TG_TABLE_NAME = 'artifact_generation' THEN
    IF (to_jsonb(NEW) - 'generation_state') <> (to_jsonb(OLD) - 'generation_state') THEN
      RAISE EXCEPTION 'rss: generation row is immutable except generation_state' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  END IF;
  RETURN NEW;
END $$;

-- (e) Deferred projection == history. Attached as DEFERRABLE INITIALLY DEFERRED constraint triggers (7.3).
--     TG_ARGV: [0]=history table, [1]=parent table, [2]=id column, [3]=projection column (NULL for is_current rule).
CREATE FUNCTION rss.check_generation_projection() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE v_hist text; v_proj text;
BEGIN
  -- Both attachment tables (artifact_generation, artifact_generation_transition) have a typed column
  -- artifact_generation_id, so the typed NEW field is used directly (no jsonb round trip).
  SELECT to_state INTO v_hist FROM rss.artifact_generation_transition
   WHERE artifact_generation_id = NEW.artifact_generation_id ORDER BY transition_seq DESC LIMIT 1;
  SELECT generation_state INTO v_proj FROM rss.artifact_generation WHERE artifact_generation_id = NEW.artifact_generation_id;
  IF v_hist IS DISTINCT FROM v_proj THEN
    RAISE EXCEPTION 'rss: generation projection % differs from history %', v_proj, v_hist USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NULL;
END $$;

CREATE FUNCTION rss.check_attempt_current_flag() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE v_hist text; v_cur boolean;
BEGIN
  -- artifact_production_attempt and artifact_attempt_transition both have a typed artifact_attempt_id.
  SELECT to_state INTO v_hist FROM rss.artifact_attempt_transition WHERE artifact_attempt_id = NEW.artifact_attempt_id ORDER BY transition_seq DESC LIMIT 1;
  SELECT is_current INTO v_cur FROM rss.artifact_production_attempt WHERE artifact_attempt_id = NEW.artifact_attempt_id;
  IF v_cur IS DISTINCT FROM (v_hist IN ('CREATED','RUNNING')) THEN       -- is_current <=> latest state in {CREATED, RUNNING}
    RAISE EXCEPTION 'rss: is_current disagrees with attempt history' USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NULL;
END $$;

-- R38-R03: the R38 initializer decode(to_jsonb(NEW)->>'artifact_key','hex') is REMOVED. The typed NEW.artifact_key is used
-- directly. Both attachment tables (artifact_slot_event, artifact_publication_slot) carry a typed column artifact_key,
-- so one function serves both triggers and no per-table argument contract is needed.
CREATE FUNCTION rss.check_slot_state() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE v_kind text; v_proj text;
BEGIN
  SELECT event_kind INTO v_kind FROM rss.artifact_slot_event WHERE artifact_key = NEW.artifact_key ORDER BY event_seq DESC LIMIT 1;
  SELECT slot_state INTO v_proj FROM rss.artifact_publication_slot WHERE artifact_key = NEW.artifact_key;
  IF v_proj IS DISTINCT FROM (CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END) THEN   -- R56 declared substitution (parentheses added)
    RAISE EXCEPTION 'rss: slot_state disagrees with slot event history' USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NULL;
END $$;

-- (f) Cycle header guard (R37-R07). BEFORE UPDATE on research_cycle.
CREATE FUNCTION rss.guard_cycle_header() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF OLD.header_frozen_at IS NOT NULL THEN
    RAISE EXCEPTION 'rss: cycle header is frozen' USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF current_setting('rss.writer_ctx', true) IS DISTINCT FROM 'controlled'
     OR NEW.cycle_id <> OLD.cycle_id OR NEW.created_at <> OLD.created_at THEN
    RAISE EXCEPTION 'rss: direct update of research_cycle is not permitted' USING ERRCODE = 'insufficient_privilege';
  END IF;
  RETURN NEW;                       -- header columns may change pre-freeze (audited by amend_cycle_header); header_frozen_at NULL -> value allowed
END $$;

-- (g) First candidate evaluation freezes the header in the SAME transaction (BEFORE INSERT on cell_disposition).
CREATE FUNCTION rss.freeze_cycle_on_first_disposition() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  PERFORM 1 FROM rss.research_cycle WHERE cycle_id = NEW.cycle_id FOR UPDATE;
  UPDATE rss.research_cycle SET header_frozen_at = clock_timestamp()
   WHERE cycle_id = NEW.cycle_id AND header_frozen_at IS NULL;      -- runs under the caller's controlled context
  RETURN NEW;
END $$;

-- (h) Restore gate is a function over audit rows, never a stored flag.
CREATE FUNCTION rss.barrier_open() RETURNS boolean LANGUAGE sql STABLE AS $$
  SELECT EXISTS (SELECT 1 FROM rss.restore_barrier b
                 WHERE NOT EXISTS (SELECT 1 FROM rss.restore_barrier_event e
                                   WHERE e.restore_operation_id = b.restore_operation_id AND e.event_kind = 'RECONCILIATION_CLOSED'))
$$;
-- ---- spec fence lines 1324-1377 ----
-- 1. Immutable and append-only relations: BEFORE UPDATE OR DELETE (row) and BEFORE TRUNCATE (statement).
DO $$ DECLARE t text; BEGIN
  FOREACH t IN ARRAY ARRAY[
    'cycle_header_amendment','candidate_cell','cell_disposition','research_spec','research_execution_attempt',
    'research_outcome','outcome_evidence','outcome_review','artifact_kind_contract','artifact_slot_parent',
    'artifact_parent','artifact_conflict_incident','restore_barrier','restore_reconciliation_item','idempotency_record',
    'cycle_transition','research_attempt_transition','artifact_attempt_transition','artifact_generation_transition',
    'artifact_slot_event','restore_barrier_event']
  LOOP
    EXECUTE format('CREATE TRIGGER %I BEFORE UPDATE OR DELETE ON rss.%I FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation()', t||'_immut_row', t);
    EXECUTE format('CREATE TRIGGER %I BEFORE TRUNCATE ON rss.%I FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation()', t||'_immut_trunc', t);
  END LOOP;
END $$;

-- 2. Transition-chain guards: BEFORE INSERT, row level.
CREATE TRIGGER cycle_transition_chain      BEFORE INSERT ON rss.cycle_transition             FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('cycle','cycle_id');
CREATE TRIGGER research_attempt_chain      BEFORE INSERT ON rss.research_attempt_transition  FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('attempt','research_attempt_id');
CREATE TRIGGER artifact_attempt_chain      BEFORE INSERT ON rss.artifact_attempt_transition  FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('attempt','artifact_attempt_id');
CREATE TRIGGER artifact_generation_chain   BEFORE INSERT ON rss.artifact_generation_transition FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('generation','artifact_generation_id');

-- 3. Projection guards: BEFORE UPDATE (row); DELETE and TRUNCATE denied by deny_mutation attached as well.
CREATE TRIGGER slot_projection_guard       BEFORE UPDATE ON rss.artifact_publication_slot   FOR EACH ROW EXECUTE FUNCTION rss.guard_projection();
CREATE TRIGGER attempt_projection_guard    BEFORE UPDATE ON rss.artifact_production_attempt FOR EACH ROW EXECUTE FUNCTION rss.guard_projection();
CREATE TRIGGER generation_projection_guard BEFORE UPDATE ON rss.artifact_generation        FOR EACH ROW EXECUTE FUNCTION rss.guard_projection();
CREATE TRIGGER slot_no_delete       BEFORE DELETE ON rss.artifact_publication_slot   FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER attempt_no_delete    BEFORE DELETE ON rss.artifact_production_attempt FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER generation_no_delete BEFORE DELETE ON rss.artifact_generation        FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER slot_no_trunc        BEFORE TRUNCATE ON rss.artifact_publication_slot   FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER attempt_no_trunc     BEFORE TRUNCATE ON rss.artifact_production_attempt FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER generation_no_trunc  BEFORE TRUNCATE ON rss.artifact_generation        FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();

-- 4. Cycle header: BEFORE UPDATE guard; no delete/truncate; first-disposition freeze BEFORE INSERT.
CREATE TRIGGER cycle_header_guard   BEFORE UPDATE ON rss.research_cycle FOR EACH ROW EXECUTE FUNCTION rss.guard_cycle_header();
CREATE TRIGGER cycle_no_delete      BEFORE DELETE ON rss.research_cycle FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER cycle_no_trunc       BEFORE TRUNCATE ON rss.research_cycle FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();
CREATE TRIGGER disposition_freezes_cycle BEFORE INSERT ON rss.cell_disposition FOR EACH ROW EXECUTE FUNCTION rss.freeze_cycle_on_first_disposition();

-- 5. Deferred projection-equals-history checks: constraint triggers, DEFERRABLE INITIALLY DEFERRED, AFTER, row level.
--    Fired from BOTH the history table (AFTER INSERT) and the projection table (AFTER INSERT OR UPDATE),
--    so that a projection changed without history, or history without projection, both fail at COMMIT.
CREATE CONSTRAINT TRIGGER generation_hist_eq_proj  AFTER INSERT ON rss.artifact_generation_transition DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_generation_projection();
CREATE CONSTRAINT TRIGGER generation_proj_eq_hist  AFTER INSERT OR UPDATE ON rss.artifact_generation DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_generation_projection();
CREATE CONSTRAINT TRIGGER attempt_hist_eq_current  AFTER INSERT ON rss.artifact_attempt_transition DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_attempt_current_flag();
CREATE CONSTRAINT TRIGGER attempt_current_eq_hist  AFTER INSERT OR UPDATE ON rss.artifact_production_attempt DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_attempt_current_flag();
CREATE CONSTRAINT TRIGGER slot_event_eq_state      AFTER INSERT ON rss.artifact_slot_event DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_slot_state();
CREATE CONSTRAINT TRIGGER slot_state_eq_event      AFTER INSERT OR UPDATE ON rss.artifact_publication_slot DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_slot_state();

-- 6. Deferred completeness checks (CONTRACT ONLY — NOT IMPLEMENTED, IB-12). Names and timing fixed here; bodies not supplied:
--    slot_parent_count_complete        AFTER INSERT ON artifact_publication_slot / artifact_slot_parent   DEFERRED  count(slot_parent) = parent_count
--    generation_parents_complete       AFTER INSERT ON artifact_generation / artifact_parent               DEFERRED  one resolved parent per slot parent
--    supersession_successor_finalized  AFTER INSERT ON artifact_generation_transition (to_state='SUPERSEDED') DEFERRED  successor is FINALIZED and in the same slot at COMMIT
--    disposition_implies_frozen        AFTER INSERT ON cell_disposition                                    DEFERRED  cycle.header_frozen_at IS NOT NULL
