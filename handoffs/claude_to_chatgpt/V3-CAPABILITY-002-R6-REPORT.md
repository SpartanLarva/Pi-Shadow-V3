# V3-CAPABILITY-002-R6 — Read-only NPZ / calibration mismatch diagnosis (report)

| Field | Value |
|---|---|
| Task ID | V3-CAPABILITY-002-R6 |
| Execution status | COMPLETE (measurements and comparisons done; the cause of the a1-text discrepancy is **not established**, see §8) |
| Task branch | `task/V3-CAPABILITY-002-R6-npz-calibration-mismatch` |
| Base / source refs | Base `0ffe6ca7fc3feac08c4003d13d6db8ef910eeee3`; branch head at start `b39b7009832c5c00c6470b643a63dc4b40996d83` (= base plus the R6 task file only). Tracked comparison and source files are taken at `1a30afb42492b73903478d6e3bc27190e9ffb636`; `git diff --stat` between that ref and the branch head shows no change in the nine result files or the four source files. |
| Report commit | Not contained here (a report cannot contain its own commit SHA); given in the Owner message and by `git log -1 -- handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R6-REPORT.md`. |
| Changed path | `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R6-REPORT.md` (only) |
| Lab access | Claude's existing authorized Lab access only, read-only. |

## 1. Method (paths and host identifiers redacted)

1. Lab, in the R2 results directory, for the two exact NPZ names: `stat -c %s` and `sha256sum` before reading, and again after reading.
2. One in-memory computation with the Lab system interpreter that already has NumPy (no environment created, nothing installed, no configuration touched): `np.load(..., allow_pickle=False)` on the two NPZ files; printed only member names/shapes/dtypes, `shifts` summary statistics (count, first value, uniqueness, min, max, sum), `NEV[0]`, and aggregates of `NEV[1:]` (mean, min, max, sd, ratio to real). Then the same bounded `D(si,v)` calculation as in the tracked `protocols/exp0002_a1_report.py` lines 8–15 (verbatim logic, reimplemented in the one-off script), for `si = 1..200` and the four variants, giving only `null_D_mean_bps`, `null_D_sd_bps`, `null_D_abs_q95_bps` and `min_days`. `P1.boot` was **not** called: the `o` returned by `boot` is `X.mean()` (`exp0002_primary.py` line 8), so the mean needed no bootstrap; no p-value, FPR, CI or primary result was computed; the same calculation was applied to a3 as control. Nothing was written.
3. Local (tracked files at the source ref): `cmp`/`sha256sum` between the calibration text files, numeric comparison of the a1 CSV with the a2 text, and line/format comparison with what `exp0002_a1_report.py` prints.
4. No project script was run or imported; no other Lab file was opened; no a2 NPZ or other artifact was searched for.

## 2. NPZ artifacts: size and SHA-256 (before = after)

| File | Bytes | SHA-256 | Equal to R2 | Unchanged after read |
|---|---:|---|---|---|
| `EXP_0002_H1_a1_accum.npz` | 8505766 | `cac6f5b6fc66309c802310ceceebfe0412ff4ac28e1d89baaec3a161e54754e7` | yes | yes |
| `EXP_0002_H1_a3_accum.npz` | 8459620 | `33c7074623dfc9c158b3e6582da169f4635163232f05c389e0a7697066b9fa75` | yes | yes |

Members (both files): `SUMU` (201, 6, 910) float64; `CNTU` (201, 6, 910) float64; `NEV` (201, 6) int64; `shifts` (201,) int64. (The 910 axis is 182 days × 5 bins, per the R3 addendum.) `shifts` in both: 201 entries, all distinct, first value 0, min 0, max 209, sum 21046 — identical summary statistics in a1 and a3 (a full element-wise comparison was not made).

## 3. `NEV` aggregates (no raw arrays)

Real (`NEV[0]`) in both files: `[144728, 144728, 50698, 50698, 492620, 492567]` (= power-table counts).

| | a1 NPZ null (200 shifts) | a3 NPZ null (200 shifts) |
|---|---|---|
| mean, unrounded | 308161.630, 308118.865, 109233.930, 109220.960, 706540.280, 706392.145 | 141840.495, 141819.015, 49713.045, 49704.255, 481835.665, 481724.100 |
| min | 274052, 274052, 91766, 91592, 689041, 688884 | 139680, 139680, 48975, 48940, 474412, 474182 |
| max | 335955, 335954, 121901, 121901, 732847, 732722 | 144728, 144728, 50698, 50698, 492620, 492567 |
| sd | 18587.6, 18593.7, 9532.8, 9540.3, 11163.1, 11170.2 | 1691.8, 1693.8, 578.3, 579.7, 6525.4, 6543.5 |
| mean / real | 2.129, 2.129, 2.155, 2.154, 1.434, 1.434 | 0.980, 0.980, 0.981, 0.980, 0.978, 0.978 |

In a3 the null maxima equal the real counts (null shifts never exceed the real count), in a1 the null counts are about 2.1× the real for event keys and 1.4× for placebo.

## 4. Null-summary fields recomputed from the NPZ arrays vs tracked values

a1 NPZ (computed) versus tracked `EXP_0002_H1_a1_calibration.csv` (all 12 float fields compared at full printed precision):

| q_B, H | null_D_mean_bps | null_D_sd_bps | null_D_abs_q95_bps | min_days | Result vs a1 CSV |
|---|---|---|---|---|---|
| 0.95, 3 | -0.9620251279936265 | 1.527363612812892 | 3.290131321076187 | 168 | **identical to all printed digits** |
| 0.95, 12 | -3.0070821697500945 | 2.989666348465507 | 7.807942029590598 | 168 | identical |
| 0.99, 3 | -3.676056472911782 | 3.2769927685869416 | 9.043477134587151 | 129 | identical |
| 0.99, 12 | -8.764217642692348 | 5.615636339904335 | 18.398814666829615 | 128 | identical |

a3 NPZ (control) versus tracked `EXP_0002_H1_a3_calibration.csv`: `null_D_mean_bps` 0.014776376626818015, -0.1296064391287945, -0.11656761636726434, -0.32533394824491824; `null_D_sd_bps` 0.8380779326932805, 1.6094918679659924, 1.551338873776875, 2.7435655542765263; `null_D_abs_q95_bps` 1.713851993332423, 3.40615517999314, 3.0724623265170936, 5.4799660141302535; `min_days` 172, 172, 131, 131. **All identical** to the CSV values. The control reproduces exactly, so the calculation is faithful to the report source.

## 5. Exact comparison among the tracked calibration outputs

- `EXP_0002_H1_a1_calibration.csv` vs `EXP_0002_H1_a2_calibration.txt` (4 variants): `FPR`, `rej_at_5pct` and `min_days` identical; `FPR_upper95`, `null_D_mean_bps`, `null_D_sd_bps`, `null_D_abs_q95_bps` differ by at most 4.7e-07 (max over rows), i.e. only the six-digit display rounding of the text. **Same numeric calibration results.**
- `EXP_0002_H1_a1_calibration.txt` is different: `rej_at_5pct` 8, 33, 15, 18 (CSV/a2 text: 3, 24, 31, 47); `min_days` 158, 158, 107, 107 (CSV/a2 text: 168, 168, 129, 128); null-D means -1.134521, -3.858838, -2.000245, -4.959607 (CSV: -0.962, -3.007, -3.676, -8.764); null event-count means 312090, 312032, 116819, 116789, 719652, 719489 (NPZ: 308162, 308119, 109234, 109221, 706540, 706392). Those printed a1-text event means correspond to null/real ratios of 2.156, 2.156, 2.304, 2.304, 1.461, 1.461. The a1 text is **not** consistent with the current a1 NPZ in any of the compared fields.
- File format: the a1 text has 6 lines (table plus the events line); the a2 and a3 texts have 8 lines. The tracked `exp0002_a1_report.py` (calib branch, lines 27–30) prints the table, a null/real event-count ratio line, a "null mean D within 1 sd" line and the events line, i.e. the 8-line form. The a1 text lacks the two extra lines; the a2 text has them.
- Byte-identity (SHA-256 and `cmp`): `a1_calibration.txt` = `a1_calibration_FAILED_spec.txt` (`f7ed33624a6004ab…`); `a2_calibration.txt` = `a2_calibration_FAILED_spec.txt` (`c51980fc03a4045a…`). Each FAILED_spec copy is byte-identical to its text file.
- Real counts `NEV[0]` printed are identical in the a1 text, the a2 text and the a3 text, and equal the NPZ values.

## 6. What the tracked source and runinfo establish

- `exp0002_a1_run.py` (lines 108–114): writes `EXP_0002_H1_a1_accum.npz` (`SUMU`, `CNTU`, `NEV`, `shifts`) with `np.savez_compressed`, then writes the runinfo (start, end, `symbols_used`, `script_sha256`, load). `exp0002_a1_report.py` calib mode (line 6, 27) reads that NPZ and writes `EXP_0002_H1_a1_calibration.csv` (`df.to_csv`, line 27) and prints the text lines to stdout; the text files are not written by any tracked script (they are redirected or copied by hand: producer of the `.txt` files is NOT FOUND in tracked code).
- Tracked runinfo: a1 `start 2026-12-06 16:29:48Z end 2026-12-06 16:33:01Z symbols_used 543 script_sha256 b9c92fce…`; a3 `start 16:34:06Z end 16:35:39Z symbols_used 543 script_sha256 1d17ae50…`. R2 measured NPZ modification times of 16:33:01.9 (a1) and 16:35:39.7 (a3), i.e. each file's last write coincides with its runinfo end time at second resolution. There is no evidence in tracked files of any run after these.
- Run-script hashes in the runinfo do not equal the SHA-256 of the committed (sanitized) copies (R2 §6); the relation between the executed scripts and the committed ones is NOT VERIFIED.
- What they do not establish: which run produced the a1 text, when the a1 text was written, what script version produced the 6-line format, what an "a2" run was, or whether the a1 text was computed from a different accumulator. The tracked source does not contain an "a2" run or report script.

## 7. Separation of facts, derived comparisons, explanations, unresolved

**Measured facts.** NPZ sizes/hashes unchanged and equal to R2; members and shapes; `NEV` real and null aggregates (§3); `D`-derived null summaries from the arrays (§4).

**Derived comparisons.** (a) The null event means and the `D`-derived summaries of the **current a1 NPZ** equal, exactly, the tracked a1 CSV and (to display rounding) the tracked a2 text, and differ from the tracked a1 text. (b) The a3 NPZ equals the a3 CSV and the a3 text. (c) The a1 CSV and the a2 text are numerically the same calibration; the a1 text is a different set of numbers, and has a shorter format that the tracked report script does not print.

**Plausible explanations (not established; none is distinguished by the evidence).**
1. The a1 text is the output of an earlier a1 calibration run (earlier accumulator and an earlier version of the report script with fewer output lines); the accumulator was later regenerated and the CSV and "a2" text were produced from the regenerated file.
2. The files labelled "a1 text" and "a2 text" were labelled inconsistently when stored, while the CSV and the regenerated NPZ correspond to one run.
3. The a1 text comes from a different parameterization (the a1 text has smaller `min_days` and a larger null event count); source cannot show whether that was different data, different shifts or a different spec.
These are not mutually exclusive, and the tension noted in R2 (NPZ mtime equals the a1 runinfo end time, while the a1 text does not match the NPZ) is not resolved by them, because the runinfo could itself belong to the later run.

**Unresolved facts.** Which run wrote the a1 text; whether an earlier a1 NPZ existed; what the "a2" amendment ran and when; why the a1 text has a different line format; the Lab-side script versions. These need information not in the named files (e.g. the Owner's run history or the original console logs), which the task excludes.

## 8. Conclusions and limits

1. Confirmed for the current Lab files: the a1 NPZ `NEV` null means equal the a2 text and the a1 CSV, and differ from the a1 text.
2. Confirmed: the other calibration metrics in the a1 CSV (`null_D_*`, `min_days`) are exactly reproduced from the current a1 NPZ.
3. Confirmed: the a1 CSV and the a2 text represent the same numeric results; the a1 text is a different result.
4. The tracked source and runinfo support only the weak statement that the current a1 NPZ and CSV agree with each other and with the a1 runinfo end time; they do not support or exclude any of the explanations above. No single cause is claimed.
- Matching metrics and timestamps are not used here to infer provenance, run identity or deterministic reproduction. `rej_at_5pct`, `FPR`, `FPR_upper95` and bootstrap-based fields were not recomputed (they require the bootstrap, which the task excluded), so their agreement between the a1 CSV and the NPZ is **NOT VERIFIED** by this task; only the bootstrap-free fields were.
- No scientific or economic conclusion is drawn.

## 9. Confirmations

Only Claude's existing authorized Lab access was used, read-only, with an interpreter that already had NumPy; no package, environment, configuration or other project's environment was involved. Both NPZ files were opened only in memory with pickle disabled and are byte-identical after the read (size and hash). No Lab artifact or project source, configuration or result was changed; no project script, report script, protocol, test or job was run; no a2 NPZ, alternate copy, other Lab file, database, network service, credential or Production was accessed; no worktree status or directory inventory was taken. No raw array payloads, symbol-level values, private paths, hostnames, usernames or account identifiers are in this report. No binary was uploaded or attached.
