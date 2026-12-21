# V3-CAPABILITY-002 — Independent review

**Review date:** 2026-12-21  
**Reviewed branch:** `task/V3-CAPABILITY-002-exp0002-evidence-reconciliation`  
**Inspected source ref:** `1a30afb42492b73903478d6e3bc27190e9ffb636`  
**Channel B report commit:** `6cee4973851a71eb22f91f8c099701fd81af6436`  
**Task/base checkpoint:** accepted V3-FEATURE-004 line, source ref above  
**Verdict:** **REVIEWED — MINOR REPORT CLARIFICATION REQUIRED**

## Recovery receipt

- Repository/ref: `SpartanLarva/Pi-Shadow-V3`; task branch `task/V3-CAPABILITY-002-exp0002-evidence-reconciliation`, HEAD `6cee4973851a71eb22f91f8c099701fd81af6436`.
- Active task: V3-CAPABILITY-002, read-only EXP-0002/H1 evidence-chain reconciliation.
- Next action: append a precise clarification of the activity checks performed by `exp0002_independent_check.py`; then close the report review.
- Material blocker: none for the documentary correction. Binary artifact identity and numerical reproducibility remain unverified because the required parquet/NPZ files are not tracked and were outside task scope.

## Evidence inspected

- Channel A task `V3-CAPABILITY-002_2026-12-21_exp0002-evidence-reconciliation.md`.
- Complete Channel B report `V3-CAPABILITY-002-REPORT.md`.
- Source at `1a30afb`: `exp0002_events.py`, `exp0002_power_table.py`, `exp0002_independent_check.py`, `exp0002_a3_run.py`, and `exp0002_a3_report.py`.
- Tracked result files: events runinfo, power-table CSV and summary, a1/a3 runinfo, a3 calibration CSV/TXT, a3 primary variants CSV, and a3 secondary CSV.
- GitHub compare from source ref to report commit: exactly one commit ahead, zero behind, one added path, 130 additions, no deletions.
- Results directory listing at source ref: exactly 17 `EXP_0002*` files; no `.parquet`, `.npz`, or `.npy` file in that directory.

No protocol script, test, collector, data job or binary artifact was executed or opened during this review.

## Findings

### F-01 — Producer/consumer chain and scope: PASS

The report follows the task's required bounded source ref and correctly distinguishes source-defined outputs, tracked summaries, absent binary artifacts, executable consumers and manual-only outputs. The report commit adds only `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-REPORT.md`. The development branch and main were not changed by this report commit.

### F-02 — Row-count identity: PASS

The tracked values reconcile exactly:

`144728 + 144728 + 50698 + 50698 + 492620 + 492567 = 1376039`.

This equals the events runinfo row count. The report correctly treats this as a partition/group-count consistency check, not proof of Parquet byte identity, source-version identity, unique signal-slot count, or end-to-end reproducibility. The source confirms that the six `(kind,q_B,H)` groups are the grouping keys and that threshold/H combinations can emit multiple rows for one underlying slot.

### F-03 — Symbol and tracked-result reconciliation: PASS

The tracked summary and table values cited in the report match the inspected files. The 105560 symbol-days over 182 days yield 580 symbols with eligibility rows; 543 symbols with at least one eligible day match both a1 and a3 runinfo values. The report appropriately distinguishes the CSV's emitted-row symbol count (535/533) from the eligible-symbol count (543), and does not treat different denominators as a contradiction.

The six real counts printed in a3 calibration text match the power-table counts. The tracked calibration and Holm calculations described in the report are consistent with the displayed values. This is internal consistency of tracked text, not reproduction of the underlying accumulators or statistical bootstrap.

### F-04 — Independent-check description: MINOR CORRECTION REQUIRED

The report says `exp0002_independent_check.py` checks the activity conditions `volume>0` and `count>=5`. The source is more limited and checks different time positions:

- `d.loc[e,'volume'] > 0`, where `e=t+1` (the forward entry slot);
- `d.loc[t,'count'] >= 5`, at the signal slot.

It does **not** check `d.loc[t,'volume'] > 0`, which is the coin-volume condition used by the event builder at the signal slot. It also does not verify the full event-admission/eligibility/cooldown/purge logic. The report correctly lists many of those broader omissions, but this specific wording could imply that the independent check validates the builder's paired signal-slot activity condition when it does not.

Required correction: append a short clarification to the Channel B report (preferably as an append-only `V3-CAPABILITY-002-REPORT-2.md`) stating exactly that the sampled check tests forward-slot coin volume and signal-slot trade count, not signal-slot coin volume or full event admission. Do not change protocol code or rerun anything.

### F-05 — Evidence boundary: PASS WITH LIMITATIONS

The absence of the expected binary files is supported by the tracked results inventory and the report's bounded tracked-file enumeration. Without the events/eligibility parquet and a1/a3 accumulator NPZ files, the underlying row-level datasets, accumulator contents, `D_mean`, confidence intervals and bootstrap outputs cannot be reproduced. The report correctly stops there and recommends no EXP-0002 implementation change.

The absence of a tracked a2 producer source while a2 text outputs are tracked is correctly identified as a provenance gap, not resolved by assumption.

## Acceptance criteria

| Criterion | Independent result |
|---|---|
| Correct task-branch source ref | PASS |
| Producer/artifact/consumer links grounded in source | PASS |
| Row-count arithmetic independently checked | PASS |
| Meaning and limits of row-count identity stated accurately | PASS |
| Tracked and absent artifacts distinguished | PASS |
| Symbol and summary denominators reconciled appropriately | PASS |
| Independent-check coverage described precisely | MINOR CORRECTION REQUIRED |
| No protocol semantics or source changed | PASS |
| No tests, workflows, data jobs or binaries executed/opened | PASS |
| No implementation task inferred from evidence gaps | PASS |

## Conclusion

The evidence reconciliation is substantively sound and the report is within the read-only task scope. One narrow wording correction is required before final acceptance: describe the exact activity checks performed by `exp0002_independent_check.py`. No source-code change, protocol change, data access, binary materialization or implementation task is justified.

After the append-only clarification is published and checked, the review can close as **ACCEPTED — PASS WITH LIMITATIONS**. EXP-0002 remains **NOT VERIFIED** beyond the internal consistency of tracked text until the relevant binary evidence is made available under an explicitly authorized evidence-only scope.


---

## R1 closure — independent verification of the append-only correction

**R1 report commit:** `eb394e384df3f5024201d09e774838b472b7eda1`  
**R1 branch:** `task/V3-CAPABILITY-002-R1-independent-check-description`  
**R1 result:** **ACCEPTED — PASS WITH LIMITATIONS**

### Verification performed

- Fetched `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-REPORT-2.md` from the R1 branch and inspected the complete 35-line addendum.
- Compared the R1 branch with its declared start commit `4956892af4a6205293e76ac250cae662ffdc1f8d`: exactly one commit ahead, zero behind, and exactly one added path — the report-2 addendum (35 additions, no deletions).
- Re-read `protocols/exp0002_independent_check.py` and `protocols/exp0002_events.py` at source ref `1a30afb42492b73903478d6e3bc27190e9ffb636`.
- Confirmed the addendum's time-position distinction: independent check tests coin volume at forward entry slot `e=t+1` and coin trade count at signal slot `t`; it does not test coin volume at signal slot `t`. The event builder separately requires signal-slot coin volume and trade count, then checks entry-slot coin volume.
- Confirmed the addendum correctly states that BTC volume is not checked at signal or entry slots by the independent check; its other volume use is in the 30-day beta-window validity filter.
- Confirmed the addendum explicitly preserves the wider limitations: it does not establish full event admission or eligibility and does not verify thresholds, kind/q membership, day assignment, cooldown, purge or counts.
- The addendum is append-only and does not edit the original Channel B report. No source, test, result or configuration path is included in the R1 commit diff.

### R1 acceptance

| Criterion | Result |
|---|---|
| Correct R1 branch and base | PASS |
| Only the requested addendum added | PASS |
| Exact signal-slot versus entry-slot conditions | PASS |
| Omitted signal-slot volume check disclosed | PASS |
| BTC volume and beta-window distinction | PASS |
| Full admission/eligibility limitations retained | PASS |
| Original report left unchanged | PASS |
| No source/test/data/configuration changes | PASS |
| No code, tests, data jobs or binary artifacts run/opened | PASS (repository diff and addendum only; no execution) |

### Final review disposition

The R1 correction resolves F-04. The independent review is therefore closed as **ACCEPTED — PASS WITH LIMITATIONS**. This acceptance is limited to the accuracy and scope of the documentary evidence reconciliation; it is **not** acceptance of EXP-0002's underlying binary evidence, numerical reproducibility, statistical conclusions or production readiness.

EXP-0002 remains **NOT VERIFIED** beyond internal consistency of the tracked text. Binary identity and numerical reproducibility remain unverified because the required parquet/NPZ artifacts were not available in the tracked repository and were not accessed under this task. Any future binary reconciliation requires a separately explicit, evidence-only authorization and a controlled access path. No implementation change is justified by this review.
