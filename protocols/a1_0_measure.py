"""A1.0 measurement — SCREENING segment only (protocol: protocols/A1_0_protocol.md, tag A1.0-registered).
Segment reads feature-store bars up to 2026-11-06 23:59:59 UTC only (hard guard). Eligibility = PROXY (trailing-7d mean quote_volume rank <= 35); no quotes exist for this period.
Not implemented here (separate commit before first use): confirmation segment with quotes_1m eligibility.
Usage: python3 a1_0_measure.py --selfcheck | --screening"""
import sys, glob, numpy as np, pandas as pd
from scipy.stats import t as tdist
D='<DATA_ROOT>/feature_store/'
TR_END=pd.Timestamp('2026-04-10',tz='UTC'); H=96; STEP=16; BLOCK=pd.Timedelta(days=4)
SCR0=pd.Timestamp('2026-07-25',tz='UTC'); SCR1=pd.Timestamp('2026-11-06 23:59:59',tz='UTC')
PROXY_TOPN=35; QV_WIN=672; NMIN=30; CMIN=10
COLS=['date','open','close','quote_volume','relative_strength_vs_btc_zscore_12h']
def onset(c): c=pd.Series(c).fillna(False).values; p=np.r_[False,c[:-1]]; return c&~p

def block_table(ev, seg0):
    """ev: DataFrame[entry, sym, x, rank]. Returns per-block event-weighted X_b, equal-coin X_b, N_b, coins."""
    ev=ev.copy(); ev['blk']=((ev.entry-seg0)//BLOCK).astype(int)
    g=ev.groupby('blk')
    out=pd.DataFrame({'X':g.x.mean(),'N':g.size(),'coins':g.sym.nunique()})
    out['Xeq']=ev.groupby(['blk','sym']).x.mean().groupby('blk').mean()
    out['valid']=(out.N>=NMIN)&(out.coins>=CMIN)
    return out

def one_sided_t(xs):
    xs=np.asarray(xs,float); E=len(xs); m=xs.mean(); s=xs.std(ddof=1); se=s/np.sqrt(E); t=m/se
    return dict(E=E,mean=m,sd=s,t=t,p_one_sided=float(tdist.sf(t,E-1)),U95=m+tdist.ppf(0.95,E-1)*se)

def selfcheck():
    rng=np.random.default_rng(1); seg0=pd.Timestamp('2026-07-25',tz='UTC')
    n=400; ev=pd.DataFrame({'entry':seg0+pd.to_timedelta(rng.uniform(0,12*86400*1,n),unit='s'),'sym':rng.choice(list('ABCDEFGHIJKL'),n),'x':rng.normal(0.001,0.01,n),'rank':1})
    bt=block_table(ev,seg0); r=one_sided_t(bt[bt.valid].X.values)
    # manual
    xs=[]; 
    for b in range(0,3):
        m=(ev.entry>=seg0+b*BLOCK)&(ev.entry<seg0+(b+1)*BLOCK)
        if m.sum()>=NMIN and ev[m].sym.nunique()>=CMIN: xs.append(ev[m].x.mean())
    xs=np.array(xs); t_manual=xs.mean()/(xs.std(ddof=1)/np.sqrt(len(xs)))
    assert len(xs)==r['E'] and abs(t_manual-r['t'])<1e-9, (len(xs),r)
    # onset
    assert list(onset([0,1,1,0,1]))==[False,True,False,False,True]
    print('selfcheck OK: block aggregation, validity, t-statistic match manual computation; onset logic OK')

def load_universe():
    return [l.strip() for l in open('<V3_REPO>/protocols/A1_0_universe.txt') if l.strip()]

def run_screening():
    syms=load_universe(); seg0,seg1=SCR0,SCR1
    btc=pd.read_feather(D+'BTC_USDT.feather',columns=['date','open','close']).sort_values('date').set_index('date')
    btc=btc[btc.index<=seg1]
    data={}; qv={}
    for s in syms:
        d=pd.read_feather(D+s+'.feather',columns=COLS).sort_values('date').reset_index(drop=True)
        d=d[pd.DatetimeIndex(d.date)<=seg1].reset_index(drop=True)   # HARD CUT: nothing after segment end is ever used
        data[s]=d; qv[s]=pd.Series(d.quote_volume.values,index=pd.DatetimeIndex(d.date)).rolling(QV_WIN,min_periods=QV_WIN).mean()
    QV=pd.DataFrame(qv); RANK=QV.rank(axis=1,ascending=False,method='min')
    rows=[]; basem={}
    for s in syms:
        d=data[s]; di=pd.DatetimeIndex(d.date); tr=di<TR_END
        if tr.sum()<2000: continue
        rs=d.relative_strength_vs_btc_zscore_12h; thr=rs[tr].quantile(.05); ev=onset(rs<thr)
        o,c=d.open.values,d.close.values; n=len(d)
        bo=btc.open.reindex(di).values; bc=btc.close.reindex(di).values
        rk=RANK[s].reindex(di).values
        def collect(mask_idx,kind):
            ii=mask_idx[mask_idx+H+1<n]
            entry=di[ii+1]; end=di[ii+H]
            rel=(c[ii+H]/o[ii+1]-1)-(bc[ii+H]/bo[ii+1]-1)
            m=(entry>=seg0)&(end<=seg1)&~np.isnan(rel)
            return pd.DataFrame({'entry':entry[m],'sym':s,'rel':rel[m],'rank':rk[ii][m],'kind':kind})
        e=collect(np.flatnonzero(ev),'EV'); bidx=np.arange(0,n,STEP); b=collect(bidx,'BASE')
        if len(b)<20: continue
        basem[s]=b.rel.mean(); e['x']=e.rel-basem[s]; rows.append(e)
    EV=pd.concat(rows,ignore_index=True)
    res={}
    def report(name,df):
        bt=block_table(df,seg0); v=bt[bt.valid]
        r=one_sided_t(v.X.values); req=one_sided_t(v.Xeq.values)
        stop=(r['t']<1.0) or (r['mean']<=0)
        top=df.groupby('sym').x.sum().abs().sort_values(ascending=False)
        print(f"{name}: blocks valid {len(v)}/{len(bt)} | events {len(df)} | X_mean {r['mean']*100:.3f}% sd {r['sd']*100:.3f}% t {r['t']:.2f} p1 {r['p_one_sided']:.3f} | equal-coin mean {req['mean']*100:.3f}% t {req['t']:.2f} | approx net (minus 0.40%) {(r['mean']-0.004)*100:.3f}% | half1 {v.X.iloc[:len(v)//2].mean()*100:.3f}% half2 {v.X.iloc[len(v)//2:].mean()*100:.3f}% | top coin share of |sum| {top.iloc[0]/top.sum():.3f} | SCREENING {'STOP (rejected)' if stop else 'PASS -> go to confirmation'}")
        return stop
    print('SCREENING 2026-07-25..2026-11-06; PRIMARY = proxy-eligible (rank<=%d)'%PROXY_TOPN)
    stop=report('PRIMARY proxy top35',EV[EV['rank']<=PROXY_TOPN])
    print('--- secondary / exploratory (not decision-bearing)')
    report('proxy top100',EV[EV['rank']<=100]); report('ALL coins (no eligibility)',EV)
    for lo,hi in ((1,10),(11,20),(21,35)): report(f'rank {lo}-{hi}',EV[(EV['rank']>=lo)&(EV['rank']<=hi)])
    print('RESULT:', 'STOP' if stop else 'CONTINUE TO CONFIRMATION')

if __name__=='__main__':
    if '--selfcheck' in sys.argv: selfcheck()
    elif '--screening' in sys.argv: run_screening()
    else: print(__doc__)
