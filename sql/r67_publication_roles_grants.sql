-- R67 (DL-081 S-4, DL-085): roles and EXECUTE grants for rss.register_generation, rss.finalize_generation and rss.register_kind_contract.
-- STATUS: source text for the non-production V3 Lab database of task R67. Privilege behavior is reported only by the R67 report and its evidence.
-- Run by the cluster bootstrap superuser of the isolated V3 Lab cluster, in its own session, after the three functions exist and are owned by rss_owner.
-- Roles are cluster-level. Both new roles are NOLOGIN, NOSUPERUSER, NOCREATEDB, NOCREATEROLE, (no members), NOREPLICATION, NOBYPASSRLS.
-- S-4 (R66-R2 section 6.4):
--   * F2/F3 are owned by rss_owner, a non-login, non-superuser role. No application role is a member of rss_owner and none can SET ROLE to it.
--   * rss_publication is the sole principal with EXECUTE on F2/F3. PUBLIC and rss_writer have none. rss_publication has no membership relation with any
--     other application role in either direction.
--   * rss_kind_registrar is the sole principal with EXECUTE on the kind-contract writer. It has the same isolation.
--   * No ALTER DEFAULT PRIVILEGES is issued. Grants of F1/F4/F5/F6 to rss_writer are not touched.
-- Administrative powers (superuser, CREATEROLE holders, object owners) are not eliminated and are only reported by the R67 catalog checks (CAT-1e).
\set ON_ERROR_STOP on

CREATE ROLE rss_publication     NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS;
CREATE ROLE rss_kind_registrar  NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS;

SET ROLE rss_owner;
-- PostgreSQL grants EXECUTE on a new function to PUBLIC by default; it is revoked explicitly for each of the three functions.
REVOKE ALL ON FUNCTION rss.register_generation(uuid, bigint, rss.digest_bytes, rss.digest_alg_id, bigint, rss.opaque_ref, rss.version_label,
                                               rss.opaque_ref, rss.opaque_ref, text, tstzrange, rss.version_label, text, uuid[], uuid, timestamptz)
  FROM PUBLIC, rss_writer;
REVOKE ALL ON FUNCTION rss.finalize_generation(uuid, bigint) FROM PUBLIC, rss_writer;
REVOKE ALL ON FUNCTION rss.register_kind_contract(rss.opaque_ref, rss.version_label, boolean, boolean, rss.version_label, rss.digest_bytes,
                                                  rss.digest_alg_id, text, boolean, rss.opaque_ref, rss.version_label, rss.digest_bytes, rss.opaque_ref)
  FROM PUBLIC, rss_writer;

GRANT USAGE ON SCHEMA rss TO rss_publication, rss_kind_registrar;
GRANT EXECUTE ON FUNCTION rss.register_generation(uuid, bigint, rss.digest_bytes, rss.digest_alg_id, bigint, rss.opaque_ref, rss.version_label,
                                                  rss.opaque_ref, rss.opaque_ref, text, tstzrange, rss.version_label, text, uuid[], uuid, timestamptz)
  TO rss_publication;
GRANT EXECUTE ON FUNCTION rss.finalize_generation(uuid, bigint) TO rss_publication;
GRANT EXECUTE ON FUNCTION rss.register_kind_contract(rss.opaque_ref, rss.version_label, boolean, boolean, rss.version_label, rss.digest_bytes,
                                                     rss.digest_alg_id, text, boolean, rss.opaque_ref, rss.version_label, rss.digest_bytes, rss.opaque_ref)
  TO rss_kind_registrar;
RESET ROLE;
