#!/usr/bin/env python3
"""FUNDING-SIGNAL (spec protocols/FUNDING_SIGNAL_spec.md). Counting of the daily feature only."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B
R=B.R; MS=['2026-0%d'%m for m in range(1,7)]; FAM=set(B.C[B.C.family_v1].symbol)
def build():
    rows=[]
    for s in sorted(FAM&set(B.GD)):
        f=loader.load_funding(s,MS)
        if f is None: continue
        t=f.calc_time.to_numpy('int64'); r=f.last_funding_rate.to_numpy(float)*1e4; cr=np.concatenate([[0],np.cumsum(r)])
        iv=np.full(len(t),np.nan); iv[1:]=np.diff(t)/3.6e6
        for d in sorted(B.GD[s]):
            t1=int(np.datetime64(d,'D').astype('datetime64[ms]').astype('int64'))+300000; t0=t1-86400000
            a=np.searchsorted(t,t0,side='right'); b=np.searchsorted(t,t1,side='right'); n=b-a
            if n==0: rows.append((s,d,np.nan,0,np.nan)); continue
            rows.append((s,d,cr[b]-cr[a],n,np.nanmedian(iv[a:b]) if np.isfinite(iv[a:b]).any() else np.nan))
    return pd.DataFrame(rows,columns=['symbol','day','S','n','iv'])
if __name__=='__main__':
    D=build(); D.to_parquet(R+'FUNDING_SIGNAL_rows_20261207.parquet'); L=[]; P=L.append
    P(f'FUNDING-SIGNAL (family_v1 ∩ gate days, Jan31-Jun30): symbol-days {len(D)}, symbols {D.symbol.nunique()}, rows with no settlement in window {int((D.n==0).sum())} ({(D.n==0).mean():.4f})')
    E=D[D.n>0].copy(); E['exp']=24/E.iv; E['cov']=E.n/E.exp
    P(f'(2) coverage n/expected: share ==1 {np.mean(np.isclose(E["cov"],1)):.4f}; <1 {np.mean(E["cov"]<0.999):.4f}; >1 {np.mean(E["cov"]>1.001):.4f}; interval median hours by row: '+', '.join(f'{k}:{v}' for k,v in E.iv.round().value_counts().sort_index().items() if v>100))
    P('(3) share at interest threshold 3 bps: exactly %.4f; above %.4f; below %.4f'%((np.abs(E.S-3)<1e-4).mean(),(E.S>3+1e-4).mean(),(E.S<3-1e-4).mean()))
    P('    percentiles of S (bps/24h): '+'  '.join(f'p{q}={np.percentile(E.S,q):+.2f}' for q in (1,5,10,20,50,80,90,95,99)))
    g=E.groupby('day'); N=g.size(); P(f'(1) symbols per day: min {N.min()} median {int(N.median())} max {N.max()}; days {len(N)}')
    q20=g.S.quantile(.2); q80=g.S.quantile(.8); E=E.join(q20.rename('q20'),on='day').join(q80.rename('q80'),on='day')
    lo=E[E.S<E.q20].groupby('day').size().reindex(N.index,fill_value=0); hi=E[E.S>E.q80].groupby('day').size().reindex(N.index,fill_value=0)
    thr=E.groupby('day').apply(lambda x:(np.abs(x.S-3)<1e-4).mean(),include_groups=False)
    P(f'(4) daily share of symbols at 3 bps: min {thr.min():.3f} median {thr.median():.3f} max {thr.max():.3f}')
    P(f'    q20 == 3 bps on {np.mean(np.isclose(q20,3,atol=1e-4)):.3f} of days; q80 == 3 bps on {np.mean(np.isclose(q80,3,atol=1e-4)):.3f}; q20 median {q20.median():+.2f} q80 median {q80.median():+.2f}')
    P(f'    strict groups (S<q20, S>q80): lower size min/median/max {lo.min()}/{int(lo.median())}/{lo.max()}; upper {hi.min()}/{int(hi.median())}/{hi.max()}; days with a leg <10 symbols: {int(((lo<10)|(hi<10)).sum())} of {len(N)} ({((lo<10)|(hi<10)).mean():.3f}); days upper leg empty {int((hi==0).sum())}; lower leg empty {int((lo==0).sum())}')
    gd=set(B.GD); P(f'(5) universe: symbols in GD {len(gd)}, in family_v1 {len(FAM)}, intersection {len(gd&FAM)}; GD not in family_v1: {len(gd-FAM)}; family_v1 without any gate day: {len(FAM-gd)}')
    open(R+'FUNDING_SIGNAL_report_20261207.txt','w').write('\n'.join(L)); print('\n'.join(L))
