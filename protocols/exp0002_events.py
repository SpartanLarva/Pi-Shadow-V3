#!/usr/bin/env python3
"""EXP-0002/H1 v1.1 event builder (discovery 2026-01-31..2026-07-31, purge: exit slot must be < 2026-08-01). Reads only through data_contract/loader.py.
Outputs events table incl. placebo (kind), BTC-event counts per day, symbol-day eligibility. Does NOT evaluate any statistic."""
import sys, os, time, numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0,'<V3_REPO>/data_contract')
import loader
SL=300000; MONTHS=['2026-0%d'%i for i in range(1,8)]
T=91; K_TRADES=5; GQ=0.80; COOL=12; WIN=8640; QBS=(0.95,0.99); HS=(3,12)
S0=int(np.datetime64('2026-01-01').astype('datetime64[ms]').astype('int64'))//SL
D0=int(np.datetime64('2026-01-31').astype('datetime64[D]').astype(int)); D1=int(np.datetime64('2026-07-31').astype('datetime64[D]').astype(int))
END=int(np.datetime64('2026-08-01').astype('datetime64[ms]').astype('int64'))//SL   # purge: exit slot must be < END
NS=END-S0+20
OUT='<V3_REPO>/protocols/results/'
def grid(d):
    a={k:np.full(NS,np.nan) for k in ('open','close','vol','tc')}
    i=(d.open_time.to_numpy('int64')//SL-S0); ok=(i>=0)&(i<NS); i=i[ok]; d=d[ok]
    a['open'][i]=d.open.to_numpy(float); a['close'][i]=d.close.to_numpy(float); a['vol'][i]=d.volume.to_numpy(float); a['tc'][i]=d['count'].to_numpy(float)
    return a
C=pd.read_csv('<V3_REPO>/data_contract/vision_symbol_month_contract_v1_1_20261206.csv')
def btc():
    b=grid(loader.load('BTCUSDT',MONTHS)); b['r']=np.log(b['close']/b['open']); return b
BT=None
def work(sym):
    global BT
    if BT is None: BT=btc()
    b=BT; d=loader.load(sym,MONTHS)
    if d is None: return None
    a=grid(d); r=np.log(a['close']/a['open'])
    row=C[C.symbol==sym].iloc[0]; ts=int(row.trading_start)//SL if pd.notna(row.trading_start) else None
    if ts is None: return None
    rb=b['r']; rb1=np.concatenate([[np.nan],rb[:-1]]); rb2=np.concatenate([[np.nan,np.nan],rb[:-2]])
    ev=[]; elig=[]; last={}
    for dd in range(D0,D1+1):
        ds=dd*288-S0*0+0; ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0
        if ds-WIN<0: continue
        w=slice(ds-WIN,ds)
        # BTC thresholds from past 30 days (all BTC slots)
        absb=np.abs(rb[w]); absb=absb[np.isfinite(absb)]
        QB={q:np.quantile(absb,q) for q in QBS}; med=np.median(absb)
        # eligibility
        days_since=(ds+S0-ts)/288
        valid=(a['vol'][w]>0)&(b['vol'][w]>0)&np.isfinite(r[w])&np.isfinite(rb[w])&np.isfinite(rb1[w])&np.isfinite(rb2[w])
        tcv=a['tc'][w][a['vol'][w]>0]
        ok=(days_since>=30)&(valid.sum()>=0.6*WIN)&(len(tcv)>0 and np.median(tcv)>=T)
        elig.append((sym,dd,int(ok)))
        if not ok: continue
        X=np.column_stack([np.ones(valid.sum()),rb[w][valid],rb1[w][valid],rb2[w][valid]])
        co=np.linalg.lstsq(X,r[w][valid],rcond=None)[0]; beta=float(co[1:].sum())
        gap_w=r[w][valid]-beta*rb[w][valid]; Qg=np.quantile(np.abs(gap_w),GQ)
        cur=np.arange(ds,ds+288)
        for t in cur:
            if not (a['vol'][t]>0 and a['tc'][t]>=K_TRADES and np.isfinite(rb[t]) and rb[t]!=0): continue
            gap=r[t]-beta*rb[t]
            if not(np.sign(gap)==-np.sign(rb[t]) and abs(gap)>=Qg): continue
            kinds=[]
            for q in QBS:
                if abs(rb[t])>=QB[q]: kinds.append(('event',q))
            if abs(rb[t])<med: kinds.append(('placebo',0.0))
            for kind,q in kinds:
                for H in HS:
                    key=(kind,q,H)
                    if t-last.get(key,-10**9)<COOL: continue
                    e=t+1; x=t+1+H
                    if x>=END-S0 or not(a['vol'][e]>0) or not np.isfinite(a['open'][x]) or not np.isfinite(b['open'][e]) or not np.isfinite(b['open'][x]): continue
                    last[key]=t
                    hz=slice(t+1,x+1); low=float(np.mean(~(a['vol'][hz]>0)|(a['tc'][hz]<K_TRADES)))
                    ev.append((sym,kind,q,H,dd,int(t+S0),beta,float(rb[t]),float(gap),float(np.sign(gap)),float(np.log(a['open'][x]/a['open'][e])),float(np.log(b['open'][x]/b['open'][e])),float(r[t]),low))
    return ev,elig
if __name__=='__main__':
    fam=sorted(C[C.family_v1].symbol.unique()); t0=time.time(); peak=0.0; E=[];L=[]
    with Pool(3) as p:
        for i,res in enumerate(p.imap_unordered(work,fam,chunksize=2)):
            if res: E+=res[0]; L+=res[1]
            if i%25==0: peak=max(peak,os.getloadavg()[0])
    cols=['symbol','kind','q_B','H','day','slot','beta','rb_t','gap','sign_gap','ret_coin','ret_btc','r_coin_t','horizon_low_activity']
    df=pd.DataFrame(E,columns=cols); df.to_parquet(OUT+'EXP_0002_H1_events_discovery.parquet')
    pd.DataFrame(L,columns=['symbol','day','eligible']).to_parquet(OUT+'EXP_0002_H1_eligibility_discovery.parquet')
    open(OUT+'EXP_0002_H1_events_discovery.runinfo','w').write(f'start {time.strftime("%F %T",time.gmtime(t0))}Z end {time.strftime("%F %T",time.gmtime())}Z load_peak_sampled {peak:.1f} rows {len(df)} symbols {len(fam)}\n')
    print(len(df),'rows; load_peak',peak)
