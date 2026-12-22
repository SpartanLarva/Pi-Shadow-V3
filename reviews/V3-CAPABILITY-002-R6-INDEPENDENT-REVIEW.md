# V3-CAPABILITY-002-R6 — Independent review

| Field | Value |
|---|---|
| Review disposition | **ACCEPTED — PASS WITH LIMITATIONS** |
| Reviewed report commit | `b2208882ef541d5d6e1902928b692e484439ef7e` |
| Task branch | `task/V3-CAPABILITY-002-R6-npz-calibration-mismatch` |
| Task base / task commit | `0ffe6ca7fc3feac08c4003d13d6db8ef910eeee3` / `b39b7009832c5c00c6470b643a63dc4b40996d83` |
| Source ref used for tracked comparisons | `1a30afb42492b73903478d6e3bc27190e9ffb636` |
| Independent review branch | `task/V3-CAPABILITY-002-R6-independent-review` |
| Review base | `b2208882ef541d5d6e1902928b692e484439ef7e` |

## 1. GitHub integrity and scope

The report commit is exactly one commit ahead of the R6 task commit, zero behind. The comparison contains exactly one added path:

- `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R6-REPORT.md` — 96 additions, zero deletions.

No other path is changed by the report commit. The report identifies the correct R6 task branch, base, starting head and tracked source ref. The task branch and report commit are separate from `main` and `development/v3-build`; no merge is implied or performed by this review.

## 2. Independent checks against tracked source and results

The following claims were checked against the tracked files at `1a30afb42492b73903478d6e3bc27190e9ffb636`:

1. **a1 calibration CSV:** its four rows contain the reported `rej_at_5pct`, `FPR`, `FPR_upper95`, `null_D_mean_bps`, `null_D_sd_bps`, `null_D_abs_q95_bps` and `min_days` values.
2. **a1 calibration text:** its rejection counts (8/33/15/18), minimum days (158/158/107/107), null-D means and null event-count means are exactly the different values quoted in R6.
3. **a2 calibration text:** its rejection counts, FPR, upper bounds, null-D statistics and minimum-day values match the a1 CSV after the text's six-decimal display rounding. Its null event-count means are the values quoted in R6.
4. **a3 control:** the tracked a3 CSV and text values agree to the text's display precision, and the values quoted in R6 are consistent with those files.
5. **FAILED_spec copies:** the fetched tracked contents are byte-for-byte identical in each pair: a1 text with a1 FAILED_spec, and a2 text with a2 FAILED_spec.
6. **Report source logic:** both a1 and a3 report scripts define the same `D(si,v)` calculation and use their respective NPZ files. In calibration mode they form `Dm` from the mean returned for each null shift, compute the four reported null-D fields and write the CSV. They then print the null/real ratio, the null-mean-within-one-SD line and the event-count means. The a1 text lacks the two middle diagnostic lines that the tracked script prints; the a2 and a3 texts include them.
7. **Run source logic:** the a1/a3 run scripts write the named NPZ members and runinfo. The tracked runinfo end times correspond to the NPZ mtimes reported in R2 at second resolution. This is temporal consistency only, not provenance proof.

The report's arithmetic and comparisons of tracked CSV/TXT values are consistent with the tracked source and evidence. The reported NPZ-derived values cannot be independently recomputed from GitHub because the binary artifacts are not tracked and were not accessed by this reviewer.

## 3. Interpretation

The report correctly separates the findings:

- The current a1 NPZ's `NEV` null means reportedly match the a1 CSV/a2 text and differ from the a1 text.
- The NPZ-derived null-D summary fields reportedly reproduce the a1 CSV exactly to all displayed digits; the a3 control reportedly reproduces its CSV.
- The a1 text is a distinct calibration output and has a line format not emitted by the tracked a1 report script.
- The a1 CSV and a2 text represent the same numeric calibration results within text rounding.
- None of these facts identifies which run produced the a1 text or establishes why the outputs differ.

The proposed explanations are appropriately labelled as hypotheses. The report does not claim that matching hashes, timestamps or metrics prove provenance, run identity or deterministic reproduction. It also explicitly leaves bootstrap-derived fields such as rejection counts and FPR unverified against the NPZ. This is the correct evidential boundary.

## 4. Limitations and traceability note

This is an independent documentary review of the GitHub report and tracked source/results, not a second Lab inspection. The NPZ sizes, hashes, array contents, aggregate values and before/after immutability are Claude-reported measurements; this review did not independently repeat those operations. Accordingly, the review accepts the internal consistency of the report and its tracked comparisons, but does not independently certify the underlying Lab measurements.

One small traceability point: R6's enumerated exact source-file list contains four a1/a3 run/report files, while the report also cites `protocols/exp0002_primary.py` for the fact that `boot` returns `o = X.mean()`. The cited fact is correct at the same tracked source ref, but that file is outside the R6 task's explicit four-file list. The report does not clarify whether this was reused from previously established source evidence or inspected during R6. Treat this as a minor scope/traceability qualification, not a contradiction in the reported numerical findings. The central D calculation and its CSV comparisons are directly grounded in the four listed report scripts.

No claim is made here about the Lab-side script hashes, historical console output, a previous accumulator, the identity or existence of an a2 run, or the cause of the mismatch.

## 5. Final disposition

**ACCEPTED — PASS WITH LIMITATIONS.**

R6 meets its substantive acceptance criteria based on the submitted report and the tracked evidence reviewed. The mismatch remains unresolved, as the Owner's handoff states. No scientific or economic conclusion follows from this reconciliation.

The next useful evidence, if the Owner chooses to pursue the historical cause, would need to come from the original run history or console/log records that identify when and from which accumulator/report-script version the six-line a1 text was produced. Those sources were outside R6's authorization and must not be accessed without a separately bounded authorization.
