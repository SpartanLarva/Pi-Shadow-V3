"""EXEC-2 implementation shortfall (spec protocols/EXEC_2_spec.md). Reads quotes ONLY via loader.load_quotes (v1.4)."""
import sys; sys.path.insert(0,'<V3_REPO>/data_contract')
import numpy as np,pandas as pd,loader
from numpy.lib.stride_tricks import sliding_window_view as swv
days=[str(d.date()) for d in pd.date_range('2026-11-11','2026-12-04')]
Q=loader.load_quotes(days,purpose='EXEC-2 implementation shortfall (descriptive, random entry, no signal)',columns=['timestamp','symbol','spr_bps_med','bid_usd_med','ask_usd_med','mid_last'])
Q['timestamp']=Q.timestamp.dt.tz_convert('UTC').dt.tz_localize(None); Q=Q.drop_duplicates(['timestamp','symbol'])
assert Q.timestamp.max()<pd.Timestamp('2026-12-05')
grid=pd.date_range(Q.timestamp.min().floor('min'),Q.timestamp.max(),freq='min'); NG=len(grid); print('rows',len(Q),'symbols',Q.symbol.nunique(),'grid',grid[0],grid[-1])
m=Q.assign(top=Q[['bid_usd_med','ask_usd_med']].min(axis=1)).groupby('symbol').agg(s=('spr_bps_med','median'),t=('top','median'))
D2=sorted(m[(m.s<=10)&(m.t>=1000)].index); open('protocols/results/EXEC2_D2_symbols_20261208.txt','w').write('\n'.join(D2)); print('D2',len(D2),'of',len(m))
TS=(5,15,30); out=[]
for sym,g in Q.groupby('symbol'):
    g=g.set_index('timestamp').reindex(grid); mid=g.mid_last.values; spr=g.spr_bps_med.values
    ok=~np.isnan(mid)&~np.isnan(spr)&(mid>0)
    if ok.sum()<1000: continue
    bid=mid*(1-spr/2e4); ask=mid*(1+spr/2e4)
    idx=np.where(grid.minute%15==0)[0]; idx=idx[(idx>=1)&(idx+max(TS)+14<NG)]; idx=idx[ok[idx-1]]
    R=pd.DataFrame({'sym':sym,'day':grid[idx].normalize(),'spr0':spr[idx-1]})
    for T in TS:
        j=idx+T+14; okv=ok[j]&swv(ok,T)[idx].all(1)&ok[idx+T-1]
        bw=swv(bid,T)[idx]; aw=swv(ask,T)[idx]; mk=mid[j]
        # buy
        B=bid[idx-1]; A0=ask[idx-1]; c=ask[idx+T-1]
        for crit,fl in (('touch',(bw<B[:,None]).any(1)),('through',(aw<=B[:,None]).any(1))):
            d=np.where(fl,(mk-B)/B*1e4,(mk-c)/c*1e4-5)-((mk-A0)/A0*1e4-5)
            R[f'f_buy_{T}_{crit}']=np.where(okv,fl.astype(float),np.nan); R[f'd_buy_{T}_{crit}']=np.where(okv,d,np.nan)
        S=ask[idx-1]; b0=bid[idx-1]; c=bid[idx+T-1]
        for crit,fl in (('touch',(aw>S[:,None]).any(1)),('through',(bw>=S[:,None]).any(1))):
            d=np.where(fl,(S-mk)/S*1e4,(c-mk)/c*1e4-5)-((b0-mk)/b0*1e4-5)
            R[f'f_sell_{T}_{crit}']=np.where(okv,fl.astype(float),np.nan); R[f'd_sell_{T}_{crit}']=np.where(okv,d,np.nan)
    out.append(R)
P=pd.concat(out,ignore_index=True); print('placements',len(P),'symbols',P.sym.nunique(),'days',P.day.nunique())
P.to_parquet('protocols/results/EXEC2_shortfall_20261208.parquet')
P['d2']=P.sym.isin(D2); P['str']=pd.cut(P.spr0,[-1,3,6,10,1e9],labels=['<3','3-6','6-10','>10']).astype(str)
rng=np.random.default_rng(20261208); NB=2000
def eq(df,x):
    d=df[['sym']].assign(x=x).dropna(); g=d.groupby('sym').x.agg(['sum','count']); return (g['sum']/g['count']).mean()
def boot(df,x):
    d=df[['sym','day']].assign(x=x).dropna(); g=d.groupby(['sym','day']).x.agg(['sum','count']).reset_index(); res={}
    S=g.groupby('sym')[['sum','count']].sum(); mu=(S['sum']/S['count']).values; n=len(mu)
    est=[mu[rng.integers(0,n,n)].mean() for _ in range(NB)]; res['sym']=np.percentile(est,[2.5,97.5])
    pv=g.pivot(index='sym',columns='day',values=['sum','count']).fillna(0); Sm=pv['sum'].values; Cm=pv['count'].values; k=Sm.shape[1]; est=[]
    for _ in range(NB):
        w=np.bincount(rng.integers(0,k,k),minlength=k); s=Sm@w; c=Cm@w; ok=c>0; est.append(np.mean(s[ok]/c[ok]))
    res['day']=np.percentile(est,[2.5,97.5]); return res
def pooled(df,T,crit,fee,sides=('buy','sell')):
    d=pd.concat([df[['sym','day']].assign(x=df[f'd_{s}_{T}_{crit}']-fee*df[f'f_{s}_{T}_{crit}']) for s in sides],ignore_index=True); return d
sets=[('ALL',P),('D2',P[P.d2])]+[('spr'+s,P[P['str']==s]) for s in ['<3','3-6','6-10','>10']]
for name,df in sets:
    if df.sym.nunique()<5: continue
    print(f'\n=== {name}: placements {len(df)}, symbols {df.sym.nunique()}')
    for crit in ('through','touch'):
        for T in TS:
            for fee in (0,2,4):
                d=pooled(df,T,crit,fee); est=eq(d,d.x); ci=boot(d,d.x)
                fl=pd.concat([df[f'f_{s}_{T}_{crit}'] for s in ('buy','sell')])
                print(f'{crit:7s} T={T:2d} fee={fee}: shortfall(maker-taker, + = maker cheaper) {est:+.2f} bps  sym [{ci["sym"][0]:+.2f},{ci["sym"][1]:+.2f}] day [{ci["day"][0]:+.2f},{ci["day"][1]:+.2f}]'+(f' | filled {fl.mean():.3f}' if fee==2 else ''))
        # decomposition at fee 2, T=30
    T=30
    for crit in ('through',):
        for s in ('buy','sell'):
            f=df[f'f_{s}_{T}_{crit}']; d=df[f'd_{s}_{T}_{crit}']-2*f
            print(f'  {crit} T=30 fee2 side {s}: all {eq(df,d):+.2f} | filled {eq(df[f==1],d[f==1]):+.2f} (share {np.nanmean(f):.3f}) | unfilled {eq(df[f==0],d[f==0]):+.2f}')
