#!/usr/bin/env python3
"""FUNDING-1 part B (spec protocols/FUNDING_1_spec.md, tag FUNDING-1-spec). Jan-Jun discovery. Condition = PREVIOUS settlement's rate only (causal). Windows pre=open[s-12]->open[s], post=open[s]->open[s+12], label vs equal-weight market ex-symbol."""
import sys, os, glob, time, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B, abs_h2_market as MK, volpkg_run as V
import multiprocessing as mp
SL=B.SL; S0=B.S0; NS=B.NS; D0=B.D0; D1=B.D1; WIN=B.WIN; R=B.R; DAY=V.DAY; FD='<DATA_ROOT>/vision_funding'
EDG=np.array([-2,0.5,1.5,5,10]); BN=['<-2','[-2,0.5)','[0.5,1.5)','[1.5,5)','[5,10)','>=10']
def settlements(sym):
    df=loader.load_funding(sym,['2026-0%d'%m for m in range(1,7)])   # guarded loader (data-contract v1.2)
    if df is None: return None
    t=df.calc_time.to_numpy('int64'); r=df.last_funding_rate.to_numpy(float)*1e4   # bps per settlement
    iv=np.full(len(t),np.nan); iv[1:]=np.round(np.diff(t)/3.6e6)
    ivp=np.full(len(t),np.nan); ivp[1:]=iv[:-1]; ivp[0]=np.nan
    rp=np.full(len(t),np.nan); rp[1:]=r[:-1]
    r8p=np.where((ivp>0)&(ivp<=12),rp*8/ivp,np.nan)
    sl=np.round(t/SL).astype('int64'); off=np.abs(t-sl*SL)
    return pd.DataFrame(dict(symbol=sym,t=t,slot=sl-S0,off=off,rate=r,interval=iv,r8prev=r8p,rateprev=rp,ivprev=ivp))
def work(sym):
    S=settlements(sym)
    if S is None: return None
    d=loader.load(sym,B.MONTHS)
    if d is None or sym not in B.GD: S['elig']=False; S['y_pre']=np.nan; S['y_post']=np.nan; return S
    o=np.full(NS,np.nan); v=np.full(NS,np.nan); tc=np.full(NS,np.nan); lr=np.full(NS,np.nan)
    i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS); o[i[ok]]=d.open.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]; tc[i[ok]]=d['count'].to_numpy(float)[ok]; cl=np.full(NS,np.nan); cl[i[ok]]=d.close.to_numpy(float)[ok]
    with np.errstate(all='ignore'): lr=np.log(cl/o)
    RA=np.full(NS,np.nan)
    for dd in range(D0,D1+1):
        if dd not in B.GD[sym]: continue
        ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0; w=slice(ds-WIN,ds); vw=v[w]; m=vw>0
        if m.sum()<0.6*WIN or np.median(tc[w][m])<B.T: continue
        RA[ds:ds+288]=1.0
    tms=(S0+np.arange(NS)).astype('int64')*SL; onb=V.ONB.get(sym); dson=(tms-onb)/DAY if onb else np.full(NS,np.inf)
    el=np.isfinite(RA)&(v>0)&(tc>=B.K)&(dson>=30)
    Rr=MK.ret(o,v,12); f=np.isfinite(Rr)
    with np.errstate(all='ignore'): M=(V.MS[12]-np.where(f,Rr,0))/(V.MN[12]-f.astype(float))
    M[(V.MN[12]-f)<=0]=np.nan; U=Rr-M
    s=S.slot.to_numpy(); ok2=(s>=13)&(s<NS-13)&(S.off.to_numpy()<=60000)
    sc=np.clip(s,13,NS-14)
    S['elig']=ok2&el[sc]
    S['y_post']=np.where(S.elig,U[sc-1],np.nan)*1e4      # open[s]->open[s+12]
    S['y_pre']=np.where(S.elig,U[sc-13],np.nan)*1e4      # open[s-12]->open[s]
    S['y_post_raw']=np.where(S.elig,Rr[sc-1],np.nan)*1e4
    return S
def boot(cl,x,B_=2000,rng=np.random.default_rng(20261210)):
    u,inv=np.unique(cl,return_inverse=True); n=np.bincount(inv); s=np.bincount(inv,weights=x); m=len(u)
    idx=rng.integers(0,m,(B_,m)); mm=s[idx].sum(1)/n[idx].sum(1); return np.percentile(mm,[2.5,97.5])
if __name__=='__main__':
    t0=time.time(); ctx=mp.get_context('fork'); syms=sorted(B.C[B.C.family_v1].symbol.unique())
    with ctx.Pool(3) as p: res=p.map(V.shard,[syms[i::3] for i in range(3)])
    for H in V.HS:
        V.MS[H]=sum(r[0][H] for r in res); V.MN[H]=sum(r[1][H] for r in res); V.BT[H]=[r[2][H] for r in res if H in r[2]][0]
    with ctx.Pool(3) as p: parts=[x for x in p.imap_unordered(work,syms,chunksize=4) if x is not None]
    X=pd.concat(parts,ignore_index=True); X['month']=pd.to_datetime(X.t,unit='ms').dt.strftime('%Y-%m'); X['rate8']=X.rate*8/X.interval
    X.to_parquet(R+'FUNDING1_settlements_20261207.parquet'); L=[]; P=L.append
    P(f'FUNDING-1 part B (Jan-Jun discovery). symbols {X.symbol.nunique()}, settlement rows {len(X)}, price-eligible {int(X.elig.sum())}, off>60s rows {int((X.off>60000).sum())}')
    P('\nLINE 1: rate distribution (bps per settlement; r8 = bps per 8h-equivalent)')
    q=lambda a,p: np.nanpercentile(a,p)
    def dist(a): return f'n={a.notna().sum():8d} median {a.median():+6.2f} p1 {q(a,1):+7.2f} p5 {q(a,5):+6.2f} p95 {q(a,95):+6.2f} p99 {q(a,99):+7.2f}  share |x|>10bps {(a.abs()>10).mean():.4f}  share x>10 {(a>10).mean():.4f} share x<-10 {(a<-10).mean():.4f}'
    P(' all settlements   per-settlement: '+dist(X.rate)); P(' all settlements   r8          : '+dist(X.rate8))
    for iv,g in X.groupby('interval'):
        if len(g)>200: P(f' interval {int(iv)}h per-settl: '+dist(g.rate))
    for m,g in X.groupby('month'): P(f' month {m} per-settl: '+dist(g.rate))
    P(f' independent settlement moments (distinct slots): {X.slot.nunique()}; with price-eligible rows: {X[X.elig].slot.nunique()}')
    P('\nLINE 2: price vs market around settlement by PREVIOUS r8 bin (bps; cluster = settlement moment). rate_s = actual rate at the settlement (descriptive, not known at t)')
    E=X[X.elig&X.r8prev.notna()&X.y_post.notna()&X.y_pre.notna()].copy(); E['bin']=np.searchsorted(EDG,E.r8prev.to_numpy(),side='right')
    P(f' eligible rows with prior rate: {len(E)}, moments {E.slot.nunique()}')
    P(' bin        rows  moments  mean r8prev  y_pre   y_post [CI moment]          y_post_raw  rate_s   short gross  long gross')
    rows=[]
    for b in range(6):
        g=E[E.bin==b]
        if len(g)==0: continue
        ci=boot(g.slot.to_numpy(),g.y_post.to_numpy()); cip=boot(g.slot.to_numpy(),g.y_pre.to_numpy()); mp_=g.y_post.mean(); rs=g.rate.mean()
        P(f' {BN[b]:10s} {len(g):6d} {g.slot.nunique():6d}  {g.r8prev.mean():+9.2f}  {g.y_pre.mean():+6.2f}[{cip[0]:+5.1f},{cip[1]:+5.1f}] {mp_:+6.2f} [{ci[0]:+6.2f},{ci[1]:+6.2f}]   {g.y_post_raw.mean():+7.2f}   {rs:+6.2f}   {rs-mp_:+8.2f}    {-rs+mp_:+8.2f}')
        rows.append((b,len(g),g.slot.nunique(),mp_,(ci[1]-ci[0])/3.92))
    g=E; P(f' ALL        {len(g):6d} {g.slot.nunique():6d}  {g.r8prev.mean():+9.2f}  {g.y_pre.mean():+6.2f}  {g.y_post.mean():+6.2f}   {g.y_post_raw.mean():+7.2f}   {g.rate.mean():+6.2f}')
    P(' short gross = rate_s - y_post (applies to r8prev>=1.5); long gross = -rate_s + y_post (applies to r8prev<-2); bps, no fees, not PnL; fee reference 10 bps per coin round trip')
    P('\nMDE80 for 122 days on y_post by bin (SE from moment-cluster bootstrap on Jan31-Jun30 = 151 days): 3.08*SE*sqrt(151/122) bps')
    for b,n,m,mean,se in rows: P(f' {BN[b]:10s} SE {se:.2f}  MDE80 {3.08*se*np.sqrt(151/122):.1f}  (moments {m})')
    open(R+'FUNDING1_lines_20261207.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print(time.time()-t0)
