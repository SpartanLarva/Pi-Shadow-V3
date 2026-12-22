# V3-RESEARCH-ARCH-001-R8 — Independent review

**Review date:** 2026-12-22  
**Reviewed task commit:** `f2c17330d782640f919d925bd90f081abe6610a1`  
**Task execution HEAD:** `6e1e353520e41951e75ef8e4c2a1e77274199eab`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R8-independent-review`  
**Verdict:** **PASS WITH LIMITATIONS**

## 1. Scope and method

This is an independent review of R8's completion report, Draft 0.8, and the tracked text sources material to its statistical descriptions. The review used the GitHub commit and repository text only. No scripts, tests, simulations, market data, event table, binary artifacts, Lab, database, exchange, runtime or Production systems were accessed. No external literature was retrieved.

The GitHub comparison from execution HEAD `6e1e353520e41951e75ef8e4c2a1e77274199eab` to reviewed commit `f2c17330d782640f919d925bd90f081abe6610a1` confirms one commit ahead and exactly two added files:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_08.md`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R8-REPORT.md`

The reviewed source material included Draft 0.8, the R8 task, the R8 report, Draft 0.7, the R7 independent review, EXP-0002 protocol v1.1 and amendments a1/a2/a3, `exp0002_primary.py`, `exp0002_a3_report.py`, `exp0002_a3_run.py`, and the tracked a1/a2/a3 calibration and primary result text files.

The central conclusion is accepted: **NOT PROVEN / NOT VERIFIED**. Neither N nor C is established as marginally valid under its intended real-data null, and neither is established as conditionally super-uniform given the complete P1 pre-confirmation history. No invalidity is demonstrated. DL-030 remains a direction decision only; no p-value object is selected and no formal T-FWER guarantee is established.

## 2. Findings

### R8-R01 — The plus-one adjustment is described too strongly as an exact-test form
**Severity: MEDIUM — correction required.**

Draft 0.8 §4.9.4, row N5, describes the `+1` convention in the nominal bootstrap calculation as “the exact-test form.” The source code does use
`(1 + #{|m-o| >= |o|}) / (B+1)`, but the plus-one adjustment alone does not make a bootstrap p-value an exact test. Exact randomization-test validity depends on a valid null resampling/randomization scheme and the required exchangeability or invariance argument. The moving-block bootstrap resamples from the empirical day series; the R8 evidence map correctly leaves its theoretical validity unverified.

**Required wording correction:** describe this as a plus-one Monte Carlo adjustment (including that it prevents a zero reported p-value), and explicitly state that it does not establish finite-sample exactness or validity for N. Keep N4 and the relevant theoretical claims NOT VERIFIED.

This is a documentation correction only. It does not establish that N is invalid.

### R8-R02 — The a1/a2 evidence is not proof that the population mean-zero null was false
**Severity: LOW — qualification required.**

Draft 0.8 §4.9.4, row N6, says that the shifted series had nonzero mean D and therefore “H0_N did not hold there.” The tracked a1/a2 records do show materially nonzero *recorded averages* of the shifted D values and failures of their pre-registered null-similarity checks. Those facts support the conclusion that a1/a2 are not useful calibration evidence for N under the intended mean-zero null.

However, a finite collection of observed shifted-series means does not, by itself, prove that the population-level expectation in H0_N is nonzero. The report's broader statement that the a1/a2 constructions failed their recorded checks is supported; the stronger population-null wording should be softened.

**Suggested wording:** “The recorded shifted-series means were materially displaced from zero and the constructions failed their pre-registered checks; these runs therefore do not provide calibration evidence for N under H0_N.” This preserves the evidence without claiming more than it establishes.

### R8-R03 — Object separation and recorded calibration correction
**Severity: INFO — accepted.**

The separation of N-U, N-S and C is materially clearer than in R7. The source review supports the following:
- `exp0002_primary.py` implements the unstratified day-level nominal statistic; the a3 report also computes a stratified nominal statistic and reports the unstratified result as secondary.
- The a3 primary `p_nominal` and `p_cal` use the stratified day-level statistic.
- The shift implementation fixes the event/signal quantities and shifts future-return windows by a common whole-day offset across symbols and BTC for each shift.
- The shift set is 200 offsets sampled without replacement from the 207 values in `np.arange(3, NDAYS_TOT - 2)`, with the identity shift separately represented as shift 0.
- The a1/a2/a3 calibration records exist. a1/a2 failed their recorded checks; a3 passed its own pre-registered diagnostic rule.
- The recorded a3 rejection counts 11, 8, 11 and 10 of 200 concern the nominal bootstrap p-value under the constructed shift null. They are not a rejection-rate diagnostic for `p_cal`.
- The a3 diagnostic does not establish real-null validity or conditional validity under adaptive P1 history.

The document correctly withdraws the R7 implication that numerical disagreement means at most one p-value can be valid. It also correctly separates shift/randomization validity from the binomial/Clopper–Pearson interpretation and from marginal versus conditional validity.

### R8-R04 — The shift-test validity gap is appropriately left open
**Severity: INFO — accepted.**

The candidate invariance null for C is visibly labelled as a formalisation written in R8, not as a null already specified by the registered amendment. The document identifies the restricted shift set, partial transformation, dropped windows and calendar structure as issues requiring an actual invariance/exchangeability argument. It does not claim that dependence among shifted statistics alone invalidates C, and it does not claim C is valid.

The recorded resolution floor of 1/201 is correctly identified as a design constraint, not as a selected alpha schedule or a method decision. The P1 boundary is preserved.

## 3. Overall assessment

R8 meets its principal objective and the task's acceptance criteria, with the two wording qualifications R8-R01 and R8-R02.

**PASS WITH LIMITATIONS.** Draft 0.8 accurately separates the candidate p-value objects, records the calibration evidence that earlier drafts missed, distinguishes randomization validity from binomial diagnostic interpretation, and preserves the conditional status of P1. The two corrections above should be carried into the next append-only revision before the wording is reused as a settled statistical description. Drafts 01–08 and the R8 report should not be overwritten as part of this review.

No formal validity claim is upgraded. The theoretical claims in §4.9.6 remain NOT VERIFIED pending the Owner-reserved source-access decision and a later bounded assessment of primary evidence.

## 4. Recommended next action

Make the two targeted wording corrections in the next append-only draft, without changing DL-030 or selecting a p-value. After that, obtain the Owner's decision on whether to provide the primary sources listed in §4.9.6 or explicitly authorise their retrieval; only then should a bounded theory-assessment task begin.

## 5. Verification

- Git comparison: execution HEAD to R8 completion commit — exactly two added files, one commit ahead.
- Reviewed the full R8 report and the relevant Draft 0.8 sections and source text listed in §1.
- Tests/scripts/simulations: **NOT RUN**.
- Market data, event table, binary artifacts, Lab, databases, exchanges, runtime and Production: **NOT ACCESSED**.
- External literature retrieval: **NOT PERFORMED**.
