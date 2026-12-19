"""A2.0 data-sufficiency audit (protocol A2_0_protocol.md). Counts AVAILABILITY only: no returns, no factor values, no ranking outcomes.
Uses close*volume only to define the 40-coin dollar-volume universe (protocol §2). Blocks T_k = 2026-04-11 + 4k days; TRAIN: block end <= 2026-04-10; VALIDATION: 2026-04-11..2026-07-23 (26 blocks)."""
import glob, numpy as np, pandas as pd
D='<DATA_ROOT>/feature_store/'
T0=pd.Timestamp('2026-04-11',tz='UTC'); DAY=np.int64(86400*10**9); BAR=np.int64(900*10**9)
def blocks():
    ks=[];k=-300
    start=pd.Timestamp('2024-03-01',tz='UTC')
    while True:
        T=T0+pd.Timedelta(days=4*k)
        if T>=pd.Timestamp('2026-07-24',tz='UTC'): break
        if T>=start: ks.append(k)
        k+=1
    return ks
KS=blocks()
def Tns(k): return (T0+pd.Timedelta(days=4*k)).value
data={}
for f in sorted(glob.glob(D+'*.feather')):
    s=f.split('/')[-1][:-8]
    d=pd.read_feather(f,columns=['date','close','volume','funding_rate']).sort_values('date')
    t=pd.DatetimeIndex(d.date).as_unit('ns').asi8
    ok=(~d.close.isna().values)&(~d.volume.isna().values)
    data[s]=dict(t=t,close_ok=~d.close.isna().values,ok=ok,dv=np.where(ok,d.close.values*d.volume.values,0.0),fund_ok=~d.funding_rate.isna().values)
def cs(a): return np.concatenate([[0],np.cumsum(a)])
for s,v in data.items(): v['cs_ok']=cs(v['ok'].astype(np.int64)); v['cs_dv']=cs(v['dv']); v['cs_f']=cs(v['fund_ok'].astype(np.int64))
def has_bar(v,tt): # bar opening exactly at tt with close present
    i=np.searchsorted(v['t'],tt); return (i<len(v['t'])) and v['t'][i]==tt and v['close_ok'][i]
def daily_points(v,T,n): return all(has_bar(v,T-j*DAY-BAR) for j in range(n+1))
rows=[]
for k in KS:
    T=Tns(k); cand={}
    for s,v in data.items():
        if v['t'][0]>T-90*DAY: continue
        lo=np.searchsorted(v['t'],T-28*DAY); hi=np.searchsorted(v['t'],T)
        n=v['cs_ok'][hi]-v['cs_ok'][lo]
        if n<0.95*2688: continue
        cand[s]=(v['cs_dv'][hi]-v['cs_dv'][lo])/max(n,1)
    uni=sorted(cand,key=lambda s:-cand[s])[:40]
    r={'k':k,'T':pd.Timestamp(T,tz='UTC').date(),'cand':len(cand),'uni':len(uni)}
    btc_ok={L:daily_points(data['BTC_USDT'],T,L) for L in (7,28)}
    for L in (7,28):
        pts=[s for s in uni if daily_points(data[s],T,L)]
        r[f'mom_L{L}']=len(pts)                 # F1,F2,F6 need L+1 points
        r[f'vol_L{L}']=len(pts)                 # F3 same points
        r[f'beta_L{L}']=len(pts) if btc_ok[L] else 0
        fn=[]
        for s in pts:
            v=data[s]; lo=np.searchsorted(v['t'],T-L*DAY); hi=np.searchsorted(v['t'],T)
            if (v['cs_f'][hi]-v['cs_f'][lo])>=0.95*96*L: fn.append(s)
        r[f'fund_L{L}']=len(fn)
    rows.append(r)
R=pd.DataFrame(rows); R['seg']=np.where(pd.to_datetime(R['T'])+pd.Timedelta(days=4)<=pd.Timestamp('2026-04-10'),'TRAIN',np.where((pd.to_datetime(R['T'])>=pd.Timestamp('2026-04-11'))&(pd.to_datetime(R['T'])<pd.Timestamp('2026-07-24')),'VALID','other'))
cells=[c for c in R.columns if c.split('_')[0] in ('mom','vol','beta','fund')]
print('blocks total',len(R),'| first T with >=30 candidates:',R.loc[R.cand>=30,'T'].min(),'| first T with 40-coin universe:',R.loc[R.uni>=40,'T'].min())
for seg in ('TRAIN','VALID'):
    S=R[R.seg==seg]; print(f'--- {seg}: blocks {len(S)}, universe size median {S.uni.median():.0f} min {S.uni.min()}')
    for c in cells:
        v=S[c]; print(f'  {c:9s} valid(>=30 ranked) {(v>=30).sum():4d}/{len(S)}  ranked median {v.median():.0f} min {v.min()}')
