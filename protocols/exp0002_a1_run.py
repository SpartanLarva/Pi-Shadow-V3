#!/usr/bin/env python3
"""EXP-0002/H1 amendment a1: shift 0 = real data, shifts 1..200 = circular whole-day BTC shifts (beta, Qg, QB, median fixed from real data).
Produces per (shift, key, day, bin) sums/counts of unit means (unit = symbol,day,bin). No p-values here. Reads only via loader (Jan-Jul)."""
import sys, os, time, hashlib, numpy as np, pandas as pd
from multiprocessing import Pool
sys.path.insert(0,'<V3_REPO>/data_contract')
import loader
SL=300000; MONTHS=['2026-0%d'%i for i in range(1,8)]
T=91; K_TRADES=5; GQ=0.80; COOL=12; WIN=8640; QBS=(0.95,0.99); HS=(3,12)
S0=int(np.datetime64('2026-01-01').astype('datetime64[ms]').astype('int64'))//SL
D0=int(np.datetime64('2026-01-31').astype('datetime64[D]').astype(int)); D1=int(np.datetime64('2026-07-31').astype('datetime64[D]').astype(int))
END=int(np.datetime64('2026-08-01').astype('datetime64[ms]').astype('int64'))//SL
M=END-S0; ND=D1-D0+1; NB=5; EDG=np.array([1.25,1.5,2.0,3.0]); NK=6
NS=M+20
rng=np.random.default_rng(20261207); NDAYS_TOT=M//288
SHIFTS=[0]+sorted(int(x) for x in rng.choice(np.arange(3,NDAYS_TOT-2),200,replace=False)); NSH=len(SHIFTS)
OUT='<V3_REPO>/protocols/results/'
C=pd.read_csv('<V3_REPO>/data_contract/vision_symbol_month_contract_v1_1_20261206.csv')
def grid(d):
    a={k:np.full(NS,np.nan) for k in ('open','close','vol','tc')}
    i=(d.open_time.to_numpy('int64')//SL-S0); ok=(i>=0)&(i<NS); i=i[ok]; d=d[ok]
    a['open'][i]=d.open.to_numpy(float); a['close'][i]=d.close.to_numpy(float); a['vol'][i]=d.volume.to_numpy(float); a['tc'][i]=d['count'].to_numpy(float)
    return a
BT=None
def btc():
    b=grid(loader.load('BTCUSDT',MONTHS)); b['r']=np.log(b['close']/b['open']); return b
class P: pass
def prep(sym):
    d=loader.load(sym,MONTHS)
    if d is None: return None
    row=C[C.symbol==sym].iloc[0]
    if pd.isna(row.trading_start): return None
    ts=int(row.trading_start)//SL
    a=grid(d); b=BT; r=np.log(a['close']/a['open']); rb=b['r']; rb1=np.concatenate([[np.nan],rb[:-1]]); rb2=np.concatenate([[np.nan,np.nan],rb[:-2]])
    Sl=[];bl=[];ql=[];q95=[];q99=[];ml=[];dl=[]
    for dd in range(D0,D1+1):
        ds=int(np.datetime64(dd,'D').astype('datetime64[ms]').astype('int64'))//SL-S0
        if ds-WIN<0: continue
        w=slice(ds-WIN,ds)
        absb=np.abs(rb[w]); absb=absb[np.isfinite(absb)]
        QB={q:np.quantile(absb,q) for q in QBS}; med=np.median(absb)
        days_since=(ds+S0-ts)/288
        valid=(a['vol'][w]>0)&(b['vol'][w]>0)&np.isfinite(r[w])&np.isfinite(rb[w])&np.isfinite(rb1[w])&np.isfinite(rb2[w])
        tcv=a['tc'][w][a['vol'][w]>0]
        if not((days_since>=30)&(valid.sum()>=0.6*WIN)&(len(tcv)>0 and np.median(tcv)>=T)): continue
        X=np.column_stack([np.ones(valid.sum()),rb[w][valid],rb1[w][valid],rb2[w][valid]])
        co=np.linalg.lstsq(X,r[w][valid],rcond=None)[0]; beta=float(co[1:].sum())
        gap_w=r[w][valid]-beta*rb[w][valid]; Qg=np.quantile(np.abs(gap_w),GQ)
        cur=np.arange(ds,ds+288); m=(a['vol'][cur]>0)&(a['tc'][cur]>=K_TRADES); cur=cur[m]
        Sl.append(cur); n=len(cur); bl.append(np.full(n,beta)); ql.append(np.full(n,Qg)); q95.append(np.full(n,QB[0.95])); q99.append(np.full(n,QB[0.99])); ml.append(np.full(n,med)); dl.append(np.full(n,dd-D0))
    if not Sl: return None
    p=P(); p.S=np.concatenate(Sl); p.beta=np.concatenate(bl); p.Qg=np.concatenate(ql); p.QB95=np.concatenate(q95); p.QB99=np.concatenate(q99); p.med=np.concatenate(ml); p.day=np.concatenate(dl)
    p.r=r[p.S]; lo=np.log(a['open']); p.rc={}
    for H in HS:
        e=p.S+1; x=p.S+1+H; okk=(x<M)&(a['vol'][np.minimum(e,NS-1)]>0)
        v=lo[np.minimum(x,NS-1)]-lo[np.minimum(e,NS-1)]; v[~okk]=np.nan; p.rc[H]=v
    p.sig=float(p.beta.sum()+p.Qg.sum()+p.QB95.sum()+p.QB99.sum()+p.med.sum()); p.sym=sym
    return p
def cool(t):
    keep=[]; last=-10**9
    for i,x in enumerate(t.tolist()):
        if x-last>=COOL: keep.append(i); last=x
    return np.array(keep,dtype=int)
def shard(syms):
    global BT
    BT=btc(); rb=BT['r'][:M]; lob=np.log(BT['open'][:M]); u=np.full(M,np.nan); u[:-1]=np.diff(lob)
    Ps=[p for p in (prep(s) for s in syms) if p is not None]; sig0=[p.sig for p in Ps]
    SUMU=np.zeros((NSH,NK,ND*NB)); CNTU=np.zeros((NSH,NK,ND*NB)); NEV=np.zeros((NSH,NK),dtype=np.int64)
    for si,k in enumerate(SHIFTS):
        ks=k*288; rbs=np.roll(rb,ks); us=np.roll(u,ks); c=np.cumsum(np.nan_to_num(us)); nn=np.cumsum(np.isnan(us))
        if k!=0: assert np.any(rbs[np.isfinite(rb)]!=rb[np.isfinite(rb)])   # A3: shift really moves BTC
        QD={0.95:np.zeros(ND),0.99:np.zeros(ND)}; MD=np.zeros(ND); okd=np.zeros(ND,bool)
        for di in range(ND):
            ds=int(np.datetime64(D0+di,'D').astype('datetime64[ms]').astype('int64'))//SL-S0
            ab=np.abs(rbs[ds-WIN:ds]); ab=ab[np.isfinite(ab)]
            QD[0.95][di]=np.quantile(ab,0.95); QD[0.99][di]=np.quantile(ab,0.99); MD[di]=np.median(ab)
        for p in Ps:
            if si==0: assert np.allclose(QD[0.95][p.day],p.QB95) and np.allclose(MD[p.day],p.med)
            rbt=rbs[p.S]; gap=p.r-p.beta*rbt
            ok=np.isfinite(rbt)&(rbt!=0)&(np.sign(gap)==-np.sign(rbt))&(np.abs(gap)>=p.Qg)
            ii=np.nonzero(ok)[0]
            if ii.size==0: continue
            ar=np.abs(rbt[ii]); gi=gap[ii]; t=p.S[ii]; bi=p.beta[ii]; qg=p.Qg[ii]; dy=p.day[ii]
            M3={0:ar>=QD[0.95][dy],2:ar>=QD[0.99][dy],4:ar<MD[dy]}
            for k0,mask in M3.items():
                sel=np.nonzero(mask)[0]
                for j,H in enumerate(HS):
                    rcH=p.rc[H][ii[sel]]; tt=t[sel]; th=np.minimum(tt+H,M-1); retb=c[th]-c[tt]; nnd=nn[th]-nn[tt]
                    v=np.isfinite(rcH)&(nnd==0); s2=sel[v]
                    if s2.size==0: continue
                    keep=cool(t[s2]); fin=s2[keep]
                    rcf=p.rc[H][ii[fin]]; rbr=c[np.minimum(t[fin]+H,M-1)]-c[t[fin]]
                    y=-np.sign(gi[fin])*(rcf-bi[fin]*rbr)
                    ratio=np.abs(gi[fin])/qg[fin]
                    if si==0 and fin.size:
                        # A1/A2 asserts on real data
                        assert np.all(ratio>=1-1e-12)
                        assert np.all(np.sign(gi[fin])==-np.sign(rbt[ii][fin]))
                        if k0<4: assert np.all(ar[fin]>= (QD[0.95][dy][fin] if k0==0 else QD[0.99][dy][fin]))
                        else: assert np.all(ar[fin]<MD[dy][fin]) and np.all(ar[fin]>0)
                        for q in fin[:20]:
                            tq=int(t[q]); assert tq+1+H<M; direct=lob[tq+1+H]-lob[tq+1]
                            assert abs(direct-(c[tq+H]-c[tq]))<1e-9 or not np.isfinite(direct)   # label starts at t+1: candle t not in return
                    b=np.searchsorted(EDG,ratio,side='right'); flat=dy[fin]*NB+b
                    sy=np.bincount(flat,weights=y,minlength=ND*NB); n=np.bincount(flat,minlength=ND*NB); m=n>0
                    key=k0+j; SUMU[si,key][m]+=sy[m]/n[m]; CNTU[si,key][m]+=1; NEV[si,key]+=fin.size
    assert np.allclose(sig0,[p.sig for p in Ps])
    return SUMU,CNTU,NEV,len(Ps)
if __name__=='__main__':
    fam=sorted(C[C.family_v1].symbol.unique()); sh=[fam[i::3] for i in range(3)]; t0=time.time()
    with Pool(3) as pool: res=pool.map(shard,sh)
    SUMU=sum(r[0] for r in res); CNTU=sum(r[1] for r in res); NEV=sum(r[2] for r in res); ns=sum(r[3] for r in res)
    np.savez_compressed(OUT+'EXP_0002_H1_a1_accum.npz',SUMU=SUMU,CNTU=CNTU,NEV=NEV,shifts=np.array(SHIFTS))
    me=hashlib.sha256(open(__file__,'rb').read()).hexdigest()
    open(OUT+'EXP_0002_H1_a1_run.runinfo','w').write(f'start {time.strftime("%F %T",time.gmtime(t0))}Z end {time.strftime("%F %T",time.gmtime())}Z symbols_used {ns} script_sha256 {me} load_end {os.getloadavg()[0]:.1f}\n')
    print('done',ns,time.time()-t0)
