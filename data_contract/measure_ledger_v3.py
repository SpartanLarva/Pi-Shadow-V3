"""Phase 1B step 1 measurements (concurrency, append latency, replay, crash recovery). Writes ONLY inside a temporary directory.
Run: PYTHONDONTWRITEBYTECODE=1 python3 data_contract/measure_ledger_v3.py"""
import json
import os
import statistics
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ledger_store as ls  # noqa: E402
import ledger_v3 as lv  # noqa: E402
import test_ledger_v3 as T  # noqa: E402  (helpers only)

T0 = T.T0


def month_claim(i):
    y, m = 2030 + i // 12, i % 12 + 1
    return T.claim(s='%d-%02d-01' % (y, m), e='%d-%02d-02' % (y, m))


def main():
    out = {}
    with tempfile.TemporaryDirectory(prefix='ledger_measure_', dir=os.environ.get('LEDGER_MEASURE_DIR')) as d:
        out['filesystem'] = subprocess.run(['stat', '-f', '-c', '%T', d], capture_output=True, text=True).stdout.strip()
        # 1. contention: P processes x K overlapping spent claims (R1) racing for ONE interval + disjoint registrations
        path = os.path.join(d, 'race.jsonl')
        ls.Ledger(path, create=True).close()
        P, K = 8, 25
        procs = []
        t = time.time()
        for w in range(P):
            recs = [T.reg('r%d-%d' % (w, j), [T.claim(s='2026-09-01', e='2026-10-01', src=T.lv.rc.SOURCES[(w + j) % 4])]) for j in range(K)]
            recs += [T.reg('n%d-%d' % (w, j), [month_claim(w * 20 + j)]) for j in range(20)]
            procs.append(subprocess.Popen([sys.executable, '-I', '-c', T.WORKER, HERE, json.dumps({'path': path, 'recs': recs})], stdout=subprocess.PIPE))
        res = [json.loads(p.communicate(timeout=600)[0]) for p in procs]
        dt = time.time() - t
        flat = [x for r in res for x in r]
        contested = [x for r in res for x in r[:K]]
        st, tail = ls.load_state(path)
        out['contention'] = {'processes': P, 'racing_overlapping_regs': P * K, 'winners': contested.count('ok'),
                             'conflicts': contested.count('HOLDOUT_CONFLICT'), 'other': len(contested) - contested.count('ok') - contested.count('HOLDOUT_CONFLICT'),
                             'disjoint_ok': sum(1 for r in res for x in r[K:] if x == 'ok'), 'disjoint_total': P * 20,
                             'seq': st.seq, 'tail_bytes': len(tail), 'wall_s': round(dt, 2), 'appends_per_s': round(st.seq / dt, 1)}
        lines = open(path, 'rb').read().split(b'\n')[:-1]
        prev, ok = '0' * 64, True
        for i, ln in enumerate(lines, 1):
            e = lv.parse_line(ln)
            ok &= e['seq'] == i and e['prev'] == prev
            prev = e['hash']
        out['contention']['chain_contiguous_and_valid'] = bool(ok and prev == st.head and len(lines) == st.seq)

        # 2. single-writer append latency (includes fsync)
        led = ls.Ledger(os.path.join(d, 'lat.jsonl'), create=True)
        lat = []
        for j in range(300):
            t = time.perf_counter()
            led.append(T.reg('L%d' % j, [month_claim(j)]), now=T0)
            lat.append((time.perf_counter() - t) * 1000)
        lat.sort()
        out['append_latency_ms'] = {'n': len(lat), 'p50': round(statistics.median(lat), 2), 'p95': round(lat[int(len(lat) * .95)], 2), 'max': round(lat[-1], 2)}
        led.close()

        # 3. replay / open time for a longer chain
        big = os.path.join(d, 'big.jsonl')
        led = ls.Ledger(big, create=True)
        for j in range(1000):
            led.append(T.reg('B%d' % j, [month_claim(j)] if j < 240 else [T.claim(s='%d-01-01' % (2100 + j), e='%d-01-02' % (2100 + j))]), now=T0)
        led.close()
        t = time.perf_counter()
        ls.Ledger(big).close()
        out['open_replay'] = {'records': 1000, 'bytes': os.path.getsize(big), 'seconds': round(time.perf_counter() - t, 3)}

        # 4. crash recovery: cut the last frame at EVERY byte offset; state must equal the previous head, never a partial record
        small = os.path.join(d, 'small.jsonl')
        led = ls.Ledger(small, create=True)
        for j in range(40):
            led.append(T.reg('S%d' % j, [month_claim(j)]), now=T0)
        led.close()
        full = open(small, 'rb').read()
        last = len(full.split(b'\n')[-2]) + 1
        base = len(full) - last
        prev_head = lv.parse_line(full.split(b'\n')[-3])['hash']
        bad = 0
        t = time.perf_counter()
        for cut in range(1, last):
            p = os.path.join(d, 'cut.jsonl')
            open(p, 'wb').write(full[:base + cut])
            l2 = ls.Ledger(p)
            if l2.identity() != (39, prev_head) or open(p, 'rb').read() != full[:base] or len(l2.quarantined) != 1:
                bad += 1
            l2.close()
        out['crash_recovery'] = {'cut_offsets_tested': last - 1, 'wrong_state': bad, 'seconds': round(time.perf_counter() - t, 2)}
    # 5. append/replay size invariant: largest accepted record vs the formal maximum
    lo, hi = 1, 16 * 4 * 2000
    full_bytes = len(lv.sj.canonical(lv.make_envelope(1, '0' * 64, lv.fmt_ts(T0), T._big_reg(hi)))) + 1
    while lo < hi - 1:
        mid = (lo + hi) // 2
        lo, hi = (mid, hi) if T._fits(mid) else (lo, mid)
    best = len(lv.encode_line(lv.make_envelope(1, '0' * 64, lv.fmt_ts(T0), T._big_reg(lo))))
    out['record_size'] = {'limit_bytes': lv.MAX_LINE_BYTES, 'formal_maximum_registration_bytes': full_bytes,
                          'largest_accepted_symbols_total': lo, 'largest_accepted_line_bytes': best, 'one_more_symbol_fits': T._fits(lo + 1)}
    print(json.dumps(out, indent=2))


if __name__ == '__main__':
    main()
