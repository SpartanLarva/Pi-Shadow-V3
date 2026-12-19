#!/usr/bin/env python3
"""VOLPKG-2 (spec protocols/VOLPKG_2_spec.md, tag VOLPKG-2-spec). Jan-Jun discovery only."""
import sys, time, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import volpkg_run as V, abs_h2_placebo_count as B, abs_h2_market as MK, loader
import multiprocessing as mp
SL=B.SL; S0=B.S0; NS=B.NS; D0=B.D0; D1=B.D1; WIN=B.WIN; R=B.R; DAY=V.DAY
ZB=np.array([-4,-1,1,4]); LAB=[('mkt',12),('btc',12),('mkt',48),('btc',48)]; ND=D1-D0+1
def work2(sym):
    d=loader.load(sym,B.MONTHS)
    if d is None or sym not in B.GD: return None
    o=np.full(NS,np.nan); c=np.full(NS,np.nan); v=np.full(NS,np.nan); tc=np.full(NS,np.nan)
    i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS); o[i[ok]]=d.open.to_numpy(float)[ok]; c[i[ok]]=d.close.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]; tc[i[ok]]=d['count'].to_numpy(float)[ok]
    with np.errstate(all='ignore'): lr=np.log(c/o); run=np.full(NS,np.nan); run[12:]=np.log(c[12:]/o[:-12])
    RA=np.full(NS,np.nan); MLR=np.full(NS,np.nan)
    for dd in range(D0,D1+1):
        if dd not in B.GD[sym]: continue
        ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0; w=slice(ds-WIN,ds); vw=v[w]; m=vw>0
        if m.sum()<0.6*WIN or np.median(tc[w][m])<B.T: continue
        mv=np.median(vw[m]); cur=np.arange(ds,ds+288); RA[cur]=v[cur]/mv; MLR[cur]=np.median(np.abs(lr[w][m]))
    tms=(S0+np.arange(NS)).astype('int64')*SL; onb=V.ONB.get(sym); dson=(tms-onb)/DAY if onb else np.full(NS,np.inf)
    elig=np.isfinite(RA)&(v>0)&(tc>=B.K)&(dson>=30)
    with np.errstate(all='ignore'): zt=lr/MLR; zr=run/(MLR*np.sqrt(13))
    pm=elig&(RA<2)&np.isfinite(zt)&np.isfinite(zr)
    cell=np.searchsorted(ZB,np.where(np.isfinite(zt),zt,0),side='right')*5+np.searchsorted(ZB,np.where(np.isfinite(zr),zr,0),side='right')
    day=(tms//DAY)-D0
    Nn=np.zeros((ND,25,4)); Ss=np.zeros((ND,25,4)); sel=np.nonzero(pm)[0]
    for li,(ty,H) in enumerate(LAB):
        Rr=MK.ret(o,v,H); f=np.isfinite(Rr)
        with np.errstate(all='ignore'): M=(V.MS[H]-np.where(f,Rr,0))/(V.MN[H]-f.astype(float))
        M[(V.MN[H]-f)<=0]=np.nan
        if ty=='mkt': y=Rr-M
        else: y=(Rr-V.BT[H]) if sym!='BTCUSDT' else np.full(NS,np.nan)
        ys=y[sel]; g=np.isfinite(ys); idx=(day[sel][g]*25+cell[sel][g])
        Nn[:,:,li]+=np.bincount(idx,minlength=ND*25).reshape(ND,25); Ss[:,:,li]+=np.bincount(idx,weights=ys[g],minlength=ND*25).reshape(ND,25)
    return Nn,Ss
if __name__=='__main__':
    t0=time.time(); ctx=mp.get_context('fork'); syms=sorted(B.C[B.C.family_v1].symbol.unique())
    with ctx.Pool(3) as p: res=p.map(V.shard,[syms[i::3] for i in range(3)])
    for H in V.HS:
        V.MS[H]=sum(r[0][H] for r in res); V.MN[H]=sum(r[1][H] for r in res); V.BT[H]=[r[2][H] for r in res if H in r[2]][0]
    es=sorted(s for s in B.GD if s in B.FAM); PN=np.zeros((ND,25,4)); PS=np.zeros((ND,25,4)); n=0
    with ctx.Pool(3) as p:
        for r in p.imap_unordered(work2,es,chunksize=2):
            if r: PN+=r[0]; PS+=r[1]; n+=1
    E=pd.read_parquet(R+'VOLPKG1_episodes_20261207.parquet'); E=E[E.k==16]; E=E[np.isfinite(E.zt)&np.isfinite(E.zrun)]
    cell=np.searchsorted(ZB,E.zt.to_numpy(),side='right')*5+np.searchsorted(ZB,E.zrun.to_numpy(),side='right'); day=E.day.to_numpy()-D0
    EN=np.zeros((ND,25,4)); ES=np.zeros((ND,25,4))
    for li,(ty,H) in enumerate(LAB):
        y=E[f'y{ty}_{H}'].to_numpy(float); g=np.isfinite(y); idx=day[g]*25+cell[g]
        EN[:,:,li]+=np.bincount(idx,minlength=ND*25).reshape(ND,25); ES[:,:,li]+=np.bincount(idx,weights=y[g],minlength=ND*25).reshape(ND,25)
    mon=pd.to_datetime(np.arange(D0,D1+1),unit='D').strftime('%Y-%m').to_numpy()
    np.savez_compressed(R+'VOLPKG2_cells_20261207.npz',PN=PN,PS=PS,EN=EN,ES=ES,mon=mon,days=np.arange(D0,D1+1))
    print('symbols',n,'events',int(EN[:,:,0].sum()),'placebo candles',int(PN[:,:,0].sum()),time.time()-t0)
