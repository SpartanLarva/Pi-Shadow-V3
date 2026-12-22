# V3-CAPABILITY-002-R2 — Lab binary-artifact evidence check (report)

| Field | Value |
|---|---|
| Task ID | V3-CAPABILITY-002-R2 |
| Execution status | COMPLETE WITH DEVIATIONS (all four binary artifacts located and inspected; per-group parquet aggregates could not be computed, see §5 and §8; one unexplained mismatch, see §6) |
| Task branch | `task/V3-CAPABILITY-002-R2-lab-binary-artifact-check` |
| Source commit (branch head at start; source files read from it) | `5ed80017fd69b75749ec2173f8af6edfc410ed26` (base `161f8996c6693b5ef87567ec7ab1e0990f61a1b3` plus the Channel A task file). The EXP-0002 source files are unchanged since `1a30afb42492b73903478d6e3bc27190e9ffb636`. |
| Report commit | Not contained here (a report cannot contain its own commit SHA); given in the Owner message and by `git log -1 -- handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R2-REPORT.md`. |
| Changed path | `handoffs/claude_to_chatgpt/V3-CAPABILITY-002-R2-REPORT.md` (only) |
| Lab access used | Claude's existing authorized Lab access (the project's Lab command bridge), read-only, under the Owner's R2 authorization. No other access path, privilege escalation or credential was used. |

## 1. Expected artifacts (re-derived from source)

From the producer/consumer files (all use `OUT`/`R`/`EV` = `<V3_REPO>/protocols/results/`):

| Artifact filename | Producer (path : line) | Consumers |
|---|---|---|
| `EXP_0002_H1_events_discovery.parquet` | `exp0002_events.py` : 77 | `exp0002_power_table.py` : 7; `exp0002_primary.py` : 5; `exp0002_independent_check.py` : 5; `exp0002_a1_report.py` / `exp0002_a3_report.py` : 40 |
| `EXP_0002_H1_eligibility_discovery.parquet` | `exp0002_events.py` : 78 | `exp0002_power_table.py` : 7 |
| `EXP_0002_H1_a1_accum.npz` | `exp0002_a1_run.py` : 113 (members `SUMU`, `CNTU`, `NEV`, `shifts`) | `exp0002_a1_report.py` : 7 |
| `EXP_0002_H1_a3_accum.npz` | `exp0002_a3_run.py` : 118 (same members) | `exp0002_a3_report.py` : 7 |

The `exp0002_primary.py` mode outputs (`EXP_0002_H1_<mode>_variants.csv`) are CSV, not binary, and were not in the R2 scope.

## 2. Method (bounded; private paths and host identifiers redacted)

1. One filename search, restricted to exactly the four names above, limited to depth 7 below the account's home directory, excluding cache directories:
   `find ~ -maxdepth 7 ( -name <name1> -o -name <name2> -o -name <name3> -o -name <name4> ) -not -path '*/.cache/*'`
   Result: exactly four matches, one per name, all in the same Lab project results directory (`<LAB_PROJECT>/protocols/results/`). No ambiguity (no duplicates).
2. Per file: `stat -c 'bytes=%s mtime=%y'`, `sha256sum`, `file -b`.
3. Parquet: the Parquet footer (last bytes of the file) was parsed with a ~40-line pure-standard-library Thrift reader run through the system interpreter, reading only file metadata (row counts, row groups, schema, per-column statistics min/max/null count). No data pages and no rows were decoded.
4. NPZ: zip member listing and `.npy` headers via `numpy` (shape, dtype); then `np.load` of the array `NEV[0]` and `shifts` (aggregate counts) and the mean of `NEV[1:]` (aggregate). `SUMU` and `CNTU` payloads were not printed.
5. Tracked comparisons were done locally against the committed files.
6. One incidental read: after the inspection a `git status --short` in the Lab project worktree was run to see whether the worktree matched; it showed local modifications and untracked files unrelated to EXP-0002 (one modified doc file, two untracked data_contract files). This is outside the R2 file scope; nothing was investigated or reported further, and no repository state was changed. It is mentioned for transparency.
7. Nothing was written, moved, copied, renamed, regenerated or deleted on Lab. A `PYTHONDONTWRITEBYTECODE=1` interpreter was used and `-I` isolation was used for the first (failed, no `pyarrow`) attempt. The only failed calls were: a missing `pyarrow` module (parquet read), a missing `numpy` under isolated mode (no effect), and a missing private numpy helper (`_read_array_header`); each aborted before any output of interest and changed nothing. No experiment, protocol, collector, test or job was run; no database, network, exchange or Production access.

## 3. Artifact inventory (all measured directly)

| Artifact | Found | Size (bytes) | SHA-256 | Format | Last-modified (UTC, from stat) |
|---|---|---|---|---|---|
| `EXP_0002_H1_events_discovery.parquet` | found, unique | 35870494 | `de54a2f4adb782b5008f41330cb8fb504965f35230e4a496da91f4233283c2a5` | Apache Parquet | 2026-12-06 14:42:44.78 |
| `EXP_0002_H1_eligibility_discovery.parquet` | found, unique | 19751 | `f4c1f0c8d7a003caa5bb76284655540961ffdd1070be616afb2759f5038158a7` | Apache Parquet | 2026-12-06 14:42:44.89 |
| `EXP_0002_H1_a1_accum.npz` | found, unique | 8505766 | `cac6f5b6fc66309c802310ceceebfe0412ff4ac28e1d89baaec3a161e54754e7` | zip (npz) | 2026-12-06 16:33:01.92 |
| `EXP_0002_H1_a3_accum.npz` | found, unique | 8459620 | `33c7074623dfc9c158b3e6582da169f4635163232f05c389e0a7697066b9fa75` | zip (npz) | 2026-12-06 16:35:39.72 |

Timestamp comparison with tracked runinfo (`EXP_0002_H1_events_discovery.runinfo` end `2026-12-06 14:42:44Z`; `a1_run.runinfo` end `16:33:01Z`; `a3_run.runinfo` end `16:35:39Z`): each artifact's last-modified time falls in the same second as the end time of its runinfo. Exact match at second resolution. (Does not prove the runinfo and artifact belong together; a file copied or re-saved later would show a later time, and none is later.)

## 4. Parquet structure and minimal reconciliation

Events parquet (writer: `parquet-cpp-arrow version 25.0.1`):
- Footer row count **1376039** (2 row groups: 1048576 + 327463 = 1376039). Tracked `events_discovery.runinfo` `rows 1376039`, and the power-table total (sum of six group counts) = 1376039. **Exact match** to both.
- Columns (name: type), 14: `symbol` (string), `kind` (string), `q_B` (double), `H` (int64), `day` (int64), `slot` (int64), `beta`, `rb_t`, `gap`, `sign_gap`, `ret_coin`, `ret_btc`, `r_coin_t`, `horizon_low_activity` (all double). These match the `cols` written by `exp0002_events.py` and the columns read by the consumers (`slot`, `day`, `beta`, `ret_coin`, `ret_btc`, `sign_gap`, `gap`, `r_coin_t`, `rb_t`) in `exp0002_independent_check.py`.
- Column statistics (footer, both row groups identical): null count 0 for all inspected columns; `kind` min `event`, max `placebo`; `q_B` min `-0.0`, max `0.99`; `H` min 3, max 12; `day` min 20484, max 20665 (= 2026-01-31 … 2026-07-31, the source `D0..D1`, 182 days); `slot` min 5899393, max 5951803. The placebo `q_B` is stored as negative zero (min `-0.0`), displayed as 0.0 in the tracked power table.

Eligibility parquet:
- Footer row count **105560**, 1 row group; columns `symbol` (string), `day` (int64), `eligible` (int64). Tracked power-table summary: "105560 symbol-days". **Exact match.**
- Statistics: `day` min 20484, max 20665; `eligible` min 0, max 1; null count 0. Consistent with a 0/1 flag over 182 days. Eligible count (tracked summary 70283) was **not** computed from the file (see §8).

## 5. NPZ structure

Both archives have the same layout (source-defined members):

| Member | Shape | dtype |
|---|---|---|
| `SUMU.npy` | (201, 6, 910) | float64 |
| `CNTU.npy` | (201, 6, 910) | float64 |
| `NEV.npy` | (201, 6) | int64 |
| `shifts.npy` | (201,) | int64 |

910 equals the territory size (the symbol axis); 201 shifts (the real shift 0, then 200 null shifts; `shifts[:3]` = 0, 3, 4); 6 = keys (event/placebo × q × H). Both are structurally readable.

Count metadata (aggregate counts only):
- `NEV[0]` (shift 0 = real) in **both** archives = `[144728, 144728, 50698, 50698, 492620, 492567]`, which equals the six power-table `events` values and the `real:` line in the tracked a1, a2 and a3 calibration texts. **Exact match.**
- Mean of `NEV[1:]` (200 null shifts), rounded:
  - `a3_accum.npz`: `[141840, 141819, 49713, 49704, 481836, 481724]`. Equals the tracked `EXP_0002_H1_a3_calibration.txt` null means. **Exact match.**
  - `a1_accum.npz`: `[308162, 308119, 109234, 109221, 706540, 706392]`. This is **not** the null-mean line in the tracked `EXP_0002_H1_a1_calibration.txt` (`[312090, 312032, 116819, 116789, 719652, 719489]`); it **is** exactly the line in the tracked `EXP_0002_H1_a2_calibration.txt` (and its `_FAILED_spec` copy). **Mismatch with the a1 text; match with the a2 text.** See §6.

## 6. Mismatches, ambiguities, unresolved facts

1. **`a1_accum.npz` null-count means match the tracked a2 calibration text, not the tracked a1 calibration text.** Measured fact only. The tracked a1 calibration text cannot therefore have been produced from the a1 accumulator currently on Lab, assuming the report script reads only the `NEV` member (it does: `exp0002_a1_report.py` line 7, `NEV` used to print this line). Candidate explanations that this check can neither confirm nor exclude (UNKNOWN): the archive on Lab was overwritten by a later run whose text is the "a2" text; the tracked a1/a2 text files are labelled inconsistently; or the a1 text came from a different archive state. No tracked source for an a2 run exists (V3-CAPABILITY-002 §6), and the Lab file's modification time (16:33:01Z) equals the end time in the tracked `a1_run.runinfo`, which argues that this file was last written by that a1 run, not by a later run. These two facts are in tension and remain UNRESOLVED. The a1-vs-a2 history is not interpreted here; the real counts (`NEV[0]`) are the same in all three.
2. **Script hashes:** the tracked runinfo script hashes (`a1`: `b9c92fce…`, `a3`: `1d17ae50…`) do not equal the SHA-256 of the committed (sanitized, `<V3_REPO>`-placeholder) copies of `exp0002_a1_run.py` (`0f4b7f47…`) and `exp0002_a3_run.py` (`1543aa39…`). Expected after path sanitization, but a relationship between the run-time scripts and the committed sources is **NOT VERIFIED** (the Lab copies of the scripts were deliberately not hashed; outside the exact-filename scope).
3. No missing, unreadable or duplicate artifact. The incidental worktree status in §2 item 6 is not a finding about EXP-0002.

## 7. Measured facts vs inference

Measured directly: the four files exist once each; sizes, SHA-256, mtimes; Parquet footer row counts, row-group sizes, schemas, column min/max/null counts; NPZ members, shapes, dtypes, `NEV[0]`, the means of `NEV[1:]`.

Compared with tracked evidence (exact matches): events rows 1376039 (runinfo and power table); eligibility rows 105560 (summary); day range = `D0..D1` (182 days); six real event/placebo counts = power table = a1/a2/a3 calibration `real:`; a3 null means = tracked a3 calibration; mtimes = tracked runinfo end times at second resolution.

Inference (not proof): the parquet files were most probably produced by the EXP-0002 run described by the tracked runinfo (row counts and times agree).

## 8. Blockers and limits

- **Per-group aggregates not computed (blocker for that sub-check):** reading parquet data pages (group counts by `kind/q_B/H`, unique event days 173/132, eligible count 70283, symbol counts 543/535/533) requires a parquet reader. The system interpreter on Lab has none (`pyarrow` absent); the only environment where one was seen is a different project's virtual environment, which is outside the R2 scope, so it was not used and no package was installed. Only metadata-level reconciliation (row counts, column ranges) was performed. The power-table group counts, event-day counts and eligibility sum therefore remain **NOT VERIFIED against the file contents**. An owner decision is needed on which interpreter may be used, or a minimal reader supplied inside the scope, if that check is wanted.
- Matching hashes/sizes/counts/times prove only that these files exist now with these measured properties and are consistent with the tracked summaries. They do **not** prove provenance, historical identity (that these are the files used for any tracked result), deterministic reproduction, or end-to-end scientific validity. The SHA-256 values are recorded here so a future inspection can detect change; no earlier recorded hash exists to compare (NOT FOUND in tracked files).
- The a1/a2 mismatch (§6.1) is unresolved.
- `SUMU` and `CNTU` payloads were not read or recomputed; D/CI/p values are not reproduced.

## 9. Confirmations

No Lab file was altered, moved, renamed, deleted, copied, regenerated, normalized, repaired or re-saved. No experiment, protocol script, test, collector, validation or research job was run. No database, exchange/network service, credential or Production access. No raw rows, symbol lists, private absolute paths, hostnames, usernames or account identifiers are in this report; no binary was uploaded or attached. No source, test, configuration, data, result, registry, decision or project-state file was changed. The territory invariant and the four Owner-reserved access-control decisions are untouched.

---

## Addendum R3 (append-only correction; task V3-CAPABILITY-002-R3)

| Field | Value |
|---|---|
| Base / source ref | `54ac725d7572cf6fc53afd49622d2ea2a33e8934` (R3 assignment commit on top of review commit `68be0cf47f6e671a426e4b8794f46ed7b71446ca`); source files as at R2 source ref `5ed80017fd69b75749ec2173f8af6edfc410ed26` |
| Scope | Documentation only; the text above this addendum is unchanged |

**Superseded statement.** §5 of this report says, for the shape `(201, 6, 910)`: "910 equals the territory size (the symbol axis)". That statement was **incorrect** and is superseded by this addendum.

**Corrected interpretation.** The last axis of `SUMU` and `CNTU` has 910 **day-bin positions**: 182 discovery days × 5 bins. It is **not** a symbol axis and is not a measure of territory size. Source basis (re-read, not re-measured): in `protocols/exp0002_a1_run.py` and `protocols/exp0002_a3_run.py` line 13, `ND=D1-D0+1` (182 discovery days, 2026-01-31 … 2026-07-31) and `NB=5`; `SUMU` and `CNTU` are allocated with shape `(NSH, NK, ND*NB)` (a1 line 68, a3 line 69); values are aggregated into the last axis by `flat=day*NB+bin` (a1 line 104, a3 line 110: `flat=dd*NB+bb`); `protocols/exp0002_a1_report.py` and `exp0002_a3_report.py` (line 11–12, `ND=182`, `NB=5` at line 6) reshape the last axis to `(ND, NB)`. The symbol dimension is aggregated before the arrays are saved; the tracked runinfo records `symbols_used 543` for both runs. The axes of `(201, 6, 910)` are therefore: 201 shifts (the real shift 0 plus 200 null shifts), 6 keys, 182×5 day-bin positions.

**Unchanged.** The observed NPZ shapes and dtypes, the `NEV` values and comparisons (`NEV[0]` equals the power-table and calibration `real:` counts; the `a3` null means match the tracked a3 calibration; the `a1` null means match the tracked a2 calibration text and not the tracked a1 text), the R2 execution status (COMPLETE WITH DEVIATIONS), the evidence limits and the statement that parquet content aggregates were not verified remain exactly as reported above. The a1/a2 mismatch is not investigated or explained here.

**Confirmation.** No Lab or binary access in R3; no binary artifact was opened, hashed, loaded or copied; no script, test, protocol or data job was run; no source, test, data, configuration, result, runinfo, calibration file, decision or project-state file was changed. Only this report received an appended addendum.
