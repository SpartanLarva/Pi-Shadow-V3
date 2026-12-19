"""Freezes the A1.0 universe from BAR COUNTS ONLY (no prices/returns read). Rule (V2): >=3000 bars in file and >=2000 bars with date < 2026-04-10."""
import glob, pandas as pd
import pyarrow.feather as pf
D='<DATA_ROOT>/feature_store/'; TR_END=pd.Timestamp('2026-04-10',tz='UTC')
out=[]
for f in sorted(glob.glob(D+'*.feather')):
    s=f.split('/')[-1][:-8]
    t=pf.read_table(f,columns=['date']).column(0).to_pandas()
    di=pd.to_datetime(t,utc=True)
    if len(di)>=3000 and (di<TR_END).sum()>=2000: out.append(s)
open('protocols/A1_0_universe.txt','w').write('\n'.join(out)+'\n')
print(len(out),'symbols; BTC in list:', 'BTC_USDT' in out)
