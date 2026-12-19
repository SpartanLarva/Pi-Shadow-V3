#!/usr/bin/env python3
"""FUNDING-3 report (descriptive; spec protocols/FUNDING_3_spec.md, tag FUNDING-3-spec)."""
import numpy as np, pandas as pd
R='<V3_REPO>/protocols/results/'; rng=np.random.default_rng(20261212); NB_=2000
X=pd.read_parquet(R+'FUNDING3_rows_20261207.parquet'); T=X.t.to_numpy('int64'); SO=T-(T//300000)*300000
EDG=np.array([-2,0.5,1.5,5,10]); BN=['<-2','[-2,0.5)','[0.5,1.5)','[1.5,5)','[5,10)','>=10']
E=X[X.elig&X.r8prev.notna()&X.interval.isin([4,8])].copy(); E['bin']=np.searchsorted(EDG,E.r8prev.to_numpy(),side='right')
E['grp']=np.where(E.bin==0,'<-2',np.where(E.bin==3,'[1.5,5)',np.where(E.bin==4,'[5,10)','x')))
GR=['<-2','[1.5,5)','[5,10)','[1.5,10)']
def sub(g): return E[(E.grp==g)|((E.bin.isin([3,4]))&(g=='[1.5,10)'))] if g!='[1.5,10)' else E[E.bin.isin([3,4])]
def sdw(df,col):
    g=df.dropna(subset=[col]).groupby(['symbol','day'])[col].mean()
    if len(g)==0: return None
    cs=g.groupby(level=0).agg(['sum','count']); s=cs['sum'].to_numpy(); n=cs['count'].to_numpy(); m=len(cs)
    idx=rng.integers(0,m,(NB_,m)); mm=s[idx].sum(1)/n[idx].sum(1); return s.sum()/n.sum(),np.percentile(mm,[2.5,97.5]),len(g),m
def f(r): return '   n/a                ' if r is None else f'{r[0]:+7.2f} [{r[1][0]:+6.1f},{r[1][1]:+6.1f}] c={r[2]:5d} s={r[3]:3d}'
L=[]; P=L.append
P('FUNDING-3 REPORT (Jan31-Jun30 discovery; 4h/8h symbols only; bps; symbol-day weighting; CI = symbol-cluster bootstrap B=2000, descriptive)')
P('\nA1. Signed offset of the settlement time relative to the START of its 5m slot (ms), all %d settlement rows'%len(X))
P('   share t>=slot start: %.4f; median %d ms; p90 %d; p99 %d; max %d; share with offset >60 s from slot grid: %.4f'%((SO>=0).mean(),np.median(SO),np.percentile(SO,90),np.percentile(SO,99),SO.max(),(X.off>60000).mean()))
P('A2. FUNDING-2 code: y_post = open[s]->open[s+12]; net = +-(y_post - rate_s) i.e. entry at open[s] (the first trade of the slot, median 1 ms BEFORE settlement) and funding rate_s paid.')
P('\nA3. Decomposition of the post-settlement hour (entry at slot s open) and economics with realistic entry AFTER settlement')
P('   group        rows  r_s mean | y_first(0-5m) sdw            | y_late(5-60m) sdw             | y_post(0-60m) sdw')
for g in GR:
    d=sub(g); P(f'   {g:10s} {len(d):6d} {d.rate.mean():+7.2f} | {f(sdw(d,"y_first"))} | {f(sdw(d,"y_late"))} | {f(sdw(d,"y_post"))}')
P('   direction "with the crowd": long if r8prev>=1.5, short if r8prev<-2 (sign = +1/-1 on y); fee 10 bps round trip')
E['sg']=np.where(E.r8prev>=1.5,1.0,np.where(E.r8prev<-2,-1.0,np.nan))
E['a_late']=E.sg*E.y_late; E['a_post_nofund']=E.sg*E.y_post; E['a_post_pay']=E.sg*E.y_post-E.sg*E.rate
P('   group        rows | A: entry open[s+1], no funding paid: gross [CI]      after fee | B: entry open[s] no funding (upper bound) after fee | C: entry open[s] funding paid (FUNDING-2) after fee')
for g in GR:
    d=sub(g)
    if g=='<-2': d=d[d.sg==-1]
    r1=sdw(d,'a_late'); r2=sdw(d,'a_post_nofund'); r3=sdw(d,'a_post_pay')
    P(f'   {g:10s} {len(d):6d} | {f(r1)}  {r1[0]-10:+7.2f} | {r2[0]-10:+7.2f} | {r3[0]-10:+7.2f}')
P('\nB. Hour BEFORE settlement, y_pre = open[s-12]->open[s] (market-adjusted). Mechanism prediction: sign opposite to y_post (high rate: y_pre<0; rate<-2: y_pre>0)')
P('   group        rows | y_pre sdw                     | y_post sdw                    | y_mid sdw (4h/8h)             | y_pre - y_mid sdw (paired)')
E['d_pm']=E.y_pre-E.y_mid
for g in GR:
    d=sub(g); P(f'   {g:10s} {len(d):6d} | {f(sdw(d,"y_pre"))} | {f(sdw(d,"y_post"))} | {f(sdw(d,"y_mid"))} | {f(sdw(d,"d_pm"))}')
P('   by interval (4h / 8h):')
for g in GR:
    for iv in (4,8):
        d=sub(g); d=d[d.interval==iv]; P(f'   {g:10s} {iv}h {len(d):6d} | y_pre {f(sdw(d,"y_pre"))} | y_post {f(sdw(d,"y_post"))}')
P('\nC. Two-way clustered SE and MDE80 for contrast d = y_post - y_mid (paired rows, symbol-day weights), and d2 = y_late - y_mid (approx.)')
def cl(w,u,key):
    s=pd.Series(u).groupby(key).sum(); return float((s**2).sum())
def se2(df,col):
    d=df.dropna(subset=[col]).copy(); w=1.0/d.groupby(['symbol','day'])[col].transform('count').to_numpy(); v=d[col].to_numpy(); m=(w*v).sum()/w.sum(); u=w*(v-m)/w.sum()
    ks=d.symbol.to_numpy(); km=d.slot.to_numpy(); kd=d.day.to_numpy(); kc=(d.symbol+'|'+d.day.astype(str)).to_numpy(); kr=np.arange(len(d))
    Vs=cl(w,u,ks); Vm=cl(w,u,km); Vd=cl(w,u,kd); Vc=cl(w,u,kc); Vr=cl(w,u,kr)
    r=dict(m=m,n=len(d),ns=len(set(ks)),nm=len(set(km)),nd=len(set(kd)),se_sym=Vs**.5,se_mom=Vm**.5,se_day=Vd**.5,se_sxm=max(Vs+Vm-Vr,0)**.5,se_sxd=max(Vs+Vd-Vc,0)**.5)
    r['se_max']=max(r['se_sym'],r['se_mom'],r['se_day'],r['se_sxm'],r['se_sxd']); return r
E['d_pm_post']=E.y_post-E.y_mid; E['d2']=E.y_late-E.y_mid
f_=lambda x: 3.08*x*np.sqrt(151/122)
for col,name in (('d_pm_post','d = y_post - y_mid'),('d2','d2 = y_late - y_mid')):
    P(f'\n  {name}')
    P('   group        rows  syms  moments days |  mean  | SE sym  SE mom  SE day  SE symxmom  SE symxday | MDE80(122d) from SE: sym / symxmom / symxday / max')
    for g in GR:
        d=sub(g); r=se2(d,col)
        P(f'   {g:10s} {r["n"]:6d} {r["ns"]:4d} {r["nm"]:6d} {r["nd"]:4d} | {r["m"]:+6.2f} | {r["se_sym"]:6.2f} {r["se_mom"]:7.2f} {r["se_day"]:7.2f} {r["se_sxm"]:10.2f} {r["se_sxd"]:11.2f} | {f_(r["se_sym"]):5.1f} / {f_(r["se_sxm"]):5.1f} / {f_(r["se_sxd"]):5.1f} / {f_(r["se_max"]):5.1f}')
open(R+'FUNDING3_report_20261207.txt','w').write('\n'.join(L)); print('\n'.join(L))
