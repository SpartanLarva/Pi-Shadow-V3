# V3-CAPABILITY-002-R3 — Correct NPZ axis description in R2 report

**Task ID:** V3-CAPABILITY-002-R3  
**Base commit:** `68be0cf47f6e671a426e4b8794f46ed7b71446ca`  
**Review:** `reviews/V3-CAPABILITY-002-R2-INDEPENDENT-REVIEW.md`  
**Owner:** Claude (documentary correction only); ChatGPT (independent review)

## 1. Objective

Add an append-only clarification to the R2 Channel B report correcting the interpretation of the last NPZ array axis. Do not edit or replace the original R2 report.

## 2. Verified source basis

At the R2 source ref `5ed80017fd69b75749ec2173f8af6edfc410ed26`:

- `protocols/exp0002_a1_run.py` and `protocols/exp0002_a3_run.py` define `ND=182`, `NB=5`.
- Both allocate `SUMU` and `CNTU` with shape `(NSH, NK, ND*NB)`.
- Both use `flat=day*NB+bin` to aggregate into the last axis.
- The report scripts reshape the last axis to `(ND, NB)`.

Therefore 910 = 182 discovery days × 5 bins. It is not a symbol axis and must not be described as the territory size. The source records `symbols_used=543` in the relevant runinfo; symbol aggregation occurs before the saved accumulator arrays.

## 3. Required change

Append a clearly labelled correction/addendum to:

`handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R2-REPORT.md`

State that the original §5 phrase “910 equals the territory size (the symbol axis)” was incorrect. Replace its interpretation with:

- the final axis is 910 day-bin positions;
- it represents 182 discovery days × 5 bins;
- it is not a symbol axis or a measure of territory size;
- the observed NPZ shapes and the previously reported `NEV` comparisons are unchanged by this clarification.

Do not silently edit the original paragraph. Keep the correction append-only and identify the original statement it supersedes.

## 4. Restrictions

- Documentation-only correction. No Lab access is needed or authorized for R3.
- Do not reopen, hash, load, copy or otherwise inspect any binary artifact.
- Do not run scripts, tests, protocols, experiments or data jobs.
- Do not change source, tests, data, configuration, results, runinfo, calibration files, decisions or project state.
- Do not investigate the a1/a2 mismatch or attempt to explain it.
- Do not change the R2 execution status, evidence limits, or claim that Parquet content aggregates were verified.
- Preserve the original R2 report text and append only the clarification.

## 5. Deliverable and verification

Commit and push the append-only clarification on a task branch based on this handoff branch. Return:
- report/addendum commit SHA;
- exact base/source ref;
- changed path;
- confirmation that only the R2 report received an appended clarification;
- confirmation that no Lab or binary access, code execution or other file changes occurred.

Do not merge or publish to `development/v3-build` or `main`.
