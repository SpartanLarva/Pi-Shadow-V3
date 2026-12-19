"""Absorption-H2 donor selection (single function used for EVENTS and PLACEBO labels, also in calibration).
pick_donors(event_day, donor_days, donor_slots, k=3): from donors of the same symbol and the same (volume, return) bins in the same segment, other day only,
return indices of up to k donors nearest in |day difference| (ties: smaller |slot difference| then smaller index). Deterministic."""
import numpy as np
def pick_donors(event_day, event_slot, donor_days, donor_slots, k=3):
    dd=np.abs(donor_days-event_day); m=dd>0
    idx=np.nonzero(m)[0]
    if idx.size==0: return idx
    order=np.lexsort((idx,np.abs(donor_slots[idx]-event_slot),dd[idx]))
    return idx[order[:k]]
