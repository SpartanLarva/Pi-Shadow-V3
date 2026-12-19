#!/usr/bin/env python3
"""Absorption-H2 def B: coverage of 'same symbol, +-30 days, same volume & return bins' placebo donors (segment = discovery 2026-01-31..06-30). COUNTING ONLY, no forward returns.
Rule written before counting (from chat): coverage >=90% -> primary method; else widen to whole segment with a limitation note. Donor = placebo candidate candle (same eligibility/cooldown as abs_h2_placebo_count.py)."""
import sys, os, time, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/protocols')
import abs_h2_placebo_count as B
from multiprocessing import Pool
R=B.R; QS=B.QS
if __name__=='__main__':
    syms=sorted(s for s in B.GD if s in B.FAM); t0=time.time(); EV={q:[] for q in QS}; PL={q:[] for q in QS}; si=0; peak=0
    with Pool(3) as p:
        for i,r in enumerate(p.imap_unordered(B.work,syms,chunksize=2)):
            if r:
                for q,(E,P) in r[1].items():
                    EV[q].append(np.column_stack([np.full(len(E),si),E[:,1:]])); PL[q].append(np.column_stack([np.full(len(P),si),P]))
                si+=1
            if i%25==0: peak=max(peak,os.getloadavg()[0])
    L=[f'load_peak {peak:.1f}; NO forward returns read; donors: same symbol, same volume bin and return bin, segment 2026-01-31..06-30']
    for q in QS:
        E=pd.DataFrame(np.vstack(EV[q]),columns=['s','slot','day','vb','rb']).astype(int); P=pd.DataFrame(np.vstack(PL[q]),columns=['s','slot','day','vb','rb']).astype(int)
        P=P.sort_values(['s','vb','rb','day']); Pg={k:(g.day.to_numpy(),g.slot.to_numpy()) for k,g in P.groupby(['s','vb','rb'])}
        n30=np.zeros(len(E),int); n30x=np.zeros(len(E),int); dist=np.full(len(E),np.nan); don=np.full(len(E),-1,dtype=np.int64); nseg=np.zeros(len(E),int)
        for k,idx in E.groupby(['s','vb','rb']).indices.items():
            if k not in Pg: continue
            pd_,ps=Pg[k]; d=E.day.to_numpy()[idx]
            lo=np.searchsorted(pd_,d-30,'left'); hi=np.searchsorted(pd_,d+30,'right'); sl=np.searchsorted(pd_,d,'left'); sh=np.searchsorted(pd_,d,'right')
            n30[idx]=hi-lo; n30x[idx]=(hi-lo)-(sh-sl); nseg[idx]=len(pd_)
            # nearest donor on a different day
            left=sl-1; right=sh
            dl=np.where(left>=0,d-pd_[np.maximum(left,0)],10**6); dr=np.where(right<len(pd_),pd_[np.minimum(right,len(pd_)-1)]-d,10**6)
            use_l=dl<=dr; best=np.minimum(dl,dr); ok=best<=30
            dist[idx]=np.where(best<10**6,best,np.nan)
            dj=np.where(use_l,np.maximum(left,0),np.minimum(right,len(pd_)-1)); don[idx]=np.where(ok,ps[dj],-1)
        E['n30']=n30; E['n30x']=n30x; E['dist']=dist; E['don']=don; E['nseg']=nseg
        L.append(f'\n== q={q}: events {len(E)}')
        L.append(f'  coverage (>=1 donor): +-30 days incl. same day {(E.n30>0).mean():.3f}; +-30 days, other day only {(E.n30x>0).mean():.3f}; whole segment {(E.nseg>0).mean():.3f}')
        L.append(f'  median donors per event (+-30 d, other day): {E.n30x.median():.0f}; median distance to nearest other-day donor (days): {E.dist.median():.1f}; p90 {E.dist.quantile(.9):.1f}')
        cov=E[E.n30x>0]; u=cov[cov.don>=0]; vc=u.groupby(['s','don']).size()
        L.append(f'  nearest-donor reuse: events with a donor {len(u)}; distinct donor candles {len(vc)}; donors used by >1 event {(vc>1).sum()} ({(vc>1).mean():.3f}); max uses {vc.max()}; share of events whose donor is used by >1 event {(vc[vc>1].sum()/len(u)):.3f}')
        for vb,g in E.groupby('vb'):
            L.append(f'  vol bin {vb} ({["<2","2-4","4-8","8-16",">=16"][vb]}x): events {len(g)}; coverage +-30d other-day {(g.n30x>0).mean():.3f}; whole segment {(g.nseg>0).mean():.3f}; median donors {g.n30x.median():.0f}')
    open(R+'ABS_H2_placebo_prox_count_20261206.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L)); print(time.time()-t0)
