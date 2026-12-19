#!/usr/bin/env python3
"""EXP-0001 analysis per protocol §8 + amend-1. modes: real | plant | null. Usage: exp0001_primary.py MODE [seed] [OUTPREFIX]"""
import sys, os, numpy as np, pandas as pd
EV='<V3_REPO>/protocols/results/EXP_0001_events_discovery.parquet'
B=10000; L=5; SEED=20261205; FEE=0.0010; K=30
def boot_p(X,rng):
    n=len(X); nb=-(-n//L); st=rng.integers(0,n-L+1,size=(B,nb))
    idx=(st[:,:,None]+np.arange(L)[None,None,:]).reshape(B,-1)[:,:n]
    m=X[idx].mean(axis=1); obs=X.mean(); T=m-obs
    p=(1+np.sum(np.abs(T)>=abs(obs)))/(B+1); lo,hi=np.percentile(m,[2.5,97.5])
    return obs,p,lo,hi
def holm(ps):
    o=np.argsort(ps); adj=np.empty(len(ps)); run=0; m=len(ps)
    for r,i in enumerate(o): run=max(run,(m-r)*ps[i]); adj[i]=min(1,run)
    return adj
def daily(df,col):
    sd=df.groupby(['symbol','day'])[col].mean().reset_index()
    return sd, sd.groupby('day')[col].mean().sort_index()
def shrink(sd,col):
    g=sd.groupby('symbol')[col].agg(['mean','std','count']); g['se']=g['std']/np.sqrt(g['count'])
    ok=g[g['count']>=K].copy()
    if len(ok)<3: return g.assign(status='insufficient',shrunk=np.nan)
    w=1/ok.se**2; mu=(w*ok['mean']).sum()/w.sum()
    tau2=max(0.0,(((ok['mean']-mu)**2).sum()-(len(ok)-1)*0)/len(ok)-ok.se.pow(2).mean())
    ok['shrunk']=mu+tau2/(tau2+ok.se**2)*(ok['mean']-mu)
    g['shrunk']=ok['shrunk']; g['status']=np.where(g['count']>=K,'ok','insufficient')
    return g
def run(df,xcol,tag,rng):
    rows=[];prof=[];per=[]
    for (W,q),v in df.groupby(['W','q']):
        sd,X=daily(v,xcol); obs,p,lo,hi=boot_p(X.to_numpy(),rng)
        rows.append(dict(W=W,q=q,events=len(v),symbol_days=len(sd),days=len(X),symbols=v.symbol.nunique(),mean_bps=obs*1e4,ci_lo_bps=lo*1e4,ci_hi_bps=hi*1e4,p=p,net_mean_bps=(obs-FEE)*1e4,mean_abs_bps_net_of_fee_if_sign_free=np.nan))
        v=v.assign(bin=pd.cut(v.pct,[0,.01,.02,.05,.10,.20],right=False,include_lowest=True))
        for b,t in v.groupby('bin',observed=True): prof.append((W,q,'tail_bin',str(b),len(t),t[xcol].mean()*1e4))
        for sgn,t in v.groupby('sign'): prof.append((W,q,'sign',str(sgn),len(t),t['ret'].mean()*1e4))
        if xcol=='x':
            h=v.dropna(subset=['btc_ret']); prof.append((W,q,'btc_hedged_x',  '',len(h),(h['sign']*(h['ret']-h['btc_ret'])).mean()*1e4))
        v=v.assign(month=pd.to_datetime(v.day,unit='D').dt.strftime('%Y-%m'))
        for mth,t in v.groupby('month'): prof.append((W,q,'month',mth,len(t),t[xcol].mean()*1e4))
        top=v.symbol.value_counts(normalize=True).iloc[0]; prof.append((W,q,'top_symbol_event_share',v.symbol.value_counts().index[0],len(v),top))
        s=shrink(sd,xcol); s['W']=W; s['q']=q; per.append(s.reset_index())
    R=pd.DataFrame(rows); R['p_holm']=holm(R.p.to_numpy()); R=R.drop(columns=['mean_abs_bps_net_of_fee_if_sign_free'])
    return R,pd.DataFrame(prof,columns=['W','q','profile','key','n','value']),pd.concat(per)
if __name__=='__main__':
    mode=sys.argv[1]; seed=int(sys.argv[2]) if len(sys.argv)>2 else SEED; pre=sys.argv[3] if len(sys.argv)>3 else '<V3_REPO>/protocols/results/EXP_0001_'+mode
    df=pd.read_parquet(EV); rng=np.random.default_rng(seed)
    if mode=='real': df['x']=df.sign*df.ret
    else:
        rs=np.random.default_rng(seed+1).choice([-1.0,1.0],size=len(df)); df['x']=rs*df.ret+(0.0005 if mode=='plant' else 0.0)
    R,P,S=run(df,'x',mode,rng); R.to_csv(pre+'_variants.csv',index=False); P.to_csv(pre+'_profiles.csv',index=False)
    if mode=='real': S.to_csv(pre+'_by_symbol.csv',index=False)
    print(R.to_string(index=False)); print('min holm',R.p_holm.min())
