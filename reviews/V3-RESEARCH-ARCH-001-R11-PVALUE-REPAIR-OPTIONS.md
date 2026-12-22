# V3-RESEARCH-ARCH-001-R11 — P1 p-value repair options

**Date:** 2026-12-22  
**Owner:** ChatGPT (bounded evidence/design comparison)  
**Result:** **OPTIONS MAPPED — OWNER DECISION REQUIRED BEFORE GUARANTEE STANDARD OR METHOD SELECTION**

## 1. Scope

This note follows the completed S1–S7 primary-source assessment. It uses only:
- the repository's existing EXP-0002 source and evidence;
- Draft 09 and DL-030;
- the primary sources already retrieved under the Owner's S1–S7 authorization.

No further external retrieval was performed. No code, tests, simulations, market data, binary result archives, Lab, database, exchange, runtime or Production resources were accessed. No p-value object is selected or implemented.

The controlling target remains DL-030: program-level T-FWER, `alpha_k` fixed before cycle k with `sum(alpha_k) <= alpha`, and Holm within each cycle. Its premise is conditional super-uniformity of each true-null cycle-k p-value given the complete pre-confirmation history.

## 2. The bottleneck common to every candidate

The literature assessment separates two levels that must not be conflated:

1. **Marginal validity:** a p-value is valid for a fixed specification under its own stated null.
2. **P1 conditional validity:** that p-value remains super-uniform under the conditional law given the complete history available before the confirmation read, including the adaptive specification-selection history.

Repairing a marginal test does not automatically repair the second property. This is the main design constraint.

## 3. Candidate path N — repair the mean/bootstrap route

### What could be repaired

The current N implementation has a recognisable moving-block-bootstrap structure, but fixed `L=5` does not match the growing-block asymptotic conditions in Künsch (1989), Liu–Singh (1992), or Gonçalves–White (2002). A future N design could be evaluated against:
- a block-length sequence `L_n` increasing with sample size and remaining small relative to n (Gonçalves–White's stated distributional result requires `L_n → infinity` and `L_n = o(sqrt(n))));
- the moment and dependence conditions (NED/mixing rates) needed by the selected theorem;
- a direct assessment of the exact equal-weight daily aggregation and the time-varying means induced by changing symbol/event composition;
- the heterogeneity control in Gonçalves–White Assumption 2.2;
- finite-sample and tail-probability behaviour of the actual non-studentised, centred two-sided p-value, not only consistency of a variance estimator.

This is a possible marginal-inference repair path, not a result that a particular block-length selector or numerical rule has been validated.

### What it would not solve by itself

Even if the N bootstrap were shown asymptotically valid for a fixed specification, that would not establish validity conditional on the complete adaptive history. A confirmation window can remain dependent on the discovery/selection history.

Lunde (2019) gives a possible conceptual bridge: time-series sample splitting with a growing deletion gap and suitable weak-dependence/stability conditions can make conditional and independent-copy distributions approach one another in probability. But that is an asymptotic, on-average result; it is not pathwise conditional validity. It also does not directly validate this bootstrap p-value or the actual Pi Shadow windows.

**Assessment:** N is potentially repairable for marginal asymptotic inference, but the P1 conditional premise remains a separate unresolved problem. No evidence currently supports declaring N valid.

## 4. Candidate path C — redesign the shift test as a genuine conditional randomisation test

### What could be repaired

Hemerik–Goeman (2018) provide exact random-permutation results when the null gives the required invariance and the sampled transformations follow the theorem's group/equivalence-class construction. In principle, a redesigned C test could be assessed against:
- a precise formal null;
- a finite transformation group acting on a fixed, complete data object;
- inclusion of the identity transformation;
- uniform sampling from the full non-identity group, or a proved equivalence-class/representative construction;
- the same statistic and support under every transformation;
- an explicit argument that the invariance holds conditional on the full pre-confirmation history, not merely marginally or conditional on the event set.

This would be a different, explicitly justified randomisation design—not a cosmetic correction to the plus-one formula.

### What it would not solve by itself

The current design samples 200 of 207 restricted offsets rather than uniformly from all 211 non-identity offsets in the 212-day cyclic group. It also drops shifted windows at boundaries and for missing data, so the effective event/day set varies. No equivalence-class condition or conditional-history invariance proof exists. The current `p_C` therefore cannot be treated as an exact randomisation p-value.

Even a valid marginal randomisation test under a well-defined `H0_C` would not automatically satisfy P1. The invariance itself must hold under the conditional law given the full pre-confirmation history.

**Assessment:** C has a clear mathematical route to exactness in principle, but the current construction does not meet the demonstrated theorem conditions. A valid redesign would require a new null and transformation design, not merely changing the number of shifts.

## 5. Alternative path — a directly conditional test

A third route would construct the p-value from a justified conditional law of the confirmation data given the complete pre-confirmation history. Conceptually, that directly targets P1 rather than trying to infer it from marginal calibration.

However, none of the S1–S7 sources establishes such a conditional model for the current market process. The retrieved Fithian–Sun–Taylor work is selective inference in exponential-family models; Lunde supplies asymptotic time-series sample-splitting results in probability, not a ready-made conditional p-value for Pi Shadow. A concrete conditional model, sequentially valid test or e-process would require further source research and its own assumptions/validity proof. This note does not nominate one.

**Assessment:** conceptually aligned with P1, but not specified or supported enough to be a current candidate.

## 6. Comparison

| Candidate | Potential marginal validity route | Main unresolved P1 issue | Current status |
|---|---|---|---|
| N — block bootstrap | Growing-block asymptotic bootstrap under verified dependence, moment and heterogeneity assumptions | Dependence of confirmation data on complete adaptive history; asymptotic-in-probability versus pathwise requirement | Current `p_N` NOT PROVEN |
| C — group randomisation | Exact finite-group randomisation under a proved conditional invariance and valid transformation sampling | Invariance must hold conditional on the complete history; current restricted/drop-window design does not meet demonstrated conditions | Current `p_C` NOT PROVEN |
| Direct conditional test | Derive p-value from the actual conditional law given the full history | No such model/test or matching primary validity proof has been specified | Not yet a concrete candidate |

None of these comparisons selects an inferential method. The evidence supports only that N and C need substantive redesign/justification, and that marginal validity is not sufficient for P1.

## 7. Owner-reserved clarification exposed by the source review

DL-030 states that p-values must be valid conditionally on the full pre-confirmation history, but does not explicitly say whether the required guarantee is:

- **A. Finite-sample/pathwise conditional super-uniformity:** for almost every realised pre-confirmation history, the conditional rejection probability is bounded by the nominal level; or
- **B. Asymptotic conditional validity in probability:** the conditional distribution approaches a valid reference distribution in probability as the relevant sample sizes/gaps grow, with an on-average asymptotic guarantee of the type studied by Lunde.

These are not interchangeable. Lunde's result supports B under its assumptions, but explicitly does not establish A. Treating B as sufficient for DL-030 would change or qualify the meaning of the accepted guarantee. ChatGPT must not silently make that interpretation.

**Recommendation:** retain the current DL-030 wording and do not weaken it to an on-average asymptotic guarantee without explicit Owner approval. Until clarified, no current p-value should be described as satisfying P1.

## 8. Next action

The next action is an Owner decision on the required strength of the conditional-validity premise (A or B above). Once clarified, ChatGPT can define the next bounded evidence/design task without selecting a method prematurely.

No p-value object, inferential procedure, alpha value/schedule, Kmax, stopping rule, window plan, S7 policy, persistence, access, territory, architecture or production decision is made in this note. DL-030 remains unchanged.
