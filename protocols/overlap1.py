"""OVERLAP-1 (counts only; spec EXEC_2_spec.md). Existing result files only; D2 from EXEC-2."""
import numpy as np,pandas as pd
D2q=[l.strip() for l in open('protocols/results/EXEC2_D2_symbols_20261208.txt') if l.strip()]
D2=set(s.replace('_','') for s in D2q)
F=pd.read_parquet('protocols/results/FUNDING_SIGNAL_rows_20261207.parquet'); E=pd.read_parquet('protocols/results/VOLPKG1_episodes_20261207.parquet',columns=['symbol','k','day'])
pop=set(F.symbol); print('D2 symbols',len(D2),'| in funding-signal population',len(D2&pop),'| missing there',sorted(D2-pop)[:10],'| population symbols',len(pop))
F['a']=(F.S-3).abs(); F['q80']=F.groupby('day').a.transform(lambda x:x.quantile(.8)); F['F1']=F.a>F.q80
base=F.symbol.isin(D2).mean(); print('baseline share of symbol-days in D2 (funding population): %.4f (%d of %d symbol-days)'%(base,F.symbol.isin(D2).sum(),len(F)))
x=F[F.F1]; sh=x.symbol.isin(D2).mean(); print('F1 extreme-funding symbol-days: %d | in D2 %d (%.4f) | ratio to baseline %.2f | D2 symbols with >=1 such day %d of %d'%(len(x),x.symbol.isin(D2).sum(),sh,sh/base,x[x.symbol.isin(D2)].symbol.nunique(),len(D2&pop)))
Ep=E.copy(); Ep['inD2']=Ep.symbol.isin(D2)
for k in sorted(Ep.k.unique()):
    e=Ep[Ep.k==k]; s=e.inD2.mean(); print('VOLPKG k=%2d episodes %7d | in D2 %6d (%.4f) | ratio to baseline %.2f | D2 symbols with >=1 episode %d | symbols with >=1 episode %d'%(k,len(e),e.inD2.sum(),s,s/base,e[e.inD2].symbol.nunique(),e.symbol.nunique()))
# per-symbol-day rate view, to avoid population mismatch: episodes per symbol-day for D2 vs non-D2 (days from funding population per symbol)
sd=F.groupby('symbol').size(); e16=Ep[Ep.k==16].groupby('symbol').size().reindex(sd.index).fillna(0)
r_d2=e16[sd.index.isin(D2)].sum()/sd[sd.index.isin(D2)].sum(); r_o=e16[~sd.index.isin(D2)].sum()/sd[~sd.index.isin(D2)].sum()
print('k=16 episodes per symbol-day: D2 %.4f vs others %.4f (ratio %.2f)'%(r_d2,r_o,r_d2/r_o))
