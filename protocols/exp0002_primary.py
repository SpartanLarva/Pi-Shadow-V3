#!/usr/bin/env python3
"""EXP-0002/H1 v1.1 analysis (protocol point 1,4): D_d = X_d - Z_d, block bootstrap 5 days, B=10000, seed 20261206, Holm over 4 variants. modes: real|plant|null.
Usage: exp0002_primary.py MODE [seed] [OUTPREFIX]. 'plant' adds +5 bps to event y (not placebo) on random-sign data; 'null' random sign on both."""
import sys, numpy as np, pandas as pd
EV='<V3_REPO>/protocols/results/EXP_0002_H1_events_discovery.parquet'; B=10000; L=5
def boot(X,rng):
    n=len(X); nb=-(-n//L); st=rng.integers(0,n-L+1,size=(B,nb)); idx=(st[:,:,None]+np.arange(L)[None,None,:]).reshape(B,-1)[:,:n]
    m=X[idx].mean(axis=1); o=X.mean(); p=(1+np.sum(np.abs(m-o)>=abs(o)))/(B+1); lo,hi=np.percentile(m,[2.5,97.5]); return o,p,lo,hi
def holm(ps):
    o=np.argsort(ps); adj=np.empty(len(ps)); run=0; m=len(ps)
    for r,i in enumerate(o): run=max(run,(m-r)*ps[i]); adj[i]=min(1,run)
    return adj
def daily(g): return g.groupby(['symbol','day']).y.mean().groupby('day').mean()
def run(df,rng,plant=0.0):
    rows=[]
    for (q,H) in [(0.95,3),(0.95,12),(0.99,3),(0.99,12)]:
        e=df[(df.kind=='event')&(df.q_B==q)&(df.H==H)].copy(); p=df[(df.kind=='placebo')&(df.H==H)].copy(); e['y']+=plant
        X=daily(e); Z=daily(p); D=(X-Z).dropna()
        o,pv,lo,hi=boot(D.to_numpy(),rng); rows.append(dict(q_B=q,H=H,events=len(e),placebo_events=len(p),days_D=len(D),X_mean_bps=X.mean()*1e4,Z_mean_bps=Z.mean()*1e4,D_mean_bps=o*1e4,D_ci_lo_bps=lo*1e4,D_ci_hi_bps=hi*1e4,p=pv))
    R=pd.DataFrame(rows); R['p_holm']=holm(R.p.to_numpy()); return R
if __name__=='__main__':
    mode=sys.argv[1]; seed=int(sys.argv[2]) if len(sys.argv)>2 else 20261206; pre=sys.argv[3] if len(sys.argv)>3 else '<V3_REPO>/protocols/results/EXP_0002_H1_'+mode
    df=pd.read_parquet(EV); df['y']=-df.sign_gap*(df.ret_coin-df.beta*df.ret_btc)
    if mode!='real':
        rs=np.random.default_rng(seed+1).choice([-1.0,1.0],size=len(df)); df['y']=rs*(df.ret_coin-df.beta*df.ret_btc)
    R=run(df,np.random.default_rng(seed),0.0005 if mode=='plant' else 0.0); R.to_csv(pre+'_variants.csv',index=False); print(R.to_string(index=False)); print('min holm',R.p_holm.min())
