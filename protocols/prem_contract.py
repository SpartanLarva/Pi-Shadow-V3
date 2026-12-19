#!/usr/bin/env python3
"""PREM-1 contract: premiumIndexKlines 5m Jan-Jun download + sha256 check (spec PREM_1_spec.md). Guarded (data-contract v1.3)."""
import os, sys, io, zipfile, hashlib, urllib.parse, urllib.request, concurrent.futures as cf, pandas as pd, numpy as np
sys.path.insert(0,'<V3_REPO>/data_contract'); import loader
V='<DATA_ROOT>/vision_premium'; R='<V3_REPO>/protocols/results/'
I=pd.read_csv(R+'FUNDING_vision_inventory_20261207.csv'); I=I[(I.month<='2026-06')&(I.has_5m)]
loader.check_premium_months(sorted(I.month.unique()),what='prem_contract download')
def fetch(u):
    for i in range(3):
        try: return urllib.request.urlopen(u,timeout=30).read()
        except Exception as e: pass
    return None
def one(a):
    s,m=a; row=dict(symbol=s,month=m); d=f'{V}/{m}'; os.makedirs(d,exist_ok=True); fn=f'{s}-5m-{m}.zip'; p=f'{d}/{fn}'
    base=f'https://data.binance.vision/data/futures/um/monthly/premiumIndexKlines/{urllib.parse.quote(s)}/5m/{urllib.parse.quote(fn)}'
    if not os.path.exists(p):
        b=fetch(base)
        if b is None: row['flag']='download_failed_or_absent'; return row
        open(p,'wb').write(b); c=fetch(base+'.CHECKSUM')
        if c: open(p+'.CHECKSUM','w').write(c.decode())
    b=open(p,'rb').read(); row['sha256']=hashlib.sha256(b).hexdigest()
    pub=open(p+'.CHECKSUM').read().split()[0] if os.path.exists(p+'.CHECKSUM') else ''; row['checksum_match']=(pub==row['sha256']) if pub else None
    z=zipfile.ZipFile(io.BytesIO(b)); df=pd.read_csv(z.open(z.namelist()[0]),usecols=['open_time','close'])
    t=df.open_time.to_numpy('int64'); row['rows']=len(df); row['expected']=int(pd.Period(m).days_in_month*288)
    row['first_ts']=int(t.min()) if len(t) else None; row['gaps']=int((np.diff(t)!=300000).sum()) if len(t)>1 else 0
    return row
if __name__=='__main__':
    args=list(zip(I.symbol,I.month)); out=[]
    with cf.ThreadPoolExecutor(8) as ex:
        for i,r in enumerate(ex.map(one,args)):
            out.append(r)
            if i%500==0: print(i,len(args),flush=True)
    D=pd.DataFrame(out); D.to_csv(R+'PREM_contract_JanJun_20261207.csv',index=False)
    print('files',len(D),'ok',int(D.sha256.notna().sum()),'absent',int((D.get('flag')=='download_failed_or_absent').sum()),'checksum_match True',int((D.checksum_match==True).sum()),'False',int((D.checksum_match==False).sum()),'None',int(D.checksum_match.isna().sum()-D.sha256.isna().sum()))
