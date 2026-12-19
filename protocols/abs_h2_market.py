#!/usr/bin/env python3
"""ABS-H2 market component precompute: per slot t and H, sum/count over family_v1 symbols of log(open[t+1+H]/open[t+1]) (valid: vol[t+1]>0, finite opens). Jan-Jun only."""
import sys, time, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B
from multiprocessing import Pool
SL=B.SL; S0=B.S0; NS=B.NS; HS=(3,12)
def ret(a_o,a_v,H):
    e=np.full(NS,np.nan); x=np.full(NS,np.nan); e[:-1]=a_o[1:]; v1=np.full(NS,np.nan); v1[:-1]=a_v[1:]
    x[:-1-H]=a_o[1+H:]
    with np.errstate(all='ignore'): r=np.log(x/e)
    r[~(v1>0)]=np.nan; return r
def shard(syms):
    MS={H:np.zeros(NS) for H in HS}; MN={H:np.zeros(NS) for H in HS}; BT={}
    for s in syms:
        d=loader.load(s,B.MONTHS)
        if d is None: continue
        o=np.full(NS,np.nan); v=np.full(NS,np.nan); i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS); o[i[ok]]=d.open.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]
        for H in HS:
            r=ret(o,v,H); f=np.isfinite(r); MS[H][f]+=r[f]; MN[H][f]+=1
            if s=='BTCUSDT': BT[H]=r
    return MS,MN,BT
if __name__=='__main__':
    C=B.C; syms=sorted(C[C.family_v1].symbol.unique()); t0=time.time()
    with Pool(3) as p: res=p.map(shard,[syms[i::3] for i in range(3)])
    out={}
    for H in HS:
        out[f'MS{H}']=sum(r[0][H] for r in res); out[f'MN{H}']=sum(r[1][H] for r in res)
        out[f'BTC{H}']=[r[2][H] for r in res if H in r[2]][0]
    np.savez_compressed(B.R+'ABS_H2_market_20261206.npz',**out); print(len(syms),time.time()-t0,out['MN3'].max())
