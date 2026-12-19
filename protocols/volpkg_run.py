#!/usr/bin/env python3
"""VOLPKG-1 run (spec protocols/VOLPKG_1_spec.md, tag VOLPKG-1-spec). Discovery 2026-01-31..06-30 only. Pass 1: market/BTC sums for H in HS5; pass 2: per-symbol candle-level aggregates + episode table."""
import sys, time, json, gzip, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B, abs_h2_market as MK
import multiprocessing as mp
SL=B.SL; S0=B.S0; NS=B.NS; D0=B.D0; D1=B.D1; WIN=B.WIN; HS=(1,3,12,24,48); KS=(2,4,8,16); R=B.R
EDG=np.array([0.5,1,2,4,8,16]); NB=7; G=5; DAY=86400000
EI=json.load(gzip.open('<DATA_ROOT>/exchange_info/2026-12/exchangeInfo_20261206T001030Z.json.gz'))['symbols']
ONB={s['symbol']:s['onboardDate'] for s in EI}; DLV={s['symbol']:(s['deliveryDate'] if s['deliveryDate']<4000000000000 else None) for s in EI}
MS={}; MN={}; BT={}
def shard(syms):
    ms={H:np.zeros(NS) for H in HS}; mn={H:np.zeros(NS) for H in HS}; bt={}
    for s in syms:
        d=loader.load(s,B.MONTHS)
        if d is None: continue
        o=np.full(NS,np.nan); v=np.full(NS,np.nan); i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS); o[i[ok]]=d.open.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]
        for H in HS:
            r=MK.ret(o,v,H); f=np.isfinite(r); ms[H][f]+=r[f]; mn[H][f]+=1
            if s=='BTCUSDT': bt[H]=r
    return ms,mn,bt
def work(sym):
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
    tms=(S0+np.arange(NS)).astype('int64')*SL
    onb=ONB.get(sym); dl=DLV.get(sym)
    dson=(tms-onb)/DAY if onb else np.full(NS,np.inf)
    ttd=(dl-tms)/DAY if dl else np.full(NS,np.nan)
    indel=np.isfinite(ttd)&(ttd>=0)&(ttd<=30)
    elig=np.isfinite(RA)&(v>0)&(tc>=B.K)&(dson>=30)
    Y={}
    for H in HS:
        Rr=MK.ret(o,v,H); f=np.isfinite(Rr)
        with np.errstate(all='ignore'): M=(MS[H]-np.where(f,Rr,0))/(MN[H]-f.astype(float))
        M[(MN[H]-f)<=0]=np.nan
        Y[H]=np.stack([Rr,Rr-M,(Rr-BT[H]) if sym!='BTCUSDT' else np.full(NS,np.nan)])   # raw, mkt, btc
    grp=[np.ones(NS,bool),~indel,indel,(dson>=30)&(dson<60),dson>=60]
    bins=np.searchsorted(EDG,np.where(np.isfinite(RA),RA,0),side='right')
    Nn=np.zeros((G,NB,len(HS),3)); Ss=np.zeros((G,NB,len(HS),3))
    for g in range(G):
        for b in range(NB):
            m=elig&grp[g]&(bins==b)
            if not m.any(): continue
            for hi,H in enumerate(HS):
                for ty in range(3):
                    x=Y[H][ty][m]; x=x[np.isfinite(x)]; Nn[g,b,hi,ty]=len(x); Ss[g,b,hi,ty]=x.sum()
    rows=[]
    mon=((np.datetime64('2026-01-01')+ (np.arange(NS)*5).astype('timedelta64[m]')).astype('datetime64[M]').astype(int))
    for k in KS:
        big=np.isfinite(RA)&(RA>=k); cs=np.concatenate([[0],np.cumsum(big)])   # cs[i]=count in [0,i)
        for t in np.nonzero(elig&big)[0]:
            if t<13 or t+1>=NS: continue
            if cs[t]-cs[t-12]>0: continue          # any >=k candle in t-12..t-1
            if not (v[t+1]>0): continue
            ml=MLR[t]
            row=[sym,k,t,int(tms[t]//DAY),RA[t],lr[t]/ml if ml>0 else np.nan,run[t]/(ml*np.sqrt(13)) if ml>0 else np.nan,int(mon[t]),dson[t],ttd[t]]
            for H in HS:
                for ty in range(3): row.append(Y[H][ty][t])
            rows.append(row)
    return sym,Nn,Ss,rows
if __name__=='__main__':
    t0=time.time(); ctx=mp.get_context('fork'); C=B.C; syms=sorted(C[C.family_v1].symbol.unique())
    with ctx.Pool(3) as p: res=p.map(shard,[syms[i::3] for i in range(3)])
    for H in HS:
        MS[H]=sum(r[0][H] for r in res); MN[H]=sum(r[1][H] for r in res); BT[H]=[r[2][H] for r in res if H in r[2]][0]
    print('pass1',time.time()-t0,flush=True)
    es=sorted(s for s in B.GD if s in B.FAM); out=[]; rows=[]
    with ctx.Pool(3) as p:
        for r in p.imap_unordered(work,es,chunksize=2):
            if r: out.append(r[:3]); rows+=r[3]
    cols=['symbol','k','slot','day','ratio','zt','zrun','month','dson','ttd']+[f'y{ty}_{H}' for H in HS for ty in ('raw','mkt','btc')]
    E=pd.DataFrame(rows,columns=cols); E.to_parquet(R+'VOLPKG1_episodes_20261207.parquet')
    sy=[x[0] for x in out]; np.savez_compressed(R+'VOLPKG1_candle_agg_20261207.npz',syms=np.array(sy),N=np.stack([x[1] for x in out]),S=np.stack([x[2] for x in out]))
    print('symbols',len(out),'episodes',E.groupby('k').size().to_dict(),'time',time.time()-t0)
