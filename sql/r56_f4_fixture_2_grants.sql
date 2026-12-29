-- R56 TEST-ONLY FIXTURE, PART 2 (privileges, applied AFTER F4 is created by rss_owner).
-- Statements 1 to 3 are the contract section 9.2 lines that apply to existing objects, unchanged. The contract's other lines
-- name views and functions that this bounded F4 fixture does not create (declared exclusions), so they are not run; the
-- EXECUTE line is reduced to the one function under test (rss_writer, section 9.2 and the F4 catalogue row of section 7.4).
\set ON_ERROR_STOP on
SET ROLE rss_owner;
REVOKE ALL ON ALL TABLES    IN SCHEMA rss FROM PUBLIC;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA rss FROM PUBLIC;
GRANT USAGE ON SCHEMA rss TO rss_writer, rss_reader, rss_conflict_operator, rss_restore_operator;
GRANT EXECUTE ON FUNCTION rss.transition_artifact_attempt TO rss_writer;
-- No table-level INSERT/UPDATE/DELETE is granted to any non-owner role.
RESET ROLE;
