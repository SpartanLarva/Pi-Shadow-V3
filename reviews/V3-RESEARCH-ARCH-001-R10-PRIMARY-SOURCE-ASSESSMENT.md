# V3-RESEARCH-ARCH-001 — Primary-source assessment S1–S7

**Date:** 2026-12-22  
**Reviewer:** ChatGPT  
**Result:** **SOURCE REVIEW COMPLETE — P-VALUE VALIDITY NOT PROVEN / NOT VERIFIED**

## 1. Authorization, scope and method

The Owner explicitly authorized public retrieval of primary statistical sources S1–S7 on 2026-12-22. This review uses only public academic sources and the repository's existing EXP-0002 source text. It does not access market data, binary result archives, Lab, databases, exchanges, private systems, runtime or Production. No code, tests, simulations or calibration runs were executed.

Repository evidence inspected:
- Draft 09 §§4.9.1–4.9.7;
- `protocols/exp0002_primary.py`;
- `protocols/exp0002_a3_report.py`;
- `protocols/exp0002_a3_run.py`;
- `protocols/EXP_0002_H1_amendment_a3.md`;
- DL-030 in `DECISION_LOG.md).

The source inspection confirms the actual N implementation uses a non-circular moving-block bootstrap with fixed `L=5`, block starts sampled with replacement, and truncation to the observed series length. The `daily()` function first averages within symbol/day and then averages those symbol means equally within each day. The C implementation samples 200 whole-day offsets without replacement from `np.arange(3, NDAYS_TOT-2)`; shifted windows that cross the series end or lack valid prices are dropped. The a3 calibration code calculates a Clopper–Pearson upper bound from 200 shift-based rejection indicators.

## 2. S1 — Moving-block bootstrap for the mean

### Sources retrieved

1. Hans R. Künsch (1989), “The Jackknife and the Bootstrap for General Stationary Observations,” *The Annals of Statistics* 17(3), 1217–1241. DOI: [10.1214/aos/1176347265](https://doi.org/10.1214/aos/1176347265). The author manuscript was publicly accessible.
2. Regina Y. Liu and Kesar Singh (1992), “Moving Blocks Jackknife and Bootstrap Capture Weak Dependence,” in R. LePage and L. Billard (eds.), *Exploring the Limits of the Bootstrap*, Wiley, pp. 224–248. The bibliographic record and abstract were retrieved; the complete chapter was not publicly accessible in the sources located.
3. Sílvia Gonçalves and Halbert White (2002), “The Bootstrap of the Mean for Dependent Heterogeneous Arrays,” *Econometric Theory* 18(6), 1367–1384. DOI: [10.1017/S0266466602186051](https://doi.org/10.1017/S0266466602186051). The full author-hosted paper was retrieved.

### What the theory establishes

Künsch develops moving-block methods for stationary observations and establishes asymptotic results under dependence and moment conditions. The block length is a sequence `ell(n)`, not a fixed constant: consistency requires it to increase with sample size while remaining small relative to the sample. The bootstrap-distribution result also relies on additional regularity conditions (including the paper's A1/A3 and B1–B3 conditions).

Liu and Singh study stationary m-dependent observations. Their stated result distinguishes a fixed block length, which gives only a partial correction for dependence, from a block length increasing with sample size, under which consistency is obtained.

Gonçalves and White extend moving-block and stationary bootstrap results to possibly heterogeneous arrays that are near-epoch dependent on a mixing process. Their results require, among other things:
- uniformly bounded moments;
- specified NED and strong-mixing rates;
- control of heterogeneity in the means (their Assumption 2.2);
- `ell_n → infinity` and `ell_n = o(n^(1/2))` for the stated main results;
- further conditions for the first-order distributional approximation in Theorem 2.2.

Theorem 2.2 establishes an asymptotic bootstrap approximation in probability for the sample mean under those assumptions. It is not a finite-sample exactness theorem.

### Match to Pi Shadow

The current code uses `L=5` for all sample sizes. This does not satisfy the required increasing-block-length asymptotic regime in Künsch or Gonçalves–White, and it does not meet the growing-block condition in Liu–Singh for consistency. The observed day counts (roughly 107–173 in the recorded runs, with a sufficiency floor of 40) do not turn a fixed `L=5` into an asymptotic block-length sequence.

The current `daily()` aggregation also creates a potentially heterogeneous daily series: the number and identity of contributing symbols varies by day, while the implementation gives each contributing symbol equal weight within a day and then gives each retained day equal weight. Gonçalves–White is relevant to this kind of heterogeneity in principle, but the repository does not establish its NED/mixing, moment, or mean-heterogeneity assumptions for this particular `D_d) process. The cited theorem therefore cannot be transferred to the current implementation by citation alone.

**S1 conclusion:** the literature supports moving-block bootstrap inference for dependent means under stated asymptotic conditions. Those results do not establish the validity of the current fixed-`L=5` `p_N` object. This is **NOT PROVEN / NOT VERIFIED**, not proof that the observed p-values are necessarily anti-conservative.

## 3. S2 — Heterogeneous days and the exact daily weighting

Gonçalves–White is the directly relevant primary source for bootstrap inference with dependent heterogeneous arrays. It permits heterogeneous observations, but not unrestricted arbitrary heterogeneity: the NED/mixing, moment and mean-homogeneity conditions remain necessary. In particular, Assumption 2.2 controls the average squared dispersion of the time-varying means relative to the block length.

The repository's `daily()` weighting is exactly:
`groupby(['symbol','day']).y.mean().groupby('day').mean()`.
Thus each symbol contributes one per-day mean, and the day value is the unweighted mean of the symbols present that day. Event and placebo day series are then aligned and differenced only on common days. Variable symbol counts and event composition are direct code facts; their effect on the distribution and mean heterogeneity of `D_d` has not been quantified or shown to satisfy Assumption 2.2.

**S2 conclusion:** the source establishes that some dependent heterogeneous arrays admit valid block-bootstrap approximations under restrictive conditions. It does not establish that the Pi Shadow daily series meets those conditions. With fixed `L=5`, the block-length requirement is independently unmet. **NOT PROVEN / NOT VERIFIED.**

## 4. S3 — Randomisation and Monte Carlo test validity for the shift p-value

### Sources retrieved

- Wassily Hoeffding (1952), “The Large-Sample Power of Tests Based on Permutations of Observations,” *The Annals of Mathematical Statistics* 23(2), 169–192. DOI: [10.1214/aoms/1177729436](https://doi.org/10.1214/aoms/1177729436).
- George A. Barnard (1963), Monte Carlo test contribution/discussion, *Journal of the Royal Statistical Society, Series B* 25, p. 294. Its role as an early Monte Carlo test reference was verified through primary-paper citations and later literature; a standalone full text was not located.
- Julian Besag and Peter Clifford (1989), “Generalized Monte Carlo Significance Tests,” *Biometrika* 76(4), 633–642. DOI: [10.1093/biomet/76.4.633](https://doi.org/10.1093/biomet/76.4.633).
- Jesse Hemerik and Jelle Goeman (2018), “Exact Testing with Random Permutations,” *TEST* 27, 811–825. DOI: [10.1007/s11749-017-0571-1](https://doi.org/10.1007/s11749-017-0571-1). Full open-access paper retrieved.
- The Monte Carlo plus-one convention is also discussed in the permutation literature; the exactness claim depends on the transformation and exchangeability conditions, not on the arithmetic correction alone.

### What the theory establishes

Permutation/randomisation tests obtain validity when the null makes the observed data/statistic exchangeable over the relevant transformation scheme. Hemerik–Goeman give an exact result for a finite transformation group when the identity is included and the remaining transformations are sampled uniformly from the full group excluding the identity. Their extension for a subset of transformations requires a specific equivalence-class/representative condition; it is not a theorem for an arbitrary restricted subset of transformations.

Besag–Clifford address dependence in Monte Carlo samples generated by specially constructed Markov chains and give exact procedures for those constructions. That result does not make arbitrary dependent transformed statistics exchangeable. Barnard-style Monte Carlo tests likewise rely on the observed statistic and null-generated simulated statistics having the required exchangeable rank distribution.

### Match to the actual C implementation

The source code defines `NDAYS_TOT=212` and samples 200 offsets without replacement from `np.arange(3, NDAYS_TOT-2)`, i.e. offsets 3 through 209 (207 admissible offsets). The full circular-shift group on 212 days has 212 elements: identity plus 211 non-identity shifts. The implementation therefore samples from only 207 of the 211 non-identity shifts, excluding offsets 1, 2, 210 and 211. It is not uniform sampling from the full non-identity group required by the direct Hemerik–Goeman theorem. No proof is recorded that the restricted offsets form the required set of representatives of all statistic-equivalence classes under their extension.

There is a second structural issue. For each shift, the implementation drops event windows that cross the series boundary or lack valid prices. Consequently, the effective event/day set and the statistic's input can vary across shifts. This is not shown to be a common bijective group action on a fixed sample. The amendment also relies on approximate similarity of the shifted day's volatility distribution, while an exact randomisation result requires the relevant invariance/exchangeability property, not merely approximate similarity. Most whole-day offsets also change day-of-week alignment.

These are missing validity arguments, not proof of invalidity. The exact-test theorem cannot be invoked merely because the implementation uses `(1 + exceedances)/(S + 1)`.

**S3 conclusion:** the exact random-permutation literature has been retrieved. The actual restricted, partial, drop-window shift design has not been shown to satisfy its conditions. `p_C` remains **NOT PROVEN / NOT VERIFIED** as a randomisation p-value.

## 5. S4 — Does the invariance null imply the mean-zero null?

No general implication follows from the two null definitions as currently written.

- `H0_N` is a moment restriction: `E[D_d] = 0`.
- Candidate `H0_C` is a distributional invariance restriction: the joint law of future-return windows is invariant under the specified shifts, conditional on the realised event set and signal-time quantities.

Invariance under shifts does not by itself force a statistic's expectation to be zero. For example, an i.i.d. sequence with nonzero mean is invariant under circular shifts, while its sample/shifted mean has nonzero expectation. Conversely, a zero-mean sequence with time-varying variances can satisfy a mean-zero restriction while failing shift invariance. Thus neither null generally implies the other.

For the actual event-minus-placebo contrast, a link would require additional conditions—such as appropriate conditional balance/exogeneity and compatible event/placebo weighting and missing-window treatment. Those conditions are not specified or proved in the repository or by the cited randomisation theorem.

**S4 conclusion:** `H0_C` and `H0_N` are distinct. Their relationship is **NOT VERIFIED**; no equivalence or implication is claimed.

## 6. S5 — Conditional validity after adaptive selection and serial dependence

### Sources retrieved

- William Fithian, Dennis Sun and Jonathan Taylor (2014), “Optimal Inference After Model Selection,” arXiv:1410.2597, [https://arxiv.org/abs/1410.2597](https://arxiv.org/abs/1410.2597).
- Robert Lunde (2019), “Sample Splitting and Weak Assumption Inference For Time Series,” arXiv:1902.07425, [https://arxiv.org/abs/1902.07425](https://arxiv.org/abs/1902.07425). Full paper retrieved.

Fithian–Sun–Taylor formalise selective type-I error conditional on selection and develop results for exponential-family models. Their paper explicitly notes that time-series autocorrelation can prevent the independent data split used in the simplest sample-splitting justification. It is not a general theorem for dependent market time series.

Lunde directly studies sample splitting for time series under weak dependence. The main result controls the distance between conditional and independent-copy distributions **in probability**, under dependence-decay and estimator-stability assumptions. The stability theorem includes a deletion gap `i_n → infinity`. The paper explicitly distinguishes this on-average asymptotic validity from pathwise conditional validity.

### Match to P1

DL-030 requires every true-null p-value in cycle k to be super-uniform conditional on the complete pre-confirmation history. Lunde's result is relevant to the problem of dependent selection and inference, but it does not itself supply a finite-sample, pathwise conditional-super-uniform p-value for either the current moving-block bootstrap or the current shift statistic. Nor is the required deletion gap, dependence decay, estimator stability, or treatment of overlapping lookbacks established for the Pi Shadow workflow.

**S5 conclusion:** the literature supplies useful asymptotic theory for time-series sample splitting, but it does not prove the P1 conditional-validity premise for the current design. **NOT PROVEN / NOT VERIFIED.**

## 7. S6 — Binomial / Clopper–Pearson interpretation of calibration counts

C. J. Clopper and E. S. Pearson (1934), “The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial,” *Biometrika* 26(4), 404–413. Public original paper retrieved: [PDF](https://barestatistics.nl/uploads/1/1/7/9/11797954/clopper__pearson_1934.pdf); JSTOR stable record: [4615733](https://www.jstor.org/stable/4615733).

The original construction is based on a binomial count: a sample of n units with a common success probability p. In the repository, the a3 calibration code computes a one-sided Clopper–Pearson upper bound from k rejections among 200 shift runs. Each run also contains its own bootstrap Monte Carlo resampling.

The 200 offsets are sampled without replacement from a finite set of 207 possible offsets, and all shifted series are transformations of the same original observed dataset. If one conditions on the realized per-offset bootstrap outcomes, selecting 200 of 207 produces a finite-population (hypergeometric) count, not a binomial count. Without conditioning on those bootstrap outcomes, the shift-specific rejection probabilities need not be equal and the shifted series share the same source data; no i.i.d. Bernoulli model is established. Neither interpretation justifies the reported binomial Clopper–Pearson bound.

**S6 conclusion:** the recorded Clopper–Pearson upper bounds are not justified as binomial confidence bounds for a false-positive probability. This corrects the interpretation of the calibration diagnostic; it does not, by itself, invalidate or validate `p_C`.

## 8. S7 — Holm within a cycle, conditional on history

Sture Holm (1979), “A Simple Sequentially Rejective Multiple Test Procedure,” *Scandinavian Journal of Statistics* 6(2), 65–70. DOI: [10.2307/4615733](https://doi.org/10.2307/4615733). Original paper retrieved.

Holm's step-down procedure gives strong family-wise error control for any configuration of true hypotheses, without requiring independence among the p-values, provided each true-null input p-value is valid at its assigned level.

The conditional version needed by P1 follows by conditioning on any fixed realised pre-cycle history h. If every true-null p-value is super-uniform under the conditional law given h, Holm's within-cycle argument applies under that conditional law and gives conditional FWER at most `alpha_k`. If the `alpha_k` values are fixed before their respective cycles and the pathwise total satisfies `sum(alpha_k) <= alpha`, a union bound over cycles gives program-level T-FWER at most `alpha`.

**S7 conclusion:** the Holm-plus-union-bound logic in DL-030 is mathematically coherent conditional on the stated input-p-value premise. It does not create that premise or repair invalid/unverified input p-values.

## 9. Overall findings

| Area | Source-level result | Pi Shadow status |
|---|---|---|
| N / block bootstrap | Asymptotic validity exists under stationary or specified heterogeneous dependence conditions and growing block lengths | Fixed `L=5`; required assumptions and tail validity not established — **NOT PROVEN** |
| Heterogeneous daily series | Heterogeneous-array theory exists, but requires NED/mixing, moment and mean-homogeneity conditions | Exact `daily()` aggregation creates structural heterogeneity; conditions not established — **NOT VERIFIED** |
| C / shift test | Exact random-permutation theory exists for specified group/invariance and sampling constructions | Restricted shift subset, changing effective windows and missing invariance proof — **NOT PROVEN** |
| `H0_C` vs `H0_N` | No general implication | Relationship **NOT VERIFIED** |
| Adaptive conditional validity | Time-series sample-splitting theory is asymptotic and assumption-dependent; Lunde does not establish pathwise validity | P1 conditional super-uniformity **NOT PROVEN** |
| a3 Clopper–Pearson bounds | Exact binomial interval requires a binomial sampling model | Without-replacement finite shift sample; binomial interpretation unsupported |
| Holm + cycle budget | Strong within-cycle FWER under arbitrary dependence, then union bound across cycles | P1 logic supported **if** conditional input p-values are valid |

The assessment does **not** demonstrate that N or C is necessarily invalid. It demonstrates that the retrieved literature does not prove either current object valid under the implementation and assumptions actually recorded. No p-value object is selected. No formal T-FWER guarantee is established.

## 10. Governance and next step

- Owner authorization for public retrieval of S1–S7 was exercised within the stated scope.
- DL-030 is unchanged. P1 remains the accepted direction only.
- Draft 09 remains **PROPOSED — NOT APPROVED**.
- No alpha value/schedule, Kmax, stopping rule, window plan, S7 policy, p-value object, persistence, access, territory, architecture or production decision is made.
- No code, tests, simulations, market data, binary result archive, Lab, database, exchange, runtime or Production activity occurred in this review.

**Recommended next step:** prepare a bounded decision comparison of possible repairs to N and C and any alternative candidate that could satisfy P1's conditional-validity premise. That comparison must separate (a) a mathematically valid marginal p-value under a stated null from (b) conditional validity given the full adaptive history. It must not select or implement a p-value object; that decision remains Owner-reserved.
