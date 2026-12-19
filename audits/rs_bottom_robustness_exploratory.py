"""EXPLORATORY robustness audit of the rs_bottom equal-coin result (consumed/contaminated periods; NO decision authority; cannot confirm; cannot change A1.2 parameters after registration).
Items: coin contribution, leave-one-coin-out, concentration, robust aggregations, gross->fee->spread->net, position-size-aware universes (coins whose median top-of-book >= size)."""
import glob, numpy as np, pandas as pd
from scipy.stats import t as tdist, trim_mean
D='<DATA_ROOT>/feature_store/'; Q='<DATA_ROOT>/raw/quotes_1m/'
TR_END=pd.Timestamp('2026-04-10',tz='UTC'); H=96; FEE=0.0020
WIN={'VALIDATION':(pd.Timestamp('2026-04-11',tz='UTC'),pd.Timestamp('2026-07-23 23:59:59',tz='UTC')),
     'SCREEN':(pd.Timestamp('2026-07-25',tz='UTC'),pd.Timestamp('2026-11-06 23:59:59',tz='UTC'))}
syms=[l.strip() for l in open('protocols/A1_0_universe.txt') if l.strip()]
qs=pd.concat([pd.read_parquet(f,columns=['symbol','spr_bps_med','bid_usd_med','ask_usd_med']) for f in sorted(glob.glob(Q+'2026-11/2026-11-2*/*.parquet'))[::6]])
qs['top']=qs[['bid_usd_med','ask_usd_med']].min(axis=1); g=qs.groupby('symbol').agg(spr=('spr_bps_med','median'),top=('top','median'))
btc=pd.read_feather(D+'BTC_USDT.feather',columns=['date','open','close']).sort_values('date').set_index('date')
def onset(c): c=pd.Series(c).fillna(False).values; p=np.r_[False,c[:-1]]; return c&~p
rows=[]
for s in syms:
    if s not in g.index: continue
    d=pd.read_feather(D+s+'.feather',columns=['date','open','close','relative_strength_vs_btc_zscore_12h']).sort_values('date').reset_index(drop=True)
    di=pd.DatetimeIndex(d.date); tr=di<TR_END
    if tr.sum()<2000: continue
    rs=d.relative_strength_vs_btc_zscore_12h; ev=onset(rs<rs[tr].quantile(.05)); o,c=d.open.values,d.close.values; n=len(d)
    bo=btc.open.reindex(di).values; bc=btc.close.reindex(di).values
    for wn,(w0,w1) in WIN.items():
        def coll(idx):
            ii=idx[idx+H+1<n]; en=di[ii+1]; ex=di[ii+H]; rel=(c[ii+H]/o[ii+1]-1)-(bc[ii+H]/bo[ii+1]-1)
            m=(en>=w0)&(ex<=w1)&~np.isnan(rel); return en[m],rel[m]
        e_t,e_r=coll(np.flatnonzero(ev)); b_t,b_r=coll(np.arange(0,n,16))
        if len(b_r)<20 or len(e_r)==0: continue
        rows.append(pd.DataFrame({'win':wn,'sym':s,'t':e_t,'raw':e_r,'ex':e_r-b_r.mean()}))
E=pd.concat(rows,ignore_index=True).join(g,on='sym'); E['cost']=FEE+E.spr/10000
E['nex']=E.ex-E.cost; E['nraw']=E.raw-E.cost
def tstat(x): x=np.asarray(x,float); x=x[~np.isnan(x)]; n=len(x); return x.mean()/(x.std(ddof=1)/np.sqrt(n))
def mats(W,w0,col):
    W=W.assign(blk=((W.t-w0)//pd.Timedelta(days=4)).astype(int))
    M=W.groupby(['blk','sym'])[col].mean().unstack(); N=W.groupby(['blk','sym']).size().unstack().reindex_like(M)
    return W,M,N
def line(name,series): return f'{name:34s} mean {np.nanmean(series)*100:7.3f}%  t {tstat(series):5.2f}  blocks {np.sum(~np.isnan(series))}'
for wn,(w0,w1) in WIN.items():
    W=E[E.win==wn]; print(f'\n=================== {wn}: coins {W.sym.nunique()} events {len(W)}')
    print(f'--- decomposition (equal-coin, per block): gross_ex {tstat(mats(W,w0,"ex")[1].mean(axis=1)):.2f}t')
    _,Mg,_=mats(W,w0,'ex'); _,Mf,_=mats(W.assign(f=W.ex-FEE),w0,'f'); _,Mn,_=mats(W,w0,'nex'); 
    print(f'gross_ex {Mg.mean(axis=1).mean()*100:.3f}% -> after fees(0.20%) {Mf.mean(axis=1).mean()*100:.3f}% -> after spread {Mn.mean(axis=1).mean()*100:.3f}% (mean coin spread cost {W.spr.mean()/100:.3f}%)')
    print('--- aggregation robustness (net_ex, i.e. after costs):')
    Wb,M,N=mats(W,w0,'nex'); print(line('equal-coin mean',M.mean(axis=1).values))
    print(line('event-pooled per block',Wb.groupby('blk').nex.mean().values))
    print(line('median across coins',M.median(axis=1).values))
    print(line('trimmed mean 10% across coins',np.array([trim_mean(r[~np.isnan(r)],0.1) for r in M.values])))
    lo,hi=W.nex.quantile([.01,.99]); Ww=W.assign(nex=W.nex.clip(lo,hi)); print(line('winsor 1/99 events, equal-coin',mats(Ww,w0,'nex')[1].mean(axis=1).values))
    Wt=Wb; cnt=N.clip(upper=3); print(line('weights capped at 3 events/coin-blk',((M*cnt).sum(axis=1)/cnt.where(~M.isna()).sum(axis=1)).values))
    print('--- contribution / concentration (equal-coin, net_ex)')
    Cn=(M/M.notna().sum(axis=1).values[:,None]).fillna(0).mean(axis=0); tot=Cn.sum(); sc=Cn.sort_values(ascending=False)
    print(f'total {tot*100:.3f}% | top1 {sc.iloc[0]/tot:.2f} top5 {sc.iloc[:5].sum()/tot:.2f} top10 {sc.iloc[:10].sum()/tot:.2f} top20 {sc.iloc[:20].sum()/tot:.2f} of total | coins with positive contribution {(Cn>0).mean():.2f}')
    print('top5 coins:',[(i,round(v*100,3)) for i,v in sc.iloc[:5].items()],'| bottom3:',[(i,round(v*100,3)) for i,v in sc.iloc[-3:].items()])
    ev_c=W.groupby('sym').size(); print(f'events/coin median {ev_c.median():.0f}, coins with <=3 events {(ev_c<=3).sum()}, <=10 {(ev_c<=10).sum()}')
    S=M.sum(axis=1).values; C=M.notna().sum(axis=1).values; res=[]
    for j,cn in enumerate(M.columns):
        mj=M.iloc[:,j]; has=mj.notna().values; v=(S-np.nan_to_num(mj.values))/np.where(C-has>0,C-has,np.nan); res.append((cn,np.nanmean(v),tstat(v)))
    R=pd.DataFrame(res,columns=['coin','mean','t']).sort_values('mean'); print(f'leave-one-coin-out: mean range {R["mean"].min()*100:.3f}%..{R["mean"].max()*100:.3f}% (full {np.nanmean(M.mean(axis=1))*100:.3f}%), t range {R.t.min():.2f}..{R.t.max():.2f}; most influential:',[(r.coin,round(r['mean']*100,3)) for _,r in R.head(3).iterrows()])
    print('--- position-size-aware universe (coins with median top-of-book >= size), net_ex / net_raw, equal-coin')
    for size in (100,250,500,1000,2500,5000):
        Z=W[W.top>=size]
        if Z.sym.nunique()<5: print(f'size {size:5d}: coins {Z.sym.nunique()} (too few)'); continue
        a=mats(Z,w0,'nex')[1].mean(axis=1).values; b=mats(Z,w0,'nraw')[1].mean(axis=1).values
        be=(np.nanmean(a)*10000)/4  # bps per fill of slippage that would zero net_ex
        print(f'size {size:5d}: coins {Z.sym.nunique():3d} | net_ex {np.nanmean(a)*100:6.3f}% (t {tstat(a):5.2f}) | net_raw {np.nanmean(b)*100:6.3f}% (t {tstat(b):5.2f}) | break-even slippage {be:5.1f} bps/fill')
