#!/usr/bin/env python3
"""Absorption-H2 (def B) placebo availability, COUNTING ONLY, 2026-01-31..06-30, no forward returns.
Event: |2tb-v|/median_{past30d}(v) in own top-q; sign(imb)*log(c/o)<=0; trades>=5; gate G=10; 30d median trades>=91; cooldown 12; entry valid for H=12.
Placebo candidate: same eligibility, |imb|<own past-30d median of |imb|, sign(imb)*log(c/o)<=0, not within t..t+12 after a real event (same symbol, same q), cooldown 12.
Bins (fixed here, before any return is read): volume ratio vr=v/median30d(v): [0,2),[2,4),[4,8),[8,16),[16,inf); return z=-sign(imb)*log(c/o)/median30d|log(c/o)|: [0,.5),[.5,1),[1,2),[2,4),[4,inf)."""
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
C=pd.read_csv('<V3_REPO>/data_contract/vision_symbol_month_contract_v1_1_20261206.csv'); FAM=set(C[C.family_v1].symbol)
VE=np.array([2,4,8,16]); RE=np.array([.5,1,2,4])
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
    with np.errstate(all='ignore'):
        imb=2*a['tb']/a['v']-1; net=np.abs(2*a['tb']-a['v']); lr=np.log(a['c']/a['o']); sr=np.sign(imb)*lr
    ev={q:[] for q in QS}; pl={q:[] for q in QS}
    for dd in range(D0,D1+1):
        if dd not in GD[sym]: continue
        ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0; w=slice(ds-WIN,ds)   # window strictly before the day: median excludes candle t
        v=a['v'][w]; m=v>0
        if m.sum()<0.6*WIN or np.median(a['tc'][w][m])<T: continue
        mv=np.median(v[m]); mlr=np.median(np.abs(lr[w][m])); medimb=np.median(np.abs(imb[w][m])); xb=net[w][m]/mv
        cur=np.arange(ds,ds+288); base=(a['v'][cur]>0)&(a['tc'][cur]>=K)&np.isfinite(imb[cur])&(imb[cur]!=0)&(sr[cur]<=0)
        vr=a['v'][cur]/mv; rz=-sr[cur]/mlr if mlr>0 else np.full(288,np.nan)
        vb=np.searchsorted(VE,vr,side='right'); rb=np.searchsorted(RE,rz,side='right')
        for q in QS:
            Q=np.quantile(xb,q); e=base&(net[cur]/mv>=Q); p=base&(np.abs(imb[cur])<medimb)
            for L,mask in ((ev[q],e),(pl[q],p)):
                s=np.nonzero(mask&np.isfinite(rz))[0]
                if len(s): L.append(np.column_stack([cur[s],np.full(len(s),dd),vb[s],rb[s]]))
    out={}
    for q in QS:
        if not ev[q]: continue
        E=np.vstack(ev[q]); E=E[cool(E[:,0])]; t=E[:,0].astype(int); E=E[(a['v'][np.minimum(t+1,NS-1)]>0)&np.isfinite(a['o'][np.minimum(t+1+H,NS-1)])&(t+1+H<NS)]
        P=np.vstack(pl[q]) if pl[q] else np.zeros((0,4))
        if len(P):
            te=E[:,0].astype(int); pt=P[:,0].astype(int); idx=np.searchsorted(te,pt,side='right')-1
            near=(idx>=0)&(pt-te[np.maximum(idx,0)]<=H); P=P[~near]
            if len(P): P=P[cool(P[:,0])]
        out[q]=(np.column_stack([np.full(len(E),0),E]) ,P)
    return sym,out
if __name__=='__main__':
    syms=sorted(s for s in GD if s in FAM); t0=time.time(); EV={q:[] for q in QS}; PL={q:[] for q in QS}; si=0; peak=0; smap={}
    with Pool(3) as p:
        for i,r in enumerate(p.imap_unordered(work,syms,chunksize=2)):
            if r:
                smap[r[0]]=si
                for q,(E,P) in r[1].items():
                    EV[q].append(np.column_stack([np.full(len(E),si),E[:,1:]])); PL[q].append(np.column_stack([np.full(len(P),si),P]))
                si+=1
            if i%25==0: peak=max(peak,os.getloadavg()[0])
    L=[f'load_peak {peak:.1f}; NO forward returns read; def B; bins fixed in docstring']
    for q in QS:
        E=pd.DataFrame(np.vstack(EV[q]),columns=['s','slot','day','vb','rb']); P=pd.DataFrame(np.vstack(PL[q]),columns=['s','slot','day','vb','rb'])
        for c in E.columns: E[c]=E[c].astype(int); P[c]=P[c].astype(int)
        n_sd=P.groupby(['s','day','vb','rb']).size().rename('n_sd'); n_s=P.groupby(['s','vb','rb']).size().rename('n_s'); n_d=P.groupby(['day','vb','rb']).size().rename('n_d')
        E=E.join(n_sd,on=['s','day','vb','rb']).join(n_s,on=['s','vb','rb']).join(n_d,on=['day','vb','rb']).fillna({'n_sd':0,'n_s':0,'n_d':0})
        L.append(f'\n== q={q}: events {len(E)}; placebo candidates {len(P)} ({len(P)/len(E):.1f} per event overall)')
        L.append(f'  share of events with NO placebo: same symbol+day+vol bin+ret bin {(E.n_sd==0).mean():.3f}; same symbol (whole period) {(E.n_s==0).mean():.3f}; pool of all symbols same day {(E.n_d==0).mean():.3f}')
        L.append(f'  median placebo per event: same symbol+day {E.n_sd.median():.0f}; same symbol whole period {E.n_s.median():.0f}; pool same day {E.n_d.median():.0f}')
        for vb,g in E.groupby('vb'):
            L.append(f'  vol bin {vb} ({["<2","2-4","4-8","8-16",">=16"][vb]}x): events {len(g)}; no placebo same symbol+day {(g.n_sd==0).mean():.3f}; same symbol {(g.n_s==0).mean():.3f}; pool-day {(g.n_d==0).mean():.3f}')
    open(R+'ABS_H2_placebo_count_20261206.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print(time.time()-t0)
