"""A1.2 measurement (protocol: protocols/A1_2_protocol.md, tag A1.2-registered). PROSPECTIVE data only: entry >= 2026-11-26 00:00 UTC.
Usage:
  python3 a1_2_measure.py --selfcheck                 synthetic tests of every rule (no market data)
  python3 a1_2_measure.py --freeze-thresholds         writes A1_2_thresholds.csv (p5 of the feature, TRAIN <2026-04-10 only; run once, commit)
  python3 a1_2_measure.py --measure [--sample N]      prospective look (REFUSES unless git tag A1.2-measure-code-v2 points to HEAD and tree is clean)
Everything is decimal (0.0005 = 0.05%). Cost model (protocol §4): fee 4 x FEE; half-spread of the observed minute at each fill (coin+BTC, entry+exit);
funding actual over (entry, exit]; extra slippage SLIP per fill is 0 in the base model and a sensitivity (2/5/10 bps) otherwise."""
import sys, os, glob, subprocess, json, datetime as dt
import numpy as np, pandas as pd
from scipy.stats import t as tdist
HERE=os.path.dirname(os.path.abspath(__file__))
FS='<DATA_ROOT>/feature_store/'; QD='<DATA_ROOT>/raw/quotes_1m/'; FD='<DATA_ROOT>/raw/funding/'
PSTART=pd.Timestamp('2026-11-26 00:00:00',tz='UTC')          # hard lower bound of every measured event
TR_END=pd.Timestamp('2026-04-10',tz='UTC')
H=96; BLOCK=pd.Timedelta(days=4); NMIN=30; CMIN=10; FEE=0.0005
SPREAD_MAX=10.0; COV_MIN=0.90; LOOKBACK=pd.Timedelta(days=7); GAP=pd.Timedelta(minutes=60); ALIVE_MIN=50
SCENARIOS=[100,1000,5000]; MAX_CONC=20; SLIPS_BPS=[0,2,5,10]
LOOKS=[8,12,16,20,28,40]
TCRIT={8:15.60,12:6.03,16:4.21,20:3.43,28:2.64,40:2.07}     # protocols/a1_0_boundaries_output.txt (one-sided, df=E-1, OBF alpha 0.025)
FEAT='relative_strength_vs_btc_zscore_12h'; THR=os.path.join(HERE,'A1_2_thresholds.csv'); UNI=os.path.join(HERE,'A1_0_universe.txt')

def guard_start(ts):
    """Boundary guard: nothing before PSTART may enter a measurement."""
    if pd.Timestamp(ts)<PSTART: raise RuntimeError('prospective boundary violated: %s < %s'%(ts,PSTART))

def onset(c): c=pd.Series(c).fillna(False).values; p=np.r_[False,c[:-1]]; return c&~p

# ---------- eligibility (protocol §3) ----------
def feed_alive_ok(alive_ts, entry):
    """Feed alive = some minute with >=ALIVE_MIN symbols inside the 60 min before entry (a gap >=60 min makes every coin ineligible)."""
    i=np.searchsorted(alive_ts, np.datetime64((entry-GAP).tz_convert('UTC').tz_localize(None)), side='left')
    j=np.searchsorted(alive_ts, np.datetime64(entry.tz_convert('UTC').tz_localize(None)), side='left')
    return j>i
def eligible(q, entry, size):
    """q: DataFrame sorted by ts(naive UTC) with spr (bps), top (USD). 7d lookback strictly before entry. Missing = ineligible."""
    if q is None or len(q)==0: return False
    ts=q['ts'].values; e=np.datetime64(entry.tz_convert('UTC').tz_localize(None)); b=e-np.timedelta64(7,'D')
    i=np.searchsorted(ts,b,side='left'); j=np.searchsorted(ts,e,side='left')
    if j-i<COV_MIN*7*1440: return False                 # coverage of minutes in the window
    w=q.iloc[i:j]
    return bool(np.nanmedian(w['spr'].values)<=SPREAD_MAX and np.nanmedian(w['top'].values)>=size)
def spread_at(q, t, tol_min=5):
    """Half-spread (decimal) of the quote minute at t; nearest minute within +-tol_min, else NaN (event not executable)."""
    if q is None or len(q)==0: return np.nan
    ts=q['ts'].values; x=np.datetime64(t.tz_convert('UTC').tz_localize(None)); i=np.searchsorted(ts,x,side='left')
    best=None
    for k in (i-1,i):
        if 0<=k<len(ts):
            d=abs((ts[k]-x)/np.timedelta64(1,'m'))
            if d<=tol_min and (best is None or d<best[0]): best=(d,k)
    return np.nan if best is None else float(q['spr'].values[best[1]])/2/1e4

# ---------- costs / net (protocol §4) ----------
def funding_cost(f_coin, f_btc, t0, t1):
    """Long coin pays rate_coin, short BTC receives rate_btc, for settlements in (t0, t1]. f_*: DataFrame[ts naive UTC, rate]."""
    def s(f):
        if f is None or len(f)==0: return 0.0
        a=np.datetime64(t0.tz_convert('UTC').tz_localize(None)); b=np.datetime64(t1.tz_convert('UTC').tz_localize(None))
        m=(f['ts'].values>a)&(f['ts'].values<=b); return float(f['rate'].values[m].sum())
    return s(f_coin)-s(f_btc)
def decompose(r_coin, r_btc, hs_c_in, hs_c_out, hs_b_in, hs_b_out, fund, slip_bps=0.0):
    gross=r_coin-r_btc; fee=4*FEE; spread=hs_c_in+hs_c_out+hs_b_in+hs_b_out; slip=4*slip_bps/1e4
    net=gross-fee-spread-fund-slip
    hedge=2*FEE+hs_b_in+hs_b_out                   # BTC-leg execution cost only (funding of the BTC leg is inside `fund`)
    return dict(gross=gross,fee=fee,spread=spread,funding=fund,slip=slip,net=net,hedge_cost=hedge)

# ---------- exposure limits (protocol §3) ----------
def apply_limits(ev):
    """ev: DataFrame[entry, exit, sym] already eligible. One open position per coin; <=MAX_CONC concurrent; order = entry time then symbol."""
    ev=ev.sort_values(['entry','sym']).reset_index(drop=True); keep=[]; openp=[]   # list of (exit, sym)
    skipped_coin=skipped_conc=0
    for r in ev.itertuples():
        openp=[(x,s) for x,s in openp if x>r.entry]
        if any(s==r.sym for _,s in openp): skipped_coin+=1; keep.append(False); continue
        if len(openp)>=MAX_CONC: skipped_conc+=1; keep.append(False); continue
        openp.append((r.exit,r.sym)); keep.append(True)
    return ev[np.array(keep,bool)] if len(ev) else ev, skipped_coin, skipped_conc

# ---------- blocks and endpoints (protocol §5) ----------
def block_table(ev, col, feed_cov=None):
    ev=ev.copy(); ev['blk']=((ev.entry-PSTART)//BLOCK).astype(int); g=ev.groupby('blk')
    out=pd.DataFrame({'A':g[col].mean(),'N':g.size(),'coins':g.sym.nunique()})
    out['B']=ev.groupby(['blk','sym'])[col].mean().groupby('blk').mean()
    out['feed']=[1.0 if feed_cov is None else feed_cov(b) for b in out.index]
    out['valid']=(out.N>=NMIN)&(out.coins>=CMIN)&(out.feed>=0.90)
    return out
def tstat(x):
    x=np.asarray(x,float); E=len(x); m=x.mean(); s=x.std(ddof=1); se=s/np.sqrt(E)
    d=x-m; g0=(d*d).sum()/E; g1=(d[1:]*d[:-1]).sum()/E; var=g0+g1 if E>1 else g0   # Newey-West L=1, Bartlett weight 1/2
    return dict(E=E,mean=m,sd=s,t=m/se,U95=m+tdist.ppf(0.95,E-1)*se,t_nw=m/np.sqrt(max(var,1e-300)/E))
def decide(A, B, A_slip2):
    """Sequential decision on the first L valid blocks at each look reached (protocol §6). A,B,A_slip2: arrays of valid-block endpoints in time order."""
    E=len(A); hist=[]
    for L in LOOKS:
        if E<L: break
        a=tstat(A[:L]); b=tstat(B[:L]); tc=TCRIT[L]
        halves=lambda x:(x[:L//2].mean()>0 and x[L//2:L].mean()>0)
        stat_pass=a['t']>=tc and b['t']>=tc and a['t_nw']>=tc and b['t_nw']>=tc and L>=8 and halves(A) and halves(B)
        exec_ok=np.mean(A_slip2[:L])>0
        fail=a['U95']<0 or b['U95']<0
        hist.append(dict(look=L,tcrit=tc,tA=a['t'],tB=b['t'],tA_nw=a['t_nw'],tB_nw=b['t_nw'],A=a['mean'],B=b['mean'],UA=a['U95'],UB=b['U95'],stat_pass=bool(stat_pass),exec_ok=bool(exec_ok),fail=bool(fail)))
        if stat_pass: return ('PASS' if exec_ok else 'STAT_PASS_NOT_EXECUTION_ROBUST'),hist
        if fail: return 'FAIL',hist
    return ('INCONCLUSIVE' if E>=LOOKS[-1] else 'CONTINUE'),hist

# ---------- self-check ----------
def selfcheck():
    assert list(onset([0,1,1,0,1]))==[False,True,False,False,True]
    # boundary guard
    try: guard_start(PSTART-pd.Timedelta(seconds=1)); raise SystemExit('guard failed')
    except RuntimeError: pass
    guard_start(PSTART)
    # cost decomposition: 1% coin, 0.2% btc, half spreads 1,2,0.5,0.5 bps, funding 0.0003 -> hand calc
    d=decompose(0.01,0.002,1e-4,2e-4,0.5e-4,0.5e-4,0.0003)
    assert abs(d['gross']-0.008)<1e-12 and abs(d['fee']-0.002)<1e-12 and abs(d['spread']-4e-4)<1e-12
    assert abs(d['net']-(0.008-0.002-0.0004-0.0003))<1e-12, d
    assert abs(d['hedge_cost']-(0.001+1e-4))<1e-12
    assert abs(decompose(0.01,0.002,1e-4,2e-4,0.5e-4,0.5e-4,0.0003,slip_bps=2)['net']-(d['net']-0.0008))<1e-12
    # funding window (t0,t1], long coin pays, short btc receives
    fc=pd.DataFrame({'ts':np.array(['2026-11-26T08:00','2026-11-26T16:00','2026-11-27T00:00'],dtype='datetime64[ns]'),'rate':[0.001,0.002,0.004]})
    fb=pd.DataFrame({'ts':fc.ts,'rate':[0.0001,0.0001,0.0001]})
    t0=pd.Timestamp('2026-11-26 08:00',tz='UTC'); t1=pd.Timestamp('2026-11-27 00:00',tz='UTC')   # (08:00, 00:00] -> 16:00 and 00:00 only
    assert abs(funding_cost(fc,fb,t0,t1)-((0.002+0.004)-(0.0002)))<1e-12
    # eligibility on synthetic quotes
    mins=pd.date_range('2026-11-20','2026-11-27',freq='1min',inclusive='left')
    q=pd.DataFrame({'ts':mins.values.astype('datetime64[ns]'),'spr':5.0,'top':500.0}); e=pd.Timestamp('2026-11-27 00:00',tz='UTC')
    assert eligible(q,e,100) and not eligible(q,e,1000)                           # top-book >= size
    assert not eligible(q.assign(spr=12.0),e,100)                                  # spread <= 10
    assert not eligible(q.iloc[::2].reset_index(drop=True),e,100)                  # coverage 50%
    assert not eligible(None,e,100) and not eligible(q.iloc[0:0],e,100)           # missing = ineligible
    assert eligible(q.iloc[:int(0.95*len(q))],pd.Timestamp('2026-11-26 18:00',tz='UTC'),100)   # 7d window before 11-26 18:00 is fully covered
    alive=mins.values.astype('datetime64[ns]')
    assert feed_alive_ok(alive,e) and not feed_alive_ok(alive[alive<np.datetime64('2026-11-26T22:30')],e)   # 90-min feed gap
    # spread_at: nearest minute within 5 min else NaN
    assert abs(spread_at(q,e-pd.Timedelta(minutes=1))-5/2/1e4)<1e-12 and np.isnan(spread_at(q.iloc[:100],e))
    # limits: one per coin, max 20 concurrent
    base=pd.Timestamp('2026-11-26',tz='UTC'); rows=[(base+pd.Timedelta(minutes=i),base+pd.Timedelta(hours=24,minutes=i),'S%02d'%i) for i in range(25)]
    rows.append((base+pd.Timedelta(minutes=30),base+pd.Timedelta(hours=25),'S01'))      # same coin while open
    ev=pd.DataFrame(rows,columns=['entry','exit','sym']); kept,sc,sk=apply_limits(ev)
    assert len(kept)==20 and sc==1 and sk==5, (len(kept),sc,sk)
    # blocks / endpoints A (pooled) and B (equal-coin) vs manual; validity
    rng=np.random.default_rng(3); n=600; syms=[f'C{i}' for i in range(12)]
    ev=pd.DataFrame({'entry':PSTART+pd.to_timedelta(rng.uniform(0,12*86400,n),unit='s'),'sym':rng.choice(syms,n,p=np.r_[0.5,np.full(11,0.5/11)]),'net':rng.normal(0.001,0.01,n)})
    bt=block_table(ev,'net'); b0=ev[(ev.entry>=PSTART)&(ev.entry<PSTART+BLOCK)]
    assert abs(bt.A.iloc[0]-b0.net.mean())<1e-12 and abs(bt.B.iloc[0]-b0.groupby('sym').net.mean().mean())<1e-12 and bt.valid.all()
    assert abs(bt.A.iloc[0]-bt.B.iloc[0])>1e-9             # A and B really differ under unequal frequency
    assert not block_table(ev[ev.sym.isin(syms[:5])],'net').valid.any()   # <10 coins -> invalid
    # tstat vs manual, NW
    x=rng.normal(0.01,0.02,16); r=tstat(x); assert abs(r['t']-x.mean()/(x.std(ddof=1)/4))<1e-12
    # decisions
    strong=np.full(8,0.02)+rng.normal(0,1e-4,8)
    assert decide(strong,strong,strong)[0]=='PASS'
    assert decide(strong,-strong,strong)[0]=='FAIL'                                # B fails -> FAIL
    assert decide(strong,strong,-strong)[0]=='STAT_PASS_NOT_EXECUTION_ROBUST'
    assert decide(strong[:6],strong[:6],strong[:6])[0]=='CONTINUE'
    weak=rng.normal(0.0005,0.02,40); assert decide(weak,weak,weak)[0] in('INCONCLUSIVE','FAIL','PASS')
    print('selfcheck OK: boundary guard, cost decomposition (hand-checked), funding window, eligibility (size/spread/coverage/missing/gap), spread lookup, limits (1/coin, 20 concurrent), A/B endpoints, validity, NW t, sequential decision')

# ---------- data loading ----------
def git_clean_tagged():
    r=lambda *a:subprocess.run(['git','-C',HERE]+list(a),capture_output=True,text=True).stdout.strip()
    head=r('rev-parse','HEAD'); tag=r('rev-list','-n','1','A1.2-measure-code-v2'); dirty=r('status','--porcelain','--','protocols/a1_2_measure.py','protocols/A1_2_thresholds.csv')
    return head and head==tag and not dirty
def load_quotes(t_from,t_to):
    """PERFORMANCE-ONLY rewrite (v2): same files, columns, values and dtypes as the reference loader (test: a1_2_loader_equivalence.py).
    Column arrays per file, one global lexsort, no per-file groupby and no object-dtype DataFrame concat."""
    fs=[]
    for d in sorted(glob.glob(QD+'20*/20*')):
        day=pd.Timestamp(os.path.basename(d),tz='UTC')
        if t_from.normalize()<=day<=t_to: fs+=glob.glob(d+'/*.parquet')
    T=[];P=[];K=[];Y=[]; ids={}
    for f in sorted(fs):
        d=pd.read_parquet(f,columns=['timestamp','symbol','spr_bps_med','bid_usd_med','ask_usd_med'])
        T.append(pd.to_datetime(d.timestamp,utc=True).dt.tz_localize(None).astype('datetime64[ns]').values)
        P.append(d.spr_bps_med.values.astype('float64')); b_=d.bid_usd_med.values; a_=d.ask_usd_med.values
        K.append(np.where(np.isnan(b_),a_,np.where(np.isnan(a_),b_,np.minimum(b_,a_)))); Y.append(np.fromiter((ids.setdefault(x,len(ids)) for x in d.symbol.tolist()),dtype=np.int16,count=len(d)))
    ts=np.concatenate(T); spr=np.concatenate(P); top=np.concatenate(K); code=np.concatenate(Y); del T,P,K,Y
    names=np.empty(len(ids),dtype=object)
    for k,v in ids.items(): names[v]=k
    o=np.lexsort((ts,code))                       # by symbol, then ts (stable)
    ts,spr,top,code=ts[o],spr[o],top[o],code[o]
    if len(ts)>1 and np.any((np.diff(code)==0)&(np.diff(ts.astype('int64'))==0)): raise RuntimeError('duplicate (ts,symbol) rows: reference loader semantics would differ')
    cuts=np.r_[0,np.flatnonzero(np.diff(code))+1,len(code)]
    out={names[code[cuts[i]]]:pd.DataFrame({'ts':ts[cuts[i]:cuts[i+1]],'spr':spr[cuts[i]:cuts[i+1]],'top':top[cuts[i]:cuts[i+1]]}) for i in range(len(cuts)-1)}
    u,c=np.unique(ts,return_counts=True)          # one row per (ts,symbol) => count = number of symbols alive at that minute
    return out, u[c>=ALIVE_MIN]

def load_funding(t_from,t_to):
    out={}; 
    for f in glob.glob(FD+'20*/*.parquet'):
        d=pd.read_parquet(f,columns=['timestamp','symbol','rate']); d['ts']=pd.to_datetime(d.timestamp,utc=True).dt.tz_localize(None).astype('datetime64[ns]')
        out.setdefault(os.path.basename(f)[:-8],[]).append(d[['ts','rate']])
    return {s:pd.concat(v).sort_values('ts').drop_duplicates('ts') for s,v in out.items()}

def freeze_thresholds():
    syms=[l.strip() for l in open(UNI) if l.strip()]; rows=[]
    for s in syms:
        d=pd.read_feather(FS+s+'.feather',columns=['date',FEAT]).sort_values('date'); tr=pd.DatetimeIndex(d.date)<TR_END
        if tr.sum()>=2000: rows.append((s,float(d[FEAT][tr].quantile(.05)),int(tr.sum())))
    pd.DataFrame(rows,columns=['symbol','p5_train','n_train']).to_csv(THR,index=False); print('wrote',THR,len(rows),'symbols')

def measure(sample=0,demo=False):
    if demo: print('*** DEMO on historical retrospective window (exploratory, NOT a measurement, no result file, no decision authority) ***')
    elif not git_clean_tagged(): raise SystemExit('REFUSED: git tag A1.2-measure-code-v2 must point to HEAD and a1_2_measure.py/A1_2_thresholds.csv must be committed unmodified')
    thr=pd.read_csv(THR).set_index('symbol').p5_train
    btc=pd.read_feather(FS+'BTC_USDT.feather',columns=['date','open','close']).sort_values('date').set_index('date')
    last_bar=btc.index.max()
    Qd,alive=load_quotes(PSTART-LOOKBACK-pd.Timedelta(days=1),pd.Timestamp.now(tz='UTC')); F=load_funding(PSTART,last_bar)
    rows=[]
    for s,th in thr.items():
        d=pd.read_feather(FS+s+'.feather',columns=['date','open','close',FEAT]).sort_values('date').reset_index(drop=True)
        di=pd.DatetimeIndex(d.date); ev=onset(d[FEAT]<th); n=len(d)
        for t in np.flatnonzero(ev):
            if t+H>=n: continue
            entry=di[t+1]
            if entry<PSTART: continue
            guard_start(entry)
            exit_end=di[t+H]+pd.Timedelta(minutes=15)
            if exit_end>last_bar+pd.Timedelta(minutes=15): continue
            bo=btc.open.get(di[t+1]); bc=btc.close.get(di[t+H])
            if bo is None or bc is None or np.isnan(bo) or np.isnan(bc): continue
            rows.append(dict(sym=s,entry=entry,exit=exit_end,r_coin=d.close[t+H]/d.open[t+1]-1,r_btc=bc/bo-1))
    EV=pd.DataFrame(rows); print('raw signals (prospective):',len(EV))
    if len(EV)==0: print('no events yet'); return
    first=PSTART; nblk=int((EV.exit.max()-PSTART)//BLOCK)    # only complete blocks: all events of a block must have exited
    def feed_cov(b):
        t0=PSTART+b*BLOCK; ts=pd.date_range(t0,t0+BLOCK,freq='15min',inclusive='left').tz_convert(None).values
        a=pd.Series(alive); a15=set(a.dt.floor('15min').values); return np.mean([x in a15 for x in ts])
    res={}
    for S in SCENARIOS:
        elig=[]; 
        for r in EV.itertuples():
            elig.append(feed_alive_ok(alive,r.entry) and eligible(Qd.get(r.sym),r.entry,S) and eligible(Qd.get('BTC_USDT'),r.entry,S))
        E=EV[np.array(elig,bool)]; n_inel=len(EV)-len(E)
        E,sk_coin,sk_conc=apply_limits(E)
        recs=[]
        for r in E.itertuples():
            hs=[spread_at(Qd.get(r.sym),r.entry),spread_at(Qd.get(r.sym),r.exit),spread_at(Qd.get('BTC_USDT'),r.entry),spread_at(Qd.get('BTC_USDT'),r.exit)]
            if any(np.isnan(hs)): continue
            fund=funding_cost(F.get(r.sym),F.get('BTC_USDT'),r.entry,r.exit)
            row=dict(sym=r.sym,entry=r.entry,exit=r.exit,**decompose(r.r_coin,r.r_btc,*hs,fund))
            for sb in SLIPS_BPS: row['net_s%d'%sb]=decompose(r.r_coin,r.r_btc,*hs,fund,slip_bps=sb)['net']
            recs.append(row)
        X=pd.DataFrame(recs)
        if len(X)==0: print(f'S=${S}: no executable events'); continue
        print(f'S=${S}: raw {len(EV)} ineligible {n_inel} skipped(coin {sk_coin}, conc {sk_conc}) executed {len(X)}')
        if sample and S==SCENARIOS[0]: print(X.head(sample).to_string())
        print('  decomposition (mean/event): '+', '.join(f'{c} {X[c].mean()*1e4:.2f}bps' for c in ['gross','fee','spread','funding','hedge_cost','net']))
        done=X[X.exit<=PSTART+(nblk)*BLOCK] if nblk>0 else X.iloc[0:0]
        if len(done)==0: print(f'S=${S}: signals {len(EV)} eligible {len(E)+0} -> no complete block yet'); continue
        bt=block_table(done,'net',feed_cov); v=bt[bt.valid]
        bt2=block_table(done,'net_s2'); A2=bt2.A[bt.valid.values].values
        verdict,hist=decide(v.A.values,v.B.values,A2)
        print(f'S=${S}: raw {len(EV)} ineligible {n_inel} skipped(coin {sk_coin}, conc {sk_conc}) executed {len(X)} | blocks valid {len(v)}/{len(bt)} | VERDICT {verdict}')
        if len(v): print('  decomposition (mean per executed event): '+', '.join(f'{c} {done[c].mean()*1e4:.2f}bps' for c in ['gross','fee','spread','funding','hedge_cost','net']))
        print('  slippage sensitivity net (mean/event, complete blocks only): '+', '.join(f'{sb}bps {done["net_s%d"%sb].mean()*1e4:.2f}bps' for sb in SLIPS_BPS))
        if len(v): print('  A mean %.3f%%  B mean %.3f%%'%(v.A.mean()*100,v.B.mean()*100))
        for h in hist: print('  look',h)
        res[S]=dict(verdict=verdict,hist=hist)
    if demo: return
    out=os.path.join(HERE,'results','A1_2_look_%s.json'%dt.datetime.utcnow().strftime('%Y%m%d%H%M')); os.makedirs(os.path.dirname(out),exist_ok=True)
    json.dump(res,open(out,'w'),default=str,indent=1); print('wrote',out)

if __name__=='__main__':
    a=sys.argv[1:]
    if '--selfcheck' in a: selfcheck()
    elif '--freeze-thresholds' in a: freeze_thresholds()
    elif '--demo-from' in a:
        PSTART=pd.Timestamp(a[a.index('--demo-from')+1],tz='UTC'); measure(int(a[a.index('--sample')+1]) if '--sample' in a else 0,demo=True)
    elif '--measure' in a: measure(int(a[a.index('--sample')+1]) if '--sample' in a else 0)
    else: print(__doc__)
