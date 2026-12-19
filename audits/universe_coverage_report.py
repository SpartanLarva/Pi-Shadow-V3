#!/usr/bin/env python3
"""coverage_report.py (read-only). Universe/coverage lineage for the 5m collector.
Sources: current manifest (<DATA_ROOT>/universe_manifest.txt, 2026-11-01), manifest of 2026-10-13
(hygiene_archive/universe_manifest_20261013T151359Z/universe.txt + universe_meta.csv), 2026-12-05 exchangeInfo snapshot, 5m raw files."""
import csv, glob, gzip, json, os, datetime
import pyarrow.parquet as pq
R='<DATA_ROOT>/raw/ohlcv_5m'
snap=sorted(glob.glob('<DATA_ROOT>/exchange_info/*/*.json.gz'))[-1]
d=json.loads(gzip.open(snap).read())
S={s['baseAsset']+'_'+s['quoteAsset']:s for s in d['symbols'] if s['quoteAsset']=='USDT' and s.get('contractType')=='PERPETUAL'}
def rd(p): return [l.strip() for l in open(p) if l.strip() and not l.startswith('#')]
man_now=set(rd('<DATA_ROOT>/universe_manifest.txt'))
arch='<DATA_ROOT>/hygiene_archive/universe_manifest_20261013T151359Z/'
man_1013=set(rd(arch+'universe.txt'))
meta={r['symbol']:r for r in csv.DictReader(open(arch+'universe_meta.csv'))}
def ms(x): return datetime.datetime.fromtimestamp(x/1000,datetime.timezone.utc).strftime('%Y-%m-%d') if x and x<4e12 else '-'
trading=[k for k,s in S.items() if s['status']=='TRADING']
has5m={os.path.basename(f)[:-8] for f in glob.glob(R+'/*/*_USDT.parquet')}
print('snapshot',os.path.basename(snap),'| USDT perpetual in snapshot',len(S),'| TRADING',len(trading))
print('manifest 2026-10-13:',len(man_1013),'| manifest now (2026-11-01):',len(man_now),'| symbols with any 5m file:',len(has5m))
print('manifest source (PROVENANCE): stems of historical/*-15m.feather at 2026-10-13; "remaining ~309 TRADING symbols NOT covered"')
miss=[k for k in trading if k not in has5m]
print('\nTRADING now, NO 5m file at all: %d of %d'%(len(miss),len(trading)))
cut=int(datetime.datetime(2026,6,30,tzinfo=datetime.timezone.utc).timestamp()*1000)
old=[k for k in miss if S[k]['onboardDate']<cut]; new=[k for k in miss if S[k]['onboardDate']>=cut]
print('  of which listed BEFORE 2026-06-30 (coverage hole for the discovery period): %d'%len(old))
print('  of which listed on/after 2026-06-30 (new listings never added): %d'%len(new))
import collections
by=collections.Counter(ms(S[k]['onboardDate'])[:7] for k in miss)
print('  by onboard month:',dict(sorted(by.items())))
print('  examples listed before 2026-06-30:',sorted(old)[:25])
print('\nin manifest but not TRADING now (delisted/settling/absent):',len([k for k in man_now if k not in S or S[k]['status']!='TRADING']))
print('manifest symbols whose onboardDate is AFTER their first 15m candle (meta) -> backfilled before listing?:',
      [(k,ms(S[k]['onboardDate']),meta[k]['first'][:10]) for k in man_now if k in S and k in meta and ms(S[k]['onboardDate'])>meta[k]['first'][:10]][:10])
# first 5m candle with volume>0 per manifest symbol, vs onboardDate and 15m first
rows=[]
for k in sorted(has5m):
    fs=sorted(glob.glob('%s/*/%s.parquet'%(R,k)))
    first=None
    for f in fs:
        t=pq.read_table(f,columns=['timestamp','volume'])
        v=t['volume'].to_numpy(zero_copy_only=False); ts=t['timestamp'].to_numpy(zero_copy_only=False)
        nz=v>0
        if nz.any(): first=str(ts[nz][0])[:10]; break
    rows.append((k,'Y' if k in man_now else 'N','Y' if k in man_1013 else 'N',ms(S[k]['onboardDate']) if k in S else 'not in snapshot',S[k]['status'] if k in S else '-',meta[k]['first'][:10] if k in meta else '-',first or 'flat only',len(fs)))
with open('/tmp/tickchk/coverage_by_symbol.csv','w') as f:
    w=csv.writer(f); w.writerow(['symbol','in_manifest_now','in_manifest_2026-10-13','onboardDate_snapshot','status_snapshot','first_15m_as_of_2026-10-13','first_5m_candle_volume_gt0','n_5m_month_files']); w.writerows(rows)
late=[r for r in rows if r[6] not in('flat only',) and r[3] not in('-','not in snapshot') and r[6]>r[3]]
# first 5m (volume>0) later than onboardDate by >31 days
def dd(a,b): return (datetime.date.fromisoformat(a)-datetime.date.fromisoformat(b)).days
g=[r for r in rows if r[6]!='flat only' and r[3] not in('-','not in snapshot') and dd(r[6],r[3])>31 and r[6]>'2026-01-05']
print('\nsymbols whose first 5m candle (vol>0) is >31 days after onboardDate and after 2026-01-05 (history starts late):',len(g))
print('  by first-5m month:',dict(sorted(collections.Counter(r[6][:7] for r in g).items())))
print('  5m first-candle month distribution (all 5m symbols):',dict(sorted(collections.Counter(r[6][:7] for r in rows if r[6]!='flat only').items())))
