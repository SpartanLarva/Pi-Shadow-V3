#!/usr/bin/env python3
"""EXP-0002/H1 a1 report. mode calib: uses shifts 1..200 only (no real value read). mode real: p_cal, Holm, secondary unstratified D."""
import sys, numpy as np, pandas as pd
from scipy.stats import beta as Beta
sys.path.insert(0,'<V3_REPO>/protocols'); import exp0002_primary as P1
R='<V3_REPO>/protocols/results/'; ND=182; NB=5
z=np.load(R+'EXP_0002_H1_a1_accum.npz'); SUMU=z['SUMU']; CNTU=z['CNTU']; NEV=z['NEV']
VAR=[(0.95,3),(0.95,12),(0.99,3),(0.99,12)]
def D(si,v):
    k=v; kp=4 if VAR[v][1]==3 else 5
    nX=CNTU[si,k].reshape(ND,NB); nZ=CNTU[si,kp].reshape(ND,NB)
    X=np.divide(SUMU[si,k].reshape(ND,NB),nX,out=np.zeros((ND,NB)),where=nX>0); Zm=np.divide(SUMU[si,kp].reshape(ND,NB),nZ,out=np.zeros((ND,NB)),where=nZ>0)
    both=(nX>0)&(nZ>0); num=np.where(both,nX*(X-Zm),0).sum(1); den=np.where(both,nX,0).sum(1)
    d=np.where(den>0,num/np.where(den>0,den,1),np.nan); drop=nX[~both].sum()/max(nX.sum(),1)
    return d[~np.isnan(d)],drop
def holm(ps): return P1.holm(np.array(ps))
mode=sys.argv[1]; out=[]
P1.B=2000
if mode=='calib':
    rows=[]
    for v,(q,H) in enumerate(VAR):
        rng=np.random.default_rng(20261207+v); pv=[];Dm=[];nd=[]
        for si in range(1,201):
            d,_=D(si,v); nd.append(len(d)); o,p,_,_=P1.boot(d,rng); pv.append(p); Dm.append(o*1e4)
        pv=np.array(pv); k=int((pv<0.05).sum()); ub=Beta.ppf(0.95,k+1,200-k)
        rows.append(dict(q_B=q,H=H,null_runs=200,rej_at_5pct=k,FPR=k/200,FPR_upper95=ub,null_D_mean_bps=np.mean(Dm),null_D_sd_bps=np.std(Dm),null_D_abs_q95_bps=np.quantile(np.abs(Dm),0.95),min_days=min(nd)))
    df=pd.DataFrame(rows); df.to_csv(R+'EXP_0002_H1_a1_calibration.csv',index=False); print(df.to_string(index=False))
    ratio=NEV[1:].mean(0)/NEV[0]; print('null/real event-count ratio per key:',ratio.round(3),' within +-25%:',bool(np.all(np.abs(ratio-1)<=0.25)))
    print('null mean D within 1 sd of 0 per variant:',[bool(abs(r.null_D_mean_bps)<r.null_D_sd_bps) for r in df.itertuples()])
    print('events per key shift mean (null):',NEV[1:].mean(0).round(0),' real:',NEV[0])
else:
    rows=[]; rng=np.random.default_rng(20261206); P1.B=10000
    for v,(q,H) in enumerate(VAR):
        d,drop=D(0,v); o,p,lo,hi=P1.boot(d,rng)
        nulls=np.array([np.mean(D(si,v)[0]) for si in range(1,201)])
        pcal=(1+np.sum(np.abs(nulls)>=abs(o)))/201
        rows.append(dict(q_B=q,H=H,events=int(NEV[0,v]),days=len(d),dropped_event_units_frac=drop,D_mean_bps=o*1e4,CI_lo_bps=lo*1e4,CI_hi_bps=hi*1e4,p_nominal=p,p_cal=pcal))
    df=pd.DataFrame(rows); df['p_cal_holm']=holm(df.p_cal.values); df['p_nominal_holm']=holm(df.p_nominal.values)
    df.to_csv(R+'EXP_0002_H1_a1_primary_variants.csv',index=False); print(df.to_string(index=False))
    ev=pd.read_parquet(R+'EXP_0002_H1_events_discovery.parquet'); ev['y']=-ev.sign_gap*(ev.ret_coin-ev.beta*ev.ret_btc)
    P1.B=10000; sec=P1.run(ev,np.random.default_rng(20261206)); sec.to_csv(R+'EXP_0002_H1_a1_secondary_unstratified.csv',index=False)
    print('SECONDARY (unstratified, v1.1 metric):'); print(sec.to_string(index=False))
