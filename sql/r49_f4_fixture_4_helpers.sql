-- R49 TEST-ONLY HELPERS. Written for this test; NOT contract text and NOT an implementation of any writer (F1 to F3, F5 to F9).
-- Seeding runs as the cluster superuser (the privileged fixture owner) and uses plain INSERTs so that the contract's own
-- transition-chain guard and deferred checks still validate every seeded history. Synthetic values only.
\set ON_ERROR_STOP on
CREATE SCHEMA r49t;

CREATE FUNCTION r49t.ensure_base() RETURNS uuid LANGUAGE plpgsql AS $$
DECLARE v_cycle uuid; v_ra uuid;
BEGIN
  INSERT INTO rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding)
  VALUES ('r49.kind', 'v1', false, false, 'SPEC_NOT_APPLICABLE') ON CONFLICT DO NOTHING;
  SELECT research_attempt_id INTO v_ra FROM rss.research_execution_attempt WHERE protocol_identity = 'r49-proto' LIMIT 1;
  IF v_ra IS NULL THEN
    INSERT INTO rss.research_cycle (workflow_grammar_version, research_objective_id, discovery_period, data_contract_id, code_identity,
        environment_identity, pre_cycle_history_digest, pre_cycle_history_alg, candidate_generation_rule_id,
        candidate_generation_rule_version, promotion_rule_id, promotion_rule_version)
    VALUES ('v1','r49-obj', tstzrange('2020-01-01','2020-02-01'), 'r49-dc', 'r49-code', 'r49-env',
        sha256('r49-pre'), 'sha256', 'r49-gen', 'v1', 'r49-promo', 'v1') RETURNING cycle_id INTO v_cycle;
    INSERT INTO rss.research_execution_attempt (cycle_id, purpose, protocol_identity, code_identity, environment_identity)
    VALUES (v_cycle, 'DISCOVERY_DIAGNOSTIC', 'r49-proto', 'r49-code', 'r49-env') RETURNING research_attempt_id INTO v_ra;
  END IF;
  RETURN v_ra;
END $$;

-- Seeds ONE slot and ONE attempt whose history ends in p_state (CREATED, RUNNING, SUCCEEDED, FAILED, ABORTED).
-- Terminal states are reached through RUNNING. p_reason is the reason recorded on the terminal transition (NULL for SUCCEEDED).
-- p_slot_key (optional) re-uses an existing slot (for a newer attempt in the same slot).
CREATE FUNCTION r49t.seed(p_state text, p_reason text DEFAULT NULL, p_slot_state text DEFAULT 'OPEN',
                          p_slot_fence bigint DEFAULT 1, p_att_fence bigint DEFAULT 1, p_slot_key bytea DEFAULT NULL)
RETURNS uuid LANGUAGE plpgsql AS $$
DECLARE v_ra uuid := r49t.ensure_base(); v_req bytea; v_key bytea := p_slot_key; v_att uuid := uuidv7();
BEGIN
  IF v_key IS NULL THEN
    v_req := convert_to('r49-' || gen_random_uuid()::text, 'UTF8'); v_key := sha256(v_req);
    INSERT INTO rss.artifact_publication_slot (artifact_key, artifact_key_alg, canonicalization_profile_id, identity_contract_version,
        canonical_request, artifact_kind_id, kind_contract_version, stage_bearing, supports_incremental, spec_binding,
        parent_count, slot_state, current_fence)
    VALUES (v_key, 'sha256', 'r49-canon', 'v1', v_req, 'r49.kind', 'v1', false, false, 'SPEC_NOT_APPLICABLE', 0, p_slot_state, p_slot_fence);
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

CREATE FUNCTION r49t.slot_key(p_att uuid) RETURNS bytea LANGUAGE sql AS
$$ SELECT artifact_key::bytea FROM rss.artifact_production_attempt WHERE artifact_attempt_id = p_att $$;

-- State fingerprint of ONE attempt and its slot, plus global row counts of the three tables F4 may touch.
CREATE FUNCTION r49t.snap(p_att uuid) RETURNS text LANGUAGE sql AS $$
  SELECT coalesce((SELECT string_agg(t.transition_seq || ':' || coalesce(t.from_state,'~') || '>' || t.to_state || ':' || coalesce(t.reason_code,'~'),
                                     ',' ORDER BY t.transition_seq)
                     FROM rss.artifact_attempt_transition t WHERE t.artifact_attempt_id = p_att), 'NOHIST')
         || '|cur=' || coalesce((SELECT a.is_current::text FROM rss.artifact_production_attempt a WHERE a.artifact_attempt_id = p_att), 'NOROW')
         || '|slot=' || coalesce((SELECT s.slot_state || '/' || s.current_fence
                                    FROM rss.artifact_production_attempt a JOIN rss.artifact_publication_slot s USING (artifact_key)
                                   WHERE a.artifact_attempt_id = p_att), 'NOSLOT')
         || '|rows=' || (SELECT count(*) FROM rss.artifact_attempt_transition) || '/' || (SELECT count(*) FROM rss.artifact_production_attempt)
                     || '/' || (SELECT count(*) FROM rss.artifact_publication_slot)
$$;
