"""CLUSTERING-1 step 1: hourly returns per month via loader.load (months 2026-01..06 only)."""
import sys; sys.path.insert(0,'<V3_REPO>/data_contract')
import numpy as np,pandas as pd,loader,calendar
K=pd.read_csv('data_contract/symbol_classification_20261206.csv'); fam=sorted(K[K.family_v1==True].symbol)
months=['2026-%02d'%m for m in range(1,7)]
H={m:calendar.monthrange(2026,int(m[5:]))[1]*24 for m in months}
M0={m:int(pd.Timestamp(m+'-01',tz='UTC').timestamp())//3600 for m in months}
R={m:np.full((len(fam),H[m]-1),np.nan) for m in months}
for n,s in enumerate(fam):
    for m in months:
        d=loader.load(s,[m]);
        if d is None: continue
        t=d.open_time.values; t=t//1000 if t.max()>1e14 else t
        sel=(t%3600000==0); hrs=t[sel]//3600000-M0[m]; o=d.open.values[sel]
        op=np.full(H[m]+1,np.nan); ok=(hrs>=0)&(hrs<=H[m]); op[hrs[ok]]=o[ok]
        r=np.log(op[1:H[m]]/op[:H[m]-1]); R[m][n]=r
np.savez_compressed('protocols/results/CLUSTERING1_hourly_returns_20261208.npz',symbols=np.array(fam),**{'R_'+m:R[m] for m in months})
print('symbols',len(fam),{m:(R[m].shape[1],float(np.isfinite(R[m]).mean())) for m in months})
