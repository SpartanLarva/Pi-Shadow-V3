#!/usr/bin/env python3
"""Absorption-H2 PRE-REGISTRATION COUNT ONLY (no forward returns read). Candidate definition (from chat, unregistered):
event = candle t with |imb_t|>=q-quantile of own |imb| over past 8640 slots, imb=2*tb/v-1, sign(imb)*log(close/open)<=0, trade_count>=5,
symbol-day passes EXP-0001 gate (G=10 frozen) and 30d median trade_count>=91, cooldown 12. Counts events, event-days, overlap with EXP-0001 events (same symbol,slot).
Only 2026-01-31..06-30 read through loader."""
import sys, os, time, numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0,'<V3_REPO>/data_contract'); import loader
SL=300000; MONTHS=['2026-0%d'%i for i in range(1,7)]; WIN=8640; T=91; K=5; COOL=12; H=12; QS=(0.95,0.99)
S0=int(np.datetime64('2026-01-01').astype('datetime64[ms]').astype('int64'))//SL
D0=int(np.datetime64('2026-01-31').astype('datetime64[D]').astype(int)); D1=int(np.datetime64('2026-06-30').astype('datetime64[D]').astype(int))
R='<V3_REPO>/protocols/results/'
NS=int(np.datetime64('2026-07-01').astype('datetime64[ms]').astype('int64'))//SL-S0+30
G=pd.read_csv(R+'EXP_0001_gate_by_symbol_day.csv'); G['d']=pd.to_datetime(G.day).values.astype('datetime64[D]').astype(int)
GD={s:set(g.d) for s,g in G.groupby('symbol')}
E1=pd.read_parquet(R+'EXP_0001_events_discovery.parquet',columns=['symbol','slot']).drop_duplicates()
E1S={s:np.sort(g.slot.to_numpy()) for s,g in E1.groupby('symbol')}
C=pd.read_csv('<V3_REPO>/data_contract/vision_symbol_month_contract_v1_1_20261206.csv'); FAM=set(C[C.family_v1].symbol)
def cool(t):
    keep=[]; last=-10**9
    for i,x in enumerate(t.tolist()):
        if x-last>=COOL: keep.append(i); last=x
    return np.array(keep,dtype=int)
def work(sym):
    d=loader.load(sym,MONTHS)
    if d is None or sym not in GD: return None
    a={k:np.full(NS,np.nan) for k in ('o','c','v','tc','tb')}
    i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS); i=i[ok]; d=d[ok]
    a['o'][i]=d.open.to_numpy(float); a['c'][i]=d.close.to_numpy(float); a['v'][i]=d.volume.to_numpy(float); a['tc'][i]=d['count'].to_numpy(float); a['tb'][i]=d.taker_buy_volume.to_numpy(float)
    imb=2*a['tb']/a['v']-1; ar=np.abs(imb); sr=np.sign(imb)*np.log(a['c']/a['o'])
    out={}; ev={q:[] for q in QS}; pl=[]; elig_candles=[]
    for dd in range(D0,D1+1):
        if dd not in GD[sym]: continue
        ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0; w=slice(ds-WIN,ds)
        v=a['v'][w]; m=v>0
        if m.sum()<0.6*WIN or np.median(a['tc'][w][m])<T: continue
        x=ar[w][m]; Qs={q:np.quantile(x,q) for q in QS}; med=np.median(x)
        cur=np.arange(ds,ds+288); base=(a['v'][cur]>0)&(a['tc'][cur]>=K)&np.isfinite(imb[cur])&(imb[cur]!=0)
        elig_candles.append(cur[base]+S0)
        for q in QS:
            sel=cur[base&(ar[cur]>=Qs[q])&(sr[cur]<=0)]
            ev[q].append(np.column_stack([sel,np.full(len(sel),dd),np.sign(imb[sel])]))
        sel=cur[base&(ar[cur]<med)&(sr[cur]<=0)]; pl.append(np.column_stack([sel,np.full(len(sel),dd),np.sign(imb[sel])]))
    def post(L):
        if not L: return np.zeros((0,3))
        A=np.vstack(L)
        if len(A)==0: return A
        t=A[:,0].astype(int); k=cool(t); A=A[k]; t=A[:,0].astype(int)
        v=(a['v'][np.minimum(t+1,NS-1)]>0)&np.isfinite(a['o'][np.minimum(t+1+H,NS-1)])&(t+1+H<NS)
        return A[v]
    res={q:post(ev[q]) for q in QS}; pls=post(pl)
    ec=np.concatenate(elig_candles) if elig_candles else np.array([],dtype=int)
    s1=E1S.get(sym,np.array([],dtype=np.int64))
    ov={q:int(np.isin(res[q][:,0].astype(int)+S0,s1).sum()) for q in QS}
    base_ev=int(np.isin(ec,s1).sum())
    return sym,{q:(len(res[q]),len(np.unique(res[q][:,1])) if len(res[q]) else 0,int((res[q][:,2]>0).sum()),ov[q]) for q in QS},(len(pls),),len(ec),base_ev
if __name__=='__main__':
    syms=sorted(s for s in GD if s in FAM); t0=time.time(); rows=[]; peak=0
    with Pool(3) as p:
        for i,r in enumerate(p.imap_unordered(work,syms,chunksize=2)):
            if r: rows.append(r)
            if i%25==0: peak=max(peak,os.getloadavg()[0])
    lines=[f'symbols (family_v1 ∩ EXP-0001 gate) {len(syms)}, with data {len(rows)}; load_peak {peak:.1f}; window 2026-01-31..06-30; NO forward returns read']
    ec=sum(r[3] for r in rows); be=sum(r[4] for r in rows)
    lines.append(f'eligible candles (gate day, 30d median trades>={T}, trades>={K}, imbalance!=0): {ec}; of them EXP-0001 event candles (any of 6 variants): {be} = {be/ec:.4f} (base rate)')
    for q in QS:
        n=sum(r[1][q][0] for r in rows); ds=[r[1][q][1] for r in rows]; buy=sum(r[1][q][2] for r in rows); ov=sum(r[1][q][3] for r in rows)
        s30=sum(1 for x in ds if x>=30)
        lines.append(f'q={q}: events {n}; buy-imbalance events {buy} ({buy/max(n,1):.3f}); symbols with events {sum(1 for x in ds if x>0)}, with >=30 event-days {s30}; overlap with EXP-0001 events (same symbol,slot): {ov} = {ov/max(n,1):.4f} of H2 events; enrichment vs base rate {ov/max(n,1)/(be/ec):.2f}x; share of EXP-0001-union candles that are H2 events: {ov/max(be,1):.4f}')
    pn=sum(r[2][0] for r in rows); lines.append(f'placebo candidates (|imb|<own median, signed ret<=0, same filters, cooldown 12): {pn}')
    open(R+'ABS_H2_overlap_count_20261206.txt','w').write('\n'.join(lines)+'\n'); print('\n'.join(lines)); print(time.time()-t0)
