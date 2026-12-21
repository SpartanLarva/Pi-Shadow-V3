# V3-CAPABILITY-002-REPORT-2 — Addendum: independent-check activity conditions (R1)

| Field | Value |
|---|---|
| Task ID | V3-CAPABILITY-002-R1 (follow-up to V3-CAPABILITY-002) |
| Execution status | COMPLETE (documentation-only correction; nothing executed or accessed) |
| Branch | `task/V3-CAPABILITY-002-R1-independent-check-description` |
| Branch head at start | `4956892af4a6205293e76ac250cae662ffdc1f8d` (contains review commit `138d67cca903c58163d8d2807012b6de040d2f4b`) |
| Source ref | `1a30afb42492b73903478d6e3bc27190e9ffb636`. `protocols/exp0002_independent_check.py` and `protocols/exp0002_events.py` are byte-identical between that ref and the branch head (`git diff --quiet`). |
| Changed path | `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-REPORT-2.md` (only; the original `V3-CAPABILITY-002-REPORT.md` is not edited) |
| Commit SHA | Not contained here; given in the Owner message and by `git log -1 -- handoffs/claude_to_chatgpt/V3-CAPABILITY-002-REPORT-2.md`. |

## 1. What the original report said

`V3-CAPABILITY-002-REPORT.md` §7 item 5 described the independent check as recomputing, among other things, "the activity conditions (`volume>0`, `count>=5`)". That wording did not state the time positions of the two conditions and implied that the signal-slot conditions of the event builder were covered.

## 2. Exact correction (source: `protocols/exp0002_independent_check.py`)

Definitions in the script (line 12): `t = r.slot*300000` (signal slot open time), `e = t+300000` (entry slot, i.e. `e = t+1` in slot units), `x = t+300000*(1+r.H)` (exit slot).

The only activity checks are in the mismatch condition at line 16:
- `d.loc[e,'volume'] <= 0` → **coin volume at the forward entry slot `e = t+1`** must be positive;
- `d.loc[t,'count'] < 5` → **coin trade count at the signal slot `t`** must be at least 5.

The script does **not** check `d.loc[t,'volume'] > 0`, i.e. the **signal-slot coin volume**. In the event builder that condition is part of signal admission (`protocols/exp0002_events.py` line 53: `a['vol'][t]>0 and a['tc'][t]>=K_TRADES …`), while `a['vol'][e]>0` (entry slot) is checked at line 65. The independent check therefore reproduces the signal-slot trade-count condition and the entry-slot volume condition only.

Further, it does not check BTC volume at `t` or `e` (no `btc.loc[…,'volume']` read at these positions). The only other `volume` use (line 22) is the volume column inside the 30-day beta window of the 40-row beta recomputation (`'v':c.volume`, `'bv':bt.volume`); it is a window validity filter, not a signal- or entry-slot check.

## 3. Resulting scope of the independent check (restated)

The script recomputes, for a seeded sample of 500 rows, the forward returns, signal-candle returns, gap and its sign, plus beta for the first 40 sampled rows, and applies the two activity checks above. It does **not** verify complete event admission (including the signal-slot volume condition and `rb[t]!=0`), eligibility, threshold quantiles (`QB`, `Qg`, `med`), kind/q membership, day assignment, cooldown, the end-of-window purge or any counts. It does not establish full event-admission or eligibility verification. The earlier statements in §7 item 5 of the original report about what is not recomputed remain valid; only the activity-condition wording is superseded by this addendum.

## 4. Confirmation

No script, test, collector, protocol or real-data job was run. No Lab, database, network, exchange, credential, Production or untracked registry access. No binary artifact was opened. No source, test, result or configuration file was changed. The four Owner-reserved access-control decisions and the territory invariant are untouched.
