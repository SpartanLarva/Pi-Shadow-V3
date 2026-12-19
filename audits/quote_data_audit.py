"""Quote data audit (A3 step 0). Describes the data actually collected in raw/quotes_1m. NO returns, NO price changes, NO outcome measurement."""
import glob, os, numpy as np, pandas as pd
R='<DATA_ROOT>/raw/quotes_1m/'
fs=sorted(glob.glob(R+'20*/20*/*.parquet'))
dfs=[]
for f in fs:
    d=pd.read_parquet(f); d['file']=os.path.basename(os.path.dirname(f))+'/'+os.path.basename(f)[:4]; dfs.append(d)
Q=pd.concat(dfs,ignore_index=True)
print('files',len(fs),'| rows',len(Q),'| columns/dtypes:',dict(Q.dtypes.astype(str).drop('file')))
Q['timestamp']=pd.to_datetime(Q.timestamp,utc=True)
print('first',Q.timestamp.min(),'last',Q.timestamp.max(),'| span days %.1f'%((Q.timestamp.max()-Q.timestamp.min()).total_seconds()/86400))
print('symbols in feed',Q.symbol.nunique())
man=[l.strip() for l in open('<DATA_ROOT>/universe_manifest.txt') if l.strip()]
print('manifest symbols',len(man),'| manifest but never in feed',len(set(man)-set(Q.symbol)))
pf=Q.groupby('file').agg(rows=('symbol','size'),syms=('symbol','nunique'))
print('rows/file median %d min %d max %d | symbols/file median %d min %d max %d'%(pf.rows.median(),pf.rows.min(),pf.rows.max(),pf.syms.median(),pf.syms.min(),pf.syms.max()))
print('n (samples per symbol-minute) percentiles',Q.n.quantile([.05,.25,.5,.75,.95]).round(1).to_dict(),'| max',int(Q.n.max()))
# per symbol coverage over minutes where the feed was alive (minutes with >=50 symbols present)
alive=Q.groupby('timestamp').symbol.nunique(); alive=alive[alive>=50].index
cov=Q[Q.timestamp.isin(alive)].groupby('symbol').size()/len(alive)
print('alive minutes',len(alive),'| symbol coverage percentiles',cov.quantile([.05,.25,.5,.75,.95]).round(3).to_dict())
print('symbols coverage >=95%%: %d, >=90%%: %d, >=50%%: %d, <50%%: %d'%((cov>=.95).sum(),(cov>=.9).sum(),(cov>=.5).sum(),(cov<.5).sum()))
print('--- quality')
print('NaN per column:',Q[['spr_bps_med','bid_usd_med','ask_usd_med','mid_last']].isna().sum().to_dict())
print('crossed/zero-or-negative spr_bps_min rows:',int((Q.spr_bps_min<0).sum()),'/',int((Q.spr_bps_min==0).sum()),'| duplicates (ts,symbol):',int(Q.duplicated(['timestamp','symbol']).sum()))
print('spread bps med of med by symbol percentiles',Q.groupby('symbol').spr_bps_med.median().quantile([.1,.5,.9]).round(2).to_dict())
print('top-of-book USD median by symbol percentiles',Q.assign(top=Q[['bid_usd_med','ask_usd_med']].min(axis=1)).groupby('symbol').top.median().quantile([.1,.5,.9]).round(0).to_dict())
Q['hr']=Q.timestamp.dt.hour; print('median spread by UTC hour (all symbols, bps):',Q.groupby('hr').spr_bps_med.median().round(2).to_dict())
imb=(Q.bid_usd_med-Q.ask_usd_med)/(Q.bid_usd_med+Q.ask_usd_med); print('bid/ask depth imbalance (available): median %.3f, p10 %.3f, p90 %.3f'%(imb.median(),imb.quantile(.1),imb.quantile(.9)))
print('--- sufficiency')
days=(Q.timestamp.max()-Q.timestamp.min()).total_seconds()/86400; print('history days %.1f -> completed 4-day blocks %d; days still needed for 20 blocks: %.0f'%(days,int(days//4),max(0,80-days)))
print('feed: top-of-book only (best bid/ask notional); update ~every 5 s per symbol (samples per minute <= ~12); no depth beyond level 1; no trades in this dataset')
