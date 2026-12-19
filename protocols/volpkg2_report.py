#!/usr/bin/env python3
import numpy as np
R='<V3_REPO>/protocols/results/'; Z=np.load(R+'VOLPKG2_cells_20261207.npz',allow_pickle=True)
PN,PS,EN,ES,mon=Z['PN'],Z['PS'],Z['EN'],Z['ES'],Z['mon']; LAB=['mkt H=12','btc H=12','mkt H=48','btc H=48']
rng=np.random.default_rng(20261209); B=2000; L=[]; P=L.append
zt=np.repeat(np.arange(5),5)   # cell = zt_bin*5+zr_bin
SUB={'all cells':np.ones(25,bool),'z_t>=1 (up)':zt>=3,'z_t<=-1 (down)':zt<=1,'|z_t|<1 (flat)':zt==2,'z_t>=4':zt==4}
def contrast(en,es,pn,ps,mask):
    ok=mask&(en>0)&(pn>0); w=en[ok]; 
    if w.sum()==0: return np.nan,np.nan,np.nan
    e=es[ok]/en[ok]; p=ps[ok]/pn[ok]; return ((e-p)*w).sum()/w.sum()*1e4,(e*w).sum()/w.sum()*1e4,(p*w).sum()/w.sum()*1e4
def tot(a,days): return a[days].sum(0)
def run(li,mask,days,boot=True):
    en,es,pn,ps=[x[days][:,:,li].sum(0) for x in (EN,ES,PN,PS)]; c,e,p=contrast(en,es,pn,ps,mask)
    ci=(np.nan,np.nan)
    if boot:
        nd=len(days); bs=[]
        for _ in range(B):
            idx=rng.integers(0,nd,nd); en_,es_,pn_,ps_=[x[days][idx][:,:,li].sum(0) for x in (EN,ES,PN,PS)]; bs.append(contrast(en_,es_,pn_,ps_,mask)[0])
        ci=np.nanpercentile(bs,[2.5,97.5])
    return c,e,p,ci,int(en[mask].sum()),int(pn[(mask)&(en>0)].sum())
alld=np.arange(len(mon))
P('VOLPKG-2 REPORT (Jan31-Jun30 discovery, exploratory). Contrast = mean(episode k=16) - mean(placebo ratio<2x) in the same z_t x z_run cell, weighted by episode counts. bps. CI = descriptive day-cluster bootstrap B=2000')
P('\nCELL COUNTS (episodes / placebo candles) rows z_t [<=-4,(-4,-1],(-1,1),[1,4),>=4], cols z_run same order, label mkt H=12')
en=EN[:,:,0].sum(0).reshape(5,5); pn=PN[:,:,0].sum(0).reshape(5,5)
for i in range(5): P('   '+'  '.join(f'{int(en[i,j]):6d}/{int(pn[i,j]):8d}' for j in range(5)))
P('\nCLAIM 1: event vs placebo at same movement')
for li in range(4):
    P(f'\n  label {LAB[li]}\n   subset            events   placebo(used)   event mean  placebo mean   CONTRAST  [CI day]')
    for k,m in SUB.items():
        c,e,p,ci,ne,npl=run(li,m,alld); P(f'   {k:16s} {ne:7d} {npl:11d}   {e:+9.2f}   {p:+9.2f}   {c:+8.2f}  [{ci[0]:+7.2f},{ci[1]:+7.2f}]')
P('\n  dropped cells (events with no placebo): '+str(int(((EN[:,:,0].sum(0)>0)&(PN[:,:,0].sum(0)==0)).sum())))
P('\nCLAIM 2: by month / leave-one-month-out (all cells and z_t>=1)')
ms=sorted(set(mon))
for li in (0,1,2,3):
    P(f'\n  label {LAB[li]}')
    for sname in ('all cells','z_t>=1 (up)'):
        m=SUB[sname]; P(f'   [{sname}]')
        P('     month    events  contrast(mon only)   LOMO contrast [CI day]   LOMO episode mean')
        for mo in ms:
            d_in=np.nonzero(mon==mo)[0]; d_out=np.nonzero(mon!=mo)[0]
            c_in=run(li,m,d_in,boot=False)[0]; c,e,p,ci,ne,_=run(li,m,d_out)
            en_o=EN[d_out][:,:,li].sum(0); es_o=ES[d_out][:,:,li].sum(0)
            P(f'     {mo}  {int(EN[d_in][:,:,li].sum()):6d}   {c_in:+9.2f}          {c:+8.2f} [{ci[0]:+7.2f},{ci[1]:+7.2f}]     {es_o.sum()/en_o.sum()*1e4:+8.2f}')
open(R+'VOLPKG2_report_20261207.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
