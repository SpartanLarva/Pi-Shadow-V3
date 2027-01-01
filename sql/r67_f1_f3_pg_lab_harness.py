"""V3-RESEARCH-ARCH-001-R67 PostgreSQL Lab harness for F2 rss.register_generation, F3 rss.finalize_generation, the kind-contract writer, the S-4 privilege
boundary and a combined F1-F3 slice (F1 and F4 are called unchanged).

Standalone. Drives psql by subprocess against an ALREADY RUNNING, already prepared V3 test database (non-production, synthetic data only); it does not
start, stop, create or clean any cluster or database. Seeding runs as the connecting superuser with plain INSERTs (every trigger and constraint stays
enabled; no session_replication_role). F2/F3 are called as role rss_publication, the kind-contract writer as rss_kind_registrar, F1/F4 as rss_writer.
Environment: R67_PG_SOCKDIR, R67_PG_PORT, R67_PG_DB (required), R67_REPO (repository root, required: the committed L2 digest file is read from it),
R67_OUT (optional results JSON path; must not exist). Every negative case records the SQLSTATE reported by the server (psql VERBOSITY=verbose)."""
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
ENV = {k: os.environ.get(k) for k in ('R67_PG_SOCKDIR', 'R67_PG_PORT', 'R67_PG_DB', 'R67_REPO')}
if not all(ENV.values()):
    sys.exit('R67_PG_SOCKDIR, R67_PG_PORT, R67_PG_DB and R67_REPO are required')
BASE_ENV = dict(os.environ, PGHOST=ENV['R67_PG_SOCKDIR'], PGPORT=ENV['R67_PG_PORT'], PGDATABASE=ENV['R67_PG_DB'])
RESULTS = []
RUN = uuid.uuid4().hex[:12]
COUNTER = [0]
FIELDS = ('result_code', 'artifact_attempt_id', 'artifact_generation_id', 'fence_token', 'incident_id', 'detail_code')
F2SIG = ('rss.register_generation(uuid,bigint,rss.digest_bytes,rss.digest_alg_id,bigint,rss.opaque_ref,rss.version_label,rss.opaque_ref,rss.opaque_ref,'
         'text,tstzrange,rss.version_label,text,uuid[],uuid,timestamptz)')
F3SIG = 'rss.finalize_generation(uuid,bigint)'
KSIG = ('rss.register_kind_contract(rss.opaque_ref,rss.version_label,boolean,boolean,rss.version_label,rss.digest_bytes,rss.digest_alg_id,text,boolean,'
        'rss.opaque_ref,rss.version_label,rss.digest_bytes,rss.opaque_ref)')
F1SIG = ('rss.reserve_artifact_attempt(rss.opaque_ref,rss.digest_bytes,bytea,rss.opaque_ref,rss.version_label,rss.opaque_ref,rss.version_label,'
         'rss.opaque_ref,rss.digest_bytes,jsonb,uuid)')
OTHERSIG = {'F4': 'rss.transition_artifact_attempt(uuid,bigint,text,rss.reason_code)',
            'F5': 'rss.open_conflict(rss.digest_bytes,rss.reason_code,uuid,uuid,rss.opaque_ref,uuid)'}
VERIFIED = '2027-01-01 00:00:00+00'
with open(os.path.join(ENV['R67_REPO'], 'data_contract', 'l2', 'ohlcv_bars.l2.sha256')) as _f:
    FILE_DIGEST = _f.read().split()[0]
FMT_ID, FMT_VER = 'ohlcv.bars.records', '1.0.0'


def psql(sql, app='r67_h', timeout=90):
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
    print('%-9s %-78s %s' % (name, shown[:78], entry['status']))


def not_exercised(name, detail, evidence):
    RESULTS.append(dict(id=name, status='NOT EXERCISED', note=detail, evidence=evidence))
    print('%-9s %-78s %s' % (name, detail[:78], 'NOT EXERCISED'))


def lit(v, typ):
    return 'NULL::%s' % typ if v is None else "'%s'::%s" % (str(v).replace("'", "''"), typ)


def hexlit(h, typ='rss.digest_bytes'):
    return 'NULL::%s' % typ if h is None else "'\\x%s'::%s" % (h, typ)


def parse_payload(out):
    payload = None
    for line in out.splitlines():
        if line.startswith('{'):
            payload = json.loads(line)
    return payload


def snap():
    return q('SELECT r67t.snap()')


def counts():
    return q("""SELECT string_agg(t || '=' || c, ',' ORDER BY t) FROM (
        SELECT 'gen' t, count(*) c FROM rss.artifact_generation UNION ALL SELECT 'gtr', count(*) FROM rss.artifact_generation_transition
        UNION ALL SELECT 'par', count(*) FROM rss.artifact_parent UNION ALL SELECT 'inc', count(*) FROM rss.artifact_conflict_incident
        UNION ALL SELECT 'ev', count(*) FROM rss.artifact_slot_event UNION ALL SELECT 'att', count(*) FROM rss.artifact_attempt_transition) z""")


def result_is(p, code, attempt=None, gen=None, fence=None, incident=None):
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


# ---------------------------------------------------------------- seeds
def digest_of(tag):
    COUNTER[0] += 1
    return hashlib.sha256(('r67-%s-%s-%d' % (RUN, tag, COUNTER[0])).encode()).hexdigest()


def register_kinds():
    """Kinds are written only through the controlled writer (as rss_kind_registrar), with the digest of the committed L2 file."""
    def reg(kid, inc):
        incv = "'1.0.0'::rss.version_label, '\\x%s'::rss.digest_bytes, 'sha256'::rss.digest_alg_id" % hashlib.sha256(b'r67-inc').hexdigest() if inc else \
            'NULL::rss.version_label, NULL::rss.digest_bytes, NULL::rss.digest_alg_id'
        return ("SELECT row_to_json(r) FROM rss.register_kind_contract('%s'::rss.opaque_ref, '1.0.0'::rss.version_label, false, %s, %s, 'SPEC_NOT_APPLICABLE', false, "
                "'%s'::rss.opaque_ref, '%s'::rss.version_label, '\\x%s'::rss.digest_bytes, 'L2-CANON-1'::rss.opaque_ref) r;"
                % (kid, 'true' if inc else 'false', incv, FMT_ID, FMT_VER, FILE_DIGEST))
    for kid, inc in (('ohlcv.bars', False), ('ohlcv.bars.inc', True)):
        rc, out, err = psql('SET ROLE rss_kind_registrar;\nBEGIN;\n%s\nCOMMIT;' % reg(kid, inc))
        p = parse_payload(out)
        if rc != 0 or p is None or p['result_code'] not in ('REGISTERED', 'REPLAYED'):
            raise RuntimeError('kind registration failed: ' + err)
    # a legacy kind row without the format pair (the only way such a row exists is a pre-change or fixture INSERT)
    q("INSERT INTO rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding) "
      "VALUES ('r67.legacy','1.0.0',false,false,'SPEC_NOT_APPLICABLE') ON CONFLICT DO NOTHING")


def new_parent(final=True):
    out = q("""SELECT r59t.slot() AS k \\gset
SELECT r59t.attempt(:'k'::bytea, 'SUCCEEDED', 1) AS a \\gset
SELECT encode(sha256(convert_to(gen_random_uuid()::text, 'UTF8')), 'hex') AS d \\gset
SELECT r59t.generation(:'a'::uuid, decode(:'d', 'hex'), %s) AS g \\gset
SELECT encode(:'k'::bytea, 'hex') || ' ' || :'d' || ' ' || :'g';""" % ('true' if final else 'false'))
    key, dig, gen = out.split()
    return dict(key=key, digest=dig, gen=gen)


def mk(kind='ohlcv.bars', inc=False, parents=(), att_state='RUNNING', slot_state='OPEN', fence=1):
    """A slot of the kind (with the parents' identities) and one attempt in att_state. Returns (key hex, attempt id)."""
    keys = "ARRAY[%s]::bytea[]" % ','.join("'\\x%s'::bytea" % p['key'] for p in parents) if parents else "'{}'::bytea[]"
    digs = "ARRAY[%s]::bytea[]" % ','.join("'\\x%s'::bytea" % p['digest'] for p in parents) if parents else "'{}'::bytea[]"
    out = q("""SELECT r67t.slot('%s', '1.0.0', %s, %s, %s, %d, '%s') AS k \\gset
SELECT r59t.attempt(:'k'::bytea, '%s', %d) AS a \\gset
SELECT encode(:'k'::bytea, 'hex') || ' ' || :'a';""" % (kind, 'true' if inc else 'false', keys, digs, fence, slot_state, att_state, fence))
    key, att = out.split()
    return key, att


def gen(att, digest, state='DRAFT', restore=False, cls='FULL'):
    return q("SELECT r67t.gen('%s'::uuid, '\\x%s'::bytea, '%s', %s, '%s')" % (att, digest, state, 'true' if restore else 'false', cls))


def next_attempt(key, state, fence):
    return q("SELECT r59t.attempt('\\x%s'::bytea, '%s', %d)" % (key, state, fence))


# ---------------------------------------------------------------- calls
def f2_sql(att, fence, digest=None, alg='sha256', length=10, fid=FMT_ID, fver=FMT_VER, loc=None, sg=None, cls='FULL', scope=None, scope_null=False,
           seam_ver=None, seam_res=None, parents=(), recovers=None, verified=VERIFIED, parents_null=False):
    COUNTER[0] += 1
    digest = digest if digest is not None else digest_of('d')
    loc = loc if loc is not None else 'loc-%s-%d' % (RUN, COUNTER[0])
    sg = sg if sg is not None else 'sg-%s-%d' % (RUN, COUNTER[0])
    if scope is None and not scope_null and cls != 'FULL':
        scope = "[2027-01-01 00:00:00+00,2027-01-02 00:00:00+00)"
    scope_sql = 'NULL::tstzrange' if scope is None else "'%s'::tstzrange" % scope
    if parents_null:
        par = 'NULL::uuid[]'
    elif parents:
        par = 'ARRAY[%s]::uuid[]' % ','.join(("NULL::uuid" if p is None else "'%s'::uuid" % p) for p in parents)
    else:
        par = "'{}'::uuid[]"
    fence_sql = 'NULL::bigint' if fence is None else str(fence)
    return ("SELECT row_to_json(r) FROM rss.register_generation(%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s) r;"
            % (lit(att, 'uuid'), fence_sql, hexlit(None if digest == 'NULL' else digest), lit(alg, 'rss.digest_alg_id'), 'NULL::bigint' if length is None else length,
               lit(fid, 'rss.opaque_ref'), lit(fver, 'rss.version_label'), lit(loc, 'rss.opaque_ref'), lit(sg, 'rss.opaque_ref'), lit(cls, 'text'),
               scope_sql, lit(seam_ver, 'rss.version_label'), lit(seam_res, 'text'), par, lit(recovers, 'uuid'), lit(verified, 'timestamptz')))


def call(role, sql_text):
    rc, out, err = psql('SET ROLE %s;\nBEGIN;\n%s\nCOMMIT;' % (role, sql_text))
    return rc, parse_payload(out), err


def f2(att, fence, **kw):
    kw_sql = f2_sql(att, fence, **kw)
    return call('rss_publication', kw_sql)


def f3(gid, fence, role='rss_publication'):
    fsql = "SELECT row_to_json(r) FROM rss.finalize_generation(%s, %s) r;" % (lit(gid, 'uuid'), 'NULL::bigint' if fence is None else fence)
    return call(role, fsql)


def f4(att, fence, to, reason=None):
    return call('rss_writer', "SELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s'::uuid, %d, '%s', %s) r;"
                % (att, fence, to, 'NULL::rss.reason_code' if reason is None else "'%s'::rss.reason_code" % reason))


def gen_rows(key):
    return [json.loads(x) for x in q("SELECT row_to_json(g) FROM rss.artifact_generation g WHERE artifact_key = '\\x%s' ORDER BY artifact_generation_id" % key).splitlines() if x]


def gtrans(gid):
    return q("SELECT coalesce(string_agg(transition_seq || ':' || coalesce(from_state,'~') || '>' || to_state, ',' ORDER BY transition_seq), '') FROM rss.artifact_generation_transition WHERE artifact_generation_id = '%s'" % gid)


def att_state(att):
    return q("SELECT (SELECT to_state FROM rss.artifact_attempt_transition WHERE artifact_attempt_id = a.artifact_attempt_id ORDER BY transition_seq DESC LIMIT 1) || '/' || a.is_current "
             "FROM rss.artifact_production_attempt a WHERE a.artifact_attempt_id = '%s'" % att)


def slot_state(key):
    return q("SELECT slot_state || '/' || current_fence FROM rss.artifact_publication_slot WHERE artifact_key = '\\x%s'" % key)


def parent_rows(gid):
    return q("SELECT coalesce(string_agg(parent_ordinal || ':' || parent_role || ':' || parent_generation_id, ',' ORDER BY parent_ordinal), '') FROM rss.artifact_parent WHERE child_generation_id = '%s'" % gid)


def incidents(key):
    return [json.loads(x) for x in q("SELECT row_to_json(i) FROM rss.artifact_conflict_incident i WHERE artifact_key = '\\x%s' ORDER BY opened_at" % key).splitlines() if x]


def noop(name, desc, before, rc, p, code, **kw):
    """No-write ordinary refusal: op_result code only, state unchanged."""
    check(name, rc == 0 and result_is(p, code, **kw) and snap() == before, desc)


# ---------------------------------------------------------------- catalog / S-4
def catalog():
    print('== S-4 catalog and privilege checks ==')
    for sig, nm in ((F2SIG, 'F2'), (F3SIG, 'F3'), (KSIG, 'KW')):
        row = q("SELECT proowner::regrole::text || '|' || prosecdef || '|' || array_to_string(proconfig, ';') || '|' || coalesce(proacl::text,'NULL') FROM pg_proc WHERE oid = '%s'::regprocedure" % sig)
        owner, secdef, cfg, acl = row.split('|', 3)
        grantee = 'rss_kind_registrar' if nm == 'KW' else 'rss_publication'
        check('S01_' + nm, owner == 'rss_owner' and secdef == 'true' and cfg == 'search_path=pg_catalog, rss;rss.writer_ctx=controlled',
              'owner rss_owner, SECURITY DEFINER, config: ' + cfg)
        check('S02_' + nm, acl == '{rss_owner=X/rss_owner,%s=X/rss_owner}' % grantee, 'proacl: ' + acl)
        holders = q("SELECT coalesce(string_agg(rolname, ',' ORDER BY rolname), 'none') FROM pg_roles WHERE NOT rolsuper AND has_function_privilege(oid, '%s', 'EXECUTE')" % sig)
        check('S03_' + nm, holders == ','.join(sorted(['rss_owner', grantee])) and q("SELECT has_function_privilege('public', '%s', 'EXECUTE')" % sig) == 'f',
              'non-superuser EXECUTE holders (direct or transitive, rolinherit): ' + holders + '; PUBLIC none')
    for r in ('rss_publication', 'rss_kind_registrar'):
        attrs = q("SELECT rolcanlogin::text||rolsuper::text||rolcreaterole::text||rolcreatedb::text||rolreplication::text||rolbypassrls::text FROM pg_roles WHERE rolname='%s'" % r)
        check('S04_' + r, attrs == 'false' * 6, 'NOLOGIN, NOSUPERUSER, NOCREATEROLE, NOCREATEDB, NOREPLICATION, NOBYPASSRLS')
    mem = q("""SELECT coalesce(string_agg(r.rolname || '>' || u.rolname, ',' ORDER BY r.rolname, u.rolname), 'none')
               FROM pg_auth_members m JOIN pg_roles r ON r.oid = m.roleid JOIN pg_roles u ON u.oid = m.member
               WHERE r.rolname IN ('rss_publication','rss_kind_registrar','rss_owner') OR u.rolname IN ('rss_publication','rss_kind_registrar','rss_owner')""")
    check('S05', mem == 'none', 'no membership edge in either direction involving rss_owner, rss_publication or rss_kind_registrar: ' + mem)
    allrss = q("SELECT coalesce(string_agg(r.rolname || '>' || u.rolname, ',' ORDER BY r.rolname, u.rolname), 'none') FROM pg_auth_members m JOIN pg_roles r ON r.oid = m.roleid JOIN pg_roles u ON u.oid = m.member WHERE r.rolname LIKE 'rss\\_%' OR u.rolname LIKE 'rss\\_%'")
    check('S05b', allrss == 'none', 'no membership edge at all among the rss_* roles: ' + allrss)
    for who, target, nm in (('rss_writer', 'rss_owner', 'S06a'), ('rss_publication', 'rss_owner', 'S06b'), ('rss_publication', 'rss_writer', 'S06c'),
                            ('rss_kind_registrar', 'rss_owner', 'S06d'), ('rss_writer', 'rss_publication', 'S06e')):
        # the harness session user is a superuser, for whom SET ROLE is always permitted, so the no-bypass check is made on the catalog:
        # neither membership (MEMBER) nor the privilege to SET ROLE / inherit (USAGE, SET) exists from who to target
        pm = q("SELECT pg_has_role('%s','%s','MEMBER')::text || pg_has_role('%s','%s','USAGE')::text || pg_has_role('%s','%s','SET')::text" % (who, target, who, target, who, target))
        check(nm, pm == 'falsefalsefalse', 'no MEMBER/USAGE/SET path from %s to %s: %s' % (who, target, pm))
    rc, out, err = psql('SET ROLE rss_writer;\nSELECT 1 FROM rss.register_generation(NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL);')
    check('S07a', rc != 0, 'rss_writer cannot call F2', err, '42501')
    rc, out, err = psql('SET ROLE rss_writer;\nSELECT 1 FROM rss.finalize_generation(NULL,NULL);')
    check('S07b', rc != 0, 'rss_writer cannot call F3', err, '42501')
    rc, out, err = psql('SET ROLE rss_publication;\nSELECT 1 FROM rss.register_kind_contract(NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL,NULL);')
    check('S07c', rc != 0, 'rss_publication cannot call the kind-contract writer', err, '42501')
    for who in ('rss_reader', 'rss_conflict_operator', 'rss_restore_operator'):
        ex = q("SELECT has_function_privilege('%s','%s','EXECUTE')::text||has_function_privilege('%s','%s','EXECUTE')::text||has_function_privilege('%s','%s','EXECUTE')::text" % (who, F2SIG, who, F3SIG, who, KSIG))
        check('S08_' + who, ex == 'falsefalsefalse', 'no EXECUTE on F2, F3 or the kind-contract writer')
    bad = q("""SELECT coalesce(string_agg(r || ':' || c.relname, ','), 'none') FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace,
               unnest(ARRAY['rss_publication','rss_kind_registrar','rss_writer']) r,
               unnest(ARRAY['SELECT','INSERT','UPDATE','DELETE','TRUNCATE','REFERENCES','TRIGGER']) pr
               WHERE n.nspname = 'rss' AND c.relkind = 'r' AND has_table_privilege(r, c.oid, pr)""")
    check('S09', bad == 'none', 'no table privilege over the rss tables for rss_publication, rss_kind_registrar or rss_writer: ' + bad)
    rc, out, err = psql("SET ROLE rss_kind_registrar;\nUPDATE rss.artifact_kind_contract SET may_be_outcome_evidence = true;")
    check('S10', rc != 0, 'the registrar has no direct table DML', err, '42501')
    dflt = q("SELECT count(*) FROM pg_default_acl")
    check('S11', dflt == '0', 'pg_default_acl rows: ' + dflt)
    for nm, sig in (('F1', F1SIG), ('F4', OTHERSIG['F4']), ('F5', OTHERSIG['F5'])):
        acl = q("SELECT coalesce(proacl::text,'NULL') FROM pg_proc WHERE oid='%s'::regprocedure" % sig)
        check('S12_' + nm, acl == '{rss_owner=X/rss_owner,rss_writer=X/rss_owner}', 'unchanged grant intent %s: %s' % (nm, acl))


# ---------------------------------------------------------------- kind-contract writer and L2 digest
def kind_writer():
    print('== kind-contract writer, immutability, L2 digest ==')
    row = q("SELECT encode(definition_digest,'hex') || ' ' || canonicalization || ' ' || format_contract_id || ' ' || format_contract_version FROM rss.artifact_kind_contract WHERE artifact_kind_id='ohlcv.bars' AND contract_version='1.0.0'")
    check('K01', row == '%s L2-CANON-1 %s %s' % (FILE_DIGEST, FMT_ID, FMT_VER), 'persisted row carries the digest of the committed L2 digest file and the pair: ' + row[:40] + '...')

    def kw(kid='r67.k1', digest=FILE_DIGEST, canon='L2-CANON-1', spec='SPEC_NOT_APPLICABLE', stage='false', fid='a', nullarg=False):
        return ("SELECT row_to_json(r) FROM rss.register_kind_contract(%s, '1.0.0'::rss.version_label, %s, false, NULL, NULL, NULL, %s, false, %s, '1.0.0'::rss.version_label, %s, %s) r;"
                % (lit(kid, 'rss.opaque_ref') if not nullarg else 'NULL::rss.opaque_ref', stage, lit(spec, 'text'), lit(fid, 'rss.opaque_ref'),
                   hexlit(digest), lit(canon, 'rss.opaque_ref')))
    b = snap()
    rc, p, err = call('rss_kind_registrar', kw())
    check('K02', rc == 0 and result_is(p, 'REGISTERED') and snap() != b, 'new kind contract row: REGISTERED')
    b = snap()
    rc, p, err = call('rss_kind_registrar', kw())
    check('K03', rc == 0 and result_is(p, 'REPLAYED') and snap() == b, 'identical repeat: REPLAYED, no write')
    rc, p, err = call('rss_kind_registrar', kw(fid='b'))
    check('K04', rc == 0 and result_is(p, 'REJECTED_KIND_CONTRACT_EXISTS') and snap() == b, 'same key, different content: refused, row unchanged')
    for nm, kwargs in (('K05a', dict(nullarg=True)), ('K05b', dict(digest='ab' * 16)), ('K05c', dict(canon='L2-CANON-2')), ('K05d', dict(spec='OTHER'))):
        rc, p, err = call('rss_kind_registrar', kw(**kwargs))
        check(nm, rc != 0 and snap() == b, 'named invalid-argument case %s' % nm, err, '22023')
    for nm, stmt, st in (('K06a', "UPDATE rss.artifact_kind_contract SET format_contract_id = 'x' WHERE artifact_kind_id='ohlcv.bars'", '23000'),
                         ('K06b', "DELETE FROM rss.artifact_kind_contract WHERE artifact_kind_id='ohlcv.bars'", '23000'),
                         ('K06c', "TRUNCATE rss.artifact_kind_contract CASCADE", '23000')):
        rc, out, err = psql(stmt)
        check(nm, rc != 0 and snap() == b, 'even the superuser cannot change the immutable row: ' + stmt.split()[0], err, st)
    rc, out, err = psql("INSERT INTO rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding, format_contract_id) "
                        "VALUES ('r67.partial','1.0.0',false,false,'SPEC_NOT_APPLICABLE','x')")
    check('K07a', rc != 0, 'partial format columns violate the all-or-none CHECK', err, '23514')
    rc, out, err = psql("INSERT INTO rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding, format_contract_id, format_contract_version, definition_digest, canonicalization) "
                        "VALUES ('r67.short','1.0.0',false,false,'SPEC_NOT_APPLICABLE','x','1',decode('abababababababababababababababab','hex'),'L2-CANON-1')")
    check('K07b', rc != 0, 'a 16-octet definition digest violates the SHA-256 length CHECK', err, '23514')
    rc, out, err = psql("INSERT INTO rss.artifact_kind_contract (artifact_kind_id, contract_version, stage_bearing, supports_incremental, spec_binding, format_contract_id, format_contract_version, definition_digest, canonicalization) "
                        "VALUES ('r67.canon','1.0.0',false,false,'SPEC_NOT_APPLICABLE','x','1',sha256('x'),'OTHER')")
    check('K07c', rc != 0, 'an unknown canonicalization identifier violates the CHECK', err, '23514')
    # barrier
    rc, out, err = psql("BEGIN;\nINSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r67-ck','r67-sel');\nSET ROLE rss_kind_registrar;\n%s\nRESET ROLE;\nROLLBACK;" % kw(kid='r67.k9'))
    check('K08', rc == 0 and result_is(parse_payload(out), 'REJECTED_RESTORE_BARRIER'), 'open barrier: P0 result, nothing written')
    # concurrency: two sessions, one new key
    sql_a = "SET ROLE rss_kind_registrar;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;" % kw(kid='r67.k10')
    sql_b = "SET ROLE rss_kind_registrar;\nBEGIN;\n%s\nCOMMIT;" % kw(kid='r67.k10')
    bk = {}
    ta = threading.Thread(target=session, args=('r67_k_a', sql_a, bk, 'a')); tb = threading.Thread(target=session, args=('r67_k_b', sql_b, bk, 'b'))
    ta.start(); time.sleep(0.6); tb.start(); wait, waited = lock_wait_observed('r67_k_b'); ta.join(); tb.join()
    check('K09', wait != '' and bk['a']['payload']['result_code'] == 'REGISTERED' and bk['b']['payload']['result_code'] == 'REPLAYED'
          and q("SELECT count(*) FROM rss.artifact_kind_contract WHERE artifact_kind_id='r67.k10'") == '1',
          'two sessions, one new key: one REGISTERED, one REPLAYED after waiting (%s)' % wait)


# ---------------------------------------------------------------- F2
def f2_refusals():
    print('== F2 P0, arguments, refusals ==')
    key, att = mk()
    b = snap()
    for nm, extra, desc in (('F2-P-01', {}, 'barrier open'), ):
        rc, out, err = psql("BEGIN;\nINSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r67-ck','r67-sel');\nSET ROLE rss_publication;\n%s\nRESET ROLE;\nROLLBACK;" % f2_sql(att, 1))
        check(nm, rc == 0 and result_is(parse_payload(out), 'REJECTED_RESTORE_BARRIER'), desc + ': P0 result, result_code only')
    rc, out, err = psql("BEGIN;\nINSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r67-ck','r67-sel');\nSET ROLE rss_publication;\n%s\nRESET ROLE;\nROLLBACK;" % f2_sql(att, 1, digest='ab'))
    check('F2-P-02', rc != 0, 'barrier open with a domain-invalid digest: the engine error precedes the body (DL-068)', err, '23514')
    rc, out, err = psql("BEGIN;\nINSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r67-ck','r67-sel');\nSET ROLE rss_publication;\nSELECT row_to_json(r) FROM rss.register_generation(%s::uuid, 1, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL) r;\nRESET ROLE;\nROLLBACK;" % lit(str(uuid.uuid4()), 'uuid').split('::')[0])
    check('F2-P-03', rc == 0 and result_is(parse_payload(out), 'REJECTED_RESTORE_BARRIER'), 'barrier open, NULL required arguments and a nonexistent attempt: P0 precedes everything')
    cases = [
        ('F2-A-01', dict(digest='NULL'), 'P_REQUIRED_ARGUMENT_NULL'),
        ('F2-A-02', dict(length=-1), 'P_BYTE_LENGTH_NEGATIVE'),
        ('F2-A-03', dict(digest='ab' * 24), 'P_DIGEST_LENGTH_MISMATCH'),
        ('F2-A-04', dict(cls='WHOLE'), 'P_COMPLETENESS_CLASS_UNKNOWN'),
        ('F2-A-05', dict(cls='COMPOSED', seam_ver='1.0.0', seam_res='BAD'), 'P_SEAM_RESULT_UNKNOWN'),
        ('F2-A-06a', dict(cls='COMPOSED', seam_ver='1.0.0', seam_res=None), 'P_SEAM_FIELDS_INCONSISTENT'),
        ('F2-A-06b', dict(cls='FULL', seam_ver='1.0.0', seam_res='RECONCILED'), 'P_SEAM_FIELDS_INCONSISTENT'),
        ('F2-A-07', dict(parents_null=True), 'P_PARENT_IDS_NULL'),
        ('F2-A-08', dict(parents=(None,)), 'P_PARENT_IDS_ELEMENT_NULL'),
        ('F2-A-10a', dict(cls='PARTIAL', scope_null=True), 'P_SCOPE_INTERVAL_INVALID'),
        ('F2-A-10b', dict(cls='PARTIAL', scope='empty'), 'P_SCOPE_INTERVAL_INVALID'),
        ('F2-A-10c', dict(cls='INCREMENTAL_SEGMENT', scope='[2027-01-01 00:00:00+00,)'), 'P_SCOPE_INTERVAL_INVALID'),
        ('F2-A-10d', dict(cls='FULL', scope='empty'), 'P_SCOPE_INTERVAL_INVALID'),
    ]
    for nm, kw, case in cases:
        rc, p, err = f2(att, 1, **kw)
        ok = rc != 0 and ('register_generation ' + case) in err and snap() == b
        check(nm, ok, '%s: no write' % case, err, '22023')
    rc, p, err = f2(att, 1, fid='bad id')
    check('F2-A-09', rc != 0 and snap() == b, 'domain violation (bad opaque_ref): engine error, not a named case', err, '23514')
    for nm, kwargs in (('F2-A-11a', dict(cls='FULL', scope_null=True)), ('F2-A-11b', dict(cls='FULL', scope='[2027-01-01 00:00:00+00,)'))):
        rc, p, err = f2(att, 1, **kwargs)
        check(nm, rc == 0 and result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1), 'FULL accepts NULL / unbounded scope (O-5)')
        key, att = mk()
    # refusals on fresh state
    b = snap()
    rc, p, err = call('rss_publication', f2_sql(None, 1))
    noop('F2-R-01a', 'NULL attempt id -> REJECTED_NO_SUCH_ATTEMPT', b, rc, p, 'REJECTED_NO_SUCH_ATTEMPT')
    rc, p, err = f2(str(uuid.uuid4()), 1)
    noop('F2-R-01b', 'unknown attempt id -> REJECTED_NO_SUCH_ATTEMPT', b, rc, p, 'REJECTED_NO_SUCH_ATTEMPT')
    key, att = mk(); b = snap()
    rc, p, err = f2(att, 2)
    noop('F2-R-02', 'wrong fence -> STALE_FENCE', b, rc, p, 'STALE_FENCE')
    rc, p, err = f2(att, None)
    noop('F2-R-03', 'NULL fence -> STALE_FENCE', b, rc, p, 'STALE_FENCE')
    key, att = mk(att_state='CREATED'); b = snap()
    rc, p, err = f2(att, 1)
    noop('F2-R-04', 'attempt CREATED -> REJECTED_ATTEMPT_NOT_RUNNING', b, rc, p, 'REJECTED_ATTEMPT_NOT_RUNNING')
    for st in ('FAILED', 'ABORTED', 'SUCCEEDED'):
        key, att = mk(att_state=st); b = snap()
        rc, p, err = f2(att, 1)
        noop('F2-R-05_' + st, 'attempt %s, no generation -> REJECTED_ATTEMPT_NOT_RUNNING' % st, b, rc, p, 'REJECTED_ATTEMPT_NOT_RUNNING')
    key, att = mk(slot_state='CONFLICT_HOLD'); b = snap()
    rc, p, err = f2(att, 1)
    noop('F2-R-06', 'slot in CONFLICT_HOLD -> REJECTED_SLOT_NOT_OPEN', b, rc, p, 'REJECTED_SLOT_NOT_OPEN')
    # parents
    par = new_parent(True)
    key, att = mk(parents=[par]); b = snap()
    rc, p, err = f2(att, 1, parents=())
    noop('F2-R-07a', 'cardinality below parent_count -> REJECTED_PARENT_MISMATCH', b, rc, p, 'REJECTED_PARENT_MISMATCH')
    rc, p, err = f2(att, 1, parents=(par['gen'], par['gen']))
    noop('F2-R-07b', 'cardinality above parent_count -> REJECTED_PARENT_MISMATCH', b, rc, p, 'REJECTED_PARENT_MISMATCH')
    rc, p, err = f2(att, 1, parents=(str(uuid.uuid4()),))
    noop('F2-R-08a', 'parent id identifies no row -> REJECTED_PARENT_MISMATCH', b, rc, p, 'REJECTED_PARENT_MISMATCH')
    other = new_parent(True)
    b = snap()
    rc, p, err = f2(att, 1, parents=(other['gen'],))
    noop('F2-R-08b', 'parent generation of another key/digest -> REJECTED_PARENT_MISMATCH', b, rc, p, 'REJECTED_PARENT_MISMATCH')
    draft = new_parent(False)
    key2, att2 = mk(parents=[draft]); b = snap()
    rc, p, err = f2(att2, 1, parents=(draft['gen'],))
    noop('F2-R-08c', 'parent generation not FINALIZED -> REJECTED_PARENT_MISMATCH', b, rc, p, 'REJECTED_PARENT_MISMATCH')
    # same key, different digest than recorded in the slot parent
    wrong = new_parent(True)
    wrong_digest_slot = q("SELECT r67t.slot('ohlcv.bars','1.0.0',false, ARRAY['\\x%s'::bytea], ARRAY['\\x%s'::bytea])" % (wrong['key'], digest_of('other')))
    k3 = wrong_digest_slot
    att3 = q("SELECT r59t.attempt('%s'::bytea, 'RUNNING', 1)" % k3)
    b = snap()
    rc, p, err = f2(att3, 1, parents=(wrong['gen'],))
    noop('F2-R-08d', 'parent digest differs from the slot-parent digest -> REJECTED_PARENT_MISMATCH', b, rc, p, 'REJECTED_PARENT_MISMATCH')
    # completeness
    key, att = mk(); b = snap()
    for cls, kw in (('INCREMENTAL_SEGMENT', {}), ('COMPOSED', dict(seam_ver='1.0.0', seam_res='RECONCILED'))):
        rc, p, err = f2(att, 1, cls=cls, **kw)
        noop('F2-R-09_' + cls, '%s on a non-incremental kind -> REJECTED_COMPLETENESS' % cls, b, rc, p, 'REJECTED_COMPLETENESS')
    key, att = mk(kind='ohlcv.bars.inc', inc=True); b = snap()
    rc, p, err = f2(att, 1, cls='COMPOSED', seam_ver='2.0.0', seam_res='RECONCILED')
    noop('F2-R-12', 'COMPOSED seam policy version differs from the kind incremental_contract_version -> REJECTED_COMPLETENESS', b, rc, p, 'REJECTED_COMPLETENESS')
    # S-3 pair
    key, att = mk(); b = snap()
    rc, p, err = f2(att, 1, fid='ohlcv.bars.other')
    noop('F2-R-11', 'format id differs -> REJECTED_FORMAT_CONTRACT', b, rc, p, 'REJECTED_FORMAT_CONTRACT')
    rc, p, err = f2(att, 1, fver='2.0.0')
    noop('F2-R-11a', 'format version differs -> REJECTED_FORMAT_CONTRACT', b, rc, p, 'REJECTED_FORMAT_CONTRACT')
    rc, p, err = f2(att, 1, fid='ohlcv.bars.other', fver='2.0.0')
    noop('F2-R-11b', 'both differ -> REJECTED_FORMAT_CONTRACT', b, rc, p, 'REJECTED_FORMAT_CONTRACT')
    rc, p, err = f2(att, 1)
    check('F2-R-11c', rc == 0 and result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1), 'pair equal and every earlier check passed: F2-11 passes, REGISTERED')
    key, att = mk(kind='r67.legacy'); b = snap()
    rc, p, err = f2(att, 1)
    noop('F2-R-11e', 'kind row without the pair (legacy): fail closed -> REJECTED_FORMAT_CONTRACT', b, rc, p, 'REJECTED_FORMAT_CONTRACT')


def f2_recovery():
    print('== F2 recovery link ==')
    def base():
        key, att0 = mk(att_state='ABORTED')
        return key, att0
    key, a0 = base()
    dq = digest_of('q')
    q_restore = gen(a0, dq, 'QUARANTINED', restore=True)
    a1 = next_attempt(key, 'RUNNING', 2)
    # the slot fence must equal the attempt fence for F2-9; slot fence is raised through the privileged fixture with the controlled context
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % key)
    b = snap()
    rc, p, err = f2(a1, 2, digest=dq)
    noop('F2-R-10a', 'unrecovered restore-origin quarantine exists and no link supplied (O-4a) -> REJECTED_RECOVERY_LINK', b, rc, p, 'REJECTED_RECOVERY_LINK')
    rc, p, err = f2(a1, 2, digest=dq, recovers=str(uuid.uuid4()))
    noop('F2-R-10b', 'target absent -> REJECTED_RECOVERY_LINK', b, rc, p, 'REJECTED_RECOVERY_LINK')
    okey, oa = mk(att_state='ABORTED')
    foreign = gen(oa, digest_of('f'), 'QUARANTINED', restore=True)
    b = snap()
    rc, p, err = f2(a1, 2, digest=dq, recovers=foreign)
    noop('F2-R-10c', 'target belongs to another slot -> REJECTED_RECOVERY_LINK', b, rc, p, 'REJECTED_RECOVERY_LINK')
    ikey, ia = mk(att_state='ABORTED')
    inval = gen(ia, digest_of('i'), 'INVALIDATED')
    ia2 = next_attempt(ikey, 'RUNNING', 2)
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % ikey)
    b2 = snap()
    rc, p, err = f2(ia2, 2, recovers=inval)
    noop('F2-R-10d', 'target not QUARANTINED -> REJECTED_RECOVERY_LINK', b2, rc, p, 'REJECTED_RECOVERY_LINK')
    nkey, na = mk(att_state='ABORTED')
    nonrestore = gen(na, digest_of('n'), 'QUARANTINED', restore=False)
    na2 = next_attempt(nkey, 'RUNNING', 2)
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % nkey)
    b3 = snap()
    rc, p, err = f2(na2, 2, recovers=nonrestore)
    noop('F2-R-10e', 'quarantine without a restore operation -> REJECTED_RECOVERY_LINK', b3, rc, p, 'REJECTED_RECOVERY_LINK')
    rc, p, err = f2(a1, 2, digest=dq, recovers=q_restore)
    check('F2-S-05', rc == 0 and result_is(p, 'REGISTERED', attempt=a1, gen=True, fence=2)
          and q("SELECT recovers_generation_id FROM rss.artifact_generation WHERE artifact_generation_id='%s'" % p['artifact_generation_id']) == q_restore,
          'recovery link with an equal digest: REGISTERED, recovers_generation_id set')
    # single successor (O-4c): a second attempt linking to the same target
    q("SELECT 1 FROM rss.transition_artifact_attempt('%s'::uuid, 2, 'ABORTED', 'EXECUTION_ABORTED'::rss.reason_code)" % a1)
    a2 = next_attempt(key, 'RUNNING', 3)
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 3 WHERE artifact_key = '\\x%s'" % key)
    a1_state = att_state(a1)
    b4 = snap()
    rc, p, err = f2(a2, 3, digest=dq, recovers=q_restore)
    noop('F2-R-10f', 'target already recovered by another generation (O-4c) -> REJECTED_RECOVERY_LINK', b4, rc, p, 'REJECTED_RECOVERY_LINK')
    # different digest with a link: the hold, reference = target
    key, a0 = base()
    dq = digest_of('q2'); tq = gen(a0, dq, 'QUARANTINED', restore=True)
    a1 = next_attempt(key, 'RUNNING', 2)
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % key)
    tb = snap()
    rc, p, err = f2(a1, 2, digest=digest_of('different'), recovers=tq)
    inc = incidents(key)
    check('F2-D-01', rc == 0 and result_is(p, 'CONFLICT_HOLD', attempt=a1, gen=True, incident=True) and len(inc) == 1 and inc[0]['reference_generation_id'] == tq
          and inc[0]['observed_generation_id'] == p['artifact_generation_id'] and slot_state(key) == 'CONFLICT_HOLD/2' and att_state(a1) == 'ABORTED/false'
          and gtrans(p['artifact_generation_id']) == '1:~>DRAFT' and gtrans(tq).endswith('FINALIZED>QUARANTINED'),
          'recovery link with a different digest: CONFLICT_HOLD, incident observed=candidate reference=target, attempt ABORTED, target unchanged')


def f2_success_and_conflict():
    print('== F2 success, replay, conflict path ==')
    key, att = mk(); b = snap()
    d = digest_of('s1')
    rc, p, err = f2(att, 1, digest=d)
    g = p['artifact_generation_id'] if p else None
    check('F2-S-01', rc == 0 and result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1) and gtrans(g) == '1:~>DRAFT' and parent_rows(g) == ''
          and att_state(att) == 'RUNNING/true' and slot_state(key) == 'OPEN/1' and gen_rows(key)[0]['generation_state'] == 'DRAFT'
          and gen_rows(key)[0]['declared_parent_count'] == 0, 'valid FULL, zero parents: one DRAFT generation, transition 1 NULL>DRAFT, attempt and slot unchanged')
    # replay
    rc, p2, err = f2(att, 1, digest=d, loc=gen_rows(key)[0]['payload_locator_ref'], sg=gen_rows(key)[0]['payload_storage_generation'])
    a = snap()
    check('F2-RP-01', rc == 0 and result_is(p2, 'REGISTERED', attempt=att, gen=g, fence=1) and len(gen_rows(key)) == 1, 'exact repeat: REGISTERED with the same ids, no write')
    rows = gen_rows(key)[0]
    base = dict(digest=d, loc=rows['payload_locator_ref'], sg=rows['payload_storage_generation'])
    variants = [('digest', dict(base, digest=digest_of('x'))), ('length', dict(base, length=11)), ('fid', dict(base, fid='ohlcv.bars.other')), ('fver', dict(base, fver='2.0.0')),
                ('loc', dict(base, loc='loc-other')), ('sg', dict(base, sg='sg-other')), ('class', dict(base, cls='PARTIAL')), ('scope', dict(base, scope='[2027-01-01 00:00:00+00,2027-01-02 00:00:00+00)')),
                ('verified', dict(base, verified='2027-01-02 00:00:00+00')), ('recovers', dict(base, recovers=str(uuid.uuid4()))), ('parents', dict(base, parents=(str(uuid.uuid4()),)))]
    for nm, kw in variants:
        rc, pv, err = f2(att, 1, **kw)
        check('F2-RP-04_' + nm, rc == 0 and result_is(pv, 'REJECTED_GENERATION_ALREADY_REGISTERED') and snap() == a, 'repeat with a different %s: REJECTED_GENERATION_ALREADY_REGISTERED, no write' % nm)
    rc, pv, err = f2(att, 2, **base)
    check('F2-RP-05', rc == 0 and result_is(pv, 'STALE_FENCE') and snap() == a, 'repeat with a wrong fence: STALE_FENCE (fence precedes replay)')
    rc, pv, err = f2(att, 1, **dict(base, fid='ohlcv.bars.other', fver='2.0.0'))
    check('F2-R-11d', rc == 0 and result_is(pv, 'REJECTED_GENERATION_ALREADY_REGISTERED') and snap() == a,
          'repeat with a differing format pair is decided at F2-6 (already registered), the pair comparison is not reached; kind row untouched')
    # F3 then repeats
    rc, pf, err = f3(g, 1)
    check('F3-S-01', rc == 0 and result_is(pf, 'FINALIZED', attempt=att, gen=g, fence=1) and gtrans(g) == '1:~>DRAFT,2:DRAFT>FINALIZED' and att_state(att) == 'SUCCEEDED/false'
          and gen_rows(key)[0]['generation_state'] == 'FINALIZED', 'first finalization: generation FINALIZED, attempt RUNNING>SUCCEEDED, is_current false')
    a = snap()
    rc, p3, err = f2(att, 1, **base)
    check('F2-RP-02', rc == 0 and result_is(p3, 'REGISTERED', attempt=att, gen=g, fence=1) and snap() == a, 'exact repeat after F3 finalized it: REGISTERED, no write')
    rc, pf2, err = f3(g, 1)
    check('F3-S-02', rc == 0 and result_is(pf2, 'FINALIZED', attempt=att, gen=g, fence=1) and snap() == a, 'exact finalized replay: FINALIZED, no write')
    # F1 replay now returns the generation id: F1 is called unchanged
    # (F1 replay behaviour is asserted by the combined slice, see f1_slice)
    # parents
    par1, par2 = new_parent(True), new_parent(True)
    key, att = mk(parents=[par1, par2])
    rc, p, err = f2(att, 1, parents=(par1['gen'], par2['gen']))
    g = p['artifact_generation_id'] if p else None
    check('F2-S-02', rc == 0 and result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1) and parent_rows(g) == '1:role1:%s,2:role2:%s' % (par1['gen'], par2['gen'])
          and q("SELECT count(*) FROM rss.artifact_parent p JOIN rss.artifact_slot_parent s ON s.artifact_key = p.artifact_key AND s.parent_ordinal = p.parent_ordinal AND s.parent_role = p.parent_role AND s.parent_artifact_key = p.parent_artifact_key AND s.parent_content_digest = p.parent_content_digest WHERE p.child_generation_id = '%s'" % g) == '2'
          and gen_rows(key)[0]['declared_parent_count'] == 2, 'two parents: two artifact_parent rows equal to the slot-parent rows 1 and 2')
    key, att = mk()
    rc, p, err = f2(att, 1, cls='PARTIAL')
    check('F2-S-03', rc == 0 and result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1), 'PARTIAL registered as DRAFT')
    for res in ('RECONCILED', 'MISMATCH', 'UNRESOLVED'):
        key, att = mk(kind='ohlcv.bars.inc', inc=True)
        rc, p, err = f2(att, 1, cls='COMPOSED', seam_ver='1.0.0', seam_res=res)
        check('F2-S-04_' + res, rc == 0 and result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1), 'COMPOSED / %s on an incremental kind: REGISTERED' % res)
    # conflict paths
    def prior(states, digs):
        key, a0 = mk(att_state='ABORTED')
        gens = []
        for i, (st, dg) in enumerate(zip(states, digs)):
            if i > 0:
                a_i = next_attempt(key, 'ABORTED', i + 1)
            else:
                a_i = a0
            gens.append(gen(a_i, dg, st))
        n = len(states) + 1
        att = next_attempt(key, 'RUNNING', n)
        q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = %d WHERE artifact_key = '\\x%s'" % (n, key))
        return key, att, n, gens
    A, B = digest_of('A'), digest_of('B')
    key, att, n, gens = prior(['DRAFT'], [A])
    rc, p, err = f2(att, n, digest=B)
    inc = incidents(key)
    g = p['artifact_generation_id'] if p else None
    check('F2-D-02a', rc == 0 and result_is(p, 'CONFLICT_HOLD', attempt=att, gen=True, incident=True) and len(inc) == 1 and inc[0]['reference_generation_id'] == gens[0] and inc[0]['observed_generation_id'] == g
          and slot_state(key) == 'CONFLICT_HOLD/%d' % n and att_state(att) == 'ABORTED/false' and gtrans(g) == '1:~>DRAFT' and gtrans(gens[0]) == '1:~>DRAFT'
          and q("SELECT count(*) FROM rss.artifact_slot_event WHERE artifact_key='\\x%s' AND event_kind='CONFLICT_HOLD_ENTERED'" % key) == '1'
          and q("SELECT reason_code FROM rss.artifact_attempt_transition WHERE artifact_attempt_id='%s' AND to_state='ABORTED'" % att) == 'CONFLICT_HOLD_OPENED',
          'prior DRAFT with a different digest: CONFLICT_HOLD, reference = that DRAFT, evidence preserved, attempt RUNNING>ABORTED')
    key, att, n, gens = prior(['DRAFT'], [A]); b = snap()
    rc, p, err = f2(att, n, digest=A)
    check('F2-D-02b', rc == 0 and result_is(p, 'REGISTERED', attempt=att, gen=True, fence=n) and incidents(key) == [], 'prior generation with the same digest only: REGISTERED, no incident')
    key, att, n, gens = prior(['DRAFT', 'DRAFT', 'DRAFT'], [A, B, A])
    rc, p, err = f2(att, n, digest=A)
    inc = incidents(key)
    check('F2-D-02f', rc == 0 and result_is(p, 'CONFLICT_HOLD', attempt=att, gen=True, incident=True) and len(inc) == 1 and inc[0]['reference_generation_id'] == gens[1],
          'DL-074 example: g1=A, g2=B, (g3=A), candidate A: CONFLICT_HOLD, reference = the differing-digest generation g2, not g1')
    for st in ('FINALIZED', 'INVALIDATED', 'QUARANTINED', 'SUPERSEDED'):
        key, a0 = mk(att_state='ABORTED')
        g0 = gen(a0, A, st, restore=(st == 'QUARANTINED'))
        att = next_attempt(key, 'RUNNING', 10)
        q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 10 WHERE artifact_key = '\\x%s'" % key)
        rc, p, err = f2(att, 10, digest=B, recovers=(g0 if st == 'QUARANTINED' else None))
        inc = incidents(key)
        check('F2-D-02d_' + st, rc == 0 and result_is(p, 'CONFLICT_HOLD', attempt=att, gen=True, incident=True) and len(inc) == 1 and inc[0]['reference_generation_id'] == g0,
              'prior %s generation with a different digest: CONFLICT_HOLD (state is not a filter)' % st)
    # replay of a hold: RP-03 and RP-07
    key, att, n, gens = prior(['DRAFT'], [A])
    d = digest_of('rp3')
    rc, p, err = f2(att, n, digest=d)
    rr = [x for x in gen_rows(key) if x['artifact_attempt_id'] == att][0]
    a = snap()
    rc, p2, err = f2(att, n, digest=d, loc=rr['payload_locator_ref'], sg=rr['payload_storage_generation'])
    check('F2-RP-03', rc == 0 and p['result_code'] == 'CONFLICT_HOLD' and result_is(p2, 'CONFLICT_HOLD', attempt=att, gen=p['artifact_generation_id'], incident=p['incident_id']) and snap() == a,
          'exact repeat after the hold: CONFLICT_HOLD with the same incident id, no write')
    # RP-06: a later attempt advances the slot fence
    key, att = mk(); d = digest_of('rp6')
    rc, p, err = f2(att, 1, digest=d)
    rr = gen_rows(key)[0]
    f4(att, 1, 'ABORTED', 'EXECUTION_ABORTED')
    next_attempt(key, 'RUNNING', 2)
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % key)
    a = snap()
    rc, p2, err = f2(att, 1, digest=d, loc=rr['payload_locator_ref'], sg=rr['payload_storage_generation'])
    check('F2-RP-06', rc == 0 and result_is(p2, 'REGISTERED', attempt=att, gen=rr['artifact_generation_id'], fence=1) and snap() == a,
          'repeat after a later attempt advanced the slot fence: REGISTERED with its own fence, no write')
    # RP-07: F3 opens a conflict incident observed for that generation, then the exact F2 repeat
    key, a0 = mk(att_state='ABORTED')
    att = next_attempt(key, 'RUNNING', 2)
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % key)
    d = digest_of('rp7')
    rc, p, err = f2(att, 2, digest=d)
    rr = gen_rows(key)[0]
    # injected state: a FINALIZED generation of another digest created after the candidate (no accepted writer can make it, state built by plain INSERTs)
    fin_att = next_attempt(key, 'ABORTED', 3)
    fin = gen(fin_att, digest_of('fin'), 'FINALIZED')
    rc, pf, err = f3(rr['artifact_generation_id'], 2)
    rc, p2, err = f2(att, 2, digest=d, loc=rr['payload_locator_ref'], sg=rr['payload_storage_generation'])
    check('F2-RP-07', pf is not None and pf['result_code'] == 'CONFLICT_HOLD' and result_is(p2, 'CONFLICT_HOLD', attempt=att, gen=rr['artifact_generation_id'], incident=pf['incident_id']),
          'first F2 REGISTERED, F3 then opened an incident observed for that generation, exact F2 repeat: CONFLICT_HOLD with that incident (injected state: FINALIZED generation by plain INSERT)')
    return


def f2_faults_and_x():
    print('== F2 fault injection and cross-slot payload owner ==')
    A, B = digest_of('fa'), digest_of('fb')
    def conflict_setup():
        key, a0 = mk(att_state='ABORTED')
        g0 = gen(a0, A, 'DRAFT')
        att = next_attempt(key, 'RUNNING', 2)
        q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % key)
        return key, att, g0
    key, att, g0 = conflict_setup()
    before_counts, before_snap = counts(), snap()
    sql_text = ("BEGIN;\nCREATE TRIGGER r67_inject AFTER INSERT ON rss.artifact_generation_transition FOR EACH ROW EXECUTE FUNCTION r67t.inject_barrier();\n"
                "SET ROLE rss_publication;\n%s\nRESET ROLE;\nSELECT 'IN_TXN_BARRIER=' || rss.barrier_open();\nROLLBACK;" % f2_sql(att, 2, digest=B))
    rc, out, err = psql(sql_text)
    payload = parse_payload(out)
    check('F2-D-03', rc == 0 and result_is(payload, 'REJECTED_RESTORE_BARRIER') and 'IN_TXN_BARRIER=false' in out.replace('\n', ' '),
          'FAULT INJECTION (trigger opens a barrier after F2 P0, before the nested F5 P0): REJECTED_RESTORE_BARRIER returned, no exception; the sub-block rolled back the injected barrier row as well')
    # verify the candidate rows did not survive: run the same injection but COMMIT the outer transaction
    key, att, g0 = conflict_setup()
    bc, bs = counts(), snap()
    sql_text = ("BEGIN;\nCREATE TRIGGER r67_inject AFTER INSERT ON rss.artifact_generation_transition FOR EACH ROW EXECUTE FUNCTION r67t.inject_barrier();\n"
                "SET ROLE rss_publication;\n%s\nRESET ROLE;\nDROP TRIGGER r67_inject ON rss.artifact_generation_transition;\nCOMMIT;" % f2_sql(att, 2, digest=B))
    rc, out, err = psql(sql_text)
    check('F2-D-03c', rc == 0 and result_is(parse_payload(out), 'REJECTED_RESTORE_BARRIER') and counts() == bc and snap() == bs and slot_state(key) == 'OPEN/2'
          and att_state(att) == 'RUNNING/true' and incidents(key) == [] and q("SELECT count(*) FROM pg_trigger WHERE tgname='r67_inject'") == '0',
          'same injection, outer transaction COMMITTED: no generation, transition, parent, incident or event row survived; slot OPEN; attempt RUNNING and current; row counts equal')
    # D-03a: injected state, non-conflict path: F5 not called
    key, att = mk()
    sql_text = ("BEGIN;\nCREATE TRIGGER r67_inject AFTER INSERT ON rss.artifact_generation_transition FOR EACH ROW EXECUTE FUNCTION r67t.inject_barrier();\n"
                "SET ROLE rss_publication;\n%s\nRESET ROLE;\nROLLBACK;" % f2_sql(att, 1))
    rc, out, err = psql(sql_text)
    check('F2-D-03a', rc == 0 and result_is(parse_payload(out), 'REGISTERED', attempt=att, gen=True, fence=1), 'same injected state, non-conflict path: F5 not called, barrier not consulted again, REGISTERED')
    # D-03b: unrelated error inside the sub-operation: payload-owner index 23505
    key1, att1 = mk(); rc, p, err = f2(att1, 1, digest=A, loc='shared-loc', sg='shared-sg')
    key, att, g0 = conflict_setup(); b = snap()
    rc, p, err = f2(att, 2, digest=B, loc='shared-loc', sg='shared-sg')
    check('F2-D-03b', rc != 0 and snap() == b, 'unrelated error inside the conflict sub-operation (payload-owner index) propagates unchanged; the sentinel handler does not catch it', err, '23505')
    # X-01
    key1, att1 = mk(); key2, att2 = mk()
    rc, p, err = f2(att1, 1, loc='xloc', sg='xsg')
    b = snap()
    rc, p2, err = f2(att2, 1, loc='xloc', sg='xsg')
    check('F2-X-01', rc != 0 and snap() == b and p and p['result_code'] == 'REGISTERED' and len(gen_rows(key1)) == 1, 'two slots, same payload locator and storage generation: second raises 23505, first unaffected', err, '23505')
    # I-01 class-23 integrity
    not_exercised('F2-I-01', 'missing slot / vanished attempt / key mismatch / attempt without history / slot with fewer slot-parent rows than parent_count: foreign keys, immutability triggers and deferred checks make these states unreachable by plain INSERT; building them would need a guard or trigger to be disabled, which was not done',
                  'no guard weakening is permitted; the F3-I-01 parent-row-count case below is constructible and is exercised')


def f2_concurrency():
    print('== F2 / F3 concurrency (two sessions, lock wait observed) ==')
    key, att = mk(); d = digest_of('x2'); loc, sg = 'cloc-%s' % RUN, 'csg-%s' % RUN
    sql = f2_sql(att, 1, digest=d, loc=loc, sg=sg)
    bk = {}
    a = threading.Thread(target=session, args=('r67_x_a', "SET ROLE rss_publication;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;" % sql, bk, 'a'))
    b_ = threading.Thread(target=session, args=('r67_x_b', "SET ROLE rss_publication;\nBEGIN;\n%s\nCOMMIT;" % sql, bk, 'b'))
    a.start(); time.sleep(0.6); b_.start(); wait, waited = lock_wait_observed('r67_x_b'); a.join(); b_.join()
    check('F2-X-02', wait != '' and result_is(bk['a']['payload'], 'REGISTERED', attempt=att, gen=True, fence=1) and result_is(bk['b']['payload'], 'REGISTERED', attempt=att, gen=bk['a']['payload']['artifact_generation_id'], fence=1)
          and len(gen_rows(key)) == 1, 'identical F2 from two sessions: the second waited on the slot lock (%s), replayed REGISTERED; exactly one generation' % wait)
    # X-03: F2 vs F5 hold
    key, att = mk()
    f5 = "SELECT row_to_json(r) FROM rss.open_conflict('\\x%s'::rss.digest_bytes, 'IDENTITY_CONFLICT'::rss.reason_code, NULL::uuid, NULL::uuid, NULL::rss.opaque_ref, NULL::uuid) r;" % key
    bk = {}
    a = threading.Thread(target=session, args=('r67_y_a', "SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;" % f5, bk, 'a'))
    b_ = threading.Thread(target=session, args=('r67_y_b', "SET ROLE rss_publication;\nBEGIN;\n%s\nCOMMIT;" % f2_sql(att, 1), bk, 'b'))
    a.start(); time.sleep(0.6); b_.start(); wait, waited = lock_wait_observed('r67_y_b'); a.join(); b_.join()
    check('F2-X-03', wait != '' and bk['a']['payload']['result_code'] == 'CONFLICT_HOLD' and result_is(bk['b']['payload'], 'REJECTED_SLOT_NOT_OPEN') and gen_rows(key) == [],
          'F5 hold first, F2 waited on the slot lock and was refused REJECTED_SLOT_NOT_OPEN')
    # X-04: F2 vs F4 abort
    key, att = mk()
    f4s = "SELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s'::uuid, 1, 'ABORTED', 'EXECUTION_ABORTED'::rss.reason_code) r;" % att
    bk = {}
    a = threading.Thread(target=session, args=('r67_z_a', "SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;" % f4s, bk, 'a'))
    b_ = threading.Thread(target=session, args=('r67_z_b', "SET ROLE rss_publication;\nBEGIN;\n%s\nCOMMIT;" % f2_sql(att, 1), bk, 'b'))
    a.start(); time.sleep(0.6); b_.start(); wait, waited = lock_wait_observed('r67_z_b'); a.join(); b_.join()
    check('F2-X-04', wait != '' and bk['a']['payload']['result_code'] == 'TRANSITION_APPLIED' and result_is(bk['b']['payload'], 'REJECTED_ATTEMPT_NOT_RUNNING') and gen_rows(key) == [],
          'F4 abort first, F2 waited and was refused REJECTED_ATTEMPT_NOT_RUNNING; no half state')
    # F3-X-01: two F3 on one generation
    key, att = mk(); rc, p, err = f2(att, 1); g = p['artifact_generation_id']
    sql3 = "SELECT row_to_json(r) FROM rss.finalize_generation('%s'::uuid, 1) r;" % g
    bk = {}
    a = threading.Thread(target=session, args=('r67_f_a', "SET ROLE rss_publication;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;" % sql3, bk, 'a'))
    b_ = threading.Thread(target=session, args=('r67_f_b', "SET ROLE rss_publication;\nBEGIN;\n%s\nCOMMIT;" % sql3, bk, 'b'))
    a.start(); time.sleep(0.6); b_.start(); wait, waited = lock_wait_observed('r67_f_b'); a.join(); b_.join()
    check('F3-X-01', wait != '' and result_is(bk['a']['payload'], 'FINALIZED', attempt=att, gen=g, fence=1) and result_is(bk['b']['payload'], 'FINALIZED', attempt=att, gen=g, fence=1)
          and gtrans(g) == '1:~>DRAFT,2:DRAFT>FINALIZED', 'two F3 on one generation: the second waited and replayed FINALIZED; one DRAFT>FINALIZED transition')
    # F3-X-02: F3 vs F4 abort
    key, att = mk(); rc, p, err = f2(att, 1); g = p['artifact_generation_id']
    bk = {}
    a = threading.Thread(target=session, args=('r67_g_a', "SET ROLE rss_publication;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;" % ("SELECT row_to_json(r) FROM rss.finalize_generation('%s'::uuid, 1) r;" % g), bk, 'a'))
    b_ = threading.Thread(target=session, args=('r67_g_b', "SET ROLE rss_writer;\nBEGIN;\n%s\nCOMMIT;" % ("SELECT row_to_json(r) FROM rss.transition_artifact_attempt('%s'::uuid, 1, 'ABORTED', 'EXECUTION_ABORTED'::rss.reason_code) r;" % att), bk, 'b'))
    a.start(); time.sleep(0.6); b_.start(); wait, waited = lock_wait_observed('r67_g_b'); a.join(); b_.join()
    check('F3-X-02', wait != '' and bk['a']['payload']['result_code'] == 'FINALIZED' and bk['b']['payload']['result_code'] == 'REJECTED_ILLEGAL_EDGE' and att_state(att) == 'SUCCEEDED/false',
          'F3 first, F4 abort waited and was refused (attempt already SUCCEEDED): no half state')
    # F3-X-03: F3 vs F5 hold, F5 first
    key, att = mk(); rc, p, err = f2(att, 1); g = p['artifact_generation_id']
    f5 = "SELECT row_to_json(r) FROM rss.open_conflict('\\x%s'::rss.digest_bytes, 'IDENTITY_CONFLICT'::rss.reason_code, NULL::uuid, NULL::uuid, NULL::rss.opaque_ref, NULL::uuid) r;" % key
    bk = {}
    a = threading.Thread(target=session, args=('r67_h_a', "SET ROLE rss_writer;\nBEGIN;\n%s\nSELECT pg_sleep(1.5);\nCOMMIT;" % f5, bk, 'a'))
    b_ = threading.Thread(target=session, args=('r67_h_b', "SET ROLE rss_publication;\nBEGIN;\n%s\nCOMMIT;" % ("SELECT row_to_json(r) FROM rss.finalize_generation('%s'::uuid, 1) r;" % g), bk, 'b'))
    a.start(); time.sleep(0.6); b_.start(); wait, waited = lock_wait_observed('r67_h_b'); a.join(); b_.join()
    check('F3-X-03', wait != '' and bk['a']['payload']['result_code'] == 'CONFLICT_HOLD' and result_is(bk['b']['payload'], 'REJECTED_SLOT_NOT_OPEN'),
          'F5 hold first, F3 waited on the slot lock and was refused REJECTED_SLOT_NOT_OPEN')
    # F3-X-04: parent state change vs F3. A session holds the child's parent row FOR UPDATE; F3 waits on its FOR SHARE, then sees the parent change.
    par = new_parent(True)
    key, att = mk(parents=[par]); rc, p, err = f2(att, 1, parents=(par['gen'],)); g = p['artifact_generation_id']
    holder = ("BEGIN;\nSELECT 1 FROM rss.artifact_generation WHERE artifact_generation_id = '%s' FOR UPDATE;\nSELECT pg_sleep(1.5);\n"
              "SELECT set_config('rss.writer_ctx','controlled',true);\n"
              "INSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state, reason_code) VALUES ('%s', '\\x%s', 3, 'FINALIZED', 'INVALIDATED', 'R67_INVALIDATED');\n"
              "UPDATE rss.artifact_generation SET generation_state = 'INVALIDATED' WHERE artifact_generation_id = '%s';\nCOMMIT;" % (par['gen'], par['gen'], par['key'], par['gen']))
    bk = {}
    a = threading.Thread(target=session, args=('r67_p_a', holder, bk, 'a'))
    b_ = threading.Thread(target=session, args=('r67_p_b', "SET ROLE rss_publication;\nBEGIN;\n%s\nCOMMIT;" % ("SELECT row_to_json(r) FROM rss.finalize_generation('%s'::uuid, 1) r;" % g), bk, 'b'))
    a.start(); time.sleep(0.6); b_.start(); wait, waited = lock_wait_observed('r67_p_b'); a.join(); b_.join()
    check('F3-X-04', wait != '' and bk['a']['rc'] == 0 and result_is(bk['b']['payload'], 'REJECTED_PARENT_NOT_FINALIZED')
          and q("SELECT generation_state FROM rss.artifact_generation WHERE artifact_generation_id = '%s'" % g) == 'DRAFT',
          'parent invalidated by a concurrent session: F3 waited on the parent lock and refused REJECTED_PARENT_NOT_FINALIZED; no FINALIZED child over a non-FINALIZED parent')


# ---------------------------------------------------------------- F3
def f3_cases():
    print('== F3 ==')
    b = snap()
    rc, out, err = psql("BEGIN;\nINSERT INTO rss.restore_barrier (external_checkpoint_ref, external_selection_ref) VALUES ('r67-ck','r67-sel');\nSET ROLE rss_publication;\nSELECT row_to_json(r) FROM rss.finalize_generation(NULL, NULL) r;\nRESET ROLE;\nROLLBACK;")
    check('F3-P-01', rc == 0 and result_is(parse_payload(out), 'REJECTED_RESTORE_BARRIER'), 'barrier open: P0 result before anything else')
    rc, p, err = f3(None, 1)
    noop('F3-R-01a', 'NULL generation id -> REJECTED_NO_SUCH_ATTEMPT (O-7)', b, rc, p, 'REJECTED_NO_SUCH_ATTEMPT')
    rc, p, err = f3(str(uuid.uuid4()), 1)
    noop('F3-R-01b', 'unknown generation id -> REJECTED_NO_SUCH_ATTEMPT (O-7)', b, rc, p, 'REJECTED_NO_SUCH_ATTEMPT')
    key, att = mk(); rc, p, err = f2(att, 1); g = p['artifact_generation_id']; b = snap()
    rc, p, err = f3(g, 2)
    noop('F3-R-02a', 'wrong fence -> STALE_FENCE', b, rc, p, 'STALE_FENCE')
    rc, p, err = f3(g, None)
    noop('F3-R-02b', 'NULL fence -> STALE_FENCE', b, rc, p, 'STALE_FENCE')
    f4(att, 1, 'ABORTED', 'EXECUTION_ABORTED'); b = snap()
    rc, p, err = f3(g, 1)
    noop('F3-R-03', 'attempt no longer RUNNING, generation not FINALIZED -> REJECTED_ATTEMPT_NOT_RUNNING', b, rc, p, 'REJECTED_ATTEMPT_NOT_RUNNING')
    key, att = mk(); rc, p, err = f2(att, 1); g = p['artifact_generation_id']
    f5 = "SELECT row_to_json(r) FROM rss.open_conflict('\\x%s'::rss.digest_bytes, 'IDENTITY_CONFLICT'::rss.reason_code, NULL::uuid, NULL::uuid, NULL::rss.opaque_ref, NULL::uuid) r;" % key
    call('rss_writer', f5); b = snap()
    rc, p, err = f3(g, 1)
    noop('F3-R-04', 'slot in hold -> REJECTED_SLOT_NOT_OPEN', b, rc, p, 'REJECTED_SLOT_NOT_OPEN')
    # F3-R-05: generation not DRAFT on injected state: a RUNNING attempt whose generation was finalized/invalidated by plain INSERTs
    for st in ('INVALIDATED', 'QUARANTINED', 'SUPERSEDED'):
        key, att = mk()
        gid = gen(att, digest_of('r05'), st, restore=(st == 'QUARANTINED')); b = snap()
        rc, p, err = f3(gid, 1)
        noop('F3-R-05_' + st, 'generation %s with a RUNNING attempt (injected state) -> REJECTED_GENERATION_NOT_DRAFT' % st, b, rc, p, 'REJECTED_GENERATION_NOT_DRAFT')
    key, att = mk(); gid = gen(att, digest_of('r05f'), 'FINALIZED'); b = snap()
    rc, p, err = f3(gid, 1)
    noop('F3-R-05_FINALIZED', 'FINALIZED generation with a non-SUCCEEDED attempt (injected) -> REJECTED_GENERATION_NOT_DRAFT', b, rc, p, 'REJECTED_GENERATION_NOT_DRAFT')
    # F3-R-06: parent no longer FINALIZED (parent invalidated after F2)
    par = new_parent(True)
    key, att = mk(parents=[par]); rc, p, err = f2(att, 1, parents=(par['gen'],)); g = p['artifact_generation_id']
    q("BEGIN;\nSELECT set_config('rss.writer_ctx','controlled',true);\nINSERT INTO rss.artifact_generation_transition (artifact_generation_id, artifact_key, transition_seq, from_state, to_state, reason_code) VALUES ('%s', '\\x%s', 3, 'FINALIZED', 'INVALIDATED', 'R67_INVALIDATED');\nUPDATE rss.artifact_generation SET generation_state = 'INVALIDATED' WHERE artifact_generation_id = '%s';\nCOMMIT;" % (par['gen'], par['key'], par['gen']))
    b = snap()
    rc, p, err = f3(g, 1)
    noop('F3-R-06a', 'parent no longer FINALIZED -> REJECTED_PARENT_NOT_FINALIZED', b, rc, p, 'REJECTED_PARENT_NOT_FINALIZED')
    # F3-R-07: PARTIAL and COMPOSED with MISMATCH/UNRESOLVED: the CHECK never raises
    for nm, cls, kw in (('PARTIAL', 'PARTIAL', {}), ('MISMATCH', 'COMPOSED', dict(seam_ver='1.0.0', seam_res='MISMATCH')), ('UNRESOLVED', 'COMPOSED', dict(seam_ver='1.0.0', seam_res='UNRESOLVED'))):
        key, att = mk(kind='ohlcv.bars.inc', inc=True)
        rc, p, err = f2(att, 1, cls=cls, **kw); g = p['artifact_generation_id']; b = snap()
        rc, p, err = f3(g, 1)
        noop('F3-R-07_' + nm, '%s -> REJECTED_INCOMPLETE_ARTIFACT, the table CHECK never raises' % nm, b, rc, p, 'REJECTED_INCOMPLETE_ARTIFACT')
    key, att = mk(kind='ohlcv.bars.inc', inc=True)
    rc, p, err = f2(att, 1, cls='COMPOSED', seam_ver='1.0.0', seam_res='RECONCILED'); g = p['artifact_generation_id']
    rc, p, err = f3(g, 1)
    check('F3-S-03', rc == 0 and result_is(p, 'FINALIZED', attempt=att, gen=g, fence=1), 'COMPOSED / RECONCILED finalizes')
    # defensive branches on injected state
    key, a0 = mk(att_state='ABORTED'); d = digest_of('def')
    fin = gen(a0, d, 'FINALIZED')
    att = next_attempt(key, 'RUNNING', 2)
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % key)
    cand = gen(att, d, 'DRAFT'); b = snap()
    rc, p, err = f3(cand, 2)
    check('F3-D-01', rc == 0 and result_is(p, 'REUSED_FINALIZED', attempt=att, gen=fin) and snap() == b and att_state(att) == 'RUNNING/true', 'injected state: an equal-digest FINALIZED generation exists -> REUSED_FINALIZED, candidate DRAFT and attempt RUNNING unchanged, no write')
    key, a0 = mk(att_state='ABORTED'); fin = gen(a0, digest_of('def2'), 'FINALIZED')
    att = next_attempt(key, 'RUNNING', 2)
    q("SELECT set_config('rss.writer_ctx','controlled',false); UPDATE rss.artifact_publication_slot SET current_fence = 2 WHERE artifact_key = '\\x%s'" % key)
    cand = gen(att, digest_of('def3'), 'DRAFT')
    rc, p, err = f3(cand, 2)
    inc = incidents(key)
    check('F3-D-02', rc == 0 and result_is(p, 'CONFLICT_HOLD', attempt=att, gen=cand, incident=True) and len(inc) == 1 and inc[0]['observed_generation_id'] == cand and inc[0]['reference_generation_id'] == fin
          and slot_state(key) == 'CONFLICT_HOLD/2' and att_state(att) == 'ABORTED/false' and gtrans(cand) == '1:~>DRAFT', 'injected state: a different-digest FINALIZED generation exists -> CONFLICT_HOLD with the F5 effects, candidate stays DRAFT')
    # F3-D-03: injected second FINALIZED: the one-finalized index would raise; the tree never reaches it because F is found first. Not constructible.
    not_exercised('F3-D-03', 'the one-FINALIZED unique index race (23505) cannot be reached: F3 finds the existing FINALIZED generation first and returns REUSED_FINALIZED or CONFLICT_HOLD',
                  'F3-D-01 and F3-D-02 show the decision tree does not reach the index; index existence is checked in the catalog test below')
    check('F3-D-03i', q("SELECT count(*) FROM pg_indexes WHERE schemaname='rss' AND indexname='artifact_generation_one_finalized_ux'") == '1', 'the one-FINALIZED partial unique index exists')
    # F3-I-01 class 23: a parent-row set that disagrees with declared_parent_count, built by plain INSERT (the composite FKs are satisfied by a real slot parent row)
    par = new_parent(True)
    key, att = mk(parents=[par])
    g = gen(att, digest_of('i01'), 'DRAFT')   # declared_parent_count 0 but the slot has 1 parent; build the extra artifact_parent row
    q("INSERT INTO rss.artifact_parent (child_generation_id, artifact_key, parent_ordinal, parent_role, parent_generation_id, parent_artifact_key, parent_content_digest) VALUES ('%s', '\\x%s', 1, 'role1', '%s', '\\x%s', '\\x%s')" % (g, key, par['gen'], par['key'], par['digest']))
    b = snap()
    rc, p, err = f3(g, 1)
    check('F3-I-01', rc != 0 and snap() == b, 'parent-row set disagrees with declared_parent_count: class-23 integrity error, rolled back', err, '23000')


# ---------------------------------------------------------------- F1-F3 slice
def f1_slice():
    print('== combined F1 -> F4 -> F2 -> F3 slice, F1 unchanged ==')
    req = ('r67-slice-%s' % RUN).encode()
    key = hashlib.sha256(req).hexdigest()
    rq = str(uuid.uuid4())
    q("BEGIN;\nINSERT INTO rss.research_execution_attempt (research_attempt_id, cycle_id, purpose, protocol_identity, code_identity, environment_identity) "
      "VALUES ('%s', (SELECT cycle_id FROM rss.research_execution_attempt WHERE research_attempt_id = r56t.ensure_base()), 'DISCOVERY_DIAGNOSTIC', 'r67-proto', 'r67-code', 'r67-env');\n"
      "INSERT INTO rss.research_attempt_transition (research_attempt_id, transition_seq, from_state, to_state) VALUES ('%s', 1, NULL, 'CREATED');\nCOMMIT;" % (rq, rq))
    f1 = ("SELECT row_to_json(r) FROM rss.reserve_artifact_attempt('r67-ik-%s'::rss.opaque_ref, '\\x%s'::rss.digest_bytes, '\\x%s'::bytea, 'r67-canon'::rss.opaque_ref, 'v1'::rss.version_label, "
          "'ohlcv.bars'::rss.opaque_ref, '1.0.0'::rss.version_label, NULL::rss.opaque_ref, NULL::rss.digest_bytes, '[]'::jsonb, '%s'::uuid) r;" % (RUN, key, req.hex(), rq))
    rc, p, err = call('rss_writer', f1)
    check('SL01', rc == 0 and p and p['result_code'] == 'RESERVED' and p['fence_token'] == 1, 'F1 reserves an attempt on an ohlcv.bars kind row written by the controlled writer: ' + str(p and p['result_code']), err)
    if not p or p['result_code'] != 'RESERVED':
        return
    att = p['artifact_attempt_id']
    rc, p4, err = f4(att, 1, 'RUNNING')
    check('SL02', rc == 0 and p4['result_code'] == 'TRANSITION_APPLIED', 'F4 CREATED -> RUNNING')
    d = digest_of('slice')
    rc, p2, err = f2(att, 1, digest=d)
    g = p2['artifact_generation_id'] if p2 else None
    check('SL03', rc == 0 and result_is(p2, 'REGISTERED', attempt=att, gen=True, fence=1), 'F2 registers the generation')
    rc, p3, err = f3(g, 1)
    check('SL04', rc == 0 and result_is(p3, 'FINALIZED', attempt=att, gen=g, fence=1), 'F3 finalizes the generation')
    rc, r1, err = call('rss_writer', f1.replace("'r67-ik-%s'" % RUN, "'r67-ik2-%s'" % RUN))
    check('SL05', rc == 0 and r1 and r1['result_code'] == 'REUSED_FINALIZED' and r1['artifact_generation_id'] == g, 'F1 with the same request now returns REUSED_FINALIZED with the generation id: ' + str(r1 and r1['result_code']), err)
    rc, r2, err = call('rss_writer', f1)
    check('SL06', rc == 0 and r2 and r2['artifact_generation_id'] == g, 'F1 replay of the first idempotency key returns the finalized generation id: ' + str(r2 and r2['result_code']), err)
    check('SL07', q("SELECT count(*) FROM rss.artifact_generation WHERE artifact_key='\\x%s' AND generation_state='FINALIZED'" % key) == '1', 'exactly one FINALIZED generation for the slot')


def session(app, sql, bucket, key):
    t0 = time.time()
    rc, out, err = psql(sql, app=app, timeout=120)
    bucket[key] = dict(rc=rc, out=out, err=err, t0=t0, t1=time.time(), payload=parse_payload(out))


def lock_wait_observed(app, timeout=8.0):
    t0 = time.time()
    while time.time() - t0 < timeout:
        out = q("SELECT wait_event_type||':'||wait_event FROM pg_stat_activity WHERE application_name='%s' AND wait_event_type='Lock' LIMIT 1" % app)
        if out:
            return out, time.time() - t0
        time.sleep(0.05)
    return '', time.time() - t0


def main():
    rc, out, err = psql('SELECT version();')
    print('server:', out)
    print('L2 digest from the committed file:', FILE_DIGEST)
    register_kinds()
    for fn in (catalog, kind_writer, f2_refusals, f2_recovery, f2_success_and_conflict, f2_faults_and_x, f3_cases, f2_concurrency, f1_slice):
        fn()
    passed = [r for r in RESULTS if r['status'] == 'PASS']
    failed = [r for r in RESULTS if r['status'] == 'FAIL']
    skipped = [r for r in RESULTS if r['status'] == 'NOT EXERCISED']
    print('== summary: %d entries, %d passed, %d failed, %d not exercised ==' % (len(RESULTS), len(passed), len(failed), len(skipped)))
    for r in failed:
        print('FAILED:', json.dumps(r))
    out_path = os.environ.get('R67_OUT')
    if out_path:
        if os.path.exists(out_path):
            sys.exit('results file exists')
        with open(out_path, 'w') as f:
            json.dump(dict(run=RUN, results=RESULTS, passed=len(passed), failed=len(failed), not_exercised=len(skipped)), f, indent=1)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
