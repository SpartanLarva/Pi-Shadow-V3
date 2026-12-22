# V3-RESEARCH-ARCH-001-R7 — P1 bootstrap p-value validity review

**Task ID:** V3-RESEARCH-ARCH-001-R7  
**Priority:** P0  
**Owner:** Claude (evidence/source review and Channel B report); ChatGPT (independent review)  
**Base:** `review/V3-RESEARCH-ARCH-001-R6-independent-review` at `7b74e115aecd6d64d1571acc4734f6fe4d542ec8`  
**Owner decision:** DL-030 (P1 selected as the initial confirmatory error-control direction)

## 1. Objective

Determine, from the existing repository evidence and actual source/data flow, whether the current block-bootstrap p-value implementation can support the conditional p-value validity required by the Owner-approved P1 procedure:

- target: program-level T-FWER;
- procedure: pre-allocate alpha across cycles (`alpha_k` fixed before cycle k, with `sum(alpha_k) <= alpha`) and apply Holm within each cycle;
- required premise: each cycle-k true-null p-value is valid conditionally on the full information available before cycle-k confirmation data are read.

P1 is selected as the direction. **The validity of the existing p-value is not established by that selection.** This task must determine what the repository evidence supports, not make the p-value valid by assertion.

## 2. Context

Draft 0.7 §4.4 identifies P1 as pre-allocated alpha across cycles plus Holm within each cycle. Its guarantee is conditional on valid true-null p-values. Draft 0.7 §0.1.2, §4.4.3, §4.8 and §11 explicitly state that the current block-bootstrap p-value validity is NOT PROVEN.

The currently documented implementation is in `protocols/exp0002_primary.py`:

- `boot(X, rng)` uses moving blocks with L=5 and B=10,000;
- it computes `p=(1 + #{|m-o| >= |o|})/(B+1)`;
- the sample unit is the day-level difference series built by `daily(e) - daily(placebo)`;
- the script has `real`, `plant` and `null` modes, with the null/plant modes applying random signs to the outcome values.

These are initial source observations, not conclusions about statistical validity. Verify them against the live source and trace the actual producers, callers and consumers before relying on them.

## 3. Scope

1. Read the current source for the p-value implementation and trace its complete in-repository producer → data transformation → statistic → p-value → result/consumer path.
2. Identify the exact inferential object:
   - observational unit and aggregation;
   - statistic and null hypothesis actually tested;
   - bootstrap resampling scheme, centering, tail calculation, finite-sample correction, block length, replicate count and random-seed handling;
   - how event and placebo rows are formed and selected before the statistic is calculated.
3. Inspect the existing `null` and `plant` modes and the relevant EXP-0002 protocol/evidence to establish what they do and do not represent. Distinguish a synthetic sign-randomization diagnostic from a justified null data-generating process.
4. Assess the exact P1 premise: conditional super-uniformity of each true-null p-value given the **full pre-confirmation history**, including any prior discovery/selection, earlier cycle outcomes and choices, and parameter/specification selection.
5. Separate:
   - what is directly established by source and repository evidence;
   - what follows only under stated statistical assumptions;
   - what is NOT PROVEN or NOT VERIFIED;
   - any evidence of a concrete defect or invalidity.
6. State whether the current implementation can presently support P1's formal T-FWER claim. If not, specify the smallest next evidence/proof/diagnostic task that would resolve the uncertainty. Do not select or implement a replacement method.

## 4. Restrictions

- Evidence/source review only. **No code changes, no tests, no script execution, no synthetic simulation, no benchmark and no runtime experiment.**
- Do not read, copy, inspect or process market-data files, guarded data, raw data or binary artifacts.
- No access to Lab, databases, exchanges, runtime systems or Production.
- No external literature retrieval or web research in this task. Use only repository material already present; clearly identify where its literature summaries are not primary proof.
- Do not change the P1 decision, inferential target, alpha value, alpha schedule, K_max, stopping rule, S7 feedback class, windows, persistence, access policy, territory, architecture or production policy.
- Do not claim that a p-value is valid merely because a simulation or a finite set of tests would pass. Do not conflate marginal calibration with the conditional validity required by P1.
- Preserve all historical evidence and files. Do not edit Drafts 01–07 or earlier reports/reviews.

## 5. Expected deliverables

One Channel B report only:

`handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R7-REPORT.md`

The report must include the exact source paths and relevant function/line references, the traced data flow, the inferential/null definition, the p-value construction, the P1 assumption assessment, findings with severity, limitations, and one recommended next action. Use the existing `handoffs/templates/REPORT_TEMPLATE.md`.

## 6. Acceptance criteria

1. The source path is traced from event/placebo construction through daily aggregation and p-value generation to the result consumer; no caller or producer is assumed.
2. The exact implemented p-value formula and resampling mechanism are stated accurately from source.
3. The actual null represented by the statistic and by the existing `null` mode is distinguished; no unsupported null interpretation is introduced.
4. The P1 conditional-validity requirement is stated precisely and compared against the evidence, including selection/history conditioning.
5. The verdict is explicit: VALIDITY ESTABLISHED, INVALIDITY DEMONSTRATED, or NOT PROVEN / NOT VERIFIED. Use the last category if the repository cannot establish the premise.
6. Any empirical or theoretical limitation is stated without promoting diagnostics to proof.
7. No prohibited code, test, data, runtime, external retrieval, Lab, database, exchange or Production activity occurred; tests are reported as NOT RUN.
8. Only the Channel B report is added by task execution; prior evidence and Drafts 01–07 remain unchanged.

## 7. Required verification

- Record the task base and execution HEAD.
- Inspect source and evidence using read-only Git operations.
- Record exact source paths and line ranges supporting each material claim.
- Review the complete staged diff before committing.
- Report all commands/checks actually run. Do not report tests as run.
- Push only this task branch under DL-016; do not publish to `main` or `development/v3-build`.

**Stop condition:** If the source path, null definition or required evidence cannot be established without prohibited data/runtime access, stop at the evidence boundary, report the exact gap and do not infer a result.
