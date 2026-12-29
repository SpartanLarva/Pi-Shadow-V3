-- rss.transition_artifact_attempt  (ordinary initial-profile F4)
-- Source contract: reviews/V3-RESEARCH-ARCH-001-R47-C2-D2-F4-WRITER-CONTEXT-BOOTSTRAP-F1-CORRECTIONS-CARRIED-FORWARD.md
--   (current R50-C1 specification, approved by DL-058; sections 6.2, 7.1, 7.4, 7.4a, 7.9, 7.9a C to F, 8 T2, 9.1 to 9.2,
--   9.2a and 10; sections 7.4a, 9.2a and 10 hold the DL-053 writer-context bootstrap prerequisite)
--   and Owner decisions DL-044 to DL-053.
-- STATUS (historical, as written by R48 on 2026-12-27): source artifact only. NOT PARSED, NOT EXECUTED: no database was available for this task.
-- STATUS update (R55, 2026-12-28; R55-C1-R1 traceability correction; comment only, no executable text changed). Later evidence is reported evidence
--   and was not re-run here:
--   R49 (2026-12-27) reports executing this unchanged function, on one disposable PostgreSQL 18.7 cluster, against a reduced test-only fixture
--   derived from the predecessor R47-C2 specification (before the R50-C1 approval under DL-058), covering the behavior matrix and concurrency
--   checks (88 of 88 reported checks); its independent review is PASS WITH LIMITATIONS. This is not an execution of the complete current R50-C1
--   design. Raw terminal output and harness JSON were not retained.
--   R51 (2026-12-27) reports the DL-053 installation sequence and successful creation of this function as rss_owner after the DL-053 parameter
--   grant; it did not invoke the function and did not retest runtime behavior.
--   Neither establishes the complete schema, the other writers (F1 to F3, F5), another PostgreSQL version, another isolation level or a
--   production role layout.
--   Reports: handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R49-REPORT.md and handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R51-REPORT.md
-- Scope: this one function. It creates no table, type, index, trigger, role, grant, constraint or reference table.
--   Ownership by rss_owner and the EXECUTE grant to rss_writer are the existing declarations of section 9.2 of the
--   contract; they are not repeated or changed here. The result type rss.op_result, the tables
--   rss.artifact_publication_slot, rss.artifact_production_attempt, rss.artifact_attempt_transition and the function
--   rss.barrier_open() are prerequisites defined by the contract and are not defined here.
-- Transaction: runs inside the caller's transaction (T2). There is no COMMIT, no ROLLBACK, no autonomous transaction,
--   no advisory lock and no sleep. Every rejection and the replay are read-only.
-- Lock order: slot, then attempt (contract P-05). The attempt is first read WITHOUT a row lock only to learn its slot key.
-- The fence is a staleness guard, not an authorization.
-- op_result population (implementation choice; the contract fixes only result_code): result_code, and
--   artifact_attempt_id echoing the argument for results R3 to R9; every other field is NULL.

CREATE OR REPLACE FUNCTION rss.transition_artifact_attempt(
  p_artifact_attempt_id uuid,
  p_fence_token         bigint,
  p_to_state            text,
  p_reason              rss.reason_code
) RETURNS rss.op_result
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, rss
SET rss.writer_ctx = 'controlled'
AS $transition_artifact_attempt$
DECLARE
  v_slot_key     rss.digest_bytes;
  v_slot_state   text;
  v_slot_fence   bigint;
  v_att_key      rss.digest_bytes;
  v_att_fence    bigint;
  v_att_is_current boolean;
  v_cur_seq      integer;
  v_cur_state    text;
  v_cur_reason   rss.reason_code;
  v_edge_ok      boolean;
  v_reason_ok    boolean;
BEGIN
  -- D-1 (R1): restore barrier. Reads only.
  IF rss.barrier_open() THEN
    RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-2 (a): non-locking lookup of the attempt, only to learn its slot key. No row -> R2.
  SELECT a.artifact_key INTO v_slot_key
    FROM rss.artifact_production_attempt a
   WHERE a.artifact_attempt_id = p_artifact_attempt_id;
  IF NOT FOUND THEN
    RETURN ROW('REJECTED_NO_SUCH_ATTEMPT', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-2 (b): lock the slot first (global order: slot, then attempt).
  SELECT s.slot_state, s.current_fence INTO v_slot_state, v_slot_fence
    FROM rss.artifact_publication_slot s
   WHERE s.artifact_key = v_slot_key
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: slot of attempt % is missing', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- D-2 (c): lock the attempt and re-read it under the slot lock, together with its latest transition.
  SELECT a.artifact_key, a.fence_token, a.is_current INTO v_att_key, v_att_fence, v_att_is_current
    FROM rss.artifact_production_attempt a
   WHERE a.artifact_attempt_id = p_artifact_attempt_id
     FOR UPDATE;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: attempt % disappeared under the slot lock', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- D-2 (d): revalidate the attempt-to-slot relationship. A mismatch is an integrity fault, not a result code.
  IF v_att_key IS DISTINCT FROM v_slot_key THEN
    RAISE EXCEPTION 'rss: attempt % no longer belongs to the locked slot', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  SELECT t.transition_seq, t.to_state, t.reason_code INTO v_cur_seq, v_cur_state, v_cur_reason
    FROM rss.artifact_attempt_transition t
   WHERE t.artifact_attempt_id = p_artifact_attempt_id
   ORDER BY t.transition_seq DESC
   LIMIT 1;
  IF NOT FOUND THEN
    RAISE EXCEPTION 'rss: attempt % has no transition history', p_artifact_attempt_id
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;

  -- D-3 (R3): the supplied token must equal the attempt's own fence_token. NULL never matches.
  IF p_fence_token IS DISTINCT FROM v_att_fence THEN
    RETURN ROW('STALE_FENCE', p_artifact_attempt_id, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-4 (R4 / R5): terminal repeat, evaluated BEFORE edge and reason validation (DL-045, DL-049).
  -- Applies to SUCCEEDED (recorded reason NULL), FAILED and ABORTED, including a reason recorded by F5.
  -- The comparison is null-safe. No write in either outcome.
  IF v_cur_state IN ('SUCCEEDED', 'FAILED', 'ABORTED') AND v_cur_state = p_to_state THEN
    IF p_reason IS NOT DISTINCT FROM v_cur_reason THEN
      RETURN ROW('REPLAYED_TERMINAL_STATE', p_artifact_attempt_id, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
    RETURN ROW('REJECTED_REASON_MISMATCH', p_artifact_attempt_id, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-5 (R6): F4 first-write edges only. RUNNING -> SUCCEEDED is written only inside F3/F3R and is not an F4 edge.
  -- A NULL or unknown target makes the expression NULL or false; IS NOT TRUE rejects both.
  v_edge_ok := (v_cur_state = 'CREATED' AND p_to_state IN ('RUNNING', 'FAILED', 'ABORTED'))
            OR (v_cur_state = 'RUNNING' AND p_to_state IN ('FAILED', 'ABORTED'));
  IF v_edge_ok IS NOT TRUE THEN
    RETURN ROW('REJECTED_ILLEGAL_EDGE', p_artifact_attempt_id, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-6 (R7): caller reason allow-list, enforced inside this function (DL-047, DL-051, DL-052).
  -- Only values supplied by a caller are accepted; F5's internal CONFLICT_HOLD_OPENED is not one of them.
  v_reason_ok := CASE p_to_state
                   WHEN 'RUNNING' THEN p_reason IS NULL
                   WHEN 'FAILED'  THEN p_reason IS NOT DISTINCT FROM 'EXECUTION_FAILED'
                   WHEN 'ABORTED' THEN p_reason IS NOT DISTINCT FROM 'EXECUTION_ABORTED'
                 END;
  IF v_reason_ok IS NOT TRUE THEN
    RETURN ROW('REJECTED_REASON_NOT_ALLOWED', p_artifact_attempt_id, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-7 (R8): starting work is rejected while the slot is in CONFLICT_HOLD (DL-050).
  -- Closing edges are not rejected here; they stay permitted during a hold.
  IF p_to_state = 'RUNNING' AND v_slot_state = 'CONFLICT_HOLD' THEN
    RETURN ROW('REJECTED_CONFLICT_HOLD', p_artifact_attempt_id, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-8 (R3): defensive current-fence check for CREATED -> RUNNING.
  IF p_to_state = 'RUNNING' AND p_fence_token IS DISTINCT FROM v_slot_fence THEN
    RETURN ROW('STALE_FENCE', p_artifact_attempt_id, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  -- D-9 (R9): append exactly one transition; a closing edge clears is_current in the same transaction.
  INSERT INTO rss.artifact_attempt_transition
         (artifact_attempt_id, transition_seq, from_state, to_state, reason_code)
  VALUES (p_artifact_attempt_id, v_cur_seq + 1, v_cur_state, p_to_state, p_reason);

  IF p_to_state IN ('FAILED', 'ABORTED') THEN
    UPDATE rss.artifact_production_attempt
       SET is_current = false
     WHERE artifact_attempt_id = p_artifact_attempt_id;
  END IF;

  RETURN ROW('TRANSITION_APPLIED', p_artifact_attempt_id, NULL, NULL, NULL, NULL)::rss.op_result;
END
$transition_artifact_attempt$;
