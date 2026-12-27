-- R49 TEST-ONLY FIXTURE, PART 2b. NOT contract text: DECLARED DEVIATION found during the R49 run.
-- Finding R49-D01: on PostgreSQL 15 or later a non-superuser cannot create a function whose definition carries
-- SET rss.writer_ctx = 'controlled' unless it holds the SET privilege on that (custom) parameter. The contract (sections 4, 7.4, 9.2)
-- creates every writer as rss_owner (a NOLOGIN, non-superuser role) and declares no such grant. The first attempt without it failed with:
--   ERROR:  permission denied to set parameter "rss.writer_ctx"
-- This statement is added ONLY so that the unmodified F4 source can be created by rss_owner in the disposable cluster.
-- It is applied by the bootstrap superuser. It is not a proposal for the Research State Store.
\set ON_ERROR_STOP on
GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;
