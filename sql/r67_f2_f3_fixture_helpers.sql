-- R67 TEST-ONLY HELPERS for the F2/F3 Lab harness. NOT contract text and NOT an implementation of any writer.
-- Creates only the synthetic helper schema r67t. It reuses r56t.ensure_base() (synthetic research execution attempt) and r59t.attempt/generation/slot
-- (installed from sql/r56_f4_fixture_3_helpers.sql and sql/r59_f5_fixture_helpers.sql). Seeding runs as the cluster superuser with plain INSERTs, so the
-- transition-chain guard and the deferred checks still validate every seeded row. Synthetic values only.
\set ON_ERROR_STOP on
CREATE SCHEMA IF NOT EXISTS r67t;

-- A slot of the given kind contract with p_parents parent rows (each a finalized synthetic parent generation is supplied by the caller as arrays).
-- p_parent_keys / p_parent_digests / p_parent_roles are equal-length arrays; the array position is the 1-based parent ordinal.
CREATE OR REPLACE FUNCTION r67t.slot(p_kind text, p_kver text, p_inc boolean, p_parent_keys bytea[] DEFAULT '{}', p_parent_digests bytea[] DEFAULT '{}',
                                     p_fence bigint DEFAULT 1, p_slot_state text DEFAULT 'OPEN') RETURNS bytea LANGUAGE plpgsql AS $$
DECLARE v_req bytea := convert_to('r67-' || gen_random_uuid()::text, 'UTF8'); v_key bytea; v_n int := coalesce(cardinality(p_parent_keys), 0); i int; v_inc uuid;
BEGIN
  PERFORM r56t.ensure_base();
  v_key := sha256(v_req);
  INSERT INTO rss.artifact_publication_slot (artifact_key, artifact_key_alg, canonicalization_profile_id, identity_contract_version,
      canonical_request, artifact_kind_id, kind_contract_version, stage_bearing, supports_incremental, spec_binding, parent_count, slot_state, current_fence)
  VALUES (v_key, 'sha256', 'r67-canon', 'v1', v_req, p_kind, p_kver, false, p_inc, 'SPEC_NOT_APPLICABLE', v_n, p_slot_state, p_fence);
  FOR i IN 1..v_n LOOP
    INSERT INTO rss.artifact_slot_parent (artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest)
    VALUES (v_key, i, 'role' || i, p_parent_keys[i], p_parent_digests[i]);
  END LOOP;
  IF p_slot_state = 'CONFLICT_HOLD' THEN
    INSERT INTO rss.artifact_conflict_incident (artifact_key, reason_code) VALUES (v_key, 'IDENTITY_CONFLICT') RETURNING incident_id INTO v_inc;
    INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id) VALUES (v_key, 1, 'CONFLICT_HOLD_ENTERED', v_inc);
  END IF;
  RETURN v_key;
END $$;

-- A generation of the attempt's slot in an arbitrary state, built by plain INSERTs that the guards validate.
-- p_state: DRAFT, FINALIZED, INVALIDATED, SUPERSEDED, QUARANTINED. p_restore: QUARANTINED carries a restore operation (restore-origin).
CREATE OR REPLACE FUNCTION r67t.gen(p_att uuid, p_digest bytea, p_state text DEFAULT 'DRAFT', p_restore boolean DEFAULT false,
                                    p_class text DEFAULT 'FULL') RETURNS uuid LANGUAGE plpgsql AS $$
DECLARE v_key bytea; v_gen uuid := uuidv7(); v_tag text := gen_random_uuid()::text; v_op uuid; v_succ uuid;
BEGIN
  SELECT artifact_key INTO v_key FROM rss.artifact_production_attempt WHERE artifact_attempt_id = p_att;
  INSERT INTO rss.artifact_generation (artifact_generation_id, artifact_key, artifact_attempt_id, content_digest, content_digest_alg, byte_length,
      format_contract_id, format_contract_version, payload_locator_ref, payload_storage_generation, completeness_class, declared_parent_count, verified_at, generation_state)
  VALUES (v_gen, v_key, p_att, p_digest, 'sha256', 1, 'r67-fmt', 'v1', 'r67-loc-' || v_tag, 'r67-sg-' || v_tag, p_class, 0, clock_timestamp(), 'DRAFT');
  INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state) VALUES (v_gen, v_key, 1, NULL, 'DRAFT');
  IF p_state <> 'DRAFT' THEN
    INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state) VALUES (v_gen, v_key, 2, 'DRAFT', 'FINALIZED');
    PERFORM set_config('rss.writer_ctx', 'controlled', true);
    UPDATE rss.artifact_generation SET generation_state = 'FINALIZED' WHERE artifact_generation_id = v_gen;
  END IF;
  IF p_state = 'INVALIDATED' THEN
    INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state, reason_code)
    VALUES (v_gen, v_key, 3, 'FINALIZED', 'INVALIDATED', 'R67_INVALIDATED');
    UPDATE rss.artifact_generation SET generation_state = 'INVALIDATED' WHERE artifact_generation_id = v_gen;
  ELSIF p_state = 'QUARANTINED' THEN
    IF p_restore THEN
      INSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r67-ckpt', 'r67-sel') RETURNING restore_operation_id INTO v_op;
      INSERT INTO rss.restore_barrier_event (restore_operation_id, event_seq, event_kind) VALUES (v_op, 1, 'RECONCILIATION_CLOSED');
    END IF;
    INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state, reason_code, restore_operation_id)
    VALUES (v_gen, v_key, 3, 'FINALIZED', 'QUARANTINED', 'R67_QUARANTINED', v_op);
    UPDATE rss.artifact_generation SET generation_state = 'QUARANTINED' WHERE artifact_generation_id = v_gen;
  ELSIF p_state = 'SUPERSEDED' THEN
    v_succ := r67t.gen(r59t.attempt(v_key, 'ABORTED', (SELECT coalesce(max(fence_token), 0) + 1 FROM rss.artifact_production_attempt WHERE artifact_key = v_key)),
                       sha256(convert_to('succ-' || v_tag, 'UTF8')), 'DRAFT');
    INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state, reason_code, successor_generation_id)
    VALUES (v_gen, v_key, 3, 'FINALIZED', 'SUPERSEDED', 'R67_SUPERSEDED', v_succ);
    UPDATE rss.artifact_generation SET generation_state = 'SUPERSEDED' WHERE artifact_generation_id = v_gen;
  END IF;
  RETURN v_gen;
END $$;

-- FAULT INJECTION (task case F2-D-03; CONTRACT-7 section 13.2). NOT a supported restore schedule under DL-059. An AFTER INSERT trigger on the generation
-- transition table opens a restore barrier INSIDE the F2 call, after F2's own P0 and before the nested F5 P0. The trigger is created by the harness only
-- for the duration of that one case and dropped afterwards.
CREATE OR REPLACE FUNCTION r67t.inject_barrier() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  INSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r67-inject', 'r67-inject');
  RETURN NULL;
END $$;

-- Logical snapshot hash of every table F2/F3 can reach (counts and content).
CREATE OR REPLACE FUNCTION r67t.snap() RETURNS text LANGUAGE sql AS $$
  SELECT md5(
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_publication_slot x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_slot_parent x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_production_attempt x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_attempt_transition x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_generation x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_generation_transition x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_parent x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_conflict_incident x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_slot_event x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_kind_contract x), '') ||
    coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.restore_barrier x), ''))
$$;
