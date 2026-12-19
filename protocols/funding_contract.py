#!/usr/bin/env python3
"""FUNDING-1 part A: Vision fundingRate Jan-Jun 2026 contract table (read-only downloads of Jan-Jun only)."""
import os, io, urllib.parse, hashlib, zipfile, urllib.request, concurrent.futures as cf, pandas as pd, numpy as np
V='<DATA_ROOT>/vision_funding'; R='<V3_REPO>/protocols/results/'
import sys; sys.path.insert(0,'<V3_REPO>/data_contract'); import loader
I=pd.read_csv(R+'FUNDING_vision_inventory_20261207.csv'); I=I[I.month<='2026-06']
loader.check_funding_months(sorted(I.month.unique()),what='funding_contract download')   # guard v1.2
def fetch(u):
    for i in range(3):
        try: return urllib.request.urlopen(u,timeout=30).read()
        except Exception as e: last=e
    return None
def one(a):
    s,m,has=a; row=dict(symbol=s,month=m,has_file=bool(has))
    if not has: row['flag']='no_funding_source'; return row
    d=f'{V}/{m}'; os.makedirs(d,exist_ok=True); fn=f'{s}-fundingRate-{m}.zip'; p=f'{d}/{fn}'
    q=urllib.parse.quote(s); base=f'https://data.binance.vision/data/futures/um/monthly/fundingRate/{q}/{urllib.parse.quote(fn)}'
    if not os.path.exists(p):
        b=fetch(base)
        if b is None: row['flag']='download_failed'; return row
        open(p,'wb').write(b); c=fetch(base+'.CHECKSUM')
        if c: open(p+'.CHECKSUM','w').write(c.decode())
    b=open(p,'rb').read(); row['sha256']=hashlib.sha256(b).hexdigest()
    pub=open(p+'.CHECKSUM').read().split()[0] if os.path.exists(p+'.CHECKSUM') else ''
    row['sha256_published']=pub; row['checksum_match']=(pub==row['sha256']) if pub else None
    df=pd.read_csv(zipfile.ZipFile(io.BytesIO(b)).open(zipfile.ZipFile(io.BytesIO(b)).namelist()[0]))
    t=df.calc_time.to_numpy('int64'); row['rows']=len(df)
    if len(t)==0: row['flag']='empty'; return row
    row['first_ts']=int(t[0]); row['last_ts']=int(t[-1])
    dh=np.round(np.diff(t)/3.6e6,2) if len(t)>1 else np.array([])
    ivs=sorted(set(np.round(dh,0).astype(int))) if len(dh) else []
    row['intervals']=','.join(map(str,ivs)); row['n_interval_changes']=int((np.diff(np.round(dh,0))!=0).sum()) if len(dh)>1 else 0
    row['interval_h_median']=float(np.median(dh)) if len(dh) else np.nan
    off=np.abs(t-np.round(t/300000)*300000); row['max_offset_ms']=int(off.max()); row['n_offset_gt60s']=int((off>60000).sum())
    days=int(pd.Period(m).days_in_month)
    row['expected_rows_full_month']=days*24/row['interval_h_median'] if row['interval_h_median']>0 else np.nan
    flags=[]
    if row['rows']<row['expected_rows_full_month']-1: flags.append('partial_month')
    if row['n_interval_changes']>0: flags.append('interval_change')
    if row['checksum_match'] is False: flags.append('CHECKSUM_MISMATCH')
    row['flag']=';'.join(flags); return row
# 5m symbol-months without any funding file listed -> no_funding_source rows; also files present
rows=[(r.symbol,r.month,r.has_funding_vision) for r in I.itertuples() if r.has_funding_vision or r.has_5m]
with cf.ThreadPoolExecutor(16) as ex: out=list(ex.map(one,rows))
D=pd.DataFrame(out); D.to_csv(R+'FUNDING_contract_JanJun_20261207.csv',index=False)
print(len(D),D.flag.fillna('').value_counts().head(10).to_dict()); print('checksum match',D.checksum_match.value_counts(dropna=False).to_dict())
print('interval sets',D.intervals.value_counts().head(8).to_dict()); print('symbols with interval change',D[D.n_interval_changes>0].symbol.nunique(),'offset>60s rows',int(D.n_offset_gt60s.fillna(0).sum()),'max offset ms',D.max_offset_ms.max())
