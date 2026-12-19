"""CLUSTERING-1 post-hoc diagnostic (not in spec): cluster size distributions (is it groups or one giant cluster + outliers?). Cached matrices only."""
import numpy as np,importlib.util
spec=importlib.util.spec_from_file_location('c1','protocols/clustering1_spearman_fix.py'); c1=importlib.util.module_from_spec(spec); spec.loader.exec_module(c1)
for m in ('2026-02','2026-04'):
    E,_=c1.resid(np.where(c1.inc[m][:,None],c1.R0[m],np.nan)); inc=c1.inc[m]
    for met,X in (('P',E),('S',c1.rank(E))):
        r=c1.pcorr(X)[np.ix_(inc,inc)]; G=c1.groups(r)
        for rule in ('K8','K20','SIL'):
            sz=np.sort(np.bincount(G[rule])[1:])[::-1]; print(m,met,rule,'n_groups',len(sz),'top5 sizes',sz[:5].tolist(),'groups of size<=3:',int((sz<=3).sum()),'| share in largest %.3f'%(sz[0]/sz.sum()))
