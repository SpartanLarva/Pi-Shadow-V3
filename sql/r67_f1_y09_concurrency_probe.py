"""R67 probe (Lab evidence helper, synthetic data only): repeats the R63 Y09 scenario (six simultaneous F1 callers, one request) and prints each caller's
result code or psql failure class, for both a short and a long in-transaction hold. It changes no F1 behavior and no existing harness.
Env: R63_PG_SOCKDIR, R63_PG_PORT, R63_PG_DB (as for the R63 harness), PGUSER."""
import os
import sys
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r63_f1_pg_lab_harness as h  # noqa: E402

h.seed_kinds()
for sleep in (0.3, 0.3, 0.3, 0.3, 0.3, 1.5, 1.5, 1.5):
    req = h.new_req('p9')
    bk = {}
    ths = [threading.Thread(target=h.session, args=('r67_probe_%d' % n, h.txn('rss_writer', h.f1_sql(req, h.idem('p9'), h.new_requester()), 'COMMIT', sleep=sleep), bk, n))
           for n in range(6)]
    [t.start() for t in ths]
    [t.join() for t in ths]
    failed = sorted({(bk[n]['err'] or '').split('\n')[0][:160] for n in range(6) if bk[n]['rc']})
    codes = sorted((bk[n]['payload'] or {}).get('result_code', 'PSQL_RC_%s' % bk[n]['rc']) for n in range(6))
    print('hold=%ss codes=%s attempts_for_key=%d' % (sleep, codes, len(h.attempts(req['key']))))
    for f in failed:
        print('   psql error: ' + f)
