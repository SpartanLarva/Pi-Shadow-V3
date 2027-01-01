"""R68 stress probe (Lab evidence helper, synthetic data only). Repeats the R63 Y09 scenario (six simultaneous F1 callers, one new request, each with a
distinct idempotency key) and applies exactly the Y09 success predicate of sql/r63_f1_pg_lab_harness.py to every repetition.
Two modes: 'plain' (the Y09 start pattern: six threads started together) and 'gated' (deliberate contention: all six sessions block on a shared advisory
lock held by a controller session and are released together, so that all six reach F1 at the same moment).
It changes no F1 behavior and no existing harness. One JSON line per repetition is printed; the exit status is 1 when any repetition fails.
Env: R63_PG_SOCKDIR, R63_PG_PORT, R63_PG_DB (as for the R63 harness), PGUSER. Optional: R68_REPS (default 25), R68_MODES (default 'plain,gated').
"""
import json
import os
import re
import subprocess
import sys
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r63_f1_pg_lab_harness as h  # noqa: E402

GATE_KEY = 680068
REPS = int(os.environ.get('R68_REPS', '25'))
MODES = os.environ.get('R68_MODES', 'plain,gated').split(',')


def outcome(r):
    if r['rc'] == 0 and r['payload']:
        return r['payload']['result_code']
    err = r['err'] or ''
    state = h.sqlstate(err)
    cons = re.findall(r'constraint "([^"]+)"', err)
    return 'ERR_%s%s' % (state, (':' + cons[-1]) if cons else '') if r['rc'] else 'NO_PAYLOAD'


def run_rep(mode, n):
    req = h.new_req('s68')
    bk = {}
    gate = None
    pre = ''
    if mode == 'gated':
        env = dict(h.BASE_ENV, PGAPPNAME='r68_gate')
        gate = subprocess.Popen(['psql', '-X', '-q', '-At', '-v', 'ON_ERROR_STOP=1', '-f', '-'], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, text=True, env=env)
        gate.stdin.write('SELECT pg_advisory_lock(%d);\n' % GATE_KEY)
        gate.stdin.flush()
        time.sleep(0.3)
        pre = 'SELECT pg_advisory_lock_shared(%d);\n' % GATE_KEY
    ths = [threading.Thread(target=h.session, args=('r68_s_%d' % i, pre + h.txn('rss_writer', h.f1_sql(req, h.idem('s68'), h.new_requester()), 'COMMIT', sleep=0.3), bk, i))
           for i in range(6)]
    [t.start() for t in ths]
    if gate is not None:
        deadline = time.time() + 30
        while time.time() < deadline:
            waiting = h.q("SELECT count(*) FROM pg_stat_activity WHERE application_name LIKE 'r68_s_%' AND wait_event_type = 'Lock' AND wait_event = 'advisory'")
            if waiting == '6':
                break
            time.sleep(0.05)
        gate.stdin.write('SELECT pg_advisory_unlock(%d);\n' % GATE_KEY)
        gate.stdin.close()
        gate.wait(timeout=30)
    [t.join() for t in ths]
    outs = sorted(outcome(bk[i]) for i in range(6))
    codes = sorted(bk[i]['payload']['result_code'] for i in range(6) if bk[i]['payload'])
    ids = {bk[i]['payload']['artifact_attempt_id'] for i in range(6) if bk[i]['payload']}
    atts = h.attempts(req['key'])
    slot = h.slot_row(req['key'])
    ok = (all(bk[i]['rc'] == 0 for i in range(6)) and codes == sorted(['RESERVED'] + ['ATTACHED_TO_ACTIVE'] * 5) and len(ids) == 1 and len(atts) == 1
          and slot is not None and slot['current_fence'] == 1)
    idem_rows = int(h.q("SELECT count(*) FROM rss.idempotency_record WHERE artifact_key = '\\x%s'" % req['key']))
    return dict(mode=mode, rep=n, y09_predicate='PASS' if ok else 'FAIL', outcomes=outs, attempts=len(atts), slots=1 if slot else 0,
                fence=slot['current_fence'] if slot else None, idempotency_rows=idem_rows)


def main():
    h.seed_kinds()
    bad = 0
    total = 0
    for mode in MODES:
        for n in range(1, REPS + 1):
            r = run_rep(mode, n)
            total += 1
            bad += r['y09_predicate'] != 'PASS'
            print(json.dumps(r, sort_keys=True), flush=True)
    print(json.dumps(dict(summary=True, repetitions=total, failed=bad, passed=total - bad), sort_keys=True))
    sys.exit(1 if bad else 0)


main()
