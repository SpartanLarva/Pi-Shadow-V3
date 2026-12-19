#!/usr/bin/env python3
"""EXT-2 (spec protocols/EXT_2_spec.md, tag EXT-2-spec). Baseline + exposure counts + residual D + MH MDE. No conditional outcome frequency by feature is computed or printed."""
import sys, time, numpy as np, pandas as pd, multiprocessing as mp
from scipy.optimize import brentq
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import abs_h2_placebo_count as B, funding_cs2 as F, volpkg_run as V
R=B.R; DA=F.DA; LASTD=F.LASTD; D0=20484; Z=3.34
def _ll(Xd,y,b):
    e=np.clip(Xd@b,-30,30); return (y*e-np.log1p(np.exp(e))).sum()
def fit(X,y,it=50):
    mu=X.mean(0); sg=X.std(0); Xd=np.column_stack([np.ones(len(X)),(X-mu)/sg]); b=np.zeros(Xd.shape[1]); b[0]=np.log(y.mean()/(1-y.mean())); ll=_ll(Xd,y,b)
    for _ in range(it):
        p=1/(1+np.exp(-np.clip(Xd@b,-30,30))); W=p*(1-p); g=Xd.T@(y-p)-1e-6*b; H=(Xd.T*W)@Xd+1e-6*np.eye(len(b)); st=np.linalg.solve(H,g); a=1.0
        while a>1e-6 and _ll(Xd,y,b+a*st)<ll-1e-9: a/=2
        b=b+a*st; ll=_ll(Xd,y,b)
        if np.abs(a*st).max()<1e-8: break
    return (b,mu,sg)
def pred(f,X):
    b,mu,sg=f; return 1/(1+np.exp(-np.clip(np.column_stack([np.ones(len(X)),(X-mu)/sg])@b,-30,30)))
def auc(y,p):
    r=pd.Series(p).rank().to_numpy(); n1=y.sum(); n0=len(y)-n1; return (r[y==1].sum()-n1*(n1+1)/2)/(n1*n0)
def cgm(r,sym,day,p):
    N=len(r); u=(r-r.mean())/N; Vs=pd.Series(u).groupby(sym).sum().pow(2).sum(); Vd=pd.Series(u).groupby(day).sum().pow(2).sum(); Vi=(u**2).sum(); bn=(p*(1-p)).sum()/N**2
    return max(Vs+Vd-Vi,0)/bn, Vs/bn, Vd/bn
def mh_se(rr,n1,n0,p0):
    a=rr*p0*n1; c=p0*n0; N=n1+n0; ok=(n1>0)&(n0>0); a,c,n1,n0,N,p0=a[ok],c[ok],n1[ok],n0[ok],N[ok],p0[ok]
    Rr=(a*n0/N).sum(); S=(c*n1/N).sum(); var=((n1*n0*(a+c)-a*c*N)/N**2).sum()/(Rr*S); return np.sqrt(var)
if __name__=='__main__':
    t0=time.time(); fam=sorted(set(B.C[B.C.family_v1].symbol))
    with mp.get_context('fork').Pool(3) as p: res=[x for x in p.imap_unordered(F.work,fam,chunksize=4) if x]
    syms=[s for s,_ in res]; Y=np.array([y for _,y in res]).T; m=np.nanmean(Y,axis=1); REL=Y-m[:,None]
    rows=[]
    for j,s in enumerate(syms):
        for dd in sorted(B.GD.get(s,())):
            if dd>LASTD: continue
            k=dd-DA; 
            if not np.isfinite(REL[k,j]): continue
            w=REL[k-30:k,j]; w=w[np.isfinite(w)]
            if len(w)<20 or not np.isfinite(REL[k-1,j]): continue
            sd=w.std(ddof=1)
            if sd<=0: continue
            rows.append((s,dd,abs(REL[k,j])>2000,np.log(sd),abs(REL[k-1,j])/1000))
    X=pd.DataFrame(rows,columns=['symbol','day','E','x1','x2']); X['E']=X.E.astype(float); X['i']=X.day-D0
    L=[];P=L.append; P(f'EXT-2 (Jan31-Jun29; rows with valid baseline covariates {len(X)}; symbols {X.symbol.nunique()}; time {time.time()-t0:.0f}s)')
    # expanding-window baseline
    X['p']=np.nan
    for i0 in range(28,150,7):
        tr=X[X.i<i0]; te=(X.i>=i0)&(X.i<i0+7)
        if te.sum()==0: continue
        b=fit(tr[['x1','x2']].to_numpy(),tr.E.to_numpy()); X.loc[te,'p']=pred(b,X.loc[te,['x1','x2']].to_numpy())
    bf=fit(X[['x1','x2']].to_numpy(),X.E.to_numpy()); W=X[X.p.notna()].copy().reset_index(drop=True); N=len(W)
    b_,mu_,sg_=bf; c1=b_[1]/sg_[0]; c2=b_[2]/sg_[1]; c0=b_[0]-c1*mu_[0]-c2*mu_[1]
    P(f'baseline: full-fit coefficients (Jan31-Jun29, to be frozen; natural units) intercept {c0:+.3f}, log(vol30 bps) {c1:+.3f}, |rel_t-1|/1000 {c2:+.3f}')
    P(f'analysis window days {W.day.nunique()} (Feb28-Jun29), rows {N}; baseline quality: AUC {auc(W.E.to_numpy(),W.p.to_numpy()):.3f}; observed events {int(W.E.sum())} vs expected {W.p.sum():.1f} (ratio {W.E.sum()/W.p.sum():.3f})')
    # features
    Sg=pd.read_parquet(R+'FUNDING_SIGNAL_rows_20261207.parquet'); Sg=Sg[Sg.n>0]; W=W.merge(Sg[['symbol','day','S']],on=['symbol','day'],how='left'); W['A']=(W.S-3).abs()
    q=W.groupby('day').A.transform(lambda x:x.quantile(.8)); W['F1']=(W.A>q)&W.A.notna()
    Ep=pd.read_parquet(R+'VOLPKG1_episodes_20261207.parquet',columns=['symbol','k','slot']); Ep=Ep[Ep.k==16].copy(); Ep['day']=(Ep.slot-1)//288+1+DA
    n16=Ep.groupby(['symbol','day']).size().rename('n16'); W=W.join(n16,on=['symbol','day']); W['n16']=W.n16.fillna(0)
    share=(W.n16>=1).mean(); P(f'F2 distribution: share symbol-days with >=1 k=16 episode in the previous 24h: {share:.3f}; n16 percentiles p50/p75/p90/p99/max: '+'/'.join(str(int(np.percentile(W.n16,x))) for x in (50,75,90,99,100)))
    if share<=0.30: W['F2']=W.n16>=1; defn='n16>=1'
    else:
        q2=W.groupby('day').n16.transform(lambda x:x.quantile(.8)); W['F2']=(W.n16>q2) if (q2>0).any() else (W.n16>=1); defn='n16 strictly above daily q80 (share>30%)'
    P(f'F2 definition chosen by the rule: {defn}')
    near=pd.Series(W.symbol.map({s:V.DLV.get(s) for s in W.symbol.unique()}))-W.day.astype('int64')*86400000; W['near']=(near>=0)&(near<=30*86400000)
    P(f'symbol-days in the last 30d before delivery within the analysis window: {int(W.near.sum())} ({W.near.mean():.4f})')
    r=(W.E-W.p).to_numpy()
    W['dec']=pd.qcut(W.p,10,labels=False,duplicates='drop')
    def block(mask,tag):
        S=W[mask]; n=len(S); r_=(S.E-S.p).to_numpy(); Dall,Ds,Dd=cgm(r_,S.symbol.to_numpy(),S.day.to_numpy(),S.p.to_numpy())
        mall=n/S.symbol.nunique(); kall=n/S.day.nunique(); rs=max((Ds-1)/(mall-1),0); rd=max((Dd-1)/(kall-1),0)
        P(f'\n== {tag}: rows {n}; residual D two-way {Dall:.2f} (symbol-only {Ds:.2f}, day-only {Dd:.2f}); m_all {mall:.0f} k_all {kall:.0f}; rho_sym {rs:.4f} rho_day {rd:.5f}')
        for f,name in (('F1','F1 funding extremity (top quintile of |S24-3bps|)'),('F2','F2 volume episode')):
            e=S[f].to_numpy(); ne=int(e.sum()); sy=S[e].symbol.nunique(); dy=S[e].day.nunique(); m_=ne/sy; k_=ne/dy; top5=S[e].symbol.value_counts().head(5).sum()/ne
            Dexp=1+(m_-1)*rs+(k_-1)*rd
            P(f'  {name}: exposed {ne} ({ne/n:.3f}); distinct symbols {sy}; m {m_:.1f}; top-5 symbols share of exposed {top5:.3f}; k {k_:.0f}; D_exp {Dexp:.2f}')
            g=S.groupby('dec'); ex=g[f].mean(); n1=g[f].sum().to_numpy(); n0=(g.size()-g[f].sum()).to_numpy(); p0=g.p.mean().to_numpy()
            flag=[int(d) for d,v in zip(ex.index,ex.values) if v<0.05 or v>0.95]
            P('     exposed share by baseline decile: '+' '.join(f'{v:.2f}' for v in ex.values)+f'; flagged deciles (<5% or >95%): {flag}')
            P('     expected events by baseline model, exposed / unexposed per decile: '+' '.join(f'{(n1_*p_):.1f}/{(n0_*p_):.1f}' for n1_,n0_,p_ in zip(n1,n0,p0)))
            fn=lambda rr: np.log(rr)-Z*mh_se(rr,n1.astype(float),n0.astype(float),p0)*np.sqrt(Dexp)
            mde=brentq(fn,1.0001,100) if fn(100)>0 else np.inf; fn1=lambda rr: np.log(rr)-Z*mh_se(rr,n1.astype(float),n0.astype(float),p0)
            mde1=brentq(fn1,1.0001,100) if fn1(100)>0 else np.inf
            P(f'     MDE80 (Holm step 1, z-total {Z}) over baseline, MH RR: at D_exp {mde:.2f}; at D=1 {mde1:.2f}; stop rule RR>2: {"CLOSE" if mde>2 else "continue"}')
    block(np.ones(N,bool),'all analysis rows')
    block(~W.near.to_numpy(),'excluding the last 30d before deliveryDate')
    open(R+'EXT2_report_20261207.txt','w').write('\n'.join(L)); print('\n'.join(L))
