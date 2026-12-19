#!/usr/bin/env python3
"""amend-1 §12.5(a): independent recomputation of x for 500 random events through a different code path (pandas, timestamp index)."""
import sys,os,numpy as np,pandas as pd
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import exp0001_common as C
ev=pd.read_parquet('<V3_REPO>/protocols/results/EXP_0001_events_discovery.parquet').sample(500,random_state=7)
cache={};bad=0;maxd=0.0
def px(sym):
    if sym not in cache:
        d=C.load(sym,C.MONTHS[:6]); cache[sym]=d.set_index('open_time')
    return cache[sym]
btc=px('BTCUSDT')
for r in ev.itertuples():
    d=px(r.symbol); t=r.slot*300000; e=t+300000; x=t+300000*13
    sg=np.sign(2*d.loc[t,'taker_buy_volume']-d.loc[t,'volume'])
    ret=np.log(d.loc[x,'open']/d.loc[e,'open']); br=np.log(btc.loc[x,'open']/btc.loc[e,'open'])
    dd=max(abs(ret-r.ret),abs(br-r.btc_ret) if not np.isnan(r.btc_ret) else 0); maxd=max(maxd,dd)
    if sg!=r.sign or dd>1e-12: bad+=1
    assert d.loc[t,'volume']>0 and d.loc[e,'volume']>0
print('checked 500, mismatches',bad,'max abs diff',maxd)
