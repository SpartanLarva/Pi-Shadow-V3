"""V3 Vision 5m loader with holdout GUARD (hard exit). Months >= GUARD_FROM (2026-08) -- including December/raw -- can be read only with the id of a
hypothesis that is registered (registry/hypotheses.jsonl), whose file still has the registered sha256, and whose allowed_months cover the request.
Every call (allowed or denied) is appended to registry/access_log.jsonl. Months before GUARD_FROM are logged but need no id.
Registry dir can be overridden with env PISHADOW_REGISTRY_DIR (tests)."""
import hashlib, json, os, sys, time, zipfile, getpass
import pandas as pd
GUARD_FROM='2026-08'; V='<DATA_ROOT>/vision_5m'; VF='<DATA_ROOT>/vision_funding'; VP='<DATA_ROOT>/vision_premium'
REG=os.environ.get('PISHADOW_REGISTRY_DIR','<V3_REPO>/registry')
COLS=['open_time','open','high','low','close','volume','quote_volume','count','taker_buy_volume','taker_buy_quote_volume']
def _log(rec):
    sc=sys.argv[0] if sys.argv and os.path.isfile(sys.argv[0]) else ''
    rec.update(ts=time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),user=getpass.getuser(),argv=' '.join(sys.argv)[:200],script_sha256=hashlib.sha256(open(sc,'rb').read()).hexdigest() if sc else '')
    with open(os.path.join(REG,'access_log.jsonl'),'a') as f: f.write(json.dumps(rec,ensure_ascii=False)+'\n')
def _deny(rec,why):
    rec.update(allowed=False,reason=why); _log(rec); sys.exit('LOADER GUARD: '+why)
def _check(hid,months,rec):
    guarded=[m for m in months if m>=GUARD_FROM]
    if not guarded: return
    if not hid: _deny(rec,'months %s are holdout/guarded: a registered hypothesis_id is required'%guarded)
    p=os.path.join(REG,'hypotheses.jsonl')
    ent=[json.loads(l) for l in open(p)] if os.path.exists(p) else []
    e=[x for x in ent if x['id']==hid]
    if not e: _deny(rec,'hypothesis_id %r is not registered'%hid)
    e=e[-1]
    if not os.path.exists(e['file']) or hashlib.sha256(open(e['file'],'rb').read()).hexdigest()!=e['sha256']:
        _deny(rec,'hypothesis file changed or missing since registration (sha256 mismatch)')
    bad=[m for m in guarded if m not in e['allowed_months']]
    if bad: _deny(rec,'months %s are not in allowed_months of %s'%(bad,hid))
def load(symbol,months,hypothesis_id=None):
    rec=dict(symbol=symbol,months=list(months),hypothesis_id=hypothesis_id); _check(hypothesis_id,months,rec)
    parts=[]
    for m in months:
        p=f'{V}/{m}/{symbol}-5m-{m}.zip'
        if os.path.exists(p): z=zipfile.ZipFile(p); parts.append(pd.read_csv(z.open(z.namelist()[0]),usecols=COLS))
    rec.update(allowed=True,rows=int(sum(len(x) for x in parts))); _log(rec)
    return pd.concat(parts).sort_values('open_time').reset_index(drop=True) if parts else None

def load_funding(symbol,months,hypothesis_id=None):
    """Vision monthly fundingRate files with the SAME holdout guard as load() (data-contract v1.2). Returns DataFrame(calc_time,funding_interval_hours,last_funding_rate) or None.
    Direct reads of %s/<month>/ bypass the guard and are not allowed in V3 code (download scripts must call check_funding_months)."""%VF
    rec=dict(kind='funding',symbol=symbol,months=list(months),hypothesis_id=hypothesis_id); _check(hypothesis_id,months,rec)
    parts=[]
    for m in months:
        p=f'{VF}/{m}/{symbol}-fundingRate-{m}.zip'
        if os.path.exists(p): parts.append(pd.read_csv(p))
    rec.update(allowed=True,rows=int(sum(len(x) for x in parts))); _log(rec)
    return pd.concat(parts).sort_values('calc_time').drop_duplicates('calc_time').reset_index(drop=True) if parts else None
def check_funding_months(months,hypothesis_id=None,what='funding download'):
    """Guard for funding file downloads/listing/statistics: call before touching any month >= GUARD_FROM."""
    rec=dict(kind='funding_files',what=what,months=list(months),hypothesis_id=hypothesis_id); _check(hypothesis_id,months,rec); rec.update(allowed=True); _log(rec)

def load_premium(symbol,months,hypothesis_id=None):
    """Vision premiumIndexKlines 5m with the SAME holdout guard (data-contract v1.3). Returns DataFrame(open_time,open,high,low,close,...) or None.
    Direct reads of %s/<month>/ bypass the guard and are not allowed in V3 code (download scripts must call check_premium_months)."""%VP
    rec=dict(kind='premium',symbol=symbol,months=list(months),hypothesis_id=hypothesis_id); _check(hypothesis_id,months,rec)
    parts=[]
    for m in months:
        p=f'{VP}/{m}/{symbol}-5m-{m}.zip'
        if os.path.exists(p): z=zipfile.ZipFile(p); parts.append(pd.read_csv(z.open(z.namelist()[0]),usecols=['open_time','open','high','low','close']))
    rec.update(allowed=True,rows=int(sum(len(x) for x in parts))); _log(rec)
    return pd.concat(parts).sort_values('open_time').drop_duplicates('open_time').reset_index(drop=True) if parts else None
def check_premium_months(months,hypothesis_id=None,what='premium download'):
    """Guard for premiumIndexKlines downloads/listing/statistics: call before touching any month >= GUARD_FROM."""
    rec=dict(kind='premium_files',what=what,months=list(months),hypothesis_id=hypothesis_id); _check(hypothesis_id,months,rec); rec.update(allowed=True); _log(rec)

# ---- data-contract v1.4: raw/quotes_1m (prospective top-of-book 1m feed, from 2026-11-11) -----------------------------------------------------------
QUOTES='<DATA_ROOT>/raw/quotes_1m'; QUOTES_HOLDOUT_FROM='2026-12-05'; QUOTES_RESERVE_FROM='2026-10-01'
def _qcheck(days,purpose,rec):
    if not purpose or not str(purpose).strip(): _deny(rec,'quotes need a non-empty purpose (descriptive / execution friction / other) -- logged with every read')
    hold=[d for d in days if d>=QUOTES_HOLDOUT_FROM]
    if hold: _deny(rec,'quote days %s are >= %s (holdout): never readable through this loader; opening needs Emo\'s explicit manual decision and a code change'%(hold[:3],QUOTES_HOLDOUT_FROM))
def check_quotes_days(days,purpose=None,what='quotes listing'):
    """Guard for any listing/statistics on quote folders."""
    days=sorted(days); rec=dict(kind='quotes_files',what=what,days=[days[0],days[-1]] if days else [],n_days=len(days),purpose=purpose)
    _qcheck(days,purpose,rec); rec.update(allowed=True,reserve_overlap=any(d>=QUOTES_RESERVE_FROM for d in days)); _log(rec)
def load_quotes(days,symbols=None,purpose=None,columns=None):
    """Quote files for the given UTC days ('YYYY-MM-DD'). Days >= %s are always denied. Every call is logged to registry/access_log.jsonl with its purpose and
    flag reserve_overlap (days >= %s overlap the Oct-Nov reserve). Quote mid prices carry direction: a purpose that reads price direction must not be 'descriptive'.
    Direct reads of %s bypass the guard and are not allowed in V3 code."""%(QUOTES_HOLDOUT_FROM,QUOTES_RESERVE_FROM,QUOTES)
    import glob
    days=sorted(days); rec=dict(kind='quotes',days=[days[0],days[-1]] if days else [],n_days=len(days),symbols=('all' if symbols is None else len(symbols)),purpose=purpose)
    _qcheck(days,purpose,rec)
    parts=[]
    for d in days:
        for f in sorted(glob.glob(f'{QUOTES}/{d[:7]}/{d}/*.parquet')):
            x=pd.read_parquet(f,columns=columns)
            if symbols is not None: x=x[x.symbol.isin(symbols)]
            parts.append(x)
    rec.update(allowed=True,reserve_overlap=any(d>=QUOTES_RESERVE_FROM for d in days),rows=int(sum(len(x) for x in parts))); _log(rec)
    return pd.concat(parts,ignore_index=True) if parts else None
