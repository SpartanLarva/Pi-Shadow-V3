#!/usr/bin/env python3
"""VOLPKG-1 report (descriptive; spec protocols/VOLPKG_1_spec.md). Reads only files produced by volpkg_run.py (Jan-Jun) + raw/funding for Jan-Jun."""
import sys, os, numpy as np, pandas as pd
from scipy.stats import trim_mean
R='<V3_REPO>/protocols/results/'; HS=(1,3,12,24,48); KS=(2,4,8,16); TY=('raw','mkt','btc'); BN=['<0.5x','0.5-1x','1-2x','2-4x','4-8x','8-16x','>=16x']; GN=['all','excl delist30','delist30 only','30-60d after listing','>=60d']
rng=np.random.default_rng(20261208); B=2000
L=[]; P=lambda s='': L.append(s)
def boot(cl,x):
    u,inv=np.unique(cl,return_inverse=True); n=np.bincount(inv); s=np.bincount(inv,weights=x); m=len(u)
    idx=rng.integers(0,m,(B,m)); mm=s[idx].sum(1)/n[idx].sum(1)*1e4
    return np.percentile(mm,[2.5,97.5])
def fmt(x): return f'{x:+8.2f}'
# ---------- A. candle gradient
Z=np.load(R+'VOLPKG1_candle_agg_20261207.npz'); N=Z['N']; S=Z['S']; syms=Z['syms']
P(f'VOLPKG-1 REPORT (Jan31-Jun30 discovery, exploratory). symbols {len(syms)}'); P()
P('A. CANDLE-LEVEL GRADIENT (all eligible candles incl. onboard>=30d). bps. pooled / symbol-equal-weight / share of symbols with mean<0')
for ty in (1,2):
    for hi,H in enumerate(HS):
        P(f'\n  label={TY[ty]}  H={H}   group=all')
        P('   bin        candles      pooled   symEqW   neg-share  symbols')
        for b in range(7):
            n=N[:,0,b,hi,ty]; s=S[:,0,b,hi,ty]; m=n>0
            P(f'   {BN[b]:9s} {int(n.sum()):9d} {fmt(s.sum()/n.sum()*1e4)} {fmt((s[m]/n[m]).mean()*1e4)}   {(s[m]/n[m]<0).mean():6.3f}   {m.sum():4d}')
        n=N[:,0,:,hi,ty].sum(1); s=S[:,0,:,hi,ty].sum(1); m=n>0; P(f'   {"ALL":9s} {int(n.sum()):9d} {fmt(s.sum()/n.sum()*1e4)} {fmt((s[m]/n[m]).mean()*1e4)}')
P('\n  Pooled mean by group (bps), bins x H; label=mkt then btc')
for ty in (1,2):
    for g in range(1,5):
        P(f'\n  label={TY[ty]} group={GN[g]}   (cols: H=1,3,12,24,48; candles for H=12 in brackets)')
        for b in range(7):
            n=N[:,g,b,:,ty].sum(0); s=S[:,g,b,:,ty].sum(0)
            P(f'   {BN[b]:9s} '+' '.join(fmt(s[i]/n[i]*1e4) if n[i]>0 else '     n/a' for i in range(5))+f'   [{int(n[2])}]')
# ---------- B. episodes
E=pd.read_parquet(R+'VOLPKG1_episodes_20261207.parquet'); E['date']=pd.to_datetime(E.day,unit='D')
inD=np.isfinite(E.ttd)&(E.ttd>=0)&(E.ttd<=30)
GRP={'all':np.ones(len(E),bool),'excl delist30':~inD.values,'delist30 only':inD.values,'30-60d after listing':((E.dson>=30)&(E.dson<60)).values,'>=60d':(E.dson>=60).values}
def stats(df,col,ci=True):
    x=df[col].to_numpy(float); f=np.isfinite(x); d=df[f]; x=x[f]
    if len(x)==0: return None
    dd=d.day.to_numpy(); ss=d.symbol.to_numpy()
    cnt=pd.Series(dd).value_counts(); top5=cnt.head(5).sum()/len(x); top5s=pd.Series(ss).value_counts().head(5).sum()/len(x)
    keep=~np.isin(dd,cnt.index[:5].to_numpy())
    r=dict(n=len(x),days=len(cnt),syms=len(set(ss)),top5d=top5,top5s=top5s,pooled=x.mean()*1e4,med=np.median(x)*1e4,pos=(x>0).mean(),ex5=x[keep].mean()*1e4 if keep.any() else np.nan,trim=trim_mean(x,0.05)*1e4)
    sm=pd.Series(x).groupby(ss).mean(); r['symeq']=sm.mean()*1e4
    if ci: r['ci_d']=boot(dd,x); r['ci_s']=boot(ss,x)
    return r
P('\n\nB. EPISODES  (episode = first >=k x candle after 12 calm candles). bps. CI = descriptive bootstrap (day clusters / symbol clusters), NOT a test')
for k in KS:
    for H in HS:
        P(f'\n  k={k}x  H={H}   group=all')
        df=E[(E.k==k)]
        P('   label  episodes days syms top5days top5syms  pooled   [CI day]            [CI symbol]        symEqW   median  %pos  ex-top5days  trim5%')
        for ty in ('mkt','btc','raw'):
            r=stats(df,f'y{ty}_{H}')
            if r: P(f'   {ty:5s} {r["n"]:8d} {r["days"]:4d} {r["syms"]:4d}  {r["top5d"]:.3f}   {r["top5s"]:.3f}  {fmt(r["pooled"])} [{r["ci_d"][0]:+7.1f},{r["ci_d"][1]:+7.1f}] [{r["ci_s"][0]:+7.1f},{r["ci_s"][1]:+7.1f}] {fmt(r["symeq"])} {fmt(r["med"])} {r["pos"]:.3f} {fmt(r["ex5"])} {fmt(r["trim"])}')
P('\n\nC. GROUPS, k=16 (pooled mean bps [CI day]; n in brackets)')
for ty in ('mkt','btc'):
    for H in (3,12,48):
        P(f'\n  label={ty} H={H}')
        for gn in GN:
            df=E[(E.k==16)&GRP[gn]]; r=stats(df,f'y{ty}_{H}')
            if r: P(f'   {gn:22s} n={r["n"]:6d} days={r["days"]:3d} syms={r["syms"]:3d}  {fmt(r["pooled"])} [{r["ci_d"][0]:+7.1f},{r["ci_d"][1]:+7.1f}]  symEqW {fmt(r["symeq"])}  median {fmt(r["med"])}')
P('\n  Same, k=8 and k=4 (mkt, H=12): all / excl delist30')
for k in (4,8):
    for gn in ('all','excl delist30'):
        r=stats(E[(E.k==k)&GRP[gn]],'ymkt_12'); P(f'   k={k} {gn:15s} n={r["n"]:6d} {fmt(r["pooled"])} [{r["ci_d"][0]:+7.1f},{r["ci_d"][1]:+7.1f}] symEqW {fmt(r["symeq"])}')
P('\n\nD. BY MONTH, k=16, mkt H=12 / btc H=12 / mkt H=48 (pooled bps, n)')
mn=lambda m: str(np.datetime64('1970-01')+int(m))
for m,df in E[E.k==16].groupby('month'):
    a=df.ymkt_12.dropna(); b=df.ybtc_12.dropna(); c=df.ymkt_48.dropna()
    P(f'   {mn(m)}  n={len(a):6d}  mkt12 {fmt(a.mean()*1e4)}   btc12 {fmt(b.mean()*1e4)}   mkt48 {fmt(c.mean()*1e4)}')
P('\n\nE. PRIOR-MOVE CONTROL (z_t = candle return / own median |ret|; z_run = 12-candle run / (median*sqrt13)); pooled bps of y_mkt, n')
ZB=[-np.inf,-4,-1,1,4,np.inf]; ZN=['<=-4','(-4,-1]','(-1,1)','[1,4)','>=4']
for k in (16,8):
    for H in (12,48):
        df=E[E.k==k].copy(); df['y']=df[f'ymkt_{H}']; df=df[np.isfinite(df.y)&np.isfinite(df.zt)&np.isfinite(df.zrun)]
        df['bt']=pd.cut(df.zt,ZB,right=False,labels=ZN); df['br']=pd.cut(df.zrun,ZB,right=False,labels=ZN)
        P(f'\n  k={k} H={H}   by z_t:    '+'   '.join(f'{b}: {len(g):6d} {g.y.mean()*1e4:+7.1f}' for b,g in df.groupby('bt',observed=True)))
        P(f'           by z_run:  '+'   '.join(f'{b}: {len(g):6d} {g.y.mean()*1e4:+7.1f}' for b,g in df.groupby('br',observed=True)))
        c3=lambda z: np.where(z<=-1,'down',np.where(z>=1,'up','flat'))
        df['c_t']=c3(df.zt); df['c_r']=c3(df.zrun); P('           3x3 (rows z_t, cols z_run): n / pooled mean bps')
        for a in ('down','flat','up'):
            P('             '+f'{a:5s} '+'  '.join(f'{b}: {len(g):6d} {g.y.mean()*1e4:+7.1f}' if len(g) else f'{b}: n/a' for b,g in [(b,df[(df.c_t==a)&(df.c_r==b)]) for b in ('down','flat','up')]))
        # also share of non-reversion: sign of own raw
P('\n\nF. HORIZON PROFILE k=16 (pooled bps); share of H=1 in H=12 effect')
for ty in ('raw','mkt','btc'):
    P(f'   {ty:4s} '+'  '.join(f'H={H}: {E[E.k==16][f"y{ty}_{H}"].mean()*1e4:+8.2f}' for H in HS))
m1=E[E.k==16].ymkt_1.mean(); m12=E[E.k==16].ymkt_12.mean(); P(f'   mkt: H=1 / H=12 = {m1/m12:.2f}')
# ---------- G. funding
P('\n\nG. FUNDING availability (raw/funding = V2 archive, NOT V3 lineage), k=16 episodes')
e16=E[E.k==16].copy(); e16['ts']=pd.to_datetime((e16.slot.astype('int64')+int(np.datetime64('2026-01-01').astype('datetime64[ms]').astype('int64'))//300000)*300000,unit='ms',utc=True); e16['ym']=e16.ts.dt.strftime('%Y-%m')
last=[]; allr=[]; have=0; tot=len(e16)
for (s,ym),g in e16.groupby(['symbol','ym']):
    f=f'<DATA_ROOT>/raw/funding/{ym}/{s[:-4]}_USDT.parquet'
    if not os.path.exists(f): continue
    fr=pd.read_parquet(f)[['timestamp','rate']].sort_values('timestamp'); 
    if not len(fr): continue
    idx=np.searchsorted(fr.timestamp.values.astype('datetime64[ns]'),g.ts.dt.tz_convert(None).values.astype('datetime64[ns]'),side='right')-1
    ok=idx>=0; have+=ok.sum(); last+=list(fr.rate.values[idx[ok]]); allr.append(np.full(int(ok.sum()),fr.rate.mean()))
last=np.array(last)*1e4; 
P(f'   episodes {tot}; with a funding record <=t in the same month file: {have} ({have/tot:.3f})')
if have: 
    ar=np.concatenate(allr)
    P(f'   mean last funding rate before t (bps per settlement): episodes {last.mean():+.3f}  same symbol-months unconditional (episode-weighted) {np.mean(ar)*1e4:+.3f};  share positive at episode {(last>0).mean():.3f}')
open(R+'VOLPKG1_report_20261207.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
