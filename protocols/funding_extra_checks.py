#!/usr/bin/env python3
"""FUNDING-1 extras (read-only): (1) premiumIndexKlines 5m listing coverage Jan-Jun for family_v1; (2) REST fundingRate history for a few SETTLING symbols without Vision funding."""
import urllib.request, urllib.parse, re, json, gzip, xml.etree.ElementTree as ET, concurrent.futures as cf, pandas as pd, socket
socket.setdefaulttimeout(15)
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"; NS={'s':'http://s3.amazonaws.com/doc/2006-03-01/'}
I=pd.read_csv('<V3_REPO>/protocols/results/FUNDING_vision_inventory_20261207.csv'); syms=sorted(I.symbol.unique())
def pi(s):
    try:
        x=ET.fromstring(urllib.request.urlopen(B+'?'+urllib.parse.urlencode({'prefix':f'data/futures/um/monthly/premiumIndexKlines/{s}/5m/','max-keys':'1000'}),timeout=15).read())
        ms={re.search(r'-5m-(\d{4}-\d{2})\.zip$',c.find('s:Key',NS).text).group(1) for c in x.findall('s:Contents',NS) if c.find('s:Key',NS).text.endswith('.zip')}
        return s,ms
    except Exception as e: return s,None
with cf.ThreadPoolExecutor(12) as ex: R=dict(ex.map(pi,syms))
bad=[s for s,v in R.items() if v is None]; print('premiumIndex listing errors',len(bad))
rows=[(s,m) for s in syms for m in ['2026-0%d'%i for i in range(1,7)] if ((I.symbol==s)&(I.month==m)&I.has_5m).any()]
have=sum(1 for s,m in rows if R.get(s) and m in R[s]); print('5m symbol-months Jan-Jun',len(rows),'with premiumIndexKlines 5m',have,round(have/len(rows),3))
anyf=set(I[I.has_funding_vision].symbol); no=sorted(set(syms)-anyf)
print('premium 5m coverage for the no-funding symbols:',sum(1 for s in no if R.get(s)),'of',len(no))
EI=json.load(gzip.open('<DATA_ROOT>/exchange_info/2026-12/exchangeInfo_20261206T001030Z.json.gz'))['symbols']; dl={s['symbol']:s['deliveryDate'] for s in EI}
first5=I[I.has_5m&I.symbol.isin(no)].groupby('symbol').month.min()
def rest(s):
    st=int(pd.Timestamp(first5[s]+'-01').timestamp()*1000)
    u='https://fapi.binance.com/fapi/v1/fundingRate?'+urllib.parse.urlencode({'symbol':s,'limit':3,'startTime':st})
    try: return s,urllib.request.urlopen(u,timeout=15).read()[:220].decode()
    except Exception as e: return s,'ERR '+str(e)[:120]
for s in [x for x in no if x.isascii()][:3]: print(rest(s))
