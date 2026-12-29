-- R56 TEST-ONLY HELPERS. Written for this test; NOT contract text and NOT an implementation of any writer (F1 to F9).
-- Seeding runs as the cluster superuser (the privileged fixture owner) with plain INSERTs, so the contract's own
-- transition-chain guard and deferred checks still validate every seeded row. A slot in CONFLICT_HOLD is seeded together
-- with its incident and its CONFLICT_HOLD_ENTERED event, as the contract's slot-state check requires. Synthetic values only.
\set ON_ERROR_STOP on
CREATE SCHEMA r56t;

CREATE FUNCTION r56t.ensure_base() RETURNS uuid LANGUAGE plpgsql AS $$
DECLARE v_cycle uuid; v_ra uuid;
BEGIN
  INSERT INTO rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding)
  VALUES ('r56.kind', 'v1', false, false, 'SPEC_NOT_APPLICABLE') ON CONFLICT DO NOTHING;
  SELECT research_attempt_id INTO v_ra FROM rss.research_execution_attempt WHERE protocol_identity = 'r56-proto' LIMIT 1;
  IF v_ra IS NULL THEN
    INSERT INTO rss.research_cycle (workflow_grammar_version, research_objective_id, discovery_period, data_contract_id, code_identity,
        environment_identity, pre_cycle_history_digest, pre_cycle_history_alg, candidate_generation_rule_id,
        candidate_generation_rule_version, promotion_rule_id, promotion_rule_version)
    VALUES ('v1','r56-obj', tstzrange('2020-01-01','2020-02-01'), 'r56-dc', 'r56-code', 'r56-env',
        sha256('r56-pre'), 'sha256', 'r56-gen', 'v1', 'r56-promo', 'v1') RETURNING cycle_id INTO v_cycle;
    INSERT INTO rss.research_execution_attempt (cycle_id, purpose, protocol_identity, code_identity, environment_identity)
    VALUES (v_cycle, 'DISCOVERY_DIAGNOSTIC', 'r56-proto', 'r56-code', 'r56-env') RETURNING research_attempt_id INTO v_ra;
  END IF;
  RETURN v_ra;
END $$;

-- Seeds ONE slot (unless p_slot_key re-uses one) and ONE attempt whose history ends in p_state.
CREATE FUNCTION r56t.seed(p_state text, p_reason text DEFAULT NULL, p_slot_state text DEFAULT 'OPEN',
                          p_slot_fence bigint DEFAULT 1, p_att_fence bigint DEFAULT 1, p_slot_key bytea DEFAULT NULL)
RETURNS uuid LANGUAGE plpgsql AS $$
DECLARE v_ra uuid := r56t.ensure_base(); v_req bytea; v_key bytea := p_slot_key; v_att uuid := uuidv7(); v_inc uuid;
BEGIN
  IF v_key IS NULL THEN
    v_req := convert_to('r56-' || gen_random_uuid()::text, 'UTF8'); v_key := sha256(v_req);
    INSERT INTO rss.artifact_publication_slot (artifact_key, artifact_key_alg, canonicalization_profile_id, identity_contract_version,
        canonical_request, artifact_kind_id, kind_contract_version, stage_bearing, supports_incremental, spec_binding,
        parent_count, slot_state, current_fence)
    VALUES (v_key, 'sha256', 'r56-canon', 'v1', v_req, 'r56.kind', 'v1', false, false, 'SPEC_NOT_APPLICABLE', 0, p_slot_state, p_slot_fence);
    IF p_slot_state = 'CONFLICT_HOLD' THEN
      INSERT INTO rss.artifact_conflict_incident (artifact_key, reason_code) VALUES (v_key, 'IDENTITY_CONFLICT') RETURNING incident_id INTO v_inc;
      INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id) VALUES (v_key, 1, 'CONFLICT_HOLD_ENTERED', v_inc);
    END IF;
  END IF;
  INSERT INTO rss.artifact_production_attempt (artifact_attempt_id, artifact_key, research_attempt_id, spec_binding, fence_token, is_current)
  VALUES (v_att, v_key, v_ra, 'SPEC_NOT_APPLICABLE', p_att_fence, p_state IN ('CREATED','RUNNING'));
  INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state) VALUES (v_att, 1, NULL, 'CREATED');
  IF p_state <> 'CREATED' THEN
    INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state) VALUES (v_att, 2, 'CREATED', 'RUNNING');
  END IF;
  IF p_state IN ('SUCCEEDED','FAILED','ABORTED') THEN
    INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state, reason_code)
    VALUES (v_att, 3, 'RUNNING', p_state, p_reason);
  END IF;
  RETURN v_att;
END $$;

CREATE FUNCTION r56t.slot_key(p_att uuid) RETURNS bytea LANGUAGE sql AS
$$ SELECT artifact_key::bytea FROM rss.artifact_production_attempt WHERE artifact_attempt_id = p_att $$;

-- Logical snapshot: this attempt's history, is_current and slot projection, global row counts of the five tables F4 can reach,
-- and one content hash over all rows of those five tables (any logical write anywhere in them changes the hash).
CREATE FUNCTION r56t.snap(p_att uuid) RETURNS text LANGUAGE sql AS $$
  SELECT coalesce((SELECT string_agg(t.transition_seq || ':' || coalesce(t.from_state,'~') || '>' || t.to_state || ':' || coalesce(t.reason_code,'~'),
                                     ',' ORDER BY t.transition_seq)
                     FROM rss.artifact_attempt_transition t WHERE t.artifact_attempt_id = p_att), 'NOHIST')
         || '|cur=' || coalesce((SELECT a.is_current::text FROM rss.artifact_production_attempt a WHERE a.artifact_attempt_id = p_att), 'NOROW')
         || '|slot=' || coalesce((SELECT s.slot_state || '/' || s.current_fence
                                    FROM rss.artifact_production_attempt a JOIN rss.artifact_publication_slot s USING (artifact_key)
                                   WHERE a.artifact_attempt_id = p_att), 'NOSLOT')
         || '|rows=' || (SELECT count(*) FROM rss.artifact_attempt_transition) || '/' || (SELECT count(*) FROM rss.artifact_production_attempt)
                     || '/' || (SELECT count(*) FROM rss.artifact_publication_slot) || '/' || (SELECT count(*) FROM rss.artifact_slot_event)
                     || '/' || (SELECT count(*) FROM rss.artifact_conflict_incident)
         || '|h=' || md5(
              coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_attempt_transition x), '')
           || coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_production_attempt x), '')
           || coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_publication_slot x), '')
           || coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_slot_event x), '')
           || coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_conflict_incident x), ''))
$$;
