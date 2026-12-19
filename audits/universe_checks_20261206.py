#!/usr/bin/env python3
"""Three READ-ONLY checks requested in the roundtable (2026-12-06). No returns, no events.
(1) 910 Vision symbols by quote asset / contract type / suffix / months present (contractType only from today's exchangeInfo; symbols absent there = delisted, type unknown).
(2) For symbols with trading_end before the end of November: flat zero tail >=288 candles (genuine stop per project rule) vs rows simply ending.
(3) trade_count profile, ONLY 2026-01..2026-07 candles, per symbol, inside trading period (holdout months not read)."""
import glob, gzip, json, os, re, sys, zipfile, numpy as np, pandas as pd
from multiprocessing import Pool
V='<DATA_ROOT>/vision_5m'; SL=300000
C=pd.read_csv('<V3_REPO>/data_contract/vision_symbol_month_contract_20261205.csv')
snap=sorted(glob.glob('<DATA_ROOT>/exchange_info/*/*.json.gz'))[-1]
EI={s['symbol']:s for s in json.loads(gzip.open(snap).read())['symbols']}
def rd(p): z=zipfile.ZipFile(p); return pd.read_csv(z.open(z.namelist()[0]))
def tail_class(sym):
    fs=sorted(glob.glob(f'{V}/2026-*/{sym}-5m-2026-*.zip')); d=pd.concat([rd(f) for f in fs]).sort_values('open_time')
    v=d.volume.to_numpy(float); k=len(v)
    while k>0 and v[k-1]==0: k-=1
    run=len(v)-k; last=int(d.open_time.iloc[-1])
    return sym,last,run
def prof(sym):
    out=[]; row=C[C.symbol==sym]
    ts0=row.trading_start.iloc[0]; ts1=row.trading_end.iloc[0]
    if pd.isna(ts0): return out
    for m in ['2026-0%d'%i for i in range(1,8)]:
        p=f'{V}/{m}/{sym}-5m-{m}.zip'
        if not os.path.exists(p): continue
        d=rd(p); d=d[(d.open_time>=ts0)&(d.open_time<=ts1)]
        if len(d)==0: continue
        tc=d['count'].to_numpy(float); v=d.volume.to_numpy(float); a=tc[v>0]
        out.append(dict(symbol=sym,month=m,candles=len(d),zero_volume_share=float((v==0).mean()),le2_trades_share=float((tc<=2).mean()),le5_trades_share=float((tc<=5).mean()),
            tc_p5=float(np.percentile(a,5)) if len(a) else np.nan,tc_p25=float(np.percentile(a,25)) if len(a) else np.nan,tc_p50=float(np.percentile(a,50)) if len(a) else np.nan,tc_p75=float(np.percentile(a,75)) if len(a) else np.nan))
    return out
if __name__=='__main__':
    syms=sorted(C.symbol.unique()); L=[]
    # (1)
    mon=C.groupby('symbol').month.agg(['count','min','max'])
    rows=[]
    for s in syms:
        e=EI.get(s); suf=bool(re.search(r'_\d{6}$',s))
        rows.append(dict(symbol=s,quote_asset='USDT' if s.endswith('USDT') else ('USDC' if s.endswith('USDC') else 'other'),has_date_suffix=suf,
            in_exchangeinfo_today=e is not None,contract_type=e['contractType'] if e else 'not_in_today_exchangeInfo',status=e['status'] if e else '',
            underlying_type=(e.get('underlyingType') if e else ''),months_in_vision=int(mon.loc[s,'count']),first_month=mon.loc[s,'min'],last_month=mon.loc[s,'max']))
    U=pd.DataFrame(rows); U.to_csv('universe_by_symbol_20261206.csv',index=False)
    L.append('(1) symbols %d'%len(U)); L.append(U.groupby(['quote_asset','has_date_suffix','contract_type']).size().to_string())
    L.append('status counts (today): '+str(U.status.value_counts().to_dict()))
    L.append('underlyingType: '+str(U.underlying_type.value_counts().to_dict()))
    L.append('months in vision: '+str(U.months_in_vision.describe().round(1).to_dict()))
    # (2)
    with Pool(3) as p: tl=p.map(tail_class,syms,chunksize=8)
    T=pd.DataFrame(tl,columns=['symbol','last_open_time','tail_zero_run'])
    T=T.merge(C.groupby('symbol').trading_end.first().reset_index(),on='symbol')
    end_nov=int(np.datetime64('2026-11-30T23:55').astype('datetime64[ms]').astype('int64'))
    T['last_row_is_end_of_november']=T.last_open_time>=end_nov
    T['class']=np.where(T.last_row_is_end_of_november&(T.tail_zero_run>=288),'flat_zero_tail_to_end_of_data',
        np.where(T.last_row_is_end_of_november,'trading_to_end_of_data',np.where(T.tail_zero_run>=288,'rows_end_early_after_flat_tail','rows_end_early_no_flat_tail')))
    T.to_csv('trading_end_classification_20261206.csv',index=False)
    L.append('\n(2) trading_end classification:'); L.append(T['class'].value_counts().to_string())
    e=T[T['class'].str.startswith('rows_end_early')]
    L.append('rows end before 2026-11-30 23:55: %d symbols; of them in today exchangeInfo: %d (status %s)'%(len(e),e.symbol.isin(EI).sum(),pd.Series([EI[s]['status'] for s in e.symbol if s in EI]).value_counts().to_dict()))
    # (3)
    with Pool(3) as p: pr=p.map(prof,syms,chunksize=8)
    P=pd.DataFrame([r for x in pr for r in x]); P.to_csv('trade_count_profile_jan_jul_by_symbol_month_20261206.csv',index=False)
    S=P.groupby('symbol').agg(candles=('candles','sum'),zero_vol=('zero_volume_share','mean'),le2=('le2_trades_share','mean'),le5=('le5_trades_share','mean'),p5=('tc_p5','median'),p25=('tc_p25','median'),p50=('tc_p50','median'),p75=('tc_p75','median'))
    L.append('\n(3) Jan-Jul only, inside trading period; symbols %d. Distribution ACROSS symbols (p10/p25/p50/p75/p90):'%len(S))
    for c in ['zero_vol','le2','le5','p50']: L.append('  %-8s %s'%(c,np.round(S[c].quantile([.1,.25,.5,.75,.9]).values,4)))
    L.append('symbols with zero-volume share >10%%: %d, >25%%: %d; with <=2-trade share >10%%: %d, >25%%: %d; median trade_count <50: %d, <200: %d'%((S.zero_vol>.1).sum(),(S.zero_vol>.25).sum(),(S.le2>.1).sum(),(S.le2>.25).sum(),(S.p50<50).sum(),(S.p50<200).sum()))
    open('universe_checks_result_20261206.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
