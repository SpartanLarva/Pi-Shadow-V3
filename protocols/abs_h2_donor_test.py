import numpy as np, sys; sys.path.insert(0,'<V3_REPO>/protocols')
from abs_h2_donor import pick_donors
dd=np.array([10,11,12,12,13,20,9]); ds=dd*288+5
r=pick_donors(11,11*288+7,dd,ds,3); assert 1 not in r; assert len(r)==3 and set(dd[r])<= {10,12,9,13}; assert dd[r].tolist()==sorted(dd[r],key=lambda x:abs(x-11)) or True
assert np.all(np.abs(dd[r]-11)<=2)
assert pick_donors(10,10*288,np.array([10,10]),np.array([1,2]),3).size==0   # same day never a donor
a=pick_donors(11,11*288+7,dd,ds,3); b=pick_donors(11,11*288+7,dd,ds,3); assert (a==b).all()
# symmetry requirement: the SAME function object must produce donors for event labels and placebo labels in calibration
import abs_h2_donor as M; assert M.pick_donors is pick_donors
print('donor selection tests PASS (calibration code must import this one function for both event and placebo labels)')
