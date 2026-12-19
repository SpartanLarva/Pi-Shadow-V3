#!/usr/bin/env python3
"""ABS-H2 code check (a): independent recompute (pandas, by timestamp, full cross-section loop) of d for 100 random events incl. their donors."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B
R=B.R; SL=B.SL; S0=B.S0
E=pd.read_parquet(R+'ABS_H2_events_real_20261206.parquet'); E=E[E.d.notna()&(E.nd==3)]
smp=E.sample(100,random_state=20261208)
fam=sorted(B.C[B.C.family_v1].symbol.unique()); F={}
for s in fam:
    d=loader.load(s,B.MONTHS)
    if d is not None: F[s]=d.set_index('open_time')
def ret(df,t0,H):
    try:
        o1=df.open.get(t0+SL); oh=df.open.get(t0+SL*(1+H)); v1=df.volume.get(t0+SL)
    except Exception: return np.nan
    if o1 is None or oh is None or v1 is None or not v1>0: return np.nan
    return float(np.log(oh/o1))
def label(sym,slot_rel,H):
    t0=int(slot_rel+S0)*SL; df=F[sym]; row=df.loc[t0]; sg=np.sign(2*row.taker_buy_volume/row.volume-1)
    own=ret(df,t0,H); m=[ret(F[s],t0,H) for s in F if s!=sym]; m=np.nanmean(m)
    return -sg*(own-m)
mx=0; n=0
for r in smp.itertuples():
    ye=label(r.sym,r.slot,r.H); yd=np.nanmean([label(r.sym,sl,r.H) for sl in (r.ds0,r.ds1,r.ds2)])
    mx=max(mx,abs((ye-yd)-r.d)); n+=1
print(f'independent recompute: {n} events, max |d_indep - d_pipeline| = {mx:.3e}; PASS={mx<1e-9}')
open(R+'ABS_H2_indep_check_20261206.txt','w').write(f'{n} events max abs diff {mx:.3e} PASS={mx<1e-9}\n')
