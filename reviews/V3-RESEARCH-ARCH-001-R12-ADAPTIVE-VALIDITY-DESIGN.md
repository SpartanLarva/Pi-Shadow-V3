# V3-RESEARCH-ARCH-001-R12 — Adaptive design criteria under DL-030 / DL-031

**Date:** 2026-12-23  
**Author:** ChatGPT  
**Result:** **DESIGN REQUIREMENTS DEFINED — NO METHOD SELECTED**

## 1. Scope and controlling decisions

This analysis implements the Owner's clarification in DL-031. P1 remains the program-level T-FWER direction in DL-030: alpha is pre-allocated across cycles, each alpha_k is fixed before its cycle, and Holm is applied within a cycle. The accepted validity standard is now **asymptotic conditional validity in probability**, provided the asymptotic regime and assumptions are explicit, conditional on the complete pre-confirmation history, and empirically assessable where possible.

This is not permission to substitute marginal validity, unconditional calibration, or an average-over-histories guarantee for conditional validity. It is not approval of a p-value object or an implementation.

Scope is limited to repository evidence and the S1–S7 sources already retrieved under the Owner's authorization. No additional external retrieval, code, tests, simulations, market data, binary result artifacts, Lab, database, exchange, runtime or Production access occurred.

## 2. Operational meaning of asymptotic conditional validity

Let H_{k,n} denote the complete information available immediately before the confirmation data for cycle k are read. It includes the adaptive discovery/selection history, selected specification and all tuning choices made before confirmation. Let p_{k,n} be the p-value produced for a true null in that cycle.

A candidate method must state a sequence of data-generating regimes indexed by an effective information size n (or another explicitly defined asymptotic index) and establish a conditional super-uniformity statement of the form:

For every fixed u in (0,1) and every epsilon > 0,

P( P(p_{k,n} <= u | H_{k,n}) < u - epsilon ) -> 0

as the stated asymptotic index grows, under the method's stated assumptions.

This expresses that violations of conditional super-uniformity by more than an arbitrary epsilon become increasingly unlikely across histories. It is not enough to show that the unconditional rejection rate is near u, or that the conditional rejection rate is correct only on average.

The proof must address the actual level used. If alpha_k is a deterministic predeclared sequence, a fixed-u result at the relevant levels may suffice. If alpha_k is allowed to be history-dependent but fixed before confirmation, the argument must be uniform enough in u to cover that predictable random level. This note does not decide whether alpha_k is deterministic or history-adaptive.

For program-level T-FWER, the proof must also cover the number of cycles. If the number of cycles is fixed, the accumulation of per-cycle asymptotic errors must be justified for that fixed horizon. If the number of cycles grows with n, the method must provide rates or a uniform bound ensuring that the accumulated approximation error across cycles vanishes. K_max and the cycle schedule remain undecided.

## 3. Complete-history conditioning requirements

The conditioning history cannot be reduced to the immediately preceding window or to the selected feature alone. It must include all information that can influence:
- which candidate hypotheses are generated or retained;
- the selected specification, thresholds, horizons, feature/grammar choices and statistic;
- any parameter estimates or tuning rules;
- the timing and allocation of confirmation windows;
- prior confirmation outcomes and earlier cycle decisions;
- data reuse, overlapping lookbacks, serial dependence and any embargo/purge mechanism.

The proof must explain why, conditional on this complete history, the future confirmation statistic has the claimed asymptotic reference distribution. A specification being frozen before confirmation is necessary for clean lineage but is not, by itself, sufficient to remove dependence between history and confirmation observations.

If the procedure selects one specification from a growing or large candidate set using the history, the proof must cover that selection rule (or provide a uniform validity result over the relevant candidate class). Validity for a fixed, prespecified specification cannot simply be transferred to an adaptively selected one.

## 4. Data-adaptive parameters: allowed in principle, with a frozen rule

The Owner's direction is to avoid arbitrary fixed thresholds where relevant properties can be estimated from real data. That is compatible with DL-031, but only if the adaptation itself is part of the mathematical procedure.

For each data-adaptive parameter, the design must specify:
1. the empirical quantity estimated from available pre-confirmation data;
2. the estimator and its uncertainty/diagnostics;
3. the rule mapping the estimate to the parameter;
4. the asymptotic conditions under which that rule has the required behaviour;
5. the point at which the value is frozen;
6. how estimation uncertainty and parameter selection are included in the conditional-validity argument.

The confirmation outcomes must not be used to tune a parameter and then test the same confirmation outcomes as if the parameter had been fixed independently. If a method uses confirmation data for an update, it must explicitly account for that adaptivity in the validity proof.

### 4.1 Block length for an N-type bootstrap

Potential empirical inputs include dependence diagnostics for the day-level statistic, volatility/dependence regime indicators, effective sample size, and sensitivity of the result to plausible block lengths. A candidate selector may choose L_n from pre-confirmation data, but its rule must satisfy the relevant growing-block conditions (for example L_n -> infinity and L_n = o(sqrt(n)) for the cited Gonçalves–White result) and the selected dependence/moment assumptions.

The selector cannot choose L_n by searching for the most favourable confirmation p-value. Diagnostics for stationarity, weak dependence, heterogeneity and tail behaviour are evidence about assumptions, not proofs of them. The current fixed L=5 implementation is not validated by this proposal.

### 4.2 Separation/embargo and confirmation windows

Potential empirical inputs include autocorrelation/dependence decay, overlap of lookback and outcome windows, cross-symbol co-movement, and regime changes. A gap or embargo may be selected using pre-confirmation history, but the rule must have a justified asymptotic growth property and leave enough effective confirmation observations. The Lunde result is relevant to growing deletion gaps under weak dependence and stability conditions; it does not supply a ready-made gap formula for Pi Shadow.

A selected gap must be frozen before confirmation. The argument must state how much residual dependence across the split remains and why it is asymptotically negligible in the conditional law.

### 4.3 Other empirical thresholds

Thresholds for sufficiency, regime classification, missingness, heterogeneity or data-quality filters may be adaptive if their estimators and selection rules are specified in advance and their effect on the selected hypothesis family is included in the conditional-validity argument. They must not be tuned against confirmatory outcomes.

The statistical risk budget alpha is different: it is a normative error-tolerance choice under DL-030, not an empirical market parameter. It is not to be inferred from market data or automatically adjusted to improve discovery yield.

## 5. Candidate-path assessment

### N — moving-block bootstrap

A plausible research path is to replace fixed L=5 with a theoretically justified growing-block selector and to establish dependence/moment/heterogeneity conditions for the actual daily aggregation. The cited S1/S2 literature provides relevant asymptotic results for stationary or specified heterogeneous dependent sequences.

Remaining requirements:
- define the asymptotic regime and effective sample size for the actual day-level D process;
- justify the block-length selector and its rate;
- establish or transparently bound the impact of varying symbol counts, equal-weight daily aggregation and changing composition;
- prove the conditional bootstrap approximation given the complete adaptive history, not only marginal bootstrap consistency;
- account for any data-adaptive block-length selection in that conditional result;
- cover the cycle horizon and alpha_k schedule.

**Status:** viable as a research direction, not currently proven. Marginal block-bootstrap theory alone does not establish P1.

### C — shift/randomisation test

A possible redesign would need a formal conditional invariance null and a transformation scheme whose action and sampling satisfy a valid randomisation theorem. The transformation should operate on a common, fixed support, or any missing-window mechanism must itself be incorporated into a proved invariant design. The selected transformation family must preserve the relevant calendar/dependence structure and be valid conditional on the complete pre-confirmation history.

Empirical diagnostics may compare transformed and observed distributions, event/window retention, calendar composition, cross-sectional dependence and regime stability. Passing those diagnostics does not prove invariance.

**Status:** current C is not proven. A redesigned group-randomisation test remains a possible route only if the conditional invariance and transformation construction can be justified.

### Direct conditional or sequential method

A method derived from a conditional law given the complete history is conceptually aligned with P1. A sequentially valid construction may also be considered if a suitable theorem and assumptions can be established. The currently retrieved S1–S7 sources do not specify such a method for Pi Shadow, so this remains an open research direction rather than a candidate recommendation.

**Status:** not sufficiently specified to compare quantitatively or select.

## 6. Required evidence package before any method can be recommended

Each future candidate must provide all of the following:

| Gate | Required evidence |
|---|---|
| G1 — Estimand/null | Exact null, statistic, observational unit and target population/process |
| G2 — Asymptotic regime | What grows, what is held fixed, and how n is defined |
| G3 — Conditioning | Explicit complete pre-confirmation history and selected-specification mechanism |
| G4 — Theorem | Primary theorem/result with assumptions mapped one by one to the implementation |
| G5 — Adaptive tuning | Estimator, parameter-selection rule, freeze point and proof that tuning is included in validity |
| G6 — Conditional result | Conditional super-uniformity in probability, not merely marginal or unconditional calibration |
| G7 — Sequential accumulation | Validity for actual alpha_k levels and total cycle horizon; approximation errors controlled across cycles |
| G8 — Empirical diagnostics | Dependence, heterogeneity, regime, missingness, support and sensitivity diagnostics; limits explicitly stated |
| G9 — Failure behaviour | Predeclared stop/abstain behaviour when assumptions/diagnostics fail or effective information is insufficient |
| G10 — Lineage | Immutable record of inputs, code, parameters, selection history, confirmation boundary and result |

A candidate failing G1–G7 cannot be described as satisfying P1. G8–G10 are required for an auditable research workflow but cannot substitute for the theorem.

## 7. What remains Owner-reserved

This analysis makes no decision on:
- N, C or any alternative p-value object;
- a particular block-length, gap, embargo, window or sufficiency rule;
- numerical alpha, alpha_k schedule, K_max or stopping;
- S7 feedback class;
- persistence/source of truth, access-control or territory;
- architecture or implementation;
- any production decision.

The Owner's approval of asymptotic conditional validity does not approve any of these choices.

## 8. Conclusion and next step

DL-031 allows scientifically defensible asymptotic methods without imposing a finite-sample/pathwise guarantee. It does not lower the requirement to marginal calibration. The central target remains a conditional result given the complete adaptive history, with a clearly stated asymptotic regime and assumptions.

The most promising next technical investigation is to determine whether a growing-block N route can satisfy both (a) the cited marginal bootstrap conditions and (b) a time-series sample-splitting argument that yields conditional validity in probability given the complete history. This should be compared with the cost and feasibility of a redesigned C invariance test. No method is selected here.

**No code, tests, simulations, data access, implementation, or Production activity is authorized or performed by this analysis.**
