#!/usr/bin/env python3
"""point-in-time recomputation through a different path (pandas, timestamp index): 500 events (returns, gap, signal-candle values) + beta for 40 events."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); import loader
ev=pd.read_parquet('<V3_REPO>/protocols/results/EXP_0002_H1_events_discovery.parquet').sample(500,random_state=11)
M=['2026-0%d'%i for i in range(1,8)]; cache={}
def px(s):
    if s not in cache: d=loader.load(s,M); cache[s]=d.set_index('open_time')
    return cache[s]
btc=px('BTCUSDT'); bad=0; mx=0.0; bb=0; bm=0.0
for r in ev.itertuples():
    d=px(r.symbol); t=r.slot*300000; e=t+300000; x=t+300000*(1+r.H)
    rc=np.log(d.loc[x,'open']/d.loc[e,'open']); rbt=np.log(btc.loc[x,'open']/btc.loc[e,'open'])
    rt=np.log(d.loc[t,'close']/d.loc[t,'open']); rbb=np.log(btc.loc[t,'close']/btc.loc[t,'open'])
    gap=rt-r.beta*rbb; dd=max(abs(rc-r.ret_coin),abs(rbt-r.ret_btc),abs(rt-r.r_coin_t),abs(rbb-r.rb_t),abs(gap-r.gap)); mx=max(mx,dd)
    if dd>1e-12 or np.sign(gap)!=r.sign_gap or d.loc[e,'volume']<=0 or d.loc[t,'count']<5: bad+=1
# beta recompute for 40 events: past 30 days window by timestamp
for r in ev.head(40).itertuples():
    d=px(r.symbol); ds=int(np.datetime64(int(r.day),'D').astype('datetime64[ms]').astype('int64'))
    w0=ds-8640*300000
    c=d[(d.index>=w0-600000)&(d.index<ds)].copy(); c['r']=np.log(c.close/c.open); bt=btc.loc[(btc.index>=w0-600000)&(btc.index<ds)].copy(); bt['r']=np.log(bt.close/bt.open)
    df=pd.DataFrame({'r':c.r,'v':c.volume}).join(pd.DataFrame({'b0':bt.r,'bv':bt.volume}),how='inner')
    full=pd.DataFrame(index=np.arange(w0-600000,ds,300000)); df=full.join(df); b0=df.b0; df['b1']=b0.shift(1); df['b2']=b0.shift(2)
    df=df[(df.index>=w0)]; ok=(df.v>0)&(df.bv>0)&df[['r','b0','b1','b2']].notna().all(axis=1); df=df[ok]
    X=np.column_stack([np.ones(len(df)),df.b0,df.b1,df.b2]); co=np.linalg.lstsq(X,df.r.to_numpy(),rcond=None)[0]; beta=co[1:].sum()
    dd=abs(beta-r.beta); bm=max(bm,dd); bb+=int(dd>1e-9)
print('checked 500 events: mismatches',bad,'max abs diff',mx,'| beta recompute 40 events: mismatches',bb,'max abs diff',bm)
