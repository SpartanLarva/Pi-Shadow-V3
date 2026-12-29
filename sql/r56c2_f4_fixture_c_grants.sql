-- R56-C2 TEST-ONLY, applied after the F4 function is created by rss_owner. Same statements as the R56 grants file (reference only; not edited).
-- Contract section 9.2 lines that apply to the objects created by this bounded fixture; the lines naming views or functions that this
-- fixture does not create are not run (declared exclusion). No table-level privilege is granted to any non-owner role.
\set ON_ERROR_STOP on
SET ROLE rss_owner;
REVOKE ALL ON ALL TABLES    IN SCHEMA rss FROM PUBLIC;
REVOKE ALL ON ALL FUNCTIONS IN SCHEMA rss FROM PUBLIC;
GRANT USAGE ON SCHEMA rss TO rss_writer, rss_reader, rss_conflict_operator, rss_restore_operator;
GRANT EXECUTE ON FUNCTION rss.transition_artifact_attempt TO rss_writer;
RESET ROLE;
