#!/usr/bin/env python3
"""Absorption-H2 def B: 3-nearest-donor coverage (whole discovery segment, other day) and share of event pairs sharing a donor that are <=7 days apart. COUNTING ONLY.
Rule written before counting: >=90% of sharing links within 7 days -> 7-day block bootstrap; else two-way clustering."""
import sys, os, time, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/protocols')
import abs_h2_placebo_count as B
from abs_h2_donor import pick_donors
from multiprocessing import Pool
R=B.R; QS=B.QS; D0=B.D0
if __name__=='__main__':
    syms=sorted(s for s in B.GD if s in B.FAM); t0=time.time(); EV={q:[] for q in QS}; PL={q:[] for q in QS}; si=0
    with Pool(3) as p:
        for r in p.imap_unordered(B.work,syms,chunksize=2):
            if r:
                for q,(E,P) in r[1].items():
                    EV[q].append(np.column_stack([np.full(len(E),si),E[:,1:]])); PL[q].append(np.column_stack([np.full(len(P),si),P]))
                si+=1
    L=['NO forward returns read; k=3 nearest other-day donors, same symbol, same volume and return bin, segment 2026-01-31..06-30']
    for q in QS:
        E=pd.DataFrame(np.vstack(EV[q]),columns=['s','slot','day','vb','rb']).astype(int); P=pd.DataFrame(np.vstack(PL[q]),columns=['s','slot','day','vb','rb']).astype(int)
        Pg={k:(g.day.to_numpy(),g.slot.to_numpy()) for k,g in P.groupby(['s','vb','rb'])}
        nd=np.zeros(len(E),int); dmean=np.full(len(E),np.nan); links=[]
        for k,idx in E.groupby(['s','vb','rb']).indices.items():
            if k not in Pg: continue
            pdays,pslots=Pg[k]
            for i in idx:
                r=pick_donors(E.day.values[i],E.slot.values[i],pdays,pslots,3)
                nd[i]=len(r)
                if len(r): dmean[i]=np.abs(pdays[r]-E.day.values[i]).mean(); links+= [(k[0],int(pslots[j]),int(E.day.values[i])-D0) for j in r]
        E['nd']=nd; E['dmean']=dmean
        L.append(f'\n== q={q}: events {len(E)}; with >=1 donor {(E.nd>0).mean():.3f}; with 3 donors {(E.nd==3).mean():.3f}; no donor {(E.nd==0).mean():.4f}; median mean donor distance {E.dmean.median():.1f} d (p90 {E.dmean.quantile(.9):.1f})')
        for vb,g in E.groupby('vb'): L.append(f'  vol bin {vb} ({["<2","2-4","4-8","8-16",">=16"][vb]}x): events {len(g)}; no donor {(g.nd==0).mean():.4f}; median mean-distance {g.dmean.median():.1f} d')
        Lk=pd.DataFrame(links,columns=['s','don','day']); key=(Lk.s.astype(np.int64)*10**9+Lk.don.astype(np.int64))*1000+Lk.day; key=np.sort(key.to_numpy())
        hi=np.searchsorted(key,key+7,'right'); within=int((hi-np.arange(len(key))-1).sum())
        # total pairs sharing a donor
        _,cnt=np.unique(key//1000,return_counts=True); total=int((cnt*(cnt-1)//2).sum())
        # pairs with same day counted as within (diff 0)
        L.append(f'  donor-sharing event pairs (per shared donor): {total}; of them <=7 days apart: {within} = {within/max(total,1):.3f}; donors used by >1 event {(cnt>1).sum()} of {len(cnt)}; max uses {cnt.max()}')
    open(R+'ABS_H2_donor_pairs_count_20261206.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print(time.time()-t0)
