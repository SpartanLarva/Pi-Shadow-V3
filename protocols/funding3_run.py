#!/usr/bin/env python3
"""FUNDING-3 (spec protocols/FUNDING_3_spec.md, tag FUNDING-3-spec). Jan-Jun discovery only."""
import sys, time, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B, abs_h2_market as MK, volpkg_run as V, funding_lines as FL
import multiprocessing as mp
SL=B.SL; S0=B.S0; NS=B.NS; D0=B.D0; D1=B.D1; WIN=B.WIN; R=B.R; DAY=V.DAY
def work3(sym):
    S=FL.settlements(sym)
    if S is None: return None
    for c in ('elig','y_pre','y_post','y_mid','y_first','y_late'): S[c]=np.nan if c!='elig' else False
    d=loader.load(sym,B.MONTHS)
    if d is None or sym not in B.GD: return S
    o=np.full(NS,np.nan); v=np.full(NS,np.nan); tc=np.full(NS,np.nan)
    i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS); o[i[ok]]=d.open.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]; tc[i[ok]]=d['count'].to_numpy(float)[ok]
    RA=np.full(NS,np.nan)
    for dd in range(D0,D1+1):
        if dd not in B.GD[sym]: continue
        ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0; w=slice(ds-WIN,ds); vw=v[w]; m=vw>0
        if m.sum()<0.6*WIN or np.median(tc[w][m])<B.T: continue
        RA[ds:ds+288]=1.0
    tms=(S0+np.arange(NS)).astype('int64')*SL; onb=V.ONB.get(sym); dson=(tms-onb)/DAY if onb else np.full(NS,np.inf)
    el=np.isfinite(RA)&(v>0)&(tc>=B.K)&(dson>=30)
    U={}
    for H in (1,11,12):
        Rr=MK.ret(o,v,H); f=np.isfinite(Rr)
        with np.errstate(all='ignore'): M=(V.MS[H]-np.where(f,Rr,0))/(V.MN[H]-f.astype(float))
        M[(V.MN[H]-f)<=0]=np.nan; U[H]=(Rr-M)*1e4
    s=S.slot.to_numpy(); iv=S.interval.to_numpy(); sc=np.clip(s,100,NS-14)
    ok2=(s>=100)&(s<NS-13)&(S.off.to_numpy()<=60000)&el[sc]
    S['elig']=ok2
    S['y_post']=np.where(ok2,U[12][sc-1],np.nan); S['y_pre']=np.where(ok2,U[12][sc-13],np.nan); S['y_first']=np.where(ok2,U[1][sc-1],np.nan); S['y_late']=np.where(ok2,U[11][sc],np.nan)
    p=sc-(6*np.where(np.isfinite(iv),iv,0)).astype(int); pc=np.clip(p,13,NS-14); okp=ok2&np.isin(iv,(4,8))&(p>=13)&el[pc]
    S['y_mid']=np.where(okp,U[12][pc-1],np.nan)
    return S
if __name__=='__main__':
    t0=time.time(); ctx=mp.get_context('fork'); syms=sorted(B.C[B.C.family_v1].symbol.unique()); V.HS=(1,11,12)
    with ctx.Pool(3) as p: res=p.map(V.shard,[syms[i::3] for i in range(3)])
    for H in V.HS:
        V.MS[H]=sum(r[0][H] for r in res); V.MN[H]=sum(r[1][H] for r in res)
    with ctx.Pool(3) as p: parts=[x for x in p.imap_unordered(work3,syms,chunksize=4) if x is not None]
    X=pd.concat(parts,ignore_index=True); X['month']=pd.to_datetime(X.t,unit='ms').dt.strftime('%Y-%m'); X['day']=(X.t//DAY).astype(int)
    X.to_parquet(R+'FUNDING3_rows_20261207.parquet'); print(len(X),int(X.elig.sum()),int(X.y_mid.notna().sum()),int(X.y_late.notna().sum()),time.time()-t0)
