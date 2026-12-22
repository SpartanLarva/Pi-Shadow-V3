# V3-RESEARCH-ARCH-001-R7 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R7
**Execution status:** COMPLETE
**Date:** 2026-12-22

## Verdict (explicit, per acceptance criterion 5)

**NOT PROVEN / NOT VERIFIED.** The repository does not establish that the existing p-value construction(s) satisfy the P1 premise (each cycle-k true-null p-value valid conditionally on the full pre-confirmation history). **No invalidity is demonstrated either.** The existing code is therefore **not presently able to support P1's formal T-FWER claim as an established guarantee**; the guarantee stays conditional on a premise that is open. Nothing here changes DL-030.

Two findings change the picture drawn in Drafts 0.2–0.7 and are material for the next step (F1, F2 below): the repository **does** contain recorded calibration runs for EXP-0002 (the drafts say it does not), and it contains **two different p-value constructions** that disagree on the recorded real data.

## Interpretation notes

- The Owner message contained only the task title; the task text was read from `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R7_2026-12-22_p1-bootstrap-pvalue-validity-review.md` on the task branch.
- The task states its base as `review/V3-RESEARCH-ARCH-001-R6-independent-review` at `7b74e115aecd6d64d1571acc4734f6fe4d542ec8`. The task branch head is `e286ce9f8675d15f38005315a5584082d788e60f`; `git merge-base --is-ancestor` confirmed `7b74e11` is an ancestor, and `git diff --stat 7b74e11 HEAD` showed only task-setup changes (the R7 task file, `DECISION_LOG.md` DL-030, `NEXT_ACTIONS.md`, one further state file). No concurrent work was overwritten.
- The task's "initial observation" is that the implementation is `protocols/exp0002_primary.py`. That is correct for the nominal p-value, but the registered EXP-0002 protocol (amendments a1 and a3) makes a *different* p-value primary (see §4). Both are assessed; the task text does not say which one DL-030's "existing block-bootstrap p-value" means, and that ambiguity is itself a finding (F2).
- "Source review only": every statement below comes from reading text files with read-only Git operations. Nothing was executed. Where a number is derived, it is arithmetic on values recorded in repository text files and is labelled as such. Binary artifacts (the accumulation archive, the events table) and market data were **not** opened.
- Literature: none retrieved. The repository holds no primary source for block-bootstrap theory; statements about what a bootstrap needs in order to be valid are therefore labelled **NOT VERIFIED (no primary source in repository)** and are not proof.

## Source refs

- Task branch `task/V3-RESEARCH-ARCH-001-R7-p1-validity`, execution HEAD before inspection `e286ce9f8675d15f38005315a5584082d788e60f`; task base `7b74e115aecd6d64d1571acc4734f6fe4d542ec8`.
- `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` and `main` `33539df3df07e23677f595a26a7f7ab9a1d2b0b7` were not touched.

## 1. Traced data flow (producers → statistic → p-value → consumers)

**Producer: event table (not a p-value).** `protocols/exp0002_events.py`
- reads only through `loader.load` (lines 22, 27); discovery months 2026-01…07, purge: exit slot must precede `END` (lines 2, 8, 12, 65);
- per symbol and day, thresholds from the *preceding* 30 days (`WIN=8640` slots, lines 36–50): BTC quantiles `QB[0.95]`, `QB[0.99]`, BTC median, beta (lagged regression, line 48–49) and `Qg` (80th percentile of |gap|, line 50);
- event rule (lines 53–59): coin gap `r − β·r_BTC` has sign opposite to BTC's 5-minute return and |gap| ≥ `Qg`; **event** if |r_BTC| ≥ `QB[q]` (q ∈ {0.95, 0.99}); **placebo** if |r_BTC| < BTC median; cooldown 12 slots per (kind, q, H, symbol) (line 63); horizons H ∈ {3, 12};
- stored fields include `sign_gap`, `ret_coin`, `ret_btc`, `beta` (line 68) → table `EXP_0002_H1_events_discovery.parquet` (binary, not read).

**Path A — nominal bootstrap p** `protocols/exp0002_primary.py` (26 lines)
- line 23: `y = −sign_gap · (ret_coin − beta · ret_btc)` for every row (outcome: sign-aligned, beta-neutral forward return);
- lines 16–18, `run()`: for each of four variants (q_B, H) ∈ {0.95, 0.99}×{3, 12}: event rows for that (q_B, H); **placebo rows for that H only (not conditioned on q_B)**;
- line 13, `daily()`: mean of `y` per (symbol, day), then the **equal-weight mean over symbols** per day; `D_d = X_d − Z_d`, days with both sides only (`.dropna()`, line 18);
- lines 6–8, `boot()`: the statistic and p-value (see §2);
- lines 9–12, `holm()`; line 20 adds `p_holm`; output `<prefix>_variants.csv` (line 26).

**Path B — registered primary (shift-calibrated) p** (protocol amendments a1 §3–§4 and a3; scripts below)
- `protocols/exp0002_a3_run.py`: per-(shift, key, day, ratio-bin) sums and counts of unit means. Shift 0 is the real data; shifts 1…200 are circular whole-day shifts of the **future-return window** (event times, gaps, beta and thresholds unchanged), lines 15–16 (shift list), 99–111 (null y). Writes a binary accumulation archive (not read) and a runinfo text file with the script hash;
- `protocols/exp0002_a3_report.py`: `D(si, v)` (lines 9–15) builds the **stratified** day-level difference `D_d = Σ_b n_db (X_db − Z_db) / Σ_b n_db` over five gap-ratio bins; mode `calib` (lines 19–30): nominal bootstrap p of every shifted series with `P1.B = 2000` (line 18), rejection counts at 5% and a Clopper–Pearson upper bound; mode `real` (lines 31–39): nominal bootstrap p (B = 10 000) **and** `p_cal = (1 + #{s : |mean D_null,s| ≥ |D_real|}) / 201` (line 36), then Holm on each (line 38);
- `protocols/exp0002_a1_report.py` is the earlier variant of the same report (same calls).

**Consumers (in-repository, found by `git grep`):** the CSV/TXT result files under `protocols/results/` (a3: `EXP_0002_H1_a3_calibration.csv/.txt`, `EXP_0002_H1_a3_primary.txt`, `…_primary_variants.csv`, `…_secondary_unstratified.csv`); `protocols/abs_h2_report.py` line 4/41 imports `exp0002_primary` and applies `holm` to its own `p_cal`. **No V3 confirmatory pipeline, P1 allocator (`alpha_k`) or confirmation-window p-value exists in the repository** (`git grep -i alpha_k` over code: no match). No p-value in the repository was computed on a confirmation window; EXP-0002's results are on the discovery window and its spec was hand-registered before the real results (protocol v1.1 header, a1/a3 headers), so there is **no repository evidence about p-values under adaptive selection from history**.

## 2. Exact formulas and mechanism (from source)

**Nominal p** (`exp0002_primary.py`):
- `n = len(X)`, `nb = ceil(n/L)`, `L = 5`; block start indices `rng.integers(0, n−L+1, size=(B, nb))` (line 7): **non-circular moving blocks lying entirely inside the series**, truncated to length n; `B = 10000` (line 5; a module global — the report scripts overwrite it with `P1.B = 2000` / `10000`, a3 report lines 18, 32, 41);
- `m` = mean of each resampled series; `o = X.mean()` (unweighted mean over days); `p = (1 + #{|m − o| ≥ |o|}) / (B + 1)` (line 8): two-sided, bootstrap deviation distribution **centred at the observed mean** and compared with |o|; no studentisation; the CI is the 2.5/97.5 percentiles of `m` (not of `m − o`);
- one `numpy` generator `default_rng(seed)` is shared across the four variants in sequence (line 22/25 and a3 report line 32); default seed 20261206 (protocol v1.1 item 1).

**Holm** (`holm`, lines 9–12): ascending sort, `adj = min(1, running max of (m − rank)·p)`; this is the standard step-down form; reading it found no error. Strong FWER control under arbitrary dependence is LITERATURE [H79] (repository summary, not primary proof here) and holds only for valid input p-values.

**p_cal** (a3 report line 36): Monte Carlo p over the 200 shifted series; smallest attainable value `1/201`.

**Hypothesis actually tested.**
- Nominal p: the null that the **mean of the day-level series D_d is zero** (a statement about the average of days in the window, with days treated as a weakly dependent stationary sample; no distributional null is imposed). The bootstrap does not impose H0; it estimates the sampling distribution of the mean.
- p_cal: a **sharp randomisation-style null**: forward outcome windows are unrelated to the signal time (a different day's window of the same symbol and of BTC replaces the true one), with event definitions, beta, thresholds and daily seasonality retained. The amendment states the added assumption that "volatility in the future window comes from another day (assumption: approximately the same distribution)" (a3, "Така връзката…" paragraph).
- These are **different null hypotheses**, and the repository does not state which is the "true null" for a P1 spec.

## 3. The existing `null` and `plant` modes (what they are and are not)

`exp0002_primary.py` lines 24–25: for `mode ≠ real` the outcome is `y = ±1 · (ret_coin − beta · ret_btc)` with an independent seeded random sign **per row, on events and placebos alike**; `plant` additionally adds +5 bps to event rows (lines 17 and 25). Therefore:
- magnitudes, volatility clustering, the selected event set and the daily composition are kept; any sign association with the signal, any serial dependence of signs and any same-day cross-sectional common sign (a shared market component) are removed. It is a **sign-symmetry diagnostic**, not a data-generating process for the real null, and it removes exactly the dependence (serial, cross-sectional) that the bootstrap must cope with in real data;
- the recorded code check (`protocols/results/EXP_0002_H1_code_checks_20261206.txt`): independent recomputation of 500 events (0 mismatches), planted effect recovered in 4/4 variants, five null seeds with min Holm p ≥ 0.151 (0/5 rejections). Five runs are a smoke test; they do not measure a rejection rate.

## 4. Existing calibration evidence (the repository does contain some)

Tracked records (text/CSV, read): `EXP_0002_H1_a1_calibration*.txt`, `EXP_0002_H1_a2_calibration*.txt`, `EXP_0002_H1_a3_calibration.csv/.txt`, and the amendments `EXP_0002_H1_amendment_a1/a2/a3.md`.

| Spec | Null construction | Recorded outcome (nominal bootstrap p, 200 shifted series, 5% level) |
|---|---|---|
| a1 | shift the BTC series; thresholds from real data | rejected spec: event count ≈2.1× real; null mean D −1…−5 bps; FPR 4.0 / 16.5 / 7.5 / 9.0 % (files `…_FAILED_spec.*`) |
| a2 | shift the BTC series; thresholds from the shifted series | rejected spec: count ratios 1.4–2.2×; FPR 1.5 / 12 / 15.5 / 23.5 % |
| a3 | keep events; shift the **future-return window** by whole days (circular) | passed its pre-registered validity rule (null/real count ratio 0.978–0.981, within ±25 %; null mean D within 1 sd): rejections 11 / 8 / 11 / 10 of 200 → FPR 5.5 / 4.0 / 5.5 / 5.0 %, Clopper–Pearson 95 % upper bounds 0.089 / 0.071 / 0.089 / 0.083 |

Reading these correctly:
- the amendment itself explains that a1/a2 failed because the **null population did not resemble the real one** (BTC-shift mechanically creates "lagging"), i.e. their failures say the *null construction* was invalid, not necessarily the bootstrap; this also shows how sensitive any "calibration result" is to the null construction;
- the a3 pass is a **marginal calibration of the nominal bootstrap under one constructed null**. It is **not** a proof of super-uniformity under the real market null, **not** conditional on any history, and **not** evidence about adaptively selected specs;
- the 200 shifted series are re-uses of **one** sample (the same events and the same return series, shifted); they are not independent draws, so the binomial/Clopper–Pearson reading (independent runs) does not apply as stated (INFERENCE; not measured). Calibration used B = 2000, the real run B = 10 000;
- two variants' upper bounds (0.0894) exceed the 8.5 % reference quoted in the a1 amendment; that amendment states this triggers no rejection because `p_cal` is primary;
- the text-to-archive consistency of the recorded a3 numbers was **not** re-verified (the archive is binary and was not opened); Draft 0.7 §11 records an unresolved a1 text/archive mismatch from an earlier task, and no equivalent a3 check is recorded here: **NOT VERIFIED**.

## 5. The P1 premise compared with the evidence

**Premise (DL-030; Draft 0.7 §4.4 P1 row, line 254):** for every cycle k and every true-null spec, `P(p ≤ u | everything known before cycle-k confirmation data are read) ≤ u` for all u, with the spec, thresholds and `α_k` fixed before the read. Holm within the cycle then gives conditional FWER ≤ α_k and the union bound gives program FWER ≤ Σα_k ≤ α.

What the premise asks that the evidence does **not** supply:

1. **A defined true null per spec.** Two different nulls are in play (§2). Which one is the null of a P1 spec is not stated. NOT VERIFIED.
2. **Validity of the nominal bootstrap under the real dependence.** It needs (NOT VERIFIED here, no primary source in repository): a stationary, weakly dependent day-level series, a block length adequate for that dependence (L = 5 is fixed by the protocol, not selected from data), enough days (the sufficiency rule keeps a variant with ≥ 40 unique BTC-event days; recorded runs used 131–173 days), and that the non-studentised centred mean is approximately pivotal. Day-level `D_d` mixes days with very different numbers of contributing symbols and events (equal weighting in `daily()`), so heteroscedasticity is certain in structure; its size is not measured.
3. **Validity of the shift null.** It additionally needs exchangeability of real and shifted statistics under H0. The amendment flags the vol-distribution assumption itself; events occur on BTC-extreme days while shifted windows come from other days (INFERENCE: this can understate null variance; not demonstrated).
4. **Conditioning on history.** The calibration evidence is from one realised sample and conditions on the event set; it contains no experiment on how validity behaves when the spec is chosen from earlier cycles' outcomes or when consecutive windows are serially dependent across the discovery/confirmation boundary (lookback overlap is allowed by Draft 0.7 §4.5 I-5). Under P1 the p-value is a function of the confirmation window **given** a frozen spec; whether the *conditional* law of that window given the history leaves the test super-uniform is exactly what no repository material addresses. Marginal calibration is not conditional validity (as the task states).
5. **No null generator representing selection.** None exists or is claimed (Draft 0.7 §4.8 line 356).

## 6. Findings

| ID | Severity | Finding | Evidence |
|---|---|---|---|
| F1 | High (accuracy of earlier documents) | Drafts 0.2–0.7 (§0.1.2 / item 2, "no calibration result is recorded in the repository") and the R1 report (line 51) are **inaccurate**: tracked a1/a2/a3 calibration records for the nominal bootstrap p exist. This is my own error in R1 (I read `exp0002_primary.py` and the sign-randomised modes but did not search `protocols/results/` for calibration records). It does not make validity established; it changes what must be assessed. | §4; `protocols/results/EXP_0002_H1_a{1,2,3}_calibration*` |
| F2 | High (premise ambiguity) | **Two p-value constructions** exist and DL-030 says "the existing block-bootstrap p-value" without saying which. On the recorded real discovery data they differ by about 2–4×: a3 primary, nominal vs calibrated: 0.304 vs 0.085, 0.166 vs 0.075, 0.129 vs 0.060, 0.154 vs 0.060 (variants in the order 0.95/3, 0.95/12, 0.99/3, 0.99/12); Holm: 0.517 vs 0.239. At most one of them can be valid for the same null; both may be invalid. | `…_a3_primary.txt`, `…_a3_primary_variants.csv` |
| F3 | Medium | The variability implied by the bootstrap is larger than the variability of the shift null. Arithmetic on recorded values: bootstrap CI widths (4.99, 8.25, 7.62, 14.60 bps) divided by 3.92 give approximate sd 1.27, 2.10, 1.94, 3.72 bps versus recorded null-D sd 0.84, 1.61, 1.55, 2.74 bps, a ratio of 1.52, 1.31, 1.25, 1.36. Consistent with the p_cal null understating variance relative to the bootstrap (which would make p_cal anti-conservative), **but this is an approximate, normal-reading INFERENCE, not a demonstration**; the opposite explanation (bootstrap over-dispersed by heteroscedasticity or end effects) is not excluded. | `…_a3_primary.txt`, `…_a3_calibration.txt` |
| F4 | Medium | **No evidence addresses conditional validity given history or adaptive selection** (§5.4–5.5). EXP-0002 was a single hand-registered spec on one discovery window; no confirmation-window p-value exists. | §1, §5 |
| F5 | Medium (design interaction, no choice made) | A Monte Carlo p-value with S shifted series has a floor `1/(S+1)`; with `S = 200`, `p_cal ≥ 1/201 ≈ 0.00498`. Holm's first step requires `p ≤ α_k/m_k`, so a rejection is impossible unless `α_k ≥ m_k/201` (e.g. m_k = 4 → α_k ≥ ≈ 0.0199). Any P1 `α_k` schedule and m_k must be compatible with the p-value's resolution; the nominal bootstrap floor is `1/10001`. This states a constraint only; no α, α_k, m_k or S is chosen. | a3 report line 36; Holm definition |
| F6 | Low | Implementation properties of `boot()` (static reading): moving blocks are non-circular, so the first and last L−1 days are under-sampled relative to central days (the centring at `o` rather than at the mean of `m` leaves a finite-sample distortion of unmeasured size); `rng.integers(0, n−L+1)` is invalid when `n < L` (a run with fewer than 5 days would be expected to fail rather than return a p-value — INFERENCE from library semantics, not executed); the "+1 numerator / +1 denominator" is the exact-test convention and gives no guarantee for a bootstrap; the p-value depends on the module global `B` set by the caller and on the shared RNG stream order; fixed seed is part of the protocol. | `exp0002_primary.py` lines 5–8, 22; a3 report lines 18, 32, 41 |
| F7 | Low (documentation) | Stale labels: `exp0002_a3_run.py` docstring says "amendment a1" and `exp0002_a3_report.py` says "a1 report"; the a1 and a3 report scripts are near-identical copies. Not a defect in logic; a traceability risk for any future reuse. | file headers |
| F8 | Info | `holm` reads correct as a Holm step-down (no defect found); the independent check recorded in the repository covers event inputs, not `boot` or `holm` — no independent re-implementation of the bootstrap or of the Holm adjustment is recorded. | `…_code_checks_20261206.txt`; `git grep` for callers |

No finding demonstrates invalidity of either p-value.

## 7. Established / conditional / open (task scope item 5)

- **Directly established by source and repository evidence:** the formulas and mechanisms of §2; the tested statistics; that two constructions exist and differ on recorded real data; that calibration records exist for a1/a2 (failed null constructions) and a3 (passed its own pre-registered rule); that no confirmation-window p-value and no P1 allocator exist.
- **Follows only under stated assumptions:** Holm's FWER control given valid p-values [H79, repository summary]; asymptotic validity of a moving-block bootstrap for a mean (stationarity, weak dependence, growing L; **no primary source in repository**); validity of p_cal under exchangeability of shifted and real statistics.
- **NOT PROVEN / NOT VERIFIED:** super-uniformity of either p-value under the real null; conditional validity given the full pre-confirmation history; behaviour under adaptive selection; the a3 text-to-archive reconciliation; the size of the effects in F3 and F6.
- **Concrete defects:** none that demonstrates invalidity; F1 and F7 are documentation defects, F6 lists properties.

## Changes made

One new file, this report. Drafts 01–07, earlier reports and reviews, the decision log, state files, code and data are unchanged.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R7-REPORT.md
```

## Commit SHA

A report cannot contain its own commit SHA. The report is the only file in one commit on the task branch; the SHA is given in the Owner message and by `git log -1` on the branch.

## Tests and their actual results

**NOT RUN.** No tests, scripts, simulations, benchmarks or runtime experiments were executed or authorized. All "arithmetic on recorded values" (F3, F5) was done by hand from numbers printed in tracked text files and is labelled as such.

## Evidence

Commands actually run (all read-only): `git fetch`, `git ls-remote`, `git checkout -B` (task branch), `git merge-base --is-ancestor`, `git log`, `git diff --stat`, `git ls-files`, `git grep`, `cat`, `sed`, `head`, `wc`, `diff` (between two copies of text scripts), then the privacy scan, `git add`, `git commit`, `git push` of the task branch. Files read: `protocols/exp0002_primary.py`, `exp0002_events.py`, `exp0002_a3_run.py`, `exp0002_a3_report.py`, `exp0002_a1_report.py` (diff only), `EXP_0002_H1_protocol_v1_1.md`, `EXP_0002_H1_amendment_a1/a2/a3.md`, the a1/a2/a3 calibration and a3 primary text/CSV result files, `EXP_0002_H1_code_checks_20261206.txt`, `DECISION_LOG.md` row DL-030, Draft 0.7 (P1 row line 254, §4.8 line 356, items at lines 86–87), the R1 report line 51. Not opened: the events table, the accumulation archive, any market or raw data, anything on Lab.

## Discovered defects

See F1–F8. F1 corrects an earlier statement of mine (R1 and the drafts derived from it).

## Outstanding risks

- The P1 formal guarantee remains conditional on an unestablished premise; DL-030 already records this.
- Which p-value (nominal vs calibrated) a P1 spec uses is undefined, and their divergence on the one recorded real sample is large.
- The Draft 0.7 statements flagged in F1 are wrong as written until corrected in a later draft (not edited here: Drafts 01–07 are immutable under this task).
- Further assessment of bootstrap theory needs primary literature that the repository lacks; under the current restrictions no retrieval is permitted, and the earlier retrieval deviation (Draft 0.7 §13) is still Owner-reserved.

## Recommended next step

One documentation/evidence task (no code, no simulation, no data): **specify the P1 p-value object** — for each candidate construction (nominal moving-block bootstrap; shift-calibrated `p_cal`) state (a) the formal null hypothesis per spec, (b) the assumptions required for conditional super-uniformity given the full pre-confirmation history, (c) which of those assumptions repository evidence supports, contradicts or is silent on (using F1–F6 as input), and (d) what primary source material would be needed; and correct the F1 statement in the next draft of the workflow document. Any decision about obtaining that source material (for example Owner-supplied papers or an explicit retrieval authorization) is Owner-reserved and is not made here. Any later simulation would remain a diagnostic and cannot by itself establish the premise.

*Execution statement: no external retrieval; no code or tests run; no market data, guarded months, binary artifacts or events table accessed; no Lab, database, exchange, runtime or Production access; no registration, access-log or access-control change.*
