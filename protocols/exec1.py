"""EXEC-1: maker execution measurement on raw/quotes_1m (spec protocols/EXEC_1_spec.md). Descriptive, no signal."""
import numpy as np,pandas as pd,sys
sys.path.insert(0,'<V3_REPO>/data_contract'); import loader
days=[str(d.date()) for d in pd.date_range('2026-11-11','2026-12-04')]
Q=loader.load_quotes(days,purpose='EXEC-1 maker execution friction (spread, placement fill) and post-fill mid-price markout measurement; descriptive, no signal',columns=['timestamp','symbol','spr_bps_med','bid_usd_med','ask_usd_med','mid_last'])
assert days[-1]<'2026-12-05'
Q['timestamp']=Q.timestamp.dt.tz_convert('UTC').dt.tz_localize(None)
Q=Q.drop_duplicates(['timestamp','symbol'])
t_min=Q.timestamp.min().ceil('15min'); t_max=Q.timestamp.max()
print('days',len(days),'rows',len(Q),'symbols',Q.symbol.nunique(),'span',Q.timestamp.min(),Q.timestamp.max())
grid=pd.date_range(Q.timestamp.min().floor('min'),t_max,freq='min'); NG=len(grid)
H=[0,5,15,30]; NL=[1,5,15,30]; W=30
rows=[]  # per placement
D2=[]
for sym,g in Q.groupby('symbol'):
    g=g.set_index('timestamp').reindex(grid)
    mid=g.mid_last.values; spr=g.spr_bps_med.values; ok=~np.isnan(mid)&~np.isnan(spr)&(mid>0)
    if ok.sum()<1000: continue
    top=np.nanmin(np.c_[g.bid_usd_med.values,g.ask_usd_med.values],axis=1)
    D2.append((sym,np.nanmedian(spr),np.nanmedian(top)))
    bid=mid*(1-spr/2e4); ask=mid*(1+spr/2e4)
    idx=np.where((grid.minute%15==0))[0]
    idx=idx[(idx>=1)&(idx+W+max(H)<NG)]
    for i in idx:
        if not ok[i-1] or not ok[i:i+W].all(): continue
        B=bid[i-1]; S=ask[i-1]; A0=ask[i-1]
        rec=dict(sym=sym,day=grid[i].normalize(),spr0=spr[i-1])
        for side in ('buy','sell'):
            if side=='buy':
                touch=bid[i:i+W]<B; thr=ask[i:i+W]<=B; px=B
            else:
                touch=ask[i:i+W]>S; thr=bid[i:i+W]>=S; px=S
            for nm,arr in (('t',touch),('h',thr)):
                f=np.argmax(arr) if arr.any() else -1
                rec[f'{side}_{nm}_f']=f
            f=rec[f'{side}_t_f']
            for h in H:
                j=i+f+h if f>=0 else -1
                if f>=0 and j<NG and ok[j]:
                    rec[f'{side}_mk{h}']=((mid[j]-px)/px if side=='buy' else (px-mid[j])/px)*1e4
                else: rec[f'{side}_mk{h}']=np.nan
            # taker, same placement, from t0 +h'
            for h in (5,15,30):
                j=i+h
                if j<NG and ok[j]:
                    rec[f'{side}_tk{h}']=((mid[j]-A0)/A0 if side=='buy' else (S-mid[j])/S)*1e4   # taker buy at ask(t0-1), taker sell at bid(t0-1) approx below
                else: rec[f'{side}_tk{h}']=np.nan
            if side=='sell':
                bidx=bid[i-1]
                for h in (5,15,30):
                    j=i+h
                    rec[f'sell_tk{h}']=((bidx-mid[j])/bidx)*1e4 if (j<NG and ok[j]) else np.nan
            # fill-conditional taker markout (same elapsed time from entry as maker markout)
            for h in (5,15,30):
                j=i+f+h if f>=0 else -1
                if f>=0 and j<NG and ok[j]:
                    ent=A0 if side=='buy' else bid[i-1]
                    rec[f'{side}_tkc{h}']=((mid[j]-ent)/ent if side=='buy' else (ent-mid[j])/ent)*1e4
                else: rec[f'{side}_tkc{h}']=np.nan
        rows.append(rec)
P=pd.DataFrame(rows); print('valid placements',len(P),'symbols',P.sym.nunique(),'days',P.day.nunique())
P.to_parquet('protocols/results/EXEC1_placements_20261208.parquet')
d2=pd.DataFrame(D2,columns=['sym','spr_med','top_med']); d2set=set(d2[(d2.spr_med<=10)&(d2.top_med>=1000)].sym)
print('D2 symbols',len(d2set),'of',len(d2))
P['d2']=P.sym.isin(d2set)
P['str']=pd.cut(P.spr0,[-1,3,6,10,1e9],labels=['<3','3-6','6-10','>10'])
rng=np.random.default_rng(20261208)
def stat(df,col):
    return df.groupby('sym')[col].mean()
def ci(df,fn,B=2000):
    # fn(df)->scalar; bootstrap by symbol and by day
    syms=df.sym.unique(); days=df.day.unique()
    gs={s:g for s,g in df.groupby('sym')}; gd={d:g for d,g in df.groupby('day')}
    a=[];b=[]
    for _ in range(B):
        a.append(fn(pd.concat([gs[s] for s in rng.choice(syms,len(syms))])))
        b.append(fn(pd.concat([gd[d] for d in rng.choice(days,len(days))])))
    return np.nanpercentile(a,[2.5,97.5]),np.nanpercentile(b,[2.5,97.5])
def eqw(df,col):
    return df.groupby('sym')[col].mean().mean()
out=[]
def report(name,df):
    print(f'\n=== {name}: placements {len(df)}, symbols {df.sym.nunique()}')
    for side in ('buy','sell'):
        for nm,lab in (('t','TOUCH'),('h','THROUGH')):
            f=df[f'{side}_{nm}_f']
            s=' '.join(f'P(fill<={N}m)={eqw(df.assign(x=((f>=0)&(f<N)).astype(float)),"x"):.3f}' for N in NL)
            med=np.median(f[f>=0]) if (f>=0).any() else np.nan
            print(f'{side} {lab}: {s} | median min to fill (within 30m, filled) {med:.0f}')
    for side in ('buy','sell'):
        for h in H:
            c=f'{side}_mk{h}'; v=df[c]
            print(f'{side} maker markout h={h}: mean(eq-weight by symbol) {eqw(df,c):+.2f} bps, n={v.notna().sum()}, missing among filled {int(((df[f"{side}_t_f"]>=0)&v.isna()).sum())}')
    return
base=P
report('ALL',P)
for s in ['<3','3-6','6-10','>10']: report('spread '+s,P[P['str']==s])
report('D2',P[P.d2])
# key comparison (both sides pooled): maker_net - taker_net at h=15 and 30 (5), maker fees 0/2/4
print('\n=== maker_net - taker_net per FILLED order (TOUCH), entry only, bps; CI by symbol | by day')
def comp(df,h,fee):
    parts=[]
    for side in ('buy','sell'):
        m=df[f'{side}_mk{h}']-fee; t=df[f'{side}_tkc{h}']-5
        parts.append(pd.DataFrame({'sym':df.sym,'x':m-t}).dropna())
    z=pd.concat(parts); return z.groupby('sym').x.mean().mean()
for name,df in (('ALL',P),('D2',P[P.d2]),('spr3-6',P[P['str']=='3-6']),('spr6-10',P[P['str']=='6-10']),('spr>10',P[P['str']=='>10'])):
    if df.sym.nunique()<5: continue
    for h in (15,30):
        for fee in (0,2,4):
            est=comp(df,h,fee); cs,cd=ci(df,lambda x:comp(x,h,fee),B=300)
            pf=eqw(df.assign(x=(((df.buy_t_f>=0))|((df.sell_t_f>=0))).astype(float)),'x')
            print(f'{name:8s} h={h:2d} maker fee {fee}: diff {est:+.2f} bps  CIsym [{cs[0]:+.2f},{cs[1]:+.2f}]  CIday [{cd[0]:+.2f},{cd[1]:+.2f}]')
        # also raw maker_net and taker_net
    mn=pd.concat([df[f'{s}_mk15']-2 for s in ('buy','sell')]).mean(); tn=pd.concat([df[f'{s}_tkc15']-5 for s in ('buy','sell')]).mean()
    print(f'{name:8s} raw h=15 maker_net(fee2) {mn:+.2f} taker_net(fee5, fill-cond) {tn:+.2f}; unconditional taker_net(all placements) {pd.concat([df[f"{s}_tk15"]-5 for s in ("buy","sell")]).mean():+.2f}')
print('\nrule check D2: P_TOUCH(fill<=30) buy/sell =',eqw(P[P.d2].assign(x=(P[P.d2].buy_t_f>=0).astype(float)),'x'),eqw(P[P.d2].assign(x=(P[P.d2].sell_t_f>=0).astype(float)),'x'))
