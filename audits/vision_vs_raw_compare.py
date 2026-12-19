#!/usr/bin/env python3
"""Vision (monthly 5m USD-M klines) vs raw/ohlcv_5m, READ-ONLY.
Per symbol x month x class. Classes (first match wins, per candle in union of timestamps):
  match            OHLC, volume, quote_volume, trade_count, taker_buy_* equal (rtol 1e-9)
  ours_missing     in Vision, not in raw
  vision_missing   in raw, not in Vision, volume>0
  phantom_flat     in raw, not in Vision, volume==0
  ours_lower_vol   both; raw volume < Vision volume
  ours_higher_vol  both; raw volume > Vision volume
  ohlc_differs     both; same volume, OHLC differs
  other_differs    both; OHLCV same, quote_volume/trade_count/taker_buy differ
REGISTERED ARBITER RULE (set before running): for sampled discrepant candles query REST /fapi/v1/klines;
REST==Vision -> Vision correct; REST==raw -> raw correct; REST equals neither -> candle flagged and EXCLUDED
(no winner chosen). A source is only called primary if the class is explained by REST in the sample for all classes.
Compare window: months where a raw file exists for the symbol (Jan..Nov 2026), Vision monthly files only.
"""
import sys, glob, os, zipfile, io, json
import numpy as np, pandas as pd
from multiprocessing import Pool
V='<DATA_ROOT>/vision_5m'; R='<DATA_ROOT>/raw/ohlcv_5m'
COLS=['open_time','open','high','low','close','volume','close_time','quote_volume','count','taker_buy_volume','taker_buy_quote_volume','ignore']
NUM=['open','high','low','close','volume','quote_volume','trade_count','taker_buy_volume','taker_buy_quote_volume']
def vis(sym,month):
    p=f'{V}/{month}/{sym}-5m-{month}.zip'
    if not os.path.exists(p): return None
    z=zipfile.ZipFile(p); d=pd.read_csv(z.open(z.namelist()[0]),header=0 if True else None)
    d=d.rename(columns={'count':'trade_count'})
    if 'open_time' not in d: return None
    d['ts']=d['open_time'].astype('int64'); return d.set_index('ts')[NUM]
def raw(rsym,month):
    p=f'{R}/{month}/{rsym}.parquet'
    if not os.path.exists(p): return None
    d=pd.read_parquet(p); d['ts']=d['timestamp'].astype('datetime64[ms,UTC]').astype('int64')//1_000_000 if False else (d['timestamp'].dt.tz_convert('UTC').dt.tz_localize(None).astype('datetime64[ms]').astype('int64'))
    d['trade_count']=d['trade_count'].astype('float64')
    return d.set_index('ts')[NUM]
def job(a):
    rsym,month=a; vsym=rsym.replace('_','')
    r=raw(rsym,month)
    if r is None: return []
    v=vis(vsym,month); out=[]; disc=[]
    if v is None:
        return [(rsym,month,'no_vision_file',len(r),0)],[]
    r=r[~r.index.duplicated()]; v=v[~v.index.duplicated()]
    idx=r.index.union(v.index); R_=r.reindex(idx); V_=v.reindex(idx)
    inr=idx.isin(r.index); inv=idx.isin(v.index)
    cls=np.full(len(idx),'match',dtype=object)
    def eq(c): return np.isclose(R_[c].values,V_[c].values,rtol=1e-9,atol=1e-12)
    both=inr&inv
    volhi=R_['volume'].values>V_['volume'].values; vollo=R_['volume'].values<V_['volume'].values
    voleq=eq('volume'); ohlc=eq('open')&eq('high')&eq('low')&eq('close')
    oth=eq('quote_volume')&eq('trade_count')&eq('taker_buy_volume')&eq('taker_buy_quote_volume')
    cls[both&~oth]='other_differs'
    cls[both&~ohlc]='ohlc_differs'
    cls[both&~voleq&volhi]='ours_higher_vol'
    cls[both&~voleq&vollo]='ours_lower_vol'
    cls[both&~inr[:0].any() if False else both&np.zeros(len(idx),bool)]='match'
    cls[~inr&inv]='ours_missing'
    cls[inr&~inv&(R_['volume'].fillna(0).values>0)]='vision_missing'
    cls[inr&~inv&(R_['volume'].fillna(0).values==0)]='phantom_flat'
    s=pd.Series(cls).value_counts()
    for k,n in s.items(): out.append((rsym,month,k,int(n),0))
    bad=np.where(cls!='match')[0]
    for i in bad[:40]:
        disc.append((rsym,month,int(idx[i]),cls[i]))
    return out,disc
if __name__=='__main__':
    months=sorted(os.listdir(R)); jobs=[]
    for m in months:
        for f in sorted(os.listdir(f'{R}/{m}')):
            if f.endswith('.parquet'): jobs.append((f[:-8],m))
    rows=[];disc=[]
    with Pool(6) as p:
        for res in p.imap_unordered(job,jobs,chunksize=8):
            if not res: continue
            if isinstance(res,tuple): rows+=res[0]; disc+=res[1]
            else: rows+=res
    df=pd.DataFrame(rows,columns=['symbol','month','class','n','x'])[['symbol','month','class','n']]
    out=sys.argv[1]
    df.to_csv(out+'_by_symbol_month_class.csv',index=False)
    pd.DataFrame(disc,columns=['symbol','month','ts_ms','class']).to_csv(out+'_discrepant_sample.csv',index=False)
    pv=df.pivot_table(index='month',columns='class',values='n',aggfunc='sum',fill_value=0)
    print(pv.to_string())
    print('\nsymbols with ours_lower_vol by month (count of symbols):')
    print(df[df['class']=='ours_lower_vol'].groupby('month')['symbol'].nunique().to_string())
    print('\nsymbols per class overall:'); print(df.groupby('class')['symbol'].nunique().to_string())
