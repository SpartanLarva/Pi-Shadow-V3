#!/usr/bin/env python3
"""ABS-H2 v1 run (protocol ABS_H2_protocol.md). Run 0 = real labels; runs 1..200 = volatility-tercile day-shifted labels applied IDENTICALLY (same label_at, same donors) to events and donors;
run 201 = run 1 + 5 bps planted in event labels (code check). Saves RES and the real event table; prints nothing about results."""
import sys, os, time, hashlib, numpy as np, pandas as pd
sys.path.insert(0,'<V3_REPO>/protocols'); sys.path.insert(0,'<V3_REPO>/data_contract')
import abs_h2_placebo_count as B, abs_h2_market as MK, loader
from abs_h2_donor import pick_donors
from multiprocessing import Pool
SL=B.SL; S0=B.S0; NS=B.NS; D0=B.D0; D1=B.D1; ND=D1-D0+1; HS=(3,12); QS=B.QS; R=B.R
NNULL=2; NRUN=NNULL+2; VARS=[(q,H) for q in QS for H in HS]
Z=np.load(R+'ABS_H2_market_20261206.npz'); MKT={H:(Z[f'MS{H}'],Z[f'MN{H}'],Z[f'BTC{H}']) for H in HS}
E1=pd.read_parquet(R+'EXP_0001_events_discovery.parquet',columns=['symbol','slot']).drop_duplicates()
E1U={s:np.sort(g.slot.to_numpy()) for s,g in E1.groupby('symbol')}
SIGMA=None
def worker(syms):
    RES=np.zeros((NRUN,len(VARS),3)); tabs=[]
    for sym in syms:
        r=B.work(sym)
        if r is None: continue
        d=loader.load(sym,B.MONTHS); o=np.full(NS,np.nan); v=np.full(NS,np.nan); tb=np.full(NS,np.nan)
        i=d.open_time.to_numpy('int64')//SL-S0; ok=(i>=0)&(i<NS); o[i[ok]]=d.open.to_numpy(float)[ok]; v[i[ok]]=d.volume.to_numpy(float)[ok]; tb[i[ok]]=d.taker_buy_volume.to_numpy(float)[ok]
        with np.errstate(all='ignore'): sgn=np.nan_to_num(np.sign(2*tb/v-1))
        LAB={};RAW={};BTCD={}
        for H in HS:
            Rr=MK.ret(o,v,H); f=np.isfinite(Rr); MS,MN,BT=MKT[H]
            with np.errstate(all='ignore'): M=(MS-np.where(f,Rr,0))/(MN-f.astype(float))
            M[(MN-f)<=0]=np.nan
            LAB[H]=-sgn*(Rr-M); RAW[H]=-sgn*Rr; BTCD[H]=-sgn*(Rr-BT); UU=globals().setdefault('_U',{}); UU[H]=Rr-M; SGN=sgn
        CALLS={'event':0,'donor':0}
        def label_at(kind,arr,slot):
            CALLS[kind]+=1; ok=(slot>=0)&(slot<NS); out=np.full(slot.shape,np.nan); out[ok]=arr[slot[ok]]; return out
        for q,(E,P) in r[1].items():
            if len(E)==0: continue
            E=E[:,1:]; es=E[:,0].astype(int); ed=E[:,1].astype(int)-D0; evb=E[:,2].astype(int); erb=E[:,3].astype(int)
            Pd={}
            if len(P):
                Pf=pd.DataFrame(P,columns=['slot','day','v','r'])
                for k,g in Pf.groupby(['v','r']): Pd[k]=(g.day.to_numpy().astype(int),g.slot.to_numpy().astype(int))
            n=len(es); DS=np.full((n,3),-1); DD=np.full((n,3),-1); DS30=np.full((n,3),-1); DD30=np.full((n,3),-1)
            for k,idx in pd.DataFrame({'v':evb,'r':erb}).groupby(['v','r']).indices.items():
                if k not in Pd: continue
                pdays,pslots=Pd[k]
                for ii in idx:
                    ed_abs=ed[ii]+D0; rr=pick_donors(ed_abs,es[ii],pdays,pslots,3); DS[ii,:len(rr)]=pslots[rr]; DD[ii,:len(rr)]=pdays[rr]-D0
                    m30=np.abs(pdays-ed_abs)<=30; sub=np.nonzero(m30)[0]
                    if len(sub):
                        r2=pick_donors(ed_abs,es[ii],pdays[sub],pslots[sub],3); DS30[ii,:len(r2)]=pslots[sub][r2]; DD30[ii,:len(r2)]=pdays[sub][r2]-D0
            h0=hashlib.sha1(DS.tobytes()+DD.tobytes()).hexdigest()
            inex=np.isin(es+S0,E1U.get(sym,np.array([],dtype=np.int64))); sg=sgn[np.clip(es,0,NS-1)]
            for H in HS:
                vi=VARS.index((q,H))
                def calc(arr,run,DSx,DDx):
                    sig=SIGMA[run]; se=es+(sig[ed]-ed)*288
                    yE=label_at('event',arr,se)
                    mask=DSx>=0; dd=np.where(mask,DDx,0); sd=DSx+(sig[dd]-dd)*288
                    yD=label_at('donor',arr,np.where(mask,sd,-1)).reshape(DSx.shape); yD[~mask]=np.nan
                    with np.errstate(all='ignore'): yDm=np.nanmean(yD,axis=1)
                    return yE-yDm
                def comp(arr,DSx,DDx):
                    sig=SIGMA[0]; se=es; yE=label_at('event',arr,se); mask=DSx>=0; yD=label_at('donor',arr,np.where(mask,DSx,-1)).reshape(DSx.shape); yD[~mask]=np.nan
                    with np.errstate(all='ignore'): return yE,np.nanmean(yD,axis=1)
                for run in range(NRUN):
                    dd_=calc(LAB[H],run if run<=NNULL else 1,DS,DD)
                    if run==NNULL+1: dd_=dd_+5e-4
                    val=np.isfinite(dd_)
                    s_=np.bincount(ed[val],dd_[val],minlength=ND); c_=np.bincount(ed[val],minlength=ND); m=c_>0
                    RES[run,vi,0]+=(s_[m]/c_[m]).sum(); RES[run,vi,1]+=m.sum(); RES[run,vi,2]+=val.sum()
                    if run==0:
                        yE_,yD_=comp(LAB[H],DS,DD); uE_,uD_=comp(_U[H],DS,DD); sE_,sD_=comp(SGN,DS,DD)
                        dr=calc(RAW[H],0,DS,DD); db=calc(BTCD[H],0,DS,DD); d30=calc(LAB[H],0,DS30,DD30)
                        tabs.append(pd.DataFrame({'slot':es,'ds0':DS[:,0],'ds1':DS[:,1],'ds2':DS[:,2],'sym':sym,'q':q,'H':H,'dayi':ed,'vb':evb,'rb':erb,'inexp':inex,'sgn':sg,'nd':(DS>=0).sum(1),'d':dd_,'d_raw':dr,'d_btc':db,'d30':d30,'yE':yE_,'yD':yD_,'uE':uE_,'uD':uD_,'sD':sD_}))
            assert hashlib.sha1(DS.tobytes()+DD.tobytes()).hexdigest()==h0   # donor pool unchanged by calibration
        assert CALLS['event']==CALLS['donor'], CALLS   # events and donors always go through the same label_at
    return RES,(pd.concat(tabs) if tabs else None)
if __name__=='__main__':
    t0=time.time()
    b=loader.load('BTCUSDT',B.MONTHS); sl=b.open_time.to_numpy('int64')//SL-S0; lr=np.log(b.close.to_numpy(float)/b.open.to_numpy(float)); dayi=sl//288-(D0-int(np.datetime64('2026-01-01').astype('datetime64[D]').astype(int)))
    vol=np.array([np.std(lr[dayi==i]) if (dayi==i).sum()>200 else np.nan for i in range(ND)]); assert np.isfinite(vol).all()
    ter=np.digitize(vol,np.quantile(vol,[1/3,2/3])); SIGMA=np.zeros((NRUN,ND),dtype=int); SIGMA[0]=np.arange(ND)
    for r in range(1,NNULL+1):
        rng=np.random.default_rng(20261208+r)
        for i in range(ND): SIGMA[r,i]=rng.choice(np.nonzero(ter==ter[i])[0])
    SIGMA[NNULL+1]=SIGMA[1]
    syms=sorted(s for s in B.GD if s in B.FAM)
    import multiprocessing as mp
    with mp.get_context('fork').Pool(3) as p: res=p.map(worker,[syms[i::3] for i in range(3)])
    RES=sum(r[0] for r in res); T=pd.concat([r[1] for r in res]); T.to_parquet(R+'ABS_H2_events_decomp_20261206.parquet'); np.save(R+'ABS_H2_RES_decomp_20261206.npy',RES); np.save(R+'ABS_H2_SIGMA_decomp_20261206.npy',SIGMA)
    me=hashlib.sha256(open(__file__,'rb').read()).hexdigest(); open(R+'ABS_H2_run_decomp.runinfo','w').write(f'done {time.strftime("%F %T",time.gmtime())}Z secs {time.time()-t0:.0f} load_end {os.getloadavg()[0]:.1f} script_sha256 {me} events_rows {len(T)}\n'); print('saved',len(T),time.time()-t0)
