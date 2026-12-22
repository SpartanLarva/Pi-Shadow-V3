# V3-RESEARCH-ARCH-001-R7 — Independent review

**Review date:** 2026-12-22  
**Reviewed task commit:** `e94c77167251047194f2685f2c8a8e8e0d1478b2`  
**Task base:** `e286ce9f8675d15f38005315a5584082d788e60f`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R7-independent-review`  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and method

This is an independent review of Claude's R7 report and the material source claims that determine its conclusion. The review was limited to repository text and GitHub source content. No scripts, tests, simulations, market data, binary artifacts, Lab, database, exchange, runtime or Production systems were accessed. No external literature was retrieved.

The task branch comparison from R7 base `e286ce9f8675d15f38005315a5584082d788e60f` to report commit `e94c77167251047194f2685f2c8a8e8e0d1478b2` confirms exactly one added file:
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R7-REPORT.md`

The report's central verdict is accepted: **NOT PROVEN / NOT VERIFIED**. The report does not demonstrate invalidity, and the repository evidence does not establish conditional super-uniformity of either candidate p-value given the full pre-confirmation history. The existing EXP-0002 result cannot presently support P1's formal T-FWER guarantee as an established guarantee.

## 2. Findings

### R7-R01 — Two p-value constructions and their nulls are not yet bound to the P1 test object
**Severity: HIGH — accepted.**

The report correctly identifies:
- the nominal moving-block bootstrap p-value for the unstratified day-level mean difference; and
- the shift-calibrated `p_cal` based on shifted future-return windows and the stratified statistic.

The code and protocol amendments show materially different constructions. The report correctly treats their null hypotheses as distinct and notes that DL-030 does not identify which p-value object is intended for a P1 specification.

**Correction to report wording:** F2 says, in effect, that at most one of the two p-values can be valid for the same null. That implication is not justified. Two different procedures can both yield valid (possibly differently conservative) p-values for the same null. Their observed numerical disagreement does not establish that one is invalid. The supported conclusion is narrower: the two reported values arise from different constructions/statistics and their relationship to a common formal null has not been specified or established. This is a non-blocking correction for the next document; it does not change the R7 verdict.

### R7-R02 — Existing calibration evidence was missed in earlier drafts
**Severity: HIGH — accepted.**

The report identifies tracked a1/a2/a3 calibration records and correctly distinguishes:
- a1/a2 null constructions rejected by their recorded checks; and
- a3 passing its own pre-registered diagnostic rule.

The a3 result is not proof of validity under the real market null and does not address conditional validity after adaptive selection. The statement in Drafts 0.2–0.7 and the R1 report that no calibration result is recorded is inaccurate and must be corrected in a later append-only draft. R7 appropriately did not edit historical drafts.

### R7-R03 — Conditional validity remains unestablished
**Severity: CRITICAL to the P1 guarantee — accepted.**

The required premise is conditional super-uniformity for every true-null p-value given the complete pre-confirmation history, not merely marginal calibration on one constructed null. The inspected EXP-0002 material is a single hand-registered discovery-window analysis. No confirmation-window p-value or adaptive-selection validity evidence was found in the reviewed material.

Accordingly, P1 remains conditional. Holm's validity cannot repair invalid or unverified input p-values.

### R7-R04 — Clopper–Pearson interpretation and shift-test validity must be separated
**Severity: MEDIUM — qualification required.**

The report is right to question a binomial/Clopper–Pearson confidence-bound interpretation if the 200 shifted statistics are treated as independent Bernoulli replications when they are transformations of one observed series. The independence premise is not established by the repository evidence.

However, dependence among shifted statistics does **not by itself** show that a shift/randomization p-value is invalid. A randomization test can obtain validity from a suitable invariance/exchangeability argument over a transformation orbit; it does not generally require the transformed statistics to be independent draws. Whether the particular a3 construction (selected circular offsets, retained event set and future-return windows) satisfies an appropriate group/invariance or exchangeability condition is **NOT VERIFIED**. The next document must distinguish:
1. validity of the observed `p_cal` as a randomization/shift p-value;
2. the separate binomial interpretation of the empirical rejection count and its Clopper–Pearson bound; and
3. marginal versus conditional validity given the P1 pre-confirmation history.

This is a qualification, not evidence that `p_cal` is valid or invalid.

### R7-R05 — Resolution floor is a real design constraint, not a decision
**Severity: MEDIUM — accepted.**

Given the stated formula and 200 shifts, the minimum attainable `p_cal` is 1/201. Holm's first-step threshold is `alpha_k/m_k`; therefore resolution may prevent rejection for some future alpha allocations and family sizes. The report correctly does not select alpha, `alpha_k`, family size or number of shifts. This constraint should remain visible in subsequent design work.

### R7-R06 — Source review boundary and no-test statement
**Severity: INFO — accepted.**

The report distinguishes direct source facts, arithmetic on recorded text values, assumptions and unverified claims. It reports no tests or script execution. The review found no basis to upgrade any theoretical bootstrap or shift-validity claim without primary statistical sources and a formal argument.

## 3. Overall assessment

R7 meets its evidence-review objective and acceptance criteria with the qualifications R7-R01 and R7-R04 above. Its main conclusion is sound:

**NOT PROVEN / NOT VERIFIED.** Neither candidate p-value is established as conditionally super-uniform under the real null and the full adaptive pre-confirmation history. No invalidity is demonstrated. P1 remains the Owner-approved direction in DL-030, but its formal T-FWER guarantee is not established.

The report's identified documentation error (missing calibration records) is material and should be corrected in the next append-only workflow draft. Do not edit Drafts 01–07 or overwrite R7.

## 4. Recommended next action

Proceed with a bounded documentation/evidence task to define the candidate P1 p-value objects without choosing between them:
- define the formal null and statistic for the nominal bootstrap and `p_cal`;
- state the assumptions needed for marginal and conditional super-uniformity, including the adaptive history;
- map each assumption to repository evidence, contradiction or an explicit evidence gap;
- distinguish shift/randomization validity from the binomial/Clopper–Pearson calibration diagnostic;
- correct the inaccurate “no calibration recorded” statement in the next append-only draft;
- list the primary source material needed for any theoretical claims.

Do not retrieve external sources, select a p-value, alter DL-030, choose alpha parameters, access guarded data, or implement a confirmatory pipeline in that task. Any decision to obtain primary sources remains Owner-reserved.

## 5. Verification

- Git comparison: R7 base to R7 completion commit — one added report file only.
- Source text inspected for `protocols/exp0002_primary.py`, `protocols/exp0002_a3_report.py`, `protocols/EXP_0002_H1_amendment_a3.md`, `protocols/EXP_0002_H1_protocol_v1_1.md`, and Draft 07.
- Tests/scripts/simulations: **NOT RUN**.
- Market data, binary artifacts, event table, Lab, databases, exchanges, runtime and Production: **NOT ACCESSED**.
- External literature retrieval: **NOT PERFORMED**.

