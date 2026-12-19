#!/usr/bin/env python3
"""REST arbiter sample for vision_vs_raw_compare (rule registered in that file's docstring, set before the run).
Per sampled candle: REST==Vision -> 'vision_ok'; REST==raw -> 'raw_ok'; both equal -> 'all_equal'; neither -> 'neither' (flag+exclude).
Equality: open/high/low/close/volume/quote_volume/trade_count/taker_buy_volume rtol 1e-9. Fixed seed 20261205. READ-ONLY."""
import pandas as pd,numpy as np,zipfile,requests,time,sys,os,random
random.seed(20261205);np.random.seed(20261205)
S=pd.read_csv('vision_vs_raw_20261205_discrepant_sample.csv')
R='<DATA_ROOT>/raw/ohlcv_5m/';V='<DATA_ROOT>/vision_5m/'
pick=[]
for (m,c),g in S.groupby(['month','class']):
    k={'ours_lower_vol':150 if m=='2026-10' else 21,'ours_missing':40,'phantom_flat':20}.get(c,20)
    pick.append(g.sample(min(k,len(g)),random_state=1))
P=pd.concat(pick)
# controls: random matching candles (Jan-Sep, Nov)
ctl=[]
for m in ['2026-02','2026-05','2026-08','2026-09','2026-11']:
    fs=sorted(os.listdir(R+m))
    for f in random.sample(fs,12):
        r=pd.read_parquet(R+m+'/'+f,columns=['timestamp','volume'])
        r=r[r.volume>0]
        if len(r)==0: continue
        r=r.sample(1,random_state=2)
        ts=int(r.timestamp.iloc[0].tz_convert('UTC').tz_localize(None).to_datetime64().astype('datetime64[ms]').astype('int64'))
        ctl.append((f[:-8],m,ts,'control_match'))
P=pd.concat([P[['symbol','month','ts_ms','class']],pd.DataFrame(ctl,columns=['symbol','month','ts_ms','class'])]).reset_index(drop=True)
F=['open','high','low','close','volume','quote_volume','trade_count','taker_buy_volume']
cache={}
def vis(sym,m):
    k=('v',sym,m)
    if k not in cache:
        p=f"{V}{m}/{sym.replace('_','')}-5m-{m}.zip"
        if os.path.exists(p):
            z=zipfile.ZipFile(p);d=pd.read_csv(z.open(z.namelist()[0])).rename(columns={'count':'trade_count'});cache[k]=d.set_index('open_time')
        else: cache[k]=None
    return cache[k]
def raw(sym,m):
    k=('r',sym,m)
    if k not in cache:
        d=pd.read_parquet(f'{R}{m}/{sym}.parquet');d['ts']=d.timestamp.dt.tz_convert('UTC').dt.tz_localize(None).astype('datetime64[ms]').astype('int64');cache[k]=d.set_index('ts')
    return cache[k]
def same(a,b): return a is not None and b is not None and all(np.isclose(float(a[f]),float(b[f]),rtol=1e-9,atol=1e-12) for f in F)
out=[];sess=requests.Session()
for i,r in P.iterrows():
    sym=r.symbol;m=r.month;ts=int(r.ts_ms)
    try:
        j=sess.get('https://fapi.binance.com/fapi/v1/klines',params=dict(symbol=sym.replace('_',''),interval='5m',startTime=ts,limit=1),timeout=15).json()
    except Exception as e: j=str(e)
    rest=None
    if isinstance(j,list) and j and int(j[0][0])==ts:
        k=j[0];rest=dict(open=k[1],high=k[2],low=k[3],close=k[4],volume=k[5],quote_volume=k[7],trade_count=k[8],taker_buy_volume=k[9])
    v=vis(sym,m);vv=v.loc[ts] if v is not None and ts in v.index else None
    rr=raw(sym,m);rw=rr.loc[ts] if ts in rr.index else None
    sv,sr=same(rest,vv),same(rest,rw)
    res='rest_unavailable' if rest is None else ('all_equal' if sv and sr else 'vision_ok' if sv else 'raw_ok' if sr else 'neither')
    out.append((sym,m,ts,r['class'],res,rw is not None,vv is not None))
    time.sleep(0.04)
o=pd.DataFrame(out,columns=['symbol','month','ts_ms','class','arbiter','in_raw','in_vision']);o.to_csv('vision_rest_arbiter_20261205.csv',index=False)
print(o.groupby(['class','month','arbiter']).size().to_string())
