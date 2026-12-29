-- R59 TEST-ONLY HELPERS for the F5 (open_conflict) Lab harness. NOT contract text and NOT an implementation of any writer.
-- Creates only the synthetic helper schema r59t. It reuses r56t.ensure_base() (installed under R58) for the synthetic research
-- execution attempt, and touches no rss object. Seeding runs as the cluster superuser (the privileged fixture owner) with plain
-- INSERTs so the contract's transition-chain guard and deferred checks still validate every seeded row. Synthetic values only.
\set ON_ERROR_STOP on
CREATE SCHEMA IF NOT EXISTS r59t;

-- One new OPEN slot with a unique synthetic canonical request. Returns the slot key.
CREATE OR REPLACE FUNCTION r59t.slot(p_fence bigint DEFAULT 1) RETURNS bytea LANGUAGE plpgsql AS $$
DECLARE v_req bytea := convert_to('r59-' || gen_random_uuid()::text, 'UTF8'); v_key bytea;
BEGIN
  PERFORM r56t.ensure_base();
  v_key := sha256(v_req);
  INSERT INTO rss.artifact_publication_slot (artifact_key, artifact_key_alg, canonicalization_profile_id, identity_contract_version,
      canonical_request, artifact_kind_id, kind_contract_version, stage_bearing, supports_incremental, spec_binding,
      parent_count, slot_state, current_fence)
  VALUES (v_key, 'sha256', 'r56-canon', 'v1', v_req, 'r56.kind', 'v1', false, false, 'SPEC_NOT_APPLICABLE', 0, 'OPEN', p_fence);
  RETURN v_key;
END $$;

-- One new OPEN slot whose history already holds a released hold: ENTERED(1) and RELEASED(2). Used to test the next event_seq.
CREATE OR REPLACE FUNCTION r59t.slot_after_release() RETURNS bytea LANGUAGE plpgsql AS $$
DECLARE v_key bytea := r59t.slot(); v_inc uuid;
BEGIN
  INSERT INTO rss.artifact_conflict_incident (artifact_key, reason_code) VALUES (v_key, 'IDENTITY_CONFLICT') RETURNING incident_id INTO v_inc;
  INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id) VALUES (v_key, 1, 'CONFLICT_HOLD_ENTERED', v_inc);
  INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id, resolution_reason_code, resolution_disposition, authority_ref, actor_ref)
  VALUES (v_key, 2, 'CONFLICT_HOLD_RELEASED', v_inc, 'IDENTITY_RESOLVED', 'NONDETERMINISM_RESOLVED', 'r59-authority', 'r59-actor');
  RETURN v_key;
END $$;

-- One attempt for a slot whose history ends in p_state (CREATED, RUNNING, SUCCEEDED, FAILED, ABORTED). is_current = state in (CREATED, RUNNING).
CREATE OR REPLACE FUNCTION r59t.attempt(p_key bytea, p_state text, p_fence bigint, p_reason text DEFAULT NULL) RETURNS uuid LANGUAGE plpgsql AS $$
DECLARE v_ra uuid := r56t.ensure_base(); v_att uuid := uuidv7();
        v_reason text := coalesce(p_reason, CASE p_state WHEN 'FAILED' THEN 'EXECUTION_FAILED' WHEN 'ABORTED' THEN 'EXECUTION_ABORTED' END);
BEGIN
  INSERT INTO rss.artifact_production_attempt (artifact_attempt_id, artifact_key, research_attempt_id, spec_binding, fence_token, is_current)
  VALUES (v_att, p_key, v_ra, 'SPEC_NOT_APPLICABLE', p_fence, p_state IN ('CREATED','RUNNING'));
  INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state) VALUES (v_att, 1, NULL, 'CREATED');
  IF p_state <> 'CREATED' THEN
    INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state) VALUES (v_att, 2, 'CREATED', 'RUNNING');
  END IF;
  IF p_state IN ('SUCCEEDED','FAILED','ABORTED') THEN
    INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state, reason_code)
    VALUES (v_att, 3, 'RUNNING', p_state, CASE WHEN p_state = 'SUCCEEDED' THEN NULL ELSE v_reason END);
  END IF;
  RETURN v_att;
END $$;

-- One generation of the attempt's slot: DRAFT, or FINALIZED when p_final. One generation per attempt (schema rule).
CREATE OR REPLACE FUNCTION r59t.generation(p_att uuid, p_digest bytea, p_final boolean DEFAULT false) RETURNS uuid LANGUAGE plpgsql AS $$
DECLARE v_key bytea; v_gen uuid := uuidv7(); v_tag text := gen_random_uuid()::text;
BEGIN
  SELECT artifact_key INTO v_key FROM rss.artifact_production_attempt WHERE artifact_attempt_id = p_att;
  INSERT INTO rss.artifact_generation (artifact_generation_id, artifact_key, artifact_attempt_id, content_digest, content_digest_alg, byte_length,
      format_contract_id, format_contract_version, payload_locator_ref, payload_storage_generation, completeness_class, declared_parent_count,
      verified_at, generation_state)
  VALUES (v_gen, v_key, p_att, p_digest, 'sha256', 1, 'r59-format', 'v1', 'r59-loc-' || v_tag, 'r59-sg-' || v_tag, 'FULL', 0, clock_timestamp(), 'DRAFT');
  INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state)
  VALUES (v_gen, v_key, 1, NULL, 'DRAFT');
  IF p_final THEN
    INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state)
    VALUES (v_gen, v_key, 2, 'DRAFT', 'FINALIZED');
    PERFORM set_config('rss.writer_ctx', 'controlled', true);
    UPDATE rss.artifact_generation SET generation_state = 'FINALIZED' WHERE artifact_generation_id = v_gen;
  END IF;
  RETURN v_gen;
END $$;

-- Logical snapshot of everything F5 can reach for one slot, plus global row counts of the tables F5 can reach, and a content hash
-- over ALL rows of the tables F5 must never change (generation, generation transition) and of those it may append to.
CREATE OR REPLACE FUNCTION r59t.snap(p_key bytea) RETURNS text LANGUAGE sql AS $$
  SELECT 'slot=' || coalesce((SELECT s.slot_state || '/' || s.current_fence FROM rss.artifact_publication_slot s WHERE s.artifact_key = p_key), 'NOSLOT')
      || '|inc=' || coalesce((SELECT string_agg(i.reason_code || ':' || (i.observed_generation_id IS NOT NULL) || ':' || (i.reference_generation_id IS NOT NULL)
                                                || ':' || coalesce(i.private_evidence_ref, '~'), ',' ORDER BY i.opened_at, i.incident_id)
                                FROM rss.artifact_conflict_incident i WHERE i.artifact_key = p_key), '')
      || '|ev=' || coalesce((SELECT string_agg(e.event_seq || ':' || e.event_kind, ',' ORDER BY e.event_seq)
                               FROM rss.artifact_slot_event e WHERE e.artifact_key = p_key), '')
      || '|att=' || coalesce((SELECT string_agg(a.fence_token || '=' || a.is_current || '[' ||
                                   (SELECT string_agg(t.transition_seq || ':' || coalesce(t.from_state,'~') || '>' || t.to_state || ':' || coalesce(t.reason_code,'~'),
                                                      ',' ORDER BY t.transition_seq)
                                      FROM rss.artifact_attempt_transition t WHERE t.artifact_attempt_id = a.artifact_attempt_id) || ']',
                                   ';' ORDER BY a.fence_token)
                                FROM rss.artifact_production_attempt a WHERE a.artifact_key = p_key), '')
      || '|gen=' || (SELECT count(*) FROM rss.artifact_generation) || '/' || (SELECT count(*) FROM rss.artifact_generation_transition)
                 || '/' || md5(coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_generation x), '')
                            || coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_generation_transition x), ''))
      || '|rows=' || (SELECT count(*) FROM rss.artifact_conflict_incident) || '/' || (SELECT count(*) FROM rss.artifact_slot_event)
                  || '/' || (SELECT count(*) FROM rss.artifact_attempt_transition) || '/' || (SELECT count(*) FROM rss.artifact_production_attempt)
                  || '/' || (SELECT count(*) FROM rss.artifact_publication_slot)
$$;
