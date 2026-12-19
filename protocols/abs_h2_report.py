#!/usr/bin/env python3
"""ABS-H2 report. mode checks: planted/null/validity checks only (no real statistic printed). mode real: p_cal, Holm, bootstrap, secondary rows."""
import sys, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/protocols'); import exp0002_primary as P1
R='<V3_REPO>/protocols/results/'; VARS=[(.95,3),(.95,12),(.99,3),(.99,12)]
RES=np.load(R+'ABS_H2_RES_a1_20261206.npy'); N=RES.shape[0]-2; Tm=RES[:,:,0]/RES[:,:,1]
mode=sys.argv[1]; out=[]
def pr(*a): s=' '.join(str(x) for x in a); out.append(s); print(s)
if mode=='checks':
    for v,(q,H) in enumerate(VARS):
        nev0=RES[0,v,2]; nevn=RES[1:N+1,v,2].mean(); nulls=Tm[1:N+1,v]
        pr(f'q={q} H={H}: null/real valid events {nevn/nev0:.3f} (rule +-25%: {abs(nevn/nev0-1)<=.25}); null mean T {nulls.mean()*1e4:+.3f} bps, sd {nulls.std()*1e4:.3f}; |mean|<1sd: {abs(nulls.mean())<nulls.std()}')
        b1=abs((Tm[N+1,v]-Tm[1,v])*1e4-5.0)<1e-6
        oth=Tm[2:N+1,v]; p=(1+np.sum(np.abs(oth)>=abs(Tm[N+1,v])))/(N)
        pr(f'   (b1) recovery of planted +5 bps: {(Tm[N+1,v]-Tm[1,v])*1e4:.2f} bps PASS={b1}; (info) rank p of that single run vs {N-1} other nulls {p:.4f}')
        a_=np.abs(nulls)
        for al,nm in ((0.025/4,'0.00625 (Holm first step)'),(0.025,'0.025')):
            c=np.quantile(a_,1-al); lo=0.0; 
            grid=np.arange(0,0.002,0.00001)
            pw=[np.mean(np.abs(nulls+d)>c) for d in grid]; d80=grid[next(i for i,x in enumerate(pw) if x>=0.8)]
            pr(f'   MDE80 at level {nm}: {d80*1e4:.2f} bps (threshold |T|>{c*1e4:.2f} bps); vs 10 bps round-trip cost: {"below" if d80*1e4<10 else "ABOVE"}')
        rej=0
        for i in range(1,101):
            o=np.r_[Tm[1:i,v],Tm[i+1:N+1,v]]; pi=(1+np.sum(np.abs(o)>=abs(Tm[i,v])))/N; rej+=pi<0.05
        pr(f'   null self-check: runs 1..100 with p<0.05 vs the other {N-1}: {rej}/100')
    open(R+'ABS_H2_checks_code_a1_20261206.txt','w').write('\n'.join(out)+'\n')
else:
    E=pd.read_parquet(R+'ABS_H2_events_real_20261206.parquet'); rng=np.random.default_rng(20261208); B=10000
    def Tcells(g,col):
        g=g[np.isfinite(g[col])]; c=g.groupby(['sym','dayi'])[col].mean().reset_index(); return c
    def pig(c):
        si=pd.factorize(c.sym)[0]; di=pd.factorize(c.dayi)[0]; x=c[c.columns[-1]].to_numpy(); S=si.max()+1; D=di.max()+1; o=x.mean(); ts=np.empty(B)
        for b in range(B):
            ws=np.bincount(rng.integers(0,S,S),minlength=S); wd=np.bincount(rng.integers(0,D,D),minlength=D); w=ws[si]*wd[di]; ts[b]=(w*x).sum()/w.sum()
        return o,(1+np.sum(np.abs(ts-o)>=abs(o)))/(B+1),np.percentile(ts,2.5),np.percentile(ts,97.5)
    rows=[]
    for v,(q,H) in enumerate(VARS):
        g=E[(E.q==q)&(E.H==H)]; c=Tcells(g,'d'); o,pn,lo,hi=pig(c); assert abs(o-Tm[0,v])<1e-12
        nulls=Tm[1:N+1,v]; pc=(1+np.sum(np.abs(nulls)>=abs(o)))/(N+1)
        rows.append(dict(q=q,H=H,events=len(g),with_donor=int(g.d.notna().sum()),cells=len(c),symbols=c.sym.nunique(),T_bps=o*1e4,CI_lo=lo*1e4,CI_hi=hi*1e4,p_nominal=pn,p_cal=pc))
    df=pd.DataFrame(rows); df['p_cal_holm']=P1.holm(df.p_cal.values); df['reject_alpha_0.025']=df.p_cal_holm<0.025; df.to_csv(R+'ABS_H2_primary_variants.csv',index=False); pr(df.round(4).to_string(index=False))
    pr('\nSECONDARY (descriptive, cell-mean T in bps; nominal only):')
    for v,(q,H) in enumerate(VARS):
        g=E[(E.q==q)&(E.H==H)]; s=[f'q={q} H={H}']
        for col in ('d','d_raw','d_btc','d30'):
            c=Tcells(g,col); s.append(f'{col}: {c[col].mean()*1e4:+.2f} (cells {len(c)})')
        pr('  '+'; '.join(s))
        for nm,mask in (('in_exp0001',g.inexp),('not_in_exp0001',~g.inexp),('buy_imb',g.sgn>0),('sell_imb',g.sgn<0)):
            c=Tcells(g[mask],'d'); pr(f'     {nm}: T {c.d.mean()*1e4:+.2f} bps, events {int(g[mask].d.notna().sum())}')
        for vb in range(5):
            gg=g[g.vb==vb]; c=Tcells(gg,'d') if len(gg) else pd.DataFrame({'d':[]}); pr(f'     vol bin {vb}: events {len(gg)}, no donor {(gg.nd==0).mean() if len(gg) else float("nan"):.4f}, T {c.d.mean()*1e4 if len(c) else float("nan"):+.2f} bps')
    open(R+'ABS_H2_primary_20261206.txt','w').write('\n'.join(out)+'\n')
