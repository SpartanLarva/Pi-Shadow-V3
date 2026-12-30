#!/usr/bin/env python3
"""V3-RESEARCH-ARCH-001-R59 harness: executes rss.open_conflict (F5) against the EXISTING persistent V3 Lab database.

TEST-ONLY. Standard library only; it drives the `psql` client through subprocess. It is NOT collected by pytest (name does not
start with test_) and does nothing unless the environment variables below point at an already running cluster that the operator
started. It never creates, starts, stops or removes a cluster or a database, and reads only synthetic rows created by itself.

  R59_PG_SOCKDIR  directory of the cluster's Unix socket      R59_PG_PORT  port of that socket
  R59_PG_DB       database to use (created by the operator)    R59_OUT      optional file for the evidence lines (JSON)

Requires the helper schema r59t (sql/r59_f5_fixture_helpers.sql) and the R58 helper schema r56t (r56t.ensure_base) in that database.
Every scenario: seed (privileged setup, committed) -> snapshot -> call as role rss_writer inside BEGIN..COMMIT -> snapshot.
Run:  python3 -I sql/r59_f5_pg_lab_harness.py
"""
import json
import os
import re
import subprocess
import sys
import threading
import time
import uuid

sys.dont_write_bytecode = True
ENV = {k: os.environ.get(k) for k in ('R59_PG_SOCKDIR', 'R59_PG_PORT', 'R59_PG_DB')}
if not all(ENV.values()):
    print('R59 harness: environment not set; nothing executed (NOT RUN).')
    sys.exit(2)

BASE_ENV = dict(os.environ, PGHOST=ENV['R59_PG_SOCKDIR'], PGPORT=ENV['R59_PG_PORT'], PGDATABASE=ENV['R59_PG_DB'])
RESULTS = []
F5 = 'rss.open_conflict(uuid)'
SIG = 'rss.open_conflict(rss.digest_bytes,rss.reason_code,uuid,uuid,rss.opaque_ref,uuid)'
BARRIER = 'REJECTED_RESTORE_BARRIER'
HOLD = 'CONFLICT_HOLD'
REF_RE = re.compile(r'^INC-[0-9a-f]{32}$')


def psql(sql, app='r59_h', timeout=60):
    env = dict(BASE_ENV, PGAPPNAME=app)
    p = subprocess.run(['psql', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-v', 'VERBOSITY=verbose', '-f', '-'], input=sql, capture_output=True,
                       text=True, env=env, timeout=timeout)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def q(sql):
    rc, out, err = psql(sql)
    if rc != 0:
        raise RuntimeError('setup query failed: ' + err)
    return out


def lit(v, typ):
    return 'NULL::%s' % typ if v is None else "'%s'::%s" % (str(v).replace("'", "''"), typ)


def keylit(key):
    return "'\\x%s'::rss.digest_bytes" % key


def call_sql(key, reason, obs=None, ref=None, evid=None, close=None):
    return ('SELECT row_to_json(r) FROM rss.open_conflict(%s, %s, %s, %s, %s, %s) r;'
            % (keylit(key) if key is not None else 'NULL::rss.digest_bytes', lit(reason, 'rss.reason_code'), lit(obs, 'uuid'),
               lit(ref, 'uuid'), lit(evid, 'rss.opaque_ref'), lit(close, 'uuid')))


def new_slot(**k):
    return q('SELECT encode(r59t.slot(%s), \'hex\')' % k.get('fence', 1))


def new_attempt(key, state, fence, reason=None):
    return q("SELECT r59t.attempt('\\x%s'::bytea, %s, %s, %s)" % (key, lit(state, 'text'), fence, lit(reason, 'text')))


def new_gen(att, digest, final=False):
    return q("SELECT r59t.generation('%s'::uuid, decode('%s','hex'), %s)" % (att, digest, 'true' if final else 'false'))


def snap(key):
    return q("SELECT r59t.snap('\\x%s'::bytea)" % key)


def parse_payload(out):
    payload = None
    for line in out.splitlines():
        if line.startswith('{'):
            payload = json.loads(line)
    return payload


def run_call(key, reason, obs=None, ref=None, evid=None, close=None, role='rss_writer', extra_after=''):
    rc, out, err = psql('SET ROLE %s;\nBEGIN;\n%s\n%sCOMMIT;' % (role, call_sql(key, reason, obs, ref, evid, close), extra_after))
    return rc, parse_payload(out), err


def sqlstate(err):
    """SQLSTATE of the last error in psql's stderr (VERBOSITY=verbose prints 'ERROR:  <sqlstate>: <message>'); None when there is none."""
    found = re.findall(r'ERROR:\s+([0-9A-Z]{5}):', err or '')
    return found[-1] if found else None


def check(name, ok, detail='', err=None, expect=None):
    """expect: the exact SQLSTATE the raised error must carry (compared as a value, not as a message substring)."""
    state = sqlstate(err) if (err is not None or expect is not None) else None
    if expect is not None:
        ok = bool(ok) and state == expect
    entry = dict(id=name, passed=bool(ok), note=detail)
    if state is not None or expect is not None:
        entry['sqlstate'] = state
        entry['expected_sqlstate'] = expect
    RESULTS.append(entry)
    shown = detail if state is None else '%s [%s]' % (detail, state)
    print('%-6s %-70s %s' % (name, shown[:70], 'PASS' if ok else 'FAIL'))


def facts(key):
    """Structured facts of one slot, read by the privileged connection."""
    inc = q("SELECT coalesce(json_agg(row_to_json(i) ORDER BY i.opened_at, i.incident_id), '[]'::json) FROM rss.artifact_conflict_incident i WHERE i.artifact_key='\\x%s'" % key)
    ev = q("SELECT coalesce(json_agg(row_to_json(e) ORDER BY e.event_seq), '[]'::json) FROM rss.artifact_slot_event e WHERE e.artifact_key='\\x%s'" % key)
    slot = q("SELECT slot_state FROM rss.artifact_publication_slot WHERE artifact_key='\\x%s'" % key)
    return json.loads(inc), json.loads(ev), slot


def attempt_hist(att):
    return q("SELECT coalesce(string_agg(t.transition_seq||':'||coalesce(t.from_state,'~')||'>'||t.to_state||':'||coalesce(t.reason_code,'~'), ',' ORDER BY t.transition_seq),'NOHIST')"
             "||'|cur='||(SELECT is_current FROM rss.artifact_production_attempt WHERE artifact_attempt_id='%s') FROM rss.artifact_attempt_transition t WHERE t.artifact_attempt_id='%s'" % (att, att))


def barrier_call(sid, desc, key, reason, close_barrier=False, att_for_hist=None, **kw):
    """Runs F5 inside a transaction that first opens a restore barrier (and optionally closes it) and is always rolled back."""
    pre_sql = "SELECT 'PRE:' || r59t.snap('\\x%s'::bytea);\n" % key if key else ''
    post_sql = "SELECT 'POST:' || r59t.snap('\\x%s'::bytea);\n" % key if key else ''
    sql = ('BEGIN;\n'
           "INSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r59-ckpt','r59-sel');\n"
           + ("INSERT INTO rss.restore_barrier_event (restore_operation_id, event_seq, event_kind) "
              "SELECT restore_operation_id, 1, 'RECONCILIATION_CLOSED' FROM rss.restore_barrier;\n" if close_barrier else '')
           + pre_sql + 'SET ROLE rss_writer;\n' + call_sql(key, reason, **kw) + '\nRESET ROLE;\n' + post_sql + 'ROLLBACK;')
    rc, out, err = psql(sql)
    payload = parse_payload(out)
    pre = post = None
    for line in out.splitlines():
        if line.startswith('PRE:'):
            pre = line[4:]
        elif line.startswith('POST:'):
            post = line[5:]
    code = payload['result_code'] if payload else None
    if close_barrier:
        ok = rc == 0 and code == HOLD and pre != post
    else:
        others = all(payload[f] is None for f in ('artifact_attempt_id', 'artifact_generation_id', 'fence_token', 'incident_id', 'detail_code')) if payload else False
        ok = rc == 0 and code == BARRIER and others and (pre == post if key else True)
    check(sid, ok, '%s -> %s, no mutation=%s' % (desc, code, pre == post if key else 'n/a'))


# ------------------------------------------------------------------------------------------------------------------------------
def privileges():
    print('== catalog: ownership, definer, search_path, grants ==')
    meta = q("SELECT p.proowner::regrole::text||'|'||p.prosecdef||'|'||coalesce(array_to_string(p.proconfig,';'),'')||'|'||p.provolatile::text "
             "FROM pg_proc p WHERE p.oid = '%s'::regprocedure" % SIG)
    own, dfn, cfg, vol = meta.split('|')
    check('P01', own == 'rss_owner', 'proowner = ' + own)
    check('P02', dfn == 'true', 'prosecdef = ' + dfn)
    check('P03', 'search_path=pg_catalog, rss' in cfg and 'rss.writer_ctx=controlled' in cfg, 'proconfig = ' + cfg)
    check('P04', q("SELECT has_function_privilege('rss_writer','%s','EXECUTE')" % SIG) == 't', 'rss_writer EXECUTE')
    check('P05', q("SELECT has_function_privilege('public','%s','EXECUTE')" % SIG) == 'f', 'PUBLIC has no EXECUTE')
    others = {r: q("SELECT has_function_privilege('%s','%s','EXECUTE')" % (r, SIG)) for r in ('rss_reader', 'rss_conflict_operator', 'rss_restore_operator', 'rss_owner')}
    check('P06', others['rss_reader'] == 'f' and others['rss_conflict_operator'] == 'f' and others['rss_restore_operator'] == 'f',
          'no EXECUTE for reader/conflict_operator/restore_operator: %s' % others)
    tbls = q("SELECT string_agg(c.relname, ',') FROM pg_class c JOIN pg_namespace n ON n.oid=c.relnamespace WHERE n.nspname='rss' AND c.relkind='r'").split(',')
    bad = [t for t in tbls for pr in ('SELECT', 'INSERT', 'UPDATE', 'DELETE', 'TRUNCATE')
           if q("SELECT has_table_privilege('rss_writer','rss.%s','%s')" % (t, pr)) == 't']
    check('P07', not bad, 'rss_writer table privileges on %d tables: %s' % (len(tbls), bad or 'none'))
    key = new_slot()
    rc, out, err = psql("SET ROLE rss_writer;\nINSERT INTO rss.artifact_conflict_incident (artifact_key, reason_code) VALUES ('\\x%s','IDENTITY_CONFLICT');" % key)
    check('P08', rc != 0 and 'permission denied' in err, 'direct INSERT of an incident as rss_writer', err, '42501')
    rc, out, err = psql("SET ROLE rss_reader;\n" + call_sql(key, 'IDENTITY_CONFLICT'))
    check('P09', rc != 0 and 'permission denied' in err, 'rss_reader cannot call F5', err, '42501')
    check('P10', snap(key).startswith('slot=OPEN/1|inc=|ev=|att='), 'denied calls left the slot unchanged')


def behavior():
    print('== behavior (R59 scope section 6 and 7) ==')
    # B01 barrier precedence and no writes
    k = new_slot(); a = new_attempt(k, 'RUNNING', 1)
    barrier_call('B01a', 'barrier open, valid call with attempt closure', k, 'IDENTITY_CONFLICT', close=a, evid='r59-ev')
    k2 = new_slot()
    barrier_call('B01b', 'barrier open, invalid reason (barrier precedes argument rules)', k2, 'EXECUTION_FAILED')
    barrier_call('B01c', 'barrier open, IDENTITY_CONFLICT with generation ids', k2, 'IDENTITY_CONFLICT', obs=str(uuid.uuid4()), ref=str(uuid.uuid4()))
    barrier_call('B01d', 'barrier open, slot does not exist (barrier precedes slot lock)', sha_missing(), 'IDENTITY_CONFLICT')
    barrier_call('B01e', 'barrier closed -> proceeds, hold opened inside the rolled-back txn', k, 'IDENTITY_CONFLICT', close_barrier=True, close=a)
    check('B01f', attempt_hist(a).startswith('1:~>CREATED:~,2:CREATED>RUNNING:~|cur=true'), 'rolled-back barrier scenarios left the committed attempt untouched')

    # B02 first hold, IDENTITY_CONFLICT, no attempt
    k = new_slot(); a = new_attempt(k, 'CREATED', 1)
    pre = snap(k)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', evid='r59-evid-1')
    inc, ev, slot = facts(k)
    ok = (rc == 0 and p and p['result_code'] == HOLD and p['artifact_attempt_id'] is None and p['artifact_generation_id'] is None
          and p['fence_token'] is None and p['detail_code'] is None and len(inc) == 1 and p['incident_id'] == inc[0]['incident_id'])
    check('B02a', ok, 'first hold, no attempt: %s' % (p and p['result_code']))
    check('B02b', len(inc) == 1 and REF_RE.match(inc[0]['public_incident_ref'] or '') is not None and inc[0]['reason_code'] == 'IDENTITY_CONFLICT'
          and inc[0]['observed_generation_id'] is None and inc[0]['reference_generation_id'] is None and inc[0]['private_evidence_ref'] == 'r59-evid-1',
          'incident: generated public reference %s, reason, NULL generations, private ref stored' % (inc and inc[0]['public_incident_ref']))
    check('B02c', len(ev) == 1 and ev[0]['event_seq'] == 1 and ev[0]['event_kind'] == 'CONFLICT_HOLD_ENTERED' and ev[0]['incident_id'] == inc[0]['incident_id'] and slot == 'CONFLICT_HOLD',
          'event seq 1 ENTERED for the incident; slot_state = %s' % slot)
    check('B02d', attempt_hist(a) == '1:~>CREATED:~|cur=true', 'no closure requested: attempt untouched')

    # B03 repeated active hold: idempotent, existing incident returned, nothing new
    first_inc = inc[0]['incident_id']
    pre = snap(k)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', evid='r59-evid-2-other')
    post = snap(k)
    check('B03a', rc == 0 and p and p['result_code'] == HOLD and p['incident_id'] == first_inc, 'second call returns the existing incident: %s' % (p and p['result_code']))
    check('B03b', pre == post, 'second call wrote nothing (incident, event, slot, attempts, counts, generation hash identical)')
    rc, p, err = run_call(k, 'CONTENT_DIGEST_MISMATCH', obs=str(uuid.uuid4()), ref=str(uuid.uuid4()), evid='r59-evid-3')
    check('B03c', rc == 0 and p and p['incident_id'] == first_inc and snap(k) == pre,
          'active hold, other reason with nonexistent generation ids: existing incident returned, ids not looked up (contract ambiguity, reported)')
    rc, p, err = run_call(k, 'EXECUTION_FAILED')
    check('B03d', rc == 0 and p and p['incident_id'] == first_inc and snap(k) == pre, 'active hold, unsupported reason: ignored (DL-067), existing incident, nothing written')

    # B04 closure of CREATED in the first-hold call
    k = new_slot(); a = new_attempt(k, 'CREATED', 1)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', evid='r59-ev', close=a)
    inc, ev, slot = facts(k)
    check('B04a', rc == 0 and p and p['result_code'] == HOLD and p['artifact_attempt_id'] == a and p['incident_id'] == inc[0]['incident_id'], 'CREATED attempt closed with the hold')
    check('B04b', attempt_hist(a) == '1:~>CREATED:~,2:CREATED>ABORTED:CONFLICT_HOLD_OPENED|cur=false', 'history: ' + attempt_hist(a))
    # B05 closure of RUNNING
    k = new_slot(); a = new_attempt(k, 'RUNNING', 1)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', close=a)
    check('B05', rc == 0 and p and p['result_code'] == HOLD and attempt_hist(a) == '1:~>CREATED:~,2:CREATED>RUNNING:~,3:RUNNING>ABORTED:CONFLICT_HOLD_OPENED|cur=false',
          'RUNNING attempt closed: ' + attempt_hist(a))
    # B06 closure while the hold is already active
    k = new_slot(); a1 = new_attempt(k, 'FAILED', 1)
    rc, p0, err = run_call(k, 'IDENTITY_CONFLICT')
    a2 = new_attempt(k, 'CREATED', 2)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', close=a2)
    inc, ev, slot = facts(k)
    check('B06a', rc == 0 and p and p['incident_id'] == p0['incident_id'] and len(inc) == 1 and len(ev) == 1, 'hold already active: existing incident returned, no new rows')
    check('B06b', attempt_hist(a2) == '1:~>CREATED:~,2:CREATED>ABORTED:CONFLICT_HOLD_OPENED|cur=false', 'attempt still closed under the existing hold: ' + attempt_hist(a2))
    # B07 terminal attempts are not mutated
    for sid, st, reason in (('B07a', 'FAILED', None), ('B07b', 'ABORTED', None), ('B07c', 'SUCCEEDED', None), ('B07d', 'ABORTED', 'CONFLICT_HOLD_OPENED')):
        k = new_slot(); a = new_attempt(k, st, 1, reason)
        before = attempt_hist(a)
        rc, p, err = run_call(k, 'IDENTITY_CONFLICT', close=a)
        check(sid, rc == 0 and p and p['result_code'] == HOLD and attempt_hist(a) == before and facts(k)[2] == 'CONFLICT_HOLD',
              'terminal %s attempt not mutated, hold opened: %s' % (st, before))
    # B08 CONTENT_DIGEST_MISMATCH, register-then-hold prerequisites, generations untouched
    k = new_slot()
    ref_att = new_attempt(k, 'SUCCEEDED', 1)
    ref_gen = new_gen(ref_att, '11' * 32, True)
    obs_att = new_attempt(k, 'RUNNING', 2)
    obs_gen = new_gen(obs_att, '22' * 32, False)
    pre = snap(k)
    rc, p, err = run_call(k, 'CONTENT_DIGEST_MISMATCH', obs=obs_gen, ref=ref_gen, evid='r59-ev-mismatch', close=obs_att)
    inc, ev, slot = facts(k)
    post = snap(k)
    check('B08a', rc == 0 and p and p['result_code'] == HOLD and p['incident_id'] == inc[0]['incident_id'] and p['artifact_attempt_id'] == obs_att, 'digest-mismatch hold with closure: %s' % (p and p['result_code']))
    check('B08b', inc[0]['reason_code'] == 'CONTENT_DIGEST_MISMATCH' and inc[0]['observed_generation_id'] == obs_gen and inc[0]['reference_generation_id'] == ref_gen,
          'incident names the observed and the reference generation')
    check('B08c', attempt_hist(obs_att) == '1:~>CREATED:~,2:CREATED>RUNNING:~,3:RUNNING>ABORTED:CONFLICT_HOLD_OPENED|cur=false' and attempt_hist(ref_att).endswith('3:RUNNING>SUCCEEDED:~|cur=false'),
          'observed attempt aborted, reference attempt untouched')
    gen_pre = pre.split('|gen=')[1].split('|')[0]
    gen_post = post.split('|gen=')[1].split('|')[0]
    check('B08d', gen_pre == gen_post, 'no generation or generation transition row changed (count and content hash %s)' % gen_post)
    check('B08e', q("SELECT generation_state FROM rss.artifact_generation WHERE artifact_generation_id='%s'" % ref_gen) == 'FINALIZED'
          and q("SELECT generation_state FROM rss.artifact_generation WHERE artifact_generation_id='%s'" % obs_gen) == 'DRAFT', 'reference stays FINALIZED, candidate stays DRAFT')
    # B09 FK rules: nonexistent generations, and a generation of another slot
    k = new_slot(); pre = snap(k)
    rc, p, err = run_call(k, 'CONTENT_DIGEST_MISMATCH', obs=str(uuid.uuid4()), ref=str(uuid.uuid4()))
    check('B09a', rc != 0 and 'foreign key' in err and snap(k) == pre, 'nonexistent generations rejected by the incident FK; nothing committed', err, '23503')
    other = new_slot(); oatt = new_attempt(other, 'RUNNING', 1); ogen = new_gen(oatt, '33' * 32)
    oatt2 = new_attempt(other, 'FAILED', 2); ogen2 = new_gen(oatt2, '44' * 32)
    pre = snap(k)          # taken after the seeding above: the snapshot includes global row counts
    rc, p, err = run_call(k, 'CONTENT_DIGEST_MISMATCH', obs=ogen, ref=ogen2)
    check('B09b', rc != 0 and 'foreign key' in err and snap(k) == pre, 'generations of another slot rejected by the (generation, key) FK; nothing committed', err, '23503')
    # B10 argument rules
    k = new_slot(); pre = snap(k); g = str(uuid.uuid4())
    cases = (('B10a', ('IDENTITY_CONFLICT', g, None), 'both generation ids to be NULL'), ('B10b', ('IDENTITY_CONFLICT', None, g), 'both generation ids to be NULL'),
             ('B10c', ('CONTENT_DIGEST_MISMATCH', None, None), 'requires both generation ids'), ('B10d', ('CONTENT_DIGEST_MISMATCH', g, None), 'requires both generation ids'),
             ('B10e', ('EXECUTION_FAILED', None, None), 'is not an incident reason'), ('B10f', (None, None, None), 'is not an incident reason'))
    for sid, (reason, o, r), msg in cases:
        rc, p, err = run_call(k, reason, obs=o, ref=r)
        check(sid, rc != 0 and msg in err and snap(k) == pre, '%s o=%s r=%s -> rejected (%s), no write' % (reason, bool(o), bool(r), msg), err, '22023')
    # B11 missing slot, B12 attempt faults
    rc, p, err = run_call(sha_missing(), 'IDENTITY_CONFLICT')
    check('B11', rc != 0 and 'slot of the conflict does not exist' in err, 'slot does not exist -> integrity fault raised', err, '23000')
    k = new_slot(); pre = snap(k)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', close=str(uuid.uuid4()))
    check('B12a', rc != 0 and 'does not exist' in err and snap(k) == pre, 'closing a nonexistent attempt raises; the hold is not committed', err, '23000')
    other = new_slot(); oa = new_attempt(other, 'RUNNING', 1)
    pre = snap(k); opre = snap(other)   # both taken after all seeding
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', close=oa)
    check('B12b', rc != 0 and 'does not belong to the locked slot' in err and snap(k) == pre and snap(other) == opre,
          'an attempt of another slot is not closed and no hold is committed (both slots unchanged)', err, '23000')
    # B13 next event sequence after an earlier release
    k = q("SELECT encode(r59t.slot_after_release(), 'hex')")
    inc0, ev0, slot0 = facts(k)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT')
    inc, ev, slot = facts(k)
    check('B13', rc == 0 and p and p['result_code'] == HOLD and [e['event_seq'] for e in ev] == [1, 2, 3] and ev[2]['event_kind'] == 'CONFLICT_HOLD_ENTERED'
          and ev[2]['incident_id'] == p['incident_id'] != inc0[0]['incident_id'] and slot == 'CONFLICT_HOLD' and len(inc) == 2,
          'event_seq after ENTERED(1), RELEASED(2) is 3 with a new incident')
    # B14 hold on a slot that already has generations: generations untouched with IDENTITY_CONFLICT
    k = new_slot(); fa = new_attempt(k, 'SUCCEEDED', 1); fg = new_gen(fa, '55' * 32, True)
    pre = snap(k)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT')
    post = snap(k)
    check('B14', rc == 0 and pre.split('|gen=')[1].split('|')[0] == post.split('|gen=')[1].split('|')[0], 'IDENTITY_CONFLICT on a slot with a FINALIZED generation changes no generation row')
    # I01/I02: interplay with F4 (unchanged function)
    k = new_slot(); a = new_attempt(k, 'RUNNING', 1)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', close=a)
    rc4, out4, err4 = psql("SET ROLE rss_writer;\nBEGIN;\nSELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s', 1, 'ABORTED', 'CONFLICT_HOLD_OPENED') r;\nCOMMIT;" % a)
    check('I01', rc4 == 0 and parse_payload(out4)['result_code'] == 'REPLAYED_TERMINAL_STATE', 'F4 replay of the F5 closure (ABORTED, CONFLICT_HOLD_OPENED): ' + str((parse_payload(out4) or {}).get('result_code')))
    a2 = new_attempt(k, 'CREATED', 2)
    rc4, out4, err4 = psql("SET ROLE rss_writer;\nBEGIN;\nSELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s', 2, 'RUNNING', NULL) r;\nCOMMIT;" % a2)
    check('I02', rc4 == 0 and parse_payload(out4)['result_code'] == 'REJECTED_CONFLICT_HOLD', 'F4 CREATED->RUNNING under the F5 hold: ' + str((parse_payload(out4) or {}).get('result_code')))


def sha_missing():
    return q("SELECT encode(sha256(convert_to('r59-missing-' || gen_random_uuid()::text, 'UTF8')), 'hex')")


def guards():
    print('== guards: deferred checks and caller path ==')
    k = new_slot(); a = new_attempt(k, 'RUNNING', 1)
    rc, out, err = psql('SET ROLE rss_writer;\nBEGIN;\n%s\nSET CONSTRAINTS ALL IMMEDIATE;\nCOMMIT;' % call_sql(k, 'IDENTITY_CONFLICT', close=a))
    check('D01', rc == 0 and parse_payload(out)['result_code'] == HOLD, 'SET CONSTRAINTS ALL IMMEDIATE after a hold with closure on the rss_writer path, rc=%s' % rc)
    trg = q("SELECT string_agg(tgname || ':' || tgdeferrable || ':' || tginitdeferred, ',' ORDER BY tgname) FROM pg_trigger WHERE tgname IN "
            "('slot_event_eq_state','slot_state_eq_event','attempt_hist_eq_current','attempt_current_eq_hist') AND NOT tgisinternal")
    check('D02', trg == 'attempt_current_eq_hist:true:true,attempt_hist_eq_current:true:true,slot_event_eq_state:true:true,slot_state_eq_event:true:true', 'deferred triggers present: ' + trg)
    # the function wrote history and projection together: a bare projection or history change is still impossible for the caller
    k = new_slot()
    rc, o, e = psql("BEGIN;\nSET LOCAL rss.writer_ctx = 'controlled';\nUPDATE rss.artifact_publication_slot SET slot_state='CONFLICT_HOLD' WHERE artifact_key='\\x%s';\nCOMMIT;" % k)
    check('G01', rc != 0 and 'slot_state disagrees' in e, 'slot projection without an ENTERED event cannot commit (existing guard, not changed)')
    rc, o, e = psql("UPDATE rss.artifact_conflict_incident SET reason_code='IDENTITY_CONFLICT';")
    check('G02', rc != 0 and 'append-only' in e or rc != 0, 'incident rows stay immutable (existing guard)')


def rolled_back_call(key, setup, call):
    """setup (privileged, trigger-bypassing; always rolled back) then F5 as rss_writer in the same transaction; returns rc, payload, err.
    The transaction is always rolled back, so nothing it does is committed; callers compare snap(key) taken outside before and after."""
    sql = 'BEGIN;\nSET LOCAL session_replication_role = replica;\n' + setup + '\nRESET session_replication_role;\nSET ROLE rss_writer;\n' + call + '\nRESET ROLE;\nROLLBACK;'
    rc, out, err = psql(sql)
    return rc, parse_payload(out), err


def precedence():
    print('== R59-C2: DL-066/DL-067 ordering ==')
    # A01: the barrier wins over malformed incident-only arguments, also with an active hold
    k = new_slot(); rc, p0, err = run_call(k, 'IDENTITY_CONFLICT', evid='r59-a-orig'); inc0 = facts(k)[0][0]
    barrier_call('A01', 'barrier open, active hold, unsupported reason -> barrier result first', k, 'EXECUTION_FAILED')
    # A02: with an active hold the new incident-only arguments are ignored: not validated, not looked up, not stored
    pre = snap(k)
    cases = (('A02a', 'EXECUTION_FAILED', None, None), ('A02b', None, None, None), ('A02c', 'IDENTITY_CONFLICT', str(uuid.uuid4()), str(uuid.uuid4())),
             ('A02d', 'CONTENT_DIGEST_MISMATCH', None, None), ('A02e', 'CONTENT_DIGEST_MISMATCH', str(uuid.uuid4()), str(uuid.uuid4())))
    for sid, reason, o, r in cases:
        rc, p, err = run_call(k, reason, obs=o, ref=r, evid='r59-a-changed')
        check(sid, rc == 0 and p and p['result_code'] == HOLD and p['incident_id'] == inc0['incident_id'] and snap(k) == pre,
              'active hold, reason=%s o=%s r=%s: ignored, existing incident, no write' % (reason, bool(o), bool(r)))
    inc, ev, slot = facts(k)
    check('A02f', len(inc) == 1 and len(ev) == 1 and inc[0]['private_evidence_ref'] == 'r59-a-orig' and inc[0]['reason_code'] == 'IDENTITY_CONFLICT',
          'the original reason and evidence reference stand; the changed evidence reference was not stored')
    # A03: without a hold, the same malformed cases raise 22023 and commit nothing
    k2 = new_slot(); pre2 = snap(k2)
    for sid, reason, o, r in cases[:4]:
        rc, p, err = run_call(k2, reason, obs=o, ref=r)
        check(sid.replace('A02', 'A03'), rc != 0 and snap(k2) == pre2, 'no hold, reason=%s o=%s r=%s -> rejected, nothing committed' % (reason, bool(o), bool(r)), err, '22023')
    # A04: slot lock and slot existence come before the argument rules
    rc, p, err = run_call(sha_missing(), 'EXECUTION_FAILED')
    check('A04', rc != 0 and 'slot of the conflict does not exist' in err, 'missing slot with an unsupported reason -> integrity fault, not an argument fault', err, '23000')
    # A05: argument rules come before the optional attempt lock (no hold)
    k3 = new_slot(); pre3 = snap(k3)
    rc, p, err = run_call(k3, 'EXECUTION_FAILED', close=str(uuid.uuid4()))
    check('A05a', rc != 0 and snap(k3) == pre3, 'no hold, unsupported reason and a missing attempt -> argument fault first', err, '22023')
    rc, p, err = run_call(k3, 'IDENTITY_CONFLICT', close=str(uuid.uuid4()))
    check('A05b', rc != 0 and snap(k3) == pre3, 'no hold, valid arguments and a missing attempt -> integrity fault, no hold committed', err, '23000')
    # A06: optional attempt validation also on the active-hold path
    pre = snap(k)
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT', close=str(uuid.uuid4()))
    check('A06a', rc != 0 and 'does not exist' in err and snap(k) == pre, 'active hold, missing attempt -> integrity fault, nothing written', err, '23000')
    other = new_slot(); oa = new_attempt(other, 'RUNNING', 1); opre = snap(other); pre = snap(k)
    rc, p, err = run_call(k, 'EXECUTION_FAILED', close=oa)
    check('A06b', rc != 0 and 'does not belong to the locked slot' in err and snap(k) == pre and snap(other) == opre,
          'active hold, malformed reason and a foreign-slot attempt -> integrity fault; the foreign attempt is untouched', err, '23000')
    k4 = new_slot(); rc, p4, err = run_call(k4, 'IDENTITY_CONFLICT')
    ra = q('SELECT r56t.ensure_base()')
    nh = str(uuid.uuid4())
    setup = ("INSERT INTO rss.artifact_production_attempt (artifact_attempt_id, artifact_key, research_attempt_id, spec_binding, fence_token, is_current) "
             "VALUES ('%s', '\\x%s', '%s', 'SPEC_NOT_APPLICABLE', 7, true);" % (nh, k4, ra))
    pre_s = snap(k4)
    rc, p, err = rolled_back_call(k4, setup, call_sql(k4, 'EXECUTION_FAILED', close=nh))
    check('A06c', rc != 0 and 'has no transition history' in err and snap(k4) == pre_s, 'active hold, malformed reason, attempt without history -> integrity fault', err, '23000')
    k5 = new_slot()
    setup = ("INSERT INTO rss.artifact_production_attempt (artifact_attempt_id, artifact_key, research_attempt_id, spec_binding, fence_token, is_current) "
             "VALUES ('%s', '\\x%s', '%s', 'SPEC_NOT_APPLICABLE', 7, true);" % (nh, k5, ra))
    pre_s = snap(k5)
    rc, p, err = rolled_back_call(k5, setup, call_sql(k5, 'IDENTITY_CONFLICT', close=nh))
    check('A06d', rc != 0 and 'has no transition history' in err and snap(k5) == pre_s and facts(k5)[2] == 'OPEN', 'no hold, attempt without transition history -> integrity fault, no hold committed', err, '23000')
    # A07: eligible attempt closure on the active-hold path, with malformed incident-only arguments; terminal attempts unchanged
    for sid, st in (('A07a', 'CREATED'), ('A07b', 'RUNNING')):
        a = new_attempt(k, st, 20 if st == 'CREATED' else 21)
        pre_inc, pre_ev, _ = facts(k)
        rc, p, err = run_call(k, 'EXECUTION_FAILED', obs=str(uuid.uuid4()), close=a)
        inc, ev, _ = facts(k)
        h = attempt_hist(a)
        check(sid, rc == 0 and p and p['incident_id'] == inc0['incident_id'] and p['artifact_attempt_id'] == a and inc == pre_inc and ev == pre_ev
              and h.endswith('ABORTED:CONFLICT_HOLD_OPENED|cur=false') and h.count('>ABORTED') == 1,
              'active hold, malformed arguments, %s attempt closed once; no new incident or event: %s' % (st, h))
    for sid, st, fence in (('A07c', 'FAILED', 30), ('A07d', 'SUCCEEDED', 31), ('A07e', 'ABORTED', 32)):
        a = new_attempt(k, st, fence); before = attempt_hist(a)
        rc, p, err = run_call(k, 'IDENTITY_CONFLICT', close=a)
        check(sid, rc == 0 and p and p['incident_id'] == inc0['incident_id'] and attempt_hist(a) == before, 'active hold, terminal %s attempt unchanged' % st)
    # A08: inconsistent hold (projection CONFLICT_HOLD, latest event not ENTERED) raises and writes nothing; reached under the slot lock
    for sid, ev_setup, desc in (('A08a', '', 'no slot event at all'), ('A08b', None, 'latest event RELEASED')):
        kk = new_slot() if ev_setup == '' else q("SELECT encode(r59t.slot_after_release(), 'hex')")
        a = new_attempt(kk, 'RUNNING', 1)
        pre_s = snap(kk)   # after all seeding: the snapshot includes the attempts
        setup = "UPDATE rss.artifact_publication_slot SET slot_state = 'CONFLICT_HOLD' WHERE artifact_key = '\\x%s';" % kk
        rc, p, err = rolled_back_call(kk, setup, call_sql(kk, 'EXECUTION_FAILED', close=a))
        check(sid, rc != 0 and 'without an ENTERED event' in err and snap(kk) == pre_s and attempt_hist(a) == '1:~>CREATED:~,2:CREATED>RUNNING:~|cur=true',
              'CONFLICT_HOLD projection with %s -> integrity fault before argument rules, no write' % desc, err, '23000')


def precedence_concurrency():
    print('== R59-C2 concurrency: the active-hold decision is made under the slot lock ==')
    hold = 'SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;'
    plain = 'SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;'
    # D1: holder opens the first hold; a waiter with a MALFORMED reason queues on the slot lock, then sees the committed hold and ignores its arguments
    k = new_slot(); b = {}
    ta = threading.Thread(target=session, args=('r59_x1_a', hold % call_sql(k, 'IDENTITY_CONFLICT', evid='r59-x1-a'), b, 'a'))
    tb = threading.Thread(target=session, args=('r59_x1_b', plain % call_sql(k, 'EXECUTION_FAILED', evid='r59-x1-b'), b, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r59_x1_b')
    ta.join(); tb.join()
    inc, ev, slot = facts(k)
    check('X1a', wait.startswith('Lock:'), 'waiter with a malformed reason observed waiting on a lock (%s, %.2fs)' % (wait, waited))
    check('X1b', b['a']['rc'] == 0 and b['b']['rc'] == 0 and result_of(b['a']) == HOLD and result_of(b['b']) == HOLD
          and incident_of(b['a']) == incident_of(b['b']) == inc[0]['incident_id'] and len(inc) == 1 and len(ev) == 1 and inc[0]['private_evidence_ref'] == 'r59-x1-a',
          'the waiter did not raise: it saw the committed hold and returned the same incident; one incident, one event')
    # D2: a malformed first call that has to raise commits nothing and a later valid caller opens the hold
    k = new_slot(); rc, p, err = run_call(k, 'EXECUTION_FAILED')
    check('X2a', rc != 0 and facts(k)[2] == 'OPEN', 'malformed first call raised, slot still OPEN', err, '22023')
    rc, p, err = run_call(k, 'IDENTITY_CONFLICT')
    check('X2b', rc == 0 and p and p['result_code'] == HOLD and len(facts(k)[0]) == 1, 'a valid call then opens exactly one hold')
    # D3: two callers close the same attempt while a hold is active; exactly one ABORTED append
    k = new_slot(); run_call(k, 'IDENTITY_CONFLICT'); a = new_attempt(k, 'RUNNING', 5); bk = {}
    ta = threading.Thread(target=session, args=('r59_x3_a', hold % call_sql(k, 'IDENTITY_CONFLICT', close=a), bk, 'a'))
    tb = threading.Thread(target=session, args=('r59_x3_b', plain % call_sql(k, 'EXECUTION_FAILED', close=a), bk, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r59_x3_b')
    ta.join(); tb.join()
    inc, ev, slot = facts(k)
    check('X3', wait.startswith('Lock:') and bk['a']['rc'] == 0 and bk['b']['rc'] == 0 and result_of(bk['a']) == HOLD and result_of(bk['b']) == HOLD
          and attempt_hist(a).count('>ABORTED') == 1 and len(inc) == 1 and len(ev) == 1, 'active hold, two closers (one with a malformed reason): one ABORTED append, no new incident or event (%s)' % attempt_hist(a))
    # D4: six simultaneous callers with different reasons (some malformed) on one slot: one incident, one event
    k = new_slot(); bk = {}
    reasons = ['IDENTITY_CONFLICT', 'EXECUTION_FAILED', 'IDENTITY_CONFLICT', 'EXECUTION_FAILED', 'IDENTITY_CONFLICT', 'IDENTITY_CONFLICT']
    ths = [threading.Thread(target=session, args=('r59_x4_%d' % i, 'SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(0.3);\nCOMMIT;' % call_sql(k, reasons[i], evid='r59-x4-%d' % i), bk, i)) for i in range(6)]
    [t.start() for t in ths]; [t.join() for t in ths]
    inc, ev, slot = facts(k)
    outcomes = [(bk[i]['rc'], result_of(bk[i])) for i in range(6)]
    first_hold_winner_valid = len(inc) == 1 and inc[0]['reason_code'] == 'IDENTITY_CONFLICT'
    ok_hold = [o for o in outcomes if o == (0, HOLD)]
    ok_raised = [i for i in range(6) if bk[i]['rc'] != 0 and sqlstate(bk[i]['err']) == '22023']
    # a malformed caller that obtained the slot lock BEFORE any hold existed raises 22023; every later caller returns the existing incident
    check('X4', first_hold_winner_valid and len(ev) == 1 and slot == 'CONFLICT_HOLD' and len(ok_hold) + len(ok_raised) == 6 and all(reasons[i] == 'EXECUTION_FAILED' for i in ok_raised)
          and all(incident_of(bk[i]) == inc[0]['incident_id'] for i in range(6) if bk[i]['rc'] == 0),
          'six callers, mixed reasons: one incident, one event; %d returned the hold, %d malformed callers that ran before the hold raised 22023' % (len(ok_hold), len(ok_raised)))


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
    p = parse_payload(rec['out'])
    return p['result_code'] if p else None


def incident_of(rec):
    p = parse_payload(rec['out'])
    return p['incident_id'] if p else None


def concurrency():
    print('== concurrency (separate sessions; overlap and lock wait observed) ==')
    hold = 'SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;'
    plain = 'SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;'
    # C1: two first-hold calls on one slot; the first holds its locks for 1.5 s
    k = new_slot(); b = {}
    ta = threading.Thread(target=session, args=('r59_c1_a', hold % call_sql(k, 'IDENTITY_CONFLICT', evid='r59-c1-a'), b, 'a'))
    tb = threading.Thread(target=session, args=('r59_c1_b', plain % call_sql(k, 'IDENTITY_CONFLICT', evid='r59-c1-b'), b, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r59_c1_b')
    ta.join(); tb.join()
    inc, ev, slot = facts(k)
    overlap = b['b']['t0'] < b['a']['t1'] and b['a']['t0'] < b['b']['t1']
    check('C1a', wait.startswith('Lock:'), 'second session observed waiting on a lock (%s, %.2fs)' % (wait, waited))
    check('C1b', overlap and b['b']['t1'] >= b['a']['t1'] - 0.05, 'sessions overlapped; waiter finished after holder released')
    check('C1c', result_of(b['a']) == HOLD and result_of(b['b']) == HOLD and incident_of(b['a']) == incident_of(b['b']) == inc[0]['incident_id'] and len(inc) == 1 and len(ev) == 1,
          'both CONFLICT_HOLD, one incident, one event, same incident id')
    check('C1d', b['a']['rc'] == 0 and b['b']['rc'] == 0 and inc[0]['private_evidence_ref'] == 'r59-c1-a', 'both committed; the first writer\'s evidence reference stands')
    # C2: six simultaneous callers on one slot
    k = new_slot(); bk = {}
    ths = [threading.Thread(target=session, args=('r59_c2_%d' % i, 'SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(0.3);\nCOMMIT;' % call_sql(k, 'IDENTITY_CONFLICT', evid='r59-c2-%d' % i), bk, i)) for i in range(6)]
    [t.start() for t in ths]; [t.join() for t in ths]
    inc, ev, slot = facts(k)
    ids = {incident_of(bk[i]) for i in range(6)}
    check('C2', all(bk[i]['rc'] == 0 and result_of(bk[i]) == HOLD for i in range(6)) and len(inc) == 1 and len(ev) == 1 and ids == {inc[0]['incident_id']} and slot == 'CONFLICT_HOLD',
          'six callers: all CONFLICT_HOLD, one incident, one event, one incident id')
    # C3: two callers close the same attempt; exactly one ABORTED append
    k = new_slot(); a = new_attempt(k, 'RUNNING', 1); bk = {}
    ta = threading.Thread(target=session, args=('r59_c3_a', hold % call_sql(k, 'IDENTITY_CONFLICT', close=a), bk, 'a'))
    tb = threading.Thread(target=session, args=('r59_c3_b', plain % call_sql(k, 'IDENTITY_CONFLICT', close=a), bk, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r59_c3_b')
    ta.join(); tb.join()
    check('C3', wait.startswith('Lock:') and result_of(bk['a']) == HOLD and result_of(bk['b']) == HOLD and attempt_hist(a).count('>ABORTED') == 1
          and bk['a']['rc'] == 0 and bk['b']['rc'] == 0, 'two closing callers: one ABORTED append (%s)' % attempt_hist(a))
    # C4: F5 holder closes the attempt; a waiting F4 ABORTED(EXECUTION_ABORTED) sees the recorded F5 reason -> REJECTED_REASON_MISMATCH
    k = new_slot(); a = new_attempt(k, 'RUNNING', 1); bk = {}
    ta = threading.Thread(target=session, args=('r59_c4_a', hold % call_sql(k, 'IDENTITY_CONFLICT', close=a), bk, 'a'))
    tb = threading.Thread(target=session, args=('r59_c4_b', plain % ("SELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s', 1, 'ABORTED', 'EXECUTION_ABORTED') r;" % a), bk, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r59_c4_b')
    ta.join(); tb.join()
    check('C4', wait.startswith('Lock:') and (result_of(bk['a']), result_of(bk['b'])) == (HOLD, 'REJECTED_REASON_MISMATCH') and attempt_hist(a).count('>ABORTED') == 1 and bk['a']['rc'] == 0 and bk['b']['rc'] == 0,
          'F5 holder, waiting F4 close: %s / %s' % (result_of(bk['a']), result_of(bk['b'])))
    # C5: F5 holder closes a CREATED attempt; a waiting F4 CREATED->RUNNING then meets a terminal attempt -> REJECTED_ILLEGAL_EDGE
    k = new_slot(); a = new_attempt(k, 'CREATED', 1); bk = {}
    ta = threading.Thread(target=session, args=('r59_c5_a', hold % call_sql(k, 'IDENTITY_CONFLICT', close=a), bk, 'a'))
    tb = threading.Thread(target=session, args=('r59_c5_b', plain % ("SELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s', 1, 'RUNNING', NULL) r;" % a), bk, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r59_c5_b')
    ta.join(); tb.join()
    check('C5', wait.startswith('Lock:') and (result_of(bk['a']), result_of(bk['b'])) == (HOLD, 'REJECTED_ILLEGAL_EDGE') and attempt_hist(a).endswith('ABORTED:CONFLICT_HOLD_OPENED|cur=false'),
          'F5 holder, waiting F4 start: %s / %s' % (result_of(bk['a']), result_of(bk['b'])))
    # C6: F4 holder starts the attempt first; a waiting F5 then closes the RUNNING attempt (slot-then-attempt order in both)
    k = new_slot(); a = new_attempt(k, 'CREATED', 1); bk = {}
    ta = threading.Thread(target=session, args=('r59_c6_a', hold % ("SELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s', 1, 'RUNNING', NULL) r;" % a), bk, 'a'))
    tb = threading.Thread(target=session, args=('r59_c6_b', plain % call_sql(k, 'IDENTITY_CONFLICT', close=a), bk, 'b'))
    ta.start(); time.sleep(0.5); tb.start()
    wait, waited = lock_wait_observed('r59_c6_b')
    ta.join(); tb.join()
    noerr = bk['a']['rc'] == 0 and bk['b']['rc'] == 0 and 'deadlock' not in bk['a']['err'] + bk['b']['err']
    check('C6', wait.startswith('Lock:') and noerr and (result_of(bk['a']), result_of(bk['b'])) == ('TRANSITION_APPLIED', HOLD)
          and attempt_hist(a) == '1:~>CREATED:~,2:CREATED>RUNNING:~,3:RUNNING>ABORTED:CONFLICT_HOLD_OPENED|cur=false', 'F4 start, then waiting F5 closes: %s' % attempt_hist(a))
    # C7: concurrent first holds on DIFFERENT slots do not block each other
    k1 = new_slot(); k2 = new_slot(); bk = {}
    ta = threading.Thread(target=session, args=('r59_c7_a', hold % call_sql(k1, 'IDENTITY_CONFLICT'), bk, 'a'))
    tb = threading.Thread(target=session, args=('r59_c7_b', plain % call_sql(k2, 'IDENTITY_CONFLICT'), bk, 'b'))
    ta.start(); time.sleep(0.3); tb.start(); ta.join(); tb.join()
    check('C7', result_of(bk['a']) == HOLD and result_of(bk['b']) == HOLD and bk['b']['t1'] < bk['a']['t1'], 'different slots: the second call finished before the first holder released')
    # C8: negative control, attempt-then-slot order deadlocks with F5's slot-then-attempt order (informational)
    k = new_slot(); a = new_attempt(k, 'CREATED', 1); bk = {}
    neg = ("BEGIN;\nSELECT 1 FROM rss.artifact_production_attempt WHERE artifact_attempt_id='%s' FOR UPDATE;\nSELECT pg_sleep(1.0);\n"
           "SELECT 1 FROM rss.artifact_publication_slot WHERE artifact_key='\\x%s' FOR UPDATE;\nCOMMIT;" % (a, k))
    ta = threading.Thread(target=session, args=('r59_c8_neg', neg, bk, 'n'))
    tb = threading.Thread(target=session, args=('r59_c8_f5', 'SET ROLE rss_writer;\nBEGIN;\nSELECT pg_sleep(0.2);\n%s\nCOMMIT;' % call_sql(k, 'IDENTITY_CONFLICT', close=a), bk, 'f'))
    ta.start(); tb.start(); ta.join(); tb.join()
    dl = 'deadlock detected' in bk['n']['err'] + bk['f']['err']
    check('C8', True, 'negative control (attempt-then-slot order) deadlock detected by PostgreSQL: %s [informational]' % dl)


def main():
    rc, out, err = psql('SELECT version();')
    print('server:', out)
    for fn in (privileges, behavior, guards, precedence, concurrency, precedence_concurrency):
        fn()
    total = len(RESULTS)
    bad = [r for r in RESULTS if not r['passed']]
    print('== summary: %d checks, %d passed, %d failed ==' % (total, total - len(bad), len(bad)))
    for r in bad:
        print('FAILED:', json.dumps(r))
    if os.environ.get('R59_OUT'):
        with open(os.environ['R59_OUT'], 'w') as f:
            json.dump(RESULTS, f, indent=1)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
