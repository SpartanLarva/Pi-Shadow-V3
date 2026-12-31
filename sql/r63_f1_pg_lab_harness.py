"""V3-RESEARCH-ARCH-001-R63-C1 PostgreSQL Lab harness for F1 rss.reserve_artifact_attempt (DL-070 contract; corrects the R63 harness).

Standalone. Drives psql by subprocess against an ALREADY RUNNING, already prepared V3 test database; it does not start, stop, create or clean
anything (no cluster or database lifecycle) and creates no database object other than synthetic rows. Synthetic data only.
Seeding runs as the connecting superuser with plain INSERTs (every trigger and constraint stays enabled; no session_replication_role); the
function under test is called as role rss_writer, F4 as rss_writer, F5/F6 as their grantees.
Environment: R63_PG_SOCKDIR, R63_PG_PORT, R63_PG_DB (required), R63_OUT (optional path of the results JSON; must not exist).
Every negative case records the SQLSTATE actually reported by the server (psql VERBOSITY=verbose)."""
import hashlib
import json
import os
import re
import subprocess
import sys
import threading
import time
import uuid

sys.dont_write_bytecode = True
ENV = {k: os.environ.get(k) for k in ('R63_PG_SOCKDIR', 'R63_PG_PORT', 'R63_PG_DB')}
if not all(ENV.values()):
    sys.exit('R63_PG_SOCKDIR, R63_PG_PORT and R63_PG_DB are required')
BASE_ENV = dict(os.environ, PGHOST=ENV['R63_PG_SOCKDIR'], PGPORT=ENV['R63_PG_PORT'], PGDATABASE=ENV['R63_PG_DB'])
RESULTS = []
RUN = uuid.uuid4().hex[:12]
COUNTER = [0]
FIELDS = ('result_code', 'artifact_attempt_id', 'artifact_generation_id', 'fence_token', 'incident_id', 'detail_code')
SIG = 'rss.reserve_artifact_attempt(rss.opaque_ref,rss.digest_bytes,bytea,rss.opaque_ref,rss.version_label,rss.opaque_ref,rss.version_label,rss.opaque_ref,rss.digest_bytes,jsonb,uuid)'
TABLES = {'slot': 'artifact_publication_slot', 'parent': 'artifact_slot_parent', 'attempt': 'artifact_production_attempt',
          'trans': 'artifact_attempt_transition', 'idem': 'idempotency_record', 'inc': 'artifact_conflict_incident', 'ev': 'artifact_slot_event',
          'gen': 'artifact_generation', 'gtrans': 'artifact_generation_transition'}


def psql(sql, app='r63_h', timeout=90):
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
    print('%-8s %-78s %s' % (name, shown[:78], entry['status']))


def observed(name, detail, err=None):
    entry = dict(id=name, status='OBSERVED', note=detail, sqlstate=sqlstate(err) if err is not None else None)
    RESULTS.append(entry)
    print('%-8s %-78s %s' % (name, detail[:78], 'OBSERVED'))


def not_exercised(name, detail, evidence):
    RESULTS.append(dict(id=name, status='NOT EXERCISED', note=detail, evidence=evidence))
    print('%-8s %-78s %s' % (name, detail[:78], 'NOT EXERCISED'))


def lit(v, typ):
    return 'NULL::%s' % typ if v is None else "'%s'::%s" % (str(v).replace("'", "''"), typ)


def blit(hexv, typ):
    return 'NULL::%s' % typ if hexv is None else "'\\x%s'::%s" % (hexv, typ)


def parse_payload(out):
    payload = None
    for line in out.splitlines():
        if line.startswith('{'):
            payload = json.loads(line)
    return payload


# ---------------------------------------------------------------- requests and calls
def new_req(tag):
    COUNTER[0] += 1
    data = ('r63-%s-%s-%d' % (RUN, tag, COUNTER[0])).encode()
    return dict(bytes=data.hex(), key=hashlib.sha256(data).hexdigest())


def idem(tag):
    COUNTER[0] += 1
    return 'r63-%s-%s-%d' % (RUN, tag, COUNTER[0])


RAW_NULL = object()


def f1_sql(req, ik, requester, kind='r63.plain', kver='v1', profile='r63-canon', idver='v1', stage=None, spec=None, parents=None, key=None, data=None, raw=None):
    """raw: a JSON text passed to p_parents as is (RAW_NULL passes SQL NULL); otherwise parents (default empty array) is serialized."""
    p = json.dumps(parents if parents is not None else [])
    if raw is not None and raw is not RAW_NULL:
        p = raw
    k = req['key'] if key is None else key
    b = req['bytes'] if data is None else data
    return ("SELECT row_to_json(r) FROM rss.reserve_artifact_attempt(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s) r;"
            % (lit(ik, 'rss.opaque_ref'), blit(k, 'rss.digest_bytes'), blit(b, 'bytea'), lit(profile, 'rss.opaque_ref'), lit(idver, 'rss.version_label'),
               lit(kind, 'rss.opaque_ref'), lit(kver, 'rss.version_label'), lit(stage, 'rss.opaque_ref'), blit(spec, 'rss.digest_bytes'),
               'NULL::jsonb' if raw is RAW_NULL else "'" + p.replace("'", "''") + "'::jsonb", lit(requester, 'uuid')))


def call_f1(req, ik, requester, role='rss_writer', **kw):
    rc, out, err = psql('SET ROLE %s;\nBEGIN;\n%s\nCOMMIT;' % (role, f1_sql(req, ik, requester, **kw)))
    return rc, parse_payload(out), err


def state():
    cols = ', '.join("'%s', (SELECT count(*) FROM rss.%s)" % (k, t) for k, t in TABLES.items())
    hs = ' || '.join("coalesce((SELECT string_agg(x::text, '' ORDER BY x::text) FROM rss.%s x), '')" % t for t in TABLES.values())
    return json.loads(q("SELECT json_build_object('c', json_build_object(%s), 'h', md5(%s))" % (cols, hs)))


def delta(a, b):
    return {k: b['c'][k] - a['c'][k] for k in a['c'] if b['c'][k] != a['c'][k]}


def rows(sql):
    out = q(sql)
    return out.splitlines() if out else []


def slot_row(key):
    out = q("SELECT row_to_json(s) FROM rss.artifact_publication_slot s WHERE s.artifact_key = '\\x%s'" % key)
    return json.loads(out) if out else None


def attempts(key):
    return [json.loads(x) for x in rows("SELECT row_to_json(a) FROM rss.artifact_production_attempt a WHERE a.artifact_key = '\\x%s' ORDER BY a.fence_token" % key)]


def transitions(att):
    return [json.loads(x) for x in rows("SELECT row_to_json(t) FROM rss.artifact_attempt_transition t WHERE t.artifact_attempt_id = '%s' ORDER BY transition_seq" % att)]


def idem_rows(ik):
    return [json.loads(x) for x in rows("SELECT row_to_json(i) FROM rss.idempotency_record i WHERE i.idempotency_key = '%s' ORDER BY idempotency_scope" % ik)]


def parents_rows(key):
    return [json.loads(x) for x in rows("SELECT row_to_json(p) FROM rss.artifact_slot_parent p WHERE p.artifact_key = '\\x%s' ORDER BY parent_ordinal" % key)]


def events(key):
    return [json.loads(x) for x in rows("SELECT row_to_json(e) FROM rss.artifact_slot_event e WHERE e.artifact_key = '\\x%s' ORDER BY event_seq" % key)]


def incidents(key):
    return [json.loads(x) for x in rows("SELECT row_to_json(i) FROM rss.artifact_conflict_incident i WHERE i.artifact_key = '\\x%s'" % key)]


def result_is(p, code, attempt=None, gen=None, fence=None, incident=None):
    """The six op_result fields. attempt/gen/incident: None (must be NULL), True (must be non-NULL) or a value; fence: None or int."""
    if not p or tuple(p.keys()) != FIELDS or p['result_code'] != code or p['detail_code'] is not None:
        return False
    for field, want in (('artifact_attempt_id', attempt), ('artifact_generation_id', gen), ('incident_id', incident)):
        if want is None and p[field] is not None:
            return False
        if want is True and p[field] is None:
            return False
        if want not in (None, True) and p[field] != want:
            return False
    return p['fence_token'] == fence


# ---------------------------------------------------------------- seeds (privileged, plain INSERTs, all guards enabled)
def seed_kinds():
    q("""INSERT INTO rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding) VALUES
           ('r63.plain','v1',false,false,'SPEC_NOT_APPLICABLE'), ('r63.plain','v2',false,false,'SPEC_NOT_APPLICABLE'),
           ('r63.plain2','v1',false,false,'SPEC_NOT_APPLICABLE'), ('r63.stage','v1',true,false,'SPEC_NOT_APPLICABLE'),
           ('r63.spec','v1',false,false,'SPEC_BOUND') ON CONFLICT DO NOTHING""")


def new_requester(final=None, spec=None, no=None):
    """A research-execution attempt with transition history ending in CREATED (final None), RUNNING, SUCCEEDED, FAILED or ABORTED."""
    rid = str(uuid.uuid4())
    if spec is None:
        ins = ("INSERT INTO rss.research_execution_attempt (research_attempt_id, cycle_id, purpose, protocol_identity, code_identity, environment_identity) "
               "VALUES ('%s', (SELECT cycle_id FROM rss.research_execution_attempt WHERE research_attempt_id = r56t.ensure_base()), 'DISCOVERY_DIAGNOSTIC', "
               "'r63-proto', 'r63-code', 'r63-env');" % rid)
    else:
        ins = ("INSERT INTO rss.research_execution_attempt (research_attempt_id, cycle_id, spec_id, purpose, attempt_no, protocol_identity, code_identity, environment_identity) "
               "VALUES ('%s', (SELECT cycle_id FROM rss.research_spec WHERE spec_id = '\\x%s'), '\\x%s', 'CONFIRMATION', %d, 'r63-proto', 'r63-code', 'r63-env');"
               % (rid, spec, spec, no or 1))
    chain = [(1, 'NULL', 'CREATED', None)]
    if final:
        chain.append((2, 'CREATED', 'RUNNING', None))
    if final in ('SUCCEEDED', 'FAILED', 'ABORTED'):
        chain.append((3, 'RUNNING', final, 'R63_REASON' if final != 'SUCCEEDED' else None))
    stmts = [ins]
    for seq, frm, to, reason in chain:
        stmts.append("INSERT INTO rss.research_attempt_transition (research_attempt_id, transition_seq, from_state, to_state, reason_code) VALUES ('%s', %d, %s, '%s', %s);"
                     % (rid, seq, 'NULL' if frm == 'NULL' else "'%s'" % frm, to, 'NULL' if reason is None else "'%s'" % reason))
    q('BEGIN;\n' + '\n'.join(stmts) + '\nCOMMIT;')
    return rid


def new_spec():
    """A SPEC (cycle, promoted cell, spec rows) in a fresh cycle. Returns the spec id (hex)."""
    COUNTER[0] += 1
    raw = ('r63-spec-%s-%d' % (RUN, COUNTER[0])).encode()
    spec = hashlib.sha256(raw).hexdigest()
    cyc, cell = str(uuid.uuid4()), str(uuid.uuid4())
    q("""BEGIN;
SELECT set_config('rss.writer_ctx', 'controlled', true);
INSERT INTO rss.research_cycle (cycle_id, workflow_grammar_version, research_objective_id, discovery_period, data_contract_id, code_identity,
    environment_identity, pre_cycle_history_digest, pre_cycle_history_alg, candidate_generation_rule_id, candidate_generation_rule_version,
    promotion_rule_id, promotion_rule_version)
VALUES ('%(cyc)s', 'v1', 'r63-obj', tstzrange('2020-01-01', '2020-02-01'), 'r63-dc', 'r63-code', 'r63-env', sha256('r63-pre'), 'sha256', 'r63-gen', 'v1', 'r63-promo', 'v1');
INSERT INTO rss.candidate_cell (cell_id, cycle_id, coordinates, coordinates_digest, coordinates_digest_alg)
VALUES ('%(cell)s', '%(cyc)s', '{}'::jsonb, sha256(convert_to('%(cell)s', 'UTF8')), 'sha256');
INSERT INTO rss.cell_disposition (cell_id, cycle_id, disposition, reason_code, promotion_rule_id, promotion_rule_version, sufficiency_status)
VALUES ('%(cell)s', '%(cyc)s', 'PROMOTED', 'R63_PROMOTED', 'r63-promo', 'v1', 'SUFFICIENT');
INSERT INTO rss.research_spec (spec_id, canonical_spec, cycle_id, source_cell_id, hypothesis_family_id, statistic_id, data_contract_id, code_identity,
    protocol_identity, environment_identity, selection_rule_version, pre_confirmation_history_digest, pre_confirmation_history_alg, inferential_validity_status)
VALUES ('\\x%(spec)s', '\\x%(raw)s', '%(cyc)s', '%(cell)s', 'r63-fam', 'r63-stat', 'r63-dc', 'r63-code', 'r63-proto', 'r63-env', 'v1', sha256('r63-hist'), 'sha256', 'NOT_ASSESSED');
COMMIT;""" % dict(cyc=cyc, cell=cell, spec=spec, raw=raw.hex()))
    return spec


def new_parent(final=True):
    """A parent slot with an attempt and one generation (FINALIZED or DRAFT) via the R59 helpers. Returns (key hex, digest hex)."""
    out = q("""SELECT r59t.slot() AS k \\gset
SELECT r59t.attempt(:'k'::bytea, 'SUCCEEDED', 1) AS a \\gset
SELECT encode(sha256(convert_to(gen_random_uuid()::text, 'UTF8')), 'hex') AS d \\gset
SELECT r59t.generation(:'a'::uuid, decode(:'d', 'hex'), %s) AS g \\gset
SELECT encode(:'k'::bytea, 'hex') || ' ' || :'d';""" % ('true' if final else 'false'))
    key, dig = out.split()
    return key, dig


def parent_json(role, pk, pd):
    return dict(role=role, parent_artifact_key=pk, parent_content_digest=pd)


def seeded_slot(kind_state=None):
    """A slot built by the R59 helper (kind r56.kind/v1, profile r56-canon, version v1, no parents). Returns a request dict with the stored bytes."""
    key = q("SELECT encode(r59t.slot(), 'hex')")
    data = q("SELECT encode(canonical_request, 'hex') FROM rss.artifact_publication_slot WHERE artifact_key = '\\x%s'" % key)
    return dict(bytes=data, key=key)


SEED_KW = dict(kind='r56.kind', kver='v1', profile='r56-canon', idver='v1')


# ---------------------------------------------------------------- catalog and privileges
def catalog():
    print('== catalog: ownership, definer, configuration, ACL ==')
    row = q("SELECT proowner::regrole::text || '|' || prosecdef || '|' || array_to_string(proconfig, ';') || '|' || coalesce(proacl::text,'NULL') FROM pg_proc WHERE oid = '%s'::regprocedure" % SIG)
    owner, secdef, cfg, acl = row.split('|', 3)
    check('C01', owner == 'rss_owner' and secdef == 'true', 'owner rss_owner, SECURITY DEFINER: %s %s' % (owner, secdef))
    check('C02', cfg == 'search_path=pg_catalog, rss;rss.writer_ctx=controlled', 'proconfig: ' + cfg)
    check('C03', acl == '{rss_owner=X/rss_owner,rss_writer=X/rss_owner}', 'proacl: ' + acl)
    ex = {r: q("SELECT has_function_privilege('%s','%s','EXECUTE')" % (r, SIG)) for r in ('rss_writer', 'rss_conflict_operator', 'rss_reader', 'rss_restore_operator', 'public')}
    check('C04', ex == {'rss_writer': 't', 'rss_conflict_operator': 'f', 'rss_reader': 'f', 'rss_restore_operator': 'f', 'public': 'f'}, 'EXECUTE: ' + json.dumps(ex, sort_keys=True))
    bad = q("""SELECT coalesce(string_agg(r || ':' || c.relname, ','), 'none') FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace,
               unnest(ARRAY['rss_writer','rss_conflict_operator','rss_reader','rss_restore_operator']) r,
               unnest(ARRAY['INSERT','UPDATE','DELETE','TRUNCATE','REFERENCES','TRIGGER']) pr
               WHERE n.nspname = 'rss' AND c.relkind = 'r' AND has_table_privilege(r, c.oid, pr)""")
    check('C05', bad == 'none', 'no write-class table privilege for any caller role over the rss tables: ' + bad)
    req = new_req('c'); rq = new_requester(); a = state()
    for sid, role in (('C06', 'rss_conflict_operator'), ('C07', 'rss_reader'), ('C08', 'rss_restore_operator')):
        rc, p, err = call_f1(req, idem('c'), rq, role=role)
        check(sid, rc != 0 and p is None and state() == a, '%s cannot call F1; no write' % role, err, '42501')
    rc, out, err = psql("SET ROLE rss_writer;\nINSERT INTO rss.artifact_publication_slot (artifact_key) VALUES ('\\x%s');" % req['key'])
    check('C09', rc != 0 and state() == a, 'direct INSERT into the slot table as rss_writer', err, '42501')


# ---------------------------------------------------------------- P0 and early rejections
def barrier_call(sid, desc, req, rq, expect_code, close_barrier=False, **kw):
    pre = state()
    sql = ('BEGIN;\n'
           "INSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r63-ckpt','r63-sel');\n"
           + ("INSERT INTO rss.restore_barrier_event (restore_operation_id, event_seq, event_kind) "
              "SELECT restore_operation_id, 1, 'RECONCILIATION_CLOSED' FROM rss.restore_barrier;\n" if close_barrier else '')
           + 'SET ROLE rss_writer;\n' + f1_sql(req, idem('b'), rq, **kw) + '\nRESET ROLE;\nROLLBACK;')
    rc, out, err = psql(sql)
    p = parse_payload(out)
    if expect_code == 'REJECTED_RESTORE_BARRIER':
        ok = rc == 0 and result_is(p, expect_code)
    else:
        ok = rc == 0 and p and p['result_code'] == expect_code
    check(sid, ok and state() == pre and slot_row(req['key']) is None, '%s -> %s; nothing committed' % (desc, p and p['result_code']))


def p0_and_early():
    print('== P0 barrier and early rejections ==')
    rq = new_requester()
    barrier_call('B01a', 'barrier open, valid new request', new_req('b'), rq, 'REJECTED_RESTORE_BARRIER')
    bad = new_req('b')
    barrier_call('B01b', 'barrier open, key does not match the bytes (barrier first)', bad, rq, 'REJECTED_RESTORE_BARRIER', key='ab' * 32)
    barrier_call('B01c', 'barrier open, unknown kind (barrier first)', new_req('b'), rq, 'REJECTED_RESTORE_BARRIER', kind='r63.none')
    barrier_call('B01d', 'barrier open, nonexistent requester (barrier first)', new_req('b'), str(uuid.uuid4()), 'REJECTED_RESTORE_BARRIER')
    barrier_call('B01e', 'barrier closed again -> reservation proceeds inside the rolled-back transaction', new_req('b'), rq, 'RESERVED', close_barrier=True)

    def rej(sid, desc, code, req, requester, expect_key_slot=False, **kw):
        a = state()
        rc, p, err = call_f1(req, idem('e'), requester, **kw)
        check(sid, rc == 0 and result_is(p, code) and state() == a and slot_row(req['key']) is None, desc + ': result_code only, no write, no slot', err)

    req = new_req('k')
    rej('K01', 'key differs from sha256(bytes)', 'REJECTED_KEY_DIGEST_MISMATCH', req, rq, key=hashlib.sha256(b'other').hexdigest())
    rej('K02', 'NULL canonical request bytes', 'REJECTED_KEY_DIGEST_MISMATCH', req, rq, data=None if False else None) if False else None
    a = state()
    rc, out, err = psql("SET ROLE rss_writer;\nBEGIN;\nSELECT row_to_json(r) FROM rss.reserve_artifact_attempt('%s', '\\x%s'::rss.digest_bytes, NULL::bytea, 'r63-canon', 'v1', 'r63.plain', 'v1', NULL, NULL, '[]'::jsonb, '%s'::uuid) r;\nCOMMIT;"
                        % (idem('k'), req['key'], rq))
    check('K02', rc == 0 and result_is(parse_payload(out), 'REJECTED_KEY_DIGEST_MISMATCH') and state() == a, 'NULL canonical request bytes: result_code only, no write', err)
    rej('KC01', 'unknown kind', 'REJECTED_KIND_CONTRACT', new_req('kc'), rq, kind='r63.none')
    rej('KC02', 'unknown kind contract version', 'REJECTED_KIND_CONTRACT', new_req('kc'), rq, kver='v9')
    rej('KC03', 'inferential stage given for a non-stage kind', 'REJECTED_KIND_CONTRACT', new_req('kc'), rq, stage='r63-stage')
    rej('KC04', 'inferential stage missing for a stage-bearing kind', 'REJECTED_KIND_CONTRACT', new_req('kc'), rq, kind='r63.stage')
    rej('SP01', 'nonexistent requester', 'REJECTED_SPEC_MISMATCH', new_req('sp'), str(uuid.uuid4()))
    rej('SP02', 'NULL requester', 'REJECTED_SPEC_MISMATCH', new_req('sp'), None)
    for sid, st in (('SP03', 'SUCCEEDED'), ('SP04', 'FAILED'), ('SP05', 'ABORTED')):
        rej(sid, 'requester in terminal state %s' % st, 'REJECTED_SPEC_MISMATCH', new_req('sp'), new_requester(st))
    spec = new_spec(); other = new_spec(); rq_spec = new_requester(spec=spec, no=1)
    rej('SP06', 'SPEC_BOUND kind with NULL SPEC', 'REJECTED_SPEC_MISMATCH', new_req('sp'), rq_spec, kind='r63.spec')
    rej('SP07', 'SPEC_BOUND kind with an unknown SPEC', 'REJECTED_SPEC_MISMATCH', new_req('sp'), rq_spec, kind='r63.spec', spec=hashlib.sha256(b'no-spec').hexdigest())
    rej('SP08', 'SPEC_BOUND kind, requester without SPEC', 'REJECTED_SPEC_MISMATCH', new_req('sp'), rq, kind='r63.spec', spec=spec)
    rej('SP09', 'SPEC_BOUND kind, requester of another SPEC', 'REJECTED_SPEC_MISMATCH', new_req('sp'), rq_spec, kind='r63.spec', spec=other)
    rej('SP10', 'SPEC_NOT_APPLICABLE kind with a SPEC supplied', 'REJECTED_SPEC_MISMATCH', new_req('sp'), rq_spec, spec=spec)
    # the SPEC rule applies to a requester that would only attach
    req = new_req('sp-att'); ra = new_requester(); rb = new_requester('FAILED')
    rc, p, err = call_f1(req, idem('sp'), ra)
    a = state()
    rc2, p2, err2 = call_f1(req, idem('sp'), rb)
    check('SP11', rc == 0 and p['result_code'] == 'RESERVED' and rc2 == 0 and result_is(p2, 'REJECTED_SPEC_MISMATCH') and state() == a,
          'a terminal requester that would only attach is rejected; no write', err2)


# ---------------------------------------------------------------- parents
def parents():
    print('== parents (new slot only) ==')
    rq = new_requester()
    pk1, pd1 = new_parent(True); pk2, pd2 = new_parent(True); dk, dd = new_parent(False)

    def rej(sid, desc, plist):
        req = new_req('p'); a = state()
        rc, p, err = call_f1(req, idem('p'), rq, parents=plist)
        check(sid, rc == 0 and result_is(p, 'REJECTED_PARENT_NOT_FINALIZED') and state() == a and slot_row(req['key']) is None, desc + ': no slot, no write', err)

    rej('PA01', 'parent has only a DRAFT generation', [parent_json('input', dk, dd)])
    rej('PA02', 'unknown parent slot', [parent_json('input', hashlib.sha256(b'none' + RUN.encode()).hexdigest(), pd1)])
    rej('PA03', 'finalized parent, wrong content digest', [parent_json('input', pk1, pd2)])
    rej('PA04', 'first parent valid, second not finalized', [parent_json('a', pk1, pd1), parent_json('b', dk, dd)])
    req = new_req('p'); a = state()
    rc, p, err = call_f1(req, idem('p'), rq, parents=[dict(role='input')])
    check('PA05', rc != 0 and p is None and state() == a and slot_row(req['key']) is None and 'P_PARENTS_ELEMENT_FIELD_SET' in (err or ''),
          'parent element without the required fields: named 22023 case (DL-070), no write', err, '22023')
    req = new_req('p'); a = state(); ik = idem('p')
    plist = [parent_json('left', pk1, pd1), parent_json('right', pk2, pd2)]
    rc, p, err = call_f1(req, ik, rq, parents=plist)
    d = delta(a, state())
    pr = parents_rows(req['key']); s = slot_row(req['key'])
    check('PA06', rc == 0 and result_is(p, 'RESERVED', attempt=True, fence=1) and d == {'slot': 1, 'parent': 2, 'attempt': 1, 'trans': 1, 'idem': 1},
          'two finalized parents: RESERVED; delta %s' % d, err)
    check('PA07', [(x['parent_ordinal'], x['parent_role'], x['parent_artifact_key'], x['parent_content_digest']) for x in pr]
          == [(1, 'left', '\\x' + pk1, '\\x' + pd1), (2, 'right', '\\x' + pk2, '\\x' + pd2)] and s['parent_count'] == 2, 'slot-parent rows in order with role, key and digest; parent_count 2')
    a = state()
    rc, p2, err = call_f1(req, idem('p'), rq, parents=plist)
    check('PA08', rc == 0 and result_is(p2, 'ATTACHED_TO_ACTIVE', attempt=p['artifact_attempt_id'], fence=1) and delta(a, state()) == {'idem': 1},
          'same parents again on the existing slot: attach; only an idempotency row is added', err)
    for sid, desc, alt in (('PA09', 'reversed order', [plist[1], plist[0]]), ('PA10', 'one parent missing', [plist[0]]),
                           ('PA11', 'one parent added', plist + [parent_json('extra', pk1, pd1)]),
                           ('PA12', 'a different role', [parent_json('other', pk1, pd1), plist[1]]),
                           ('PA13', 'a different parent digest', [plist[0], parent_json('right', pk2, pd1)]),
                           ('PA14', 'an empty parent list', [])):
        r = new_req('p'); rc, pa, err = call_f1(r, idem('p'), rq, parents=plist)
        before = state()
        rc, pb, err = call_f1(r, idem('p'), rq, parents=alt)
        inc = incidents(r['key']); s2 = slot_row(r['key'])
        check(sid, rc == 0 and result_is(pb, 'CONFLICT_HOLD', incident=True) and s2['slot_state'] == 'CONFLICT_HOLD' and len(inc) == 1
              and inc[0]['reason_code'] == 'IDENTITY_CONFLICT' and delta(before, state()) == {'inc': 1, 'ev': 1},
              'stored parent list differs (%s): CONFLICT_HOLD; incident and event only' % desc, err)


# ---------------------------------------------------------------- new attempt, idempotency, attach
def reserve_and_idempotency():
    print('== new slot and attempt, idempotency, attach ==')
    rq = new_requester(); rq2 = new_requester(); rq_t = new_requester('SUCCEEDED')
    req = new_req('n'); ik = idem('n'); a = state()
    rc, p, err = call_f1(req, ik, rq)
    d = delta(a, state()); s = slot_row(req['key']); at = attempts(req['key']); tr = transitions(at[0]['artifact_attempt_id']) if at else []; ir = idem_rows(ik)
    check('N01', rc == 0 and result_is(p, 'RESERVED', attempt=True, fence=1) and d == {'slot': 1, 'attempt': 1, 'trans': 1, 'idem': 1}, 'new slot: RESERVED fence 1; delta %s' % d, err)
    check('N02', s and s['slot_state'] == 'OPEN' and s['current_fence'] == 1 and s['canonicalization_profile_id'] == 'r63-canon' and s['identity_contract_version'] == 'v1'
          and s['artifact_kind_id'] == 'r63.plain' and s['kind_contract_version'] == 'v1' and s['stage_bearing'] is False and s['spec_binding'] == 'SPEC_NOT_APPLICABLE'
          and s['spec_id'] is None and s['parent_count'] == 0 and s['artifact_key_alg'] == 'sha256' and s['canonical_request'] == '\\x' + req['bytes'],
          'slot row holds the supplied identity values; OPEN; fence 1')
    check('N03', len(at) == 1 and at[0]['artifact_attempt_id'] == p['artifact_attempt_id'] and at[0]['fence_token'] == 1 and at[0]['is_current'] is True
          and at[0]['research_attempt_id'] == rq and at[0]['spec_binding'] == 'SPEC_NOT_APPLICABLE' and at[0]['spec_id'] is None
          and at[0]['retry_of_artifact_attempt_id'] is None and at[0]['replacement_target_generation_id'] is None, 'attempt row: current, fence 1, requester recorded, no retry link, no replacement intent')
    check('N04', [(t['transition_seq'], t['from_state'], t['to_state'], t['reason_code']) for t in tr] == [(1, None, 'CREATED', None)], 'one CREATED transition')
    check('N05', len(ir) == 1 and ir[0]['idempotency_scope'] == 'ARTIFACT_RESERVE' and ir[0]['artifact_result_kind'] == 'NEW_ATTEMPT'
          and ir[0]['artifact_attempt_id'] == p['artifact_attempt_id'] and ir[0]['requesting_research_attempt_id'] == rq and ir[0]['artifact_key'] == '\\x' + req['key']
          and ir[0]['canonical_request'] == '\\x' + req['bytes'] and ir[0]['request_digest'] == '\\x' + req['key'] and ir[0]['request_alg'] == 'sha256'
          and ir[0]['artifact_generation_id'] is None, 'idempotency row: scope, kind NEW_ATTEMPT, attempt, requester, request bytes and digest')
    att = p['artifact_attempt_id']
    a = state()
    rc, p2, err = call_f1(req, ik, rq)
    check('I01', rc == 0 and result_is(p2, 'RESERVED', attempt=att, fence=1) and state() == a, 'same key, same request, same requester: recorded result replayed; no write', err)
    rc, p2, err = call_f1(req, ik, rq2)
    check('I02', rc == 0 and result_is(p2, 'RESERVED', attempt=att, fence=1) and state() == a and idem_rows(ik)[0]['requesting_research_attempt_id'] == rq,
          'same key replayed by another valid requester: recorded result; the first requester stays recorded; no write', err)
    rc, p2, err = call_f1(req, ik, rq_t)
    check('I03', rc == 0 and result_is(p2, 'REJECTED_SPEC_MISMATCH') and state() == a, 'same key replayed by a terminal requester: rejected before the replay; no write', err)
    rc, p2, err = call_f1(req, ik, str(uuid.uuid4()))
    check('I04', rc == 0 and result_is(p2, 'REJECTED_SPEC_MISMATCH') and state() == a, 'same key replayed by a nonexistent requester: rejected; no write', err)
    # different key, same request: attach
    ik2 = idem('n'); a = state()
    rc, p3, err = call_f1(req, ik2, rq2)
    ir2 = idem_rows(ik2)
    check('A01', rc == 0 and result_is(p3, 'ATTACHED_TO_ACTIVE', attempt=att, fence=1) and delta(a, state()) == {'idem': 1} and len(ir2) == 1
          and ir2[0]['artifact_result_kind'] == 'ATTACHED_ACTIVE_ATTEMPT' and ir2[0]['requesting_research_attempt_id'] == rq2 and ir2[0]['artifact_attempt_id'] == att,
          'different key, same request: ATTACHED_TO_ACTIVE; only an idempotency row (requester recorded)', err)
    check('A02', attempts(req['key']) == at and slot_row(req['key']) == s and transitions(att) == tr, 'attempt row, its history and the slot are unchanged by the attach')
    rc, p3b, err = call_f1(req, ik2, rq)
    check('A03', rc == 0 and result_is(p3b, 'ATTACHED_TO_ACTIVE', attempt=att, fence=1), 'replay of the attach key returns the attach result', err)
    a = state()
    rc, p4, err = call_f1(req, idem('n'), rq_t)
    check('A04', rc == 0 and result_is(p4, 'REJECTED_SPEC_MISMATCH') and state() == a, 'a terminal requester cannot attach; no write', err)
    # same idempotency key, different request, NEW artifact key: DL-070 -> refused before the slot insert; zero delta everywhere
    other = new_req('n'); a = state()
    rc, p5, err = call_f1(other, ik, rq)
    d = delta(a, state())
    check('I05', rc == 0 and result_is(p5, 'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST') and idem_rows(ik) == ir, 'same key, different request, new artifact key: IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST; recorded row unchanged', err)
    check('I05b', d == {} and state() == a and slot_row(other['key']) is None and parents_rows(other['key']) == [] and attempts(other['key']) == [],
          'zero row delta in every tracked table (slot, parent, attempt, transition, idempotency, incident, event, generation): no slot and no parent rows were created; delta %s' % d)
    # the same with finalized parents in the refused request (parent rows must not be created)
    ppk, ppd = new_parent(True); other2 = new_req('n'); a = state()
    rc, p5b, err = call_f1(other2, ik, rq, parents=[parent_json('input', ppk, ppd)])
    check('I05c', rc == 0 and result_is(p5b, 'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST') and state() == a and slot_row(other2['key']) is None and parents_rows(other2['key']) == [],
          'same key, different request with a finalized parent: refused; no slot, no parent row, zero delta', err)
    # key reuse where the second request's slot already exists: the established step order (identity, hold, then idempotency) applies; still no write
    pre = new_req('n'); rc, pp0, err = call_f1(pre, idem('n'), rq)
    a = state(); rc, p5c, err = call_f1(pre, ik, rq)
    check('I05d', rc == 0 and result_is(p5c, 'IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST') and state() == a and idem_rows(ik) == ir,
          'same key, different request whose slot already exists: IDEMPOTENCY_KEY_REUSED_DIFFERENT_REQUEST; no write', err)
    # key reuse while the existing slot is on hold: the hold refusal precedes the idempotency handling
    hold = new_req('n'); rc, ph0, err = call_f1(hold, idem('n'), rq)
    rc, phc, err = call_f1(hold, idem('n'), rq, profile='r63-other-canon')
    a = state(); rc, ph, err = call_f1(hold, ik, rq)
    check('I05e', rc == 0 and phc and phc['result_code'] == 'CONFLICT_HOLD' and result_is(ph, 'REJECTED_CONFLICT_HOLD') and state() == a,
          'slot on hold + used key of another request: REJECTED_CONFLICT_HOLD (hold precedes idempotency); no write', err)
    # a valid-shape parent that is not finalized is a business result and wins over nothing else here: no 22023
    a = state(); nreq = new_req('n'); rc, pnf, err = call_f1(nreq, idem('n'), rq, parents=[parent_json('input', hashlib.sha256(b'absent' + RUN.encode()).hexdigest(), ppd)])
    check('I05f', rc == 0 and result_is(pnf, 'REJECTED_PARENT_NOT_FINALIZED') and state() == a, 'well-formed but unknown parent: REJECTED_PARENT_NOT_FINALIZED (not 22023); no write', err)
    # new slot with stage kind; stage stored
    sreq = new_req('s'); rc, ps, err = call_f1(sreq, idem('s'), rq, kind='r63.stage', stage='r63-stage')
    ss = slot_row(sreq['key'])
    check('N06', rc == 0 and result_is(ps, 'RESERVED', attempt=True, fence=1) and ss['stage_bearing'] is True and ss['inferential_stage'] == 'r63-stage', 'stage-bearing kind: stage stored on the slot', err)
    # SPEC-bound: attempt copies binding and SPEC
    spec = new_spec(); rqs = new_requester(spec=spec, no=1); preq = new_req('spec'); ik3 = idem('spec')
    rc, pp, err = call_f1(preq, ik3, rqs, kind='r63.spec', spec=spec)
    sat = attempts(preq['key']); sl = slot_row(preq['key'])
    check('N07', rc == 0 and result_is(pp, 'RESERVED', attempt=True, fence=1) and sl['spec_binding'] == 'SPEC_BOUND' and sl['spec_id'] == '\\x' + spec
          and sat[0]['spec_binding'] == 'SPEC_BOUND' and sat[0]['spec_id'] == '\\x' + spec, 'SPEC-bound slot: slot and attempt carry the SPEC', err)
    other_spec = new_spec(); rq_other = new_requester(spec=other_spec, no=1); a = state()
    rc, pq, err = call_f1(preq, idem('spec'), rq_other, kind='r63.spec', spec=spec)
    check('N08', rc == 0 and result_is(pq, 'REJECTED_SPEC_MISMATCH') and state() == a, 'a requester of another SPEC cannot attach to the SPEC-bound slot; no write', err)
    rqs2 = new_requester(spec=spec, no=2)
    rc, pr_, err = call_f1(preq, idem('spec'), rqs2, kind='r63.spec', spec=spec)
    check('N09', rc == 0 and result_is(pr_, 'ATTACHED_TO_ACTIVE', attempt=pp['artifact_attempt_id'], fence=1), 'a second requester of the same SPEC attaches', err)


# ---------------------------------------------------------------- identity conflict and hold
def identity_conflict():
    print('== identity conflict (F5 IDENTITY_CONFLICT), hold refusal ==')
    rq = new_requester(); spec = new_spec(); spec2 = new_spec(); rq_s1 = new_requester(spec=spec, no=1); rq_s2 = new_requester(spec=spec2, no=1)
    variants = (('IC01', 'profile id', dict(profile='r63-other-canon'), rq), ('IC02', 'identity contract version', dict(idver='v2'), rq),
                ('IC03', 'artifact kind', dict(kind='r63.plain2'), rq), ('IC04', 'kind contract version', dict(kver='v2'), rq))
    for sid, desc, kw, requester in variants:
        req = new_req('ic'); rc, p0, err = call_f1(req, idem('ic'), rq)
        att = p0['artifact_attempt_id']; before = state(); sbefore = slot_row(req['key']); abefore = attempts(req['key'])
        rc, p, err = call_f1(req, idem('ic'), requester, **kw)
        s = slot_row(req['key']); inc = incidents(req['key']); ev = events(req['key']); d = delta(before, state())
        check(sid, rc == 0 and result_is(p, 'CONFLICT_HOLD', incident=True) and s['slot_state'] == 'CONFLICT_HOLD' and len(inc) == 1 and inc[0]['reason_code'] == 'IDENTITY_CONFLICT'
              and inc[0]['observed_generation_id'] is None and inc[0]['reference_generation_id'] is None and inc[0]['private_evidence_ref'] is None
              and [(e['event_seq'], e['event_kind']) for e in ev] == [(1, 'CONFLICT_HOLD_ENTERED')] and d == {'inc': 1, 'ev': 1}
              and attempts(req['key']) == abefore and s['current_fence'] == sbefore['current_fence'] and p['incident_id'] == inc[0]['incident_id'],
              'differing %s: CONFLICT_HOLD, one IDENTITY_CONFLICT incident and ENTERED event; attempt untouched; delta %s' % (desc, d), err)
    req = new_req('ic'); rc, p0, err = call_f1(req, idem('ic'), rq, kind='r63.stage', stage='r63-stage')
    rc, p, err = call_f1(req, idem('ic'), rq, kind='r63.stage', stage='r63-stage2')
    check('IC05', rc == 0 and result_is(p, 'CONFLICT_HOLD', incident=True) and slot_row(req['key'])['slot_state'] == 'CONFLICT_HOLD', 'differing inferential stage: CONFLICT_HOLD', err)
    req = new_req('ic'); rc, p0, err = call_f1(req, idem('ic'), rq_s1, kind='r63.spec', spec=spec)
    rc, p, err = call_f1(req, idem('ic'), rq_s2, kind='r63.spec', spec=spec2)
    check('IC06', rc == 0 and result_is(p, 'CONFLICT_HOLD', incident=True) and slot_row(req['key'])['slot_state'] == 'CONFLICT_HOLD', 'differing SPEC (requester of that SPEC): CONFLICT_HOLD', err)
    # a mismatching request by a terminal requester is rejected BEFORE the identity defect is recorded (step 4 precedes step 7)
    req = new_req('ic'); rc, p0, err = call_f1(req, idem('ic'), rq); a = state()
    rc, p, err = call_f1(req, idem('ic'), new_requester('FAILED'), profile='r63-other-canon')
    check('IC07', rc == 0 and result_is(p, 'REJECTED_SPEC_MISMATCH') and state() == a and slot_row(req['key'])['slot_state'] == 'OPEN', 'invalid requester with a divergent identity: rejected, no hold', err)
    # parent_count differs (existing slot without parents, call with a parent)
    pk, pd = new_parent(True)
    req = new_req('ic'); rc, p0, err = call_f1(req, idem('ic'), rq)
    rc, p, err = call_f1(req, idem('ic'), rq, parents=[parent_json('input', pk, pd)])
    check('IC08', rc == 0 and result_is(p, 'CONFLICT_HOLD', incident=True) and slot_row(req['key'])['slot_state'] == 'CONFLICT_HOLD', 'differing parent count: CONFLICT_HOLD', err)
    not_exercised('IC09', 'stored canonical bytes differ while the key equals sha256(bytes)',
                  'unreachable without a SHA-256 collision: the step-2 digest check forces the key to equal the digest of the supplied bytes, and the slot key is the digest of the stored bytes')
    # hold refusal for every key, nothing created
    req = new_req('h'); ik = idem('h'); rc, p0, err = call_f1(req, ik, rq)
    rc, pi, err = call_f1(req, idem('h'), rq, profile='r63-other-canon')
    inc = incidents(req['key']); a = state()
    for sid, desc, key in (('H01', 'a new key', idem('h')), ('H02', 'the key that originally reserved the attempt (replay)', ik)):
        rc, p, err = call_f1(req, key, rq)
        check(sid, rc == 0 and result_is(p, 'REJECTED_CONFLICT_HOLD') and state() == a, 'hold active, %s: REJECTED_CONFLICT_HOLD, result_code only; nothing created' % desc, err)
    rc, p, err = call_f1(req, idem('h'), rq, profile='r63-yet-another')
    check('H03', rc == 0 and result_is(p, 'CONFLICT_HOLD', incident=inc[0]['incident_id']) and state() == a, 'identity defect while a hold is active reuses the existing incident; no new incident or event', err)
    rc, p, err = call_f1(req, idem('h'), new_requester('FAILED'))
    check('H04', rc == 0 and result_is(p, 'REJECTED_SPEC_MISMATCH') and state() == a, 'terminal requester during a hold: rejected at step 4; no write', err)


# ---------------------------------------------------------------- finalized reuse and attempt lifecycle
def f4(att, fence, to, reason=None):
    rc, out, err = psql("SET ROLE rss_writer;\nBEGIN;\nSELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s'::uuid, %d, '%s', %s) r;\nCOMMIT;" % (att, fence, to, lit(reason, 'rss.reason_code')))
    return parse_payload(out)


def finalized_and_lifecycle():
    print('== finalized reuse, active attachment, new attempt after a terminal attempt ==')
    rq = new_requester(); rq2 = new_requester()
    # finalized generation wins over everything (seeded slot with a finalized generation; the attempt is SUCCEEDED)
    req = seeded_slot(); key = req['key']
    att = q("SELECT r59t.attempt('\\x%s'::bytea, 'SUCCEEDED', 1)" % key)
    gen = q("SELECT r59t.generation('%s'::uuid, sha256(convert_to('r63-final', 'UTF8')), true)" % att)
    ik = idem('f'); a = state()
    rc, p, err = call_f1(req, ik, rq, **SEED_KW)
    ir = idem_rows(ik)
    check('F01', rc == 0 and result_is(p, 'REUSED_FINALIZED', gen=gen) and delta(a, state()) == {'idem': 1} and len(ir) == 1 and ir[0]['artifact_result_kind'] == 'REUSED_FINALIZED_GENERATION'
          and ir[0]['artifact_generation_id'] == gen and ir[0]['artifact_attempt_id'] is None and ir[0]['requesting_research_attempt_id'] == rq,
          'finalized generation exists: REUSED_FINALIZED with the generation id; only an idempotency row', err)
    a = state()
    rc, p, err = call_f1(req, ik, rq2, **SEED_KW)
    check('F02', rc == 0 and result_is(p, 'REUSED_FINALIZED', gen=gen) and state() == a, 'same key replay: REUSED_FINALIZED; no write', err)
    rc, p, err = call_f1(req, idem('f'), rq2, **SEED_KW)
    check('F03', rc == 0 and result_is(p, 'REUSED_FINALIZED', gen=gen) and delta(a, state()) == {'idem': 1}, 'different key, same request converges on the same generation', err)
    a = state()
    rc, p, err = call_f1(req, idem('f'), new_requester('ABORTED'), **SEED_KW)
    check('F04', rc == 0 and result_is(p, 'REJECTED_SPEC_MISMATCH') and state() == a, 'terminal requester: rejected before reuse; no write', err)
    # finalized wins over a current attempt and a draft (F1 reserved, then the generation is finalized by the helper)
    req = new_req('f'); ik = idem('f'); rc, p0, err = call_f1(req, ik, rq)
    att0 = p0['artifact_attempt_id']
    gen0 = q("SELECT r59t.generation('%s'::uuid, sha256(convert_to('r63-final2', 'UTF8')), true)" % att0)
    a = state(); rc, p, err = call_f1(req, idem('f'), rq2)
    check('F05', rc == 0 and result_is(p, 'REUSED_FINALIZED', gen=gen0) and delta(a, state()) == {'idem': 1}, 'finalized generation wins over the still-current attempt (step 10 precedes step 11)', err)
    a = state(); rc, p, err = call_f1(req, ik, rq)
    check('F06', rc == 0 and result_is(p, 'RESERVED', attempt=att0, gen=gen0, fence=1) and state() == a,
          'replay of the original reservation key after finalization: RESERVED with the attempt, its fence and the finalized generation id; no write', err)
    observed('F06b', 'replay result code after finalization stays RESERVED (the recorded kind) and adds the finalized generation id; the reference does not fix the code')
    # a DRAFT generation never wins; a RUNNING attempt is attached
    req = seeded_slot(); key = req['key']
    att = q("SELECT r59t.attempt('\\x%s'::bytea, 'RUNNING', 1)" % key)
    q("SELECT r59t.generation('%s'::uuid, sha256(convert_to('r63-draft', 'UTF8')), false)" % att)
    a = state(); rc, p, err = call_f1(req, idem('f'), rq, **SEED_KW)
    check('F07', rc == 0 and result_is(p, 'ATTACHED_TO_ACTIVE', attempt=att, fence=1) and delta(a, state()) == {'idem': 1}, 'RUNNING attempt with a DRAFT generation: attached, the draft is not reused', err)
    # new attempt after FAILED / ABORTED / SUCCEEDED (no finalized generation)
    for sid, st in (('L01', 'FAILED'), ('L02', 'ABORTED'), ('L03', 'SUCCEEDED')):
        req = seeded_slot(); key = req['key']
        old = q("SELECT r59t.attempt('\\x%s'::bytea, '%s', 1)" % (key, st)); ik = idem('l'); a = state(); old_rows = attempts(key); old_tr = transitions(old)
        rc, p, err = call_f1(req, ik, rq, **SEED_KW)
        at = attempts(key); new = [x for x in at if x['artifact_attempt_id'] != old]
        check(sid, rc == 0 and result_is(p, 'RESERVED', attempt=True, fence=2) and p['artifact_attempt_id'] != old and delta(a, state()) == {'attempt': 1, 'trans': 1, 'idem': 1}
              and len(new) == 1 and new[0]['fence_token'] == 2 and new[0]['is_current'] is True and slot_row(key)['current_fence'] == 2
              and [x for x in at if x['artifact_attempt_id'] == old] == old_rows and transitions(old) == old_tr,
              'previous attempt %s, no finalized generation: new attempt, fence 2; the old attempt and its history unchanged' % st, err)
    # the old attempt's key after a new attempt: not applicable. A replay of a NEW_ATTEMPT key returns the recorded attempt, not the newest.
    req = new_req('l'); ik = idem('l'); rc, p1, err = call_f1(req, ik, rq)
    r1 = f4(p1['artifact_attempt_id'], 1, 'FAILED', 'EXECUTION_FAILED')
    rc, p2, err = call_f1(req, idem('l'), rq)
    a = state(); rc, p3, err = call_f1(req, ik, rq)
    check('L04', r1 and r1['result_code'] == 'TRANSITION_APPLIED' and result_is(p2, 'RESERVED', attempt=True, fence=2) and p2['artifact_attempt_id'] != p1['artifact_attempt_id']
          and result_is(p3, 'RESERVED', attempt=p1['artifact_attempt_id'], fence=1) and state() == a,
          'F4 closes the attempt; a new key reserves fence 2; replay of the first key still returns the first attempt and fence 1; no write', err)
    # attach to a RUNNING attempt reached through F4
    req = new_req('l'); rc, p1, err = call_f1(req, idem('l'), rq)
    r = f4(p1['artifact_attempt_id'], 1, 'RUNNING')
    rc, p2, err = call_f1(req, idem('l'), rq2)
    check('L05', r and r['result_code'] == 'TRANSITION_APPLIED' and result_is(p2, 'ATTACHED_TO_ACTIVE', attempt=p1['artifact_attempt_id'], fence=1), 'attempt moved to RUNNING by F4: a new key attaches', err)


# ---------------------------------------------------------------- native errors (observed, not contract-defined)
def invalid_parents():
    print('== DL-070 named invalid p_parents cases (SQLSTATE 22023, after P0, before any write) ==')
    rq = new_requester()
    H64 = 'a1' * 32
    ok = dict(role='input', parent_artifact_key=H64, parent_content_digest=H64)

    def bad(sid, desc, case, raw):
        req = new_req('x'); a = state()
        rc, p, err = call_f1(req, idem('x'), rq, raw=raw)
        check(sid, rc != 0 and p is None and state() == a and slot_row(req['key']) is None and case in (err or ''),
              '%s -> %s; no write' % (desc, case), err, '22023')

    def j(**kw):
        d = dict(ok); d.update(kw)
        return json.dumps([d])

    bad('V01', 'NULL p_parents', 'P_PARENTS_NULL', RAW_NULL)
    for sid, desc, raw in (('V02a', 'JSON object', '{"a":1}'), ('V02b', 'JSON string', '"x"'), ('V02c', 'JSON number', '5'), ('V02d', 'JSON true', 'true'), ('V02e', 'JSON null', 'null')):
        bad(sid, 'non-array ' + desc, 'P_PARENTS_NOT_ARRAY', raw)
    for sid, desc, raw in (('V03a', 'string element', '["x"]'), ('V03b', 'number element', '[1]'), ('V03c', 'null element', '[null]'), ('V03d', 'array element', '[[1]]'),
                           ('V03e', 'valid element then a string', json.dumps([ok, 'x']))):
        bad(sid, desc, 'P_PARENTS_ELEMENT_NOT_OBJECT', raw)
    for sid, desc, raw in (('V04a', 'empty object', '[{}]'), ('V04b', 'role missing', json.dumps([{k: v for k, v in ok.items() if k != 'role'}])),
                           ('V04c', 'key missing', json.dumps([{k: v for k, v in ok.items() if k != 'parent_artifact_key'}])),
                           ('V04d', 'digest missing', json.dumps([{k: v for k, v in ok.items() if k != 'parent_content_digest'}])),
                           ('V04e', 'one extra field', j(extra='x')), ('V04f', 'misspelled field', json.dumps([dict(rol='input', parent_artifact_key=H64, parent_content_digest=H64)]))):
        bad(sid, desc, 'P_PARENTS_ELEMENT_FIELD_SET', raw)
    for f in ('role', 'parent_artifact_key', 'parent_content_digest'):
        for n, v in (('number', 5), ('null', None), ('bool', True), ('object', {'a': 1}), ('array', ['x'])):
            bad('V05_%s_%s' % (f, n), '%s is a JSON %s' % (f, n), 'P_PARENTS_FIELD_NOT_TEXT', j(**{f: v}))
    for n, v in (('empty', ''), ('leading hyphen', '-x'), ('space inside', 'a b'), ('slash', 'a/b'), ('129 chars', 'a' * 129), ('trailing newline', 'a\n')):
        bad('V06_' + n.replace(' ', '_'), 'role %s' % n, 'P_PARENTS_ROLE_INVALID', j(role=v))
    for f, case in (('parent_artifact_key', 'P_PARENTS_KEY_NOT_HEX64'), ('parent_content_digest', 'P_PARENTS_DIGEST_NOT_HEX64')):
        for n, v in (('63 chars', H64[:-1]), ('65 chars', H64 + 'a'), ('empty', ''), ('uppercase', H64.upper()), ('non-hex', 'zz' * 32), ('0x prefix', '0x' + H64[:62]),
                     ('leading space', ' ' + H64[:63]), ('trailing newline', H64[:63] + '\n'), ('odd length 65', 'f' * 65)):
            bad('V07_%s_%s' % (f[7:10], n.replace(' ', '_')), '%s: %s' % (f, n), case, j(**{f: v}))
    # order of the cases: the first failing case in the documented order is reported
    bad('V08a', 'two defects (non-object element after a bad role is irrelevant): element type before field text', 'P_PARENTS_ELEMENT_NOT_OBJECT', json.dumps([dict(ok, role='-x'), 1]))
    bad('V08b', 'bad role and bad key: role first', 'P_PARENTS_ROLE_INVALID', j(role='-x', parent_artifact_key='zz'))
    # valid inputs stay valid: empty array and a lowercase 64-hex parent that does not exist (business result)
    req = new_req('x'); a = state()
    rc, p, err = call_f1(req, idem('x'), rq, raw='[]')
    check('V09a', rc == 0 and result_is(p, 'RESERVED', attempt=True, fence=1) and delta(a, state()) == {'slot': 1, 'attempt': 1, 'trans': 1, 'idem': 1}, 'empty array is valid: RESERVED', err)
    req = new_req('x'); a = state()
    rc, p, err = call_f1(req, idem('x'), rq, raw=json.dumps([ok]))
    check('V09b', rc == 0 and result_is(p, 'REJECTED_PARENT_NOT_FINALIZED') and state() == a, 'well-formed parent without a finalized generation: REJECTED_PARENT_NOT_FINALIZED, not 22023; no write', err)
    # existing slot: malformed parents still raise 22023 before the slot is read; nothing changes
    ex = new_req('x'); rc, pe, err = call_f1(ex, idem('x'), rq); a = state()
    rc, p, err = call_f1(ex, idem('x'), rq, raw='{"a":1}')
    check('V10', rc != 0 and p is None and state() == a and 'P_PARENTS_NOT_ARRAY' in (err or ''), 'malformed p_parents on an EXISTING slot: 22023; no write, no hold', err, '22023')
    # precedence: P0 first (barrier open + malformed input -> REJECTED_RESTORE_BARRIER, no error); early business rejections (steps 2-4) precede the parent validation
    req = new_req('x'); pre = state()
    sql = ('BEGIN;\n' "INSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r63c1-ckpt','r63c1-sel');\n"
           'SET ROLE rss_writer;\n' + f1_sql(req, idem('x'), rq, raw=RAW_NULL) + '\nRESET ROLE;\nROLLBACK;')
    rc, out, err = psql(sql)
    check('V11a', rc == 0 and result_is(parse_payload(out), 'REJECTED_RESTORE_BARRIER') and state() == pre, 'barrier open + NULL p_parents: REJECTED_RESTORE_BARRIER (P0 precedes the parameter validation); nothing committed', err)
    sql = ('BEGIN;\n' "INSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r63c1-ckpt','r63c1-sel');\n"
           'SET ROLE rss_writer;\n' + f1_sql(req, idem('x'), rq, raw='[1]') + '\nRESET ROLE;\nROLLBACK;')
    rc, out, err = psql(sql)
    check('V11b', rc == 0 and result_is(parse_payload(out), 'REJECTED_RESTORE_BARRIER') and state() == pre, 'barrier open + non-object element: REJECTED_RESTORE_BARRIER; nothing committed', err)
    a = state()
    rc, p, err = call_f1(req, idem('x'), rq, key=hashlib.sha256(b'other-x').hexdigest(), raw='[1]')
    check('V12', rc == 0 and result_is(p, 'REJECTED_KEY_DIGEST_MISMATCH') and state() == a, 'key mismatch + malformed parents: the earlier business rejection (step 2) is returned; no write', err)
    # other native errors outside DL-070 stay native (OBSERVED, no contract claim)
    a = state()
    rc, out, err = psql("SET ROLE rss_writer;\nBEGIN;\nSELECT row_to_json(r) FROM rss.reserve_artifact_attempt(NULL::rss.opaque_ref, '\\x%s'::rss.digest_bytes, '\\x%s'::bytea, 'r63-canon', 'v1', 'r63.plain', 'v1', NULL, NULL, '[]'::jsonb, '%s'::uuid) r;\nCOMMIT;"
                        % (req['key'], req['bytes'], rq))
    observed('X04', 'NULL idempotency key (outside DL-070): rc=%s, no write=%s' % (rc, state() == a and slot_row(req['key']) is None), err)
    rc, out, err = psql("SET ROLE rss_writer;\nSELECT row_to_json(r) FROM rss.reserve_artifact_attempt('bad key!', '\\x%s'::rss.digest_bytes, '\\x%s'::bytea, 'r63-canon', 'v1', 'r63.plain', 'v1', NULL, NULL, '[]'::jsonb, '%s'::uuid) r;" % (new_req('x')['key'], new_req('x')['bytes'], rq))
    observed('X05', 'domain-invalid idempotency key text is rejected before the function body: rc=%s' % rc, err)


# ---------------------------------------------------------------- concurrency
def ts():
    return time.time()


def lock_wait_observed(app, timeout=8.0):
    t0 = ts()
    while ts() - t0 < timeout:
        out = q("SELECT wait_event_type||':'||wait_event FROM pg_stat_activity WHERE application_name='%s' AND wait_event_type='Lock' LIMIT 1" % app)
        if out:
            return out, ts() - t0
        time.sleep(0.05)
    return '', ts() - t0


def session(app, sql, bucket, key):
    t0 = ts()
    rc, out, err = psql(sql, app=app, timeout=120)
    bucket[key] = dict(rc=rc, out=out, err=err, t0=t0, t1=ts(), payload=parse_payload(out))


def run_pair(app_a, sql_a, app_b, sql_b, head_start=0.6):
    b = {}
    ta = threading.Thread(target=session, args=(app_a, sql_a, b, 'a'))
    tb = threading.Thread(target=session, args=(app_b, sql_b, b, 'b'))
    ta.start(); time.sleep(head_start); tb.start()
    wait, waited = lock_wait_observed(app_b)
    ta.join(); tb.join()
    return b, wait, waited


def txn(role, call, end, sleep=1.5):
    return 'SET ROLE %s;\nBEGIN;\n%s\nSELECT pg_sleep(%s);\n%s;' % (role, call, sleep, end)


def one(role, call):
    return 'SET ROLE %s;\nBEGIN;\n%s\nCOMMIT;' % (role, call)


def concurrency():
    print('== two-session serialization (lock wait observed in pg_stat_activity) ==')
    rq_a = new_requester(); rq_b = new_requester()
    # X1: two new-slot reservations of one request with different keys: the second waits, then attaches
    req = new_req('c1'); ia, ib = idem('c1a'), idem('c1b')
    b, wait, waited = run_pair('r63_c1_a', txn('rss_writer', f1_sql(req, ia, rq_a), 'COMMIT'), 'r63_c1_b', one('rss_writer', f1_sql(req, ib, rq_b)))
    at = attempts(req['key'])
    check('Y01a', wait.startswith('Lock:'), 'second session observed waiting on a lock (%s after %.2fs)' % (wait, waited))
    check('Y01b', b['a']['rc'] == 0 and b['b']['rc'] == 0 and result_is(b['a']['payload'], 'RESERVED', attempt=True, fence=1)
          and result_is(b['b']['payload'], 'ATTACHED_TO_ACTIVE', attempt=b['a']['payload']['artifact_attempt_id'], fence=1) and b['b']['t1'] >= b['a']['t1'] - 0.05,
          'first RESERVED, waiter ATTACHED_TO_ACTIVE with the same attempt and fence; waiter finished after the holder')
    check('Y01c', len(at) == 1 and slot_row(req['key']) is not None and len(idem_rows(ia)) == 1 and len(idem_rows(ib)) == 1 and slot_row(req['key'])['current_fence'] == 1,
          'one slot, one attempt, two idempotency rows, fence 1')
    # X2: first reservation rolls back; the waiter creates the slot and the attempt
    req = new_req('c2'); ia, ib = idem('c2a'), idem('c2b')
    b, wait, waited = run_pair('r63_c2_a', txn('rss_writer', f1_sql(req, ia, rq_a), 'ROLLBACK'), 'r63_c2_b', one('rss_writer', f1_sql(req, ib, rq_b)))
    at = attempts(req['key'])
    check('Y02a', wait.startswith('Lock:'), 'second session observed waiting on a lock (%s after %.2fs)' % (wait, waited))
    check('Y02b', b['a']['rc'] == 0 and b['b']['rc'] == 0 and result_is(b['b']['payload'], 'RESERVED', attempt=True, fence=1) and len(at) == 1 and idem_rows(ia) == [] and len(idem_rows(ib)) == 1,
          'rolled-back holder leaves nothing; the waiter reserved the one attempt (fence 1)')
    # X3: same idempotency key, same request: second replays the recorded result
    req = new_req('c3'); ik = idem('c3')
    b, wait, waited = run_pair('r63_c3_a', txn('rss_writer', f1_sql(req, ik, rq_a), 'COMMIT'), 'r63_c3_b', one('rss_writer', f1_sql(req, ik, rq_b)))
    check('Y03a', wait.startswith('Lock:'), 'second session observed waiting on a lock (%s after %.2fs)' % (wait, waited))
    check('Y03b', result_is(b['a']['payload'], 'RESERVED', attempt=True, fence=1) and result_is(b['b']['payload'], 'RESERVED', attempt=b['a']['payload']['artifact_attempt_id'], fence=1)
          and len(attempts(req['key'])) == 1 and len(idem_rows(ik)) == 1, 'same key from two sessions: one attempt, one idempotency row; the waiter replays the recorded result')
    # X4: same idempotency key, two different requests (two slots, no slot-lock conflict): the second hits the key constraint
    r1, r2 = new_req('c4'), new_req('c4'); ik = idem('c4')
    b, wait, waited = run_pair('r63_c4_a', txn('rss_writer', f1_sql(r1, ik, rq_a), 'COMMIT'), 'r63_c4_b', one('rss_writer', f1_sql(r2, ik, rq_b)))
    check('Y04a', wait.startswith('Lock:'), 'second session observed waiting on the idempotency key (%s after %.2fs)' % (wait, waited))
    check('Y04b', b['a']['rc'] == 0 and result_is(b['a']['payload'], 'RESERVED', attempt=True, fence=1) and b['b']['rc'] != 0 and sqlstate(b['b']['err']) == '23505'
          and slot_row(r2['key']) is None and parents_rows(r2['key']) == [] and attempts(r2['key']) == [] and len(idem_rows(ik)) == 1,
          'same key, two different requests concurrently: first RESERVED; second fails with the class-23 unique violation (sqlstate %s) and its slot, parent and attempt writes were rolled back (none visible); one idempotency row'
          % sqlstate(b['b']['err']), b['b']['err'])
    check('Y04c', b['a']['rc'] == 0 and len(idem_rows(ik)) == 1 and idem_rows(ik)[0]['artifact_key'] == '\\x' + r1['key'], 'exactly one idempotency row exists for the key and it belongs to the first request')
    # X5: an F5 hold opened first; the waiting F1 is refused
    req = new_req('c5'); rc, p0, err = call_f1(req, idem('c5'), rq_a)
    f5 = "SELECT row_to_json(r) FROM rss.open_conflict('\\x%s'::rss.digest_bytes, 'IDENTITY_CONFLICT'::rss.reason_code, NULL::uuid, NULL::uuid, NULL::rss.opaque_ref, NULL::uuid) r;" % req['key']
    b, wait, waited = run_pair('r63_c5_a', txn('rss_writer', f5, 'COMMIT'), 'r63_c5_b', one('rss_writer', f1_sql(req, idem('c5'), rq_b)))
    check('Y05a', wait.startswith('Lock:'), 'F1 observed waiting on the slot lock held by F5 (%s after %.2fs)' % (wait, waited))
    check('Y05b', b['a']['payload'] and b['a']['payload']['result_code'] == 'CONFLICT_HOLD' and result_is(b['b']['payload'], 'REJECTED_CONFLICT_HOLD') and len(attempts(req['key'])) == 1,
          'F5 opened the hold; the waiting F1 returned REJECTED_CONFLICT_HOLD and created nothing')
    # X6: F6 releases the hold first; the waiting F1 then attaches to the still-current attempt
    req = new_req('c6'); rc, p0, err = call_f1(req, idem('c6'), rq_a)
    rc, pc, err = call_f1(req, idem('c6'), rq_a, profile='r63-other-canon')
    inc = pc['incident_id']
    f6 = ("SELECT row_to_json(r) FROM rss.release_conflict_hold('\\x%s'::rss.digest_bytes, '%s'::uuid, 'IDENTITY_RESOLVED'::rss.reason_code, 'DOCUMENTED_EXCEPTION', 'r63-auth'::rss.opaque_ref, 'r63-actor'::rss.opaque_ref) r;"
          % (req['key'], inc))
    b, wait, waited = run_pair('r63_c6_a', txn('rss_conflict_operator', f6, 'COMMIT'), 'r63_c6_b', one('rss_writer', f1_sql(req, idem('c6'), rq_b)))
    check('Y06a', wait.startswith('Lock:'), 'F1 observed waiting on the slot lock held by F6 (%s after %.2fs)' % (wait, waited))
    check('Y06b', b['a']['payload'] and b['a']['payload']['result_code'] == 'CONFLICT_HOLD_RELEASED'
          and result_is(b['b']['payload'], 'ATTACHED_TO_ACTIVE', attempt=p0['artifact_attempt_id'], fence=1), 'F6 released the hold; the waiting F1 attached to the existing attempt')
    # X7: F4 closes the attempt first; the waiting F1 reserves a new fence
    req = new_req('c7'); rc, p0, err = call_f1(req, idem('c7'), rq_a); att = p0['artifact_attempt_id']
    f4c = "SELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s'::uuid, 1, 'ABORTED', 'EXECUTION_ABORTED'::rss.reason_code) r;" % att
    b, wait, waited = run_pair('r63_c7_a', txn('rss_writer', f4c, 'COMMIT'), 'r63_c7_b', one('rss_writer', f1_sql(req, idem('c7'), rq_b)))
    check('Y07a', wait.startswith('Lock:'), 'F1 observed waiting on the slot lock held by F4 (%s after %.2fs)' % (wait, waited))
    check('Y07b', b['a']['payload'] and b['a']['payload']['result_code'] == 'TRANSITION_APPLIED' and result_is(b['b']['payload'], 'RESERVED', attempt=True, fence=2)
          and b['b']['payload']['artifact_attempt_id'] != att and [x['fence_token'] for x in attempts(req['key'])] == [1, 2], 'F4 closed the attempt; the waiting F1 reserved fence 2')
    # X8: identity-divergent caller racing the original reservation
    req = new_req('c8')
    b, wait, waited = run_pair('r63_c8_a', txn('rss_writer', f1_sql(req, idem('c8'), rq_a), 'COMMIT'), 'r63_c8_b', one('rss_writer', f1_sql(req, idem('c8'), rq_b, profile='r63-other-canon')))
    check('Y08a', wait.startswith('Lock:'), 'second session observed waiting on a lock (%s after %.2fs)' % (wait, waited))
    check('Y08b', result_is(b['a']['payload'], 'RESERVED', attempt=True, fence=1) and result_is(b['b']['payload'], 'CONFLICT_HOLD', incident=True)
          and slot_row(req['key'])['slot_state'] == 'CONFLICT_HOLD' and len(attempts(req['key'])) == 1, 'the divergent caller sees the committed slot, records the identity defect and gets the hold')
    # X9: six simultaneous callers, one request, distinct keys
    req = new_req('c9'); bk = {}
    ths = [threading.Thread(target=session, args=('r63_c9_%d' % n, txn('rss_writer', f1_sql(req, idem('c9'), new_requester()), 'COMMIT', sleep=0.3), bk, n)) for n in range(6)]
    [t.start() for t in ths]; [t.join() for t in ths]
    codes = sorted(bk[n]['payload']['result_code'] for n in range(6) if bk[n]['payload'])
    ids = {bk[n]['payload']['artifact_attempt_id'] for n in range(6) if bk[n]['payload']}
    check('Y09', all(bk[n]['rc'] == 0 for n in range(6)) and codes == sorted(['RESERVED'] + ['ATTACHED_TO_ACTIVE'] * 5) and len(ids) == 1 and len(attempts(req['key'])) == 1
          and slot_row(req['key'])['current_fence'] == 1, 'six simultaneous callers: one RESERVED, five ATTACHED_TO_ACTIVE, one attempt, fence 1')


def main():
    rc, out, err = psql('SELECT version();')
    print('server:', out)
    seed_kinds()
    for fn in (catalog, p0_and_early, parents, reserve_and_idempotency, identity_conflict, finalized_and_lifecycle, invalid_parents, concurrency):
        fn()
    passed = [r for r in RESULTS if r['status'] == 'PASS']
    failed = [r for r in RESULTS if r['status'] == 'FAIL']
    skipped = [r for r in RESULTS if r['status'] == 'NOT EXERCISED']
    obs = [r for r in RESULTS if r['status'] == 'OBSERVED']
    print('== summary: %d entries, %d passed, %d failed, %d not exercised, %d observed ==' % (len(RESULTS), len(passed), len(failed), len(skipped), len(obs)))
    for r in failed:
        print('FAILED:', json.dumps(r))
    out_path = os.environ.get('R63_OUT')
    if out_path:
        if os.path.exists(out_path):
            sys.exit('results file exists')
        with open(out_path, 'w') as f:
            json.dump(dict(run=RUN, results=RESULTS, passed=len(passed), failed=len(failed), not_exercised=len(skipped), observed=len(obs)), f, indent=1)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
