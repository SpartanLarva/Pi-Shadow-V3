"""V3-RESEARCH-ARCH-001-R62 PostgreSQL Lab harness for F6 rss.release_conflict_hold (DL-069).

Standalone. Drives psql by subprocess against an ALREADY RUNNING, already prepared V3 test database; it does not start, stop, create
or clean anything (no cluster or database lifecycle). Synthetic data only. It never disables a trigger or constraint and never uses
session_replication_role: the contradictory states of cases 9 and 10 are built with ordinary INSERT/UPDATE statements and are then either
committed (when the deferred guard accepts them) or observed only inside a transaction that is rolled back.

Environment: R62_PG_SOCKDIR, R62_PG_PORT, R62_PG_DB (required), R62_OUT (optional path of the results JSON, must not exist).
The caller of F6 is rss_conflict_operator; seeding (as the connecting superuser) uses the existing r59t fixture helpers and F5 as rss_writer.
Every negative case records the SQLSTATE actually reported by the server (psql VERBOSITY=verbose), compared as a value."""
import json
import os
import re
import subprocess
import sys
import threading
import time
import uuid

sys.dont_write_bytecode = True
ENV = {k: os.environ.get(k) for k in ('R62_PG_SOCKDIR', 'R62_PG_PORT', 'R62_PG_DB')}
if not all(ENV.values()):
    sys.exit('R62_PG_SOCKDIR, R62_PG_PORT and R62_PG_DB are required')
BASE_ENV = dict(os.environ, PGHOST=ENV['R62_PG_SOCKDIR'], PGPORT=ENV['R62_PG_PORT'], PGDATABASE=ENV['R62_PG_DB'])
RESULTS = []
BARRIER = 'REJECTED_RESTORE_BARRIER'
NOT_ACTIVE = 'REJECTED_CONFLICT_HOLD_NOT_ACTIVE'
RELEASED = 'CONFLICT_HOLD_RELEASED'
HOLD = 'CONFLICT_HOLD'
FIELDS = ('result_code', 'artifact_attempt_id', 'artifact_generation_id', 'fence_token', 'incident_id', 'detail_code')
REASON = 'IDENTITY_RESOLVED'
DISP = 'NONDETERMINISM_RESOLVED'


def psql(sql, app='r62_h', timeout=60):
    env = dict(BASE_ENV, PGAPPNAME=app)
    p = subprocess.run(['psql', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-v', 'VERBOSITY=verbose', '-f', '-'], input=sql, capture_output=True,
                       text=True, env=env, timeout=timeout)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def q(sql):
    rc, out, err = psql(sql)
    if rc != 0:
        raise RuntimeError('setup query failed: ' + err)
    return out


def sqlstate(err):
    found = re.findall(r'ERROR:\s+([0-9A-Z]{5}):', err or '')
    return found[-1] if found else None


def check(name, ok, detail='', err=None, expect=None):
    state = sqlstate(err) if (err is not None or expect is not None) else None
    if expect is not None:
        ok = bool(ok) and state == expect
    entry = dict(id=name, status='PASS' if ok else 'FAIL', note=detail)
    if state is not None or expect is not None:
        entry['sqlstate'] = state
        entry['expected_sqlstate'] = expect
    RESULTS.append(entry)
    shown = detail if state is None else '%s [%s]' % (detail, state)
    print('%-7s %-72s %s' % (name, shown[:72], entry['status']))


def not_exercised(name, detail, evidence):
    RESULTS.append(dict(id=name, status='NOT EXERCISED', note=detail, evidence=evidence))
    print('%-7s %-72s %s' % (name, detail[:72], 'NOT EXERCISED'))


def lit(v, typ):
    return 'NULL::%s' % typ if v is None else "'%s'::%s" % (str(v).replace("'", "''"), typ)


def keylit(key):
    return "'\\x%s'::rss.digest_bytes" % key


def f6_sql(key, inc, reason=REASON, disp=DISP, auth='r62-authority', actor='r62-actor'):
    return ('SELECT row_to_json(r) FROM rss.release_conflict_hold(%s, %s, %s, %s, %s, %s) r;'
            % (keylit(key) if key is not None else 'NULL::rss.digest_bytes', lit(inc, 'uuid'), lit(reason, 'rss.reason_code'),
               lit(disp, 'text'), lit(auth, 'rss.opaque_ref'), lit(actor, 'rss.opaque_ref')))


def f5_sql(key, evid='r62-seed'):
    return ("SELECT row_to_json(r) FROM rss.open_conflict(%s, 'IDENTITY_CONFLICT'::rss.reason_code, NULL::uuid, NULL::uuid, %s, NULL::uuid) r;"
            % (keylit(key), lit(evid, 'rss.opaque_ref')))


def parse_payload(out):
    payload = None
    for line in out.splitlines():
        if line.startswith('{'):
            payload = json.loads(line)
    return payload


def call_f6(key, inc, role='rss_conflict_operator', **kw):
    rc, out, err = psql('SET ROLE %s;\nBEGIN;\n%s\nCOMMIT;' % (role, f6_sql(key, inc, **kw)))
    return rc, parse_payload(out), err


def call_f5(key, evid='r62-seed'):
    rc, out, err = psql('SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;' % f5_sql(key, evid))
    return rc, parse_payload(out), err


def new_slot():
    return q("SELECT encode(r59t.slot(), 'hex')")


def open_hold(key, evid='r62-seed'):
    rc, p, err = call_f5(key, evid)
    if rc != 0 or not p or p['result_code'] != HOLD:
        raise RuntimeError('seed hold failed: %s %s' % (p, err))
    return p['incident_id']


def release_hold(key, inc):
    rc, p, err = call_f6(key, inc)
    if rc != 0 or not p or p['result_code'] != RELEASED:
        raise RuntimeError('seed release failed: %s %s' % (p, err))
    return p


def snap(key):
    """Everything F6 can reach for one slot (full rows of events and incidents, slot row) plus content hash of the generation tables and global counts."""
    return q("""SELECT 'slot=' || coalesce((SELECT s.slot_state || '/' || s.current_fence FROM rss.artifact_publication_slot s WHERE s.artifact_key = '\\x%(k)s'), 'NOSLOT')
      || '|inc=' || coalesce((SELECT string_agg(i::text, ';' ORDER BY i.opened_at, i.incident_id) FROM rss.artifact_conflict_incident i WHERE i.artifact_key = '\\x%(k)s'), '')
      || '|ev=' || coalesce((SELECT string_agg(e::text, ';' ORDER BY e.event_seq) FROM rss.artifact_slot_event e WHERE e.artifact_key = '\\x%(k)s'), '')
      || '|gen=' || (SELECT count(*) FROM rss.artifact_generation) || '/' || (SELECT count(*) FROM rss.artifact_generation_transition)
                 || '/' || md5(coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_generation x), '')
                            || coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.artifact_generation_transition x), ''))
      || '|rows=' || (SELECT count(*) FROM rss.artifact_conflict_incident) || '/' || (SELECT count(*) FROM rss.artifact_slot_event)
                  || '/' || (SELECT count(*) FROM rss.artifact_attempt_transition) || '/' || (SELECT count(*) FROM rss.artifact_production_attempt)
                  || '/' || (SELECT count(*) FROM rss.artifact_publication_slot)""" % dict(k=key))


def events(key):
    out = q("SELECT coalesce(json_agg(row_to_json(e) ORDER BY e.event_seq), '[]'::json) FROM rss.artifact_slot_event e WHERE e.artifact_key='\\x%s'" % key)
    return json.loads(out)


def slot_state(key):
    return q("SELECT slot_state FROM rss.artifact_publication_slot WHERE artifact_key='\\x%s'" % key)


def incident_rows(key):
    return q("SELECT coalesce(string_agg(i::text, ';' ORDER BY i.opened_at, i.incident_id), '') FROM rss.artifact_conflict_incident i WHERE i.artifact_key='\\x%s'" % key)


def only_result(p, code, inc):
    """The six op_result fields: the given code, incident_id = inc, every other field NULL."""
    return bool(p) and tuple(p.keys()) == FIELDS and p['result_code'] == code and p['incident_id'] == inc \
        and all(p[f] is None for f in FIELDS if f not in ('result_code', 'incident_id'))


def barrier_call(sid, desc, key, inc, expect_code, close_barrier=False, **kw):
    """F6 inside a transaction that first opens a restore barrier (optionally closes it) and is always rolled back."""
    pre = snap(key) if key else None
    sql = ('BEGIN;\n'
           "INSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r62-ckpt','r62-sel');\n"
           + ("INSERT INTO rss.restore_barrier_event (restore_operation_id, event_seq, event_kind) "
              "SELECT restore_operation_id, 1, 'RECONCILIATION_CLOSED' FROM rss.restore_barrier;\n" if close_barrier else '')
           + 'SET ROLE rss_conflict_operator;\n' + f6_sql(key, inc, **kw) + '\nRESET ROLE;\nROLLBACK;')
    rc, out, err = psql(sql)
    p = parse_payload(out)
    post = snap(key) if key else None
    if expect_code == BARRIER:
        ok = rc == 0 and only_result(p, BARRIER, None)
    else:
        ok = rc == 0 and only_result(p, expect_code, inc)
    check(sid, ok and pre == post, '%s -> %s; nothing committed=%s' % (desc, p and p['result_code'], pre == post))
    return p


def refusal_case(sid, desc, key, inc):
    pre = snap(key)
    rc, p, err = call_f6(key, inc)
    check(sid, rc == 0 and only_result(p, NOT_ACTIVE, inc) and snap(key) == pre, desc + ': exact fields, no write')


def raises_case(sid, desc, key, inc, expect, **kw):
    pre = snap(key) if key else None
    rc, p, err = call_f6(key, inc, **kw)
    check(sid, rc != 0 and p is None and (pre is None or snap(key) == pre), desc + ': raised, no write', err, expect)


def rolled_back(sql_before_call, key, inc, role='rss_conflict_operator', **kw):
    """Privileged ordinary DML (no guard disabled), then F6, then ROLLBACK; returns rc, payload, err."""
    rc, out, err = psql('BEGIN;\n%s\nSET ROLE %s;\n%s\nRESET ROLE;\nROLLBACK;' % (sql_before_call, role, f6_sql(key, inc, **kw)))
    return rc, parse_payload(out), err


# ------------------------------------------------------------------------------------------------------------------------------
def catalog_and_privileges():
    print('== catalog: ownership, definer, configuration, ACL ==')
    sig = 'rss.release_conflict_hold(rss.digest_bytes,uuid,rss.reason_code,text,rss.opaque_ref,rss.opaque_ref)'
    row = q("SELECT proowner::regrole::text || '|' || prosecdef || '|' || array_to_string(proconfig, ';') || '|' || coalesce(proacl::text,'NULL') FROM pg_proc WHERE oid = '%s'::regprocedure" % sig)
    owner, secdef, cfg, acl = row.split('|', 3)
    check('C01', owner == 'rss_owner' and secdef == 'true', 'owner rss_owner, SECURITY DEFINER: ' + owner + ' ' + secdef)
    check('C02', cfg == 'search_path=pg_catalog, rss;rss.writer_ctx=controlled', 'proconfig: ' + cfg)
    check('C03', acl == '{rss_owner=X/rss_owner,rss_conflict_operator=X/rss_owner}', 'proacl: ' + acl)
    ex = {r: q("SELECT has_function_privilege('%s','%s','EXECUTE')" % (r, sig)) for r in ('rss_conflict_operator', 'rss_writer', 'rss_reader', 'rss_restore_operator', 'public')}
    check('C04', ex == {'rss_conflict_operator': 't', 'rss_writer': 'f', 'rss_reader': 'f', 'rss_restore_operator': 'f', 'public': 'f'}, 'EXECUTE: ' + json.dumps(ex, sort_keys=True))
    bad = q("""SELECT coalesce(string_agg(r || ':' || c.relname, ','), 'none') FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace,
               unnest(ARRAY['rss_conflict_operator','rss_writer']) r, unnest(ARRAY['SELECT','INSERT','UPDATE','DELETE','TRUNCATE','REFERENCES','TRIGGER']) pr
               WHERE n.nspname = 'rss' AND c.relkind = 'r' AND has_table_privilege(r, c.oid, pr)""")
    check('C05', bad == 'none', 'table privileges of rss_conflict_operator and rss_writer over all rss tables: ' + bad)
    key = new_slot(); inc = open_hold(key); pre = snap(key)
    for sid, role in (('C06', 'rss_writer'), ('C07', 'rss_reader'), ('C08', 'rss_restore_operator')):
        rc, p, err = call_f6(key, inc, role=role)
        check(sid, rc != 0 and p is None and 'permission denied' in err and snap(key) == pre, '%s cannot call F6' % role, err, '42501')
    rc, out, err = psql("SET ROLE rss_conflict_operator;\nINSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id) VALUES ('\\x%s', 99, 'CONFLICT_HOLD_ENTERED', '%s');" % (key, inc))
    check('C09', rc != 0 and 'permission denied' in err and snap(key) == pre, 'direct INSERT into the slot event table as rss_conflict_operator', err, '42501')


def barrier_and_arguments():
    print('== P0 and invocation-only validation ==')
    key = new_slot(); inc = open_hold(key)
    barrier_call('B01a', 'barrier open, valid active hold', key, inc, BARRIER)
    barrier_call('B01b', 'barrier open, NULL reason (barrier precedes argument validation)', key, inc, BARRIER, reason=None)
    barrier_call('B01c', 'barrier open, unsupported disposition', key, inc, BARRIER, disp='NOT_A_DISPOSITION')
    k2 = new_slot()
    p = barrier_call('B01d', 'barrier open, missing incident id on another slot, NULL actor', k2, str(uuid.uuid4()), BARRIER, actor=None)
    barrier_call('B01e', 'barrier closed again -> release proceeds (inside the rolled-back transaction)', key, inc, RELEASED, close_barrier=True)
    pre = snap(key)
    cases = (('V01', 'NULL resolution reason', dict(reason=None), ), ('V02', 'NULL disposition', dict(disp=None)),
             ('V03', 'unsupported disposition', dict(disp='SOMETHING_ELSE')), ('V04', 'NULL authority reference', dict(auth=None)),
             ('V05', 'NULL actor reference', dict(actor=None)))
    for sid, desc, kw in cases:
        raises_case(sid, 'barrier closed, active hold, ' + desc, key, inc, '22023', **kw)
    raises_case('V06', 'invalid argument wins over a missing slot', sha_missing(), inc, '22023', reason=None)
    raises_case('V07', 'invalid argument wins over a missing incident', key, str(uuid.uuid4()), '22023', disp='SOMETHING_ELSE')
    check('V08', snap(key) == pre and slot_state(key) == 'CONFLICT_HOLD', 'the hold is intact after all invocation-only failures')


def sha_missing():
    return q("SELECT encode(sha256(convert_to('r62-missing-' || gen_random_uuid()::text, 'UTF8')), 'hex')")


def persisted_and_refusals():
    print('== persisted-entity checks and ordinary refusals ==')
    key = new_slot(); inc = open_hold(key)
    raises_case('E01', 'missing slot', sha_missing(), inc, '23000')
    raises_case('E02', 'missing incident on an existing slot', key, str(uuid.uuid4()), '23000')
    other = new_slot(); other_inc = open_hold(other)
    raises_case('E03', 'incident of a different slot', key, other_inc, '23000')
    check('E03b', slot_state(other) == 'CONFLICT_HOLD' and len(events(other)) == 1, 'the other slot is untouched')
    # incident row without any ENTERED event (ordinary INSERT; no constraint requires the event)
    k3 = new_slot()
    orphan = q("INSERT INTO rss.artifact_conflict_incident (artifact_key, reason_code) VALUES ('\\x%s','IDENTITY_CONFLICT') RETURNING incident_id" % k3)
    raises_case('E04', 'incident without an ENTERED event', k3, orphan, '23000')
    # case 6: OPEN, the supplied incident is the one whose RELEASED event is the latest event
    k6 = new_slot(); i6 = open_hold(k6); release_hold(k6, i6)
    refusal_case('R06', 'OPEN slot, supplied incident already released (latest event is its RELEASED)', k6, i6)
    # case 7: OPEN, supplied incident released earlier, the latest RELEASED event belongs to a later incident
    k7 = new_slot(); i7a = open_hold(k7); release_hold(k7, i7a); i7b = open_hold(k7); release_hold(k7, i7b)
    check('R07pre', [e['event_seq'] for e in events(k7)] == [1, 2, 3, 4] and events(k7)[-1]['incident_id'] == i7b, 'fixture: ENTERED(a) RELEASED(a) ENTERED(b) RELEASED(b)')
    refusal_case('R07', 'OPEN slot, supplied incident released earlier; the latest RELEASED belongs to another incident', k7, i7a)
    # case 8: HOLD owned by a different valid incident of the same slot
    k8 = new_slot(); i8a = open_hold(k8); release_hold(k8, i8a); i8b = open_hold(k8)
    refusal_case('R08', 'CONFLICT_HOLD owned by another incident (latest ENTERED is not the supplied one)', k8, i8a)
    check('R08b', slot_state(k8) == 'CONFLICT_HOLD' and events(k8)[-1]['incident_id'] == i8b and events(k8)[-1]['event_kind'] == 'CONFLICT_HOLD_ENTERED', 'the newer hold is still active')
    # barrier-closed refusal repeated for a refused call with changed resolution fields: still no write
    pre = snap(k8)
    rc, p, err = call_f6(k8, i8a, reason='IDENTITY_RESOLVED', disp='DOCUMENTED_EXCEPTION', auth='r62-other-authority', actor='r62-other-actor')
    check('R08c', rc == 0 and only_result(p, NOT_ACTIVE, i8a) and snap(k8) == pre, 'refusal with other (valid) resolution fields: still no write')


def history_contradictions():
    print('== case 9 and case 10: contradictions ==')
    # case 9: the schema has no rule that orders RELEASED after ENTERED, so RELEASED(1) then ENTERED(2) for ONE incident is accepted by every
    # guard (UNIQUE(incident_id, event_kind) allows one of each kind) as long as the deferred projection check holds: slot = CONFLICT_HOLD.
    k9 = new_slot()
    inc9 = q("INSERT INTO rss.artifact_conflict_incident (artifact_key, reason_code) VALUES ('\\x%s','IDENTITY_CONFLICT') RETURNING incident_id" % k9)
    rc, out, err = psql("""BEGIN;
INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id, resolution_reason_code, resolution_disposition, authority_ref, actor_ref)
  VALUES ('\\x%(k)s', 1, 'CONFLICT_HOLD_RELEASED', '%(i)s', 'IDENTITY_RESOLVED', 'NONDETERMINISM_RESOLVED', 'r62-a', 'r62-b');
INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id) VALUES ('\\x%(k)s', 2, 'CONFLICT_HOLD_ENTERED', '%(i)s');
SELECT set_config('rss.writer_ctx', 'controlled', true);
UPDATE rss.artifact_publication_slot SET slot_state = 'CONFLICT_HOLD' WHERE artifact_key = '\\x%(k)s';
COMMIT;""" % dict(k=k9, i=inc9))
    check('H09pre', rc == 0 and slot_state(k9) == 'CONFLICT_HOLD' and [e['event_kind'] for e in events(k9)] == ['CONFLICT_HOLD_RELEASED', 'CONFLICT_HOLD_ENTERED'],
          'fixture committed with ordinary DML and every guard enabled: RELEASED(1), ENTERED(2), slot CONFLICT_HOLD', err)
    raises_case('H09', 'latest ENTERED is the supplied incident which also has a RELEASED event', k9, inc9, '23000')
    # case 10a: OPEN projection with latest ENTERED. The deferred guard rejects this state at COMMIT, so it exists only inside a rolled-back transaction.
    k10a = new_slot(); pre = snap(k10a)
    i10a = q("INSERT INTO rss.artifact_conflict_incident (artifact_key, reason_code) VALUES ('\\x%s','IDENTITY_CONFLICT') RETURNING incident_id" % k10a)
    pre = snap(k10a)
    rc, p, err = rolled_back("INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id) VALUES ('\\x%s', 1, 'CONFLICT_HOLD_ENTERED', '%s');" % (k10a, i10a), k10a, i10a)
    check('H10a', rc != 0 and p is None and snap(k10a) == pre, 'OPEN projection, latest event ENTERED (rolled-back transaction only): raised, nothing committed', err, '23000')
    rc, out, err = psql("BEGIN;\nINSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id) VALUES ('\\x%s', 1, 'CONFLICT_HOLD_ENTERED', '%s');\nCOMMIT;" % (k10a, i10a))
    check('H10a2', rc != 0 and 'disagrees' in err and snap(k10a) == pre, 'the same state cannot be committed: the deferred projection guard rejects it', err, '23000')
    # case 10b: CONFLICT_HOLD projection with latest RELEASED.
    k10b = new_slot(); i10b = open_hold(k10b); pre = snap(k10b)
    ins = ("INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id, resolution_reason_code, resolution_disposition, authority_ref, actor_ref) "
           "VALUES ('\\x%s', 2, 'CONFLICT_HOLD_RELEASED', '%s', 'IDENTITY_RESOLVED', 'NONDETERMINISM_RESOLVED', 'r62-a', 'r62-b');" % (k10b, i10b))
    rc, p, err = rolled_back(ins, k10b, i10b)
    check('H10b', rc != 0 and p is None and snap(k10b) == pre, 'CONFLICT_HOLD projection, latest event RELEASED (rolled-back transaction only): raised, nothing committed', err, '23000')
    rc, out, err = psql("BEGIN;\n%s\nCOMMIT;" % ins)
    check('H10b2', rc != 0 and 'disagrees' in err and snap(k10b) == pre, 'the same state cannot be committed: the deferred projection guard rejects it', err, '23000')
    # case 10c: unknown projection value
    k10c = new_slot(); pre = snap(k10c)
    rc, out, err = psql("BEGIN;\nSELECT set_config('rss.writer_ctx', 'controlled', true);\nUPDATE rss.artifact_publication_slot SET slot_state = 'UNKNOWN_STATE' WHERE artifact_key = '\\x%s';\nCOMMIT;" % k10c)
    not_exercised('H10c', 'unknown projection state', 'the table CHECK (slot_state IN (OPEN, CONFLICT_HOLD)) rejects the value at UPDATE time (SQLSTATE %s); the state cannot exist in a row; slot unchanged=%s'
                  % (sqlstate(err), snap(k10c) == pre))
    not_exercised('H10d', 'missing latest event although the incident has an ENTERED event',
                  'structurally unreachable: the ENTERED event required by step D-4 is itself a slot event of the same slot key (foreign key on incident and key), so after D-4 passes the latest event always exists; the D-5 not-found branch is dead code under the accepted schema')


def release_success():
    print('== successful release ==')
    key = new_slot(); inc = open_hold(key, 'r62-ev-ok')
    pre_inc = incident_rows(key); pre_ev = events(key); pre = snap(key)
    pre_gen = pre.split('|gen=')[1].split('|')[0]
    pre_rows = [int(x) for x in pre.split('|rows=')[1].split('/')]
    rc, p, err = call_f6(key, inc, reason='IDENTITY_RESOLVED', disp='DOCUMENTED_EXCEPTION', auth='r62-auth-ok', actor='r62-actor-ok')
    post = snap(key); ev = events(key)
    check('S11a', rc == 0 and only_result(p, RELEASED, inc), 'valid active hold: CONFLICT_HOLD_RELEASED, incident_id = p_incident_id, other fields NULL')
    last = ev[-1]
    check('S11b', len(ev) == len(pre_ev) + 1 and last['event_kind'] == 'CONFLICT_HOLD_RELEASED' and last['event_seq'] == pre_ev[-1]['event_seq'] + 1 and last['incident_id'] == inc
          and last['resolution_reason_code'] == 'IDENTITY_RESOLVED' and last['resolution_disposition'] == 'DOCUMENTED_EXCEPTION' and last['authority_ref'] == 'r62-auth-ok'
          and last['actor_ref'] == 'r62-actor-ok' and ev[:-1] == pre_ev, 'exactly one RELEASED event with the supplied fields and the next sequence; earlier events identical')
    check('S11c', slot_state(key) == 'OPEN', 'slot projection is OPEN')
    check('S11d', incident_rows(key) == pre_inc, 'incident row unchanged')
    check('S11e', post.split('|gen=')[1].split('|')[0] == pre_gen, 'no generation or generation transition row changed')
    post_rows = [int(x) for x in post.split('|rows=')[1].split('/')]
    check('S11f', [b - a for a, b in zip(pre_rows, post_rows)] == [0, 1, 0, 0, 0], 'global row counts (incident, event, attempt transition, attempt, slot) changed only by +1 event')
    # the three accepted dispositions
    for sid, disp in (('S12a', 'IDENTITY_DEFECT_CORRECTED_NEW_KEY'), ('S12b', 'NONDETERMINISM_RESOLVED'), ('S12c', 'DOCUMENTED_EXCEPTION')):
        k = new_slot(); i = open_hold(k)
        rc, p, err = call_f6(k, i, disp=disp)
        e = events(k)[-1]
        check(sid, rc == 0 and only_result(p, RELEASED, i) and e['resolution_disposition'] == disp and slot_state(k) == 'OPEN', 'disposition %s accepted and recorded' % disp)
    # with a finalized generation on the slot: generations are not touched
    k = new_slot(); att = q("SELECT r59t.attempt('\\x%s'::bytea, 'SUCCEEDED', 1)" % k)
    gen = q("SELECT r59t.generation('%s'::uuid, decode('%s','hex'), true)" % (att, 'ab' * 32))
    i = open_hold(k); gpre = snap(k).split('|gen=')[1].split('|')[0]
    rc, p, err = call_f6(k, i)
    check('S13', rc == 0 and only_result(p, RELEASED, i) and snap(k).split('|gen=')[1].split('|')[0] == gpre
          and q("SELECT generation_state FROM rss.artifact_generation WHERE artifact_generation_id='%s'" % gen) == 'FINALIZED', 'slot with a FINALIZED generation: release leaves every generation row unchanged')
    # next event sequence after several events
    k = new_slot(); i1 = open_hold(k); release_hold(k, i1); i2 = open_hold(k)
    rc, p, err = call_f6(k, i2)
    check('S14', rc == 0 and only_result(p, RELEASED, i2) and [e['event_seq'] for e in events(k)] == [1, 2, 3, 4] and events(k)[-1]['incident_id'] == i2,
          'event_seq continues after an earlier hold cycle: 1,2,3,4')
    # repeated release is an ordinary refusal and writes nothing
    pre = snap(k)
    rc, p, err = call_f6(k, i2)
    check('S15', rc == 0 and only_result(p, NOT_ACTIVE, i2) and snap(k) == pre, 'second release of the same incident: refusal, no write')
    # a failed release (rolled back by the caller) leaves nothing behind
    k = new_slot(); i = open_hold(k); pre = snap(k)
    rc, out, err = psql('SET ROLE rss_conflict_operator;\nBEGIN;\n%s\nROLLBACK;' % f6_sql(k, i))
    p = parse_payload(out)
    check('S16', rc == 0 and only_result(p, RELEASED, i) and snap(k) == pre and slot_state(k) == 'CONFLICT_HOLD', 'release inside a rolled-back transaction leaves the hold active')
    # deferred checks pass inside the caller transaction
    k = new_slot(); i = open_hold(k)
    rc, out, err = psql('SET ROLE rss_conflict_operator;\nBEGIN;\n%s\nSET CONSTRAINTS ALL IMMEDIATE;\nCOMMIT;' % f6_sql(k, i))
    check('S17', rc == 0 and only_result(parse_payload(out), RELEASED, i) and slot_state(k) == 'OPEN', 'SET CONSTRAINTS ALL IMMEDIATE after the release passes (projection equals history)', err)


# ------------------------------------------------------------------------------------------------------------------------------
def ts():
    return time.time()


def lock_wait_observed(app, timeout=6.0):
    t0 = ts()
    while ts() - t0 < timeout:
        out = q("SELECT wait_event_type||':'||wait_event FROM pg_stat_activity WHERE application_name='%s' AND wait_event_type='Lock' LIMIT 1" % app)
        if out:
            return out, ts() - t0
        time.sleep(0.05)
    return '', ts() - t0


def session(app, sql, bucket, key):
    t0 = ts()
    rc, out, err = psql(sql, app=app, timeout=90)
    bucket[key] = dict(rc=rc, out=out, err=err, t0=t0, t1=ts(), payload=parse_payload(out))


def run_pair(app_a, sql_a, app_b, sql_b, head_start=0.6):
    b = {}
    ta = threading.Thread(target=session, args=(app_a, sql_a, b, 'a'))
    tb = threading.Thread(target=session, args=(app_b, sql_b, b, 'b'))
    ta.start(); time.sleep(head_start); tb.start()
    wait, waited = lock_wait_observed(app_b)
    ta.join(); tb.join()
    return b, wait, waited


def role_txn(role, call, end, sleep=1.5):
    return 'SET ROLE %s;\nBEGIN;\n%s\nSELECT pg_sleep(%s);\n%s;' % (role, call, sleep, end)


def concurrency():
    print('== two-session serialization (lock wait observed in pg_stat_activity) ==')
    # 12: first commits, the waiter is refused
    k = new_slot(); i = open_hold(k)
    b, wait, waited = run_pair('r62_c12_a', role_txn('rss_conflict_operator', f6_sql(k, i, auth='r62-a1'), 'COMMIT'),
                               'r62_c12_b', 'SET ROLE rss_conflict_operator;\nBEGIN;\n%s\nCOMMIT;' % f6_sql(k, i, auth='r62-a2'))
    ev = events(k)
    check('X12a', wait.startswith('Lock:'), 'second session observed waiting on a lock (%s after %.2fs)' % (wait, waited))
    check('X12b', b['a']['rc'] == 0 and b['b']['rc'] == 0 and only_result(b['a']['payload'], RELEASED, i) and only_result(b['b']['payload'], NOT_ACTIVE, i),
          'first session RELEASED, waiter NOT_ACTIVE with the exact fields')
    check('X12c', b['b']['t1'] >= b['a']['t1'] - 0.05 and (b['a']['t1'] - b['a']['t0']) >= 1.4, 'the waiter finished only after the holder ended (holder %.2fs, waiter ended %.2fs after holder)' % (b['a']['t1'] - b['a']['t0'], b['b']['t1'] - b['a']['t1']))
    check('X12d', [e['event_kind'] for e in ev] == ['CONFLICT_HOLD_ENTERED', 'CONFLICT_HOLD_RELEASED'] and ev[1]['authority_ref'] == 'r62-a1' and slot_state(k) == 'OPEN',
          'exactly one committed RELEASED event (the first writer\'s), slot OPEN')
    # 12a: first transaction releases, then rolls back; the waiter blocks, then succeeds
    k = new_slot(); i = open_hold(k)
    b, wait, waited = run_pair('r62_c12a_a', role_txn('rss_conflict_operator', f6_sql(k, i, auth='r62-b1'), 'ROLLBACK'),
                               'r62_c12a_b', 'SET ROLE rss_conflict_operator;\nBEGIN;\n%s\nCOMMIT;' % f6_sql(k, i, auth='r62-b2'))
    ev = events(k)
    check('X12e', wait.startswith('Lock:'), 'second session observed waiting on a lock (%s after %.2fs)' % (wait, waited))
    check('X12f', b['a']['rc'] == 0 and b['b']['rc'] == 0 and only_result(b['a']['payload'], RELEASED, i) and only_result(b['b']['payload'], RELEASED, i),
          'the rolled-back holder reported RELEASED inside its transaction; the waiter then also released')
    check('X12g', [e['event_kind'] for e in ev] == ['CONFLICT_HOLD_ENTERED', 'CONFLICT_HOLD_RELEASED'] and ev[1]['authority_ref'] == 'r62-b2' and slot_state(k) == 'OPEN',
          'exactly one committed RELEASED event, written by the waiter (the first transaction rolled back)')
    # 13: F5 opens a newer incident first; the stale F6 request for the older incident waits and is then refused
    k = new_slot(); i1 = open_hold(k); release_hold(k, i1)
    b, wait, waited = run_pair('r62_c13_a', role_txn('rss_writer', f5_sql(k, 'r62-new'), 'COMMIT'),
                               'r62_c13_b', 'SET ROLE rss_conflict_operator;\nBEGIN;\n%s\nCOMMIT;' % f6_sql(k, i1))
    ev = events(k); i2 = b['a']['payload'] and b['a']['payload']['incident_id']
    check('X13a', wait.startswith('Lock:'), 'stale F6 observed waiting on the slot lock held by F5 (%s after %.2fs)' % (wait, waited))
    check('X13b', b['a']['rc'] == 0 and b['b']['rc'] == 0 and b['a']['payload'] and b['a']['payload']['result_code'] == HOLD and i2 != i1 and only_result(b['b']['payload'], NOT_ACTIVE, i1),
          'F5 opened a newer incident; the stale F6 returned NOT_ACTIVE with its own incident id')
    check('X13c', [e['event_kind'] for e in ev] == ['CONFLICT_HOLD_ENTERED', 'CONFLICT_HOLD_RELEASED', 'CONFLICT_HOLD_ENTERED'] and ev[2]['incident_id'] == i2 and slot_state(k) == 'CONFLICT_HOLD',
          'no stale release was appended; the newer hold is active (events E,R,E)')
    # 14: F6 first and commits; the later F5 waits and then opens a new hold in its own transaction
    k = new_slot(); i1 = open_hold(k)
    b, wait, waited = run_pair('r62_c14_a', role_txn('rss_conflict_operator', f6_sql(k, i1), 'COMMIT'),
                               'r62_c14_b', 'SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;' % f5_sql(k, 'r62-after'))
    ev = events(k); i2 = b['b']['payload'] and b['b']['payload']['incident_id']
    check('X14a', wait.startswith('Lock:'), 'F5 observed waiting on the slot lock held by F6 (%s after %.2fs)' % (wait, waited))
    check('X14b', b['a']['rc'] == 0 and b['b']['rc'] == 0 and only_result(b['a']['payload'], RELEASED, i1) and b['b']['payload'] and b['b']['payload']['result_code'] == HOLD and i2 != i1,
          'F6 released; the waiting F5 opened a new, different incident')
    check('X14c', [e['event_kind'] for e in ev] == ['CONFLICT_HOLD_ENTERED', 'CONFLICT_HOLD_RELEASED', 'CONFLICT_HOLD_ENTERED'] and [e['event_seq'] for e in ev] == [1, 2, 3]
          and ev[1]['incident_id'] == i1 and ev[2]['incident_id'] == i2 and slot_state(k) == 'CONFLICT_HOLD', 'one release followed by one separate ENTERED event; final slot state CONFLICT_HOLD')
    # six simultaneous releases of one hold: one release, five refusals
    k = new_slot(); i = open_hold(k); bk = {}
    ths = [threading.Thread(target=session, args=('r62_c15_%d' % n, 'SET ROLE rss_conflict_operator;\nBEGIN;\n%s\nSELECT pg_sleep(0.3);\nCOMMIT;' % f6_sql(k, i, auth='r62-m%d' % n), bk, n)) for n in range(6)]
    [t.start() for t in ths]; [t.join() for t in ths]
    ev = events(k)
    codes = sorted(bk[n]['payload']['result_code'] for n in range(6) if bk[n]['payload'])
    check('X15', all(bk[n]['rc'] == 0 for n in range(6)) and codes == sorted([RELEASED] + [NOT_ACTIVE] * 5) and [e['event_kind'] for e in ev] == ['CONFLICT_HOLD_ENTERED', 'CONFLICT_HOLD_RELEASED'],
          'six simultaneous callers: one RELEASED, five NOT_ACTIVE; one committed RELEASED event')


def main():
    rc, out, err = psql('SELECT version();')
    print('server:', out)
    for fn in (catalog_and_privileges, barrier_and_arguments, persisted_and_refusals, history_contradictions, release_success, concurrency):
        fn()
    total = len(RESULTS)
    failed = [r for r in RESULTS if r['status'] == 'FAIL']
    skipped = [r for r in RESULTS if r['status'] == 'NOT EXERCISED']
    passed = [r for r in RESULTS if r['status'] == 'PASS']
    print('== summary: %d entries, %d passed, %d failed, %d not exercised ==' % (total, len(passed), len(failed), len(skipped)))
    for r in failed:
        print('FAILED:', json.dumps(r))
    out_path = os.environ.get('R62_OUT')
    if out_path:
        if os.path.exists(out_path):
            sys.exit('results file exists')
        with open(out_path, 'w') as f:
            json.dump(dict(results=RESULTS, passed=len(passed), failed=len(failed), not_exercised=len(skipped)), f, indent=1)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
