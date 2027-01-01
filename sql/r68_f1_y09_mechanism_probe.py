"""R68 mechanism probe (Lab evidence helper, synthetic data only). Demonstrates which statement property produces the native 23505 on a secondary
unique constraint when several sessions insert the same key with INSERT ... ON CONFLICT (artifact_key) DO NOTHING. It creates three small test-only
tables in the schema r68m of the synthetic test database and never touches rss objects. Each trial uses a fresh key; all sessions are released together
by a shared advisory lock gate and hold their transaction open for 0.2 s.
  V1 slot-like table (primary key plus UNIQUE(key, binding) and UNIQUE(key, spec)), ON CONFLICT (artifact_key) DO NOTHING   (the F1 statement shape)
  V2 the same table, ON CONFLICT DO NOTHING (no conflict target)
  V3 primary-key-only table, ON CONFLICT (artifact_key) DO NOTHING
It also prints the unique indexes of rss.artifact_publication_slot in the order PostgreSQL probes them (pg_index, ascending OID).
Env: R63_PG_SOCKDIR, R63_PG_PORT, R63_PG_DB, PGUSER. Optional: R68_TRIALS (default 40), R68_SESSIONS (default 6)."""
import collections
import json
import os
import re
import subprocess
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r63_f1_pg_lab_harness as h  # noqa: E402

TRIALS = int(os.environ.get('R68_TRIALS', '40'))
SESSIONS = int(os.environ.get('R68_SESSIONS', '6'))
GATE = 680069

print('pg_version:', h.q('SELECT version()'))
print('slot_indexes_in_probe_order (pg_index, ascending index oid):')
print(h.q("SELECT i.indexrelid::regclass::text || ' unique=' || i.indisunique || ' primary=' || i.indisprimary || ' def=' || pg_get_indexdef(i.indexrelid) "
          "FROM pg_index i WHERE i.indrelid = 'rss.artifact_publication_slot'::regclass ORDER BY i.indexrelid::oid"))

h.q('CREATE SCHEMA IF NOT EXISTS r68m')
h.q('CREATE TABLE IF NOT EXISTS r68m.v1 (artifact_key bytea PRIMARY KEY, spec_binding text NOT NULL, spec_id bytea, UNIQUE (artifact_key, spec_binding), UNIQUE (artifact_key, spec_id))')
h.q('CREATE TABLE IF NOT EXISTS r68m.v3 (artifact_key bytea PRIMARY KEY, spec_binding text NOT NULL, spec_id bytea)')

VARIANTS = (('V1_target_pk_with_secondary_unique', 'r68m.v1', 'ON CONFLICT (artifact_key) DO NOTHING'),
            ('V2_no_target_with_secondary_unique', 'r68m.v1', 'ON CONFLICT DO NOTHING'),
            ('V3_target_pk_pk_only', 'r68m.v3', 'ON CONFLICT (artifact_key) DO NOTHING'))


def session(sql, bucket, i):
    rc, out, err = h.psql(sql, app='r68_m_%d' % i, timeout=120)
    bucket[i] = (rc, out, err)


def trial(table, clause, tag):
    key = '\\x' + ('%064x' % abs(hash((tag, time.time_ns()))))[-64:]
    env = dict(h.BASE_ENV, PGAPPNAME='r68_mgate')
    gate = subprocess.Popen(['psql', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-f', '-'], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                            text=True, env=env)
    gate.stdin.write('SELECT pg_advisory_lock(%d);\n' % GATE)
    gate.stdin.flush()
    time.sleep(0.3)
    sql = ("SELECT pg_advisory_lock_shared(%d);\nBEGIN;\nINSERT INTO %s (artifact_key, spec_binding, spec_id) VALUES ('%s', 'SPEC_BOUND', '\\x01') %s;\n"
           "SELECT pg_sleep(0.2);\nCOMMIT;" % (GATE, table, key, clause))
    bk = {}
    ths = [threading.Thread(target=session, args=(sql, bk, i)) for i in range(SESSIONS)]
    [t.start() for t in ths]
    deadline = time.time() + 30
    while time.time() < deadline:
        if h.q("SELECT count(*) FROM pg_stat_activity WHERE application_name LIKE 'r68_m_%%' AND wait_event_type = 'Lock' AND wait_event = 'advisory'") == str(SESSIONS):
            break
        time.sleep(0.05)
    gate.stdin.write('SELECT pg_advisory_unlock(%d);\n' % GATE)
    gate.stdin.close()
    gate.wait(timeout=30)
    [t.join() for t in ths]
    errs = collections.Counter()
    for rc, out, err in bk.values():
        if rc != 0:
            state = h.sqlstate(err)
            cons = re.findall(r'constraint "([^"]+)"', err)
            errs['%s:%s' % (state, cons[-1] if cons else '')] += 1
    rows = int(h.q("SELECT count(*) FROM %s WHERE artifact_key = '%s'" % (table, key)))
    return errs, rows


for name, table, clause in VARIANTS:
    errs_total = collections.Counter()
    trials_with_error = 0
    bad_rows = 0
    for n in range(TRIALS):
        errs, rows = trial(table, clause, name + str(n))
        errs_total.update(errs)
        trials_with_error += bool(errs)
        bad_rows += rows != 1
    print(json.dumps(dict(variant=name, clause=clause, sessions=SESSIONS, trials=TRIALS, trials_with_error=trials_with_error, trials_without_exactly_one_row=bad_rows,
                          errors=dict(errs_total)), sort_keys=True), flush=True)
