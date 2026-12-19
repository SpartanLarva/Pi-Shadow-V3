"""A1.0 sequential boundaries (pure math, reads NO market data).
Lan-DeMets O'Brien-Fleming-type spending, one-sided overall alpha=0.025, looks at E=8,12,16,20,28,40 of max 40.
z-boundaries by Armitage-McPherson-Rowe recursive integration; t-critical values use the same marginal tail probability with df=E-1 (approximation, stated).
Usage: python3 a1_0_boundaries.py [--selfcheck]"""
import sys, numpy as np
from scipy.stats import norm, t as tdist
ALPHA=0.025; EMAX=40; LOOKS=[8,12,16,20,28,40]
def spend(frac): return 2*(1-norm.cdf(norm.ppf(1-ALPHA/2)/np.sqrt(frac)))
def boundaries(looks, emax, alpha_fn):
    fr=[e/emax for e in looks]; cum=[alpha_fn(f) for f in fr]; inc=np.diff([0]+cum)
    grid=np.linspace(-9,9,6001); dz=grid[1]-grid[0]
    dens=None; bnd=[]; prev_info=0.0
    for k,f in enumerate(fr):
        I=f  # information proportional to E
        if k==0:
            b=norm.ppf(1-inc[0]); bnd.append(b)
            dens=norm.pdf(grid)*(grid<b)   # density of Z_1 on continuation region
            prev=I; continue
        dI=I-prev
        # density of S=Z*sqrt(I) increments: S_k = S_{k-1}+N(0,dI); work on Z scale
        def trans(zp,zn): # Z_{k-1}=zp -> Z_k=zn
            m=zp*np.sqrt(prev/I); s=np.sqrt(dI/I)
            return norm.pdf((zn-m)/s)/s
        # tail prob above candidate b = inc[k]
        lo,hi=0.0,9.0
        def tail(b):
            T=0.0
            sub=dens*dz
            m=grid*np.sqrt(prev/I); s=np.sqrt(dI/I)
            T=(sub*(1-norm.cdf((b-m)/s))).sum(); return T
        for _ in range(60):
            mid=(lo+hi)/2
            (lo,hi)=(mid,hi) if tail(mid)>inc[k] else (lo,mid)
        b=(lo+hi)/2; bnd.append(b)
        m=grid[:,None]*np.sqrt(prev/I); s=np.sqrt(dI/I)
        K=norm.pdf((grid[None,:]-m)/s)/s
        newd=(dens[:,None]*K).sum(0)*dz*(grid<b)
        dens=newd; prev=I
    return np.array(bnd), np.array(cum)
if __name__=='__main__':
    if '--selfcheck' in sys.argv:
        b,_=boundaries([1,2,3,4,5],5,spend)   # equal spacing, 5 looks
        print('5 equal looks OBF-type z-bounds (Lan-DeMets literature: 4.877,3.357,2.680,2.290,2.031):',np.round(b,3))
    b,cum=boundaries(LOOKS,EMAX,spend)
    print('looks E:',LOOKS)
    print('cum alpha spent:',np.round(cum,6))
    print('z bounds   :',np.round(b,3))
    p=1-norm.cdf(b)
    print('t crit (df=E-1, same tail prob):',[round(float(tdist.isf(pp,E-1)),3) for pp,E in zip(p,LOOKS)])
