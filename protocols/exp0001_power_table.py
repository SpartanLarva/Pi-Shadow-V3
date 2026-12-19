#!/usr/bin/env python3
"""EXP-0001 power table (protocol §9): COUNTS ONLY. No return is computed or read.
Per symbol x month x (W,q): eligible symbol-days, events, event-days, exclusions (entry volume 0, taker sign 0, no exit row), events on floor r=1."""
import sys, os, numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exp0001_common as C
from exp0001_g_selection import derive
G=10; H=12; COOL=12; WS=(2016,8640); QS=(0.05,0.10,0.20); SL=300000
def work(sym):
    d=C.load(sym,C.MONTHS[:6])
    if d is None: return []
    ot=d.open_time.to_numpy('int64'); slot=ot//SL
    o,h,l,c,v,tb=[d[x].to_numpy(float) for x in ('open','high','low','close','volume','taker_buy_volume')]
    day=(ot//86400000).astype('int64')
    pc=np.concatenate([[c[0]],c[:-1]]); tr=np.maximum(h-l,np.maximum(np.abs(h-pc),np.abs(l-pc)))
    atr=np.convolve(tr,np.ones(14)/14,mode='full')[:len(tr)]
    hour=((ot//3600000)%24).astype(int); wk=(((ot//86400000)+3)%7>=5).astype(float)  # 1970-01-01 is Thu: (day+3)%7 -> Mon=0, Sat=5, Sun=6
    d0=np.datetime64('2026-01-31').astype('datetime64[D]').astype(int)
    rows={}; prev_tick=None; tick_since=None; last_ev={}
    for dd in range(d0, np.datetime64('2026-07-01').astype('datetime64[D]').astype(int)):
        past=(day>=dd-30)&(day<dd)&(v>0)
        if past.sum()<2000: continue
        tk=derive(np.concatenate([o[past],h[past],l[past],c[past]]))
        if tk is None: prev_tick=None; continue
        if tk!=prev_tick: tick_since=dd; prev_tick=tk
        gate=float(np.median(atr[past]))/tk
        if gate<G: continue
        cur=np.where((day==dd)&(v>0))[0]
        if len(cur)==0: continue
        mon=str(np.datetime64(dd,'D'))[:7]
        day_start_slot=dd*288
        for W in WS:
            wmask=(slot>=day_start_slot-W)&(slot<day_start_slot)&(v>0)&(day>=tick_since)
            nfit=int(wmask.sum())
            key=lambda q:(sym,mon,W,q)
            if nfit<0.6*W:
                for q in QS: rows.setdefault(key(q),[0,0,0,0,0,0,0,0])[7]+=1
                continue
            r=np.maximum((h[wmask]-l[wmask])/tk,1.0)
            X=np.column_stack([np.log(v[wmask]),np.eye(24)[hour[wmask]],wk[wmask]])
            y=np.log(r)
            b=np.linalg.lstsq(X,y,rcond=None)[0]
            res=y-X@b
            # event candidates
            Xc=np.column_stack([np.log(v[cur]),np.eye(24)[hour[cur]],wk[cur]])
            rc=np.log(np.maximum((h[cur]-l[cur])/tk,1.0))-Xc@b
            floor_c=((h[cur]-l[cur])/tk<=1.0)
            for q in QS:
                Q=np.quantile(res,q); acc=rows.setdefault(key(q),[0,0,0,0,0,0,0,0]); acc[0]+=1
                lek=last_ev.get((W,q),-10**9)
                for i in np.where(rc<Q)[0]:
                    t=cur[i]
                    if slot[t]-lek<COOL: continue
                    # t+1 must exist in grid
                    j=np.searchsorted(slot,slot[t]+1)
                    if j>=len(slot) or slot[j]!=slot[t]+1 or v[j]<=0: acc[3]+=1; continue
                    k=np.searchsorted(slot,slot[t]+1+H)
                    if k>=len(slot) or slot[k]!=slot[t]+1+H: acc[5]+=1; continue
                    if tb[t]*2-v[t]==0: acc[4]+=1; continue
                    acc[1]+=1; acc[6]+=int(floor_c[i]); lek=slot[t]; acc[2]+=0
                    rows.setdefault(('ed',sym,mon,W,q),set()).add(dd)
                last_ev[(W,q)]=lek
    out=[]
    for k,a in rows.items():
        if k[0]=='ed': continue
        ed=len(rows.get(('ed',)+k,()))
        out.append((k[0],k[1],k[2],k[3],a[0],a[1],ed,a[3],a[4],a[5],a[6],a[7]))
    return out
if __name__=='__main__':
    syms=C.symbols()
    with Pool(6) as p: res=p.map(work,syms,chunksize=2)
    df=pd.DataFrame([r for x in res for r in x],columns=['symbol','month','W','q','eligible_symbol_days','events','event_days','excl_entry_vol0','excl_sign0','excl_no_exit_row','events_on_floor_r1','days_insufficient_fit'])
    df.to_csv('<V3_REPO>/protocols/results/EXP_0001_power_table_20261205.csv',index=False)
    L=[]
    for (W,q),g in df.groupby(['W','q']):
        ed=g.groupby('symbol').event_days.sum()
        L.append(f'W={W} q={q}: events {int(g.events.sum())}, event-days {int(g.event_days.sum())}, symbols with events {int((g.groupby("symbol").events.sum()>0).sum())}, symbols with >=30 event-days {int((ed>=30).sum())}, <30 {int((ed<30).sum())}, excl entry_vol0 {int(g.excl_entry_vol0.sum())}, sign0 {int(g.excl_sign0.sum())}, no_exit {int(g.excl_no_exit_row.sum())}, floor r=1 {int(g.events_on_floor_r1.sum())}, symbol-days eligible {int(g.eligible_symbol_days.sum())}, insufficient-fit days {int(g.days_insufficient_fit.sum())}')
    L.append('events by month (W=2016,q=0.10): '+str(g_ if False else df[(df.W==2016)&(df.q==0.10)].groupby('month').events.sum().to_dict()))
    open('<V3_REPO>/protocols/results/EXP_0001_power_table_summary_20261205.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
