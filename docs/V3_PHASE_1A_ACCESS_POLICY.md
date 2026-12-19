# Phase 1A: Registry Contract & Access Policy (code-only foundation)

Status: implemented and tested locally, 2026-12-08. No broker, launcher, OS users, units, sudoers or permission changes.

## Files
- `data_contract/registry_contract.py`: registry v2 record formats in the existing `registry/hypotheses.jsonl` (registration + revocation),
  strict validators, period tokens, canonical record hash. Pure (no filesystem).
- `data_contract/access_policy.py`: `decide(identity, request, records, now_utc) -> Decision(allow, code, reason, record)`. Pure, fail-closed.
- `data_contract/test_access_policy.py`: 32 tests after Phase 1A.1 (19 original + 13 hardening; negative + regression + read-only check of the historical registry).
- Unchanged: `loader.py`, `register_hypothesis.py`, `hypotheses.jsonl`, `access_log.jsonl` (sha256 identical before/after).

## Contract rules
- Legacy records (no `schema`) are historical evidence: always DENY, never repaired or reinterpreted. `[""]`/`["none"]` allowed_months are legacy.
- v2 registration: experiment id, component 1..12, protocol identity (commit, tree, entrypoint, env_sha256), roles -> source -> period tokens,
  registered_utc, expires_utc. Revocation is an explicit append-only record. Ids are immutable (two registrations = DENY).
- Period tokens: months for `vision_*`, days or day ranges for `quotes_1m`; empty/`""`/`none` invalid; a period cannot carry two roles.
- The access matrix of the backbone spec (section 7) is applied twice: at registration validation and at decision. Bot Factory (11) gets
  Strategy Development only with purpose `conformance`. `quotes_1m` days >= 2026-12-05 stay manually locked (loader rule).
- Identity must be a `VerifiedIdentity` made by `attest()`. In-process this is not a security boundary; the boundary is the future broker
  (SO_PEERCRED -> PID -> cgroup -> active experiment) which alone will run this policy.

## Measured (in memory, no data read)
legacy: 7 records x 12 components x 5 roles -> 0 unintended ALLOW; 12/12 invalid periods DENY; 11/11 wrong components DENY;
grid over 5 roles x 3 sources x 7 months: ALLOW cells == granted scope exactly (4/4); foreign roles 0 ALLOW.

## Not done / remaining limits
- `loader.py` does not call the policy yet; `register_hypothesis.py` does not write v2 records (no registry writes in this phase).
- No cross-experiment "spent holdout" tracking (roles marked "Изразходван" in the spec); no per-component raw-data rules for components 1-4, 6.
- Existing `registry/test_loader_guard.py` was NOT run as a baseline: it reads guarded months (>= 2026-08) of real data. Baseline = sha256 of the
  files above plus the pure tests.
- Execution-environment identity (`env_sha256`) is only compared, not produced: producing it belongs to the trusted launcher phase.
- Policy relies on the checkout/venv being immutable for `v3-research` (later phase).

## Phase 1A.1: minimal policy hardening (2026-12-08)
Corrections from the independent review of d057922 (H2, M1, M2, M6). No architecture change, no loader/registry/V2 change.
- **Time validity:** `registered_utc <= now < expires_utc` (start inclusive, expiry exclusive). New code `NOT_YET_VALID`. `now_utc` is a TEST SEAM,
  not a trusted clock; the future broker must use its own clock and never take time from a client.
- **Canonical formats:** ASCII digits only, full-string match (`fullmatch`, no `$`), then parse + exact round trip (`date.isoformat()`,
  `strftime`). Applied to month/day/range tokens, requested periods, timestamps and commit/tree/env hashes. Newline, whitespace, Unicode and
  fullwidth digits, and other aliases are rejected. The quotes lock now compares real dates, not strings.
- **Immutable constants:** `ACCESS_MATRIX`, `CONDITIONAL_PURPOSE`, `MANUALLY_LOCKED` are read-only mappings. This stops accidental mutation only;
  rebinding a module attribute or any in-process code is NOT prevented (same Phase 1A limit as `attest()`).
- **Failure boundary:** expected malformed input (`registry_contract.MalformedInput`: non-JSON values, non-object records, unsupported types) gives an
  explicit DENY (`MALFORMED_INPUT`, `REGISTRY_MALFORMED`). Unexpected internal errors are not swallowed and propagate; the future broker must treat
  any exception as DENY and log it.

### Findings carried forward (not in this change)
- H1 `attest()` is forgeable in-process: accepted Phase 1A limit. Phase 1B: broker builds identity from SO_PEERCRED + cgroup/unit; clients send only a request; no public `attest()`.
- M3 registry integrity: broker reads its own authoritative registry and logs the exact record hash, policy version, identity source and reason.
- M4 holdout consumption: architectural blocker for automated validation (atomic reservation/consumption, no two experiments on the same Validation Holdout).
- M5 operation-level access (read / listing / statistics) and purpose per component.
- L1-L4: parser differential (`splitlines` vs `\n`), bare `import registry_contract` (path shadowing), brittle/weak tests and doc measurements not reproducible
  from the repo, undocumented semantics (future `revoked_utc` acts immediately, no maximum validity window).
