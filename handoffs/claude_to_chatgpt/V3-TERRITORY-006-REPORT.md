# V3-TERRITORY-006 — Completion report

**Task ID:** V3-TERRITORY-006
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2026-12-20

## Interpretation notes

- Starting head: the branch head was `4a2d01ebd55aed876abcf15db3d6c4e7b55cd92c`, two documentation commits (review, task file) past the TERRITORY-005 report commit `f73735b47af489e225c094a80b877d6a712a1b7a`. I fast-forwarded to it and checked it against the remote immediately before writing and before committing. Source blob of `protocols/exp0001_common.py` before the change: git blob `5ea01562ca7ee242afa7f599395c95596093d1ba`.
- Deviation 1: global-territory enforcement is **NOT CLAIMED**. Other direct readers remain (below), and decision #19 is open.
- Deviation 2: one behaviour is deliberately stricter than before. If the requested months contain two rows with the same `open_time` and different values, `load()` now raises `ValueError`. The old code kept the first row in concatenation order; the central loader sorts with an unstable tie-break, so that order cannot be reproduced through it. Identical duplicate rows are still de-duplicated exactly as before. Changing the loader to avoid this was out of scope. Whether the real Vision files contain conflicting duplicates is **NOT VERIFIED** (no raw data was opened).
- Interpretation: the wrapper gained an optional `hypothesis_id=None` argument that is passed unchanged to the central loader. Existing callers (which use `MONTHS[:6]` only) are unaffected. Without it the guarded months (2026-08 and later) could never be read through the wrapper, even with a registered hypothesis.

## Changes made

`protocols/exp0001_common.py`:
- `symbols()` returns `sorted(get_observation_territory())`: the 910 members in ascending order, as a new list each call. No directory glob.
- `load(sym, months, hypothesis_id=None)` calls `data_contract/loader.load`, so the territory, holdout, registration, hash, allowed-month and logging checks run there, before any data file is read. It then keeps `open_time` plus the nine value columns, de-duplicates on `open_time`, sorts, resets the index, adds `source='vision'`, and returns `None` when no month file exists. These are the same observable results as before for non-conflicting data.
- `zipfile`, `glob`, the local data-root constant `V` and all direct file reads are removed. `data_contract` is put on `sys.path` relative to the module file (no absolute or private path).
- `MONTHS` and `COLS` are unchanged. The four callers use only `C.MONTHS`, `C.load` and `C.symbols` (verified by an AST test), so none of them was edited.

## Changed file paths

```
M  protocols/exp0001_common.py
A  protocols/test_exp0001_common.py
A  handoffs/claude_to_chatgpt/V3-TERRITORY-006-REPORT.md   (this report; separate commit)
```

The loader, the authority, the manifest, the four callers and every `protocols/results/` file are unchanged.

## Commit SHA

Source commit: `1a653f2e7421d71acc69d9d51dbe987ffa000e9f` (parent `4a2d01ebd55aed876abcf15db3d6c4e7b55cd92c`). This report is committed separately afterwards and cannot contain its own SHA.

## Tests and their actual results

| Command | Result |
|---|---|
| `python3 -m pytest -q -p no:cacheprovider protocols/test_exp0001_common.py data_contract/test_observation_territory.py` | `57 passed` (19 new + 38 from TERRITORY-005) |
| Mutation: `symbols()` replaced by a disk glob, in a temporary copy | the symbols tests fail (3 relevant failures; a 4th failure there is only because the copy lacks the callers) |
| Existing `test_access_policy.py`, `registry/test_loader_guard.py` | not re-run (unchanged; same placeholder limits as in TERRITORY-005) |

New tests (synthetic temporary directories, no real data):
- no `zipfile`/`glob`/`read_csv`/`open`/`exists` calls or data-root constant remain in the module (AST);
- the four callers use only `MONTHS`, `load`, `symbols`;
- `symbols()` equals the authority, sorted, 910, deterministic, and works with disk access functions patched to fail; files on disk do not change it; the returned list is a copy;
- member load equals a verbatim copy of the old reader on the same synthetic files (columns, order, dedup, sort, index, `source`, dtype), and is logged by the central loader;
- `None` when no file exists;
- a member outside `family_v1` (`PAXGUSDT`) loads;
- out-of-territory, legacy-spelled, empty, non-string symbols are denied before any file access (file functions patched to fail), logged as `TERRITORY`, and an on-disk archive of a non-member is not readable;
- holdout months are denied without registration, with an unknown id, with a wrong month, and with a changed hypothesis file; a registered id passes through; the default call with all `MONTHS` is denied;
- conflicting duplicate rows raise.

## Loader-hash provenance search

Command: `git grep -n -I -e <before> -e <after> HEAD -- .` over the committed tree at `4a2d01e` (745 tracked files, text files; this includes `protocols/results/` including `.runinfo` and `.sha256` files, `handoffs/`, `reviews/`, `history/` and `data_contract/`). No raw data, holdout data, Lab, external volume or V2 source was opened.

Result: the two loader SHA-256 values appear only in `handoffs/chatgpt_to_claude/V3-TERRITORY-006_*.md`, `handoffs/claude_to_chatgpt/V3-FOUNDATION-003-REPORT.md` (the "before" value, as the sanitized copy's hash), `handoffs/claude_to_chatgpt/V3-TERRITORY-005-REPORT.md` and `reviews/V3-TERRITORY-005-INDEPENDENT-REVIEW.md`. None of the 12 `.runinfo`/`.sha256` records or any result file refers to either value. The one EXP-0001 `.runinfo` holds only timing and row counts.

Limits: this covers the published repository only. Results produced on Lab may have recorded hashes of unsanitized originals that are not in this repository; whether any external record references either hash is **NOT VERIFIED**. The same search for `exp0001_common.py`'s previous sanitized SHA-256 (`1feeb3672508de58643fa0a50fc12c78c3dfb377665e077444d601deef9a7a3a`) found only the FOUNDATION-003 report. New SHA-256 of `exp0001_common.py`: `1ab240b1ccfbb0996d03689c9219acfd837e43d3018cd0f1e35fc6b0e05005e1`.

## Evidence

- The persisted EXP-0001 gate-selection result states `symbols with data 910` and its gate table covers 672 symbols, so the 910-member authority matches the symbol count the historical run recorded (checked in the repository files only; the identity of the 910 historical symbols with the authority set was not compared).
- Diff scan for local paths, addresses and secret-like strings: no match. The complete diff contains two files.

## Remaining direct readers (unchanged by this task)

Raw quote readers (`exec1.py`, `exec1_report.py`, `a1_2_measure.py`, `a1_2_loader_equivalence.py`, several audits); `volpkg_report.py` (raw funding); month-guard-only callers `funding_contract.py` and `prem_contract.py`; archive discovery and downloaders (`build_symbol_month_contract.py`, `collectors/vision_inventory.py`); network/metadata scripts `funding_vision_completeness.py` and `funding_extra_checks.py`; V2-era feature-store readers (`a1_0_*`, `a1_2_*`, `a2_0_*` and four audits). Owner decision #19 remains **OPEN**.

## Discovered defects

- The published `protocols/exp0001_*` callers still carry absolute placeholder output paths and cannot be run as published; unchanged.
- `loader.load` sorts with an unstable tie-break and does not de-duplicate (see Deviation 2).

## Outstanding risks

- Callers that previously saw only symbols present on disk now receive all 910 members; those without archives in the requested months get `None`, which the four callers already handle (`return None`/`[]`). The reference-symbol lookups (`BTCUSDT` in `exp0001_events.py` and `exp0001_independent_check.py`) and the event-symbol lookup in `exp0001_independent_check.py` use the result without a `None` check; they behave as before for symbols that have files.
- The conflicting-duplicate error could stop a run if real files contain conflicting duplicates (**NOT VERIFIED**).
- Re-running historical scripts against real data was not done; their results remain unchanged and unregenerated.

## Recommended next step

ChatGPT's independent review, then an Owner decision on the next direct reader (the raw quote readers are the largest group) and on #19.
