"""A2.0 TRAIN measurement (protocol: protocols/A2_0_protocol.md, tag A2.0-registered). Implements ONLY the registered definitions.
HARD GUARD: bars with open >= 2026-04-10T00:00Z are removed at load; VALIDATION cannot be read by this script.
Usage: python3 a2_0_measure.py --selfcheck | --train"""
import sys, glob, hashlib, numpy as np, pandas as pd
from scipy.stats import t as tdist
D='<DATA_ROOT>/feature_store/'
SPREAD_CSV='<LAB_WORK_DIR>/repo/ops/audits/breakout_down_spread_v1_per_symbol_20261111.csv'
T0=pd.Timestamp('2026-04-11',tz='UTC'); TRAIN_END=pd.Timestamp('2026-04-10',tz='UTC')
DAY=np.int64(86400*10**9); BAR=np.int64(900*10**9); BLK=4*DAY
FEE=0.0010; HS_DEFAULT=(4.55/2)/10000; NU=40; TOPN=8; MIN_RANKED=30; HIST_DAYS=90; COV=0.95
FACTORS=['F1','F2','F3','F4','F5','F6']; LS=[7,28]
def ns(ts): return ts.value

def make_coin(t,open_,close,volume,fund):
    return dict(t=np.asarray(t,np.int64),open=np.asarray(open_,float),close=np.asarray(close,float),volume=np.asarray(volume,float),fund=np.asarray(fund,float))
def px(v,t):
    """close of the bar opened at t-15min (price at boundary t); NaN if absent"""
    i=np.searchsorted(v['t'],t-BAR)
    if i<len(v['t']) and v['t'][i]==t-BAR and not np.isnan(v['close'][i]): return v['close'][i]
    return np.nan
def opn(v,t):
    i=np.searchsorted(v['t'],t)
    if i<len(v['t']) and v['t'][i]==t and not np.isnan(v['open'][i]): return v['open'][i]
    return np.nan
def daily_points(v,T,L): return np.array([px(v,T-j*DAY) for j in range(L+1)])   # index 0 = T, L = oldest
def factor_value(f,L,v,T,btc_pts=None):
    """returns value v (higher = more desirable for the long leg) or NaN if an input is missing (protocol §1)"""
    if f=='F5':
        lo=np.searchsorted(v['t'],T-L*DAY); hi=np.searchsorted(v['t'],T); x=v['fund'][lo:hi]; nn=~np.isnan(x)
        if nn.sum()<COV*96*L: return np.nan
        return -x[nn].mean()
    p=daily_points(v,T,L)
    if np.isnan(p).any(): return np.nan
    if f=='F1': return p[0]/p[L]-1
    if f=='F2': return -(p[0]/p[L]-1)
    r=np.log(p[:-1]/p[1:])                      # L daily log returns, j=0..L-1
    if f=='F3': return -np.std(r,ddof=1)
    if f=='F4':
        if btc_pts is None or np.isnan(btc_pts).any(): return np.nan
        rb=np.log(btc_pts[:-1]/btc_pts[1:]); var=np.var(rb,ddof=1)
        if var==0: return np.nan
        return -(np.cov(r,rb,ddof=1)[0,1]/var)
    if f=='F6': return p[0]/np.max(p)
    raise ValueError(f)

def universe(data,T):
    cand={}
    for s,v in data.items():
        if v['t'][0]>T-HIST_DAYS*DAY: continue
        lo=np.searchsorted(v['t'],T-28*DAY); hi=np.searchsorted(v['t'],T)
        ok=~np.isnan(v['close'][lo:hi])&~np.isnan(v['volume'][lo:hi])
        if ok.sum()<COV*2688: continue
        cand[s]=float((v['close'][lo:hi][ok]*v['volume'][lo:hi][ok]).sum()/ok.sum())
    return sorted(cand,key=lambda s:(-cand[s],s))[:NU]

def block_returns(data,syms,T):
    """R_i over [T,T+4d]: entry=open at T (else P(T)); exit=open at T+4d (else last available close before it). Returns dict, fallback count"""
    R={};fb=0
    for s in syms:
        v=data[s]; e=opn(v,T)
        if np.isnan(e): e=px(v,T)
        x=opn(v,T+BLK)
        if np.isnan(x):
            i=np.searchsorted(v['t'],T+BLK)-1
            x=v['close'][i] if i>=0 and not np.isnan(v['close'][i]) else e; fb+=1
        R[s]=x/e-1 if (e==e and e>0) else np.nan
    return R,fb

def drift(w,R):
    held={s:w[s]*(1+R[s]) for s in w if R.get(s,np.nan)==R.get(s,np.nan)}
    tot=sum(held.values()); return {s:x/tot for s,x in held.items()} if tot>0 else {}
def turnover_cost(w_new,w_old,hs):
    c=0.0;tov=0.0
    for s in set(w_new)|set(w_old):
        d=abs(w_new.get(s,0.0)-w_old.get(s,0.0)); tov+=d; c+=d*(FEE+hs.get(s,HS_DEFAULT))
    return c,tov

def nw_t(x,L=1):
    x=np.asarray(x,float); n=len(x); e=x-x.mean(); v=(e@e)/n
    for l in range(1,L+1): v+=2*(1-l/(L+1))*(e[l:]@e[:-l])/n
    return x.mean()/np.sqrt(v/n)

def pick_top(vals,n=TOPN):
    items=sorted(((s,x) for s,x in vals.items() if x==x),key=lambda kv:(-kv[1],kv[0])); return [s for s,_ in items[:n]],[s for s,_ in items[::-1][:n]]

def selfcheck():
    t=(np.arange(0,40*96)*BAR)+ns(pd.Timestamp('2026-01-01',tz='UTC'))
    k=np.arange(len(t)); g=lambda r: 100*np.cumprod(np.full(len(t),1+r))   # constant growth per BAR
    T=int(t[-1])+int(BAR)
    # F1: p0/pL-1 for geometric growth per bar r: (1+r)^(96L)-1
    r=0.0001; v=make_coin(t,g(r),g(r),np.ones(len(t)),np.full(len(t),0.0003))
    for L in (7,28):
        assert abs(factor_value('F1',L,v,T)-((1+r)**(96*L)-1))<1e-9; assert abs(factor_value('F2',L,v,T)+((1+r)**(96*L)-1))<1e-9
    assert abs(factor_value('F5',7,v,T)+0.0003)<1e-12                       # -mean funding
    assert abs(factor_value('F6',7,v,T)-1.0)<1e-12                          # at its high
    assert abs(factor_value('F3',7,v,T)-0.0)<1e-12                          # constant growth -> zero vol
    # F4: coin daily log-returns = 2 x BTC daily log-returns -> beta 2 -> value -2
    rng=np.random.default_rng(3); day_r=rng.normal(0,0.02,40); 
    def series(m): 
        c=np.repeat(np.cumprod(np.exp(m*day_r)),96)*100; return make_coin(t,c,c,np.ones(len(t)),np.full(len(t),np.nan))
    btc=series(1.0); coin=series(2.0); Tn=int(t[0])+39*int(DAY)+int(DAY)   # boundary after full days
    bp=daily_points(btc,Tn,7); assert abs(factor_value('F4',7,coin,Tn,bp)+2.0)<1e-9, factor_value('F4',7,coin,Tn,bp)
    # missing input -> NaN (no fill)
    vm=make_coin(t,g(r),g(r),np.ones(len(t)),np.full(len(t),np.nan)); assert np.isnan(factor_value('F5',7,vm,T))
    # ranking + tie-break by symbol
    top,bot=pick_top({'B':1.0,'A':1.0,'C':0.5,'D':2.0,'E':-1,'F':0.1,'G':0.2,'H':0.3,'I':0.4},3); assert top==['D','A','B'] and bot==['E','F','G'],(top,bot)
    # costs: 2 coins, drift and turnover
    w0={'A':0.5,'B':0.5}; R={'A':0.10,'B':-0.10}; wd=drift(w0,R); assert abs(wd['A']-0.55/1.0)<1e-12 and abs(wd['B']-0.45)<1e-12
    c,tov=turnover_cost({'A':0.5,'B':0.5},wd,{'A':0.0002,'B':0.0002}); assert abs(tov-0.10)<1e-12 and abs(c-0.10*(0.0010+0.0002))<1e-15
    c0,t0=turnover_cost({'A':1.0},{}, {'A':0.0003}); assert abs(t0-1.0)<1e-15 and abs(c0-(0.0010+0.0003))<1e-15
    # NW t vs manual (L=1)
    x=np.array([1,2,0,3,1,2.]); e=x-x.mean(); n=6; V=(e@e)/n+2*(1-1/2)*(e[1:]@e[:-1])/n; assert abs(nw_t(x)-x.mean()/np.sqrt(V/n))<1e-12
    # Bonferroni critical value
    assert abs(tdist.isf(0.05/12,91)-tdist.isf(0.004166666666666667,91))<1e-12
    print('selfcheck OK: factors F1-F6 on constructed series, NaN-no-fill, ranking/tie-break, drift+turnover cost formula, NW t, critical value')

def load_data():
    data={}
    cut=ns(TRAIN_END)
    for f in sorted(glob.glob(D+'*.feather')):
        s=f.split('/')[-1][:-8]
        d=pd.read_feather(f,columns=['date','open','close','volume','funding_rate']).sort_values('date')
        t=pd.DatetimeIndex(d.date).as_unit('ns').asi8; m=t<cut      # HARD CUT: nothing at/after 2026-04-10 is loaded
        data[s]=make_coin(t[m],d.open.values[m],d.close.values[m],d.volume.values[m],d.funding_rate.values[m])
        assert len(data[s]['t'])==0 or data[s]['t'].max()<cut
    return data

def run_train():
    data=load_data()
    sp=pd.read_csv(SPREAD_CSV); hs={r.sym:r.spread_bps/2/10000 for r in sp.itertuples()}
    print('spread csv sha256[:16]',hashlib.sha256(open(SPREAD_CSV,'rb').read()).hexdigest()[:16],'| coins in csv',len(hs))
    ks=[]; k=-300
    while True:
        T=T0+pd.Timedelta(days=4*k)
        if T+pd.Timedelta(days=4)>TRAIN_END: break
        if T>=pd.Timestamp('2024-03-01',tz='UTC'): ks.append(k)
        k+=1
    cells=[(f,L) for f in FACTORS for L in LS]   # protocol family: 6 factors x 2 lookbacks = 12 cells
    state={c:dict(dS={},dB={},rows=[],prev_valid=False,gap_after_valid=0,contrib={}) for c in cells}
    for k in ks:
        T=ns(T0+pd.Timedelta(days=4*k)); uni=universe(data,T)
        if len(uni)==0: continue
        R,fb=block_returns(data,uni,T)
        btc={L:daily_points(data['BTC_USDT'],T,L) for L in LS}
        for (f,L) in cells:
            st=state[(f,L)]
            vals={s:factor_value(f,L,data[s],T,btc[L]) for s in uni}
            ranked=[s for s in uni if vals[s]==vals[s] and R[s]==R[s]]
            if len(ranked)<MIN_RANKED:
                if st['prev_valid']: st['gap_after_valid']+=1
                st['dS']={};st['dB']={}; continue
            top,bot=pick_top({s:vals[s] for s in ranked})
            wS={s:1.0/TOPN for s in top}; wB={s:1.0/len(ranked) for s in ranked}
            cS,tS=turnover_cost(wS,st['dS'],hs)
            cB,tB=turnover_cost(wB,st['dB'],hs)
            gS=sum(wS[s]*R[s] for s in wS); gB=sum(wB[s]*R[s] for s in wB); ls=gS-sum(R[s] for s in bot)/TOPN
            st['rows'].append(dict(k=k,gS=gS,gB=gB,cS=cS,cB=cB,tS=tS,ls=ls,n=len(ranked),fb=fb))
            for s in wS: st['contrib'][s]=st['contrib'].get(s,0.0)+wS[s]*R[s]
            st['dS']=drift(wS,R); st['dB']=drift(wB,R); st['prev_valid']=True
    crit=lambda E: tdist.isf(0.05/12,E-1)
    print('TRAIN blocks listed',len(ks),'| first',(T0+pd.Timedelta(days=4*ks[0])).date(),'last',(T0+pd.Timedelta(days=4*ks[-1])).date())
    res=[]
    for (f,L),st in state.items():
        df=pd.DataFrame(st['rows'])
        if len(df)==0: print(f,L,'no valid blocks'); continue
        df['rS']=df.gS-df.cS; df['rB']=df.gB-df.cB; df['e']=df.rS-df.rB; df['gex']=df.gS-df.gB; df['e2']=(df.gS-2*df.cS)-(df.gB-2*df.cB)
        E=len(df); t=nw_t(df.e.values); thirds=[float(x.mean()) for x in np.array_split(df.e.values,3)]
        eq=(1+df.rS).cumprod(); dd=(eq/eq.cummax()-1).min()
        top=max(abs(x) for x in st['contrib'].values())/sum(abs(x) for x in st['contrib'].values())
        cand=(E>=60) and df.e.mean()>0 and df.gex.mean()>0 and t>=crit(E) and all(x>0 for x in thirds)
        res.append(dict(cell=f'{f}_L{L}',E=E,e_mean=df.e.mean(),t_NW=t,crit=crit(E),gross_ex=df.gex.mean(),abs_net=df.rS.mean(),turnover=df.tS.mean(),thirds=[round(x*100,3) for x in thirds],e_cost2=df.e2.mean(),maxdd=dd,top_share=top,ranked_med=df.n.median(),gap_after_valid=st['gap_after_valid'],fallbacks=int(df.fb.sum()),ls_diag=df.ls.mean(),cand=cand))
    R_=pd.DataFrame(res); pd.set_option('display.width',250)
    print(R_.assign(e_mean=lambda d:(d.e_mean*100).round(3),gross_ex=lambda d:(d.gross_ex*100).round(3),abs_net=lambda d:(d.abs_net*100).round(3),e_cost2=lambda d:(d.e_cost2*100).round(3),ls_diag=lambda d:(d.ls_diag*100).round(3),t_NW=lambda d:d.t_NW.round(2),crit=lambda d:d.crit.round(2),turnover=lambda d:d.turnover.round(3),maxdd=lambda d:d.maxdd.round(3),top_share=lambda d:d.top_share.round(3)).to_string(index=False))
    C=R_[R_.cand]
    if len(C)==0: print('SELECTION: NO CANDIDATE -> A2.0 STOP; VALIDATION is not opened.')
    else:
        b=C.sort_values(['t_NW','turnover'],ascending=[False,True]).iloc[0]; print('SELECTION: candidate',b.cell,'t_NW %.2f'%b.t_NW,'-> VALIDATION may be opened (single test)')
if __name__=='__main__':
    if '--selfcheck' in sys.argv: selfcheck()
    elif '--train' in sys.argv: run_train()
    else: print(__doc__)
