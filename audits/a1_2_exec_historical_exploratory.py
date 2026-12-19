"""A1.2 historical execution analysis — EXPLORATORY. Cannot change A1.2 (protocol/thresholds/code frozen at tag A1.2-measure-code).
HARD CUT: no bar/quote/funding at or after 2026-11-26 00:00 UTC is used (that is the prospective period). Uses the frozen A1.2 functions unchanged.
Deliverables: (1) ineligibility breakdown, (2) net economics by size, (3) slippage/fee break-even, (4) hedge vs coin cost split, (5) capacity curve."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/protocols'); import a1_2_measure as M
CUT=pd.Timestamp('2026-11-26 00:00:00',tz='UTC'); CUTN=np.datetime64('2026-11-26T00:00:00')
thr=pd.read_csv(M.THR).set_index('symbol').p5_train
btc=pd.read_feather(M.FS+'BTC_USDT.feather',columns=['date','open','close']).sort_values('date').set_index('date'); btc=btc[btc.index<CUT]
Qd,alive=M.load_quotes(pd.Timestamp('2026-11-10',tz='UTC'),CUT)
Qd={s:q[q.ts<CUTN].reset_index(drop=True) for s,q in Qd.items()}; alive=alive[alive<CUTN]
F=M.load_funding(None,None); F={s:f[f.ts<CUTN] for s,f in F.items()}
Q0=min(q.ts.min() for q in Qd.values())
rows=[]
for s,th in thr.items():
    d=pd.read_feather(M.FS+s+'.feather',columns=['date','open','close',M.FEAT]).sort_values('date'); d=d[pd.DatetimeIndex(d.date)<CUT].reset_index(drop=True)
    di=pd.DatetimeIndex(d.date); ev=M.onset(d[M.FEAT]<th); n=len(d)
    for t in np.flatnonzero(ev):
        if t+M.H>=n: continue
        entry=di[t+1]; exit_end=di[t+M.H]+pd.Timedelta(minutes=15)
        if entry<pd.Timestamp('2026-11-11 08:00',tz='UTC') or exit_end>CUT: continue
        bo=btc.open.get(entry); bc=btc.close.get(di[t+M.H])
        if bo is None or bc is None or np.isnan(bo) or np.isnan(bc): continue
        rows.append(dict(sym=s,entry=entry,exit=exit_end,r_coin=d.close[t+M.H]/d.open[t+1]-1,r_btc=bc/bo-1))
EV=pd.DataFrame(rows); assert EV.exit.max()<=CUT and EV.entry.max()<CUT
print('window: signals with entry >= 2026-11-11 08:00 and exit <= 2026-11-26 00:00 UTC (prospective data NOT used):',len(EV),'| quotes start',Q0)

def comp(q,entry):
    """Components of eligibility for one name (coin or BTC)."""
    if q is None or len(q)==0: return dict(missing=True)
    e=np.datetime64(entry.tz_convert('UTC').tz_localize(None)); b=e-np.timedelta64(7,'D'); ts=q.ts.values
    i=np.searchsorted(ts,b); j=np.searchsorted(ts,e)
    cov=(j-i)/(7*1440); w=q.iloc[i:j]
    return dict(missing=False,hist=bool(ts[0]<=b),cov_ok=cov>=M.COV_MIN,spr_ok=(np.nanmedian(w.spr.values)<=M.SPREAD_MAX) if len(w) else False,top=(np.nanmedian(w.top.values) if len(w) else 0.0))
def reasons(r,S):
    out=[]
    if not M.feed_alive_ok(alive,r.entry): out.append('feed gap >=60min')
    for nm,q in (('coin',Qd.get(r.sym)),('BTC',Qd.get('BTC_USDT'))):
        c=comp(q,r.entry)
        if c['missing']: out.append(f'{nm}: no quotes'); continue
        if not c['cov_ok']: out.append(f'{nm}: 7-day history unavailable (feed started inside window)' if not c['hist'] else f'{nm}: coverage <90% (gaps)')
        if not c['spr_ok']: out.append(f'{nm}: spread >10bps')
        if c['top']<S: out.append(f'{nm}: top-book < size')
    return out
# consistency: reasons==[] must equal the frozen eligibility rule
for S in M.SCENARIOS:
    for r in EV.sample(400,random_state=1,replace=len(EV)<400).itertuples():
        assert (len(reasons(r,S))==0)==(M.feed_alive_ok(alive,r.entry) and M.eligible(Qd.get(r.sym),r.entry,S) and M.eligible(Qd.get('BTC_USDT'),r.entry,S)),(S,r)

def run(S,EVs):
    elig=np.array([M.feed_alive_ok(alive,r.entry) and M.eligible(Qd.get(r.sym),r.entry,S) and M.eligible(Qd.get('BTC_USDT'),r.entry,S) for r in EVs.itertuples()],bool)
    E=EVs[elig]; K,sc,sk=M.apply_limits(E); recs=[]; nospr=0
    for r in K.itertuples():
        hs=[M.spread_at(Qd.get(r.sym),r.entry),M.spread_at(Qd.get(r.sym),r.exit),M.spread_at(Qd.get('BTC_USDT'),r.entry),M.spread_at(Qd.get('BTC_USDT'),r.exit)]
        if any(np.isnan(hs)): nospr+=1; continue
        fund=M.funding_cost(F.get(r.sym),F.get('BTC_USDT'),r.entry,r.exit); d=M.decompose(r.r_coin,r.r_btc,*hs,fund)
        d.update(sym=r.sym,entry=r.entry,coin_spread=hs[0]+hs[1],btc_spread=hs[2]+hs[3],coin_cost=2*M.FEE+hs[0]+hs[1],hedge_cost_total=2*M.FEE+hs[2]+hs[3]); recs.append(d)
    return len(EVs),int(elig.sum()),sc,sk,nospr,pd.DataFrame(recs)
def eqcoin(X): return X.groupby('sym').net.mean().mean() if len(X) else np.nan
def dayse(X,col='net'):
    g=X.groupby(X.entry.dt.floor('D'))[col].agg(['sum','size']); m=X[col].mean(); n=len(g)
    return np.sqrt(((g['sum']-m*g['size'])**2).sum())/len(X) if n>1 else np.nan   # day-clustered SE of the pooled mean
bps=lambda x:f'{x*1e4:8.2f}'
print('\n=== (1) ineligibility breakdown, by scenario (each signal counted once; reasons listed in order checked; "multiple" = >1 distinct reason) ===')
for S in M.SCENARIOS:
    rs=[reasons(r,S) for r in EV.itertuples()]; ne=sum(1 for x in rs if x); print(f'S=${S}: ineligible {ne}/{len(EV)} ({ne/len(EV):.1%})')
    single=pd.Series([x[0] for x in rs if len(x)==1]).value_counts(); allr=pd.Series([y for x in rs for y in x]).value_counts()
    print('   single-reason:',dict(single)); print('   multiple-reason signals:',sum(1 for x in rs if len(x)>1),'| any-mention counts:',dict(allr))
print('\n=== eligibility rate by entry day, $100 (data-maturity vs structural) ===')
el=pd.Series([M.feed_alive_ok(alive,r.entry) and M.eligible(Qd.get(r.sym),r.entry,100) and M.eligible(Qd.get('BTC_USDT'),r.entry,100) for r in EV.itertuples()],index=EV.index)
print(pd.DataFrame({'signals':EV.groupby(EV.entry.dt.date).size(),'eligible':el.groupby(EV.entry.dt.date).sum()}).assign(rate=lambda d:(d.eligible/d.signals).round(3)).to_string())
print('\n=== (2)+(4) net economics by size (bps of notional per event; coin leg and BTC hedge leg split; fee ASSUMED 5 bps/fill; extra slippage 0) ===')
mat=EV[EV.entry>=pd.Timestamp('2026-11-18 08:00',tz='UTC')]   # first moment a full 7-day quote lookback can exist
print('(restricted to entries >= 2026-11-18 08:00 so that the 7-day lookback can exist; signals',len(mat),')')
res={}
for S in M.SCENARIOS:
    n,ne,sc,sk,nos,X=run(S,mat); res[S]=X
    if len(X)==0: print(f'S=${S}: executed 0'); continue
    print(f'S=${S}: signals {n} eligible {ne} ({ne/n:.1%}) capacity-rejected: same-coin {sc}, >20 concurrent {sk} | no quote at fill {nos} | executed {len(X)} on {X.sym.nunique()} coins')
    print(f'   gross {bps(X.gross.mean())} | coin cost {bps(X.coin_cost.mean())} (fees {bps(2*M.FEE)}, spread {bps(X.coin_spread.mean())}) | hedge cost {bps(X.hedge_cost_total.mean())} (fees {bps(2*M.FEE)}, BTC spread {bps(X.btc_spread.mean())}) | funding {bps(X.funding.mean())} | NET pooled {bps(X.net.mean())} (day-clustered SE {bps(dayse(X))}) | equal-coin {bps(eqcoin(X))} | median {bps(X.net.median())}')
print('\n=== (3) break-even additional slippage per fill (4 fills; = net/4) and break-even fee per fill (4 fills; fee ASSUMED 5 bps) ===')
print('size | net before extra slippage (pooled / equal-coin, bps) | break-even slippage per fill (pooled / equal-coin, bps) | break-even fee per fill (pooled, bps)')
for S,X in res.items():
    if len(X): print(f'${S:<5}| {X.net.mean()*1e4:8.2f} / {eqcoin(X)*1e4:8.2f} | {X.net.mean()*1e4/4:6.2f} / {eqcoin(X)*1e4/4:6.2f} | {(M.FEE+X.net.mean()/4)*1e4:6.2f}')
print('\n=== hedge cost note: hedge cost = ASSUMED fee (2 x 5 bps = 10 bps) + MEASURED BTC half-spreads; the ~10 bps is almost entirely the fee assumption, not a measured execution cost ===')
print('\n=== (5) capacity curve (same frozen rules; per-size eligibility, execution, net; daily notional = executed/day x size) ===')
days=(CUT-pd.Timestamp('2026-11-18 08:00',tz='UTC')).total_seconds()/86400
print(' size | eligible% | executed | rejected(cap) | net pooled bps | equal-coin bps | notional/day USD | expected net USD/day (mean x notional; NOT a forecast)')
for S in [50,100,250,500,1000,2000,5000,10000]:
    n,ne,sc,sk,nos,X=run(S,mat)
    if len(X)==0: print(f'{S:6d} | {ne/n:8.1%} | 0'); continue
    print(f'{S:6d} | {ne/n:8.1%} | {len(X):8d} | {sc+sk:6d}       | {X.net.mean()*1e4:8.2f}       | {eqcoin(X)*1e4:8.2f}       | {len(X)*S*2/days:10.0f}       | {len(X)*S*X.net.mean()/days:8.2f}')
print('\nCAVEATS: ~8 days of quotes-qualified signals, clustered at a few market-stress times; one regime; no statistical power; exploratory; fees assumed; slippage beyond half-spread unmeasured; a confirmation requires the prospective blocks of A1.2.')
