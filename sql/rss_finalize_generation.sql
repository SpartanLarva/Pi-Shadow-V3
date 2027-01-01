-- rss.finalize_generation  (initial-profile F3)
-- Source contract: reviews/V3-RESEARCH-ARCH-001-R65-R3-F2-F3-SUCCESSOR-CONTRACT-7.md (CONTRACT-7; section and clause numbers below are its),
--   with the Owner decisions DL-072 to DL-076 and DL-081. CONTRACT-7 is PROPOSED text that was not independently reviewed; this source implements it
--   as the task V3-RESEARCH-ARCH-001-R67 implementation reference. It is not an Owner acceptance of the F3 contract.
-- STATUS: source text for the non-production V3 Lab database of task R67. Parse and runtime behavior are reported only by the R67 report and its evidence.
-- Scope: this one function. It creates no table, type, index, trigger, role or grant. The grants (EXECUTE for the dedicated publication role only,
--   none for PUBLIC and none for rss_writer) are in sql/r67_publication_roles_grants.sql. Owner: rss_owner.
-- Transaction: runs inside the caller's transaction. No COMMIT, no ROLLBACK, no autonomous transaction, no advisory lock, no sleep, no EXCEPTION block.
-- Lock order: slot, attempt, then generation rows in ascending id (the candidate FOR UPDATE, its parents FOR SHARE). The generation is first read
--   without a row lock only to learn its slot key and attempt.
-- op_result (accepted mapping, section 2.2): ordinary refusals populate result_code only; FINALIZED returns attempt id, generation id and the attempt
--   fence token; REUSED_FINALIZED returns the attempt id and the id of the existing FINALIZED generation; CONFLICT_HOLD returns the attempt id, the
--   candidate generation id and the incident id; detail_code is always NULL. F3 has no 22023 case.
-- F3 writes nothing before its F5 call, so a non-hold F5 result is returned unchanged (section 12.5).

CREATE OR REPLACE FUNCTION rss.finalize_generation(
  p_artifact_generation_id uuid,
  p_fence_token            bigint
) RETURNS rss.op_result
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, rss
SET rss.writer_ctx = 'controlled'
AS $finalize_generation$
DECLARE
  v_key            rss.digest_bytes;
  v_attempt_id     uuid;
  v_slot_state     text;
  v_slot_fence     bigint;
  v_parent_count   integer;
  v_att_key        rss.digest_bytes;
  v_att_fence      bigint;
  v_att_is_current boolean;
  v_cur_seq        integer;
  v_cur_state      text;
  v_gen            rss.artifact_generation%ROWTYPE;
  v_gen_seq        integer;
  v_ap_count       integer;
  v_ok_count       integer;
  v_fin_id         uuid;
  v_fin_digest     rss.digest_bytes;
  v_f5             rss.op_result;
  r                record;
BEGIN
  -- F3-0 (P0).
  IF rss.barrier_open() THEN
    RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-1: non-locking lookup of the generation, only to learn its slot key and attempt. No row (NULL included) -> REJECTED_NO_SUCH_ATTEMPT (O-7).
  SELECT g.artifact_key, g.artifact_attempt_id INTO v_key, v_attempt_id
    FROM rss.artifact_generation g
   WHERE g.artifact_generation_id = p_artifact_generation_id;
  IF NOT FOUND THEN
    RETURN ROW('REJECTED_NO_SUCH_ATTEMPT', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-2: locks. Slot, then attempt, then generations in ascending id.
  SELECT s.slot_state, s.current_fence, s.parent_count INTO v_slot_state, v_slot_fence, v_parent_count
    FROM rss.artifact_publication_slot s
   WHERE s.artifact_key = v_key
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: slot of generation % is missing', p_artifact_generation_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  SELECT a.artifact_key, a.fence_token, a.is_current INTO v_att_key, v_att_fence, v_att_is_current
    FROM rss.artifact_production_attempt a
   WHERE a.artifact_attempt_id = v_attempt_id
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: attempt of generation % disappeared under the slot lock', p_artifact_generation_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF v_att_key IS DISTINCT FROM v_key THEN
    RAISE EXCEPTION 'rss: attempt of generation % no longer belongs to the locked slot', p_artifact_generation_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  FOR r IN
    SELECT g.artifact_generation_id AS gid
      FROM rss.artifact_generation g
     WHERE g.artifact_generation_id = p_artifact_generation_id
        OR g.artifact_generation_id IN (SELECT ap.parent_generation_id FROM rss.artifact_parent ap WHERE ap.child_generation_id = p_artifact_generation_id)
     ORDER BY g.artifact_generation_id
  LOOP
    IF r.gid = p_artifact_generation_id THEN
      PERFORM 1 FROM rss.artifact_generation g WHERE g.artifact_generation_id = r.gid FOR UPDATE;
    ELSE
      PERFORM 1 FROM rss.artifact_generation g WHERE g.artifact_generation_id = r.gid FOR SHARE;
    END IF;
  END LOOP;

  -- Re-read the candidate under the locks.
  SELECT * INTO v_gen FROM rss.artifact_generation g WHERE g.artifact_generation_id = p_artifact_generation_id;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: generation % disappeared under the locks', p_artifact_generation_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF v_gen.artifact_key IS DISTINCT FROM v_key OR v_gen.artifact_attempt_id IS DISTINCT FROM v_attempt_id THEN
    RAISE EXCEPTION 'rss: generation % no longer matches the locked slot and attempt', p_artifact_generation_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  SELECT t.transition_seq, t.to_state INTO v_cur_seq, v_cur_state
    FROM rss.artifact_attempt_transition t
   WHERE t.artifact_attempt_id = v_attempt_id
   ORDER BY t.transition_seq DESC
   LIMIT 1;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: attempt % has no transition history', v_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- F3-3: the supplied token must equal the attempt's own fence_token. NULL never matches.
  IF p_fence_token IS DISTINCT FROM v_att_fence THEN
    RETURN ROW('STALE_FENCE', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-4: exact finalized replay. After the fence check and before every state check, so a repeat after success is not refused.
  IF v_gen.generation_state = 'FINALIZED' AND v_cur_state = 'SUCCEEDED' THEN
    RETURN ROW('FINALIZED', v_attempt_id, p_artifact_generation_id, v_att_fence, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-5: attempt state.
  IF v_att_is_current IS NOT TRUE OR v_cur_state IS DISTINCT FROM 'RUNNING' THEN
    RETURN ROW('REJECTED_ATTEMPT_NOT_RUNNING', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-6: slot state.
  IF v_slot_state <> 'OPEN' THEN
    RETURN ROW('REJECTED_SLOT_NOT_OPEN', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-7: slot fence (defensive staleness guard).
  IF p_fence_token <> v_slot_fence THEN
    RETURN ROW('STALE_FENCE', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-8: generation state.
  IF v_gen.generation_state <> 'DRAFT' THEN
    RETURN ROW('REJECTED_GENERATION_NOT_DRAFT', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-9: parent lineage. A parent-row set that disagrees with declared_parent_count is an integrity fault; a set that disagrees with the slot,
  -- or a parent that is no longer FINALIZED with the recorded key and digest, is a business refusal.
  SELECT count(*) INTO v_ap_count FROM rss.artifact_parent ap WHERE ap.child_generation_id = p_artifact_generation_id;
  IF v_ap_count <> v_gen.declared_parent_count THEN
    RAISE EXCEPTION 'rss: generation % has % parent rows, declared_parent_count is %', p_artifact_generation_id, v_ap_count, v_gen.declared_parent_count
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF v_ap_count <> v_parent_count THEN
    RETURN ROW('REJECTED_PARENT_NOT_FINALIZED', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;
  SELECT count(*) INTO v_ok_count
    FROM rss.artifact_parent ap
    JOIN rss.artifact_generation pg
      ON pg.artifact_generation_id = ap.parent_generation_id
     AND pg.artifact_key           = ap.parent_artifact_key
     AND pg.content_digest         = ap.parent_content_digest
     AND pg.generation_state       = 'FINALIZED'
   WHERE ap.child_generation_id = p_artifact_generation_id;
  IF v_ok_count <> v_ap_count THEN
    RETURN ROW('REJECTED_PARENT_NOT_FINALIZED', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-10: eligibility. The table CHECK stays the last line of defence; it must never be the first.
  IF v_gen.completeness_class = 'PARTIAL'
     OR (v_gen.completeness_class = 'COMPOSED' AND v_gen.seam_reconciliation_result IS DISTINCT FROM 'RECONCILED') THEN
    RETURN ROW('REJECTED_INCOMPLETE_ARTIFACT', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- F3-11: decision tree. F = the slot's FINALIZED generation, if any (at most one, by artifact_generation_one_finalized_ux).
  SELECT g.artifact_generation_id, g.content_digest INTO v_fin_id, v_fin_digest
    FROM rss.artifact_generation g
   WHERE g.artifact_key = v_key AND g.generation_state = 'FINALIZED';

  IF v_fin_id IS NULL THEN
    -- 12.3: first finalization; three writes in the caller's transaction.
    SELECT t.transition_seq INTO v_gen_seq
      FROM rss.artifact_generation_transition t
     WHERE t.artifact_generation_id = p_artifact_generation_id
     ORDER BY t.transition_seq DESC
     LIMIT 1;
    IF NOT FOUND THEN
      RAISE EXCEPTION 'rss: generation % has no transition history', p_artifact_generation_id
        USING ERRCODE = 'integrity_constraint_violation';
    END IF;
    INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state)
    VALUES (p_artifact_generation_id, v_key, v_gen_seq + 1, 'DRAFT', 'FINALIZED');
    UPDATE rss.artifact_generation
       SET generation_state = 'FINALIZED'
     WHERE artifact_generation_id = p_artifact_generation_id;
    INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state, reason_code)
    VALUES (v_attempt_id, v_cur_seq + 1, 'RUNNING', 'SUCCEEDED', NULL);
    UPDATE rss.artifact_production_attempt
       SET is_current = false
     WHERE artifact_attempt_id = v_attempt_id;
    RETURN ROW('FINALIZED', v_attempt_id, p_artifact_generation_id, v_att_fence, NULL, NULL)::rss.op_result;
  END IF;

  IF v_fin_digest = v_gen.content_digest THEN
    -- 12.4: same digest; nothing is written.
    RETURN ROW('REUSED_FINALIZED', v_attempt_id, v_fin_id, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- 12.5: different digest. F5 is called inline; F3 has written nothing, so any non-hold F5 result is returned unchanged.
  v_f5 := rss.open_conflict(v_key, 'CONTENT_DIGEST_MISMATCH', p_artifact_generation_id, v_fin_id, NULL, v_attempt_id);
  IF v_f5.result_code IS DISTINCT FROM 'CONFLICT_HOLD' THEN
    RETURN ROW(v_f5.result_code, NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;
  RETURN ROW('CONFLICT_HOLD', v_attempt_id, p_artifact_generation_id, NULL, v_f5.incident_id, NULL)::rss.op_result;
END
$finalize_generation$;
