-- rss.reserve_artifact_attempt  (F1, ordinary initial-profile writer)
-- Detailed implementation reference: the R50-C1 document reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md
--   section 7.5 (signature and steps 1 to 12), sections 7.4 (catalogue and common prologue P0), 7.12 (trusted canonicalizer), 8 (T1) and 9.2.
--   AUTHORITY QUALIFICATION: DL-058 approves that document as the F4 specification only. The behaviors below rest on the accepted R18 (DL-034),
--   R20 section 3 and 4.1 (DL-036), DL-040, DL-044, DL-053, DL-063, DL-064 and DL-066. The result-code names, the order of the early rejections, the
--   result-field population and the encoding of byte values inside p_parents come from the implementation reference only; see the R63 report.
-- STATUS: task V3-RESEARCH-ARCH-001-R63-C1 source (correction of the R63 source to the Owner-approved API contract DL-070). Parse and runtime
--   behavior are reported only by the R63-C1 report and its evidence.
-- Scope: this one function. It creates no table, type, index, trigger, role, grant, constraint or reference table.
--   Ownership by rss_owner and the EXECUTE grant to rss_writer are applied by the integration task, not by this file.
-- Transaction: runs inside the caller's transaction (T1). There is no COMMIT, no ROLLBACK, no autonomous transaction, no advisory lock and no sleep.
--   A hold opened by step 7 is committed by the caller's transaction, also when the call reports the conflict.
-- P0: rss.barrier_open() is the first statement, before any argument check and before any lock. There is no second barrier check (DL-063).
-- Order: P0; 2 key digest; 3 kind contract; 4 requester and SPEC; 4b explicit p_parents validation (SQLSTATE 22023, DL-070); 5 parents of a NEW slot
--   (reads only) and, for a NEW key, the idempotency lookup (reads only, DL-070); 6 slot insert ON CONFLICT DO NOTHING, slot-parent rows, slot lock; 7 identity comparison of an existing slot and the F5 IDENTITY_CONFLICT call;
--   8 active hold refusal; 9 idempotency lookup; 10 finalized reuse; 11 attach to the current attempt; 12 new attempt.
-- Lock order (P-05): slot first. The attempt row is not locked by F1 (it is only read and key-share locked by the idempotency foreign key
--   after the slot lock is held); F1 never changes or locks a generation row.
-- Initial profile (DL-044): there is no replacement mode, no F1R path and no takeover. The R50-C1 step 11 sub-branch that refuses an active attempt
--   carrying replacement columns is NOT implemented: no initial-profile function can create such an attempt and the sub-branch rests only on the
--   reference (reported as a gap in the R63 report). Step 12 never sets the retry link.
-- Result population (implementation choice; the reference fixes only the code names):
--   P0 and every early rejection and the idempotency mismatch and the hold refusal: result_code only.
--   CONFLICT_HOLD: incident_id = the incident returned by F5. RESERVED: attempt id and fence. ATTACHED_TO_ACTIVE: attempt id and fence.
--   REUSED_FINALIZED: generation id. An idempotent replay returns the code of the recorded kind with the recorded attempt and its fence, and the
--   FINALIZED generation of that attempt when one exists. No free-text detail is returned.
-- Errors (DL-064, DL-066, DL-070): after P0 and the early rejections and before any write or lock, a malformed p_parents raises SQLSTATE 22023 through
--   an explicit, NAMED case (step 4b). Nothing is caught or relabelled and there is no generic handler. Other native PostgreSQL errors (a NULL
--   idempotency key, a duplicate parent, a persisted-integrity violation) still propagate and abort the caller's transaction, so nothing is persisted.
-- p_parents (DL-070): a JSON array, possibly empty, of objects with EXACTLY the three JSON string fields role, parent_artifact_key and
--   parent_content_digest. The two byte values are exactly 64 lowercase hexadecimal characters. The array position is the 1-based parent ordinal.
--   Named invalid-argument cases, checked in this order: P_PARENTS_NULL, P_PARENTS_NOT_ARRAY, P_PARENTS_ELEMENT_NOT_OBJECT, P_PARENTS_ELEMENT_FIELD_SET
--   (a missing or an extra field), P_PARENTS_FIELD_NOT_TEXT, P_PARENTS_ROLE_INVALID (not an rss.opaque_ref value), P_PARENTS_KEY_NOT_HEX64,
--   P_PARENTS_DIGEST_NOT_HEX64. A syntactically valid parent that has no FINALIZED generation with that exact identity is NOT an invalid argument
--   (REJECTED_PARENT_NOT_FINALIZED).
-- New key and an already used idempotency key (DL-070): the lookup precedes the slot insert, so a sequential key reuse with a different request
--   leaves no slot, no parent rows and no other row. A concurrent race stays protected by the unique idempotency constraint (class 23, rolled back).

CREATE OR REPLACE FUNCTION rss.reserve_artifact_attempt(
  p_idempotency_key             rss.opaque_ref,
  p_artifact_key                rss.digest_bytes,
  p_canonical_request           bytea,
  p_canonicalization_profile_id rss.opaque_ref,
  p_identity_contract_version   rss.version_label,
  p_artifact_kind_id            rss.opaque_ref,
  p_kind_contract_version       rss.version_label,
  p_inferential_stage           rss.opaque_ref,
  p_spec_id                     rss.digest_bytes,
  p_parents                     jsonb,
  p_research_attempt_id         uuid
) RETURNS rss.op_result
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, rss
SET rss.writer_ctx = 'controlled'
AS $reserve_artifact_attempt$
DECLARE
  v_stage_bearing  boolean;
  v_spec_binding   text;
  v_req_spec_id    rss.digest_bytes;
  v_req_state      text;
  v_parent_count   integer NOT NULL := 0;
  v_slot_exists    boolean;
  v_bad_parents    bigint;
  v_inserted       boolean;
  v_slot           rss.artifact_publication_slot%ROWTYPE;
  v_diff           bigint;
  v_conflict       rss.op_result;
  v_idem           rss.idempotency_record%ROWTYPE;
  v_generation_id  uuid;
  v_attempt_id     uuid;
  v_fence          bigint;
  v_new_fence      bigint;
BEGIN
  -- P0: restore barrier. Reads only. First statement, before any argument check and before any lock.
  IF rss.barrier_open() THEN
    RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- Step 2: the key must be the SHA-256 of the canonical request bytes.
  IF sha256(p_canonical_request) IS DISTINCT FROM p_artifact_key THEN
    RETURN ROW('REJECTED_KEY_DIGEST_MISMATCH', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- Step 3: the kind contract must exist and the inferential stage must be present exactly when the kind is stage-bearing.
  SELECT k.stage_bearing, k.spec_binding INTO v_stage_bearing, v_spec_binding
    FROM rss.artifact_kind_contract k
   WHERE k.artifact_kind_id = p_artifact_kind_id
     AND k.contract_version = p_kind_contract_version;
  IF NOT FOUND OR (p_inferential_stage IS NOT NULL) IS DISTINCT FROM v_stage_bearing THEN
    RETURN ROW('REJECTED_KIND_CONTRACT', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- Step 4: requester and SPEC rule. Applies to every requester, also one that only attaches. Read without a lock.
  SELECT r.spec_id INTO v_req_spec_id
    FROM rss.research_execution_attempt r
   WHERE r.research_attempt_id = p_research_attempt_id;
  IF NOT FOUND THEN
    RETURN ROW('REJECTED_SPEC_MISMATCH', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;
  SELECT t.to_state INTO v_req_state
    FROM rss.research_attempt_transition t
   WHERE t.research_attempt_id = p_research_attempt_id
   ORDER BY t.transition_seq DESC
   LIMIT 1;
  IF NOT FOUND OR v_req_state NOT IN ('CREATED', 'RUNNING') THEN
    RETURN ROW('REJECTED_SPEC_MISMATCH', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;
  IF v_spec_binding = 'SPEC_BOUND' THEN
    IF p_spec_id IS NULL
       OR NOT EXISTS (SELECT 1 FROM rss.research_spec s WHERE s.spec_id = p_spec_id)
       OR v_req_spec_id IS DISTINCT FROM p_spec_id THEN
      RETURN ROW('REJECTED_SPEC_MISMATCH', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
  ELSIF p_spec_id IS NOT NULL THEN
    RETURN ROW('REJECTED_SPEC_MISMATCH', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- Step 4b (DL-070): explicit validation of p_parents. Invocation-only invalid arguments raise 22023, each case named in its message.
  -- Reads only; before any write and before any lock. Every query below runs only after the previous cases passed, so none can hit a native error.
  IF p_parents IS NULL THEN
    RAISE EXCEPTION 'rss: reserve_artifact_attempt P_PARENTS_NULL' USING ERRCODE = '22023';
  END IF;
  IF jsonb_typeof(p_parents) IS DISTINCT FROM 'array' THEN
    RAISE EXCEPTION 'rss: reserve_artifact_attempt P_PARENTS_NOT_ARRAY' USING ERRCODE = '22023';
  END IF;
  IF EXISTS (SELECT 1 FROM jsonb_array_elements(p_parents) AS t(e) WHERE jsonb_typeof(t.e) IS DISTINCT FROM 'object') THEN
    RAISE EXCEPTION 'rss: reserve_artifact_attempt P_PARENTS_ELEMENT_NOT_OBJECT' USING ERRCODE = '22023';
  END IF;
  IF EXISTS (SELECT 1 FROM jsonb_array_elements(p_parents) AS t(e)
              WHERE NOT (t.e ?& ARRAY['role', 'parent_artifact_key', 'parent_content_digest'])
                 OR (t.e - 'role' - 'parent_artifact_key' - 'parent_content_digest') <> '{}'::jsonb) THEN
    RAISE EXCEPTION 'rss: reserve_artifact_attempt P_PARENTS_ELEMENT_FIELD_SET' USING ERRCODE = '22023';
  END IF;
  IF EXISTS (SELECT 1 FROM jsonb_array_elements(p_parents) AS t(e)
              WHERE jsonb_typeof(t.e -> 'role') IS DISTINCT FROM 'string'
                 OR jsonb_typeof(t.e -> 'parent_artifact_key') IS DISTINCT FROM 'string'
                 OR jsonb_typeof(t.e -> 'parent_content_digest') IS DISTINCT FROM 'string') THEN
    RAISE EXCEPTION 'rss: reserve_artifact_attempt P_PARENTS_FIELD_NOT_TEXT' USING ERRCODE = '22023';
  END IF;
  IF EXISTS (SELECT 1 FROM jsonb_array_elements(p_parents) AS t(e)
              WHERE (t.e ->> 'role') !~ '^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$') THEN
    RAISE EXCEPTION 'rss: reserve_artifact_attempt P_PARENTS_ROLE_INVALID' USING ERRCODE = '22023';
  END IF;
  IF EXISTS (SELECT 1 FROM jsonb_array_elements(p_parents) AS t(e)
              WHERE (t.e ->> 'parent_artifact_key') !~ '^[0-9a-f]{64}$') THEN
    RAISE EXCEPTION 'rss: reserve_artifact_attempt P_PARENTS_KEY_NOT_HEX64' USING ERRCODE = '22023';
  END IF;
  IF EXISTS (SELECT 1 FROM jsonb_array_elements(p_parents) AS t(e)
              WHERE (t.e ->> 'parent_content_digest') !~ '^[0-9a-f]{64}$') THEN
    RAISE EXCEPTION 'rss: reserve_artifact_attempt P_PARENTS_DIGEST_NOT_HEX64' USING ERRCODE = '22023';
  END IF;

  -- Declared parent count (the array is valid here).
  v_parent_count := jsonb_array_length(p_parents);

  -- Step 5: parents, for a NEW slot only, validated before the slot is inserted (reads only).
  SELECT EXISTS (SELECT 1 FROM rss.artifact_publication_slot s WHERE s.artifact_key = p_artifact_key) INTO v_slot_exists;
  IF NOT v_slot_exists THEN
    SELECT count(*) INTO v_bad_parents
      FROM jsonb_array_elements(p_parents) WITH ORDINALITY AS t(e, ord)
     WHERE NOT EXISTS (SELECT 1
                         FROM rss.artifact_generation g
                        WHERE g.artifact_key = decode(t.e ->> 'parent_artifact_key', 'hex')
                          AND g.generation_state = 'FINALIZED'
                          AND g.content_digest = decode(t.e ->> 'parent_content_digest', 'hex'));
    IF v_bad_parents > 0 THEN
      RETURN ROW('REJECTED_PARENT_NOT_FINALIZED', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;

    -- DL-070: for a NEW key, an already used idempotency key is looked up BEFORE the slot insert (reads only). A row whose request bytes differ
    -- is refused here, so no slot and no parent row is created. (A row with identical bytes would imply an existing slot, so it cannot occur here;
    -- the replay of that case stays in step 9.)
    SELECT * INTO v_idem
      FROM rss.idempotency_record i
     WHERE i.idempotency_scope = 'ARTIFACT_RESERVE'
       AND i.idempotency_key = p_idempotency_key;
    IF FOUND AND v_idem.canonical_request IS DISTINCT FROM p_canonical_request THEN
      RETURN ROW('IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
  END IF;

  -- Step 6: create the slot if absent (identity columns copied from the kind contract), write its parent rows when it was inserted, then lock it.
  -- R68: the statement deliberately has NO conflict target. rss.artifact_publication_slot has three unique indexes (the primary key on artifact_key and
  -- the two secondary constraints on (artifact_key, spec_binding) and (artifact_key, spec_id)); every one of them has artifact_key as its leading column, so
  -- a conflict on any of them is a conflict on the same artifact_key. With a target on the primary key only, a concurrent first insert of the same key could
  -- pass the primary-key check and then fail with a native 23505 on a secondary index (R67 Y09). Without a target every unique index is an arbiter and the
  -- losing inserter always takes the DO NOTHING path. Any other error still propagates.
  INSERT INTO rss.artifact_publication_slot
         (artifact_key, artifact_key_alg, canonicalization_profile_id, identity_contract_version, canonical_request,
          artifact_kind_id, kind_contract_version, stage_bearing, supports_incremental, spec_binding,
          inferential_stage, spec_id, parent_count)
  SELECT p_artifact_key, 'sha256', p_canonicalization_profile_id, p_identity_contract_version, p_canonical_request,
         k.artifact_kind_id, k.contract_version, k.stage_bearing, k.supports_incremental, k.spec_binding,
         p_inferential_stage, p_spec_id, v_parent_count
    FROM rss.artifact_kind_contract k
   WHERE k.artifact_kind_id = p_artifact_kind_id
     AND k.contract_version = p_kind_contract_version
  ON CONFLICT DO NOTHING
  RETURNING true INTO v_inserted;

  IF v_inserted IS TRUE THEN
    INSERT INTO rss.artifact_slot_parent
           (artifact_key, parent_ordinal, parent_role, parent_artifact_key, parent_content_digest)
    SELECT p_artifact_key, t.ord::integer, t.e ->> 'role',
           decode(t.e ->> 'parent_artifact_key', 'hex'), decode(t.e ->> 'parent_content_digest', 'hex')
      FROM jsonb_array_elements(p_parents) WITH ORDINALITY AS t(e, ord);
  END IF;

  SELECT * INTO v_slot
    FROM rss.artifact_publication_slot s
   WHERE s.artifact_key = p_artifact_key
     FOR UPDATE;

  -- Step 7: an existing slot must match every supplied identity value and the stored parent list; an inequality is an identity defect.
  IF v_inserted IS NOT TRUE THEN
    SELECT count(*) INTO v_diff
      FROM (SELECT sp.parent_ordinal AS ord, sp.parent_role AS role, sp.parent_artifact_key AS pkey, sp.parent_content_digest AS pdigest
              FROM rss.artifact_slot_parent sp
             WHERE sp.artifact_key = p_artifact_key) AS st
      FULL JOIN (SELECT t.ord::integer AS ord, t.e ->> 'role' AS role,
                        decode(t.e ->> 'parent_artifact_key', 'hex') AS pkey, decode(t.e ->> 'parent_content_digest', 'hex') AS pdigest
                   FROM jsonb_array_elements(p_parents) WITH ORDINALITY AS t(e, ord)) AS su
        ON su.ord = st.ord
     WHERE st.ord IS NULL
        OR su.ord IS NULL
        OR st.role IS DISTINCT FROM su.role
        OR st.pkey IS DISTINCT FROM su.pkey
        OR st.pdigest IS DISTINCT FROM su.pdigest;

    IF v_slot.canonical_request IS DISTINCT FROM p_canonical_request
       OR v_slot.canonicalization_profile_id IS DISTINCT FROM p_canonicalization_profile_id
       OR v_slot.identity_contract_version IS DISTINCT FROM p_identity_contract_version
       OR v_slot.artifact_kind_id IS DISTINCT FROM p_artifact_kind_id
       OR v_slot.kind_contract_version IS DISTINCT FROM p_kind_contract_version
       OR v_slot.inferential_stage IS DISTINCT FROM p_inferential_stage
       OR v_slot.spec_id IS DISTINCT FROM p_spec_id
       OR v_slot.parent_count IS DISTINCT FROM v_parent_count
       OR v_diff > 0 THEN
      v_conflict := rss.open_conflict(p_artifact_key, 'IDENTITY_CONFLICT', NULL, NULL, NULL, NULL);
      RETURN ROW(v_conflict.result_code, NULL, NULL, NULL, v_conflict.incident_id, NULL)::rss.op_result;
    END IF;
  END IF;

  -- Step 8: an active hold rejects every key; nothing is created.
  IF v_slot.slot_state = 'CONFLICT_HOLD' THEN
    RETURN ROW('REJECTED_CONFLICT_HOLD', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- Step 9: idempotency. Same key with the same request bytes replays the recorded result; different bytes is not a content conflict.
  SELECT * INTO v_idem
    FROM rss.idempotency_record i
   WHERE i.idempotency_scope = 'ARTIFACT_RESERVE'
     AND i.idempotency_key = p_idempotency_key;
  IF FOUND THEN
    IF v_idem.canonical_request IS DISTINCT FROM p_canonical_request THEN
      RETURN ROW('IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
    IF v_idem.artifact_attempt_id IS NOT NULL THEN
      SELECT a.fence_token INTO v_fence
        FROM rss.artifact_production_attempt a
       WHERE a.artifact_attempt_id = v_idem.artifact_attempt_id;
      SELECT g.artifact_generation_id INTO v_generation_id
        FROM rss.artifact_generation g
       WHERE g.artifact_attempt_id = v_idem.artifact_attempt_id
         AND g.generation_state = 'FINALIZED';
    END IF;
    CASE v_idem.artifact_result_kind
      WHEN 'NEW_ATTEMPT' THEN
        RETURN ROW('RESERVED', v_idem.artifact_attempt_id, v_generation_id, v_fence, NULL, NULL)::rss.op_result;
      WHEN 'ATTACHED_ACTIVE_ATTEMPT' THEN
        RETURN ROW('ATTACHED_TO_ACTIVE', v_idem.artifact_attempt_id, v_generation_id, v_fence, NULL, NULL)::rss.op_result;
      WHEN 'REUSED_FINALIZED_GENERATION' THEN
        RETURN ROW('REUSED_FINALIZED', NULL, v_idem.artifact_generation_id, NULL, NULL, NULL)::rss.op_result;
    END CASE;
  END IF;

  -- Step 10: a FINALIZED generation wins over any draft; there is no replacement mode and no parameter that can change this branch.
  SELECT g.artifact_generation_id INTO v_generation_id
    FROM rss.artifact_generation g
   WHERE g.artifact_key = p_artifact_key
     AND g.generation_state = 'FINALIZED';
  IF FOUND THEN
    INSERT INTO rss.idempotency_record
           (idempotency_scope, idempotency_key, request_alg, request_digest, canonical_request, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_generation_id)
    VALUES ('ARTIFACT_RESERVE', p_idempotency_key, 'sha256', sha256(p_canonical_request), p_canonical_request, p_artifact_key,
            p_research_attempt_id, 'REUSED_FINALIZED_GENERATION', v_generation_id);
    RETURN ROW('REUSED_FINALIZED', NULL, v_generation_id, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- Step 11: a current attempt (at most one, by the partial unique index) is shared; the attempt row and its research parent are not changed.
  SELECT a.artifact_attempt_id, a.fence_token INTO v_attempt_id, v_fence
    FROM rss.artifact_production_attempt a
   WHERE a.artifact_key = p_artifact_key
     AND a.is_current;
  IF FOUND THEN
    INSERT INTO rss.idempotency_record
           (idempotency_scope, idempotency_key, request_alg, request_digest, canonical_request, artifact_key,
            requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id)
    VALUES ('ARTIFACT_RESERVE', p_idempotency_key, 'sha256', sha256(p_canonical_request), p_canonical_request, p_artifact_key,
            p_research_attempt_id, 'ATTACHED_ACTIVE_ATTEMPT', v_attempt_id);
    RETURN ROW('ATTACHED_TO_ACTIVE', v_attempt_id, NULL, v_fence, NULL, NULL)::rss.op_result;
  END IF;

  -- Step 12: advance the fence, create the attempt (binding and SPEC copied from the slot), its CREATED transition and the idempotency row.
  v_new_fence := v_slot.current_fence + 1;
  UPDATE rss.artifact_publication_slot
     SET current_fence = v_new_fence
   WHERE artifact_key = p_artifact_key;

  INSERT INTO rss.artifact_production_attempt
         (artifact_key, research_attempt_id, spec_binding, spec_id, fence_token, is_current)
  VALUES (p_artifact_key, p_research_attempt_id, v_slot.spec_binding, v_slot.spec_id, v_new_fence, true)
  RETURNING artifact_attempt_id INTO v_attempt_id;

  INSERT INTO rss.artifact_attempt_transition
         (artifact_attempt_id, transition_seq, from_state, to_state)
  VALUES (v_attempt_id, 1, NULL, 'CREATED');

  INSERT INTO rss.idempotency_record
         (idempotency_scope, idempotency_key, request_alg, request_digest, canonical_request, artifact_key,
          requesting_research_attempt_id, artifact_result_kind, artifact_attempt_id)
  VALUES ('ARTIFACT_RESERVE', p_idempotency_key, 'sha256', sha256(p_canonical_request), p_canonical_request, p_artifact_key,
          p_research_attempt_id, 'NEW_ATTEMPT', v_attempt_id);

  RETURN ROW('RESERVED', v_attempt_id, NULL, v_new_fence, NULL, NULL)::rss.op_result;
END
$reserve_artifact_attempt$;
