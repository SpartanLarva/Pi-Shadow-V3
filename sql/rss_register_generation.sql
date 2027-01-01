-- rss.register_generation  (initial-profile F2)
-- Source contract: reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-7.md (CONTRACT-7; section and clause numbers below are its),
--   with the Owner decisions DL-072 to DL-076, DL-079 to DL-081 and DL-084. CONTRACT-7 is PROPOSED text that was not independently reviewed; this source
--   implements it as the task V3-RESEARCH-ARCH-001-R67 implementation reference. It is not an Owner acceptance of the F2 contract.
-- STATUS: source text for the non-production V3 Lab database of task R67. Parse and runtime behavior are reported only by the R67 report and its evidence.
-- Scope: this one function. It creates no table, type, index, trigger, role or grant. The grants (EXECUTE for the dedicated publication role only,
--   none for PUBLIC and none for rss_writer) are in sql/r67_publication_roles_grants.sql. Owner: rss_owner. Prerequisites: the F1 schema, the
--   columns of sql/rss_kind_contract_format_schema.sql, rss.open_conflict (F5), rss.barrier_open().
-- Transaction: runs inside the caller's transaction. There is no COMMIT, no ROLLBACK, no autonomous transaction, no advisory lock and no sleep.
--   A PL/pgSQL EXCEPTION block is used in exactly one place (F2-15, the defensive rollback boundary of section 13.2), and it handles only the private
--   sentinel SQLSTATE R6701, which nothing else in the schema raises. There is no OTHERS handler.
-- Lock order: slot, attempt, then generation rows in ascending id (section 4). The attempt is first read without a row lock only to learn its slot key.
-- op_result (accepted mapping, section 2.1): ordinary refusals populate result_code only; REGISTERED returns attempt id, generation id and the
--   attempt fence token; CONFLICT_HOLD returns attempt id, candidate generation id and the incident id; detail_code is always NULL.
-- Named invalid-argument cases (SQLSTATE 22023, section 3.3), checked in this order after P0 and before any lock or write: P_REQUIRED_ARGUMENT_NULL,
--   P_BYTE_LENGTH_NEGATIVE, P_DIGEST_LENGTH_MISMATCH, P_COMPLETENESS_CLASS_UNKNOWN, P_SEAM_RESULT_UNKNOWN, P_SEAM_FIELDS_INCONSISTENT,
--   P_PARENT_IDS_NULL, P_PARENT_IDS_ELEMENT_NULL, P_SCOPE_INTERVAL_INVALID.
-- Implementation choices (reported in the R67 report): a non-hold, non-barrier result of the nested F5 call (CONTRACT-7 section 13.2 item 3, open) raises
--   a class-23 error so that the candidate rows are never committed without a hold.
-- The payload-owner unique index raises 23505 natively; this function neither pre-checks nor catches it (O-3, DL-075).

CREATE OR REPLACE FUNCTION rss.register_generation(
  p_artifact_attempt_id        uuid,
  p_fence_token                bigint,
  p_content_digest             rss.digest_bytes,
  p_content_digest_alg         rss.digest_alg_id,
  p_byte_length                bigint,
  p_format_contract_id         rss.opaque_ref,
  p_format_contract_version    rss.version_label,
  p_payload_locator_ref        rss.opaque_ref,
  p_payload_storage_generation rss.opaque_ref,
  p_completeness_class         text,
  p_scope_interval             tstzrange,
  p_seam_policy_version        rss.version_label,
  p_seam_reconciliation_result text,
  p_parent_generation_ids      uuid[],
  p_recovers_generation_id     uuid,
  p_verified_at                timestamptz
) RETURNS rss.op_result
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, rss
SET rss.writer_ctx = 'controlled'
AS $register_generation$
DECLARE
  v_key            rss.digest_bytes;
  v_slot_state     text;
  v_slot_fence     bigint;
  v_parent_count   integer;
  v_supports_inc   boolean;
  v_kind_id        rss.opaque_ref;
  v_kind_ver       rss.version_label;
  v_att_key        rss.digest_bytes;
  v_att_fence      bigint;
  v_att_is_current boolean;
  v_cur_state      text;
  v_gen            rss.artifact_generation%ROWTYPE;
  v_gen_parents    uuid[];
  v_incident       uuid;
  v_k_inc_version  rss.version_label;
  v_k_fmt_id       rss.opaque_ref;
  v_k_fmt_ver      rss.version_label;
  v_sp_count       integer;
  v_ok_count       integer;
  v_target         rss.artifact_generation%ROWTYPE;
  v_target_ok      boolean;
  v_ref            uuid;
  v_new_id         uuid;
  v_f5             rss.op_result;
  v_barrier_hit    boolean := false;
  v_lock           uuid;
BEGIN
  -- F2-0 (P0): restore barrier. Before any lock and before any argument validation.
  IF rss.barrier_open() THEN
    RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-1: named invalid-argument cases (DL-066), in the contract order. Reads only; no lock, no write.
  IF p_content_digest IS NULL OR p_content_digest_alg IS NULL OR p_byte_length IS NULL OR p_format_contract_id IS NULL
     OR p_format_contract_version IS NULL OR p_payload_locator_ref IS NULL OR p_payload_storage_generation IS NULL
     OR p_completeness_class IS NULL OR p_verified_at IS NULL THEN
    RAISE EXCEPTION 'rss: register_generation P_REQUIRED_ARGUMENT_NULL' USING ERRCODE = '22023';
  END IF;
  IF p_byte_length < 0 THEN
    RAISE EXCEPTION 'rss: register_generation P_BYTE_LENGTH_NEGATIVE' USING ERRCODE = '22023';
  END IF;
  IF p_content_digest_alg = 'sha256' AND octet_length(p_content_digest) <> 32 THEN
    RAISE EXCEPTION 'rss: register_generation P_DIGEST_LENGTH_MISMATCH' USING ERRCODE = '22023';
  END IF;
  IF p_completeness_class NOT IN ('FULL', 'INCREMENTAL_SEGMENT', 'COMPOSED', 'PARTIAL') THEN
    RAISE EXCEPTION 'rss: register_generation P_COMPLETENESS_CLASS_UNKNOWN' USING ERRCODE = '22023';
  END IF;
  IF p_seam_reconciliation_result IS NOT NULL AND p_seam_reconciliation_result NOT IN ('RECONCILED', 'MISMATCH', 'UNRESOLVED') THEN
    RAISE EXCEPTION 'rss: register_generation P_SEAM_RESULT_UNKNOWN' USING ERRCODE = '22023';
  END IF;
  IF (p_completeness_class = 'COMPOSED') IS DISTINCT FROM (p_seam_policy_version IS NOT NULL AND p_seam_reconciliation_result IS NOT NULL)
     OR (p_completeness_class <> 'COMPOSED' AND (p_seam_policy_version IS NOT NULL OR p_seam_reconciliation_result IS NOT NULL)) THEN
    RAISE EXCEPTION 'rss: register_generation P_SEAM_FIELDS_INCONSISTENT' USING ERRCODE = '22023';
  END IF;
  IF p_parent_generation_ids IS NULL THEN
    RAISE EXCEPTION 'rss: register_generation P_PARENT_IDS_NULL' USING ERRCODE = '22023';
  END IF;
  IF array_position(p_parent_generation_ids, NULL) IS NOT NULL THEN
    RAISE EXCEPTION 'rss: register_generation P_PARENT_IDS_ELEMENT_NULL' USING ERRCODE = '22023';
  END IF;
  -- Scope matrix (O-5, section 7.1): FULL allows NULL and unbounded but not empty; every other class allows none of the three.
  IF p_completeness_class = 'FULL' THEN
    IF p_scope_interval IS NOT NULL AND isempty(p_scope_interval) THEN
      RAISE EXCEPTION 'rss: register_generation P_SCOPE_INTERVAL_INVALID' USING ERRCODE = '22023';
    END IF;
  ELSE
    IF p_scope_interval IS NULL OR isempty(p_scope_interval) OR lower_inf(p_scope_interval) OR upper_inf(p_scope_interval) THEN
      RAISE EXCEPTION 'rss: register_generation P_SCOPE_INTERVAL_INVALID' USING ERRCODE = '22023';
    END IF;
  END IF;

  -- F2-2: non-locking lookup of the attempt, only to learn its slot key. No row (NULL included) -> REJECTED_NO_SUCH_ATTEMPT.
  SELECT a.artifact_key INTO v_key
    FROM rss.artifact_production_attempt a
   WHERE a.artifact_attempt_id = p_artifact_attempt_id;
  IF NOT FOUND THEN
    RETURN ROW('REJECTED_NO_SUCH_ATTEMPT', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-3: lock the slot first (global order: slot, attempt, generations ascending).
  SELECT s.slot_state, s.current_fence, s.parent_count, s.supports_incremental, s.artifact_kind_id, s.kind_contract_version
    INTO v_slot_state, v_slot_fence, v_parent_count, v_supports_inc, v_kind_id, v_kind_ver
    FROM rss.artifact_publication_slot s
   WHERE s.artifact_key = v_key
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: slot of attempt % is missing', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- F2-4: lock the attempt and re-read it under the slot lock, with its latest transition.
  SELECT a.artifact_key, a.fence_token, a.is_current INTO v_att_key, v_att_fence, v_att_is_current
    FROM rss.artifact_production_attempt a
   WHERE a.artifact_attempt_id = p_artifact_attempt_id
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: attempt % disappeared under the slot lock', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF v_att_key IS DISTINCT FROM v_key THEN
    RAISE EXCEPTION 'rss: attempt % no longer belongs to the locked slot', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  SELECT t.to_state INTO v_cur_state
    FROM rss.artifact_attempt_transition t
   WHERE t.artifact_attempt_id = p_artifact_attempt_id
   ORDER BY t.transition_seq DESC
   LIMIT 1;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: attempt % has no transition history', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- F2-5: the supplied token must equal the attempt's own fence_token. NULL never matches.
  IF p_fence_token IS DISTINCT FROM v_att_fence THEN
    RETURN ROW('STALE_FENCE', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-6: one generation per attempt; exact replay returns the CURRENT persisted truth (O-8, DL-076), read-only.
  SELECT * INTO v_gen
    FROM rss.artifact_generation g
   WHERE g.artifact_attempt_id = p_artifact_attempt_id;
  IF FOUND THEN
    SELECT COALESCE(array_agg(ap.parent_generation_id ORDER BY ap.parent_ordinal), ARRAY[]::uuid[]) INTO v_gen_parents
      FROM rss.artifact_parent ap
     WHERE ap.child_generation_id = v_gen.artifact_generation_id;
    IF v_gen.content_digest              IS NOT DISTINCT FROM p_content_digest
       AND v_gen.content_digest_alg      IS NOT DISTINCT FROM p_content_digest_alg
       AND v_gen.byte_length             IS NOT DISTINCT FROM p_byte_length
       AND v_gen.format_contract_id      IS NOT DISTINCT FROM p_format_contract_id
       AND v_gen.format_contract_version IS NOT DISTINCT FROM p_format_contract_version
       AND v_gen.payload_locator_ref     IS NOT DISTINCT FROM p_payload_locator_ref
       AND v_gen.payload_storage_generation IS NOT DISTINCT FROM p_payload_storage_generation
       AND v_gen.completeness_class      IS NOT DISTINCT FROM p_completeness_class
       AND v_gen.scope_interval          IS NOT DISTINCT FROM p_scope_interval
       AND v_gen.seam_policy_version     IS NOT DISTINCT FROM p_seam_policy_version
       AND v_gen.seam_reconciliation_result IS NOT DISTINCT FROM p_seam_reconciliation_result
       AND v_gen.recovers_generation_id  IS NOT DISTINCT FROM p_recovers_generation_id
       AND v_gen.verified_at             IS NOT DISTINCT FROM p_verified_at
       AND v_gen_parents                 IS NOT DISTINCT FROM p_parent_generation_ids THEN
      SELECT i.incident_id INTO v_incident
        FROM rss.artifact_conflict_incident i
       WHERE i.observed_generation_id = v_gen.artifact_generation_id
       ORDER BY i.opened_at, i.incident_id
       LIMIT 1;
      IF v_incident IS NOT NULL THEN
        RETURN ROW('CONFLICT_HOLD', p_artifact_attempt_id, v_gen.artifact_generation_id, NULL, v_incident, NULL)::rss.op_result;
      END IF;
      RETURN ROW('REGISTERED', p_artifact_attempt_id, v_gen.artifact_generation_id, v_att_fence, NULL, NULL)::rss.op_result;
    END IF;
    RETURN ROW('REJECTED_GENERATION_ALREADY_REGISTERED', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-7: attempt state.
  IF v_att_is_current IS NOT TRUE OR v_cur_state IS DISTINCT FROM 'RUNNING' THEN
    RETURN ROW('REJECTED_ATTEMPT_NOT_RUNNING', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-8: slot state.
  IF v_slot_state <> 'OPEN' THEN
    RETURN ROW('REJECTED_SLOT_NOT_OPEN', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-9: slot fence (defensive staleness guard, not an authorization).
  IF p_fence_token <> v_slot_fence THEN
    RETURN ROW('STALE_FENCE', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-10: parents (section 6). Count, lock (ascending id), then per-ordinal identity.
  SELECT count(*) INTO v_sp_count FROM rss.artifact_slot_parent sp WHERE sp.artifact_key = v_key;
  IF v_sp_count <> v_parent_count THEN
    RAISE EXCEPTION 'rss: slot of attempt % has % slot-parent rows, parent_count is %', p_artifact_attempt_id, v_sp_count, v_parent_count
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF cardinality(p_parent_generation_ids) <> v_parent_count THEN
    RETURN ROW('REJECTED_PARENT_MISMATCH', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;
  -- The parents and the recovery target are locked in ONE ascending-id pass (R20 lock order).
  FOR v_lock IN
    SELECT g.artifact_generation_id
      FROM rss.artifact_generation g
     WHERE g.artifact_generation_id = ANY (p_parent_generation_ids)
        OR g.artifact_generation_id = p_recovers_generation_id
     ORDER BY g.artifact_generation_id
       FOR SHARE
  LOOP
    NULL;
  END LOOP;
  SELECT count(*) INTO v_ok_count
    FROM rss.artifact_slot_parent sp
    JOIN unnest(p_parent_generation_ids) WITH ORDINALITY AS u(gid, ord) ON u.ord = sp.parent_ordinal
    JOIN rss.artifact_generation g
      ON g.artifact_generation_id = u.gid
     AND g.artifact_key           = sp.parent_artifact_key
     AND g.content_digest         = sp.parent_content_digest
     AND g.generation_state       = 'FINALIZED'
   WHERE sp.artifact_key = v_key;
  IF v_ok_count <> v_parent_count THEN
    RETURN ROW('REJECTED_PARENT_MISMATCH', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-11: metadata against the slot-referenced kind-contract row (section 7).
  SELECT k.incremental_contract_version, k.format_contract_id, k.format_contract_version
    INTO v_k_inc_version, v_k_fmt_id, v_k_fmt_ver
    FROM rss.artifact_kind_contract k
   WHERE k.artifact_kind_id = v_kind_id AND k.contract_version = v_kind_ver;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: kind contract of the slot of attempt % is missing', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF p_completeness_class IN ('INCREMENTAL_SEGMENT', 'COMPOSED') AND v_supports_inc IS NOT TRUE THEN
    RETURN ROW('REJECTED_COMPLETENESS', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;
  IF p_completeness_class = 'COMPOSED' AND p_seam_policy_version IS DISTINCT FROM v_k_inc_version THEN
    RETURN ROW('REJECTED_COMPLETENESS', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;
  -- S-3 (DL-080): the supplied pair must equal the pair of the slot-referenced kind-contract row. A row without a pair never matches (fail closed).
  IF p_format_contract_id IS DISTINCT FROM v_k_fmt_id OR p_format_contract_version IS DISTINCT FROM v_k_fmt_ver THEN
    RETURN ROW('REJECTED_FORMAT_CONTRACT', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-12: recovery link (section 9.3, O-4a to O-4d). An unrecovered restore-origin quarantined generation is one of this slot whose latest
  -- transition is QUARANTINED with a restore operation and which no generation names in recovers_generation_id.
  IF p_recovers_generation_id IS NULL THEN
    IF EXISTS (
      SELECT 1
        FROM rss.artifact_generation q
       WHERE q.artifact_key = v_key
         AND q.generation_state = 'QUARANTINED'
         AND (SELECT t.restore_operation_id IS NOT NULL
                FROM rss.artifact_generation_transition t
               WHERE t.artifact_generation_id = q.artifact_generation_id
               ORDER BY t.transition_seq DESC LIMIT 1)
         AND NOT EXISTS (SELECT 1 FROM rss.artifact_generation r WHERE r.recovers_generation_id = q.artifact_generation_id)
    ) THEN
      RETURN ROW('REJECTED_RECOVERY_LINK', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
  ELSE
    SELECT * INTO v_target FROM rss.artifact_generation g WHERE g.artifact_generation_id = p_recovers_generation_id;
    IF NOT FOUND OR v_target.artifact_key IS DISTINCT FROM v_key OR v_target.generation_state IS DISTINCT FROM 'QUARANTINED' THEN
      RETURN ROW('REJECTED_RECOVERY_LINK', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
    SELECT (t.from_state = 'FINALIZED' AND t.to_state = 'QUARANTINED' AND t.restore_operation_id IS NOT NULL) INTO v_target_ok
      FROM rss.artifact_generation_transition t
     WHERE t.artifact_generation_id = p_recovers_generation_id
     ORDER BY t.transition_seq DESC LIMIT 1;
    IF v_target_ok IS NOT TRUE THEN
      RETURN ROW('REJECTED_RECOVERY_LINK', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
    IF EXISTS (SELECT 1 FROM rss.artifact_generation r WHERE r.recovers_generation_id = p_recovers_generation_id) THEN
      RETURN ROW('REJECTED_RECOVERY_LINK', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
  END IF;

  -- F2-13: conflict reference, read only (section 11.2, DL-074). D = other generations of the key, any state, with a DIFFERENT digest;
  -- R = the smallest id among the members of D only (same-digest generations never count, whatever their id).
  SELECT g.artifact_generation_id INTO v_ref
    FROM rss.artifact_generation g
   WHERE g.artifact_key = v_key
     AND g.content_digest <> p_content_digest
   ORDER BY g.artifact_generation_id
   LIMIT 1;

  v_new_id := uuidv7();

  IF v_ref IS NULL THEN
    -- F2-14: ordinary registration. F5 is not called, so no rollback boundary.
    INSERT INTO rss.artifact_generation
           (artifact_generation_id, artifact_key, artifact_attempt_id, content_digest, content_digest_alg, byte_length,
            format_contract_id, format_contract_version, payload_locator_ref, payload_storage_generation,
            completeness_class, scope_interval, declared_parent_count, seam_policy_version, seam_reconciliation_result,
            adopted_payload_from_generation_id, recovers_generation_id, verified_at, generation_state)
    VALUES (v_new_id, v_key, p_artifact_attempt_id, p_content_digest, p_content_digest_alg, p_byte_length,
            p_format_contract_id, p_format_contract_version, p_payload_locator_ref, p_payload_storage_generation,
            p_completeness_class, p_scope_interval, v_parent_count, p_seam_policy_version, p_seam_reconciliation_result,
            NULL, p_recovers_generation_id, p_verified_at, 'DRAFT');
    INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state)
    VALUES (v_new_id, v_key, 1, NULL, 'DRAFT');
    INSERT INTO rss.artifact_parent
           (child_generation_id, artifact_key, parent_ordinal, parent_role, parent_generation_id, parent_artifact_key, parent_content_digest)
    SELECT v_new_id, v_key, sp.parent_ordinal, sp.parent_role, u.gid, sp.parent_artifact_key, sp.parent_content_digest
      FROM rss.artifact_slot_parent sp
      JOIN unnest(p_parent_generation_ids) WITH ORDINALITY AS u(gid, ord) ON u.ord = sp.parent_ordinal
     WHERE sp.artifact_key = v_key;
    RETURN ROW('REGISTERED', p_artifact_attempt_id, v_new_id, v_att_fence, NULL, NULL)::rss.op_result;
  END IF;

  -- F2-15: conflict path. The candidate inserts and the nested F5 call form ONE atomic sub-operation (section 13.2). The handler catches only the
  -- private sentinel SQLSTATE R6701; every other error propagates unchanged.
  BEGIN
    INSERT INTO rss.artifact_generation
           (artifact_generation_id, artifact_key, artifact_attempt_id, content_digest, content_digest_alg, byte_length,
            format_contract_id, format_contract_version, payload_locator_ref, payload_storage_generation,
            completeness_class, scope_interval, declared_parent_count, seam_policy_version, seam_reconciliation_result,
            adopted_payload_from_generation_id, recovers_generation_id, verified_at, generation_state)
    VALUES (v_new_id, v_key, p_artifact_attempt_id, p_content_digest, p_content_digest_alg, p_byte_length,
            p_format_contract_id, p_format_contract_version, p_payload_locator_ref, p_payload_storage_generation,
            p_completeness_class, p_scope_interval, v_parent_count, p_seam_policy_version, p_seam_reconciliation_result,
            NULL, p_recovers_generation_id, p_verified_at, 'DRAFT');
    INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state)
    VALUES (v_new_id, v_key, 1, NULL, 'DRAFT');
    INSERT INTO rss.artifact_parent
           (child_generation_id, artifact_key, parent_ordinal, parent_role, parent_generation_id, parent_artifact_key, parent_content_digest)
    SELECT v_new_id, v_key, sp.parent_ordinal, sp.parent_role, u.gid, sp.parent_artifact_key, sp.parent_content_digest
      FROM rss.artifact_slot_parent sp
      JOIN unnest(p_parent_generation_ids) WITH ORDINALITY AS u(gid, ord) ON u.ord = sp.parent_ordinal
     WHERE sp.artifact_key = v_key;

    v_f5 := rss.open_conflict(v_key, 'CONTENT_DIGEST_MISMATCH', v_new_id, v_ref, NULL, p_artifact_attempt_id);

    IF v_f5.result_code = 'REJECTED_RESTORE_BARRIER' THEN
      RAISE EXCEPTION 'rss: register_generation barrier refusal inside the conflict boundary' USING ERRCODE = 'R6701';
    ELSIF v_f5.result_code IS DISTINCT FROM 'CONFLICT_HOLD' THEN
      RAISE EXCEPTION 'rss: open_conflict returned % to register_generation', v_f5.result_code
        USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  EXCEPTION
    WHEN SQLSTATE 'R6701' THEN
      v_barrier_hit := true;
  END;

  IF v_barrier_hit THEN
    -- Every write of the boundary was rolled back with the sub-block; only the public P0 result is returned.
    RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;
  RETURN ROW('CONFLICT_HOLD', p_artifact_attempt_id, v_new_id, NULL, v_f5.incident_id, NULL)::rss.op_result;
END
$register_generation$;
