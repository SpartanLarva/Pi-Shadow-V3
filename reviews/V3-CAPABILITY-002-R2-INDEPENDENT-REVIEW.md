# V3-CAPABILITY-002-R2 — Independent review

**Reviewed report commit:** `6eb112971e03c6a6c4c423c51e9c5a1691273145`  
**Inspected source/task ref:** `5ed80017fd69b75749ec2173f8af6edfc410ed26`  
**Review branch:** `task/V3-CAPABILITY-002-R2-independent-review`

## Verdict

**REVIEWED — MINOR FACTUAL CLARIFICATION REQUIRED; EVIDENCE RESULTS ACCEPTED WITH LIMITATIONS.**

The R2 report is properly bounded and its principal measured results are internally consistent with the tracked evidence reviewed here. The reported a1 accumulator/calibration mismatch is real and must remain unresolved. One statement describing the NPZ array axis is factually incorrect and should be corrected in an append-only addendum.

## Findings

### F-01 — NPZ axis description is incorrect

**Severity:** MINOR — report clarification required.

The report states in §5:

> 910 equals the territory size (the symbol axis)

This is not supported by the source and is incorrect.

Both `exp0002_a1_run.py` and `exp0002_a3_run.py` allocate:
`SUMU=np.zeros((NSH,NK,ND*NB))` and the corresponding `CNTU`, where the source defines `ND=182` and `NB=5`. Therefore the last axis is **day × bin**, with length `182 × 5 = 910`; it is not a symbol axis. The report scripts later reshape this axis to `(ND, NB)`, independently confirming its meaning. The symbol dimension is aggregated before these arrays are saved; the runinfo records `symbols_used=543`.

Required correction: replace the “territory size / symbol axis” description with “182 discovery days × 5 bins = 910 day-bin positions”. Do not infer or label this as a territory size. The observed shapes and all NPZ count results need not be remeasured for this wording correction.

### F-02 — a1 accumulator versus calibration mismatch

**Severity:** MAJOR evidence discrepancy; correctly surfaced, unresolved.

The tracked `a1_calibration.txt` reports null means:
`[312090, 312032, 116819, 116789, 719652, 719489]`.

The tracked `a2_calibration.txt` reports:
`[308162, 308119, 109234, 109221, 706540, 706392]`.

The R2 report states that the measured `a1_accum.npz` `NEV[1:]` means match the a2 values, not the a1 values. This comparison is supported by the tracked calibration files and the report source: `exp0002_a1_report.py` loads `EXP_0002_H1_a1_accum.npz` and prints the mean of `NEV[1:]` in `calib` mode. The report appropriately leaves the mismatch unresolved and does not infer a cause from the mtime coincidence.

Keep this discrepancy open. Do not relabel files, infer a run history, or modify any artifact.

### F-03 — Parquet evidence boundary

**Severity:** PASS WITH LIMITATIONS.

The footer-level Parquet row counts, schemas and statistics are clearly distinguished from data-page/group-level checks. The events footer row count of 1,376,039 agrees with the tracked runinfo and the sum of the six tracked power-table counts, but that does not verify the six groups against the actual Parquet rows. Likewise, eligibility footer rows of 105,560 do not verify the tracked eligible sum of 70,283. The report correctly marks these content-level comparisons NOT VERIFIED.

The choice not to use a different project's virtual environment or install a reader respects the bounded task. The next step, if pursued, should be a narrowly scoped follow-up using an already approved interpreter or a purpose-built read-only reader; no broader Lab inspection is justified.

### F-04 — Scope, lineage and execution claims

**Severity:** PASS, subject to report author's execution evidence.

The GitHub compare from `5ed80017fd69b75749ec2173f8af6edfc410ed26` to `6eb112971e03c6a6c4c423c51e9c5a1691273145` shows exactly one commit ahead, zero behind, and one added path: the R2 Channel B report. The reported commit diff contains no source, test, configuration, data or state changes.

The claims about Lab read-only access and no execution are based on Claude's report; ChatGPT cannot independently observe the Lab session. They are consistent with the stated method and scope, but are not separately attested by this review.

## Disposition

- Accept the measured artifact inventory, hashes, sizes, footer metadata and reported NPZ aggregate comparisons as **Claude-reported measurements**, with the stated evidence limitations.
- Keep the a1/a2 mismatch open and unexplained.
- Require an append-only clarification for F-01; do not rewrite the original R2 report.
- Do not mark the EXP-0002 binary evidence chain fully reconciled. The Parquet content aggregates remain NOT VERIFIED and the a1 calibration mismatch remains unresolved.
- No source-code, data, protocol, test, production or Lab action is authorized by this review.


## R3 closure — append-only correction independently verified

**R3 commit reviewed:** `be812014aa18a44a04aa4e9948996592465d633b` on `task/V3-CAPABILITY-002-R3-npz-axis-description`.

GitHub compare from R3 base `54ac725d7572cf6fc53afd49622d2ea2a33e8934` to the R3 commit shows exactly one commit ahead, zero behind, and one changed path: `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R2-REPORT.md`, with 17 additions and 0 deletions. The appended addendum explicitly supersedes the erroneous “territory size (the symbol axis)” sentence and correctly describes the last dimension as 182 discovery days × 5 bins = 910 day-bin positions. Its source explanation agrees with the inspected a1/a3 allocation, aggregation and report reshape logic.

The addendum preserves the prior R2 content and explicitly leaves the Parquet data-page aggregates NOT VERIFIED and the a1/a2 null-mean discrepancy unresolved. Its scope confirmation says no Lab/binary access or execution occurred in R3. No new evidence is claimed for those outstanding matters.

**R3 disposition: ACCEPTED — PASS.** Finding F-01 is closed. R2 remains **COMPLETE WITH DEVIATIONS**; the R3 documentary correction does not upgrade the underlying evidence status or close the a1/a2 discrepancy / Parquet content checks.
