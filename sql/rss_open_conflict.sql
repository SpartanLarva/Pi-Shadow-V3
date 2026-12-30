-- rss.open_conflict  (F5, ordinary initial-profile writer)
-- Source contract: reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md
--   (R50-C1 specification, approved by DL-058; sections 6.4, 7.4 and 7.4a (common prologue P0, writer creation, DL-053),
--   7.6 step 8, 7.9 (F5 text), 8 (T5), 9.2 and 10) as clarified by DL-060 and corrected by the two DDL errata of DL-061,
--   and the Owner decisions DL-044 to DL-053, DL-063.
-- STATUS: task V3-RESEARCH-ARCH-001-R59-C2 source (supersedes the R59 argument-before-lock order). Parse and runtime behavior are reported
--   only by the R59 and R59-C2 reports and their evidence. Contract: reviews/V3-RESEARCH-ARCH-001-R59-C2-DL066-DL067-F5-ARGUMENT-AND-ACTIVE-HOLD-CLARIFICATION.md.
-- Scope: this one function. It creates no table, type, index, trigger, role, grant, constraint or reference table.
--   Ownership by rss_owner and the EXECUTE grant to rss_writer (section 9.2) are existing declarations and are not repeated here.
--   The result type rss.op_result, the tables rss.artifact_publication_slot, rss.artifact_production_attempt,
--   rss.artifact_attempt_transition, rss.artifact_conflict_incident and rss.artifact_slot_event, the function
--   rss.barrier_open() and the DEFAULT of the incident public reference are prerequisites defined by the contract.
-- Transaction: runs inside the caller's transaction (T5). There is no COMMIT, no ROLLBACK, no autonomous transaction,
--   no advisory lock and no sleep. A hold is committed by the caller's transaction, also when the calling path reports the conflict.
-- P0: rss.barrier_open() is the first statement, before any lock and before any write. There is no second barrier check.
-- Order (DL-065, DL-066, DL-067): P0 barrier; slot lock (missing slot raises); hold decision under the slot lock (a CONFLICT_HOLD slot whose
--   latest event is not ENTERED raises); with an active hold the incident-only arguments are ignored, otherwise they are validated (22023);
--   optional attempt validation in both paths; first-hold writes; optional attempt closure; return.
-- Lock order (P-05): slot, then the named attempt. F5 never reads or changes a generation row; the two incident foreign keys
--   take only the share locks of the referenced generation rows, after the slot lock is held.
-- Result population (implementation choice; the contract fixes only the name CONFLICT_HOLD and REJECTED_RESTORE_BARRIER):
--   barrier: result_code only. Otherwise result_code CONFLICT_HOLD, incident_id = the new or the existing incident,
--   artifact_attempt_id = p_close_artifact_attempt_id as supplied (NULL when none); every other field is NULL.
-- Faults RAISE (contract section 7.4 item 4 as clarified by DL-064 to DL-067): with no active hold, an unsupported reason and generation ids
--   that do not match the reason (IDENTITY_CONFLICT requires both NULL, CONTENT_DIGEST_MISMATCH requires both non-NULL) use ERRCODE
--   invalid_parameter_value (22023); a missing slot, a missing attempt, an attempt of another slot, an attempt without transition history
--   and a hold without an ENTERED latest event use integrity_constraint_violation (23000). No result code is invented.

CREATE OR REPLACE FUNCTION rss.open_conflict(
  p_artifact_key             rss.digest_bytes,
  p_reason                   rss.reason_code,
  p_observed_generation_id   uuid,
  p_reference_generation_id  uuid,
  p_private_evidence_ref     rss.opaque_ref,
  p_close_artifact_attempt_id uuid DEFAULT NULL
) RETURNS rss.op_result
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, rss
SET rss.writer_ctx = 'controlled'
AS $open_conflict$
DECLARE
  v_slot_state   text;
  v_att_key      rss.digest_bytes;
  v_cur_seq      integer;
  v_cur_state    text;
  v_incident_id  uuid;
  v_last_seq     integer;
  v_last_kind    text;
  v_last_inc     uuid;
  v_hold_active  boolean;
BEGIN
  -- P0: restore barrier. Reads only. First statement, before any lock.
  IF rss.barrier_open() THEN
    RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- Lock the slot first (global order: slot, then attempt). A missing slot is a persisted-entity integrity violation (DL-065).
  SELECT s.slot_state INTO v_slot_state
    FROM rss.artifact_publication_slot s
   WHERE s.artifact_key = p_artifact_key
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: slot of the conflict does not exist'
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- Hold decision, evaluated under the slot lock (DL-067).
  SELECT e.event_seq, e.event_kind, e.incident_id INTO v_last_seq, v_last_kind, v_last_inc
    FROM rss.artifact_slot_event e
   WHERE e.artifact_key = p_artifact_key
   ORDER BY e.event_seq DESC
   LIMIT 1;

  IF v_slot_state = 'CONFLICT_HOLD' THEN
    -- A valid hold is already active and takes precedence over the new incident-only arguments (p_reason, both generation ids,
    -- p_private_evidence_ref): they are neither validated nor looked up nor stored. The existing incident is reused.
    IF NOT FOUND OR v_last_kind IS DISTINCT FROM 'CONFLICT_HOLD_ENTERED' THEN
      RAISE EXCEPTION 'rss: slot is in CONFLICT_HOLD without an ENTERED event as its latest event'
        USING ERRCODE = 'integrity_constraint_violation';
    END IF;
    v_hold_active := true;
    v_incident_id := v_last_inc;
  ELSE
    v_hold_active := false;
    -- No hold: argument-only rules of the incident (section 7.9 F5; DL-066), before the optional attempt lock. No write yet.
    IF p_reason IS DISTINCT FROM 'IDENTITY_CONFLICT' AND p_reason IS DISTINCT FROM 'CONTENT_DIGEST_MISMATCH' THEN
      RAISE EXCEPTION 'rss: open_conflict reason % is not an incident reason', p_reason
        USING ERRCODE = 'invalid_parameter_value';
    END IF;
    IF p_reason = 'IDENTITY_CONFLICT' AND (p_observed_generation_id IS NOT NULL OR p_reference_generation_id IS NOT NULL) THEN
      RAISE EXCEPTION 'rss: IDENTITY_CONFLICT requires both generation ids to be NULL'
        USING ERRCODE = 'invalid_parameter_value';
    END IF;
    IF p_reason = 'CONTENT_DIGEST_MISMATCH' AND (p_observed_generation_id IS NULL OR p_reference_generation_id IS NULL) THEN
      RAISE EXCEPTION 'rss: CONTENT_DIGEST_MISMATCH requires both generation ids'
        USING ERRCODE = 'invalid_parameter_value';
    END IF;
  END IF;

  -- Optional attempt closure, validated in BOTH paths: lock the named attempt under the slot lock and read its latest state.
  -- It must exist (DL-065), belong to the locked slot (DL-065) and have transition history.
  IF p_close_artifact_attempt_id IS NOT NULL THEN
    SELECT a.artifact_key INTO v_att_key
      FROM rss.artifact_production_attempt a
     WHERE a.artifact_attempt_id = p_close_artifact_attempt_id
       FOR UPDATE;
    IF NOT FOUND THEN
      RAISE EXCEPTION 'rss: attempt % to close does not exist', p_close_artifact_attempt_id
        USING ERRCODE = 'integrity_constraint_violation';
    END IF;
    IF v_att_key IS DISTINCT FROM p_artifact_key THEN
      RAISE EXCEPTION 'rss: attempt % does not belong to the locked slot', p_close_artifact_attempt_id
        USING ERRCODE = 'integrity_constraint_violation';
    END IF;
    SELECT t.transition_seq, t.to_state INTO v_cur_seq, v_cur_state
      FROM rss.artifact_attempt_transition t
     WHERE t.artifact_attempt_id = p_close_artifact_attempt_id
     ORDER BY t.transition_seq DESC
     LIMIT 1;
    IF NOT FOUND THEN
      RAISE EXCEPTION 'rss: attempt % has no transition history', p_close_artifact_attempt_id
        USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  END IF;

  IF NOT v_hold_active THEN
    -- First hold: incident (public reference generated by the column DEFAULT, never supplied), ENTERED event, slot projection.
    -- Reached only after the argument rules and the optional attempt validation.
    INSERT INTO rss.artifact_conflict_incident
           (artifact_key, reason_code, observed_generation_id, reference_generation_id, private_evidence_ref)
    VALUES (p_artifact_key, p_reason, p_observed_generation_id, p_reference_generation_id, p_private_evidence_ref)
    RETURNING incident_id INTO v_incident_id;

    INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id)
    VALUES (p_artifact_key, COALESCE(v_last_seq, 0) + 1, 'CONFLICT_HOLD_ENTERED', v_incident_id);

    UPDATE rss.artifact_publication_slot
       SET slot_state = 'CONFLICT_HOLD'
     WHERE artifact_key = p_artifact_key;
  END IF;

  -- Attempt closure, also when the hold was already active: only a CREATED or RUNNING attempt is closed (ABORTED with the fixed
  -- internal reason; no fence parameter). A terminal attempt is not changed.
  IF p_close_artifact_attempt_id IS NOT NULL AND v_cur_state IN ('CREATED', 'RUNNING') THEN
    INSERT INTO rss.artifact_attempt_transition
           (artifact_attempt_id, transition_seq, from_state, to_state, reason_code)
    VALUES (p_close_artifact_attempt_id, v_cur_seq + 1, v_cur_state, 'ABORTED', 'CONFLICT_HOLD_OPENED');

    UPDATE rss.artifact_production_attempt
       SET is_current = false
     WHERE artifact_attempt_id = p_close_artifact_attempt_id;
  END IF;

  RETURN ROW('CONFLICT_HOLD', p_close_artifact_attempt_id, NULL, NULL, v_incident_id, NULL)::rss.op_result;
END
$open_conflict$;
