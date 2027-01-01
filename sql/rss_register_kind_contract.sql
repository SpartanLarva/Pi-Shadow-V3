-- rss.register_kind_contract  (the ONE controlled writer path for rss.artifact_kind_contract rows; task V3-RESEARCH-ARCH-001-R67)
-- Authority: DL-079 (i) ("one controlled, reviewed writer path for kind-contract records"), DL-084 (D-4: canonicalization column), DL-085, DL-081 (S-4).
-- STATUS: source text for the non-production V3 Lab database of task R67. Parse and runtime behavior are reported only by the R67 report and its evidence.
-- Scope: this one function. It creates no table, type, index, trigger or role, and it changes no other object. The table is immutable: the existing
--   triggers deny UPDATE, DELETE and TRUNCATE; this function only INSERTs. Owner: rss_owner. EXECUTE goes only to the dedicated kind-registrar role
--   (sql/r67_publication_roles_grants.sql); none for PUBLIC, rss_writer or the publication role.
-- What the database checks: argument shape, the digest length (32 octets), the canonicalization identifier (L2-CANON-1 only), the all-or-none
--   format columns, the table keys and the existing incremental-contract checks. What it CANNOT check: that definition_digest is the SHA-256 of the
--   canonical semantic bytes of a definition file; that is an independent recomputation step (R67 evidence), not a database property.
-- Result codes (implementation choice, not contract text): REGISTERED (new row written); REPLAYED (an identical row already exists, nothing written);
--   REJECTED_KIND_CONTRACT_EXISTS (a row with the same key but different content exists; the immutable row is never changed);
--   REJECTED_RESTORE_BARRIER (P0). result_code only; every other op_result field is NULL.
-- Named invalid-argument cases (22023), checked after P0 and before any write: P_REQUIRED_ARGUMENT_NULL (id, version, stage_bearing,
--   supports_incremental, spec_binding, the four format arguments), P_DIGEST_LENGTH_MISMATCH, P_CANONICALIZATION_UNKNOWN, P_SPEC_BINDING_UNKNOWN.

CREATE OR REPLACE FUNCTION rss.register_kind_contract(
  p_artifact_kind_id             rss.opaque_ref,
  p_contract_version             rss.version_label,
  p_stage_bearing                boolean,
  p_supports_incremental         boolean,
  p_incremental_contract_version rss.version_label,
  p_incremental_contract_digest  rss.digest_bytes,
  p_incremental_digest_alg       rss.digest_alg_id,
  p_spec_binding                 text,
  p_may_be_outcome_evidence      boolean,
  p_format_contract_id           rss.opaque_ref,
  p_format_contract_version      rss.version_label,
  p_definition_digest            rss.digest_bytes,
  p_canonicalization             rss.opaque_ref
) RETURNS rss.op_result
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, rss
SET rss.writer_ctx = 'controlled'
AS $register_kind_contract$
DECLARE
  v_row rss.artifact_kind_contract%ROWTYPE;
BEGIN
  IF rss.barrier_open() THEN
    RETURN ROW('REJECTED_RESTORE_BARRIER', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  IF p_artifact_kind_id IS NULL OR p_contract_version IS NULL OR p_stage_bearing IS NULL OR p_supports_incremental IS NULL
     OR p_spec_binding IS NULL OR p_may_be_outcome_evidence IS NULL OR p_format_contract_id IS NULL OR p_format_contract_version IS NULL
     OR p_definition_digest IS NULL OR p_canonicalization IS NULL THEN
    RAISE EXCEPTION 'rss: register_kind_contract P_REQUIRED_ARGUMENT_NULL' USING ERRCODE = '22023';
  END IF;
  IF octet_length(p_definition_digest) <> 32 THEN
    RAISE EXCEPTION 'rss: register_kind_contract P_DIGEST_LENGTH_MISMATCH' USING ERRCODE = '22023';
  END IF;
  IF p_canonicalization <> 'L2-CANON-1' THEN
    RAISE EXCEPTION 'rss: register_kind_contract P_CANONICALIZATION_UNKNOWN' USING ERRCODE = '22023';
  END IF;
  IF p_spec_binding NOT IN ('SPEC_BOUND', 'SPEC_NOT_APPLICABLE') THEN
    RAISE EXCEPTION 'rss: register_kind_contract P_SPEC_BINDING_UNKNOWN' USING ERRCODE = '22023';
  END IF;

  -- Serialize writers of the same kind key, then decide replay / conflict / insert. The row is immutable, so the comparison cannot go stale.
  PERFORM pg_advisory_xact_lock(hashtextextended('rss.register_kind_contract:' || p_artifact_kind_id || ':' || p_contract_version, 0));
  SELECT * INTO v_row
    FROM rss.artifact_kind_contract k
   WHERE k.artifact_kind_id = p_artifact_kind_id AND k.contract_version = p_contract_version;
  IF FOUND THEN
    IF v_row.stage_bearing                IS NOT DISTINCT FROM p_stage_bearing
       AND v_row.supports_incremental     IS NOT DISTINCT FROM p_supports_incremental
       AND v_row.incremental_contract_version IS NOT DISTINCT FROM p_incremental_contract_version
       AND v_row.incremental_contract_digest  IS NOT DISTINCT FROM p_incremental_contract_digest
       AND v_row.incremental_digest_alg   IS NOT DISTINCT FROM p_incremental_digest_alg
       AND v_row.spec_binding             IS NOT DISTINCT FROM p_spec_binding
       AND v_row.may_be_outcome_evidence  IS NOT DISTINCT FROM p_may_be_outcome_evidence
       AND v_row.format_contract_id       IS NOT DISTINCT FROM p_format_contract_id
       AND v_row.format_contract_version  IS NOT DISTINCT FROM p_format_contract_version
       AND v_row.definition_digest        IS NOT DISTINCT FROM p_definition_digest
       AND v_row.canonicalization         IS NOT DISTINCT FROM p_canonicalization THEN
      RETURN ROW('REPLAYED', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
    END IF;
    RETURN ROW('REJECTED_KIND_CONTRACT_EXISTS', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
  END IF;

  INSERT INTO rss.artifact_kind_contract
         (artifact_kind_id, contract_version, stage_bearing, supports_incremental, incremental_contract_version,
          incremental_contract_digest, incremental_digest_alg, spec_binding, may_be_outcome_evidence,
          format_contract_id, format_contract_version, definition_digest, canonicalization)
  VALUES (p_artifact_kind_id, p_contract_version, p_stage_bearing, p_supports_incremental, p_incremental_contract_version,
          p_incremental_contract_digest, p_incremental_digest_alg, p_spec_binding, p_may_be_outcome_evidence,
          p_format_contract_id, p_format_contract_version, p_definition_digest, p_canonicalization);
  RETURN ROW('REGISTERED', NULL, NULL, NULL, NULL, NULL)::rss.op_result;
END
$register_kind_contract$;
