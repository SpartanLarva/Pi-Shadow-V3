#!/usr/bin/env python3
"""EXT-1 (spec protocols/EXT_1_spec.md, tag EXT-1-spec). Counting only."""
import sys, time, numpy as np, pandas as pd, multiprocessing as mp
from scipy.optimize import brentq
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import abs_h2_placebo_count as B, funding_cs2 as F, volpkg_run as V
R=B.R; DA=F.DA; LASTD=F.LASTD
if __name__=='__main__':
    t0=time.time(); fam=sorted(set(B.C[B.C.family_v1].symbol))
    with mp.get_context('fork').Pool(3) as p: res=[x for x in p.imap_unordered(F.work,fam,chunksize=4) if x]
    syms=[s for s,_ in res]; Y=np.array([y for _,y in res]).T; m=np.nanmean(Y,axis=1)
    rows=[]
    for j,s in enumerate(syms):
        for dd in sorted(B.GD.get(s,())):
            if dd>LASTD: continue
            y=Y[dd-DA,j]
            if np.isfinite(y): rows.append((s,dd,y,y-m[dd-DA]))
    X=pd.DataFrame(rows,columns=['symbol','day','y','rel']); N=len(X)
    L=[];P=L.append; P(f'EXT-1 (counting only; Jan31-Jun29; symbol-days with valid entry {N}; symbols {X.symbol.nunique()}; days {X.day.nunique()}; time {time.time()-t0:.0f}s)')
    dl=pd.Series({s:V.DLV.get(s) for s in X.symbol.unique()}); dlms=X.symbol.map(dl); tms=X.day.astype('int64')*86400000
    near=((dlms-tms)>=0)&((dlms-tms)<=30*86400000); P(f'symbol-days in the last 30d before deliveryDate: {int(near.sum())} ({near.mean():.4f} of all)')
    def cgm(e,sym,day):
        p=e.mean(); u=(e-p)/len(e); Vs=pd.Series(u).groupby(sym).sum().pow(2).sum(); Vd=pd.Series(u).groupby(day).sum().pow(2).sum(); Vi=(u**2).sum()
        b=p*(1-p)/len(e); return p,(max(Vs+Vd-Vi,0)/b),Vs/b,Vd/b
    res_tab={}
    for col,lab in (('rel','RELATIVE |y-m|'),('y','RAW |y|')):
        for Pth in (2000,1000,3000):
            e=(X[col].abs()>Pth).to_numpy().astype(float); ev=X[e==1]; p,D,Ds,Dd=cgm(e,X.symbol.to_numpy(),X.day.to_numpy())
            pd_=ev.groupby('day').size(); ps=ev.groupby('symbol').size(); sim=pd_.reindex(sorted(X.day.unique()),fill_value=0)
            t5d=pd_.nlargest(5).sum()/len(ev); t5s=ps.nlargest(5).sum()/len(ev); big=pd_[pd_>=10].sum()/len(ev)
            nr=ev[near.loc[ev.index]].shape[0]/len(ev)
            P(f'{lab} > {Pth/100:.0f}%: events {len(ev)} freq {p:.4f}; days with event {len(pd_)}/{len(sim)}, symbols with event {len(ps)}/{X.symbol.nunique()}; top-5 days {t5d:.3f}, top-5 symbols {t5s:.3f}; events/day median {int(sim.median())} p90 {int(sim.quantile(.9))} max {sim.max()}; share of events on days with >=10 events {big:.3f}; in last 30d before delivery {nr:.4f}; D two-way {D:.1f} (symbol-only {Ds:.1f}, day-only {Dd:.1f})')
            res_tab[(col,Pth)]=(p,D)
    P('\nMDE80 for the raw RR of a hypothetical top-quintile feature vs the rest, 122 days (N_122 = %d symbol-days), z-based 3.08 (alpha=0.025 two-sided, power 80%%); optimistic: ignores the baseline model'%round(N*122/150))
    N122=N*122/150
    def mde(p0,D):
        n1=N122/5; n0=4*N122/5
        f=lambda r:np.log(r)-3.08*np.sqrt(D*((1-min(r*p0,.999))/(n1*r*p0)+(1-p0)/(n0*p0)))
        return brentq(f,1.0001,200) if f(200)>0 else np.inf
    for (col,Pth),(p,D) in res_tab.items():
        if Pth==2000: P(f'  {"relative" if col=="rel" else "raw"} 20%: base freq {p:.4f}; measured D {D:.1f}: MDE80 RR {mde(p,D):.2f}; D=1: {mde(p,1):.2f}; expected events in top quintile at base freq {N122/5*p:.0f}')
    open(R+'EXT1_report_20261207.txt','w').write('\n'.join(L)); print('\n'.join(L))
