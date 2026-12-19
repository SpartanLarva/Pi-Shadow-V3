#!/usr/bin/env python3
"""FUNDING-GAP (spec protocols/FUNDING_GAP_spec.md, tag FUNDING-GAP-spec). Counting only."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, abs_h2_placebo_count as B
R=B.R; I=pd.read_csv(R+'FUNDING_vision_inventory_20261207.csv'); I=I[(I.month<='2026-06')&I.has_5m]
C=pd.read_csv('<V3_REPO>/data_contract/vision_symbol_month_contract_v1_1_20261206.csv',usecols=['symbol','month','active_rows','trading_start','trading_end','family_v1'])
NF=I[~I.has_funding_vision].merge(C,on=['symbol','month'],how='left')
never=set(I.groupby('symbol').has_funding_vision.sum().loc[lambda s:s==0].index); NF['grp']=np.where(NF.symbol.isin(never),'a_never','b_other')
L=[]; P=L.append
P(f'1. no-funding symbol-months (has 5m, Jan-Jun): {len(NF)}; group a (68 symbols never funding): {int((NF.grp=="a_never").sum())} symbol-months / {NF[NF.grp=="a_never"].symbol.nunique()} symbols; group b (other symbols, some months missing): {int((NF.grp=="b_other").sum())} / {NF[NF.grp=="b_other"].symbol.nunique()} symbols')
vols=[]
for s,m,ts,te in zip(NF.symbol,NF.month,NF.trading_start,NF.trading_end):
    d=loader.load(s,[m]); n=0
    if d is not None and np.isfinite(ts):
        a=d[(d.open_time>=ts)&(d.open_time<=te)]; n=int((a.volume>0).sum())
    vols.append(n)
NF['vol_pos_active']=vols
for g in ('a_never','b_other'):
    d=NF[NF.grp==g]; P(f'   group {g}: symbol-months {len(d)}; with active_rows>0 {int((d.active_rows>0).sum())}; with >=1 candle volume>0 inside trading window {int((d.vol_pos_active>0).sum())}; total candles vol>0 in window {int(d.vol_pos_active.sum())}; family_v1 True {int(d.family_v1.fillna(False).astype(bool).sum())}')
nfm=set(zip(NF.symbol,NF.month)); sym_never=never
rows=[]
for s,days in B.GD.items():
    for dd in days:
        m=str(np.datetime64(dd,'D'))[:7]; rows.append((s,dd,m))
G=pd.DataFrame(rows,columns=['symbol','day','month']); G['nofund']=[ (s,m) in nfm for s,m in zip(G.symbol,G.month)]; G['never']=G.symbol.isin(sym_never)
P(f'\n2. gate-day universe (GD, 2026-01-31..06-30): symbol-days {len(G)} over {G.symbol.nunique()} symbols')
P(f'   symbol-days in symbol-months WITHOUT funding file: {int(G.nofund.sum())} ({G.nofund.mean():.4f}); of them group a (never): {int((G.nofund&G.never).sum())}; group b: {int((G.nofund&~G.never).sum())}')
P(f'   symbols with >=1 such day: {G[G.nofund].symbol.nunique()} (group a: {G[G.nofund&G.never].symbol.nunique()}; group b: {G[G.nofund&~G.never].symbol.nunique()})')
P('   by month: '+'; '.join(f'{m}: {int(g.nofund.sum())}/{len(g)} ({g.nofund.mean():.3f})' for m,g in G.groupby('month')))
fam=B.C[B.C.family_v1].symbol.nunique(); P(f'\n3. family_v1 symbols {fam}; group a symbols in family_v1: {len(set(B.C[B.C.family_v1].symbol)&sym_never)}; group a symbols with any gate-day: {G[G.never].symbol.nunique()}')
open(R+'FUNDING_GAP_report_20261207.txt','w').write('\n'.join(L)); print('\n'.join(L))
