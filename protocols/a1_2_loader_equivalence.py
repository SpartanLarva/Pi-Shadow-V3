"""Equivalence test: optimized load_quotes (a1_2_measure) vs the reference (original) loader. Fails loudly on any difference."""
import glob,os,sys,time,resource,numpy as np,pandas as pd
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import a1_2_measure as M
def reference(t_from,t_to):
    fs=[]
    for d in sorted(glob.glob(M.QD+'20*/20*')):
        day=pd.Timestamp(os.path.basename(d),tz='UTC')
        if t_from.normalize()<=day<=t_to: fs+=glob.glob(d+'/*.parquet')
    parts=[pd.read_parquet(f,columns=['timestamp','symbol','spr_bps_med','bid_usd_med','ask_usd_med']) for f in sorted(fs)]
    Q=pd.concat(parts,ignore_index=True); Q['ts']=pd.to_datetime(Q.timestamp,utc=True).dt.tz_localize(None).astype('datetime64[ns]')
    Q['spr']=Q.spr_bps_med; Q['top']=Q[['bid_usd_med','ask_usd_med']].min(axis=1)
    alive=Q.groupby('ts').symbol.nunique(); alive_ts=alive[alive>=M.ALIVE_MIN].index.values
    return {s:g[['ts','spr','top']].sort_values('ts').reset_index(drop=True) for s,g in Q.groupby('symbol')}, alive_ts
if __name__=='__main__':
    a,b=pd.Timestamp(sys.argv[1],tz='UTC'),pd.Timestamp(sys.argv[2],tz='UTC')
    t=time.time(); R,ra=reference(a,b); tr=time.time()-t
    t=time.time(); N,na=M.load_quotes(a,b); tn=time.time()-t
    assert set(R)==set(N),'symbol sets differ'; assert np.array_equal(ra,na),'alive differs'
    for s in R: pd.testing.assert_frame_equal(R[s],N[s],check_exact=True)
    print(f'EQUIVALENT: {len(R)} symbols, {sum(len(x) for x in R.values())} rows, alive {len(ra)} | reference {tr:.1f}s | optimized {tn:.1f}s')
