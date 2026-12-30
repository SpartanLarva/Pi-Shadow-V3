-- rss.release_conflict_hold (F6). Initial profile, ordinary release of the active conflict hold of one slot.
-- Contract: the R50-C1 writer contract (DL-058, section 7.9 F6, section 9.2) as clarified by DL-069, which accepts the exact R60 proposal
--   reviews/V3-RESEARCH-ARCH-001-R60-F6-RELEASE-CONFLICT-HOLD-CONTRACT-CLARIFICATION-PROPOSAL.md (D-1 to D-7 and the case matrix);
--   DL-063, DL-064 and DL-066 govern the SQLSTATE boundary.
-- STATUS: task V3-RESEARCH-ARCH-001-R61 source. Offline, source-level tests only. Parse and runtime behavior are NOT VERIFIED:
--   no PostgreSQL parse, execution, Lab access or concurrency run was authorized for this task.
-- Scope: this one function. It creates no table, type, index, trigger, role, grant, constraint or reference table.
--   Ownership by rss_owner and the EXECUTE grant to rss_conflict_operator (section 9.2) are existing declarations and are not repeated here.
-- Transaction: runs inside the caller's transaction. There is no COMMIT, no ROLLBACK, no autonomous transaction, no advisory lock and no sleep.
-- Order (DL-069):
--   D-1 P0 barrier, the first statement, before any lock and before any argument check; there is no second barrier check.
--   D-2 invocation-only validation (22023): the four required resolution arguments are not NULL and the disposition is one of the three
--       accepted values. No allow-list for the resolution reason is invented; the reason domain's own input checks run before function entry.
--   D-3 lock the slot (a missing slot raises 23000). D-4 lock the incident, which must belong to the locked slot and have its ENTERED event
--       (otherwise 23000). Lock order: slot, then incident.
--   D-5 projection against the latest slot event (a contradiction raises 23000). D-6 ownership of the active hold (a business refusal returns
--       REJECTED_CONFLICT_HOLD_NOT_ACTIVE; a self-contradicting history raises 23000). D-7 append the RELEASED event, project the slot to OPEN.
-- Result population: P0: result_code only. Both other results: incident_id = p_incident_id; every other field is NULL; no free-text detail.
-- The function never reads, locks or changes a generation, never changes the incident row and has no catch-all exception handler.

CREATE OR REPLACE FUNCTION rss.release_conflict_hold(
  p_artifact_key           rss.digest_bytes,
  p_incident_id            uuid,
  p_resolution_reason      rss.reason_code,
  p_resolution_disposition text,
  p_authority_ref          rss.opaque_ref,
  p_actor_ref              rss.opaque_ref
) RETURNS rss.op_result
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, rss
SET rss.writer_ctx = 'controlled'
AS $release_conflict_hold$
DECLARE
  v_slot_state   text;
  v_inc_key      rss.digest_bytes;
  v_last_seq     integer;
  v_last_kind    text;
  v_last_inc     uuid;
BEGIN
  -- D-1 (P0): restore barrier. Reads only. First statement, before any lock and before any argument validation.
  IF rss.barrier_open() THEN
    RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-2: invocation-only validation (DL-064, DL-066). Pure checks on the arguments, no persisted state, no lock, no write.
  IF p_resolution_reason IS NULL THEN
    RAISE EXCEPTION 'rss: release_conflict_hold requires a resolution reason'
      USING ERRCODE = 'invalid_parameter_value';
  END IF;
  IF p_resolution_disposition IS NULL THEN
    RAISE EXCEPTION 'rss: release_conflict_hold requires a resolution disposition'
      USING ERRCODE = 'invalid_parameter_value';
  END IF;
  IF p_resolution_disposition NOT IN ('IDENTITY_DEFECT_CORRECTED_NEW_KEY', 'NONDETERMINISM_RESOLVED', 'DOCUMENTED_EXCEPTION') THEN
    RAISE EXCEPTION 'rss: release_conflict_hold disposition % is not an accepted disposition', p_resolution_disposition
      USING ERRCODE = 'invalid_parameter_value';
  END IF;
  IF p_authority_ref IS NULL THEN
    RAISE EXCEPTION 'rss: release_conflict_hold requires an authority reference'
      USING ERRCODE = 'invalid_parameter_value';
  END IF;
  IF p_actor_ref IS NULL THEN
    RAISE EXCEPTION 'rss: release_conflict_hold requires an actor reference'
      USING ERRCODE = 'invalid_parameter_value';
  END IF;

  -- D-3: lock the slot first (global order: slot, then incident). A missing slot is a persisted-entity integrity violation.
  SELECT s.slot_state INTO v_slot_state
    FROM rss.artifact_publication_slot s
   WHERE s.artifact_key = p_artifact_key
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: slot of the conflict hold does not exist'
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- D-4: lock the incident under the slot lock. It must exist, belong to the locked slot and have its ENTERED event.
  SELECT i.artifact_key INTO v_inc_key
    FROM rss.artifact_conflict_incident i
   WHERE i.incident_id = p_incident_id
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: incident % does not exist', p_incident_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF v_inc_key IS DISTINCT FROM p_artifact_key THEN
    RAISE EXCEPTION 'rss: incident % does not belong to the locked slot', p_incident_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF NOT EXISTS (SELECT 1
                   FROM rss.artifact_slot_event e
                  WHERE e.artifact_key = p_artifact_key
                    AND e.incident_id = p_incident_id
                    AND e.event_kind = 'CONFLICT_HOLD_ENTERED') THEN
    RAISE EXCEPTION 'rss: incident % has no ENTERED event', p_incident_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- D-5: latest slot event under the slot lock; the projection must agree with it.
  SELECT e.event_seq, e.event_kind, e.incident_id INTO v_last_seq, v_last_kind, v_last_inc
    FROM rss.artifact_slot_event e
   WHERE e.artifact_key = p_artifact_key
   ORDER BY e.event_seq DESC
   LIMIT 1;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: slot has no slot event although incident % has an ENTERED event', p_incident_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  IF v_slot_state = 'OPEN' THEN
    IF v_last_kind IS DISTINCT FROM 'CONFLICT_HOLD_RELEASED' THEN
      RAISE EXCEPTION 'rss: slot is OPEN but its latest event is not RELEASED'
        USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  ELSIF v_slot_state = 'CONFLICT_HOLD' THEN
    IF v_last_kind IS DISTINCT FROM 'CONFLICT_HOLD_ENTERED' THEN
      RAISE EXCEPTION 'rss: slot is in CONFLICT_HOLD but its latest event is not ENTERED'
        USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  ELSE
    RAISE EXCEPTION 'rss: slot state % is not a state of the slot event history', v_slot_state
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- D-6: does the supplied incident own the currently active hold? An OPEN slot, or a hold owned by another incident, is the one
  -- ordinary business refusal (no write).
  IF v_slot_state = 'OPEN' OR v_last_inc IS DISTINCT FROM p_incident_id THEN
    RETURN ROW('REJECTED_CONFLICT_HOLD_NOT_ACTIVE', NULL, NULL, NULL, p_incident_id, NULL)::rss.op_result;
  END IF;
  -- The supplied incident is the latest ENTERED incident of a held slot; it must not also have a RELEASED event (self-contradicting history).
  IF EXISTS (SELECT 1
               FROM rss.artifact_slot_event e
              WHERE e.artifact_key = p_artifact_key
                AND e.incident_id = p_incident_id
                AND e.event_kind = 'CONFLICT_HOLD_RELEASED') THEN
    RAISE EXCEPTION 'rss: incident % is the latest ENTERED incident and already has a RELEASED event', p_incident_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- D-7: append the release event with the supplied resolution fields and project the slot to OPEN, in the caller's transaction.
  INSERT INTO rss.artifact_slot_event
         (artifact_key, event_seq, event_kind, incident_id, resolution_reason_code, resolution_disposition, authority_ref, actor_ref)
  VALUES (p_artifact_key, v_last_seq + 1, 'CONFLICT_HOLD_RELEASED', p_incident_id,
          p_resolution_reason, p_resolution_disposition, p_authority_ref, p_actor_ref);

  UPDATE rss.artifact_publication_slot
     SET slot_state = 'OPEN'
   WHERE artifact_key = p_artifact_key;

  RETURN ROW('CONFLICT_HOLD_RELEASED', NULL, NULL, NULL, p_incident_id, NULL)::rss.op_result;
END
$release_conflict_hold$;
