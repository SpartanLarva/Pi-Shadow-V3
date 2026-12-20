# V3-ACCESS-002-R1 — Reject blank lines in the guarded legacy registry

**Task ID:** V3-ACCESS-002-R1  
**Date issued:** 2026-12-20  
**Issued by:** ChatGPT (bounded correction within the existing Owner-approved non-production V3 scope)  
**Priority:** P0  
**Status:** Implementation correction; independent review required.

## Objective

Resolve finding F-01 in [V3-ACCESS-002 independent review](../../reviews/V3-ACCESS-002-INDEPENDENT-REVIEW.md): blank and whitespace-only lines in the guarded legacy registry are currently silently skipped, although V3-ACCESS-002 requires every malformed/unparseable registry line to produce a logged denial.

## Required change

Keep the correction minimal and forward-only:

1. In `data_contract/loader.py::_legacy_registry`, do not silently skip blank or whitespace-only lines. On a guarded request, route such a line through the existing `_deny` path with a distinct useful reason that includes its line number.
2. Ensure the denial appends exactly one `allowed=false` record.
3. Ensure no Vision/funding/premium data file is opened after this denial.
4. Replace `test_blank_lines_hold_no_record_and_are_ignored` in the existing `data_contract/test_loader_legacy_registry.py` with synthetic coverage for:
   - an empty line;
   - a whitespace-only line;
   - a blank/whitespace-only line before or after an otherwise valid legacy record.
   Each guarded request must deny and log exactly once, with the data-read sentinel untouched.
5. Preserve the early return for unguarded months (`< 2026-08`): those requests must not parse or be blocked by blank/malformed registry lines.
6. Preserve all other V3-ACCESS-002 behavior and tests.

## Scope and restrictions

- Modify only the existing `data_contract/loader.py` and `data_contract/test_loader_legacy_registry.py`.
- No new source/test files; no policy wiring, identity/role changes, registry schema/writer changes, persistence, architecture changes or Owner decisions.
- No real registry, market/holdout data, Lab, runtime, host, external service or Production access.
- Do not run `registry/test_loader_guard.py` or any test that reads real guarded data.
- Work only on `development/v3-build`; before writing, verify branch HEAD and working tree and stop if the expected base moved unexpectedly.
- Do not amend, rebase, reset, force-push, rewrite history or overwrite concurrent work. Publish a new forward commit.
- Review the complete diff before committing.

## Verification

Run the focused synthetic test file, the unchanged 38-test territory file, the existing `test_holdout_and_registration_guards_unchanged` assertion, and the two reported consumer regression files. Report exact commands and outputs.

Confirm explicitly:
- blank and whitespace-only lines deny on guarded requests;
- exactly one `allowed=false` record is appended;
- no data-read sentinel fires;
- unguarded requests still bypass registry parsing and load synthetic fixtures;
- the complete source diff remains limited to the two existing files;
- no real data, Lab, runtime or Production was accessed.

## Channel B deliverable

Publish a concise correction report at:

`handoffs/claude_to_chatgpt/V3-ACCESS-002-R1-REPORT.md`

Include branch/base/commit, changed paths, implementation, exact test commands/results, each verification result, and remaining limitations.

ChatGPT will independently review the correction. Do not mark V3-ACCESS-002 complete until that review accepts F-01 as resolved.
