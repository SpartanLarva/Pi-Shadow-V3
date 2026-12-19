#!/usr/bin/env python3
"""EXT-3 (spec protocols/EXT_3_spec.md, tag EXT-3-spec). Part 1 counting + O/E MDE; Part 2 one closed discovery look with go/no-go >=1.40."""
import sys, time, numpy as np, pandas as pd, multiprocessing as mp
from scipy.optimize import brentq
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import abs_h2_placebo_count as B, funding_cs2 as F, volpkg_run as V
from ext2 import fit, pred, auc, cgm
R=B.R; DA=F.DA; LASTD=F.LASTD; D0=20484; Z=3.34; KAPPA=1.078
def mh(O1,E1,O0,E0):
    T=E1+E0; ok=T>0; O1,E1,O0,E0,T=O1[ok],E1[ok],O0[ok],E0[ok],T[ok]; num=(O1*E0/T).sum(); den=(O0*E1/T).sum()
    rr=num/den if den>0 and num>0 else np.nan; var=(((O1+O0)*E1*E0/T**2).sum())/(num*den) if num>0 and den>0 else np.nan; return rr,var
if __name__=='__main__':
    t0=time.time(); fam=sorted(set(B.C[B.C.family_v1].symbol))
    with mp.get_context('fork').Pool(3) as p: res=[x for x in p.imap_unordered(F.work,fam,chunksize=4) if x]
    syms=[s for s,_ in res]; Y=np.array([y for _,y in res]).T; m=np.nanmean(Y,axis=1); REL=Y-m[:,None]; rows=[]
    for j,s in enumerate(syms):
        for dd in sorted(B.GD.get(s,())):
            if dd>LASTD: continue
            k=dd-DA
            if not np.isfinite(REL[k,j]): continue
            w=REL[k-30:k,j]; w=w[np.isfinite(w)]
            if len(w)<20 or not np.isfinite(REL[k-1,j]): continue
            sd=w.std(ddof=1)
            if sd<=0: continue
            rows.append((s,dd,abs(REL[k,j])>2000,np.log(sd),abs(REL[k-1,j])/1000))
    X=pd.DataFrame(rows,columns=['symbol','day','E','x1','x2']); X['E']=X.E.astype(float); X['i']=X.day-D0; X['p']=np.nan
    for i0 in range(28,150,7):
        tr=X[X.i<i0]; te=(X.i>=i0)&(X.i<i0+7); f=fit(tr[['x1','x2']].to_numpy(),tr.E.to_numpy()); X.loc[te,'p']=pred(f,X.loc[te,['x1','x2']].to_numpy())
    W=X[X.p.notna()].copy().reset_index(drop=True); N=len(W)
    Sg=pd.read_parquet(R+'FUNDING_SIGNAL_rows_20261207.parquet'); Sg=Sg[Sg.n>0]; W=W.merge(Sg[['symbol','day','S']],on=['symbol','day'],how='left'); W['A']=(W.S-3).abs()
    q=W.groupby('day').A.transform(lambda x:x.quantile(.8)); W['F1']=(W.A>q)&W.A.notna()
    Ep=pd.read_parquet(R+'VOLPKG1_episodes_20261207.parquet',columns=['symbol','k','slot']); Ep=Ep[Ep.k==16].copy(); Ep['day']=(Ep.slot-1)//288+1+DA
    n16=Ep.groupby(['symbol','day']).size().rename('n16'); W=W.join(n16,on=['symbol','day']); W['n16']=W.n16.fillna(0)
    q2=W.groupby('day').n16.transform(lambda x:x.quantile(.8)); W['F2']=W.n16>q2
    near=pd.Series(W.symbol.map({s:V.DLV.get(s) for s in W.symbol.unique()}))-W.day.astype('int64')*86400000; W['near']=((near>=0)&(near<=30*86400000)).to_numpy()
    W['dec']=pd.qcut(W.p,10,labels=False,duplicates='drop').astype(int); nd=int(W.dec.max())+1
    L=[];P=L.append; P(f'EXT-3 (Jan31-Jun29; analysis window rows {N}, days {W.day.nunique()}; exposed F1 {int(W.F1.sum())}, F2 {int(W.F2.sum())}; time {time.time()-t0:.0f}s)')
    P('\nPART 1 (no outcome): mean p_base of exposed vs unexposed by baseline decile, relative difference')
    for f in ('F1','F2'):
        g=W.groupby(['dec',f]).p.mean().unstack(); rel=(g[True]/g[False]-1).to_numpy()
        P(f'  {f}: '+' '.join(f'd{h+1}:{r:+.3f}' for h,r in enumerate(rel))+f' | top decile relative difference {rel[-1]:+.3f} ({"> 10% -> MH frequency RR biased; O/E is primary" if abs(rel[-1])>0.10 else "<= 10%"})')
    def agg(S,f):
        e=S[f].to_numpy(bool); o=S.E.to_numpy(); p=S.p.to_numpy(); h=S.dec.to_numpy(); O1=np.bincount(h[e],weights=o[e],minlength=nd); E1=np.bincount(h[e],weights=p[e],minlength=nd); O0=np.bincount(h[~e],weights=o[~e],minlength=nd); E0=np.bincount(h[~e],weights=p[~e],minlength=nd); return O1,E1,O0,E0
    def dexp(S,f):
        r=(S.E-S.p).to_numpy(); Da,Ds,Dd=cgm(r,S.symbol.to_numpy(),S.day.to_numpy(),S.p.to_numpy()); n=len(S); ma=n/S.symbol.nunique(); ka=n/S.day.nunique(); rs=max((Ds-1)/(ma-1),0); rd=max((Dd-1)/(ka-1),0)
        e=S[f].to_numpy(bool); ne=e.sum(); m_=ne/S[e].symbol.nunique(); k_=ne/S[e].day.nunique(); return 1+(m_-1)*rs+(k_-1)*rd
    P('\nPART 1b: MDE80 of the O/E Mantel-Haenszel rate ratio (Holm step 1, z-total 3.34; kappa 1.078), RR scale')
    for tag,mask in (('all rows',np.ones(N,bool)),('excluding last 30d before deliveryDate',~W.near.to_numpy())):
        S=W[mask]
        for f in ('F1','F2'):
            O1,E1,O0,E0=agg(S,f); D=dexp(S,f)
            def fn(rr,D=D):
                _,var=mh(rr*KAPPA*E1,E1,KAPPA*E0,E0); return np.log(rr)-Z*np.sqrt(D*var)
            mde=brentq(fn,1.0001,50) if fn(50)>0 else np.inf; P(f'  {tag}, {f}: D_exp {D:.2f}; MDE80 {mde:.3f}')
    P('\nPART 2 (ONE look; expanding-window p_base; go/no-go: point estimate RR_OE >= 1.40 on all rows)')
    rng=np.random.default_rng(20261213); out={}
    for tag,mask in (('ALL ROWS (primary)',np.ones(N,bool)),('excluding last 30d before deliveryDate',~W.near.to_numpy())):
        S=W[mask]; P(f'\n  {tag}: rows {len(S)}')
        for f in ('F1','F2'):
            O1,E1,O0,E0=agg(S,f); rr,var=mh(O1,E1,O0,E0)
            # bootstrap by symbol
            sy=S.symbol.to_numpy(); us,inv=np.unique(sy,return_inverse=True); e=S[f].to_numpy(bool); o=S.E.to_numpy(); p=S.p.to_numpy(); h=S.dec.to_numpy()
            M=np.zeros((len(us),nd,4)); 
            for a,(w_,sel) in enumerate(((o,e),(p,e),(o,~e),(p,~e))): np.add.at(M[:,:,a],(inv[sel],h[sel]),w_[sel])
            bs=[]
            for _ in range(1000):
                c=np.bincount(rng.integers(0,len(us),len(us)),minlength=len(us)); T=np.tensordot(c,M,axes=(0,0)); bs.append(mh(T[:,0],T[:,1],T[:,2],T[:,3])[0])
            lo,hi=np.nanpercentile(bs,[2.5,97.5]); ne=int(S[f].sum()); ev=S.E.sum(); evx=S[S[f]].E.sum()
            P(f'   {f}: RR_OE {rr:.3f} [95% symbol-bootstrap {lo:.3f}, {hi:.3f}]; exposed rows {ne}; O/E exposed {O1.sum()/E1.sum():.3f} (O {int(O1.sum())}, E {E1.sum():.1f}); O/E unexposed {O0.sum()/E0.sum():.3f} (O {int(O0.sum())}, E {E0.sum():.1f}); events in exposed {evx/ev:.3f} of all events vs exposed share of symbol-days {ne/len(S):.3f}')
            out[(tag[:3],f)]=rr
    Sa=W; dts=pd.to_datetime(Sa.day.astype(int).map(lambda d:str(np.datetime64(d,'D')))); blk=np.where(dts<'2026-04-01','Feb28-Mar',np.where(dts<'2026-05-01','Apr',np.where(dts<'2026-06-01','May','Jun')))
    P('\n  calendar blocks (descriptive): RR_OE by block')
    for f in ('F1','F2'):
        txt=[]
        for b in ('Feb28-Mar','Apr','May','Jun'):
            S=W[blk==b]; O1,E1,O0,E0=agg(S,f); txt.append(f'{b} {mh(O1,E1,O0,E0)[0]:.2f}')
        P(f'   {f}: '+'; '.join(txt))
    P('\nGO/NO-GO (>=1.40 on all rows): '+'; '.join(f'{f}: {"GO" if out[("ALL",f)]>=1.40 else "NO-GO"} ({out[("ALL",f)]:.3f})' for f in ('F1','F2')))
    open(R+'EXT3_report_20261207.txt','w').write('\n'.join(L)); print('\n'.join(L))
