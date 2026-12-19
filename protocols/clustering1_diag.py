"""CLUSTERING-1 post-hoc diagnostic (not in spec): why is the Spearman null C not ~0? Uses cached matrices only."""
import numpy as np,sys
sys.argv=['x']; import importlib.util
spec=importlib.util.spec_from_file_location('c1','protocols/clustering1.py'); c1=importlib.util.module_from_spec(spec); spec.loader.exec_module(c1)
m='2026-03'; Rn=c1.nullR(0)[m]; inc=c1.inc[m]
E,_=c1.resid(np.where(inc[:,None],Rn,np.nan)); E=np.where(inc[:,None],E,np.nan)
zero=np.nanmean(np.where(np.isfinite(c1.R0[m]),(c1.R0[m]==0).astype(float),np.nan),1)
for name,X in (('Pearson',E),('Spearman',c1.rank(E))):
    r=c1.pcorr(X)[np.ix_(inc,inc)]; off=r[np.triu_indices(len(r),1)]; rowm=(r.sum(1)-1)/(len(r)-1)
    print(name,'null mean offdiag %.4f | sd offdiag %.4f | corr(row mean, share of exact-zero raw returns) %.3f | row-mean range [%.3f,%.3f]'%(off.mean(),off.std(),np.corrcoef(rowm,zero[inc])[0,1],rowm.min(),rowm.max()))
Rr=c1.R0[m][inc]; print('symbols with >=20%% exact-zero hourly returns: %d of %d; median zero share %.3f'%((zero[inc]>=0.2).sum(),inc.sum(),np.median(zero[inc])))
# ties inside residuals of null
tie=[1-len(np.unique(E[i][np.isfinite(E[i])]))/np.isfinite(E[i]).sum() for i in np.where(inc)[0]]; print('median share of tied residual values per symbol %.3f, max %.3f'%(np.median(tie),np.max(tie)))
