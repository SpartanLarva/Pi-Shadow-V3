"""EXP-0001 common loader (read-only). data_version v3_5m_vision_2026-01_11+raw_2026-12: closed months from Vision, symbol 'BTCUSDT'."""
import os, zipfile, glob
import numpy as np, pandas as pd
V='<DATA_ROOT>/vision_5m'
MONTHS=['2026-%02d'%m for m in range(1,12)]
COLS=['open','high','low','close','volume','quote_volume','count','taker_buy_volume','taker_buy_quote_volume']
def symbols():
    return sorted({os.path.basename(f).split('-5m-')[0] for f in glob.glob(V+'/2026-*/*-5m-*.zip')})
def load(sym, months):
    parts=[]
    for m in months:
        p=f'{V}/{m}/{sym}-5m-{m}.zip'
        if not os.path.exists(p): continue
        z=zipfile.ZipFile(p); d=pd.read_csv(z.open(z.namelist()[0]),usecols=['open_time']+COLS)
        parts.append(d)
    if not parts: return None
    d=pd.concat(parts).drop_duplicates('open_time').sort_values('open_time').reset_index(drop=True)
    d['source']='vision'; return d
