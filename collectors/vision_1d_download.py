#!/usr/bin/env python3
"""vision_1d_download.py - one-off immutable copy of Binance Vision USD-M monthly 5m klines (2026-01..2026-11).

Why: our own 5m files cover only the 383 symbols of the 15m-derived manifest and have known defects (October 2026 volumes,
month-end tail). Vision is the exchange's own independent archive. This copy is a NEW data version with lineage; it never touches
<DATA_ROOT>/raw/ and never overwrites a file.
Layout: <DATA_ROOT>/vision_1d/<YYYY-MM>/<SYMBOL>-5m-<YYYY-MM>.zip (+ .CHECKSUM as published) and manifest.jsonl
        (source url, bytes, sha256 computed, sha256 published, match flag, downloaded_utc). Originals are kept untouched.
Input : inventory_20261205.json (from vision_inventory.py). Resumable: existing files with matching checksum are skipped."""
import hashlib, json, os, sys, time, urllib.request, urllib.parse, concurrent.futures as cf
from datetime import datetime, timezone
B="https://data.binance.vision/"
OUT="<DATA_ROOT>/vision_1d"
inv=json.load(open("<DATA_ROOT>/vision_5m/inventory_20261205.json"))
jobs=[(s,m,v['zip'][0].replace('/5m/','/1d/').replace('-5m-','-1d-'),v['chk'][0].replace('/5m/','/1d/').replace('-5m-','-1d-')) for s,r in inv.items() for m,v in r.items() if 'zip' in v and 'chk' in v]
def fetch(key):
    url=B+urllib.parse.quote(key)
    for i in range(5):
        try:
            with urllib.request.urlopen(url,timeout=60) as r: return r.read()
        except Exception as e: last=e; time.sleep(3*(i+1))
    raise last
def one(j):
    s,m,zk,ck=j
    d="%s/%s"%(OUT,m); os.makedirs(d,exist_ok=True)
    zp=os.path.join(d,os.path.basename(zk)); cp=zp+".CHECKSUM"
    try:
        if os.path.exists(zp) and os.path.exists(cp):
            pub=open(cp).read().split()[0]
            if hashlib.sha256(open(zp,'rb').read()).hexdigest()==pub: return dict(sym=s,month=m,status='skip_ok')
        chk=fetch(ck).decode(); pub=chk.split()[0]
        body=fetch(zk); h=hashlib.sha256(body).hexdigest()
        rec=dict(sym=s,month=m,url=B+zk,bytes=len(body),sha256=h,sha256_published=pub,match=(h==pub),downloaded_utc=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ'),status='ok' if h==pub else 'CHECKSUM_MISMATCH')
        if h==pub:
            for p,b in ((zp,body),(cp,chk.encode())):
                with open(p+'.tmp','wb') as f: f.write(b); f.flush(); os.fsync(f.fileno())
                os.replace(p+'.tmp',p)
        return rec
    except Exception as e:
        return dict(sym=s,month=m,status='ERROR',error=str(e)[:200])
if __name__=='__main__':
    print('jobs',len(jobs),flush=True)
    n=0;bad=0
    with cf.ThreadPoolExecutor(int(os.environ.get("WORKERS","8"))) as ex, open(OUT+'/manifest.jsonl','a') as mf:
        for r in ex.map(one,jobs):
            n+=1
            if r['status'] not in('ok','skip_ok'): bad+=1
            mf.write(json.dumps(r,ensure_ascii=False)+'\n'); mf.flush()
            if n%500==0: print('done',n,'bad',bad,flush=True)
    print('FINISHED',n,'bad',bad,flush=True)
