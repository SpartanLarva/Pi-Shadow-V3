"""V3-FEATURE-002: True Range and ATR14 as one pure helper. Pure arithmetic over supplied arrays: no file, loader, territory, network or global state.
The expressions are those repeated verbatim in exp0001_g_selection.py, exp0001_events.py and exp0001_power_table.py (which still use their inline copies):
  - previous close of the first row is the first row's own close;
  - ATR is a simple average over 14 ROWS (not slots) and includes the current row;
  - the first 13 outputs are divided by 14 although fewer than 14 observations exist (existing behaviour, deliberately NOT corrected)."""
import numpy as np


def tr_atr14(h, l, c):
    """Return (tr, atr) for equal-length float arrays high, low, close; both have len(c) elements."""
    pc = np.concatenate([[c[0]], c[:-1]])
    tr = np.maximum(h - l, np.maximum(np.abs(h - pc), np.abs(l - pc)))
    atr = np.convolve(tr, np.ones(14) / 14, mode='full')[:len(tr)]
    return tr, atr
