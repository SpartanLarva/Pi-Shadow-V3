#!/usr/bin/env python3
"""EXP-0001 step: choose G (ATR14/tick floor) per protocol §6. Distribution only, NO returns, NO events.
Rule: smallest G in {3,5,10,20} such that, among symbol-months restricted to symbol-days with gate>=G,
p90 across symbol-months of the share of bars (volume>0) with range<=2 ticks is <=10%.
Discovery window 2026-01-31..2026-06-30; tick and gate from previous 30 days only (past-only)."""
import sys, os, numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exp0001_common as C
CAND=[m*10.0**k for k in range(3,-10,-1) for m in (5,2,1)]
def derive(p):
    p=np.unique(p[np.isfinite(p)&(p>0)])
    if len(p)<50: return None
    for dd in CAND:
        q=p/dd; rq=np.round(q)
        if rq.min()>=1 and np.max(np.abs(q-rq))<1e-6: return dd
    return None
def work(sym):
    d=C.load(sym,C.MONTHS[:6])
    if d is None: return []
    ts=pd.to_datetime(d.open_time,unit='ms'); day=ts.dt.floor('D').values.astype('datetime64[D]')
    o,h,l,c,v=[d[x].to_numpy(float) for x in ('open','high','low','close','volume')]
    pc=np.concatenate([[c[0]],c[:-1]]); tr=np.maximum(h-l,np.maximum(np.abs(h-pc),np.abs(l-pc)))
    atr=np.convolve(tr,np.ones(14)/14,mode='full')[:len(tr)]
    out=[]
    days=np.arange(np.datetime64('2026-01-31'),np.datetime64('2026-07-01'))
    for dd in days:
        past=(day>=dd-np.timedelta64(30,'D'))&(day<dd); cur=day==dd
        pm=past&(v>0)
        if pm.sum()<2000 or cur.sum()==0: continue
        tk=derive(np.concatenate([o[pm],h[pm],l[pm],c[pm]]))
        if tk is None: continue
        gate=float(np.median(atr[pm]))/tk
        cm=cur&(v>0)
        n=int(cm.sum())
        if n==0: continue
        share=float((((h[cm]-l[cm])/tk)<=2.5).mean())
        out.append((sym,str(dd),str(dd)[:7],tk,gate,n,share))
    return out
if __name__=='__main__':
    syms=C.symbols()
    with Pool(6) as p: res=p.map(work,syms,chunksize=4)
    df=pd.DataFrame([r for x in res for r in x],columns=['symbol','day','month','tick','gate','n_bars','share_le2'])
    df.to_csv('<V3_REPO>/protocols/results/EXP_0001_gate_by_symbol_day.csv',index=False)
    lines=[f'symbols with data {len(syms)}; symbol-days {len(df)}; symbols with >=1 day {df.symbol.nunique()}']
    chosen=None
    for G in (3,5,10,20):
        x=df[df.gate>=G]
        g=x.groupby(['symbol','month']).apply(lambda t: pd.Series({'days':len(t),'share':(t.share_le2*t.n_bars).sum()/t.n_bars.sum()}),include_groups=False)
        g=g[g.days>=5]
        p90=float(g.share.quantile(0.9)) if len(g) else float('nan')
        lines.append(f'G={G}: symbol-days {len(x)}, symbols {x.symbol.nunique()}, symbol-months(>=5d) {len(g)}, p90 share(range<=2 ticks)={p90:.4f}, median {float(g.share.median()):.4f}')
        if chosen is None and p90<=0.10: chosen=G
    lines.append(f'CHOSEN G by registered rule: {chosen}')
    open('<V3_REPO>/protocols/results/EXP_0001_G_selection_result.txt','w').write('\n'.join(lines)+'\n'); print('\n'.join(lines))
