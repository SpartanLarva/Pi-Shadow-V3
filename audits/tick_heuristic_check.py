#!/usr/bin/env python3
"""tick_heuristic_check.py (read-only). Validates the derived-tick heuristic against the 2026-12-05 exchangeInfo snapshot.
(a) share of TRADING USDT perpetual tickSize values of the form {1,2,5}x10^k.
(b) derived tick from 5m OHLC (2026-11-15..2026-11-30, past-only window) vs snapshot tickSize.
(c) 1000x-prefixed contract pairs: statuses, dates and our first/last 5m candle."""
import glob, gzip, json, math, os, sys
from decimal import Decimal
import numpy as np, pyarrow.parquet as pq, pyarrow.compute as pc, pyarrow as pa

SNAP = sorted(glob.glob('<DATA_ROOT>/exchange_info/*/*.json.gz'))[-1]
RAW = '<DATA_ROOT>/raw/ohlcv_5m'
d = json.loads(gzip.open(SNAP).read())
rows = []
for s in d['symbols']:
    tick = next((Decimal(f['tickSize']) for f in s['filters'] if f['filterType'] == 'PRICE_FILTER'), None)
    rows.append(dict(sym=s['symbol'], base=s['baseAsset'], quote=s['quoteAsset'], status=s['status'], ctype=s.get('contractType'),
                     tick=tick, onb=s.get('onboardDate'), dlv=s.get('deliveryDate')))
trd = [r for r in rows if r['status'] == 'TRADING' and r['quote'] == 'USDT' and r['ctype'] == 'PERPETUAL']
print('snapshot', os.path.basename(SNAP), '| all', len(rows), '| TRADING USDT PERPETUAL', len(trd))

def is125(t):
    t = t.normalize(); digits = t.as_tuple().digits
    m = int(''.join(map(str, digits))); 
    while m % 10 == 0 and m: m //= 10
    return m in (1, 2, 5)
bad = [(r['sym'], str(r['tick'])) for r in trd if not is125(r['tick'])]
print('(a) tickSize of form {1,2,5}x10^k: %d / %d' % (len(trd) - len(bad), len(trd)), '| not of that form:', bad[:15])

CAND = [m * 10.0 ** k for k in range(3, -10, -1) for m in (5, 2, 1)]  # descending
def derive(prices):
    p = np.unique(prices[np.isfinite(prices) & (prices > 0)])
    if len(p) < 50: return None, len(p)
    for dd in CAND:
        q = p / dd
        rq = np.round(q)
        if rq.min() >= 1 and np.max(np.abs(q - rq)) < 1e-6:
            return dd, len(p)
    return None, len(p)

t0 = np.datetime64('2026-11-15'); t1 = np.datetime64('2026-12-01')
res = []; missing = 0
for r in trd:
    f = '%s/2026-11/%s_USDT.parquet' % (RAW, r['base'])
    if not os.path.exists(f): missing += 1; continue
    t = pq.read_table(f, columns=['timestamp', 'open', 'high', 'low', 'close'])
    ts = t['timestamp'].to_numpy(zero_copy_only=False).astype('datetime64[ns]')
    m = (ts >= t0) & (ts < t1)
    if m.sum() < 500: continue
    pr = np.concatenate([t[c].to_numpy(zero_copy_only=False)[m] for c in ('open', 'high', 'low', 'close')]).astype(float)
    est, nu = derive(pr)
    true = float(r['tick'])
    res.append((r['sym'], true, est, nu))
ok = [x for x in res if x[2] is not None and math.isclose(x[2], x[1], rel_tol=1e-9)]
mult = [x for x in res if x[2] is not None and not math.isclose(x[2], x[1], rel_tol=1e-9) and abs(x[2] / x[1] - round(x[2] / x[1])) < 1e-6]
other = [x for x in res if x[2] is not None and x not in ok and x not in mult]
none = [x for x in res if x[2] is None]
print('(b) symbols evaluated %d (no 5m file: %d)' % (len(res), missing))
print('    exact match            : %d (%.1f%%)' % (len(ok), 100 * len(ok) / max(1, len(res))))
print('    estimate = k x true tick (over-estimate, k>1): %d' % len(mult), [(x[0], x[1], x[2], x[3]) for x in mult[:12]])
print('    estimate not a multiple / below true         : %d' % len(other), [(x[0], x[1], x[2]) for x in other[:12]])
print('    no estimate (too few distinct prices / no candidate): %d' % len(none), [(x[0], x[1], x[3]) for x in none[:8]])

print('(c) 1000x-type contracts in the snapshot (prefix 1000/1000000/1M)')
import re, datetime
def dt(ms): return datetime.datetime.fromtimestamp(ms/1000, datetime.timezone.utc).strftime('%Y-%m-%d') if ms and ms < 4e12 else '-'
byb = {r['base']: r for r in rows if r['quote'] == 'USDT' and r['ctype'] == 'PERPETUAL'}
for base, r in sorted(byb.items()):
    m = re.match(r'^(1000000|1000|1M)(.+)$', base)
    if not m: continue
    other = m.group(2)
    fs = sorted(glob.glob('%s/*/%s_USDT.parquet' % (RAW, base)))
    span5 = '-'
    if fs:
        a = pq.read_table(fs[0], columns=['timestamp']); b = pq.read_table(fs[-1], columns=['timestamp'])
        span5 = '%s..%s' % (str(a['timestamp'].to_numpy(zero_copy_only=False)[0])[:10], str(b['timestamp'].to_numpy(zero_copy_only=False)[-1])[:10])
    cnt = byb.get(other)
    print('  %-16s %-9s onb %s deliv %s | our 5m %s | plain "%s" in snapshot: %s' % (r['sym'], r['status'], dt(r['onb']), dt(r['dlv']), span5, other, (cnt['status'] + ' deliv ' + dt(cnt['dlv'])) if cnt else 'not present'))
