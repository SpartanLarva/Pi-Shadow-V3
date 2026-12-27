-- R49 TEST-ONLY FIXTURE, PART 2 (restore-barrier tables, guard functions, trigger attachments, applied BEFORE F4 is loaded).
-- Copied programmatically from the R47-C2 design text; "[contract line N]" refers to that file. Nothing is invented.
-- DEVIATION (declared): the contract's immutability loop (section 7.3 item 1) names 21 relations; only relations that exist in this fixture are listed.
\set ON_ERROR_STOP on
SET ROLE rss_owner;

-- [contract line 909: table restore_barrier]
CREATE TABLE rss.restore_barrier (
  restore_operation_id     uuid           PRIMARY KEY DEFAULT uuidv7(),
  external_checkpoint_ref  rss.opaque_ref NOT NULL,       -- opaque audit reference handed in by the external selector
  external_selection_ref   rss.opaque_ref NOT NULL,       -- opaque audit reference; neither is ever read to choose a checkpoint
  opened_at                timestamptz    NOT NULL DEFAULT clock_timestamp()
);

-- [contract line 916: table restore_barrier_event]
CREATE TABLE rss.restore_barrier_event (
  restore_operation_id uuid           NOT NULL REFERENCES rss.restore_barrier (restore_operation_id),
  event_seq            integer        NOT NULL CHECK (event_seq >= 1),
  event_kind           text           NOT NULL CHECK (event_kind IN ('DATABASE_RESTORE_COMPLETE','ARTIFACT_RESTORE_COMPLETE','RECONCILIATION_CLOSED')),
  evidence_ref         rss.opaque_ref,
  recorded_at          timestamptz    NOT NULL DEFAULT clock_timestamp(),
  PRIMARY KEY (restore_operation_id, event_seq),
  UNIQUE (restore_operation_id, event_kind)
);

-- [contract line 1108: function deny_mutation]
CREATE FUNCTION rss.deny_mutation() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  RAISE EXCEPTION 'rss: % on %.% is not permitted (append-only)', TG_OP, TG_TABLE_SCHEMA, TG_TABLE_NAME
    USING ERRCODE = 'integrity_constraint_violation';
END $$;

-- [contract line 1115: function edge_allowed]
CREATE FUNCTION rss.edge_allowed(p_family text, p_from text, p_to text) RETURNS boolean
LANGUAGE sql IMMUTABLE AS $$
  SELECT EXISTS (
    SELECT 1 FROM (VALUES
      ('cycle',    NULL,'OPEN'), ('cycle','OPEN','CONFIRMATORY'), ('cycle','OPEN','CLOSED'),
      ('cycle','CONFIRMATORY','CLOSED'), ('cycle','OPEN','ABORTED'), ('cycle','CONFIRMATORY','ABORTED'),
      ('attempt',  NULL,'CREATED'), ('attempt','CREATED','RUNNING'), ('attempt','RUNNING','SUCCEEDED'),
      ('attempt','CREATED','FAILED'), ('attempt','CREATED','ABORTED'),
      ('attempt','RUNNING','FAILED'), ('attempt','RUNNING','ABORTED'),
      ('generation',NULL,'DRAFT'), ('generation','DRAFT','FINALIZED'), ('generation','DRAFT','QUARANTINED'),
      ('generation','DRAFT','INVALIDATED'), ('generation','FINALIZED','SUPERSEDED'),
      ('generation','FINALIZED','INVALIDATED'), ('generation','FINALIZED','QUARANTINED')
    ) AS e(fam, f, t)
    WHERE e.fam = p_family AND e.f IS NOT DISTINCT FROM p_from AND e.t = p_to)
$$;

-- [contract line 1135: function guard_transition_chain]
CREATE FUNCTION rss.guard_transition_chain() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE
  v_family text := TG_ARGV[0];
  v_idcol  text := TG_ARGV[1];
  v_parent uuid := (to_jsonb(NEW) ->> TG_ARGV[1])::uuid;
  v_seq    int;
  v_state  text;
BEGIN
  EXECUTE format('SELECT transition_seq, to_state FROM %s WHERE %I = $1 ORDER BY transition_seq DESC LIMIT 1',
                 TG_RELID::regclass, v_idcol) INTO v_seq, v_state USING v_parent;
  IF NEW.transition_seq IS DISTINCT FROM COALESCE(v_seq, 0) + 1
     OR NEW.from_state  IS DISTINCT FROM v_state
     OR NOT rss.edge_allowed(v_family, v_state, NEW.to_state) THEN
    RAISE EXCEPTION 'rss: illegal % transition % -> % (seq %)', v_family, v_state, NEW.to_state, NEW.transition_seq
      USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NEW;
END $$;

-- [contract line 1156: function guard_projection]
CREATE FUNCTION rss.guard_projection() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
  IF current_setting('rss.writer_ctx', true) IS DISTINCT FROM 'controlled' THEN
    RAISE EXCEPTION 'rss: direct update of % is not permitted', TG_TABLE_NAME USING ERRCODE = 'insufficient_privilege';
  END IF;
  IF TG_TABLE_NAME = 'artifact_publication_slot' THEN
    IF (to_jsonb(NEW) - 'slot_state' - 'current_fence') <> (to_jsonb(OLD) - 'slot_state' - 'current_fence')
       OR NEW.current_fence < OLD.current_fence THEN
      RAISE EXCEPTION 'rss: slot identity is immutable' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  ELSIF TG_TABLE_NAME = 'artifact_production_attempt' THEN
    IF (to_jsonb(NEW) - 'is_current') <> (to_jsonb(OLD) - 'is_current') OR (NEW.is_current AND NOT OLD.is_current) THEN
      RAISE EXCEPTION 'rss: attempt row is immutable except is_current true->false' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  ELSIF TG_TABLE_NAME = 'artifact_generation' THEN
    IF (to_jsonb(NEW) - 'generation_state') <> (to_jsonb(OLD) - 'generation_state') THEN
      RAISE EXCEPTION 'rss: generation row is immutable except generation_state' USING ERRCODE = 'integrity_constraint_violation';
    END IF;
  END IF;
  RETURN NEW;
END $$;

-- [contract line 1194: function check_attempt_current_flag]
CREATE FUNCTION rss.check_attempt_current_flag() RETURNS trigger LANGUAGE plpgsql AS $$
DECLARE v_hist text; v_cur boolean;
BEGIN
  -- artifact_production_attempt and artifact_attempt_transition both have a typed artifact_attempt_id.
  SELECT to_state INTO v_hist FROM rss.artifact_attempt_transition WHERE artifact_attempt_id = NEW.artifact_attempt_id ORDER BY transition_seq DESC LIMIT 1;
  SELECT is_current INTO v_cur FROM rss.artifact_production_attempt WHERE artifact_attempt_id = NEW.artifact_attempt_id;
  IF v_cur IS DISTINCT FROM (v_hist IN ('CREATED','RUNNING')) THEN       -- is_current <=> latest state in {CREATED, RUNNING}
    RAISE EXCEPTION 'rss: is_current disagrees with attempt history' USING ERRCODE = 'integrity_constraint_violation';
  END IF;
  RETURN NULL;
END $$;

-- [contract line 1243: function barrier_open]
CREATE FUNCTION rss.barrier_open() RETURNS boolean LANGUAGE sql STABLE AS $$
  SELECT EXISTS (SELECT 1 FROM rss.restore_barrier b
                 WHERE NOT EXISTS (SELECT 1 FROM rss.restore_barrier_event e
                                   WHERE e.restore_operation_id = b.restore_operation_id AND e.event_kind = 'RECONCILIATION_CLOSED'))
$$;

-- [contract lines 1277 and 1278: immutability triggers, reduced relation list]
DO $$ DECLARE t text; BEGIN
  FOREACH t IN ARRAY ARRAY[
    'candidate_cell','cell_disposition','research_spec','research_execution_attempt','artifact_kind_contract',
    'restore_barrier','artifact_attempt_transition','restore_barrier_event']
  LOOP
    EXECUTE format('CREATE TRIGGER %I BEFORE UPDATE OR DELETE ON rss.%I FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation()', t||'_immut_row', t);
    EXECUTE format('CREATE TRIGGER %I BEFORE TRUNCATE ON rss.%I FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation()', t||'_immut_trunc', t);
  END LOOP;
END $$;

-- [contract line 1285: trigger]
CREATE TRIGGER artifact_attempt_chain      BEFORE INSERT ON rss.artifact_attempt_transition  FOR EACH ROW EXECUTE FUNCTION rss.guard_transition_chain('attempt','artifact_attempt_id');

-- [contract line 1289: trigger]
CREATE TRIGGER slot_projection_guard       BEFORE UPDATE ON rss.artifact_publication_slot   FOR EACH ROW EXECUTE FUNCTION rss.guard_projection();

-- [contract line 1290: trigger]
CREATE TRIGGER attempt_projection_guard    BEFORE UPDATE ON rss.artifact_production_attempt FOR EACH ROW EXECUTE FUNCTION rss.guard_projection();

-- [contract line 1292: trigger]
CREATE TRIGGER slot_no_delete       BEFORE DELETE ON rss.artifact_publication_slot   FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();

-- [contract line 1293: trigger]
CREATE TRIGGER attempt_no_delete    BEFORE DELETE ON rss.artifact_production_attempt FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();

-- [contract line 1295: trigger]
CREATE TRIGGER slot_no_trunc        BEFORE TRUNCATE ON rss.artifact_publication_slot   FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();

-- [contract line 1296: trigger]
CREATE TRIGGER attempt_no_trunc     BEFORE TRUNCATE ON rss.artifact_production_attempt FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();

-- [contract line 1301: trigger]
CREATE TRIGGER cycle_no_delete      BEFORE DELETE ON rss.research_cycle FOR EACH ROW EXECUTE FUNCTION rss.deny_mutation();

-- [contract line 1302: trigger]
CREATE TRIGGER cycle_no_trunc       BEFORE TRUNCATE ON rss.research_cycle FOR EACH STATEMENT EXECUTE FUNCTION rss.deny_mutation();

-- [contract line 1310: trigger]
CREATE CONSTRAINT TRIGGER attempt_hist_eq_current  AFTER INSERT ON rss.artifact_attempt_transition DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_attempt_current_flag();

-- [contract line 1311: trigger]
CREATE CONSTRAINT TRIGGER attempt_current_eq_hist  AFTER INSERT OR UPDATE ON rss.artifact_production_attempt DEFERRABLE INITIALLY DEFERRED FOR EACH ROW EXECUTE FUNCTION rss.check_attempt_current_flag();
