#!/usr/bin/env python3
"""Symbol classification for the V3 data contract (v1.1). Decided BEFORE any Lead-Lag analysis. READ-ONLY on market data.
underlying_class: crypto | tradfi | premarket | index.  family_v1 = crypto family used for the main V3 hypotheses (multiple-testing family).
Source of type: today's exchangeInfo snapshot; the 4 symbols absent from it (delisted) are classified MANUALLY by name (class_source=manual); ambiguous -> stays in crypto family.
Name-based exclusions (no data-based selection, no correlation with BTC): gold-pegged and USD-pegged assets."""
import pandas as pd, glob
U=pd.read_csv('<V3_REPO>/audits/universe_by_symbol_20261206.csv')
snap=sorted(glob.glob('<DATA_ROOT>/exchange_info/*/*.json.gz'))[-1]
EXCL={'PAXGUSDT':'gold-pegged asset','XAUTUSDT':'gold-pegged asset','USDCUSDT':'stablecoin'}
rows=[]
for r in U.itertuples():
    if r.contract_type=='not_in_today_exchangeInfo':
        cls,src,why='crypto','manual',''
    elif r.contract_type=='TRADIFI_PERPETUAL':
        cls=('premarket' if r.underlying_type=='PREMARKET' else 'tradfi'); src,why='exchangeInfo','TradFi/closed-market underlying (flat candles likely outside market hours; not 24/7 crypto)'
    elif r.underlying_type=='INDEX': cls,src,why='index','exchangeInfo','derived index product'
    elif r.underlying_type=='PREMARKET': cls,src,why='premarket','exchangeInfo','pre-market contract'
    else: cls,src,why='crypto','exchangeInfo',''
    fam=cls=='crypto'
    if r.symbol in EXCL: fam=False; why=EXCL[r.symbol]
    rows.append(dict(symbol=r.symbol,contract_type=r.contract_type,underlying_type=r.underlying_type if isinstance(r.underlying_type,str) else '',underlying_class=cls,class_source=src,family_v1=fam,exclusion_reason=why,status_today=r.status if isinstance(r.status,str) else '',exchangeinfo_snapshot=snap.split('/')[-1],classified_utc='2026-12-06'))
K=pd.DataFrame(rows); K.to_csv('symbol_classification_20261206.csv',index=False)
C=pd.read_csv('vision_symbol_month_contract_20261205.csv').merge(K[['symbol','contract_type','underlying_class','class_source','family_v1']],on='symbol',how='left')
C['data_contract_version']='v1.1'; C.to_csv('vision_symbol_month_contract_v1_1_20261206.csv',index=False)
print(K.underlying_class.value_counts().to_dict(),'family_v1',int(K.family_v1.sum()),'manual',K[K.class_source=='manual'].symbol.tolist(),'excluded by name',K[K.exclusion_reason.isin(EXCL.values())].symbol.tolist())
print('contract rows',len(C),'family rows',int(C.family_v1.sum()))
