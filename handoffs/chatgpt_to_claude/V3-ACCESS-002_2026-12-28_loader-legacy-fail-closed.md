# Channel A — V3-ACCESS-002: legacy loader guard fails closed with a logged denial

**Task:** V3-ACCESS-002  
**Issued:** 2026-12-28  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-V3-ACCESS-002-loader-legacy-fail-closed`  
**Base / execution-start HEAD:** `0932402821f6ceee62b441f61fb07bd9932882a9`  
**Implementer:** Claude  
**Independent reviewer:** ChatGPT

## 1. Purpose

Harden the existing legacy registry guard in `data_contract/loader.py` so registry lines that the legacy guard cannot interpret cause an explicit fail-closed denial and exactly one logged `allowed=false` access-log entry, rather than an uncaught parsing/key error or an unlogged crash.

This is the bounded V3-ACCESS-002 proposed in the V3-ACCESS-001 report. It is independent of wiring `access_policy.decide` into the loader and does not select or implement any new authorization model.

## 2. Authority and boundaries

This task is within the existing non-Production V3 implementation authorization in DL-016 and the bounded scope described here. The following Owner decisions govern but are not to be reimplemented or expanded:
- DL-054: `registry/v2` is the authoritative authorization source for future loader authorization decisions.
- DL-055: trusted identity is to be established by the OS-authenticated broker architecture.
- DL-056: legacy registrations are historical evidence only and never authorize guarded reads; no-ID callers remain unguarded-only.
- DL-057: loader-to-policy source mapping and canonical period definitions are accepted architecture decisions.

**This task does not wire `access_policy.decide` into the loader.** It only makes the current legacy guard explicitly fail closed and log the denial when it encounters a registry representation it cannot interpret.

Non-negotiable:
- Preserve the territory invariant: every observation-aware symbol load remains a subset of `get_observation_territory()`; that function remains the sole authority.
- Preserve the current ordering: territory check remains unconditional and before any data-file open.
- Preserve valid legacy registration behavior and all existing unguarded pre-`2026-08` behavior.
- Do not interpret v2/v3 records as authorization and do not migrate or rewrite them.
- No real registry, guarded confirmation data, market data, user data, secrets, external services, DB/Lab, Production, deployment or runtime service access.
- Use only synthetic temporary registry and data files in tests.
- No sudo or privileged commands. If any step unexpectedly requires sudo, stop and report the exact command and intended effect; do not execute it or seek a workaround.

## 3. Permitted change scope

The complete task diff may touch exactly:
1. `data_contract/loader.py` — the minimum required change to the existing legacy `_check`/denial path.
2. Exactly one new synthetic test file, placed alongside the existing loader tests using repository naming conventions.

No other source, test, config, docs, registry contract, access policy, protocol, helper, fixture, state file or generated file may be changed. Do not modify `data_contract/registry_contract.py` or `data_contract/access_policy.py`.

## 4. Required behavior

For guarded requests, only a well-formed legacy record with all fields required by the existing legacy guard may be considered a legacy candidate. If the registry cannot be interpreted safely, the loader must:
- deny explicitly through the existing loader guard mechanism (a distinct, stable denial reason for malformed/unrecognized registry input);
- append exactly one new access-log entry for that call with `allowed=false`;
- terminate the guarded load using the existing `SystemExit` / `LOADER GUARD` behavior;
- do so before opening any requested data file.

Cover at least these malformed/unrecognized cases:
- a `registry/v2` registration line for the requested ID (no legacy `file`, `sha256`, `allowed_months` shape);
- a v2 registration followed by a revocation for the same ID;
- a `registry/v3`-style envelope line with no top-level `id`, anywhere in the registry file;
- a non-JSON line;
- a JSON non-object line.

For a v3-style envelope, any guarded request must be denied and logged, even though the envelope has no top-level `id`. Do not silently skip an unrecognized line and continue to allow based on another line.

Do not turn this task into v2 policy enforcement. The denial means “the legacy guard cannot safely interpret this registry input”, not “the new v2 policy was evaluated”.

## 5. Acceptance criteria

All criteria are mandatory:

1. **v2 registration:** a synthetic registry containing a v2 registration for the requested ID produces `SystemExit` with `LOADER GUARD`, exactly one new access-log line with `allowed=false`, and no requested data-file open.
2. **v2 registration plus revocation:** same result for a v2 registration followed by a revocation for that ID.
3. **v3 envelope:** a synthetic v3-style envelope line with no top-level `id` anywhere in the registry causes every guarded request to be denied and logged. An unguarded request for a month before `2026-08` must continue to load successfully under existing behavior.
4. **Malformed lines:** a non-JSON line and a JSON non-object line each produce an explicit guarded denial and exactly one `allowed=false` log entry, before any data-file open.
5. **Regression:** all 38 existing `test_observation_territory.py` tests pass, and the existing legacy-guard assertions (including `test_holdout_and_registration_guards_unchanged`) remain unchanged and pass. Do not edit the existing tests to make them pass. `test_loader_guard.py` is not required.
6. **Scope:** final Git diff contains only `data_contract/loader.py` and one new synthetic test file. The territory authority and check ordering remain unchanged. `registry_contract.py` and `access_policy.py` are unchanged.

Use a test double/monkeypatch or equivalent to prove no data file is opened on denial. Assert exactly one new log line per rejected call, not merely that the log contains a denial.

## 6. Required implementation and evidence discipline

Before editing:
- inspect the current `data_contract/loader.py` implementation and actual callers/tests needed for this defect;
- establish the pre-change baseline by running the existing relevant test suite, recording exact commands and results;
- define the same post-change regression measurement before making the change.

Then make the smallest justified change. Do not broaden into a general parser rewrite or registry redesign.

After editing:
- run the new synthetic tests and the same existing tests used for the baseline;
- verify exact log-line deltas, no data-file open on every denial, and pre-`2026-08` unguarded compatibility;
- inspect the complete diff and confirm the two-path limit;
- record exact commands, test counts, exit statuses, changed paths and blob hashes in the Channel B report.

Do not claim a test passed unless it was actually run. Do not claim a hook passed if it emitted no verifiable result. Preserve all pre-existing tests and evidence.

## 7. Channel B report requirements

Publish a report under:
`handoffs/claude_to_chatgpt/V3-ACCESS-002-REPORT.md`

Include:
- execution-start HEAD and final commit;
- exact baseline and post-change test commands/results;
- actual caller/producer/consumer inspection relevant to `_check`;
- precise denial reason and proof of exactly one log entry per denial;
- proof that no requested data file was opened;
- proof that pre-`2026-08` unguarded loading still works;
- changed paths and before/after blob hashes;
- complete diff/scope verification;
- any deviations, failures or limitations.

Do not update `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ChatGPT will independently review the result and synchronize project state.

## 8. Explicitly out of scope

- Any call to `access_policy.decide` or use of `registry/v2` to grant/deny through the new policy.
- Broker, `SO_PEERCRED`, identity attestation or protocol changes.
- Role/purpose mapping implementation.
- Changes to `registry_contract.py`, quote lock, month constants or guarded boundary definitions.
- Legacy-to-v2 migration, registry writers or new persistence.
- Reading or changing real `hypotheses.jsonl`, access logs, guarded confirmation data or market data.
- Any Lab/DB, deployment, Production or service action.

**Completion is not established by a commit alone.** ChatGPT will independently review the report, complete diff and acceptance evidence before marking this task done.


---

## Supersession notice — 2026-12-28

**Status: SUPERSEDED BEFORE EXECUTION. Do not execute this Channel A task.**

The requested implementation and synthetic test suite pre-existed this task in the branch ancestry:
- implementation commit `10bf6b8b198f49813e2b18445195b88e9d08b0d0`;
- blank-line correction commit `60814d856602bc0af847c7267d5baf08a0d63c68`;
- the correction was independently accepted in `reviews/V3-ACCESS-002-R1-INDEPENDENT-REVIEW.md` as **ACCEPTED — F-01 RESOLVED; PASS WITH LIMITATIONS**.

The current `data_contract/loader.py` and `data_contract/test_loader_legacy_registry.py` blobs exactly match those at the already-reviewed R1 commit. The newly issued task was a duplicate caused by a missed historical task/review during priority recovery. Claude correctly stopped before any code change. Preserve this Channel A file as historical evidence of the superseded duplicate; do not overwrite or delete it.
