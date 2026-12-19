"""EXPLORATORY (no decision authority; periods are consumed/contaminated for this family): where does the rs_bottom gross effect live by coin spread tier, and what do real costs leave?
Signal = frozen A1.0 definition. Costs: pair (coin long + BTC short) = 4 taker fills x 0.05% (ASSUMED VIP0) + coin full spread (median spread from quotes_1m 2026-11-11..25) ; slippage 0 (not measured).
Reports both 'excess' (V2 style: minus coin's unconditional mean) and 'raw' (coin minus BTC, tradable as is)."""
import glob, numpy as np, pandas as pd
from scipy.stats import t as tdist
D='<DATA_ROOT>/feature_store/'; Q='<DATA_ROOT>/raw/quotes_1m/'
TR_END=pd.Timestamp('2026-04-10',tz='UTC'); H=96
WIN={'VALIDATION':(pd.Timestamp('2026-04-11',tz='UTC'),pd.Timestamp('2026-07-23 23:59:59',tz='UTC')),
     'SCREEN 07-25..11-06':(pd.Timestamp('2026-07-25',tz='UTC'),pd.Timestamp('2026-11-06 23:59:59',tz='UTC'))}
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
E=pd.concat(rows,ignore_index=True).join(g,on='sym')
E['tier']=pd.cut(E.spr,[0,3,6,10,20,1e9],labels=['<3bps','3-6','6-10','10-20','>20'])
FEE=0.0020
def tstat(x): x=np.asarray(x,float); n=len(x); return x.mean()/(x.std(ddof=1)/np.sqrt(n)) if n>2 else np.nan
for wn,(w0,w1) in WIN.items():
    W=E[E.win==wn].copy(); W['blk']=((W.t-w0)//pd.Timedelta(days=4)).astype(int)
    W['cost']=FEE+W.spr/10000
    print(f'=== {wn} (exploratory)  coins with data {W.sym.nunique()}  events {len(W)}')
    print('tier   coins events/blk(med) top-book$med | gross_ex%  net_ex%  (t) | gross_raw%  net_raw%  (t) | blocks')
    for tier in ['<3bps','3-6','6-10','10-20','>20','ALL']:
        T=W if tier=='ALL' else W[W.tier==tier]
        if len(T)==0: continue
        cb=T.groupby(['blk','sym']).agg(ex=('ex','mean'),raw=('raw','mean'),cost=('cost','mean')).groupby('blk').mean()
        cb['nex']=cb.ex-cb.cost; cb['nraw']=cb.raw-cb.cost
        epb=T.groupby('blk').size().median(); top=g.loc[T.sym.unique(),'top'].median()
        print(f'{tier:6s} {T.sym.nunique():4d} {epb:8.0f} {top:9.0f} | {cb.ex.mean()*100:7.3f} {cb.nex.mean()*100:8.3f} ({tstat(cb.nex):5.2f}) | {cb.raw.mean()*100:8.3f} {cb.nraw.mean()*100:8.3f} ({tstat(cb.nraw):5.2f}) | {len(cb)}')
