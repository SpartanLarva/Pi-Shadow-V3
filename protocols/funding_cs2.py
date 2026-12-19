#!/usr/bin/env python3
"""FUNDING-CS-2 (spec protocols/FUNDING_CS_2_spec.md, tag FUNDING-CS-2-spec). Variance decomposition only; no mean spread printed."""
import sys, time, numpy as np, pandas as pd, multiprocessing as mp
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B
R=B.R; SL=B.SL; S0=B.S0; NS=B.NS; K=B.K
DA=int(np.datetime64('2026-01-01').astype('datetime64[D]').astype(int)); LASTD=int(np.datetime64('2026-06-29').astype('datetime64[D]').astype(int))
def work(sym):
    d=loader.load(sym,B.MONTHS)
    if d is None: return None
    o=np.full(NS,np.nan); v=np.full(NS,np.nan); tc=np.full(NS,np.nan); i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS)
    o[i[ok]]=d.open.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]; tc[i[ok]]=d['count'].to_numpy(float)[ok]
    y=np.full(LASTD-DA+1,np.nan)
    for k,dd in enumerate(range(DA,LASTD+1)):
        t0=(dd-DA)*288+1
        if not (v[t0]>0 and tc[t0]>=K and np.isfinite(o[t0])): continue
        w=o[t0+1:t0+289]; f=np.where(np.isfinite(w))[0]
        if len(f): y[k]=np.log(w[f[-1]]/o[t0])*1e4
    return sym,y
if __name__=='__main__':
    t0=time.time(); fam=sorted(set(B.C[B.C.family_v1].symbol))
    with mp.get_context('fork').Pool(3) as p: res=[x for x in p.imap_unordered(work,fam,chunksize=4) if x]
    syms=[s for s,_ in res]; Y=np.array([y for _,y in res]).T; ND=Y.shape[0]; ix={s:i for i,s in enumerate(syms)}
    m=np.nanmean(Y,axis=1)
    BETA=np.full(Y.shape,np.nan)
    for k in range(30,ND):
        yw=Y[k-30:k]; mw=m[k-30:k][:,None]*np.ones((1,Y.shape[1])); val=np.isfinite(yw)&np.isfinite(mw); n=val.sum(0)
        with np.errstate(all='ignore'):
            my=np.where(val,yw,0).sum(0)/n; mm=np.where(val,mw,0).sum(0)/n
            cov=(np.where(val,yw-my,0)*np.where(val,mw-mm,0)).sum(0); vm=(np.where(val,mw-mm,0)**2).sum(0)
            b=cov/vm
        b[n<20]=np.nan; BETA[k]=b
    S=pd.read_parquet(R+'FUNDING_SIGNAL_rows_20261207.parquet'); S=S[(S.n>0)&(S.day<=LASTD)]
    g=S.groupby('day'); S=S.join(g.S.quantile(.2).rename('q20'),on='day').join(g.S.quantile(.8).rename('q80'),on='day')
    S['leg']=np.where(S.S<S.q20,'lo',np.where(S.S>S.q80,'hi',''))
    D=[];SYS=[];DB=[];M=[];TOP1=[];TOP3=[];TOPLEG=[];TOPABS=[];DN1=[];DN3=[];LO=[];HI=[];COV=[0,0];BN=[0,0];C50=0
    for dd,x in S.groupby('day'):
        k=dd-DA; row=Y[k]; leg={}
        for l in ('lo','hi'):
            xs=x[x.leg==l].symbol.to_numpy(); idx=[ix[s] for s in xs if s in ix and np.isfinite(row[ix[s]])]; leg[l]=idx
        if len(leg['lo'])<10 or len(leg['hi'])<10: continue
        lo=np.nanmean(row[leg['lo']]); hi=np.nanmean(row[leg['hi']]); D.append(lo-hi); LO.append(lo); HI.append(hi)
        bl=BETA[k][leg['lo']]; bh=BETA[k][leg['hi']]; COV[0]+=np.isfinite(bl).sum()+np.isfinite(bh).sum(); COV[1]+=len(bl)+len(bh)
        db=np.nanmean(bl)-np.nanmean(bh); DB.append(db); M.append(m[k]); SYS.append(db*m[k])
        c=np.concatenate([row[leg['lo']]/len(leg['lo']),-row[leg['hi']]/len(leg['hi'])]); lab=np.array([0]*len(leg['lo'])+[1]*len(leg['hi']))
        o=np.argsort(-np.abs(c)); sq=(c**2).sum(); TOP1.append(c[o[0]]**2/sq); TOP3.append((c[o[:3]]**2).sum()/sq); TOPLEG.append(lab[o[0]]); TOPABS.append(abs(row[(leg['lo']+leg['hi'])[o[0]]]))
        DN1.append(D[-1]-c[o[0]]); DN3.append(D[-1]-c[o[:3]].sum()); C50+=abs(c[o[0]])>50
    D=np.array(D);SYS=np.array(SYS);RES=D-SYS;DB=np.array(DB);M=np.array(M);LO=np.array(LO);HI=np.array(HI)
    v=lambda a:np.var(a,ddof=1)
    L=[];P=L.append; P(f'FUNDING-CS-2 (variance only; days {len(D)}; universe symbols {len(syms)}; time {time.time()-t0:.0f}s)')
    P(f'1. var(D) {v(D):.0f} (sd {np.sqrt(v(D)):.1f}); var(dbeta*m) {v(SYS):.0f} (sd {np.sqrt(v(SYS)):.1f}); var(resid) {v(RES):.0f} (sd {np.sqrt(v(RES)):.1f}); shares: sys {v(SYS)/v(D):.3f}, resid {v(RES)/v(D):.3f}, 2cov {2*np.cov(SYS,RES)[0,1]/v(D):.3f}')
    P(f'   sd(m) {np.sqrt(v(M)):.1f} bps; mean |dbeta| {np.mean(np.abs(DB)):.3f}; sd(dbeta) {np.sqrt(v(DB)):.3f}; sd lower leg {np.sqrt(v(LO)):.1f}; sd upper leg {np.sqrt(v(HI)):.1f}; corr(legs) {np.corrcoef(LO,HI)[0,1]:.3f}; corr(D, m) {np.corrcoef(D,M)[0,1]:+.3f}')
    P(f'2. concentration: top-1 share of sum c^2 per day median {np.median(TOP1):.3f} p90 {np.percentile(TOP1,90):.3f}; top-3 median {np.median(TOP3):.3f} p90 {np.percentile(TOP3,90):.3f}; top-1 coin in lower leg on {1-np.mean(TOPLEG):.3f} of days, upper leg {np.mean(TOPLEG):.3f}')
    P(f'   |y| of top-1 coin: median {np.median(TOPABS):.0f} bps, p90 {np.percentile(TOPABS,90):.0f}; days with |c_top1|>50 bps: {C50} of {len(D)}')
    P(f'   sd of D without top-1 coin contribution {np.sqrt(v(np.array(DN1))):.1f}; without top-3 {np.sqrt(v(np.array(DN3))):.1f} (sd of D {np.sqrt(v(D)):.1f})')
    P(f'3. beta coverage in legs: {COV[0]/COV[1]:.3f} of symbol-days')
    open(R+'FUNDING_CS2_report_20261207.txt','w').write('\n'.join(L)); print('\n'.join(L))
