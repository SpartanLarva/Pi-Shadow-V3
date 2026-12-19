#!/usr/bin/env python3
"""Symbol x month data contract for the Vision 5m version (v3_5m_vision_2026-01_11). READ-ONLY. One row per (symbol, month).
Columns: data_version, source, symbol, month, file, sha256_published, rows, first_ts, last_ts, trading_start, trading_end (symbol-level, rule EXP-0001 §2),
active_rows, active_expected, active_gaps (grid check inside trading period), full_days_288 (days with exactly 288 rows inside month), vol_1d_days_checked, vol_1d_days_mismatch,
count_1d_days_mismatch, raw_present, raw_nonmatch_candles, raw_only_excluded, rest_sample_verified, exceptions, verification_level.
Levels: two_sources_exact (raw present and every candle equal) | internally_consistent (grid inside trading period complete AND 1d cross-check passes; NOT independent: 1d from same publisher)
 | single_source | flagged (1d mismatch or raw-only candles excluded). Grid and 1d checks are reported separately as columns."""
import os, sys, zipfile, glob, numpy as np, pandas as pd, calendar
from multiprocessing import Pool
V='<DATA_ROOT>/vision_5m'; D1='<DATA_ROOT>/vision_1d'; SL=300000
MONTHS=['2026-%02d'%m for m in range(1,12)]
def rd(p):
    z=zipfile.ZipFile(p); return pd.read_csv(z.open(z.namelist()[0]))
def work(sym):
    frames={}
    for m in MONTHS:
        p=f'{V}/{m}/{sym}-5m-{m}.zip'
        if os.path.exists(p): frames[m]=rd(p)
    if not frames: return []
    allv=pd.concat(frames.values()).sort_values('open_time')
    slot=(allv.open_time.to_numpy('int64')//SL); vol=allv.volume.to_numpy(float)
    nz=np.where(vol>0)[0]
    if len(nz)==0: ts0=None; ts1=None
    else:
        ts0=int(slot[nz[0]]); end=len(vol)
        # trailing zero run reaching the end, length>=288 -> trading_end = slot before run start
        k=len(vol)
        while k>0 and vol[k-1]==0: k-=1
        run=len(vol)-k
        ts1=int(slot[k-1]) if (run>=288 and k>0) else int(slot[-1])
    out=[]
    for m,f in frames.items():
        p=f'{V}/{m}/{sym}-5m-{m}.zip'; chk=open(p+'.CHECKSUM').read().split()[0]
        s=f.open_time.to_numpy('int64')//SL; v=f.volume.to_numpy(float)
        y,mo=map(int,m.split('-')); ms=int(np.datetime64(f'{m}-01').astype('datetime64[ms]').astype('int64'))//SL; me=ms+calendar.monthrange(y,mo)[1]*288-1
        if ts0 is None: a0=a1=None
        else: a0=max(ts0,ms); a1=min(ts1,me)
        if a0 is None or a1<a0: act=0; exp=0; gaps=0
        else:
            exp=a1-a0+1; sel=(s>=a0)&(s<=a1); act=int(sel.sum()); gaps=exp-act
        days=(s-ms)//288; cnt=np.bincount(days.astype(int),minlength=calendar.monthrange(y,mo)[1]); full=int((cnt==288).sum())
        # 1d check
        p1=f'{D1}/{m}/{sym}-1d-{m}.zip'; chk1=mis=misc=None; nd=None
        if os.path.exists(p1):
            d1=rd(p1); d1['day']=(d1.open_time//86400000); f2=f.assign(day=f.open_time//86400000)
            g=f2.groupby('day').agg(volume=('volume','sum'),quote_volume=('quote_volume','sum'),count=('count','sum')).reset_index()
            mm=d1.merge(g,on='day',how='outer',suffixes=('_1d','_5m'),indicator=True)
            both=mm[mm._merge=='both']; nd=len(d1)
            mis=int((~np.isclose(both.volume_1d,both.volume_5m,rtol=1e-7,atol=1e-9)|~np.isclose(both.quote_volume_1d,both.quote_volume_5m,rtol=1e-7,atol=1e-6)).sum())+int((mm._merge!='both').sum())
            misc=int((both.count_1d!=both.count_5m).sum())
        out.append(dict(data_version='v3_5m_vision_2026-01_11',source='vision',symbol=sym,month=m,file=os.path.basename(p),sha256_published=chk,rows=len(f),
            first_ts=int(f.open_time.min()),last_ts=int(f.open_time.max()),trading_start=None if ts0 is None else int(ts0*SL),trading_end=None if ts1 is None else int(ts1*SL),
            active_rows=act,active_expected=exp,active_gaps=gaps,full_days_288=full,vol_1d_days_checked=nd,vol_1d_days_mismatch=mis,count_1d_days_mismatch=misc))
    return out
if __name__=='__main__':
    syms=sorted({os.path.basename(f).split('-5m-')[0] for f in glob.glob(V+'/2026-*/*-5m-*.zip')})
    with Pool(3) as p: res=p.map(work,syms,chunksize=8)
    df=pd.DataFrame([r for x in res for r in x])
    H='<V3_REPO>/audits/'
    cmp=pd.read_csv(H+'vision_vs_raw_20261205_by_symbol_month_class.csv'); cmp['sym']=cmp.symbol.str.replace('_','')
    piv=cmp.pivot_table(index=['sym','month'],columns='class',values='n',aggfunc='sum',fill_value=0).reset_index()
    nonm=[c for c in piv.columns if c not in('sym','month','match','phantom_flat','no_vision_file')]
    piv['raw_nonmatch_candles']=piv[nonm].sum(axis=1); piv['raw_only_excluded']=piv.get('phantom_flat',0); piv['raw_present']=1
    df=df.merge(piv[['sym','month','raw_nonmatch_candles','raw_only_excluded','raw_present']],left_on=['symbol','month'],right_on=['sym','month'],how='left').drop(columns='sym')
    df['raw_present']=df.raw_present.fillna(0).astype(int); df['raw_nonmatch_candles']=df.raw_nonmatch_candles.fillna(-1).astype(int); df['raw_only_excluded']=df.raw_only_excluded.fillna(0).astype(int)
    ar=pd.read_csv(H+'vision_rest_arbiter_20261205.csv'); ar['symbol']=ar.symbol.str.replace('_','')
    rs=ar[ar.arbiter.isin(['vision_ok','all_equal'])].groupby(['symbol','month']).size().rename('rest_sample_verified').reset_index()
    df=df.merge(rs,on=['symbol','month'],how='left'); df['rest_sample_verified']=df.rest_sample_verified.fillna(0).astype(int)
    df['exceptions']=np.where(df.raw_only_excluded>0,'raw_only_candles_excluded:'+df.raw_only_excluded.astype(str),'')
    def lvl(r):
        if r.raw_only_excluded>0 or (pd.notna(r.vol_1d_days_mismatch) and (r.vol_1d_days_mismatch>0 or r.count_1d_days_mismatch>0)): return 'flagged'
        if r.raw_present==1 and r.raw_nonmatch_candles==0: return 'two_sources_exact'
        if r.active_gaps==0 and pd.notna(r.vol_1d_days_mismatch) and r.vol_1d_days_mismatch==0 and r.count_1d_days_mismatch==0: return 'internally_consistent'
        return 'single_source'
    df['verification_level']=df.apply(lvl,axis=1)
    df.to_csv('<V3_REPO>/data_contract/vision_symbol_month_contract_20261205.csv',index=False)
    L=[f'rows {len(df)} symbols {df.symbol.nunique()}']
    L.append(df.groupby(['month','verification_level']).size().unstack(fill_value=0).to_string())
    L.append('active_gaps>0 symbol-months: %d (candles missing inside trading period: %d)'%((df.active_gaps>0).sum(),df.active_gaps.sum()))
    L.append('1d volume mismatch symbol-months: %d ; 1d count mismatch: %d ; 1d missing file: %d'%((df.vol_1d_days_mismatch>0).sum(),(df.count_1d_days_mismatch>0).sum(),df.vol_1d_days_checked.isna().sum()))
    open('<V3_REPO>/data_contract/vision_symbol_month_contract_summary_20261205.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
