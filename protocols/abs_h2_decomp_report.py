import numpy as np, pandas as pd
R='<V3_REPO>/protocols/results/'
E=pd.read_parquet(R+'ABS_H2_events_decomp_20261206.parquet'); O=pd.read_parquet(R+'ABS_H2_events_real_20261206.parquet')
assert len(E)==len(O); both=E.d.notna()&O.d.notna(); print('table d identical to primary run: max diff',float(np.abs(E.d[both].to_numpy()-O.d[both].to_numpy()).max()), 'nan pattern same', bool((E.d.isna()==O.d.isna()).all()))
def T(g,c):
    g=g[np.isfinite(g[c])]; return g.groupby(['sym','dayi'])[c].mean().mean()*1e4
L=[]
for (q,H),g in E.groupby(['q','H']):
    g=g[g.d.notna()]
    L.append(f'\nq={q} H={H}: all events {len(g)}')
    for nm,m in (('ALL',g.sgn!=0),('buy flow',g.sgn>0),('sell flow',g.sgn<0)):
        h=g[m]; L.append(f'  {nm:9s} n={len(h):6d} | T(event-placebo) {T(h,"d"):+7.2f} | event label yE {T(h,"yE"):+7.2f} | placebo label yD {T(h,"yD"):+7.2f} || unsigned (coin - market, bps): event {T(h,"uE"):+7.2f}, placebo {T(h,"uD"):+7.2f}; donor mean imb-sign {h.sD.mean():+.3f}')
open(R+'ABS_H2_decomp_20261206.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
