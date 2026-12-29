-- R56-C2 read-only catalog checks. No call of the F4 function.
\set ON_ERROR_STOP on
\echo == function attributes
SELECT p.proname, p.proowner::regrole AS owner, p.prosecdef AS security_definer, p.proconfig, p.provolatile,
       pg_get_function_identity_arguments(p.oid) AS identity_args, md5(p.prosrc) AS body_md5
  FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace WHERE n.nspname = 'rss' AND p.proname = 'transition_artifact_attempt';
\echo == execute privilege
SELECT has_function_privilege('rss_writer', 'rss.transition_artifact_attempt(uuid,bigint,text,rss.reason_code)', 'EXECUTE') AS rss_writer_execute,
       has_function_privilege('public',     'rss.transition_artifact_attempt(uuid,bigint,text,rss.reason_code)', 'EXECUTE') AS public_execute;
\echo == table privileges of rss_writer (count of granted privileges over all rss tables, expected 0)
SELECT count(*) AS granted
  FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace, unnest(ARRAY['SELECT','INSERT','UPDATE','DELETE','TRUNCATE','REFERENCES','TRIGGER']) AS pr
 WHERE n.nspname = 'rss' AND c.relkind = 'r' AND has_table_privilege('rss_writer', c.oid, pr);
\echo == parameter ACL
SELECT parname, pg_get_userbyid((aclexplode(paracl)).grantee) AS grantee, (aclexplode(paracl)).privilege_type FROM pg_parameter_acl WHERE parname = 'rss.writer_ctx';
\echo == object counts in schema rss
SELECT (SELECT count(*) FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='rss' AND c.relkind='r') AS tables,
       (SELECT count(*) FROM pg_proc p JOIN pg_namespace n ON n.oid=p.pronamespace WHERE n.nspname='rss') AS functions,
       (SELECT count(*) FROM pg_trigger t JOIN pg_class c ON c.oid=t.tgrelid JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='rss' AND NOT t.tgisinternal) AS triggers;
\echo == roles
SELECT rolname, rolcanlogin, rolsuper FROM pg_roles WHERE rolname LIKE 'rss\_%' ORDER BY rolname;
