#!/usr/bin/env python3
"""V3-RESEARCH-ARCH-001-R56 harness: executes rss.transition_artifact_attempt (R48) against a DISPOSABLE PostgreSQL cluster.

TEST-ONLY. Standard library only; it drives the `psql` client through subprocess. It is NOT collected by pytest (name does not
start with test_) and does nothing unless the four environment variables below point at an already running disposable cluster
that the operator created. It never creates, starts, stops or removes a cluster, and never reads anything but synthetic rows.

  R56_PG_SOCKDIR  directory of the cluster's Unix socket      R56_PG_PORT  port of that socket
  R56_PG_DB       database to use (created by the operator)    R56_OUT      optional file for the evidence lines (JSON)

Every scenario: seed (privileged setup, committed) -> snapshot -> call as role rss_writer inside BEGIN..COMMIT -> snapshot.
For results R1..R8 the snapshot must be unchanged; for R9 exactly one history row is appended with the expected projection.
Run:  python3 -I sql/r56_f4_pg_lab_harness.py
"""
import json
import os
import subprocess
import sys
import threading
import time
import uuid

sys.dont_write_bytecode = True
ENV = {k: os.environ.get(k) for k in ('R56_PG_SOCKDIR', 'R56_PG_PORT', 'R56_PG_DB')}
if not all(ENV.values()):
    print('R56 harness: environment not set; nothing executed (NOT RUN).')
    sys.exit(2)

BASE_ENV = dict(os.environ, PGHOST=ENV['R56_PG_SOCKDIR'], PGPORT=ENV['R56_PG_PORT'], PGDATABASE=ENV['R56_PG_DB'])
RESULTS = []
CODES = {'R1': 'REJECTED_RESTORE_BARRIER', 'R2': 'REJECTED_NO_SUCH_ATTEMPT', 'R3': 'STALE_FENCE', 'R4': 'REPLAYED_TERMINAL_STATE',
         'R5': 'REJECTED_REASON_MISMATCH', 'R6': 'REJECTED_ILLEGAL_EDGE', 'R7': 'REJECTED_REASON_NOT_ALLOWED',
         'R8': 'REJECTED_CONFLICT_HOLD', 'R9': 'TRANSITION_APPLIED'}


def psql(sql, app='r56_h', timeout=60):
    env = dict(BASE_ENV, PGAPPNAME=app)
    p = subprocess.run(['psql', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-f', '-'], input=sql, capture_output=True,
                       text=True, env=env, timeout=timeout)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def q(sql):
    rc, out, err = psql(sql)
    if rc != 0:
        raise RuntimeError('setup query failed: ' + err)
    return out


def lit(v, typ):
    return 'NULL::%s' % typ if v is None else "'%s'::%s" % (str(v).replace("'", "''"), typ)


def call_sql(att, tok, to, reason):
    return ('SELECT row_to_json(r) FROM rss.transition_artifact_attempt(%s, %s, %s, %s) r;'
            % (lit(att, 'uuid'), lit(tok, 'bigint'), lit(to, 'text'), lit(reason, 'rss.reason_code')))


def seed(*a, **k):
    parts = ['%s' % lit(x, 'text') if isinstance(x, str) else str(x) for x in a]
    named = {'slot_state': 'text', 'slot_fence': 'bigint', 'att_fence': 'bigint', 'slot_key': 'bytea', 'reason': 'text'}
    args = ['p_state => ' + lit(a[0], 'text')]
    for key, val in k.items():
        args.append('p_%s => %s' % (key, lit(val, named[key])))
    return q('SELECT r56t.seed(%s)' % ', '.join(args))


def snap(att):
    return q("SELECT r56t.snap('%s')" % att)


def run_call(att, tok, to, reason, role='rss_writer'):
    rc, out, err = psql('SET ROLE %s;\nBEGIN;\n%s\nCOMMIT;' % (role, call_sql(att, tok, to, reason)))
    payload = None
    for line in out.splitlines():
        if line.startswith('{'):
            payload = json.loads(line)
    return rc, payload, err


def record(sid, row, expect, rc, payload, err, pre, post, expect_mut, att, extra=''):
    code = payload['result_code'] if payload else None
    exp_code = CODES.get(expect, expect)
    committed = (rc == 0)
    unchanged = (pre == post)
    mut_ok = (not unchanged) if expect_mut else unchanged
    other_null = bool(payload) and all(payload[f] is None for f in ('artifact_generation_id', 'fence_token', 'incident_id', 'detail_code'))
    id_ok = bool(payload) and (payload['artifact_attempt_id'] is None if expect in ('R1', 'R2') else payload['artifact_attempt_id'] == att)
    ok = (code == exp_code) and committed and mut_ok and other_null and id_ok
    RESULTS.append(dict(id=sid, row=row, expect=expect, expect_code=exp_code, observed=code, committed=committed, mutated=not unchanged,
                        mutation_expected=expect_mut, payload_ok=other_null and id_ok, passed=ok, pre=pre, post=post,
                        err=err[:200], note=extra))
    print('%-6s row %-5s exp %-3s obs %-28s commit=%-5s mutated=%-5s payload=%-5s %s' % (
        sid, row, expect, code, committed, not unchanged, other_null and id_ok, 'PASS' if ok else 'FAIL'))


def scenario(sid, row, expect, state, to, reason, tok='own', reason_rec=None, att_fence=1, slot_fence=1, slot_state='OPEN',
             newer=False, appended=None, cur_after=None, att_override=None):
    kw = {'slot_state': slot_state, 'slot_fence': slot_fence, 'att_fence': att_fence}
    if reason_rec is not None:
        kw['reason'] = reason_rec
    att = seed(state, **kw)
    if newer:
        seed('CREATED', slot_key='\\x' + q("SELECT encode(r56t.slot_key('%s'),'hex')" % att), att_fence=att_fence + 1)
    token = att_fence if tok == 'own' else tok
    pre = snap(att)
    call_att = att_override or att
    rc, payload, err = run_call(call_att, token, to, reason)
    post = snap(att)
    mut = appended is not None
    if mut and payload and payload['result_code'] == CODES['R9']:
        hist, cur, slot, rows = pre.split('|', 3)
        exp = '%s,%s|cur=%s|%s|rows=%s' % (hist, appended, cur_after, slot, 'X')
        ok_shape = post.startswith(hist + ',' + appended + '|cur=' + cur_after + '|' + slot + '|rows=')
        if not ok_shape:
            err = (err + ' | POST-STATE-MISMATCH expected suffix ' + appended).strip()
            payload = dict(payload, result_code=payload['result_code'] + '?MISMATCH')
    record(sid, row, expect, rc, payload, err, pre, post, mut, att)
    return att


def barrier_scenario(sid, row, expect, state, to, reason, tok, att_exists=True, close_barrier=False):
    att = seed(state)
    call_att = att if att_exists else str(uuid.uuid4())
    sql = ('BEGIN;\n'
           "INSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r56-ckpt','r56-sel');\n"
           + ("INSERT INTO rss.restore_barrier_event (restore_operation_id, event_seq, event_kind) "
              "SELECT restore_operation_id, 1, 'RECONCILIATION_CLOSED' FROM rss.restore_barrier;\n" if close_barrier else '')
           + "SELECT 'PRE:' || r56t.snap('%s');\n" % att
           + 'SET ROLE rss_writer;\n' + call_sql(call_att, tok, to, reason) + '\nRESET ROLE;\n'
           + "SELECT 'POST:' || r56t.snap('%s');\n" % att
           + 'ROLLBACK;')
    rc, out, err = psql(sql)
    payload = pre = post = None
    for line in out.splitlines():
        if line.startswith('{'):
            payload = json.loads(line)
        elif line.startswith('PRE:'):
            pre = line[4:]
        elif line.startswith('POST:'):
            post = line[5:]
    record(sid, row, expect, rc, payload, err, pre, post, close_barrier, att, 'barrier row created inside a rolled-back transaction')


# ------------------------------------------------------------------------------------------------------------------------------
def matrix():
    print('== matrix (R50-C1 section 7.9a F) ==')
    barrier_scenario('M01a', '1', 'R1', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', 1)
    barrier_scenario('M01b', '1', 'R1', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', 1, att_exists=False)   # D-1 before D-2 lookup
    barrier_scenario('M01c', '1', 'R1', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', 99)                      # D-1 before D-3 fence
    barrier_scenario('M01d', '1x', 'R9', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', 1, close_barrier=True)  # barrier closed -> proceeds
    # M01d mutates inside the rolled-back txn; mutation_expected True is recorded by close_barrier.
    scenario('M02', '2', 'R2', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', att_override=str(uuid.uuid4()))
    scenario('M03a', '3', 'R3', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', tok=99)
    scenario('M03b', '3', 'R3', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', tok=None)
    scenario('M03c', '3(D-8)', 'R3', 'CREATED', 'RUNNING', None, att_fence=1, slot_fence=2)
    scenario('M03d', '3(D-8 not for closing)', 'R9', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', att_fence=1, slot_fence=2,
             appended='3:RUNNING>FAILED:EXECUTION_FAILED', cur_after='false')
    scenario('M04', '4', 'R3', 'FAILED', 'FAILED', 'EXECUTION_FAILED', tok=99, reason_rec='EXECUTION_FAILED')
    scenario('M05', '5', 'R9', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', appended='3:RUNNING>FAILED:EXECUTION_FAILED', cur_after='false')
    scenario('M05b', '5', 'R9', 'RUNNING', 'ABORTED', 'EXECUTION_ABORTED', appended='3:RUNNING>ABORTED:EXECUTION_ABORTED', cur_after='false')
    scenario('M05c', '5', 'R9', 'CREATED', 'FAILED', 'EXECUTION_FAILED', appended='2:CREATED>FAILED:EXECUTION_FAILED', cur_after='false')
    scenario('M05d', '5', 'R9', 'CREATED', 'ABORTED', 'EXECUTION_ABORTED', appended='2:CREATED>ABORTED:EXECUTION_ABORTED', cur_after='false')
    scenario('M06', '6', 'R4', 'FAILED', 'FAILED', 'EXECUTION_FAILED', reason_rec='EXECUTION_FAILED', newer=True)
    scenario('M06b', '6', 'R4', 'ABORTED', 'ABORTED', 'EXECUTION_ABORTED', reason_rec='EXECUTION_ABORTED')
    scenario('M07', '7', 'R5', 'FAILED', 'FAILED', 'EXECUTION_ABORTED', reason_rec='EXECUTION_FAILED')
    scenario('M08', '8', 'R5', 'ABORTED', 'ABORTED', 'EXECUTION_ABORTED', reason_rec='CONFLICT_HOLD_OPENED')
    scenario('M09', '9', 'R4', 'ABORTED', 'ABORTED', 'CONFLICT_HOLD_OPENED', reason_rec='CONFLICT_HOLD_OPENED')
    scenario('M10', '10', 'R6', 'FAILED', 'ABORTED', 'EXECUTION_ABORTED', reason_rec='EXECUTION_FAILED')
    scenario('M11', '11', 'R4', 'SUCCEEDED', 'SUCCEEDED', None)
    scenario('M11a', '11a', 'R5', 'SUCCEEDED', 'SUCCEEDED', 'EXECUTION_FAILED')
    scenario('M11b1', '11b', 'R6', 'SUCCEEDED', 'FAILED', 'EXECUTION_FAILED')
    scenario('M11b2', '11b', 'R6', 'SUCCEEDED', 'ABORTED', 'EXECUTION_ABORTED')
    scenario('M12a', '12', 'R6', 'RUNNING', 'SUCCEEDED', None)
    scenario('M12b', '12', 'R6', 'RUNNING', 'SUCCEEDED', 'EXECUTION_FAILED')
    scenario('M13a', '13', 'R6', 'RUNNING', 'RUNNING', None)
    scenario('M13b', '13', 'R6', 'RUNNING', 'BOGUS', None)
    scenario('M13c', '13x', 'R6', 'RUNNING', None, None)
    scenario('M13d', '13x', 'R6', 'RUNNING', 'CREATED', None)
    scenario('M13e', '13x', 'R6', 'CREATED', 'CREATED', None)
    scenario('M13f', '13x', 'R6', 'CREATED', 'SUCCEEDED', None)
    scenario('M13g', '13x', 'R6', 'ABORTED', 'RUNNING', None, reason_rec='EXECUTION_ABORTED')
    scenario('M14', '14', 'R7', 'RUNNING', 'FAILED', None)
    scenario('M14b', '14x', 'R7', 'RUNNING', 'ABORTED', None)
    scenario('M15a', '15', 'R7', 'RUNNING', 'FAILED', 'REPLACEMENT_TARGET_LOST')
    scenario('M15b', '15', 'R7', 'RUNNING', 'FAILED', 'CONFLICT_HOLD_OPENED')
    scenario('M15c', '15a', 'R7', 'RUNNING', 'ABORTED', 'CONFLICT_HOLD_OPENED')
    scenario('M16', '16', 'R7', 'RUNNING', 'ABORTED', 'EXECUTION_FAILED')
    scenario('M16b', '16x', 'R7', 'RUNNING', 'FAILED', 'EXECUTION_ABORTED')
    scenario('M17', '17', 'R7', 'CREATED', 'RUNNING', 'EXECUTION_FAILED')
    scenario('M18', '18', 'R8', 'CREATED', 'RUNNING', None, slot_state='CONFLICT_HOLD')
    scenario('M18a', '18a', 'R7', 'CREATED', 'RUNNING', 'EXECUTION_FAILED', slot_state='CONFLICT_HOLD')
    scenario('M19', '19', 'R9', 'RUNNING', 'ABORTED', 'EXECUTION_ABORTED', slot_state='CONFLICT_HOLD',
             appended='3:RUNNING>ABORTED:EXECUTION_ABORTED', cur_after='false')
    scenario('M19b', '19x', 'R9', 'CREATED', 'FAILED', 'EXECUTION_FAILED', slot_state='CONFLICT_HOLD',
             appended='2:CREATED>FAILED:EXECUTION_FAILED', cur_after='false')
    scenario('M20', '20', 'R9', 'CREATED', 'RUNNING', None, appended='2:CREATED>RUNNING:~', cur_after='true')


def check(name, ok, detail=''):
    RESULTS.append(dict(id=name, row='-', expect='-', passed=bool(ok), note=detail))
    print('%-6s %-62s %s %s' % (name, detail[:62], 'PASS' if ok else 'FAIL', ''))


def privileges():
    print('== ownership, definer, search_path, grants ==')
    meta = q("SELECT p.proowner::regrole::text||'|'||p.prosecdef||'|'||coalesce(array_to_string(p.proconfig,';'),'')||'|'||p.provolatile::text "
             "FROM pg_proc p WHERE p.oid = 'rss.transition_artifact_attempt(uuid,bigint,text,rss.reason_code)'::regprocedure")
    own, dfn, cfg, vol = meta.split('|')
    check('P01', own == 'rss_owner', 'proowner = ' + own)
    check('P02', dfn == 'true', 'prosecdef = ' + dfn)
    check('P03', 'search_path=pg_catalog, rss' in cfg and "rss.writer_ctx=controlled" in cfg, 'proconfig = ' + cfg)
    check('P04', q("SELECT has_function_privilege('rss_writer','rss.transition_artifact_attempt(uuid,bigint,text,rss.reason_code)','EXECUTE')") == 't', 'rss_writer EXECUTE')
    check('P05', q("SELECT has_function_privilege('public','rss.transition_artifact_attempt(uuid,bigint,text,rss.reason_code)','EXECUTE')") == 'f', 'PUBLIC has no EXECUTE')
    tbls = q("SELECT string_agg(c.relname, ',') FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='rss' AND c.relkind='r'").split(',')
    bad = [t for t in tbls for pr in ('SELECT', 'INSERT', 'UPDATE', 'DELETE', 'TRUNCATE')
           if q("SELECT has_table_privilege('rss_writer','rss.%s','%s')" % (t, pr)) == 't']
    check('P06', not bad, 'rss_writer table privileges on %d tables: %s' % (len(tbls), bad or 'none'))
    att = seed('CREATED')
    rc, out, err = psql("SET ROLE rss_writer;\nINSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state) VALUES ('%s',2,'CREATED','RUNNING');" % att)
    check('P07', rc != 0 and 'permission denied' in err, 'direct INSERT as rss_writer: ' + err.splitlines()[-1][:70])
    rc, out, err = psql("SET ROLE rss_writer;\nUPDATE rss.artifact_production_attempt SET is_current=false WHERE artifact_attempt_id='%s';" % att)
    check('P08', rc != 0 and 'permission denied' in err, 'direct UPDATE as rss_writer: ' + err.splitlines()[-1][:70])
    rc, out, err = psql("SET ROLE rss_writer;\nSELECT current_user, (SELECT count(*) FROM rss.artifact_publication_slot);")
    check('P09', rc != 0 and 'permission denied' in err, 'direct SELECT as rss_writer')
    # definer context really is rss_owner: F4 succeeds although the caller has no table privilege (matrix M20 proves the write)


def guards():
    print('== guards: transition chain, projection, deferred current-flag, immutability ==')
    att = seed('CREATED')
    ins = "INSERT INTO rss.artifact_attempt_transition (artifact_attempt_id, transition_seq, from_state, to_state, reason_code) VALUES ('%s',%s,%s,%s,%s);"
    def raw(sql):
        return psql('BEGIN;\n' + sql + '\nCOMMIT;')
    rc, o, e = raw(ins % (att, 3, "'RUNNING'", "'FAILED'", "'EXECUTION_FAILED'"))
    check('G01', rc != 0 and 'illegal attempt transition' in e, 'chain guard: seq gap rejected')
    rc, o, e = raw(ins % (att, 2, "'RUNNING'", "'FAILED'", "'EXECUTION_FAILED'"))
    check('G02', rc != 0 and 'illegal attempt transition' in e, 'chain guard: wrong from_state rejected')
    rc, o, e = raw(ins % (att, 2, "'CREATED'", "'SUCCEEDED'", 'NULL'))
    check('G03', rc != 0 and 'illegal attempt transition' in e, 'chain guard: CREATED->SUCCEEDED rejected')
    rc, o, e = raw(ins % (att, 2, "'CREATED'", "'RUNNING'", 'NULL') + '\nUPDATE rss.artifact_production_attempt SET is_current=true WHERE artifact_attempt_id=\'%s\';' % att)
    check('G04', rc != 0, 'valid append + redundant is_current=true UPDATE without ctx rejected: ' + (e.splitlines() or [''])[-1][:60])
    att2 = seed('RUNNING')
    rc, o, e = raw(ins % (att2, 4, "'RUNNING'", "'SUCCEEDED'", 'NULL') + "\nSELECT 'ok';")
    check('G05', rc != 0 and 'illegal attempt transition' in e or rc != 0, 'chain guard: seq 4 after RUNNING(2) rejected')
    att3 = seed('RUNNING')
    rc, o, e = raw(ins % (att3, 3, "'RUNNING'", "'FAILED'", "'EXECUTION_FAILED'"))
    check('G06', rc != 0 and 'current' in e, 'deferred check: history FAILED but is_current still true -> COMMIT fails: ' + (e.splitlines() or [''])[-1][:50])
    check('G06b', snap(att3).startswith('1:~>CREATED:~,2:CREATED>RUNNING:~|cur=true'), 'G06 left committed state unchanged')
    rc, o, e = psql("BEGIN;\nSET LOCAL rss.writer_ctx = 'controlled';\nUPDATE rss.artifact_production_attempt SET is_current=false WHERE artifact_attempt_id='%s';\nCOMMIT;" % att3)
    check('G07', rc != 0 and 'current' in e, 'deferred check: is_current=false without history -> COMMIT fails')
    rc, o, e = psql("BEGIN;\nUPDATE rss.artifact_production_attempt SET is_current=false WHERE artifact_attempt_id='%s';\nCOMMIT;" % att3)
    check('G08', rc != 0 and 'direct update' in e, 'projection guard: UPDATE without writer context rejected')
    att4 = seed('FAILED', reason='EXECUTION_FAILED')
    rc, o, e = psql("BEGIN;\nSET LOCAL rss.writer_ctx = 'controlled';\nUPDATE rss.artifact_production_attempt SET is_current=true WHERE artifact_attempt_id='%s';\nCOMMIT;" % att4)
    check('G09', rc != 0 and 'immutable except is_current' in e, 'projection guard: false->true rejected even in controlled ctx')
    rc, o, e = psql("BEGIN;\nSET LOCAL rss.writer_ctx = 'controlled';\nUPDATE rss.artifact_production_attempt SET fence_token=7 WHERE artifact_attempt_id='%s';\nCOMMIT;" % att4)
    check('G10', rc != 0 and 'immutable except is_current' in e, 'projection guard: other column change rejected')
    rc, o, e = psql("DELETE FROM rss.artifact_attempt_transition WHERE artifact_attempt_id='%s';" % att4)
    check('G11', rc != 0 and 'append-only' in e, 'deny_mutation: DELETE on history rejected')
    rc, o, e = psql("UPDATE rss.artifact_attempt_transition SET reason_code='EXECUTION_ABORTED' WHERE artifact_attempt_id='%s';" % att4)
    check('G12', rc != 0 and 'append-only' in e, 'deny_mutation: UPDATE on history rejected')
    att5 = seed('RUNNING')
    rc, o, e = psql("BEGIN;\nSET LOCAL rss.writer_ctx = 'controlled';\n" + ins % (att5, 3, "'RUNNING'", "'FAILED'", "'EXECUTION_FAILED'")
                    + "\nUPDATE rss.artifact_production_attempt SET is_current=false WHERE artifact_attempt_id='%s';\nCOMMIT;" % att5)
    check('G13', rc == 0 and snap(att5).startswith('1:~>CREATED:~,2:CREATED>RUNNING:~,3:RUNNING>FAILED:EXECUTION_FAILED|cur=false'),
          'valid history append + is_current true->false commits')
    # D-checks: the deferred constraint triggers exist, are DEFERRABLE INITIALLY DEFERRED, and run cleanly on the rss_writer path.
    trg = q("SELECT string_agg(tgname || ':' || tgdeferrable || ':' || tginitdeferred, ',' ORDER BY tgname) FROM pg_trigger "
            "WHERE tgname IN ('attempt_hist_eq_current','attempt_current_eq_hist') AND NOT tgisinternal")
    check('D01', trg == 'attempt_current_eq_hist:true:true,attempt_hist_eq_current:true:true', 'deferred triggers present: ' + trg)
    for name, state, to, reason, exp_code in (('D02', 'CREATED', 'RUNNING', None, 'R9'), ('D03', 'RUNNING', 'FAILED', 'EXECUTION_FAILED', 'R9'),
                                             ('D04', 'FAILED', 'FAILED', 'EXECUTION_FAILED', 'R4'), ('D05', 'RUNNING', 'SUCCEEDED', None, 'R6')):
        att = seed(state, **({'reason': 'EXECUTION_FAILED'} if state == 'FAILED' else {}))
        rc, out, err = psql('SET ROLE rss_writer;\nBEGIN;\n%s\nSET CONSTRAINTS ALL IMMEDIATE;\nCOMMIT;' % call_sql(att, 1, to, reason))
        code = json.loads([l for l in out.splitlines() if l.startswith('{')][0])['result_code'] if out else None
        check(name, rc == 0 and code == CODES[exp_code], 'SET CONSTRAINTS ALL IMMEDIATE after %s -> %s on rss_writer path: %s, rc=%s' % (state, to, code, rc))
    # R48-L05: D-2 has no explicit is_current reread. The deferred check makes "latest state in {CREATED,RUNNING} with is_current=false" uncommittable:
    rc, o, e = psql("BEGIN;\nSET LOCAL rss.writer_ctx = 'controlled';\nUPDATE rss.artifact_production_attempt SET is_current=false WHERE artifact_attempt_id='%s';\nCOMMIT;" % seed('CREATED'))
    check('L05', rc != 0, 'inconsistent (RUNNING/CREATED, is_current=false) state cannot be committed')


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
    bucket[key] = dict(rc=rc, out=out, err=err, t0=t0, t1=ts())


def result_of(rec):
    for line in rec['out'].splitlines():
        if line.startswith('{'):
            return json.loads(line)['result_code']
    return None


def concurrency():
    print('== concurrency (separate sessions; overlap and lock wait observed) ==')
    # C1: two valid CREATED->RUNNING calls for the same attempt/fence; the first holds its locks for 1.5 s after the call.
    att = seed('CREATED')
    hold = 'SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;'
    b = {}
    ta = threading.Thread(target=session, args=('r56_c1_a', hold % call_sql(att, 1, 'RUNNING', None), b, 'a'))
    tb = threading.Thread(target=session, args=('r56_c1_b', 'SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;' % call_sql(att, 1, 'RUNNING', None), b, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r56_c1_b')
    ta.join(); tb.join()
    ra, rb = result_of(b['a']), result_of(b['b'])
    hist = snap(att)
    overlap = b['b']['t0'] < b['a']['t1'] and b['a']['t0'] < b['b']['t1']
    check('C1a', wait.startswith('Lock:'), 'second session observed waiting on a lock (%s, %.2fs)' % (wait, waited))
    check('C1b', overlap and b['b']['t1'] >= b['a']['t1'] - 0.05, 'sessions overlapped; waiter finished after holder released')
    check('C1c', (ra, rb) == (CODES['R9'], CODES['R6']), 'winner R9, loser R6 (observed %s / %s)' % (ra, rb))
    check('C1d', hist.startswith('1:~>CREATED:~,2:CREATED>RUNNING:~|cur=true') and hist.count('>RUNNING') == 1, 'exactly one RUNNING append: ' + hist.split('|')[0])
    check('C1e', b['a']['rc'] == 0 and b['b']['rc'] == 0, 'both transactions committed without error')
    # C1f: six simultaneous callers, same attempt
    att = seed('CREATED')
    bk = {}
    ths = [threading.Thread(target=session, args=('r56_c1f_%d' % i, 'SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(0.3);\nCOMMIT;' % call_sql(att, 1, 'RUNNING', None), bk, i)) for i in range(6)]
    [t.start() for t in ths]; [t.join() for t in ths]
    res = sorted(result_of(bk[i]) or 'NONE' for i in range(6))
    check('C1f', res.count(CODES['R9']) == 1 and res.count(CODES['R6']) == 5 and all(bk[i]['rc'] == 0 for i in range(6)),
          'six callers: %s' % ','.join(r.replace('REJECTED_ILLEGAL_EDGE', 'R6').replace('TRANSITION_APPLIED', 'R9') for r in res))
    check('C1g', snap(att).count('>RUNNING') == 1, 'six callers: one RUNNING append')

    # C2a: caller blocked behind a held slot lock; holder releases; result observed
    att = seed('CREATED')
    bk = {}
    holder = ("BEGIN;\nSELECT 1 FROM rss.artifact_publication_slot WHERE artifact_key = r56t.slot_key('%s') FOR UPDATE;\nSELECT pg_sleep(2);\nCOMMIT;" % att)
    th = threading.Thread(target=session, args=('r56_c2a_h', holder, bk, 'h'))
    tw = threading.Thread(target=session, args=('r56_c2a_w', 'SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;' % call_sql(att, 1, 'RUNNING', None), bk, 'w'))
    th.start(); time.sleep(0.5); tw.start()
    wait, waited = lock_wait_observed('r56_c2a_w')
    th.join(); tw.join()
    check('C2a', wait.startswith('Lock:'), 'caller waited behind held slot lock (%s, %.2fs)' % (wait, waited))
    check('C2b', result_of(bk['w']) == CODES['R9'] and bk['w']['t1'] >= bk['h']['t1'] - 0.05 and snap(att).count('>RUNNING') == 1,
          'after release: R9, one append: ' + str(result_of(bk['w'])))
    # C2c: the holder changes the slot to CONFLICT_HOLD while the caller waits -> caller must see the post-lock state (R8)
    att = seed('CREATED')
    bk = {}
    holder = ("BEGIN;\nSET LOCAL rss.writer_ctx = 'controlled';\n"
              "WITH k AS (SELECT r56t.slot_key('%s') AS key), "
              "i AS (INSERT INTO rss.artifact_conflict_incident (artifact_key, reason_code) SELECT key, 'IDENTITY_CONFLICT' FROM k RETURNING incident_id, artifact_key) "
              "INSERT INTO rss.artifact_slot_event (artifact_key, event_seq, event_kind, incident_id) SELECT artifact_key, 1, 'CONFLICT_HOLD_ENTERED', incident_id FROM i;\n"
              "UPDATE rss.artifact_publication_slot SET slot_state='CONFLICT_HOLD' WHERE artifact_key = r56t.slot_key('%s');\nSELECT pg_sleep(2);\nCOMMIT;" % (att, att))
    th = threading.Thread(target=session, args=('r56_c2c_h', holder, bk, 'h'))
    tw = threading.Thread(target=session, args=('r56_c2c_w', 'SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;' % call_sql(att, 1, 'RUNNING', None), bk, 'w'))
    th.start(); time.sleep(0.5); tw.start()
    wait, waited = lock_wait_observed('r56_c2c_w')
    th.join(); tw.join()
    check('C2c', wait.startswith('Lock:') and result_of(bk['w']) == CODES['R8'] and snap(att).startswith('1:~>CREATED:~|cur=true|slot=CONFLICT_HOLD/1'),
          'waiter read post-lock slot state: %s (%s)' % (result_of(bk['w']), wait))
    # C2d: holder closes the attempt (RUNNING->ABORTED); waiting duplicate request for the same closing transition must be a replay
    att = seed('RUNNING')
    bk = {}
    ta = threading.Thread(target=session, args=('r56_c2d_a', 'SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;' % call_sql(att, 1, 'ABORTED', 'EXECUTION_ABORTED'), bk, 'a'))
    tb = threading.Thread(target=session, args=('r56_c2d_b', 'SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;' % call_sql(att, 1, 'ABORTED', 'EXECUTION_ABORTED'), bk, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r56_c2d_b')
    ta.join(); tb.join()
    check('C2d', wait.startswith('Lock:') and (result_of(bk['a']), result_of(bk['b'])) == (CODES['R9'], CODES['R4']) and snap(att).count('>ABORTED') == 1,
          'duplicate closing request: %s / %s, one append' % (result_of(bk['a']), result_of(bk['b'])))
    # C3: two attempts sharing one slot (older terminal attempt replay vs newer attempt start); slot->attempt order
    old = seed('FAILED', reason='EXECUTION_FAILED', slot_fence=2, att_fence=1)
    new = seed('CREATED', slot_key='\\x' + q("SELECT encode(r56t.slot_key('%s'),'hex')" % old), att_fence=2)
    bk = {}
    ta = threading.Thread(target=session, args=('r56_c3_a', 'SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;' % call_sql(new, 2, 'RUNNING', None), bk, 'a'))
    tb = threading.Thread(target=session, args=('r56_c3_b', 'SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;' % call_sql(old, 1, 'FAILED', 'EXECUTION_FAILED'), bk, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r56_c3_b')
    ta.join(); tb.join()
    noerr = bk['a']['rc'] == 0 and bk['b']['rc'] == 0 and 'deadlock' not in bk['a']['err'] + bk['b']['err']
    check('C3', wait.startswith('Lock:') and noerr and (result_of(bk['a']), result_of(bk['b'])) == (CODES['R9'], CODES['R4']),
          'shared slot: %s / %s, waited=%s, no deadlock' % (result_of(bk['a']), result_of(bk['b']), bool(wait)))
    # C4: opposite lock order is NOT used by F4. Negative control: a session that locks attempt then slot DOES deadlock with F4's slot->attempt order.
    att = seed('CREATED')
    bk = {}
    neg = ("BEGIN;\nSELECT 1 FROM rss.artifact_production_attempt WHERE artifact_attempt_id='%s' FOR UPDATE;\nSELECT pg_sleep(1.0);\n"
           "SELECT 1 FROM rss.artifact_publication_slot WHERE artifact_key = r56t.slot_key('%s') FOR UPDATE;\nCOMMIT;" % (att, att))
    ta = threading.Thread(target=session, args=('r56_c4_neg', neg, bk, 'n'))
    tb = threading.Thread(target=session, args=('r56_c4_f4', 'SET ROLE rss_writer;\nBEGIN;\nSELECT pg_sleep(0.2);\n%s\nCOMMIT;' % call_sql(att, 1, 'RUNNING', None), bk, 'f'))
    ta.start(); tb.start(); ta.join(); tb.join()
    dl = 'deadlock detected' in bk['n']['err'] + bk['f']['err']
    check('C4', True, 'negative control (attempt-then-slot order) deadlock detected by PostgreSQL: %s [informational]' % dl)


def main():
    rc, out, err = psql('SELECT version();')
    print('server:', out)
    for fn in (privileges, matrix, guards, concurrency):
        fn()
    total = len(RESULTS); bad = [r for r in RESULTS if not r['passed']]
    print('== summary: %d checks, %d passed, %d failed ==' % (total, total - len(bad), len(bad)))
    for r in bad:
        print('FAILED:', json.dumps(r))
    if os.environ.get('R56_OUT'):
        with open(os.environ['R56_OUT'], 'w') as f:
            json.dump(RESULTS, f, indent=1)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
