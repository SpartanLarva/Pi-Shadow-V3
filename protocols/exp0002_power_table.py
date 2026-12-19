#!/usr/bin/env python3
"""EXP-0002/H1 v1.1 sufficiency table (counts only; no returns, no statistics). Rule registered in v1.1 point 5: variant with <40 unique BTC-event days is dropped."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/data_contract'); sys.path.insert(0,'<V3_REPO>/protocols')
import loader, exp0002_events as E
R=E.OUT
ev=pd.read_parquet(R+'EXP_0002_H1_events_discovery.parquet'); el=pd.read_parquet(R+'EXP_0002_H1_eligibility_discovery.parquet')
b=E.btc(); rb=b['r']; L=[]
L.append('eligibility: symbol-days considered %d, eligible %d, symbols with >=1 eligible day %d (family N_d for discovery)'%(len(el),el.eligible.sum(),el[el.eligible==1].symbol.nunique()))
# independent BTC events per q and day
bd={q:[] for q in E.QBS}
for dd in range(E.D0,E.D1+1):
    ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//E.SL-E.S0
    w=np.abs(rb[ds-E.WIN:ds]); w=w[np.isfinite(w)]; cur=np.abs(rb[ds:ds+288]); cur=cur[np.isfinite(cur)]
    for q in E.QBS: bd[q].append(int((cur>=np.quantile(w,q)).sum()))
for q in E.QBS:
    a=np.array(bd[q]); L.append('BTC events q=%.2f: independent BTC event slots %d, unique days with >=1 event %d of %d days, max in a day %d, top-5 days share %.3f'%(q,a.sum(),(a>0).sum(),len(a),a.max(),np.sort(a)[-5:].sum()/a.sum()))
rows=[]
for (kind,q,H),g in ev.groupby(['kind','q_B','H']):
    rows.append(dict(kind=kind,q_B=q,H=H,events=len(g),event_days=g.day.nunique(),symbols=g.symbol.nunique(),symbols_ge30_event_days=int((g.groupby('symbol').day.nunique()>=30).sum()),
        median_events_per_day=float(g.groupby('day').size().median()),low_activity_horizon_share=float(g.horizon_low_activity.mean())))
T=pd.DataFrame(rows); T.to_csv(R+'EXP_0002_H1_power_table_v1_1.csv',index=False); L.append(T.to_string(index=False))
ok={q:(np.array(bd[q])>0).sum()>=40 for q in E.QBS}; L.append('variants kept by rule (>=40 unique BTC-event days): '+str(ok))
open(R+'EXP_0002_H1_power_table_summary_v1_1.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
