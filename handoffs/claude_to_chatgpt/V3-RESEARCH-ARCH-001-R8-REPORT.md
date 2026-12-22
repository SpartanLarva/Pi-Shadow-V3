# V3-RESEARCH-ARCH-001-R8 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R8
**Execution status:** COMPLETE
**Date:** 2026-12-22

## Interpretation notes

- The Owner message contained only the task title; the task text was read from `handoffs/chatgpt_to_claude/` on the task branch and the R7 independent review from the same branch's history.
- Task base: `review/V3-RESEARCH-ARCH-001-R7-independent-review` at `cdce647e0256fbbb1879699b6068093e09a69b61`. Execution HEAD before inspection: `6e1e353520e41951e75ef8e4c2a1e77274199eab` (`git rev-parse`). `git merge-base --is-ancestor` confirmed the R7 report commit `e94c77167251047194f2685f2c8a8e8e0d1478b2` is an ancestor, and `git log e94c771..HEAD` showed only the R7 review and state/task-setup commits. No concurrent work was overwritten.
- **The task says "two candidate p-value objects".** Reading the sources shows the nominal bootstrap is computed on **two statistic variants** (unstratified day-level `D` in `exp0002_primary.py`; stratified `D` in the a3 report), and `p_cal` uses the stratified statistic. Draft 0.8 therefore defines Object N with variants N-U and N-S, and Object C (`p_cal`). The R7 review described the nominal object as "for the unstratified day-level mean difference"; the recorded a3 primary `p_nominal` is on the stratified series, and the unstratified nominal values are the a3 "secondary" result.
- **The null of Object C is not formally stated in the repository** (only a procedure and a verbal assumption). Draft 0.8 gives a *candidate formalisation* of an invariance null, labelled as written in R8, not found in the repository, and not claimed to be implied by the amendment.
- R7 wording withdrawn: the R7 report's F2 ("at most one of the two p-values can be valid") is superseded, per R7-R01 of the independent review; this is stated in Draft 0.8 §4.9.3 and §0.A. The R7 report itself was not edited.
- The Cyrillic sources (protocol and amendments) were read in the original and are paraphrased in English.
- **No external retrieval.** The bibliographic pointers in §4.9.6 are from general recollection, are labelled unverified, and carry no attributed content.

## Source refs

`development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` and `main` `33539df3df07e23677f595a26a7f7ab9a1d2b0b7` were not touched. Draft 0.7 comes from R6 commit `5d69cbd9b476beb2c4f3781a1fcc568c828718ab` (ancestor).

## Changes made

Two new files; nothing else:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_08.md` (PROPOSED — NOT APPROVED, non-binding), built from Draft 0.7.
- this report.

Draft 0.8 content:
- **§0.A** change table; older change tables re-lettered 0.B–0.G.
- **Corrections with visible markers** (original wording kept so the error stays traceable): §0.1 item 1 ("no time-shifted null in source" is true of `exp0002_primary.py` only), §0.1 item 2 and §11 ("no calibration result is recorded" was inaccurate). §4.4 heading and §10 item 2 carry a status note that DL-030 selected P1 as the direction only. §10 items 12–14 added.
- **New §4.9** (the P1 p-value object): 4.9.1 Object N; 4.9.2 Object C; 4.9.3 non-conflation and the withdrawal above; 4.9.4 assumption/evidence map (rows N1–N7, C1–C6, H1–H2; classes DIRECTLY SUPPORTED / CONTRADICTED / PARTIALLY SUPPORTED (DIAGNOSTIC ONLY) / NOT VERIFIED; no row is CONTRADICTED); 4.9.5 what the a1/a2/a3 records are and are not, with shift-test validity, the binomial reading and marginal-vs-conditional kept apart; 4.9.6 primary-source requirements S1–S7; 4.9.7 P1 status and boundaries.

## Changed file paths

```
A  architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_08.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R8-REPORT.md
```

## Commit SHA

A report cannot contain its own commit SHA. Both files are in one documentation commit on the task branch; the SHA is given in the Owner message and by `git log -1` on the branch.

## Source lines used (all tracked text, read-only)

- `protocols/exp0002_primary.py`: lines 5–8 (B, L, `boot`), 9–12 (`holm`), 13 (`daily`), 17–18 (event/placebo selection, `D`), 22–25 (seed, modes), 23 (`y`).
- `protocols/exp0002_a3_report.py`: 9–15 (stratified `D`), 18, 32, 41 (B overwritten), 19–30 (calibration mode, one-sided Clopper–Pearson bound), 31–39 (real mode: `p_nominal`, `p_cal` at line 36, Holm at 38), 40–41 (unstratified secondary).
- `protocols/exp0002_a3_run.py`: 13 (bin edges), 15–16 (shift list: seed 20261207, 200 of `arange(3, NDAYS_TOT−2)`), 72 (`ks`, same shift for all symbols), 96, 99–111 (real and shifted `y`, unit accumulation, dropped windows).
- `protocols/EXP_0002_H1_protocol_v1_1.md` items 1, 4, 5; `…_amendment_a1.md` §3–§4; `…_a2.md`; `…_a3.md`.
- `protocols/results/`: `EXP_0002_H1_a1_calibration*.txt`, `…_a2_calibration*.txt`, `…_a3_calibration.csv/.txt`, `…_a3_primary.txt`, `…_a3_primary_variants.csv`, `EXP_0002_H1_code_checks_20261206.txt`.
- `DECISION_LOG.md` DL-030 row; Draft 0.7 lines 86–87 (§0.1 items 1–2), 247 (§4.4 heading), 352–358 (§4.8), 508–530 (§10–§11); R7 report and review.

Derived values are by-hand arithmetic on recorded text numbers and are labelled as such in the draft: the 207 admissible shift values, the 1/201 resolution floor, the bootstrap-implied sd ratios 1.25–1.52. Not opened: the events table, the accumulation archive, any market or raw data.

## Evidence map summary (full table in Draft 0.8 §4.9.4)

- **Directly supported (facts):** the formulas, statistics, shift mechanics, shift-set size, resolutions, recorded calibration counts and primary values, and that no confirmation-window p-value and no P1 allocator exist.
- **Partially supported / diagnostic only:** number of days, a3's pre-registered diagnostics (count ratio 0.978–0.981; null mean within 1 sd), the recorded rejection counts (11, 8, 11, 10 of 200) — and the fact that these are rejection rates of the **nominal** object under the shift null; the repository records no rejection-rate diagnostic for `p_cal` itself.
- **Not verified / no evidence:** stationarity and weak dependence for the day series, pivotality of the non-studentised statistic, invariance/exchangeability of the shift scheme, the Monte Carlo correction's validity for this scheme, conditional validity for both objects under the P1 history and adaptive selection, the equivalence or relation of the two nulls.
- **Contradicted:** none.
- **Additional point made explicit:** in the a1/a2 records the shifted series had a nonzero mean `D` (about −1.0 to −8.8 bps), so the nominal object's mean-zero null did not hold there; their high rejection rates are therefore not evidence about the nominal object under the real null (INFERENCE from recorded values).

## Unresolved assumptions and the evidence gap

All theoretical claims in §4.9.6 (S1–S7) remain **NOT VERIFIED**: the validity of the moving-block bootstrap p-value for this statistic, a randomisation/Monte Carlo test for this exact partial transformation, the relation between the invariance null and the mean-zero null, conditional validity under adaptive selection with serial dependence across windows, the interpretation of calibration counts from dependent pseudo-replicates, and Holm conditional on history. Primary sources are required; none were retrieved. **Whether the Owner supplies sources or authorises retrieval is OWNER-RESERVED** (Draft 0.8 §10 item 13).

## Tests and their actual results

**NOT RUN.** No tests, scripts, simulations, benchmarks or runtime experiments were executed.

## Evidence (checks actually run)

Read-only commands: `git fetch`, `git ls-remote`, `git checkout -B` (task branch), `git merge-base --is-ancestor`, `git log`, `git diff --stat`, `git show`, `git grep`, `cat`, `sed`, `grep`, `wc`; a Python script (kept outside the repository, then deleted) generated Draft 0.8 from Draft 0.7 by exact-string replacements and one inserted section; `git diff --no-index` Draft 0.7 → Draft 0.8: the removed lines are the title, status line, source-ref line, the re-lettered §0 headings, the three corrected statements, the §4.4 heading and §10 item 2 (each carried forward with a marker or annotation); privacy scan of both new files for private filesystem prefixes and internal address patterns (clean); `git diff --cached` review; `git diff --name-status` between the execution HEAD and the completion commit (exactly the two added files). Draft 0.7 and all earlier drafts, reports and reviews are unchanged.

## Discovered defects

- The R7 report F2 wording is superseded as stated above.
- The R7 review's description of the nominal object as "unstratified" is incomplete (the a3 primary nominal value is on the stratified series); stated in Draft 0.8 §4.9.1.
- Not new: stale script docstrings (R7 F7), the hook `maxsplit` warning, the missing DL-029 entry — out of scope.

## Outstanding risks

- P1's formal guarantee remains conditional on an unestablished premise; no p-value object is selected.
- The invariance null `H0_C` is a candidate formalisation written in R8; the intended null of the registered protocol must be confirmed.
- The by-hand arithmetic (shift-set size, sd ratios) should be rechecked by the reviewer.

## Recommended next step

Independent review of Draft 0.8. Then an Owner decision on source access: supply the primary statistical sources listed in §4.9.6 (S1–S7) or explicitly authorise their retrieval, so that a bounded theory-assessment task can classify each claim from primary text. No selection of a p-value, no α schedule and no implementation follows from this report.

*Execution statement: no external retrieval; no code, script, simulation or test run; no market data, event table, binary archives or guarded months accessed; no Lab, database, exchange, runtime or Production access; no registration, access-log or access-control change.*
