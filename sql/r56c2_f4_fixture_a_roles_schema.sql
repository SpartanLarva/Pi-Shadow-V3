-- PROPOSED DRAFT — NOT EXECUTED — NOT APPROVED.
CREATE ROLE rss_owner             NOLOGIN;   -- owns objects; owns SECURITY DEFINER functions
CREATE ROLE rss_writer            NOLOGIN;   -- EXECUTE on controlled functions only
CREATE ROLE rss_reader            NOLOGIN;   -- SELECT on public views only (not an access grant)
CREATE ROLE rss_conflict_operator NOLOGIN;   -- P-14
CREATE ROLE rss_restore_operator  NOLOGIN;   -- P-14

-- BOOTSTRAP PREREQUISITE (DL-053; see section 7.4a). Run ONCE per applicable PostgreSQL cluster, by the bootstrap superuser,
-- only after rss_owner exists and before rss_owner creates any SECURITY DEFINER writer function whose function configuration
-- contains SET rss.writer_ctx = 'controlled'. Cluster-level parameter ACL (not database-local). Not repeated per function.
-- No ALTER SYSTEM, no WITH GRANT OPTION, nothing for PUBLIC or rss_writer.

CREATE SCHEMA rss AUTHORIZATION rss_owner;
SET ROLE rss_owner;

-- SYNTACTIC token types only. None of them is a privacy sanitizer (see §2).
CREATE DOMAIN rss.opaque_ref    AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._:~-]{0,127}$');
CREATE DOMAIN rss.version_label AS text  CHECK (VALUE ~ '^[A-Za-z0-9][A-Za-z0-9._+-]{0,63}$');
CREATE DOMAIN rss.reason_code   AS text  CHECK (VALUE ~ '^[A-Z][A-Z0-9_]{2,63}$');
CREATE DOMAIN rss.digest_bytes  AS bytea CHECK (octet_length(VALUE) BETWEEN 16 AND 64);
CREATE DOMAIN rss.digest_alg_id AS text  CHECK (VALUE IN ('sha256'));            -- P-03

-- Database-GENERATED public reference (R37-R09). Fixed 4-letter prefix + 32 hex digits of a random UUID.
-- It carries no caller-supplied text, so it cannot contain a host, address or path.
CREATE DOMAIN rss.public_ref AS text CHECK (VALUE ~ '^INC-[0-9a-f]{32}$');
CREATE FUNCTION rss.new_public_incident_ref() RETURNS rss.public_ref LANGUAGE sql VOLATILE
  AS $$ SELECT ('INC-' || replace(gen_random_uuid()::text, '-', ''))::rss.public_ref $$;

-- Result of every controlled writer. Conflict outcomes are RETURNED (so the hold and its incident COMMIT);
-- only integrity violations and programming errors RAISE.
CREATE TYPE rss.op_result AS (
  result_code            text,
  artifact_attempt_id    uuid,
  artifact_generation_id uuid,
  fence_token            bigint,
  incident_id            uuid,
  detail_code            rss.reason_code          -- allow-listed explanation, never free text
);
