#!/usr/bin/env python3
"""Read-only inventory (LISTING ONLY, no content download for 2026-07..11): which Binance Vision USD-M monthly fundingRate files exist per family_v1 symbol, 2026-01..2026-11, compared with the 5m contract (symbol-months present)."""
import re, sys, urllib.request, urllib.parse, concurrent.futures as cf, xml.etree.ElementTree as ET, pandas as pd
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"; NS={'s':'http://s3.amazonaws.com/doc/2006-03-01/'}
def get(p):
    url=B+'?'+urllib.parse.urlencode(p)
    for i in range(4):
        try:
            with urllib.request.urlopen(url,timeout=30) as r: return ET.fromstring(r.read())
        except Exception as e: last=e
    raise last
def files(sym):
    x=get({'prefix':f'data/futures/um/monthly/fundingRate/{sym}/','max-keys':'1000'}); res={}
    for c in x.findall('s:Contents',NS):
        k=c.find('s:Key',NS).text; m=re.search(r'-fundingRate-(\d{4}-\d{2})\.zip$',k)
        if m and '2026-01'<=m.group(1)<='2026-11': res[m.group(1)]=int(c.find('s:Size',NS).text)
    return sym,res
C=pd.read_csv('<V3_REPO>/data_contract/vision_symbol_month_contract_v1_1_20261206.csv'); C=C[C.family_v1]
syms=sorted(C.symbol.unique()); have5=set(zip(C.symbol,C.month))
with cf.ThreadPoolExecutor(8) as ex: R=dict(ex.map(files,syms))
rows=[]
for s in syms:
    for m in ['2026-%02d'%i for i in range(1,12)]:
        rows.append((s,m,(s,m) in have5,m in R[s],R[s].get(m,0)))
D=pd.DataFrame(rows,columns=['symbol','month','has_5m','has_funding_vision','funding_zip_bytes']); D.to_csv('<V3_REPO>/protocols/results/FUNDING_vision_inventory_20261207.csv',index=False)
g=D.groupby('month').agg(sym5m=('has_5m','sum'),fund=('has_funding_vision','sum'),both=('has_funding_vision',lambda x:(x&D.loc[x.index,'has_5m']).sum()),fund_without_5m=('has_funding_vision',lambda x:(x&~D.loc[x.index,'has_5m']).sum()))
g['5m_without_fund']=g.sym5m-g.both; print(g.to_string()); print('symbols with any funding listing:',sum(1 for s in syms if R[s]),'of',len(syms))
miss=D[D.has_5m&~D.has_funding_vision]; print('5m symbol-months without funding file:',len(miss),'symbols:',miss.symbol.nunique()); print(miss.groupby('month').size().to_dict()); print(miss.symbol.value_counts().head(8).to_dict())
