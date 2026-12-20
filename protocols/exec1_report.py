"""EXEC-1 analysis from the single placements pass (EXEC1_placements parquet). Equal weight per symbol; bootstrap 2000 by symbol and by day via per-group sums (efficient equivalent of resampling)."""
import numpy as np,pandas as pd,sys
P=pd.read_parquet('protocols/results/EXEC1_placements_20261208.parquet')
sys.path.insert(0,'<V3_REPO>/data_contract'); import loader
days=[str(d.date()) for d in pd.date_range('2026-11-11','2026-12-04')]
assert days[-1]<'2026-12-05'
# D2 set: median spread <=10 and median top-book >=1000 over the sample (descriptive)
Q=loader.load_quotes(days,purpose='EXEC-1 report: D2 set from per-symbol median spread and top-book depth for the execution-friction analysis (spread and depth columns only, no price direction)',columns=['symbol','spr_bps_med','bid_usd_med','ask_usd_med'])
Q['top']=Q[['bid_usd_med','ask_usd_med']].min(axis=1)
m=Q.groupby('symbol').agg(s=('spr_bps_med','median'),t=('top','median'))
d2=set(m[(m.s<=10)&(m.t>=1000)].index); print('days',len(days),'D2 symbols',len(d2),'of',len(m))
P['d2']=P.sym.isin(d2); P['str']=pd.cut(P.spr0,[-1,3,6,10,1e9],labels=['<3','3-6','6-10','>10']).astype(str)
rng=np.random.default_rng(20261208); NB=2000; H=[0,5,15,30]; NL=[1,5,15,30]
def eqw_mean(df,x):          # equal weight per symbol of the mean of x (nan ignored)
    g=df.assign(x=x).dropna(subset=['x']).groupby('sym').x.agg(['sum','count']); return (g['sum']/g['count']).mean()
def boot(df,x):
    d=df.assign(x=x).dropna(subset=['x'])
    res={}
    for key,nm in (('sym','symbol'),('day','day')):
        # per (sym,day) sums so both resamplings are exact
        g=d.groupby(['sym','day']).x.agg(['sum','count']).reset_index()
        est=[]
        if key=='sym':
            syms=g.sym.unique(); S=g.groupby('sym')[['sum','count']].sum().loc[syms]
            for _ in range(NB):
                w=np.bincount(rng.integers(0,len(syms),len(syms)),minlength=len(syms))
                s=(S['sum'].values*w); c=(S['count'].values*w)
                # equal-weight over resampled symbols: weight w per symbol, mean of per-symbol means
                est.append(np.sum(w*S['sum'].values/S['count'].values)/w.sum())
        else:
            days=g.day.unique(); gg=g.pivot(index='sym',columns='day',values=['sum','count']).fillna(0)
            Sm=gg['sum'].values; Cm=gg['count'].values
            for _ in range(NB):
                w=np.bincount(rng.integers(0,len(days),len(days)),minlength=len(days))
                s=Sm@w; c=Cm@w; ok=c>0; est.append(np.mean(s[ok]/c[ok]))
        res[key]=np.percentile(est,[2.5,97.5])
    return res
def fillrate(df,side,nm,N):
    f=df[f'{side}_{nm}_f']; return eqw_mean(df,((f>=0)&(f<N)).astype(float))
sets=[('ALL',P),('D2',P[P.d2])]+[('spr'+s,P[P['str']==s]) for s in ['<3','3-6','6-10','>10']]
for name,df in sets:
    if df.sym.nunique()<5: print(name,'too few symbols'); continue
    print(f'\n=== {name}: placements {len(df)}, symbols {df.sym.nunique()}, days {df.day.nunique()}')
    for side in ('buy','sell'):
        for nm,lab in (('t','TOUCH'),('h','THROUGH')):
            f=df[f'{side}_{nm}_f']; fl=f[f>=0]
            print(f'{side:4s} {lab:7s}: '+' '.join(f'P(fill<={N}m)={fillrate(df,side,nm,N):.3f}' for N in NL)+f' | median minute-to-fill among filled(<=30) {np.median(fl) if len(fl) else float("nan"):.0f}')
    for side in ('buy','sell'):
        print(side+' maker markout from limit price (bps, +=good) '+'  '.join(f'h={h}: {eqw_mean(df,df[f"{side}_mk{h}"]):+.2f}' for h in H))
        print(side+' taker markout from t0 unconditional (bps, gross) '+'  '.join(f'h={h}: {eqw_mean(df,df[f"{side}_tk{h}"]):+.2f}' for h in (5,15,30)))
    # comparison per filled order, both sides pooled
    for h in (15,30):
        for fee in (0,2,4):
            x=pd.concat([(df[f'{s}_mk{h}']-fee)-(df[f'{s}_tkc{h}']-5) for s in ('buy','sell')])
            dd=pd.concat([df[['sym','day']]]*2,ignore_index=True)
            z=dd.assign(x=x.values)
            est=eqw_mean(z,z.x); ci=boot(z,z.x)
            print(f'  maker_net - taker_net per FILLED order h={h} fee_maker={fee}: {est:+.2f} bps  95% symbol [{ci["sym"][0]:+.2f},{ci["sym"][1]:+.2f}] day [{ci["day"][0]:+.2f},{ci["day"][1]:+.2f}]')
    mn=pd.concat([df[f'{s}_mk15']-2 for s in ('buy','sell')]).mean(); tn=pd.concat([df[f'{s}_tkc15']-5 for s in ('buy','sell')]).mean()
    print(f'  raw h=15 pooled-sides: maker_net(fee2) {mn:+.2f}; taker_net same fills {tn:+.2f}')
    pf=pd.concat([(df.buy_t_f>=0).astype(float),(df.sell_t_f>=0).astype(float)])
    print(f'  P_TOUCH(fill<=30) buy {eqw_mean(df,(df.buy_t_f>=0).astype(float)):.3f} sell {eqw_mean(df,(df.sell_t_f>=0).astype(float)):.3f}')
