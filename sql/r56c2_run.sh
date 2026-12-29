#!/bin/bash
# R56-C2 execution wrapper (TEST-ONLY). Creates exactly one disposable PostgreSQL cluster in a new private directory, loads the corrected DDL
# in the DL-053 order, runs read-only catalog checks, stops the cluster, removes only that directory. Never invokes the F4 function.
# Usage: PGBIN=<dir with postgres binaries> SRC=<dir with the five source files> OUT=<evidence dir> bash r56c2_run.sh
set -u
: "${PGBIN:?}" "${SRC:?}" "${OUT:?}"
S=$(mktemp -d "${TMPDIR:-$HOME}/r56c2_scratch_XXXXXX") || exit 90
chmod 700 "$S"; mkdir -p "$OUT"; [ -e "$S/data" ] && exit 91
trap 'if [ -f "$S/data/postmaster.pid" ]; then "$PGBIN/pg_ctl" -D "$S/data" stop -m fast -w >> "$OUT/22_trap_stop.txt" 2>&1; fi' EXIT
san() { sed "s#$S#<SCRATCH>#g; s#$HOME#<HOME>#g"; }
step() { echo "### $1"; shift; "$@" > "$OUT/$STEP.raw.out" 2> "$OUT/$STEP.raw.err"; rc=$?; san < "$OUT/$STEP.raw.out" > "$OUT/$STEP.out"; san < "$OUT/$STEP.raw.err" > "$OUT/$STEP.err"; rm -f "$OUT/$STEP.raw.out" "$OUT/$STEP.raw.err"; echo "$STEP rc=$rc" | tee -a "$OUT/00_exit_codes.txt"; return $rc; }
P="$PGBIN/psql -h $S/sock -p 55432 -U bsu -X -v ON_ERROR_STOP=1"
: > "$OUT/00_exit_codes.txt"
STEP=01_binary_version; step "binary version" "$PGBIN/postgres" --version || exit 1
STEP=02_initdb; step "initdb" "$PGBIN/initdb" -D "$S/data" -U bsu --auth-local=trust --auth-host=reject || exit 1
mkdir -m 700 "$S/sock"
STEP=03_start; step "start (socket only, no TCP)" "$PGBIN/pg_ctl" -D "$S/data" -l "$S/pg.log" -w -o "-c listen_addresses='' -c unix_socket_directories='$S/sock' -c unix_socket_permissions=0700 -c port=55432" start || exit 1
STEP=04_version_sql; step "SELECT version()" $P -d postgres -Atc "select version()"
STEP=05_isolation; step "isolation settings" $P -d postgres -Atc "select name||'='||coalesce(nullif(setting,''),'<empty>') from pg_settings where name in ('listen_addresses','port','unix_socket_permissions','unix_socket_directories') order by 1"
STEP=06_tcp_listeners; step "TCP listeners on the port (expected 0)" sh -c "ss -ltn 2>>'$S/ignored.txt' | grep -c ':55432' || true"
STEP=07_createdb; step "create database" $P -d postgres -c "create database r56c2db" || exit 1
P="$P -d r56c2db"
STEP=10_part_a_roles_schema; step "part A: roles, schema, domains (as bootstrap superuser, SET ROLE inside)" $P -f "$SRC/r56c2_f4_fixture_a_roles_schema.sql" || exit 1
STEP=11_dl053_grant; step "DL-053 bootstrap grant (own session, bootstrap superuser)" $P -c "GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;" || exit 1
STEP=12_part_b_tables_functions; step "part B: corrected tables, functions, triggers (as rss_owner)" $P -c "SET ROLE rss_owner;" -f "$SRC/r56c2_f4_fixture_b_tables_functions.sql" || exit 1
STEP=13_install_f4; step "install unchanged F4 source as rss_owner" $P -c "SET ROLE rss_owner;" -f "$SRC/rss_transition_artifact_attempt.sql" || exit 1
STEP=14_grants; step "privileges" $P -f "$SRC/r56c2_f4_fixture_c_grants.sql" || exit 1
STEP=15_catalog_checks; step "read-only catalog checks" $P -f "$SRC/r56c2_catalog_checks.sql"
PID=$(head -1 "$S/data/postmaster.pid"); echo "postmaster_pid_before_stop=$PID" | tee -a "$OUT/21_cleanup.txt"
STEP=20_stop; step "stop cluster" "$PGBIN/pg_ctl" -D "$S/data" stop -m fast -w
sleep 1
if [ -n "$PID" ] && kill -0 "$PID" 2>>"$S/ignored.txt"; then echo "postmaster_still_running" | tee -a "$OUT/21_cleanup.txt"; exit 2; else echo "postmaster_gone" | tee -a "$OUT/21_cleanup.txt"; fi
rm -rf "$S"; [ -e "$S" ] && echo "scratch_still_present" | tee -a "$OUT/21_cleanup.txt" || echo "scratch_removed" | tee -a "$OUT/21_cleanup.txt"
