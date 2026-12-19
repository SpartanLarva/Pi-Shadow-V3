"""A1.2 historical execution — (a) denominator reconciliation, (b) fee sensitivity matrix, (c) capacity-selection audit. EXPLORATORY; cannot change A1.2.
HARD CUT: nothing at/after 2026-11-26 00:00 UTC. Same frozen functions (a1_2_measure). One window for every number: entries >= 2026-11-18 08:00 UTC (first moment a full 7-day lookback can exist), exit <= cut."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/protocols'); import a1_2_measure as M
CUT=pd.Timestamp('2026-11-26 00:00:00',tz='UTC'); CUTN=np.datetime64('2026-11-26T00:00:00'); W0=pd.Timestamp('2026-11-18 08:00',tz='UTC')
thr=pd.read_csv(M.THR).set_index('symbol').p5_train
btc=pd.read_feather(M.FS+'BTC_USDT.feather',columns=['date','open','close']).sort_values('date').set_index('date'); btc=btc[btc.index<CUT]
Qd,alive=M.load_quotes(pd.Timestamp('2026-11-10',tz='UTC'),CUT); Qd={s:q[q.ts<CUTN].reset_index(drop=True) for s,q in Qd.items()}; alive=alive[alive<CUTN]
F=M.load_funding(None,None); F={s:f[f.ts<CUTN] for s,f in F.items()}
rows=[]
for s,th in thr.items():
    d=pd.read_feather(M.FS+s+'.feather',columns=['date','open','close',M.FEAT]).sort_values('date'); d=d[pd.DatetimeIndex(d.date)<CUT].reset_index(drop=True)
    di=pd.DatetimeIndex(d.date); ev=M.onset(d[M.FEAT]<th); n=len(d)
    for t in np.flatnonzero(ev):
        if t+M.H>=n: continue
        entry=di[t+1]; exit_end=di[t+M.H]+pd.Timedelta(minutes=15)
        if entry<W0 or exit_end>CUT: continue
        bo=btc.open.get(entry); bc=btc.close.get(di[t+M.H])
        if bo is None or bc is None or np.isnan(bo) or np.isnan(bc): continue
        rows.append(dict(sym=s,entry=entry,exit=exit_end,r_coin=d.close[t+M.H]/d.open[t+1]-1,r_btc=bc/bo-1,strength=d[M.FEAT][t]-th))
EV=pd.DataFrame(rows).sort_values(['entry','sym']).reset_index(drop=True); assert EV.exit.max()<=CUT
print(f'WINDOW: entry >= {W0}, exit <= {CUT} | raw signals {len(EV)} (single denominator for everything below)\n')
def labels(E):
    """Same rule as M.apply_limits, but keeps every signal with its fate."""
    lab=[]; openp=[]
    for r in E.itertuples():
        openp=[(x,s) for x,s in openp if x>r.entry]
        if any(s==r.sym for _,s in openp): lab.append('cap_same_coin'); continue
        if len(openp)>=M.MAX_CONC: lab.append('cap_concurrent'); continue
        openp.append((r.exit,r.sym)); lab.append('exec')
    return lab
def cost(r,fee_bps):
    hs=[M.spread_at(Qd.get(r.sym),r.entry),M.spread_at(Qd.get(r.sym),r.exit),M.spread_at(Qd.get('BTC_USDT'),r.entry),M.spread_at(Qd.get('BTC_USDT'),r.exit)]
    if any(np.isnan(hs)): return None
    fee=fee_bps/1e4; fund=M.funding_cost(F.get(r.sym),F.get('BTC_USDT'),r.entry,r.exit); gross=r.r_coin-r.r_btc
    coin=2*fee+hs[0]+hs[1]; hedge=2*fee+hs[2]+hs[3]
    return dict(gross=gross,coin=coin,hedge=hedge,funding=fund,net=gross-coin-hedge-fund,hs0=hs[0])
def dayse(X,col):
    g=X.groupby(X.entry.dt.floor('D'))[col].agg(['sum','size']); m=X[col].mean(); return np.sqrt(((g['sum']-m*g['size'])**2).sum())/len(X)
bp=lambda x:f'{x*1e4:8.2f}'
R={}
print('=== (a) RECONCILIATION  N_raw = N_invalid + N_capacity_rejected + N_no_quote_at_fill + N_executed ;  N_executed = N_completed + N_open + N_other ===')
for S in M.SCENARIOS:
    el=np.array([M.feed_alive_ok(alive,r.entry) and M.eligible(Qd.get(r.sym),r.entry,S) and M.eligible(Qd.get('BTC_USDT'),r.entry,S) for r in EV.itertuples()],bool)
    E=EV[el].copy(); E['fate']=labels(E); assert (E.fate=='exec').sum()==len(M.apply_limits(E[['entry','exit','sym']])[0])
    ex=E[E.fate=='exec']; recs=[]; nq=0
    for r in ex.itertuples():
        c=cost(r,5)
        if c is None: nq+=1; continue
        c.update(sym=r.sym,entry=r.entry,exit=r.exit,r_coin=r.r_coin,r_btc=r.r_btc); recs.append(c)
    X=pd.DataFrame(recs); R[S]=(EV,el,E,X)
    ninv=int((~el).sum()); cs=int((E.fate=='cap_same_coin').sum()); cc=int((E.fate=='cap_concurrent').sum()); nex=len(X); ncomp=int((X.exit<=CUT).sum()); nopen=int((X.exit>CUT).sum())
    assert len(EV)==ninv+cs+cc+nq+nex and nex==ncomp+nopen
    print(f'${S:<5}: raw {len(EV)} = invalid {ninv} + capacity {cs+cc} (same-coin {cs}, >20 concurrent {cc}) + no-quote-at-fill {nq} + executed {nex} | executed = completed {ncomp} + open {nopen} + other 0 | eligible-before-cap {len(E)}')
print('\n=== (b) FEE SENSITIVITY (net, bps per event; same executed set; spread measured; slippage 0; funding actual) — actual account fee UNKNOWN ===')
print('fee/fill | size | coin cost | BTC hedge cost | funding | gross | NET pooled (day-SE) | NET equal-coin')
for fb in [5,4,3,2]:
    for S in M.SCENARIOS:
        EVs,el,E,X0=R[S]; ex=E[E.fate=='exec']; recs=[]
        for r in ex.itertuples():
            c=cost(r,fb)
            if c: c.update(sym=r.sym,entry=r.entry); recs.append(c)
        X=pd.DataFrame(recs); eq=X.groupby('sym').net.mean().mean()
        print(f'{fb:3d} bps | ${S:<5}| {bp(X.coin.mean())} | {bp(X.hedge.mean())} | {bp(X.funding.mean())} | {bp(X.gross.mean())} | {bp(X.net.mean())} ({bp(dayse(X,"net")).strip()}) | {bp(eq)}')
print('fee/fill = actual account fee: needs Emo (VIP tier, taker/maker, BNB discount). Taker assumed because the strategy trades at the open/close of a bar.')
print('\n=== (c) CAPACITY SELECTION AUDIT — executed (first-come) vs rejected by the 20-position / same-coin limit (eligible signals only) ===')
for S in [100,1000]:
    EVs,el,E,X0=R[S]; E=E.copy(); E['gross']=E.r_coin-E.r_btc; E['hour']=E.entry.dt.floor('h'); E['day']=E.entry.dt.floor('D')
    E['cluster']=E.groupby('hour').sym.transform('size'); E['sp']=[M.spread_at(Qd.get(r.sym),r.entry)*2*1e4 for r in E.itertuples()]
    est_cost=0.002+0.0004   # fee 4x5bps + rough 4 half-spreads ~4bps used ONLY to put rejected signals on a net-like scale
    print(f'\n--- S=${S}: eligible {len(E)} | executed {(E.fate=="exec").sum()} | rejected same-coin {(E.fate=="cap_same_coin").sum()} | rejected >20 concurrent {(E.fate=="cap_concurrent").sum()}')
    for lab in ['exec','cap_same_coin','cap_concurrent']:
        g=E[E.fate==lab]
        if len(g)==0: continue
        print(f'  {lab:15s} n {len(g):4d} coins {g.sym.nunique():3d} | gross {bp(g.gross.mean())} bps (day-SE {bp(dayse(g,"gross")).strip()}) | median {bp(g.gross.median())} | BTC ret {bp(g.r_btc.mean())} | strength(z-th) {g.strength.mean():6.2f} | entry spread {np.nanmean(g.sp):5.1f} bps | same-hour cluster size {g.cluster.mean():5.1f} | est.net {bp(g.gross.mean()-est_cost)}')
    ex=E[E.fate=='exec']; rj=E[E.fate!='exec']
    if len(rj):
        d=ex.gross.mean()-rj.gross.mean(); se=np.sqrt(dayse(ex,'gross')**2+dayse(rj,'gross')**2)
        print(f'  executed minus rejected gross: {bp(d)} bps (day-cluster SE {bp(se).strip()}; |z| {abs(d)/se:.2f})  | all-eligible (no cap) gross {bp(E.gross.mean())} vs executed {bp(ex.gross.mean())}')
    big=E[E.cluster>=20]; print(f'  signals in hours with >=20 eligible signals: {len(big)} ({len(big)/len(E):.0%}); executed share there {(big.fate=="exec").mean():.0%}')
    print('  by time of day UTC (executed share / mean gross): '+', '.join(f'{h:02d}h {((E[E.entry.dt.hour//6==h//6].fate=="exec").mean() if len(E[E.entry.dt.hour//6==h//6]) else float("nan")):.0%}/{E[E.entry.dt.hour//6==h//6].gross.mean()*1e4:.0f}' for h in (0,6,12,18)))
print('\nCAVEAT: one week, one regime, strongly clustered signals — exploratory; the cap is part of A1.2 and is NOT changed.')
