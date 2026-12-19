"""CLUSTERING-1 (spec protocols/CLUSTERING_1_spec.md). Input: hourly-return matrices from clustering1_data.py (loader.load, months 01-06)."""
import numpy as np,multiprocessing as mp,sys,time
from scipy.cluster.hierarchy import linkage,fcluster
from scipy.spatial.distance import squareform
Z=np.load('protocols/results/CLUSTERING1_hourly_returns_20261208.npz'); sym=Z['symbols']; months=['2026-%02d'%m for m in range(1,7)]
R0={m:Z['R_'+m] for m in months}
inc={}
for m in months:
    v=np.isfinite(R0[m]); inc[m]=(v.mean(1)>=0.9)&(v.sum(1)>=400)
print('included symbols per month',{m:int(inc[m].sum()) for m in months},'| excluded',{m:int((~inc[m]).sum()) for m in months},flush=True)
def resid(R):
    M=np.nanmean(R,0); out=np.full_like(R,np.nan)
    for i in range(R.shape[0]):
        ok=np.isfinite(R[i])&np.isfinite(M)
        if ok.sum()<10: continue
        x=M[ok]; y=R[i,ok]; b=np.cov(x,y,ddof=0)[0,1]/x.var(); out[i,ok]=y-b*x[:]
    return out,M
def rank(E):
    from scipy.stats import rankdata
    out=np.full_like(E,np.nan)
    for i in range(E.shape[0]):
        ok=np.isfinite(E[i]); out[i,ok]=rankdata(E[i,ok],method='average')
    return out
def pcorr(X):
    W=np.isfinite(X).astype(float); X0=np.where(W>0,X,0.0); n=W@W.T
    Sx=X0@W.T; Sy=Sx.T; Sxx=(X0**2)@W.T; Syy=Sxx.T; Sxy=X0@X0.T
    with np.errstate(all='ignore'):
        cov=Sxy-Sx*Sy/n; vx=Sxx-Sx**2/n; vy=Syy-Sy**2/n; r=cov/np.sqrt(vx*vy)
    r=np.where(np.isfinite(r),r,0.0); np.fill_diagonal(r,1.0); return np.clip(r,-1,1)
def pc3(r):
    w,v=np.linalg.eigh(r); idx=np.argsort(w)[::-1][:3]; rt=r-(v[:,idx]*w[idx])@v[:,idx].T
    d=np.sqrt(np.clip(np.diag(rt),1e-9,None)); rt=rt/np.outer(d,d); np.fill_diagonal(rt,1.0); return np.clip(rt,-1,1)
def sil(D,lab):
    ks=np.unique(lab); oh=(lab[:,None]==ks[None,:]).astype(float); n=oh.sum(0); S=D@oh
    a=S[np.arange(len(lab)),np.searchsorted(ks,lab)]/np.maximum(n[np.searchsorted(ks,lab)]-1,1)
    Sb=S/n[None,:]; Sb[np.arange(len(lab)),np.searchsorted(ks,lab)]=np.inf; b=Sb.min(1)
    s=(b-a)/np.maximum(a,b); s[n[np.searchsorted(ks,lab)]==1]=0; return np.nanmean(s)
def groups(r):
    D=1-r; np.fill_diagonal(D,0); D=(D+D.T)/2; L=linkage(squareform(D,checks=False),'average'); res={}
    res['K8']=fcluster(L,8,'maxclust'); res['K20']=fcluster(L,20,'maxclust')
    best=None
    for k in (4,8,16,32):
        lab=fcluster(L,k,'maxclust'); s=sil(D,lab)
        if best is None or s>best[0]: best=(s,lab)
    res['SIL']=best[1]; return res
def cohesion(r,lab):
    same=lab[:,None]==lab[None,:]; iu=np.triu_indices(len(lab),1); s=same[iu]; v=r[iu]
    return v[s].mean()-v[~s].mean() if s.any() and (~s).any() else np.nan
def ari(a,b):
    ua,ia=np.unique(a,return_inverse=True); ub,ib=np.unique(b,return_inverse=True); C=np.zeros((len(ua),len(ub))); np.add.at(C,(ia,ib),1)
    c2=lambda x:x*(x-1)/2; sa=c2(C.sum(1)).sum(); sb=c2(C.sum(0)).sum(); si=c2(C).sum(); e=sa*sb/c2(len(a)); mx=(sa+sb)/2
    return (si-e)/(mx-e) if mx!=e else np.nan
def statistics(Rm):
    # Rm: dict month -> returns matrix. returns dict config-> (Cbar, ARIbar, [C per transition])
    rho={}
    for m in months:
        E,_=resid(np.where(inc[m][:,None],Rm[m],np.nan))
        for met,X in (('S',rank(E)),):
            r=pcorr(X); rho[(m,met,'base')]=r; rho[(m,met,'pc3')]=pc3(r)
    res={}
    for met in ('S',):
        for var in ('base','pc3'):
            G={m:groups(rho[(m,met,var)][np.ix_(inc[m],inc[m])]) for m in months}
            for rule in ('K8','K20','SIL'):
                Cs=[];As=[]
                for a,b in zip(months[:-1],months[1:]):
                    ia=np.where(inc[a])[0]; ib=np.where(inc[b])[0]; com=np.intersect1d(ia,ib)
                    la=dict(zip(ia,G[a][rule])); lb=dict(zip(ib,G[b][rule]))
                    la_c=np.array([la[i] for i in com]); lb_c=np.array([lb[i] for i in com])
                    rb=rho[(b,met,var)][np.ix_(com,com)]; Cs.append(cohesion(rb,la_c)); As.append(ari(la_c,lb_c))
                res[(met,rule,var)]=(float(np.nanmean(Cs)),float(np.nanmean(As)),Cs)
    return res
def nullR(seed):
    rng=np.random.default_rng(seed); out={}
    for m in months:
        R=np.where(inc[m][:,None],R0[m],np.nan); E,M=resid(R); n,T=R.shape; Rn=np.full_like(R,np.nan)
        # beta from OLS again (recompute to keep beta*M exactly)
        for i in range(n):
            ok=np.isfinite(R[i])&np.isfinite(M)
            if ok.sum()<10: continue
            x=M[ok]; b=np.cov(x,R[i,ok],ddof=0)[0,1]/x.var(); sh=int(rng.integers(48,T-48)); e=np.roll(E[i],sh)
            Rn[i]=np.where(np.isfinite(e),b*M+e,np.nan)
        out[m]=Rn
    return out
def one(seed): return statistics(nullR(seed))
if __name__=='__main__':
    t0=time.time(); real=statistics(R0); print('real done %.0fs'%(time.time()-t0),flush=True)
    NREP=200; ctx=mp.get_context('fork')
    with ctx.Pool(6) as p: nulls=p.map(one,range(NREP),chunksize=2)
    print('null done %.0fs'%(time.time()-t0))
    print('\nconfig(metric,rule,variant) | real Cbar | null mean (sd) | p | real ARIbar | null ARIbar mean | per-transition C real')
    for k in sorted(real):
        c,a,Cs=real[k]; nc=np.array([n[k][0] for n in nulls]); na=np.array([n[k][1] for n in nulls]); p=(1+np.sum(nc>=c))/(NREP+1)
        print(k,'%.4f | %.4f (%.4f) | %.4f | %.3f | %.3f | %s'%(c,np.nanmean(nc),np.nanstd(nc),p,a,np.nanmean(na),' '.join('%.3f'%x for x in Cs)))
    pr={k:(1+np.sum(np.array([n[k][0] for n in nulls])>=real[k][0]))/(NREP+1) for k in real}
    prim=[k for k in real if k[2]=='base']; sens=[k for k in real if k[2]=='pc3']; print('NOTE: Spearman configs only (tie-aware average ranks); Pearson configs are from run 1 (unchanged)')
    n1=sum(1 for k in prim if pr[k]<=0.01 and real[k][0]>=0.02); n2=sum(1 for k in sens if pr[k]<=0.05)
    print('\nrule: primary configs with p<=0.01 and Cbar>=0.02:',n1,'of 6 (need >=4); sensitivity (PC1-3 removed) with p<=0.05:',n2,'of 6 (need >=3)')
    print('VERDICT:','STRUCTURE (groups beyond one factor carried to next month)' if n1>=4 and n2>=3 else ('dependence beyond one factor without group structure' if n1>=4 else 'no structure'))
