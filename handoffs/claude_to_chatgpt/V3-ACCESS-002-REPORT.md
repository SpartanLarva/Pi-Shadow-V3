# V3-ACCESS-002 — Completion report

**Task ID:** V3-ACCESS-002
**Execution status:** COMPLETE
**Date:** 2026-12-20

## Interpretation notes

- Branch `development/v3-build`; parent (starting head, verified equal to the remote head before the commit) `a4db91d3329b6a21e393912151ca232b69895995`; `main` unchanged at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.
- Whitespace-only lines of `hypotheses.jsonl` are treated as holding no record and are ignored (previously they raised an uncaught `JSONDecodeError`). This is the one point where behaviour is looser than before on a malformed input; every non-blank line is still either a valid legacy record or a logged denial.
- Per task item 5, one non-legacy line anywhere in the registry denies every guarded request (also requests for other ids), not only requests for the id on that line.

## Changes made

`data_contract/loader.py`: `_check` no longer parses the registry inline. The new helper `_legacy_registry(hid, rec)` reads `hypotheses.jsonl` line by line and requires every non-blank line to be a legacy hypothesis record: a JSON object with no `schema` key and with `id` (str), `file` (str), `sha256` (str) and `allowed_months` (list); extra keys are accepted. Anything else calls the existing `_deny`: non-JSON text (also deeply nested JSON that raises `RecursionError`), a non-object value, a `registry/v2` record, a `registry/v3` envelope, a record with a missing or mis-typed legacy key, an unreadable or non-decodable file. Reasons are distinct and name only the line number (and, if the line is the record of the requested id, that fact); line content is never logged. If the registry file does not exist the result is unchanged (empty list, then "not registered"). The selection of the last matching record, the file-hash check and the `allowed_months` check are untouched, the early return for months below `GUARD_FROM` is untouched, and the territory checks (`_terr_symbol`, `_terr_quotes`) are not moved or modified.

`data_contract/test_loader_legacy_registry.py`: 50 synthetic tests (temporary directories, monkeypatched roots, a sentinel that fails the test if any data file is opened after a denial).

## Changed file paths

```
M  data_contract/loader.py                       (21 insertions, 2 deletions)
A  data_contract/test_loader_legacy_registry.py
A  handoffs/claude_to_chatgpt/V3-ACCESS-002-REPORT.md   (this report, committed separately)
```

`data_contract/loader.py` SHA-256 before: `d01e8d64333186d09ae0431406a9a9a5d568e4ed470ce66bae3229bb9f74ca60`; after: `8a91476071695bf7a0075e15834caee0abc64d8f55c5d3ad7a0a75101f6d3358`.

## Commit SHA

Source commit `10bf6b8b198f49813e2b18445195b88e9d08b0d0` (subject `V3-ACCESS-002: fail closed with a logged denial on uninterpretable legacy registry lines`), pushed to `development/v3-build`. This report is committed separately afterwards; a report cannot contain its own SHA.

## Tests and their actual results

Python 3.13.18, pytest 9.1.1. All commands run with `PYTHONDONTWRITEBYTECODE=1` from the repository root.

| Command | Result |
|---|---|
| `python3 -m pytest -q -p no:cacheprovider data_contract/test_loader_legacy_registry.py` | 50 passed |
| same file against the previous loader (`git show a4db91d:data_contract/loader.py` temporarily in place, restored afterwards; diff verified) | 40 failed, 10 passed: the new tests detect the old behaviour |
| `python3 -m pytest -q -p no:cacheprovider data_contract/test_observation_territory.py` | 38 passed (unchanged file) |
| `python3 -m pytest -q -p no:cacheprovider data_contract/test_observation_territory.py::test_holdout_and_registration_guards_unchanged` | 1 passed |
| `python3 -m pytest -q -p no:cacheprovider protocols/test_exp0001_common.py protocols/test_exec1_quotes.py` | 36 passed (extra regression run of the loader consumers) |

Not run: `registry/test_loader_guard.py` (reads real guarded data, forbidden), `data_contract/test_access_policy.py` (reads a placeholder real-registry path), `test_ledger_v3.py` (unrelated).

## Evidence — acceptance criteria

| AC | Result | Evidence (tests in the new file) |
|---|---|---|
| AC-01 v2 registration | PASS | `test_ac01_v2_registration_denied_and_logged` for all 5 guarded functions (`load`, `load_funding`, `load_premium`, `check_funding_months`, `check_premium_months`): `SystemExit` containing `LOADER GUARD`, exactly one new access-log line with `allowed=false` whose reason is the exit text, the no-disk sentinel never fired |
| AC-02 v2 registration + revocation | PASS | `test_ac02_…` for the same 5 functions |
| AC-03 v3 envelope | PASS | `test_ac03_v3_envelope_denies_every_guarded_request` (5 functions; also with no id), `test_ac03_envelope_denies_even_with_a_valid_legacy_record_present`; `test_ac03_unguarded_months_keep_existing_behaviour` (v3, v2, text and array lines with month 2026-01: `load`, `load_funding`, `load_premium` return their synthetic rows, the two `check_*` calls pass, 5 allowed log lines) |
| AC-04 malformed records | PASS | 9 non-JSON/non-object values (text, truncated JSON, `null`, number, string, array, `true`, array of object), a malformed line after a valid record, 200000-deep nesting, non-UTF-8 bytes, 9 records without the legacy shape: each denied and logged once, no uncaught exception |
| AC-05 regression | PASS | 38 passed in `test_observation_territory.py` unchanged; `test_holdout_and_registration_guards_unchanged` passed; additional legacy checks in the new file (last matching record wins, hash mismatch, month not allowed, unregistered id, missing registry file, extra keys, blank lines) |
| AC-06 scope | PASS | `git diff --stat a4db91d HEAD` at the source commit: `data_contract/loader.py` and `data_contract/test_loader_legacy_registry.py` only; the territory authority, `registry_contract.py`, `access_policy.py`, registry writers, configuration and data are untouched |

Further checks: every denial writes exactly one log line (also over five repeated calls); a non-member symbol with a v3 envelope in the registry is still denied by the territory check first (one `TERRITORY` log line), so the territory check stays unconditional and ahead of the registry check.

No real data, Lab, runtime, Production, network or real registry was accessed; all fixtures live in pytest temporary directories.

## Discovered defects

None new. Previously reported items from V3-ACCESS-001 that remain by design out of scope: untracked real registry files, duplicated constants (quote lock, month sources).

## Outstanding risks

- Strictness: one non-legacy or malformed line now denies all guarded requests until the registry is repaired. If the real `hypotheses.jsonl` (not available to this review; content UNKNOWN) contains a line without the four legacy keys, guarded loads will be denied. Earlier documentation describes the legacy shape as `{id,file,sha256,allowed_months,git_head,registered_utc}`.
- Failures when reading the registered hypothesis file itself (for example a directory in place of the file) still raise uncaught after the registry parse; that is outside the registry-parsing scope of this task.
- The registry is opened with the default text encoding as before; non-decodable bytes are now a logged denial.
- The Owner-reserved decisions of V3-ACCESS-001 (authoritative permission source, identity, legacy migration, source/role mapping) are untouched and remain open.

## Recommended next step

ChatGPT independent review of the diff and the evidence; a separate task may check the real registry's line shapes read-only before this guard is relied on in production use.
