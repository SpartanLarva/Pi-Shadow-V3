-- R49 TEST-ONLY FIXTURE, PART 3 (privileges, applied AFTER F4 is created by rss_owner).
-- The three statements below follow the contract section 9.2 text. DEVIATION (declared): the roles rss_reader,
-- rss_conflict_operator and rss_restore_operator and the other functions of the grant list do not exist in this fixture,
-- so USAGE and EXECUTE are granted to rss_writer only, and only for rss.transition_artifact_attempt.
\set ON_ERROR_STOP on
RESET ROLE;
SET ROLE rss_owner;
REVOKE ALL ON ALL TABLES    IN SCHEMA rss FROM PUBLIC;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA rss FROM PUBLIC;
GRANT USAGE ON SCHEMA rss TO rss_writer;
GRANT EXECUTE ON FUNCTION rss.transition_artifact_attempt TO rss_writer;
-- No table-level INSERT/UPDATE/DELETE is granted to any non-owner role.
RESET ROLE;
