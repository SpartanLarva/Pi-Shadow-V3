#!/usr/bin/env python3
"""MDE80 table from ALREADY RECORDED discovery bootstrap intervals (trial_ledger.csv + VOLPKG-2 report). No new data read. SE=(hi-lo)/(2*1.96); MDE80=(z_{1-a/2}+z_{0.8})*SE*sqrt(Dd/Dc), a=0.025 two-sided."""
import csv, numpy as np
from scipy.stats import norm
Z=norm.ppf(1-0.025/2)+norm.ppf(0.8); L=[]; P=L.append
rows=[]
for r in csv.reader(open('<V3_REPO>/protocols/results/trial_ledger.csv')):
    if r[0].startswith(('EXP-0001','EXP-0001-sens','EXP-0002-H1','ABS-H2')) and r[0]!='experiment' and r[8]:
        name=r[0].split(' (')[0]; dd=182 if name.startswith('EXP-0002') else 151
        if r[0].startswith('EXP-0001'): name=f'{r[0]} W={r[3][:-2]} q={r[4]}'; dd=151
        rows.append((name,float(r[7]),float(r[8]),float(r[9]),dd))
rows+= [('VOLPKG-2 up H=12 contrast (mkt)',-5.98,-10.38,-1.69,151),('VOLPKG-2 up H=48 contrast (mkt)',-10.48,-18.32,-2.84,151),('VOLPKG-2 all cells H=48 (mkt)',-7.63,-14.19,-1.26,151),('VOLPKG-1 episodes k=16 H=12 (mkt)',-3.81,-6.3,-1.4,151)]
P('MDE80 for a confirmation period, from recorded discovery 95%% bootstrap intervals (bps). alpha=0.025 two-sided, power 80%% => factor %.2f x SE. SE scaled by sqrt(discovery days / confirmation days). "x1.5" = SE inflated for month dependence (unmeasured; sensitivity only).'%Z)
P('Confirmation windows: Aug-Sep = 61 days; Aug-Nov = 122 days (Oct-Nov at lower verification level).')
P('\n%-52s %8s %7s %9s %9s %9s %9s'%('label','mean','SE','61d','61d x1.5','122d','122d x1.5'))
for n,m,lo,hi,dd in rows:
    se=(hi-lo)/(2*1.96); f=lambda dc,k=1: Z*se*k*np.sqrt(dd/dc)
    P('%-52s %+8.2f %7.2f %9.1f %9.1f %9.1f %9.1f'%(n[:52],m,se,f(61),f(61,1.5),f(122),f(122,1.5)))
P('\nReference: fee 10 bps per coin round trip (Binance USD-M taker 0.05%/fill); coin+BTC hedge 20 bps.')
open('<V3_REPO>/protocols/results/MDE80_table_20261207.txt','w').write('\n'.join(L)+'\n'); print('\n'.join(L))
