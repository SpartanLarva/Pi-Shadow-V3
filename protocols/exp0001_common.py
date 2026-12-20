"""EXP-0001 common loader (read-only). data_version v3_5m_vision_2026-01_11+raw_2026-12: closed months from Vision, symbol 'BTCUSDT'.
V3-TERRITORY-006: symbol scope comes ONLY from the global observation-territory authority and every market-data read goes through data_contract/loader.py
(territory, holdout, registration and logging guards live there; this module adds none of its own and opens no data file)."""
import os, sys
import numpy as np, pandas as pd
_DC=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'data_contract')
if _DC not in sys.path: sys.path.insert(0,_DC)
import loader as _loader
import observation_territory as _ot
MONTHS=['2026-%02d'%m for m in range(1,12)]
COLS=['open','high','low','close','volume','quote_volume','count','taker_buy_volume','taker_buy_quote_volume']
def symbols():
    """All members of the global territory, sorted (ascending). Never derived from files on disk."""
    return sorted(_ot.get_observation_territory())
def load(sym, months, hypothesis_id=None):
    """Same result shape as before: columns open_time + COLS + source='vision', rows de-duplicated on open_time and sorted, index reset; None if no month file exists.
    Territory/holdout violations are denied (logged, SystemExit) by data_contract/loader.py before any data file is read.
    hypothesis_id is an optional pass-through to the central loader (needed only for guarded months >= 2026-08)."""
    d=_loader.load(sym,months,hypothesis_id)
    if d is None: return None
    d=d[['open_time']+COLS]
    dup=d[d.duplicated('open_time',keep=False)]
    if len(dup) and dup.drop_duplicates().open_time.duplicated().any():
        # the central loader sorts without a stable tie-break, so which of two CONFLICTING rows 'drop_duplicates keeps first' would pick is undefined: fail, never guess
        raise ValueError('exp0001_common.load(%s): conflicting duplicate open_time rows across the requested months'%sym)
    d=d.drop_duplicates('open_time').sort_values('open_time').reset_index(drop=True)
    d['source']='vision'; return d
