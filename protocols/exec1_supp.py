"""EXEC-1 supplement (POST-HOC, not in spec): decomposition of the spec's maker-taker difference and a cleaner adverse-selection measure from the SAME single placements pass (no new data read)."""
import numpy as np,pandas as pd
P=pd.read_parquet('protocols/results/EXEC1_placements_20261208.parquet')
P['half']=P.spr0/2
print('placements',len(P),'mean spread at placement %.2f bps (median %.2f), mean maker-taker price gap = full spread'%(P.spr0.mean(),P.spr0.median()))
print('(A) mechanical identity: maker_net - taker_net on the same filled path = (A0-B)/B*1e4 + (5-fee) = spread + 3 bps at fee 2 -> spec rule 3-bps threshold is met by construction whenever spread>0')
def eqw(df,x):
    d=df.assign(x=x).dropna(subset=['x']); g=d.groupby('sym').x.agg(['sum','count']); return (g['sum']/g['count']).mean()
for N in (30,):
  for name,df in (('ALL',P),):
    pass
# (B) adverse selection via missed moves: side-signed mid drift t0->t0+h (from ask/bid at t0-1, bps, + = favourable to entering side), by whether the 30-min TOUCH order filled
for h in (15,30):
    print(f'\n(B) signed drift t0->t0+{h}m, by outcome of the 30m TOUCH limit order (eq-weight by symbol, side-pooled)')
    for side in ('buy','sell'):
        fill=P[f'{side}_t_f']>=0
        a=eqw(P[fill],P[fill][f'{side}_tk{h}']); b=eqw(P[~fill],P[~fill][f'{side}_tk{h}'])
        print(f'  {side}: filled {a:+.2f}  not filled {b:+.2f}  gap(not filled - filled) {b-a:+.2f} bps  | share unfilled {1-fill.mean():.3f}')
# (C) post-fill drift only: markout(h)-markout(0), minus unconditional drift over h from random minute (side-signed)
print('\n(C) post-fill drift (mid[f+h]-mid[f], signed for the side) vs unconditional signed drift over same h (taker from t0):')
for h in (5,15,30):
    pf=[];un=[]
    for side in ('buy','sell'):
        x=(P[f'{side}_mk{h}']-P[f'{side}_mk0']); pf.append(eqw(P,x)); un.append(eqw(P,P[f'{side}_tk{h}']))
    print(f'  h={h}: post-fill drift buy {pf[0]:+.2f} sell {pf[1]:+.2f} | unconditional buy {un[0]:+.2f} sell {un[1]:+.2f} | pooled-sides post-fill {np.mean(pf):+.2f} vs unconditional {np.mean(un):+.2f}')
# (D) drift regime: buys lose and sells gain across the whole period (downtrend) -> side-pooled numbers cancel it
print('\n(D) regime: mean mid return over 30m from t0 (bps, unsigned): buy-side tk30 + sell-side tk30 ~ spread cost; individual sides show trend: buy %+.2f sell %+.2f'%(eqw(P,P.buy_tk30),eqw(P,P.sell_tk30)))
