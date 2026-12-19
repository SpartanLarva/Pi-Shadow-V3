#!/usr/bin/env python3
"""FUNDING-CS-1 (spec protocols/FUNDING_CS_1_spec.md, tag FUNDING-CS-1-spec). Variance-only MDE + turnover. Mean spread is never printed or stored."""
import sys, time, numpy as np, pandas as pd, multiprocessing as mp
from scipy import stats
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B
R=B.R; SL=B.SL; S0=B.S0; NS=B.NS; K=B.K
LASTD=int(np.datetime64('2026-06-29').astype('datetime64[D]').astype(int))
def work(sym):
    d=loader.load(sym,B.MONTHS)
    if d is None: return None
    o=np.full(NS,np.nan); v=np.full(NS,np.nan); tc=np.full(NS,np.nan); i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS)
    o[i[ok]]=d.open.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]; tc[i[ok]]=d['count'].to_numpy(float)[ok]
    out=[]
    for dd in sorted(B.GD[sym]):
        if dd>LASTD: continue
        t0=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0+1
        if not (v[t0]>0 and tc[t0]>=K and np.isfinite(o[t0])): out.append((sym,dd,np.nan)); continue
        w=o[t0+1:t0+289]; f=np.where(np.isfinite(w))[0]
        if len(f)==0: out.append((sym,dd,np.nan)); continue
        out.append((sym,dd,np.log(w[f[-1]]/o[t0])*1e4))
    return out
if __name__=='__main__':
    t0=time.time(); syms=sorted(set(B.C[B.C.family_v1].symbol)&set(B.GD))
    with mp.get_context('fork').Pool(3) as p: parts=[x for x in p.imap_unordered(work,syms,chunksize=4) if x]
    Y=pd.DataFrame([r for x in parts for r in x],columns=['symbol','day','y'])
    S=pd.read_parquet(R+'FUNDING_SIGNAL_rows_20261207.parquet'); S=S[S.n>0]; X=S.merge(Y,on=['symbol','day'],how='inner')
    X=X[X.day<=LASTD]; g=X.groupby('day'); X=X.join(g.S.quantile(.2).rename('q20'),on='day').join(g.S.quantile(.8).rename('q80'),on='day')
    X['leg']=np.where(X.S<X.q20,'lo',np.where(X.S>X.q80,'hi',''))
    days=sorted(X.day.unique()); D=[]; nlo=[]; nhi=[]; valid=[]
    for dd in days:
        x=X[X.day==dd]; lo=x[(x.leg=='lo')&x.y.notna()]; hi=x[(x.leg=='hi')&x.y.notna()]; nlo.append(len(lo)); nhi.append(len(hi))
        ok=len(lo)>=10 and len(hi)>=10; valid.append(ok); D.append(lo.y.mean()-hi.y.mean() if ok else np.nan)
    D=np.array(D); valid=np.array(valid); dv=np.array(days)[valid]; yv=D[valid]; n=len(yv)
    # turnover on membership (signal-based, all legs members present)
    mem={dd:{l:set(X[(X.day==dd)&(X.leg==l)].symbol) for l in ('lo','hi')} for dd in days}
    ent={'lo':[],'hi':[]}; ext={'lo':[],'hi':[]}
    for a,b in zip(days[:-1],days[1:]):
        if b-a!=1: continue
        for l in ('lo','hi'):
            A,Bs=mem[a][l],mem[b][l]; 
            if len(A)==0 or len(Bs)==0: continue
            ent[l].append(len(Bs-A)/len(Bs)); ext[l].append(len(A-Bs)/len(A))
    L=[]; P=L.append
    P(f'FUNDING-CS-1 (variance-only; Jan31-Jun29; universe family_v1 ∩ gate days: symbols {len(syms)}; time {time.time()-t0:.0f}s)')
    P(f'days total {len(days)}, valid (both legs >=10 with valid label) {n}, dropped {len(days)-n}; leg sizes with valid labels: lower min/median/max {min(nlo)}/{int(np.median(nlo))}/{max(nlo)}, upper {min(nhi)}/{int(np.median(nhi))}/{max(nhi)}')
    c=yv-yv.mean(); sd=c.std(ddof=1); wk=(dv-dv.min())//7; cs=pd.Series(c).groupby(wk).sum(); se_cl=np.sqrt((cs**2).sum())/n; se_iid=sd/np.sqrt(n); ac=np.sum(c[1:]*c[:-1])/np.sum(c*c)
    ncl=int(cs.size); P(f'sd of daily spread {sd:.1f} bps; SE of the mean: iid {se_iid:.2f}, weekly clusters {se_cl:.2f} ({ncl} clusters, n={n}); lag-1 autocorr of the centred series {ac:+.3f}')
    for lab,days_c,ncl_c in (('122 days (17 weekly clusters)',122,17),):
        se=se_cl*np.sqrt(n/days_c); df=ncl_c-1; tcrit=stats.t.ppf(0.9875,df)+stats.t.ppf(0.8,df); zc=stats.norm.ppf(0.9875)+stats.norm.ppf(0.8)
        P(f'SE_{days_c} (weekly clusters) {se:.2f} bps; MDE80 with t(df={df}) factor {tcrit:.2f}: {tcrit*se:.1f} bps/day; with z factor {zc:.2f}: {zc*se:.1f} bps/day; iid-SE version t: {tcrit*se_iid*np.sqrt(n/days_c):.1f}')
    te={l:np.mean(ent[l]) for l in ent}; tx={l:np.mean(ext[l]) for l in ext}
    P(f'turnover (membership, signal-based; mean per day): lower leg entered {te["lo"]:.3f} exited {tx["lo"]:.3f}; upper leg entered {te["hi"]:.3f} exited {tx["hi"]:.3f}')
    fee=5*(te['lo']+tx['lo']+te['hi']+tx['hi']); P(f'fee estimate: 5 bps x (entered+exited) per leg, both legs notional 1: {fee:.2f} bps/day; full daily rebalance would be 20 bps/day')
    P(f'median daily turnover (entered) lower {np.median(ent["lo"]):.3f} upper {np.median(ent["hi"]):.3f}; p90 {np.percentile(ent["lo"],90):.3f} / {np.percentile(ent["hi"],90):.3f}')
    open(R+'FUNDING_CS1_report_20261207.txt','w').write('\n'.join(L)); print('\n'.join(L))
