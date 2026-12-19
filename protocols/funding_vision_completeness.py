#!/usr/bin/env python3
"""Read-only: download Vision monthly fundingRate zips for 2026-01..2026-06 ONLY (discovery months) for family_v1 symbols that have them; check rows/interval completeness. Months >=2026-07 are not downloaded."""
import io, zipfile, urllib.request, concurrent.futures as cf, pandas as pd, numpy as np, json, gzip
D=pd.read_csv('<V3_REPO>/protocols/results/FUNDING_vision_inventory_20261207.csv'); D=D[D.has_funding_vision&(D.month<='2026-06')]
def get(a):
    s,m=a; u=f'https://data.binance.vision/data/futures/um/monthly/fundingRate/{s}/{s}-fundingRate-{m}.zip'
    for i in range(3):
        try:
            z=zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(u,timeout=30).read())); df=pd.read_csv(z.open(z.namelist()[0])); return s,m,df
        except Exception as e: last=e
    return s,m,None
with cf.ThreadPoolExecutor(8) as ex: R=list(ex.map(get,zip(D.symbol,D.month)))
print('files',len(R),'failed',sum(r[2] is None for r in R)); print(R[0][2].head(3).to_string())
rows=[]
for s,m,df in R:
    if df is None: continue
    t=pd.to_datetime(df.calc_time if 'calc_time' in df else df.iloc[:,0],unit='ms'); dd=int(pd.Period(m).days_in_month)
    iv=pd.Series(t.diff().dt.total_seconds().div(3600)).median() if len(t)>2 else np.nan
    rows.append((s,m,len(df),iv,dd*24/iv if iv else np.nan,df.last_funding_rate.abs().max() if 'last_funding_rate' in df else np.nan))
X=pd.DataFrame(rows,columns=['symbol','month','rows','interval_h','expected','maxabs']); X['complete']=X.rows>=X.expected-1
print(X.interval_h.round(1).value_counts().to_dict()); print('complete share',X.complete.mean().round(4)); print(X[~X.complete].head(8).to_string())
print('rows/expected median',(X.rows/X.expected).median())
# status of the symbols with 5m but no Vision funding
C=pd.read_csv('<V3_REPO>/data_contract/symbol_classification_20261206.csv'); Inv=pd.read_csv('<V3_REPO>/protocols/results/FUNDING_vision_inventory_20261207.csv')
nof=set(Inv[Inv.has_5m&~Inv.has_funding_vision].symbol); anyf=set(Inv[Inv.has_funding_vision].symbol); only_no=sorted(nof-anyf)
st=C.set_index('symbol').status_today; print('symbols never listed with funding:',len(only_no),'status:',st.reindex(only_no).value_counts().to_dict())
X.to_csv('<V3_REPO>/protocols/results/FUNDING_vision_completeness_JanJun_20261207.csv',index=False)
