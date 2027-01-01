"""V3-RESEARCH-ARCH-001-R70 synthetic Lab verification: the corrected OHLCV L2 definition 1.0.2 (format pair kept out of the hashed semantic value) is
registered as a NEW immutable kind-contract row next to the historical 1.0.0 and 1.0.1 rows, which stay unchanged; F2 accepts each matching format pair
and refuses every crossed pair.

Standalone; reuses the R67 harness helpers (imported by path; its main() is not run). Drives psql against an ALREADY RUNNING, already prepared V3 test
database (non-production, synthetic data only). Kind rows are written only through rss.register_kind_contract as rss_kind_registrar; F2 is called as
rss_publication. No function source, grant or schema object is changed. Environment: the R67_* variables of the R67 harness (R67_PG_SOCKDIR, R67_PG_PORT,
R67_PG_DB, R67_REPO required; R67_OUT optional results path, must not exist). The R63 and R67 harnesses must have run in the same database first."""
import hashlib
import importlib.util
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location('r67h', os.path.join(HERE, 'r67_f1_f3_pg_lab_harness.py'))
h = importlib.util.module_from_spec(spec)
spec.loader.exec_module(h)

L2 = os.path.join(h.ENV['R67_REPO'], 'data_contract', 'l2')
FILES = {'1.0.0': 'ohlcv_bars.l2', '1.0.1': 'ohlcv_bars.1.0.1.l2', '1.0.2': 'ohlcv_bars.1.0.2.l2'}
DIG = {}
for v, stem in FILES.items():
    with open(os.path.join(L2, stem + '.sha256')) as f:
        DIG[v] = f.read().split()[0]
    with open(os.path.join(L2, stem + '.canonical.json'), 'rb') as f:
        assert hashlib.sha256(f.read()).hexdigest() == DIG[v], 'committed canonical bytes do not match the committed digest file for ' + v
FID = 'ohlcv.bars.records'
KIND = 'ohlcv.bars'
ROWSQL = ("SELECT coalesce(string_agg(k.contract_version || '|' || encode(k.definition_digest,'hex') || '|' || k.format_contract_id || '|' || k.format_contract_version || '|' || "
          "k.canonicalization || '|' || k.recorded_at::text || '|' || md5(k::text), E'\\n' ORDER BY k.contract_version), '') FROM rss.artifact_kind_contract k WHERE k.artifact_kind_id = '%s' AND k.contract_version = '%s'")


def row(ver):
    return h.q(ROWSQL % (KIND, ver))


def reg(ver, fver, digest, canon='L2-CANON-1', fid=FID):
    return ("SELECT row_to_json(r) FROM rss.register_kind_contract('%s'::rss.opaque_ref, '%s'::rss.version_label, false, false, NULL, NULL, NULL, 'SPEC_NOT_APPLICABLE', false, "
            "'%s'::rss.opaque_ref, '%s'::rss.version_label, '\\x%s'::rss.digest_bytes, '%s'::rss.opaque_ref) r;" % (KIND, ver, fid, fver, digest, canon))


def mk(kver):
    out = h.q("""SELECT r67t.slot('%s', '%s', false) AS k \\gset
SELECT r59t.attempt(:'k'::bytea, 'RUNNING', 1) AS a \\gset
SELECT encode(:'k'::bytea, 'hex') || ' ' || :'a';""" % (KIND, kver))
    return out.split()


def main():
    for v in FILES:
        print('L2 %s digest (committed file): %s' % (v, DIG[v]))
    h.check('P00', len(set(DIG.values())) == 3, 'the three committed digests are pairwise different')
    h.register_kinds()  # the 1.0.0 rows exactly as in R67 (REGISTERED, or REPLAYED on an existing row)
    rc, p, err = h.call('rss_kind_registrar', reg('1.0.1', '1.0.1', DIG['1.0.1']))
    h.check('H01', rc == 0 and (h.result_is(p, 'REGISTERED') or h.result_is(p, 'REPLAYED')), 'historical 1.0.1 row (R69 content) registered in this fresh database through the writer')
    before = {'1.0.0': row('1.0.0'), '1.0.1': row('1.0.1')}
    h.check('N00', before['1.0.0'].startswith('1.0.0|%s|%s|1.0.0|L2-CANON-1|' % (DIG['1.0.0'], FID)), 'before: the 1.0.0 row carries the 1.0.0 digest and pair')
    h.check('N01', before['1.0.1'].startswith('1.0.1|%s|%s|1.0.1|L2-CANON-1|' % (DIG['1.0.1'], FID)), 'before: the 1.0.1 row carries the 1.0.1 digest and pair')
    h.check('N02', row('1.0.2') == '', 'before: no 1.0.2 row exists')

    rc, p, err = h.call('rss_kind_registrar', reg('1.0.2', '1.0.2', DIG['1.0.2']))
    h.check('N03', rc == 0 and h.result_is(p, 'REGISTERED'), 'new logical version 1.0.2 with format pair 1.0.2 and the 1.0.2 digest: REGISTERED')
    after102 = row('1.0.2')
    h.check('N04', after102.startswith('1.0.2|%s|%s|1.0.2|L2-CANON-1|' % (DIG['1.0.2'], FID)), 'persisted 1.0.2 row carries the committed 1.0.2 digest, the pair and L2-CANON-1')
    h.check('N05', row('1.0.0') == before['1.0.0'] and row('1.0.1') == before['1.0.1'], 'the 1.0.0 and 1.0.1 rows are byte-for-byte unchanged (every column text and recorded_at)')

    snap_b = h.snap()
    rc, p, err = h.call('rss_kind_registrar', reg('1.0.2', '1.0.2', DIG['1.0.2']))
    h.check('N06', rc == 0 and h.result_is(p, 'REPLAYED') and h.snap() == snap_b and row('1.0.2') == after102, 'identical repeat: REPLAYED, no write')
    for nm, ver, fver, dig in (('N07a', '1.0.2', '1.0.1', DIG['1.0.2']), ('N07b', '1.0.2', '1.0.2', DIG['1.0.1']), ('N07c', '1.0.1', '1.0.2', DIG['1.0.2']), ('N07d', '1.0.0', '1.0.2', DIG['1.0.2'])):
        rc, p, err = h.call('rss_kind_registrar', reg(ver, fver, dig))
        h.check(nm, rc == 0 and h.result_is(p, 'REJECTED_KIND_CONTRACT_EXISTS') and row('1.0.2') == after102 and row('1.0.0') == before['1.0.0'] and row('1.0.1') == before['1.0.1'],
                'same key, different content (key %s, pair %s): refused, all rows unchanged' % (ver, fver))
    for nm, ver in (('N08a', '1.0.0'), ('N08b', '1.0.1'), ('N08c', '1.0.2')):
        rc, out, err = h.psql("UPDATE rss.artifact_kind_contract SET definition_digest = '\\x%s' WHERE artifact_kind_id='%s' AND contract_version='%s'" % (DIG['1.0.2'] if ver != '1.0.2' else DIG['1.0.0'], KIND, ver))
        h.check(nm, rc != 0 and row(ver) == (before.get(ver) or after102), 'even the superuser cannot UPDATE the immutable %s row' % ver, err, '23000')
        rc, out, err = h.psql("DELETE FROM rss.artifact_kind_contract WHERE artifact_kind_id='%s' AND contract_version='%s'" % (KIND, ver))
        h.check(nm.replace('N08', 'N09'), rc != 0 and row(ver) == (before.get(ver) or after102), 'even the superuser cannot DELETE the immutable %s row' % ver, err, '23000')

    # F2: each version's slot accepts only its own pair; every crossed pair is refused with the existing result code
    for kver in FILES:
        key, att = mk(kver); b = h.snap()
        for other in FILES:
            if other != kver:
                rc, p, err = h.f2(att, 1, fid=FID, fver=other)
                h.noop('F2-%s-x%s' % (kver, other), 'slot of kind %s, crossed pair %s supplied -> REJECTED_FORMAT_CONTRACT' % (kver, other), b, rc, p, 'REJECTED_FORMAT_CONTRACT')
        rc, p, err = h.f2(att, 1, fid='ohlcv.bars.other', fver=kver)
        h.noop('F2-%s-xid' % kver, 'slot of kind %s, wrong format id -> REJECTED_FORMAT_CONTRACT' % kver, b, rc, p, 'REJECTED_FORMAT_CONTRACT')
        rc, p, err = h.f2(att, 1, fid=FID, fver=kver)
        h.check('F2-%s-ok' % kver, rc == 0 and h.result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1), 'slot of kind %s, matching pair %s: REGISTERED' % (kver, kver))
    h.check('N10', row('1.0.0') == before['1.0.0'] and row('1.0.1') == before['1.0.1'] and row('1.0.2') == after102, 'after F2 use: all three rows unchanged')
    h.check('N11', h.q("SELECT count(*) FROM rss.artifact_kind_contract WHERE artifact_kind_id = '%s'" % KIND) == '3', 'exactly three rows exist for the kind (1.0.0, 1.0.1, 1.0.2)')
    rc, out, err = h.psql("SET ROLE rss_kind_registrar;\nUPDATE rss.artifact_kind_contract SET may_be_outcome_evidence = true;")
    h.check('S10r', rc != 0, 'the registrar still has no direct table DML', err, '42501')

    for v in ('1.0.0', '1.0.1'):
        print('BEFORE_%s:' % v, before[v])
    print('AFTER_1.0.2 :', after102)
    passed = [r for r in h.RESULTS if r['status'] == 'PASS']
    failed = [r for r in h.RESULTS if r['status'] == 'FAIL']
    print('== summary: %d entries, %d passed, %d failed ==' % (len(h.RESULTS), len(passed), len(failed)))
    for r in failed:
        print('FAILED:', json.dumps(r))
    out_path = os.environ.get('R67_OUT')
    if out_path:
        if os.path.exists(out_path):
            sys.exit('results file exists')
        with open(out_path, 'w') as f:
            json.dump(dict(run=h.RUN, before=before, after_102=after102, results=h.RESULTS, passed=len(passed), failed=len(failed)), f, indent=1)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
