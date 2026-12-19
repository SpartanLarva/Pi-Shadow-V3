#!/usr/bin/env python3
"""Absorption-H2 pre-registration CHECKS, counting only (no forward returns read), 2026-01-31..06-30.
Def A: |imb|=|2tb/v-1| in own top-q (past 8640 slots). Def B: |2tb-v|/median30d(v) in own top-q (past window normalised by the same day's median).
Both: sign(imb)*log(close/open)<=0, trades>=5, gate G=10 day, 30d median trades>=91, cooldown 12, entry validity for H=12."""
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
E1=pd.read_parquet(R+'EXP_0001_events_discovery.parquet',columns=['symbol','slot','W','q'])
VARS=sorted(set(zip(E1.W,E1.q)))
E1S={(s,w,q):np.sort(g.slot.to_numpy()) for (s,w,q),g in E1.groupby(['symbol','W','q'])}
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
    with np.errstate(all='ignore'):
        imb=2*a['tb']/a['v']-1; net=np.abs(2*a['tb']-a['v']); sr=np.sign(imb)*np.log(a['c']/a['o'])
    rec={}; base=[]; rng=np.random.default_rng(abs(hash(sym))%2**32)
    for dd in range(D0,D1+1):
        if dd not in GD[sym]: continue
        ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0; w=slice(ds-WIN,ds)
        v=a['v'][w]; m=v>0
        if m.sum()<0.6*WIN or np.median(a['tc'][w][m])<T: continue
        mv=np.median(v[m]); mt=np.median(a['tc'][w][m])
        xa=np.abs(imb[w][m]); xb=net[w][m]/mv
        cur=np.arange(ds,ds+288); b=(a['v'][cur]>0)&(a['tc'][cur]>=K)&np.isfinite(imb[cur])&(imb[cur]!=0)&(sr[cur]<=0)
        be=(a['v'][cur]>0)&(a['tc'][cur]>=K)&np.isfinite(imb[cur])&(imb[cur]!=0)
        s=cur[be]; 
        if len(s): 
            k=rng.random(len(s))<0.02; base.append(np.column_stack([a['v'][s[k]]/mv,a['tc'][s[k]]/mt]))
        for q in QS:
            for df,x,met in (('A',xa,np.abs(imb)),('B',xb,net/mv)):
                Q=np.quantile(x,q); sel=cur[b&(met[cur]>=Q)]
                if len(sel): rec.setdefault((df,q),[]).append(np.column_stack([sel,np.full(len(sel),dd),np.sign(imb[sel]),a['v'][sel]/mv,a['tc'][sel]/mt]))
    out=[]
    for (df,q),L in rec.items():
        A=np.vstack(L); t=A[:,0].astype(int); A=A[cool(t)]; t=A[:,0].astype(int)
        v=(a['v'][np.minimum(t+1,NS-1)]>0)&np.isfinite(a['o'][np.minimum(t+1+H,NS-1)])&(t+1+H<NS); A=A[v]
        if len(A)==0: continue
        flags=np.column_stack([np.isin(A[:,0].astype(int)+S0,E1S.get((sym,w_,q_),np.array([],dtype=np.int64))) for (w_,q_) in VARS])
        out.append(pd.DataFrame({'sym':sym,'def':df,'q':q,'slot':A[:,0].astype(int)+S0,'day':A[:,1].astype(int),'sgn':A[:,2],'vr':A[:,3],'tr':A[:,4],**{f'ov_{w_}_{q_}':flags[:,j] for j,(w_,q_) in enumerate(VARS)}}))
    return (pd.concat(out) if out else None), (np.vstack(base) if base else None)
if __name__=='__main__':
    syms=sorted(s for s in GD if s in FAM); t0=time.time(); P=[];B=[]; peak=0
    with Pool(3) as p:
        for i,r in enumerate(p.imap_unordered(work,syms,chunksize=2)):
            if r:
                if r[0] is not None: P.append(r[0])
                if r[1] is not None: B.append(r[1])
            if i%25==0: peak=max(peak,os.getloadavg()[0])
    E=pd.concat(P,ignore_index=True); E.to_parquet(R+'ABS_H2_checks_events_20261206.parquet'); Bs=np.vstack(B)
    L=[f'load_peak {peak:.1f}; symbols {len(syms)}; NO forward returns read. Baseline (2% sample of eligible candles): median volume/med30d {np.median(Bs[:,0]):.3f}, median trades/med30d {np.median(Bs[:,1]):.3f}']
    ovc=[c for c in E.columns if c.startswith('ov_')]
    for (df,q),g in E.groupby(['def','q']):
        n=len(g); L.append(f'\n== Def {df} q={q}: events {n}; buy share {(g.sgn>0).mean():.3f}')
        L.append(f'  volume/med30d: p10 {g.vr.quantile(.1):.2f} p50 {g.vr.median():.2f} p90 {g.vr.quantile(.9):.2f}; share <1: {(g.vr<1).mean():.3f}; trades/med30d p10 {g.tr.quantile(.1):.2f} p50 {g.tr.median():.2f} p90 {g.tr.quantile(.9):.2f}; share <1: {(g.tr<1).mean():.3f}')
        dc=g.groupby('day').size(); top5=dc.sort_values(ascending=False).head(5).sum()/n
        sd=g.groupby('sym').day.nunique(); L.append(f'  event-days (≥1 event) {len(dc)} of {D1-D0+1}; top-5 days share {top5:.3f}; symbols >=30 event-days {(sd>=30).sum()}; symbols with events {len(sd)}')
        sc=g.groupby('slot').sym.nunique(); simul=g.slot.map(sc); L.append(f'  simultaneity: share of events in slots where >=10 symbols have an event: {(simul>=10).mean():.3f}; >=30: {(simul>=30).mean():.3f}; max symbols in one slot {sc.max()}')
        L.append('  overlap with EXP-0001 by variant (W,q): '+'; '.join(f'{c[3:]}: {g[c].mean():.3f}' for c in ovc)+f'; any: {g[ovc].any(axis=1).mean():.3f}')
    if True:
        a=E[(E['def']=='A')&(E.q==0.95)].set_index(['sym','slot']).index; b=E[(E['def']=='B')&(E.q==0.95)].set_index(['sym','slot']).index
        L.append(f'\nOverlap of Def A and Def B events at q=0.95: {len(a.intersection(b))} common; share of A in B {len(a.intersection(b))/len(a):.3f}; share of B in A {len(a.intersection(b))/len(b):.3f}')
    open(R+'ABS_H2_checks_20261206.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print(time.time()-t0)
