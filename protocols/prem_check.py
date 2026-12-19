#!/usr/bin/env python3
"""PREM-1 check (spec protocols/PREM_1_spec.md, tag PREM-1-spec): reproduce realized funding rate from premiumIndexKlines 5m. Jan-Jun only. No prices/returns."""
import sys, glob, os, time, numpy as np, pandas as pd, multiprocessing as mp
sys.path.insert(0,'<V3_REPO>/data_contract'); import loader
R='<V3_REPO>/protocols/results/'; MS=['2026-0%d'%m for m in range(1,7)]; SL=300000
EDG=np.array([-2,0.5,1.5,5,10]); BN=['<-2','[-2,0.5)','[0.5,1.5)','[1.5,5)','[5,10)','>=10']
def Fhat(P,nh,var):
    if var=='V': return (P+np.clip(0.0001-P,-0.0005,0.0005))*nh/8
    I=0.0001*(nh/8 if var=='S' else 1.0); k=0.0005*(nh/8 if var=='S' else 1.0); return P+np.clip(I-P,-k,k)
def work(sym):
    f=loader.load_funding(sym,MS); p=loader.load_premium(sym,MS)
    if f is None or p is None or len(f)<2: return None
    t=f.calc_time.to_numpy('int64'); F=f.last_funding_rate.to_numpy(float); sl=np.round(t/SL).astype('int64')
    ps=(p.open_time.to_numpy('int64')//SL); c=p.close.to_numpy(float); s0=int(min(ps.min(),sl.min())); N=int(max(ps.max(),sl.max())-s0+2)
    a=np.zeros(N); have=np.zeros(N); a[ps-s0]=c; have[ps-s0]=1
    j=np.arange(N,dtype=float); C0=np.concatenate([[0],np.cumsum(a)]); C1=np.concatenate([[0],np.cumsum(a*j)]); H=np.concatenate([[0],np.cumsum(have)])
    rows=[]; mx=np.abs(F).max()
    for i in range(1,len(t)):
        prev=sl[i-1]-s0; s=sl[i]-s0; n=s-prev
        if n<=0 or n>200: continue
        nh=n/12.0
        def agg(m):  # first m bars
            if m<=0: return None
            e=prev+m
            if H[e]-H[prev]<m: return None
            sc=C0[e]-C0[prev]; sw=(C1[e]-C1[prev])-(prev-1)*sc
            return sw/(m*(m+1)/2), sc/m
        r=dict(symbol=sym,t=t[i],n=n,nh=nh,F=F[i],atcap=abs(F[i])>=0.999*mx)
        full=agg(n)
        if full is None: r['gap']=True; rows.append(r); continue
        r['gap']=False; r['Pw'],r['Pe']=full
        if n in (48,96):
            for L,lab in ((12,'1h'),(3,'15m'),(n//2,'half')):
                q=agg(n-L)
                r['Pw_'+lab]=q[0] if q else np.nan
        rows.append(r)
    return pd.DataFrame(rows)
if __name__=='__main__':
    t0=time.time(); I=pd.read_csv(R+'FUNDING_vision_inventory_20261207.csv'); syms=sorted(set(I[(I.month<='2026-06')&I.has_funding_vision].symbol))
    if os.environ.get('FAMILY_ONLY'):
        sys.path.insert(0,'<V3_REPO>/protocols'); import abs_h2_placebo_count as AB; syms=sorted(set(syms)&set(AB.C[AB.C.family_v1].symbol))
    with mp.get_context('fork').Pool(3) as pl: parts=[x for x in pl.imap_unordered(work,syms,chunksize=4) if x is not None]
    X=pd.concat(parts,ignore_index=True); X['F_bps']=X.F*1e4; X['iv']=np.round(X.nh).astype(int)
    L=[]; P=L.append
    P(f'PREM-1 CHECK (Jan-Jun). symbols with both sources {X.symbol.nunique()}, settlement rows {len(X)}, skipped for gaps {int(X.gap.sum())} ({X.gap.mean():.4f}), time {time.time()-t0:.0f}s')
    G=X[~X.gap].copy(); G['ivc']=np.where(G.iv.isin([1,4,8]),G.iv,0)
    P('rows by interval (hours, 0=other): '+', '.join(f'{k}h:{v}' for k,v in G.ivc.value_counts().sort_index().items()))
    def met(d,e):
        if len(d)<30: return 'n<30'
        err=(d.F_bps-e)
        return f'n={len(d):7d} corr {np.corrcoef(d.F_bps,e)[0,1]:.4f} spearman {pd.Series(d.F_bps.values).corr(pd.Series(np.asarray(e)),method="spearman"):.4f} slope {np.polyfit(e,d.F_bps,1)[0]:.3f} MAE {np.abs(err).mean():7.3f} medAE {np.median(np.abs(err)):6.3f} within0.5 {(np.abs(err)<=0.5).mean():.3f} within1 {(np.abs(err)<=1).mean():.3f}'
    best=None; res={}
    P('\n1. FULL-INTERVAL formula, all four variants (F_hat in bps vs realized F)')
    for pv in ('Pw','Pe'):
        for var in ('S','U','V'):
            e=Fhat(G[pv].to_numpy(),G.nh.to_numpy(),var)*1e4; res[(pv,var)]=e; mae=np.abs(G.F_bps.to_numpy()-e).mean()
            P(f'  {pv}/{var}  ALL  '+met(G,e)); 
            if best is None or mae<best[0]: best=(mae,pv,var)
            for iv in (1,4,8): 
                m=(G.ivc==iv).to_numpy(); P(f'  {pv}/{var}  {iv}h   '+met(G[m],e[m]))
    _,pv,var=best; P(f'\nBEST by MAE over all rows: {pv}/{var}')
    G['Fh']=res[(pv,var)]; G['err']=G.F_bps-G.Fh
    G['bin']=np.searchsorted(EDG,(G.F_bps*8/G.nh).to_numpy(),side='right')
    P('\n2. Best variant by realized r8 bin (realized rate bin), MAE / median error / share within 1 bps; share at symbol cap')
    for b in range(6):
        for iv in (4,8):
            d=G[(G.bin==b)&(G.ivc==iv)]
            if len(d)>=30: P(f'  {BN[b]:10s} {iv}h n={len(d):6d} MAE {np.abs(d.err).mean():7.3f} bias {d.err.mean():+7.3f} within1 {(np.abs(d.err)<=1).mean():.3f} atcap {d.atcap.mean():.3f}')
    P('\n3. CAUSAL partial formula (only 4h and 8h), same variant; L = lead before settlement')
    for lab in ('1h','15m','half'):
        c=f'Pw_{lab}'; d=G[G.ivc.isin([4,8])&G[c].notna()].copy(); d['Fl']=Fhat(d[c].to_numpy(),d.nh.to_numpy(),var)*1e4
        P(f'  lead {lab:5s} '+met(d,d.Fl.to_numpy())+'  [metrics on F_hat_L vs realized F; formula uses P_w only]')
        d['r8h']=d.Fl*8/d.nh; d['r8']=d.F_bps*8/d.nh
        for name,cond in (('F_hat_L<-2',lambda x:x<-2),('F_hat_L>=1.5',lambda x:x>=1.5)):
            sel=d[cond(d.r8h)]; true=d[cond(d.r8)]
            if len(sel)>=30: P(f'     {name:13s} rows in bin by F_hat_L {len(sel):6d}  of which same bin by realized {cond(sel.r8).mean():.3f} (precision); realized-bin rows {len(true):6d} caught {cond(true.r8h).mean():.3f} (recall)')
    open(R+'PREM1_report_v2%s_20261207.txt'.replace('%s',('_family' if os.environ.get('FAMILY_ONLY') else ''))+'','w').write('\n'.join(L)); print('\n'.join(L))
