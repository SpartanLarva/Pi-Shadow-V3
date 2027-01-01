"""V3-RESEARCH-ARCH-001-R69 synthetic Lab verification: the corrected OHLCV L2 definition 1.0.1 is registered as a NEW immutable kind-contract row and
F2 accepts its format pair, while the 1.0.0 row stays byte-for-byte unchanged.

Standalone; reuses the R67 harness helpers (imported by path, its main() is not run). Drives psql against an ALREADY RUNNING, already prepared V3 test
database (non-production, synthetic data only). Kind rows are written only through rss.register_kind_contract as rss_kind_registrar; F2 is called as
rss_publication. No function source, grant or schema object is changed. Environment: the R67_* variables of the R67 harness (R67_PG_SOCKDIR, R67_PG_PORT,
R67_PG_DB, R67_REPO required; R67_OUT optional results path, must not exist). The R63 harness must have run in the same database first (as in R67)."""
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
with open(os.path.join(L2, 'ohlcv_bars.1.0.1.l2.sha256')) as _f:
    D101 = _f.read().split()[0]
with open(os.path.join(L2, 'ohlcv_bars.1.0.1.l2.canonical.json'), 'rb') as _f:
    CANON101 = _f.read()
D100 = h.FILE_DIGEST
KIND = 'ohlcv.bars'
ROWSQL = ("SELECT coalesce(string_agg(k.contract_version || '|' || encode(k.definition_digest,'hex') || '|' || k.format_contract_id || '|' || k.format_contract_version || '|' || "
          "k.canonicalization || '|' || k.recorded_at::text || '|' || md5(k::text), E'\\n' ORDER BY k.contract_version), '') FROM rss.artifact_kind_contract k WHERE k.artifact_kind_id = '%s' AND k.contract_version = '%s'")


def row(ver):
    return h.q(ROWSQL % (KIND, ver))


def reg(ver, fver, digest, canon='L2-CANON-1', fid='ohlcv.bars.records'):
    return ("SELECT row_to_json(r) FROM rss.register_kind_contract('%s'::rss.opaque_ref, '%s'::rss.version_label, false, false, NULL, NULL, NULL, 'SPEC_NOT_APPLICABLE', false, "
            "'%s'::rss.opaque_ref, '%s'::rss.version_label, '\\x%s'::rss.digest_bytes, '%s'::rss.opaque_ref) r;" % (KIND, ver, fid, fver, digest, canon))


def mk(kver):
    out = h.q("""SELECT r67t.slot('%s', '%s', false) AS k \\gset
SELECT r59t.attempt(:'k'::bytea, 'RUNNING', 1) AS a \\gset
SELECT encode(:'k'::bytea, 'hex') || ' ' || :'a';""" % (KIND, kver))
    return out.split()


def main():
    print('L2 1.0.0 digest (committed file):', D100)
    print('L2 1.0.1 digest (committed file):', D101)
    h.check('P00', hashlib.sha256(CANON101).hexdigest() == D101, 'committed 1.0.1 canonical bytes hash to the committed 1.0.1 digest file')
    h.register_kinds()  # the 1.0.0 rows exactly as in R67 (REGISTERED, or REPLAYED on an existing row)
    before100 = row('1.0.0')
    h.check('N00', before100.startswith('1.0.0|%s|ohlcv.bars.records|1.0.0|L2-CANON-1|' % D100), 'before: the 1.0.0 row carries the 1.0.0 digest and pair')
    h.check('N01', row('1.0.1') == '', 'before: no 1.0.1 row exists')
    allb = h.snap()

    rc, p, err = h.call('rss_kind_registrar', reg('1.0.1', '1.0.1', D101))
    h.check('N02', rc == 0 and h.result_is(p, 'REGISTERED'), 'new logical version 1.0.1 with format pair 1.0.1: REGISTERED')
    after101 = row('1.0.1')
    h.check('N03', after101.startswith('1.0.1|%s|ohlcv.bars.records|1.0.1|L2-CANON-1|' % D101), 'persisted 1.0.1 row carries the committed 1.0.1 digest, the pair and L2-CANON-1')
    h.check('N04', D101 != D100, 'the 1.0.1 digest differs from the 1.0.0 digest')
    h.check('N05', row('1.0.0') == before100, 'the 1.0.0 row is byte-for-byte unchanged (every column text and recorded_at)')

    snap_b = h.snap()
    rc, p, err = h.call('rss_kind_registrar', reg('1.0.1', '1.0.1', D101))
    h.check('N06', rc == 0 and h.result_is(p, 'REPLAYED') and h.snap() == snap_b and row('1.0.1') == after101, 'identical repeat: REPLAYED, no write')
    rc, p, err = h.call('rss_kind_registrar', reg('1.0.1', '1.0.0', D100))
    h.check('N07', rc == 0 and h.result_is(p, 'REJECTED_KIND_CONTRACT_EXISTS') and row('1.0.1') == after101, 'same key, different content: refused, 1.0.1 row unchanged')
    rc, p, err = h.call('rss_kind_registrar', reg('1.0.0', '1.0.1', D101))
    h.check('N08', rc == 0 and h.result_is(p, 'REJECTED_KIND_CONTRACT_EXISTS') and row('1.0.0') == before100, 'writing 1.0.1 content under the 1.0.0 key: refused, 1.0.0 row unchanged')
    for nm, stmt in (('N09a', "UPDATE rss.artifact_kind_contract SET definition_digest = '\\x%s' WHERE artifact_kind_id='%s' AND contract_version='1.0.0'" % (D101, KIND)),
                     ('N09b', "DELETE FROM rss.artifact_kind_contract WHERE artifact_kind_id='%s' AND contract_version='1.0.0'" % KIND),
                     ('N09c', "UPDATE rss.artifact_kind_contract SET definition_digest = '\\x%s' WHERE artifact_kind_id='%s' AND contract_version='1.0.1'" % (D100, KIND))):
        rc, out, err = h.psql(stmt)
        h.check(nm, rc != 0 and row('1.0.0') == before100 and row('1.0.1') == after101, 'even the superuser cannot change an immutable row: ' + stmt.split()[0], err, '23000')

    # F2 accepts the new pair on a slot of kind version 1.0.1 and refuses the old pair there; the 1.0.0 slot keeps the old pair.
    key, att = mk('1.0.1'); b = h.snap()
    rc, p, err = h.f2(att, 1, fid='ohlcv.bars.records', fver='1.0.0')
    h.noop('F2-101a', 'slot of kind 1.0.1, old pair 1.0.0 supplied -> REJECTED_FORMAT_CONTRACT', b, rc, p, 'REJECTED_FORMAT_CONTRACT')
    rc, p, err = h.f2(att, 1, fid='ohlcv.bars.records', fver='1.0.1')
    h.check('F2-101b', rc == 0 and h.result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1), 'slot of kind 1.0.1, pair 1.0.1 supplied: REGISTERED')
    key, att = mk('1.0.0'); b = h.snap()
    rc, p, err = h.f2(att, 1, fid='ohlcv.bars.records', fver='1.0.1')
    h.noop('F2-101c', 'slot of kind 1.0.0, new pair 1.0.1 supplied -> REJECTED_FORMAT_CONTRACT', b, rc, p, 'REJECTED_FORMAT_CONTRACT')
    rc, p, err = h.f2(att, 1, fid='ohlcv.bars.records', fver='1.0.0')
    h.check('F2-101d', rc == 0 and h.result_is(p, 'REGISTERED', attempt=att, gen=True, fence=1), 'slot of kind 1.0.0, pair 1.0.0 supplied: REGISTERED (old lineage still usable)')
    h.check('N10', row('1.0.0') == before100 and row('1.0.1') == after101, 'after F2 use: both rows unchanged')
    h.check('N11', h.q("SELECT count(*) FROM rss.artifact_kind_contract WHERE artifact_kind_id = '%s'" % KIND) == '2', 'exactly two rows exist for the kind (1.0.0, 1.0.1)')
    # no function source, grant or schema change by this harness: the S-4 boundary of R67 still holds for the registrar role
    rc, out, err = h.psql("SET ROLE rss_kind_registrar;\nUPDATE rss.artifact_kind_contract SET may_be_outcome_evidence = true;")
    h.check('S10r', rc != 0, 'the registrar still has no direct table DML', err, '42501')

    print('BEFORE_1.0.0:', before100)
    print('AFTER_1.0.1 :', after101)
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
            json.dump(dict(run=h.RUN, before_100=before100, after_101=after101, results=h.RESULTS, passed=len(passed), failed=len(failed)), f, indent=1)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
