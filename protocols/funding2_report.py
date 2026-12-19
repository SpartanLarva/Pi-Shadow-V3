#!/usr/bin/env python3
"""FUNDING-2 report (descriptive; spec protocols/FUNDING_2_spec.md)."""
import numpy as np, pandas as pd
R='<V3_REPO>/protocols/results/'; rng=np.random.default_rng(20261211); NB_=2000
X=pd.read_parquet(R+'FUNDING2_rows_20261207.parquet'); E=X[X.elig&X.r8prev.notna()&X.y_post.notna()].copy()
EDG=np.array([-2,0.5,1.5,5,10]); BN=['<-2','[-2,0.5)','[0.5,1.5)','[1.5,5)','[5,10)','>=10']; E['bin']=np.searchsorted(EDG,E.r8prev.to_numpy(),side='right')
L=[]; P=L.append
def sdw(df,col):
    """symbol-day weighted mean (cells=symbol,day), symbol-cluster bootstrap CI"""
    g=df.dropna(subset=[col]).groupby(['symbol','day'])[col].mean()
    if len(g)==0: return None
    cs=g.groupby(level=0).agg(['sum','count']); s=cs['sum'].to_numpy(); n=cs['count'].to_numpy(); m=len(cs)
    idx=rng.integers(0,m,(NB_,m)); mm=s[idx].sum(1)/n[idx].sum(1); return s.sum()/n.sum(),np.percentile(mm,[2.5,97.5]),len(g),m
def f(r): return '   n/a                ' if r is None else f'{r[0]:+7.2f} [{r[1][0]:+6.1f},{r[1][1]:+6.1f}] c={r[2]:5d} s={r[3]:3d}'
P(f'FUNDING-2 REPORT (Jan31-Jun30 discovery). rows eligible with prior rate: {len(E)}; bps; CI = symbol-cluster bootstrap B={NB_} (descriptive); weighting = symbol-day cells; c=cells, s=symbols')
P('\n1. y_post (1h after settlement vs market) by prior-rate bin: row-weighted vs symbol-day weighted, by interval')
for name,sel in (('ALL',E.interval.notna()),('1h',E.interval==1),('4h',E.interval==4),('8h',E.interval==8)):
    P(f'\n  interval {name}\n   bin        rows   row-mean   symbol-day mean [CI symbol]')
    for b in range(6):
        g=E[sel&(E.bin==b)]
        if len(g)==0: continue
        P(f'   {BN[b]:10s} {len(g):7d}  {g.y_post.mean():+7.2f}   {f(sdw(g,"y_post"))}')
P('\n2. Paired placebo mid-interval (4h and 8h rows only): y_post(settlement) vs y_mid(same symbol, same prior rate, window in the middle of the interval)')
Q=E[E.interval.isin((4,8))&E.y_mid.notna()].copy(); Q['diff']=Q.y_post-Q.y_mid
P(' bin        rows  y_post sdw             y_mid sdw              DIFF (settlement - mid) sdw [CI symbol]')
for b in range(6):
    g=Q[Q.bin==b]
    if len(g)==0: continue
    P(f' {BN[b]:10s} {len(g):6d} {f(sdw(g,"y_post"))[:33]}  {f(sdw(g,"y_mid"))[:33]}  {f(sdw(g,"diff"))}')
g=Q; P(f' ALL        {len(g):6d} {f(sdw(g,"y_post"))[:33]}  {f(sdw(g,"y_mid"))[:33]}  {f(sdw(g,"diff"))}')
P('\n3. Prior 8h move vs market (bps) x prior-rate group: y_post / y_mid symbol-day means, cells')
E['fg']=np.where(E.r8prev<-2,'low(<-2)',np.where(E.r8prev>=1.5,'high(>=1.5)','normal')); E['mb']=pd.cut(E.y_8h,[-np.inf,-50,-10,10,50,np.inf],right=False,labels=['<-50','[-50,-10)','[-10,10)','[10,50)','>=50'])
for fg in ('low(<-2)','normal','high(>=1.5)'):
    P(f'\n  prior-rate group {fg}\n   move8h       rows    y_post sdw                 y_mid sdw (4h/8h only)')
    for mb in ['<-50','[-50,-10)','[-10,10)','[10,50)','>=50']:
        g=E[(E.fg==fg)&(E.mb==mb)]
        if len(g)<30: continue
        P(f'   {mb:10s} {len(g):7d}   {f(sdw(g,"y_post"))[:33]}   {f(sdw(g,"y_mid"))[:33]}')
P('\n4. Economics, direction "with the crowd" (long if prior r8>=1.5, short if prior r8<-2), bps. net_before_fee = y_post - rate_s (long) / -y_post + rate_s (short), already includes the funding paid at settlement s; fee 10 bps round trip per coin')
E['a']=np.where(E.r8prev>=1.5,E.y_post-E.rate,np.where(E.r8prev<-2,-E.y_post+E.rate,np.nan))
for name,sel in (('ALL',E.interval.notna()),('4h+8h',E.interval.isin((4,8))),('1h',E.interval==1)):
    P(f'\n  interval {name}\n   bin        rows  rate_s mean   net_before_fee sdw [CI symbol]            after 10bps fee')
    for b in (0,3,4,5):
        g=E[sel&(E.bin==b)]
        if len(g)==0: continue
        r=sdw(g,'a'); P(f'   {BN[b]:10s} {len(g):6d}  {g.rate.mean():+7.2f}   {f(r)}   {r[0]-10:+7.2f}')
P('\n5. Concentration, aligned value a = net_before_fee (row level), by bin (all intervals)')
P(' bin        rows symbols top5 share rows  top5 share of sum(a)  share symbols with mean(a)>0  mean a  mean a w/o top5 contributors  CI symbol (row-weighted)   CI moment')
rows5=[]
for b in (0,3,4,5):
    g=E[(E.bin==b)&E.a.notna()]; sm=g.groupby('symbol').a.agg(['sum','count','mean']); top=sm['sum'].sort_values(ascending=False).head(5).index
    tr=g.symbol.isin(top)
    cs=g.groupby('symbol').a.agg(['sum','count']); idx=rng.integers(0,len(cs),(NB_,len(cs))); ci=np.percentile(cs['sum'].to_numpy()[idx].sum(1)/cs['count'].to_numpy()[idx].sum(1),[2.5,97.5])
    cm=g.groupby('slot').a.agg(['sum','count']); idx=rng.integers(0,len(cm),(NB_,len(cm))); cim=np.percentile(cm['sum'].to_numpy()[idx].sum(1)/cm['count'].to_numpy()[idx].sum(1),[2.5,97.5])
    P(f' {BN[b]:10s} {len(g):6d} {len(sm):6d}   {tr.mean():.3f}            {sm["sum"].sort_values(ascending=False).head(5).sum()/sm["sum"].sum():.3f}                {(sm["mean"]>0).mean():.3f}               {g.a.mean():+6.2f}   {g[~tr].a.mean():+6.2f}                       [{ci[0]:+6.1f},{ci[1]:+6.1f}]       [{cim[0]:+6.1f},{cim[1]:+6.1f}]')
P('\nMDE80 for 122 days on the symbol-day weighted aligned net (SE from symbol bootstrap, 151 discovery days): 3.08*SE*sqrt(151/122)')
for b in (0,3,4,5):
    g=E[(E.bin==b)&E.a.notna()]; r=sdw(g,'a'); se=(r[1][1]-r[1][0])/3.92; P(f' {BN[b]:10s} mean {r[0]:+6.2f} SE {se:.2f} MDE80 {3.08*se*np.sqrt(151/122):.1f}  symbols {r[3]}')
open(R+'FUNDING2_report_20261207.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
