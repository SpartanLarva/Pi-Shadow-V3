#!/usr/bin/env python3
"""atr_tick_by_month.py (read-only, descriptive). Per symbol x month (2026-01..2026-11) from 5m OHLC:
  tick_derived (largest {1,2,5}x10^k such that all O/H/L/C of the month are multiples), n_distinct_prices,
  tick_now (2026-12-05 snapshot) and relation (same / derived_coarser / derived_finer / no_current),
  n_bars_vol_gt0, median ATR14/tick, share of bars with (high-low)/tick <=0, <=1, <=2.
No returns, no events, no Absorption. Thresholds are NOT applied: distribution only. October 2026 5m volumes are known-corrupt (flagged)."""
import csv, glob, gzip, json, math, os, sys
from multiprocessing import Pool
import numpy as np, pyarrow.parquet as pq
R='<DATA_ROOT>/raw/ohlcv_5m'
MONTHS=['2026-%02d'%m for m in range(1,12)]
snap=sorted(glob.glob('<DATA_ROOT>/exchange_info/*/*.json.gz'))[-1]
D=json.loads(gzip.open(snap).read())
TICK={s['baseAsset']+'_'+s['quoteAsset']:(float(next(f['tickSize'] for f in s['filters'] if f['filterType']=='PRICE_FILTER')),s['status'])
      for s in D['symbols'] if s['quoteAsset']=='USDT' and s.get('contractType')=='PERPETUAL'}
CAND=[m*10.0**k for k in range(3,-10,-1) for m in (5,2,1)]
def derive(p):
    p=np.unique(p[np.isfinite(p)&(p>0)])
    if len(p)<50: return None,len(p)
    for dd in CAND:
        q=p/dd; rq=np.round(q)
        if rq.min()>=1 and np.max(np.abs(q-rq))<1e-6: return dd,len(p)
    return None,len(p)
def work(sym):
    out=[]
    for mo in MONTHS:
        f='%s/%s/%s.parquet'%(R,mo,sym)
        if not os.path.exists(f): continue
        t=pq.read_table(f,columns=['open','high','low','close','volume'])
        o,h,l,c,v=[t[x].to_numpy(zero_copy_only=False).astype(float) for x in ('open','high','low','close','volume')]
        m=v>0
        nb=int(m.sum())
        if nb<200: out.append((sym,mo,None,0,TICK.get(sym,(None,'-'))[0],'few_bars',nb,None,None,None,None)); continue
        pr=np.concatenate([o[m],h[m],l[m],c[m]])
        tk,nd=derive(pr)
        now=TICK.get(sym,(None,'-'))[0]
        if tk is None: rel='no_estimate'
        elif now is None: rel='no_current'
        elif math.isclose(tk,now,rel_tol=1e-9): rel='same'
        elif tk>now: rel='derived_coarser'
        else: rel='derived_finer'
        pc=np.concatenate([[c[0]],c[:-1]])
        tr=np.maximum(h-l,np.maximum(np.abs(h-pc),np.abs(l-pc)))
        atr=np.convolve(tr,np.ones(14)/14,mode='valid')
        atr=atr[(v[13:]>0)]
        use=tk if tk else now
        if not use: out.append((sym,mo,tk,nd,now,rel,nb,None,None,None,None)); continue
        rng=(h-l)[m]/use
        out.append((sym,mo,tk,nd,now,rel,nb,float(np.median(atr))/use if len(atr) else None,float((rng<0.5).mean()),float((rng<=1.5).mean()),float((rng<=2.5).mean())))
    return out
if __name__=='__main__':
    syms=sorted({os.path.basename(f)[:-8] for f in glob.glob(R+'/*/*_USDT.parquet')})
    with Pool(4) as pool: res=pool.map(work,syms,chunksize=4)
    with open('/tmp/tickchk/atr_tick_by_symbol_month.csv','w') as f:
        w=csv.writer(f); w.writerow(['symbol','month','tick_derived','n_distinct_prices','tick_now','relation','n_bars_vol_gt0','median_ATR14_over_tick','share_range_0_ticks','share_range_le1_tick','share_range_le2_ticks'])
        for r in res:
            for x in r: w.writerow(x)
    print('done',len(syms),'symbols')
