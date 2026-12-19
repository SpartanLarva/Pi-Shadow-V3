#!/usr/bin/env python3
"""Read-only discovery check (2026-01-31..06-30): mean UNSIGNED label u=log-return(open[t+1]->open[t+1+H]) minus equal-weight market (family_v1, excluding the symbol) over ALL eligible candles,
by volume-vs-own-30d-median bin; no imbalance, no return conditions. Also: construction sanity (market-excluded mean sums to ~0 over all family symbols), mean vs median."""
import sys, time, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B, abs_h2_market as MK
from multiprocessing import Pool
SL=B.SL; S0=B.S0; NS=B.NS; D0=B.D0; D1=B.D1; WIN=B.WIN; HS=(3,12)
Z=np.load(B.R+'ABS_H2_market_20261206.npz'); MKT={H:(Z[f'MS{H}'],Z[f'MN{H}']) for H in HS}
EDG=np.array([0.5,1,2,4,8,16]); NB=7
def work(sym):
    d=loader.load(sym,B.MONTHS)
    if d is None: return None
    o=np.full(NS,np.nan); v=np.full(NS,np.nan); tc=np.full(NS,np.nan); i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS); o[i[ok]]=d.open.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]; tc[i[ok]]=d['count'].to_numpy(float)[ok]
    U={}
    for H in HS:
        Rr=MK.ret(o,v,H); f=np.isfinite(Rr); MS,MN=MKT[H]
        with np.errstate(all='ignore'): M=(MS-np.where(f,Rr,0))/(MN-f.astype(float))
        M[(MN-f)<=0]=np.nan; U[H]=Rr-M
    out={H:[[] for _ in range(NB)] for H in HS}; allsl={H:[] for H in HS}
    for dd in range(D0,D1+1):
        if sym in B.GD and dd in B.GD[sym]:
            ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0; w=slice(ds-WIN,ds); vw=v[w]; m=vw>0
            if m.sum()<0.6*WIN or np.median(tc[w][m])<B.T: continue
            mv=np.median(vw[m]); cur=np.arange(ds,ds+288); base=(v[cur]>0)&(tc[cur]>=B.K)
            vb=np.searchsorted(EDG,v[cur]/mv,side='right')
            for H in HS:
                u=U[H][cur]; fin=base&np.isfinite(u)
                for b in range(NB):
                    x=u[fin&(vb==b)]
                    if len(x): out[H][b].append(x)
                allsl[H].append(u[fin])
    res={}
    for H in HS:
        res[H]=[(np.concatenate(l) if l else np.array([])) for l in out[H]]+[np.concatenate(allsl[H]) if allsl[H] else np.array([])]
    return sym,{H:[(len(x),float(x.sum()),float(np.median(x)) if len(x) else np.nan) for x in res[H]] for H in HS}
if __name__=='__main__':
    syms=sorted(s for s in B.GD if s in B.FAM); t0=time.time(); rows=[]
    with Pool(3) as p:
        for r in p.imap_unordered(work,syms,chunksize=2):
            if r: rows.append(r)
    names=['<0.5x','0.5-1x','1-2x','2-4x','4-8x','8-16x','>=16x','ALL candles']
    L=[f'symbols {len(rows)}; unsigned u = coin log-return - equal-weight mean of other family_v1 symbols; all eligible candles (gate day, 30d median trades>=91, volume>0, trades>=5); no imbalance/return conditions']
    # sanity: market construction
    for H in HS:
        MS,MN=MKT[H]; L.append(f'H={H}: market panel slots with >=500 symbols: {(MN>=500).mean():.3f}; mean number of symbols {MN[MN>0].mean():.0f}')
    for H in HS:
        L.append(f'\nH={H}:'); L.append('  bin          candles      pooled mean (bps)  symbol-equal-weight mean (bps)  share symbols mean<0   median candle (bps)')
        for b in range(NB+1):
            n=np.array([r[1][H][b][0] for r in rows]); s=np.array([r[1][H][b][1] for r in rows]); md=np.array([r[1][H][b][2] for r in rows])
            m=n>0; pm=s[m].sum()/n[m].sum()*1e4; sm=(s[m]/n[m]); wm=sm.mean()*1e4; neg=(sm<0).mean(); wmed=np.nanmedian(md[m])*1e4
            L.append(f'  {names[b]:12s} {n.sum():10d}  {pm:+9.2f}   {wm:+9.2f}   {neg:6.3f}   {wmed:+8.2f}')
    open(B.R+'ABS_H2_drift_check_20261207.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print(time.time()-t0)
