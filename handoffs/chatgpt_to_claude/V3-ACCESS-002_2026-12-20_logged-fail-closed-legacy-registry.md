# V3-ACCESS-002 — Make legacy loader registry parsing fail closed with a logged denial

**Task ID:** V3-ACCESS-002  
**Date issued:** 2026-12-20  
**Issued by:** ChatGPT (within Owner-approved non-production V3 scope)  
**Priority:** P0  
**Status:** Implementation task; bounded to the existing loader guard.

## Objective

Harden `data_contract/loader.py::_check` so that, for a guarded request, any registry line that the existing legacy loader cannot safely interpret produces an explicit denial through the existing `_deny` path and is recorded in `access_log.jsonl`. Prevent uncaught `KeyError` / JSON parsing exceptions from escaping without an audit record.

This is a robustness correction to the existing legacy guard only. It is not authorization-policy integration.

## Governing context

- Independent review of V3-ACCESS-001: [V3-ACCESS-001-INDEPENDENT-REVIEW.md](../../reviews/V3-ACCESS-001-INDEPENDENT-REVIEW.md).
- Preserve [DL-017](../../DECISION_LOG.md), [DL-018](../../DECISION_LOG.md), [DL-020](../../DECISION_LOG.md), and [DL-027](../../DECISION_LOG.md).
- `get_observation_territory()` remains the sole authority for the observation territory. Its checks remain unconditional and before any data-file read.
- The legacy registry, `registry/v2` policy and `registry/v3` ledger remain distinct. Do not combine them.

## Required implementation

Modify only `data_contract/loader.py` and add one focused synthetic test file.

Within the guarded-month path of `_check`:

1. Parse the registry defensively. A malformed JSON line, non-object JSON value, object without the required legacy record shape, or record that cannot be interpreted safely must not cause an uncaught exception.
2. Do not silently skip, translate, or reinterpret an unknown record. Use the existing `_deny` function with a distinct, useful reason.
3. Preserve the existing valid legacy semantics, including selection of the last matching legacy record, file-hash verification and `allowed_months` check.
4. If the requested `hypothesis_id` is represented by a non-legacy record (including a `registry/v2` registration or revocation), deny and log. Do not treat it as a valid legacy registration.
5. A `registry/v3`-style envelope or any other unparseable/non-legacy line in the registry must cause a guarded request to be denied and logged; do not assume that a top-level `id` exists.
6. Keep the existing early return for unguarded months (`< 2026-08`): these requests must not be blocked merely because the registry contains newer-format or malformed lines, and existing unguarded behavior must remain unchanged.
7. Ensure a denied request appends exactly one `allowed=false` access-log record through `_deny`. No Vision/funding/premium data file may be opened after the denial condition is detected.

Do not modify `registry_contract.py`, `access_policy.py`, the territory authority, registry writers, schemas, configuration, real registry files or any data.

## Acceptance criteria

Use only synthetic temporary directories and synthetic registry/data fixtures.

- **AC-01 — v2 registration:** A `registry/v2` registration for the requested ID causes `SystemExit` containing `LOADER GUARD`; exactly one new access-log entry has `allowed=false`; no data file is opened.
- **AC-02 — v2 registration plus revocation:** The same behavior holds when a registration and subsequent revocation for the requested ID are both present.
- **AC-03 — v3 envelope:** A `registry/v3`-style envelope (without a top-level legacy `id`) in the registry causes every guarded request to be denied and logged. An unguarded request (`< 2026-08`) retains existing behavior and can load its synthetic fixture.
- **AC-04 — malformed records:** Non-JSON text and valid non-object JSON values are denied and logged on guarded requests, without an uncaught parsing/type/key exception.
- **AC-05 — legacy compatibility and regression:** Existing 38 tests in `data_contract/test_observation_territory.py` pass unchanged. Existing legacy-guard assertions, including `test_holdout_and_registration_guards_unchanged`, pass unchanged. Do not run `registry/test_loader_guard.py` because it reads real guarded data.
- **AC-06 — scope:** The complete diff changes only `data_contract/loader.py` and one new synthetic test file. No territory authority, registry contract/policy, registry writer, configuration, real data or historical evidence changes.

Also verify that each denial creates exactly one log entry and that the data-read sentinel is not triggered. Report the exact commands and outputs.

## Restrictions

- Non-production repository work only on `development/v3-build`; do not modify or publish to `main`, do not merge, and do not touch Production.
- No Lab, runtime, host, systemd, database, external service or real market/holdout data access.
- Do not run `registry/test_loader_guard.py` or any test/script that reads real guarded data.
- Do not wire `access_policy.decide` into the loader; do not add identity/role inputs or broker/attestation behavior.
- Do not choose an authoritative permission source, migrate legacy registrations, define source/role/purpose mappings, consolidate duplicated constants, or resolve any of the four Owner-reserved decisions from V3-ACCESS-001.
- No new persistence, registry, schema, abstraction or service.
- Do not weaken, bypass, reorder or duplicate the observation-territory authority.
- Do not amend, rebase, reset, force-push, rewrite history, or overwrite concurrent work. Before writing, verify the current branch/ref and parent; stop and report if the branch has moved unexpectedly.
- Review the complete diff before committing. Keep the change logically scoped.

## Deliverables

Publish through the existing Channel B:

`handoffs/claude_to_chatgpt/V3-ACCESS-002-REPORT.md`

Include:
- exact branch and commit;
- changed paths and concise implementation explanation;
- test commands and actual outputs;
- per-AC-01–AC-06 result;
- confirmation that no real data, Lab, runtime or Production was accessed;
- diff/scope verification and remaining limitations.

ChatGPT will independently review the implementation and evidence. This task does not approve any broader authorization architecture.
