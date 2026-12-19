#!/usr/bin/env python3
"""vision_inventory.py (read-only). Which Binance Vision USD-M monthly 5m klines exist for 2026-01..2026-11, per symbol."""
import re, sys, json, urllib.request, urllib.parse, concurrent.futures as cf, xml.etree.ElementTree as ET
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
NS={'s':'http://s3.amazonaws.com/doc/2006-03-01/'}
def get(params):
    url=B+'?'+urllib.parse.urlencode(params)
    for i in range(4):
        try:
            with urllib.request.urlopen(url,timeout=30) as r: return ET.fromstring(r.read())
        except Exception as e: last=e
    raise last
def symbols():
    out=[];marker=''
    while True:
        p={'delimiter':'/','prefix':'data/futures/um/monthly/klines/','max-keys':'1000'}
        if marker: p['marker']=marker
        x=get(p)
        pre=[e.find('s:Prefix',NS).text for e in x.findall('s:CommonPrefixes',NS)]
        out+= [q.rstrip('/').split('/')[-1] for q in pre]
        if x.find('s:IsTruncated',NS).text=='true':
            nm=x.find('s:NextMarker',NS); marker=nm.text if nm is not None else pre[-1]
        else: break
    return out
def files(sym):
    p={'prefix':'data/futures/um/monthly/klines/%s/5m/'%sym,'max-keys':'1000'}
    x=get(p); res={}
    for c in x.findall('s:Contents',NS):
        k=c.find('s:Key',NS).text; sz=int(c.find('s:Size',NS).text)
        m=re.search(r'-5m-(\d{4}-\d{2})\.zip(\.CHECKSUM)?$',k)
        if m and m.group(1)>='2026-01' and m.group(1)<='2026-11':
            res.setdefault(m.group(1),{})['chk' if m.group(2) else 'zip']=(k,sz)
    return sym,res
if __name__=='__main__':
    syms=[s for s in symbols() if s.endswith('USDT')]
    print('USDT symbols in Vision monthly klines:',len(syms))
    inv={}
    with cf.ThreadPoolExecutor(8) as ex:
        for s,r in ex.map(files,syms): 
            if r: inv[s]=r
    json.dump(inv,open('/tmp/vision/inventory.json','w'))
    nfile=sum(1 for r in inv.values() for m in r.values() if 'zip' in m); tot=sum(m['zip'][1] for r in inv.values() for m in r.values() if 'zip' in m)
    nochk=sum(1 for r in inv.values() for m in r.values() if 'zip' in m and 'chk' not in m)
    print('symbols with >=1 monthly 5m file in 2026-01..11:',len(inv),'| files',nfile,'| total %.2f GB'%(tot/1e9),'| files without .CHECKSUM:',nochk)
    from collections import Counter
    c=Counter(m for r in inv.values() for m in r if 'zip' in r[m]); print('files per month:',dict(sorted(c.items())))
