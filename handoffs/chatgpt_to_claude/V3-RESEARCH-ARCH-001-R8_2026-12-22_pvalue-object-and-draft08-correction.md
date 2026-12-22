# V3-RESEARCH-ARCH-001-R8 — P1 p-value object specification and Draft 08 correction

**Task ID:** V3-RESEARCH-ARCH-001-R8  
**Priority:** P0  
**Owner:** Claude (append-only Draft 08 and Channel B report); ChatGPT (independent review); Owner (reserved source-access decision)  
**Base:** `review/V3-RESEARCH-ARCH-001-R7-independent-review` at `cdce647e0256fbbb1879699b6068093e09a69b61`  
**Governing decision:** DL-030 (P1 direction only)

## 1. Objective

Resolve the documentation ambiguity exposed by R7 without selecting a p-value method or claiming validity that has not been established. Produce an append-only Draft 08 that formally specifies both existing candidate p-value objects and their assumptions, maps the assumptions to current repository evidence, corrects the earlier false statement that no calibration records exist, and identifies the primary evidence needed to assess the unresolved statistical claims.

## 2. Context and independent-review qualifications

R7's accepted verdict is **NOT PROVEN / NOT VERIFIED**. Neither candidate p-value is established as conditionally super-uniform under the real null and the full pre-confirmation history. No invalidity is demonstrated.

R7 identifies:
- the nominal moving-block bootstrap p-value for the unstratified day-level mean difference;
- the shift-calibrated `p_cal` based on shifted future-return windows and a stratified statistic;
- tracked a1/a2/a3 calibration records that were missed in Drafts 0.2–0.7 and R1;
- no evidence of a confirmation-window p-value or adaptive-selection conditional validity.

The independent R7 review (PASS WITH LIMITATIONS) adds two precise qualifications:
1. Numerical disagreement between two p-values does **not** imply that at most one can be valid for the same null. Both could be valid (with different conservativeness); the unresolved issue is the formal null and assumptions attached to each construction.
2. Dependence among shifted statistics undermines an ordinary binomial/Clopper–Pearson interpretation if treated as independent Bernoulli replications, but does not by itself invalidate a randomization/shift p-value. Such validity would require a suitable invariance/exchangeability argument for the actual transformation scheme. This is NOT VERIFIED.

## 3. Scope and required content

Create Draft 08 as a new append-only file, preserving Drafts 01–07 unchanged. The exact filename must follow the existing sequence and naming convention, e.g. `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_08.md`.

Draft 08 must:

### A. Define the two candidate p-value objects separately

For each candidate, state:
- the exact statistic and observational unit;
- the formal null hypothesis being tested, including what population/conditioning the null refers to;
- the p-value construction and finite-sample resolution;
- the source paths and exact implementation/protocol references;
- what the method does not test.

Do not force the two constructions into a common null unless repository evidence justifies that equivalence.

### B. State validity assumptions explicitly

For each candidate, separate the assumptions needed for:
- marginal super-uniformity under its stated null;
- conditional super-uniformity given the full P1 pre-confirmation history;
- any dependence, stationarity, weak-dependence, exchangeability, invariance, window-separation, or selection assumptions;
- any Monte Carlo/randomization approximation and finite-sample correction.

For `p_cal`, distinguish clearly:
1. validity of the shift/randomization p-value itself;
2. interpretation of the empirical rejection count as a binomial estimate with a Clopper–Pearson interval;
3. marginal calibration versus conditional validity under adaptive selection.

Do not state that dependence between shifted values alone invalidates the randomization p-value. Do not state that the transformation scheme is valid without a demonstrated invariance/exchangeability argument.

### C. Evidence map

For every material assumption, classify the repository evidence as one of:
- DIRECTLY SUPPORTED;
- CONTRADICTED;
- PARTIALLY SUPPORTED / DIAGNOSTIC ONLY;
- NOT VERIFIED / NO EVIDENCE.

Use R7 and the tracked a1/a2/a3 records accurately. Explicitly correct the previous claim that no calibration result is recorded. State that:
- a1/a2 records exist and their null constructions failed their recorded checks;
- a3 passed its own pre-registered diagnostic rule;
- a3 does not establish real-null validity or conditional validity under the P1 history;
- the earlier calibration evidence is not to be deleted or rewritten.

### D. Primary evidence requirements

Identify the primary statistical source material needed to assess each theoretical claim (e.g. moving-block bootstrap validity under the exact dependence/stationarity conditions, randomization/shift-test validity under the exact transformation design, and conditional validity under adaptive selection).

For each source requirement, state the theorem/result needed and the assumptions that must be matched to the V3 design. Repository summaries or secondary citations must not be presented as primary proof.

**Do not retrieve external sources in this task.** The decision whether to provide primary sources or explicitly authorize external retrieval remains Owner-reserved. Record the evidence gap and stop there.

### E. P1 status and boundaries

Preserve DL-030 exactly. State that P1 remains the selected direction, but no p-value object has yet been selected as the P1 implementation and no formal T-FWER guarantee is established. Do not select nominal bootstrap versus `p_cal`.

Do not choose alpha, alpha_k, K_max, stopping, windows, S7 feedback, number of shifts, persistence, access, territory, architecture, or production policy. Do not implement the confirmatory pipeline.

## 4. Restrictions

- Documentation and repository-evidence review only.
- No code changes, tests, script execution, simulation, benchmarks or runtime experiments.
- No market data, event table, binary archives, guarded data or raw data access.
- No external retrieval, internet research, Lab, database, exchange or Production access.
- Do not edit or overwrite Drafts 01–07, earlier reports/reviews, source code, calibration records or DL-030.
- Preserve historical evidence and lineage.
- Do not treat empirical diagnostics as proof of super-uniformity.
- Do not make an Owner-reserved source-access or inferential-method decision.

## 5. Deliverables

1. New append-only Draft 08.
2. New Channel B report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R8-REPORT.md`.

The report must follow `handoffs/templates/REPORT_TEMPLATE.md`, identify all changed paths, cite the source lines used, describe the evidence map and unresolved assumptions, state tests as NOT RUN, and recommend one next action.

## 6. Acceptance criteria

1. Drafts 01–07 and all prior reports/reviews are byte-for-byte unchanged.
2. Nominal bootstrap and `p_cal` are separately and accurately defined, with formal nulls not conflated.
3. Marginal and conditional validity assumptions are distinguished for each method.
4. Shift/randomization validity is separated from binomial/Clopper–Pearson calibration-count interpretation.
5. The R7 review correction about two p-values is incorporated: numerical disagreement alone does not establish that one is invalid.
6. The earlier “no calibration recorded” statement is corrected; a1/a2/a3 records are accurately characterized and preserved.
7. No primary-source retrieval or Owner-reserved decision is made.
8. No formal validity claim is upgraded; P1 remains conditional and p-value selection remains unresolved.
9. No prohibited code, test, simulation, data, runtime or Production activity occurs.
10. The full diff is reviewed and only the two deliverables are added.

## 7. Required verification

- Record task base and execution HEAD.
- Read only the relevant text sources and evidence.
- Cite exact paths and line ranges in Draft 08/report where possible.
- Confirm the full diff contains only Draft 08 and the new R8 report.
- Report all checks actually run; tests are NOT RUN.
- Push only this task branch under DL-016; do not publish to `main` or `development/v3-build`.

**Stop condition:** If a required theoretical conclusion depends on primary literature or unavailable data, mark it NOT VERIFIED, state the exact source/evidence needed, and stop. Do not infer or manufacture a validity argument.
