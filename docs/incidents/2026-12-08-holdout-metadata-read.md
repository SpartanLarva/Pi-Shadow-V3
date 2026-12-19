# INCIDENT 2026-12-08: direct read of holdout quotes metadata (Audit 0.2)

Status: documented retroactively. Written 2026-12-08 after the fact.
Classification: real rule violation (holdout access outside the loader). Results not used.

## What happened
During Audit 0.2 (read-only), part C (quotes coverage), a coverage query was run by Claude
directly against the quotes files, bypassing `data_contract/loader.py`.
The query touched quotes day directories dated 2026-12-05 and later
(QUOTES_HOLDOUT_FROM = 2026-12-05), i.e. the quotes holdout.

## When
TIME_APPROXIMATE: 2026-12-08 16:30-16:35 UTC (about 18:30-18:35 Europe/Sofia).
The exact time was not recorded. The Lab journal (sshd/systemd) shows Lab bridge SSH sessions in that window.
Most likely candidate: session-271, 16:31:21-16:31:22 UTC (2.2 s CPU over about 1 s wall time, 103.6M peak memory).
This is only the most likely candidate, not established fact; journald does not store command contents.

## What was read
- Source: parquet files under `<DATA_ROOT>/raw/quotes_1m/` for days >= 2026-12-05.
- Columns read: `symbol`, `spr_bps_med`, `n`.
- Operation type: aggregation (coverage/count-style summary per day/symbol). No row-level values were
  listed or recorded and no time series was reconstructed.

## What was not read
- No other columns (no other quote fields were selected).
- No content-level analysis of spread values, and no use of any result for hypotheses, selection or parameters.
- Quote days before 2026-12-05 are outside the holdout and are not part of this incident.

## Use of the result
The output of this query was excluded from all Audit 0.2 conclusions, was not repeated, and was not
used for any decision. The coverage conclusions in Audit 0.2 rely only on non-holdout days.

## Why there is no entry in registry/access_log.jsonl
The access log schema cannot represent this event unambiguously:
- `allowed` is the loader guard's decision; the guard did not take part, so true or false would both mislead.
- There are no fields for the columns read or for the operation type; the existing `quotes_retro`
  precedent folds these into free text and still sets `allowed: true`.
The log format is not changed for a single historical incident, and no compatible-looking record was invented.
This document is the record. The access log stays unmodified.

## Follow-up (not done here)
Enforcement by broker plus OS-level isolation is being evaluated in Phase 0 (Audits 0.3-0.5). No implementation yet.

## Addendum 2026-12-08 (evening): structural metadata exposure in Audits 0.4 and 0.5
Documentation of an event that already happened; not new research. Approved for recording by the reviewer.

What was read (structural metadata only, in the read-only OS/layout audits 0.4 and 0.5, over `quotes_1m`):
- Directory and file counts for the whole `quotes_1m` tree (31 day directories, 2499 files), which includes holdout days (>= 2026-12-05).
- The distribution of file modes/permissions.
- Names and modes of the 3 newest files inside the 2026-12-08 day directory, and a `stat` of the 2026-12-05 directory.

Protected days were touched: yes (2026-12-05 .. 2026-12-08). Values and content were not read: no parquet content, no
column values, no row counts taken from file content. Only names, sizes/modes and counts of directory entries.

Why `registry/access_log.jsonl` does not represent it: same reasons as above (no field for operation type; `allowed` is a loader-guard
decision and the guard did not take part). The log format is not changed and the file stays unmodified.

Classification under the Phase 1B rule (LIST/METADATA over protected rows is an exposure): this is a METADATA/LIST-type touch of
protected days, with no value or content exposure. It is recorded here and not repeated.
