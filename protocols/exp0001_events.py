#!/usr/bin/env python3
"""EXP-0001 event builder WITH returns (protocol §4,§8, amend-1). Discovery window 2026-01-31..2026-06-30, G=10 frozen.
Writes protocols/results/EXP_0001_events_discovery.parquet. Does not evaluate anything."""
import sys, os, time, numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exp0001_common as C
from exp0001_g_selection import derive
G=10; H=12; COOL=12; WS=(2016,8640); QS=(0.05,0.10,0.20); SL=300000
OUT='<V3_REPO>/protocols/results/EXP_0001_events_discovery.parquet'
BTC=None
def btc():
    global BTC
    if BTC is None:
        b=C.load('BTCUSDT',C.MONTHS[:6]); BTC=(b.open_time.to_numpy('int64')//SL, b.open.to_numpy(float))
    return BTC
def work(sym):
    d=C.load(sym,C.MONTHS[:6])
    if d is None: return None
    bs,bo=btc()
    ot=d.open_time.to_numpy('int64'); slot=ot//SL
    o,h,l,c,v,tb=[d[x].to_numpy(float) for x in ('open','high','low','close','volume','taker_buy_volume')]
    day=(ot//86400000).astype('int64')
    pc=np.concatenate([[c[0]],c[:-1]]); tr=np.maximum(h-l,np.maximum(np.abs(h-pc),np.abs(l-pc)))
    atr=np.convolve(tr,np.ones(14)/14,mode='full')[:len(tr)]
    hour=((ot//3600000)%24).astype(int); wk=(((ot//86400000)+3)%7>=5).astype(float)
    prev_tick=None; tick_since=None; last_ev={}; recs=[]
    for dd in range(np.datetime64('2026-01-31').astype(int), np.datetime64('2026-07-01').astype(int)):
        past=(day>=dd-30)&(day<dd)&(v>0)
        if past.sum()<2000: continue
        tk=derive(np.concatenate([o[past],h[past],l[past],c[past]]))
        if tk is None: prev_tick=None; continue
        if tk!=prev_tick: tick_since=dd; prev_tick=tk
        if float(np.median(atr[past]))/tk<G: continue
        cur=np.where((day==dd)&(v>0))[0]
        if len(cur)==0: continue
        ds=dd*288
        for W in WS:
            wm=(slot>=ds-W)&(slot<ds)&(v>0)&(day>=tick_since)
            if wm.sum()<0.6*W: continue
            y=np.log(np.maximum((h[wm]-l[wm])/tk,1.0))
            X=np.column_stack([np.log(v[wm]),np.eye(24)[hour[wm]],wk[wm]])
            b=np.linalg.lstsq(X,y,rcond=None)[0]; res=np.sort(y-X@b)
            Xc=np.column_stack([np.log(v[cur]),np.eye(24)[hour[cur]],wk[cur]])
            rc=np.log(np.maximum((h[cur]-l[cur])/tk,1.0))-Xc@b
            for q in QS:
                Q=np.quantile(res,q); lek=last_ev.get((W,q),-10**9)
                for i in np.where(rc<Q)[0]:
                    t=cur[i]
                    if slot[t]-lek<COOL: continue
                    j=np.searchsorted(slot,slot[t]+1)
                    if j>=len(slot) or slot[j]!=slot[t]+1 or v[j]<=0: continue
                    k=np.searchsorted(slot,slot[t]+1+H)
                    if k>=len(slot) or slot[k]!=slot[t]+1+H: continue
                    sg=np.sign(2*tb[t]-v[t])
                    if sg==0: continue
                    jb=np.searchsorted(bs,slot[t]+1); kb=np.searchsorted(bs,slot[t]+1+H)
                    ok=jb<len(bs) and kb<len(bs) and bs[jb]==slot[t]+1 and bs[kb]==slot[t]+1+H
                    lek=slot[t]
                    recs.append((sym,W,q,dd,int(slot[t]),float(sg),float(np.log(o[k]/o[j])),float(np.log(bo[kb]/bo[jb])) if ok else np.nan,
                                 float(np.searchsorted(res,rc[i])/len(res)),int((h[t]-l[t])/tk<=1.0)))
                last_ev[(W,q)]=lek
    if not recs: return None
    return pd.DataFrame(recs,columns=['symbol','W','q','day','slot','sign','ret','btc_ret','pct','floor_r1'])
if __name__=='__main__':
    t0=time.time(); syms=C.symbols(); peak=0.0; parts=[]
    with Pool(3) as p:
        for i,r in enumerate(p.imap_unordered(work,syms,chunksize=2)):
            if r is not None: parts.append(r)
            if i%25==0: peak=max(peak,os.getloadavg()[0])
    df=pd.concat(parts,ignore_index=True); df.to_parquet(OUT)
    open(OUT+'.runinfo','w').write(f'start {time.strftime("%F %T",time.gmtime(t0))}Z end {time.strftime("%F %T",time.gmtime())}Z load_peak_sampled {peak:.1f} rows {len(df)}\n')
    print(len(df),'events rows; load_peak',peak)
