# V3-ACCESS-001 — Completion report

**Task ID:** V3-ACCESS-001
**Execution status:** COMPLETE (evidence-only source and dataflow review)
**Date:** 2026-12-20

## Interpretation notes

- Reviewed branch `development/v3-build`, commit `0c0e7ba505f32c4911dc5fa69b51772fe6581df5` (working tree clean at start and at end; `main` is `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`). Last commits touching the reviewed files: `loader.py` `65e27d3dfcbec19e3cd43b4842d3f98c01d1b292`; `registry_contract.py` and `access_policy.py` `a06341868b1022319c19353d189c6592d62bba48`.
- Absence claims are bounded to tracked files of this commit (`git grep`, excluding `history/`) and the stated search terms. Nothing is claimed about Lab, runtime, other clones or untracked files.
- `V3_BACKBONE_DRAFT.md` / `V3_BACKBONE_SPEC_DRAFT.md` are not treated as accepted architecture. Where a repository file cites them (`registry_contract.py:24` takes its access matrix from the spec draft) this is recorded as a fact about the code, not as approval.
- Three different registry formats exist in the repository and must not be conflated: legacy hypothesis records, `registry/v2` (Phase 1A) and `registry/v3` (Phase 1B ledger). Only the first is read by the loader. The ledger/E2-D04 path is out of scope and was not reviewed beyond showing it has no loader link.

## Changes made

None except this report. No source, test, configuration, registry, data or decision file was changed.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-ACCESS-001-REPORT.md
```

## Commit SHA

The report is committed alone; its SHA is the head of `development/v3-build` after the push (a report cannot contain its own SHA).

## Tests and their actual results

| Check | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider data_contract/test_observation_territory.py` (synthetic temporary data only; exercises the loader guards) | `38 passed in 1.24s` |
| `data_contract/test_access_policy.py`, `registry/test_loader_guard.py`, `data_contract/test_ledger_v3.py` | NOT run in this task. `test_access_policy.py:176-186` reads the placeholder path `<V3_REPO>/registry/hypotheses.jsonl` (`:9`, which is not tracked, see F1); `registry/test_loader_guard.py` reads real guarded data and was deliberately not run |
| Supplementary synthetic probe (below) | run once, outside the repository |

**Supplementary synthetic probe.** A throwaway `python3 -I` process in a temporary directory outside the repository, with `PISHADOW_REGISTRY_DIR` pointing to that directory, imported `registry_contract`, `access_policy` and `loader` from the reviewed commit and called pure functions only (`loader._check`, `access_policy.decide`, `registry_contract.make_*`). No market data, no repository file was read other than the modules and the territory manifest, nothing was written to the repository; the directory was deleted. Results are used in F5 and F6.

## Evidence

### 1. Source and dataflow map

| Component | Where | What it is |
|---|---|---|
| Legacy registration writer | `registry/register_hypothesis.py:5-13` | appends `{id,file,sha256,allowed_months,git_head,registered_utc}` (`:12-13`); refuses a duplicate id (`:11`); requires a clean committed file unless `PISHADOW_REGISTRY_DIR` is set (`:8`). Writes no `schema` key |
| Legacy registry and log | `loader.py:11` (`REG`), `:45` (`hypotheses.jsonl`), `:16` (`access_log.jsonl`) | the only registry file the loader reads; the only log it writes. Neither file is tracked in the repository (`git ls-files registry` = the two scripts) |
| Legacy authorization check | `loader.py:41-53` `_check` | months `>= GUARD_FROM` (`:10`, `'2026-08'`) need an id; `:46-49` find the last record with that id; `:50-51` file sha256; `:52-53` `allowed_months` |
| Territory enforcement | `loader.py:19-40` (helpers), `observation_territory.py:92-100` (`get_observation_territory`, `require_in_territory`) | membership only; applied before any file read |
| Quote guard | `loader.py:93-96` `_qcheck`, `:92` (`QUOTES_HOLDOUT_FROM='2026-12-05'`) | non-empty `purpose` and hard day lock; no registry involved |
| `registry/v2` contract | `registry_contract.py:18-35` constants, `:139-194` `validate_registration`, `:197-206` `validate_revocation`, `:209-222` `make_*`, `:233-252` `classify`/`parse_registry_text` | pure, no I/O |
| Pure policy | `access_policy.py:60-138` `decide`; `:31-33` `attest`; legacy always denied at `:96-98`; manual lock `:81-83` | pure, no I/O, no clock |
| `registry/v3` ledger | `ledger_v3.py:21` (`SCHEMA='registry/v3'`), `:18` imports `registry_contract` constants only; `ledger_store.py:277` (path is a constructor argument) | separate append-only mechanism; out of scope |

### 2. Callers, producers and consumers (bounded searches)

Commands (all `git grep -n -I -E … -- '*.py' ':!history'` at the reviewed commit):

| Search terms | Result |
|---|---|
| `registry_contract`, `access_policy`, `registry/v2` | importers: `access_policy.py:15`, `ledger_v3.py:18`, `test_access_policy.py:6-7`. No importer in `loader.py`, `registry/`, `protocols/`, `collectors/`, `audits/` |
| `make_registration`, `make_revocation`, `decide(`, `attest(`, `AccessRequest`, `parse_registry_text`, `validate_registration`, `validate_revocation`, `record_sha256`, `rc.classify` | outside the two modules themselves and their test: only `ledger_v3.make_registration` (a different function, `ledger_v3.py:483`, used by `test_ledger_v3.py:36,756`) and an unrelated `decide` in `protocols/a1_2_measure.py:91`. **No non-test caller of `access_policy.decide`/`attest` or of `registry_contract.make_*` exists** |
| `hypotheses.jsonl`, `access_log.jsonl`, `PISHADOW_REGISTRY_DIR` | code references: `loader.py:2-4,11,16,45`, `register_hypothesis.py:3,6,10`, tests (`test_observation_territory.py`, `test_exp0001_common.py:183`, `test_exec1_quotes.py:94`, `test_access_policy.py:9`, `test_ledger_v3.py:22,572`, `registry/test_loader_guard.py`) |
| `loader.(load\|load_funding\|load_premium\|load_quotes\|check_*)`, `import loader` | about 40 protocol scripts call the loader. Every Vision read in `protocols/` goes through `loader.load*` (direct readers recorded in TERRITORY-007/009 are not re-opened here) |
| `hypothesis_id` passed by a caller | the only code that forwards an id is `protocols/exp0001_common.py:15-19` (parameter defaults to `None`); no `protocols/` caller in the searched paths passes a non-`None` id. Callers read `MONTHS` of `2026-01..06` or `01..07` (for example `abs_h2_placebo_count.py:9`, `exp0002_a1_run.py:8`, `exp0001_events.py:15` uses `C.MONTHS[:6]`), all `< GUARD_FROM`, so the registration check at `loader.py:41-53` is not exercised by any repository caller |
| `observation_territory`, `access_policy`, `symbols` in `ledger_v3.py`/`ledger_store.py` | ledger grants carry their own `symbols` sets (`ledger_v3.py:41,220-227,324`); no link to the territory authority, loader or policy. `ledger_v3`/`ledger_store` have no non-test importer |

Producers of `registry/v2` records in V3 code: none. `register_hypothesis.py` writes the legacy shape only; the Phase 1A document says so at `docs/V3_PHASE_1A_ACCESS_POLICY.md:27`. The v2 validators and constructors are exercised only by tests.

### 3. Loader matrix

| Loader function | Active territory check | Active registry/authorization check | Record format actually read | Evidence status |
|---|---|---|---|---|
| `load` (`loader.py:54-61`) | yes, `_terr_symbol` `:55` before `_check` and before any file open | legacy `_check` `:55` | legacy `{id,file,sha256,allowed_months}` | VERIFIED by source; synthetic tests `test_observation_territory.py` (38 passed) |
| `load_funding` (`:63-72`) | yes `:66` | legacy `_check` `:66` | legacy | VERIFIED by source and the same tests |
| `load_premium` (`:77-86`) | yes `:80` | legacy `_check` `:80` | legacy | VERIFIED by source and the same tests |
| `check_funding_months` (`:73-75`), `check_premium_months` (`:87-89`) | none (no symbol parameter) | legacy `_check` | legacy | VERIFIED by source; protocol callers `funding_contract.py:7`, `prem_contract.py:7` |
| `load_quotes` (`:101-120`) | yes `_terr_quotes` `:111`, rows filtered `:116`, `None` means the whole territory | `_qcheck` `:110` (purpose and day lock); no registry lookup | none (no registry record involved) | VERIFIED by source; `protocols/test_exec1_quotes.py` |
| `check_quotes_days` (`:97-100`) | none (no symbols) | `_qcheck` | none | VERIFIED by source |
| any loader function | n/a | **`access_policy.decide` / `registry/v2`: not called** | v2 and v3 lines: not interpreted | VERIFIED absence within the searched paths |

What is genuinely enforced today: (a) observation-territory membership for the four data-returning loader functions, before any read, with a logged denial; (b) the legacy holdout rule for months `>= 2026-08` (id registered, file hash unchanged, month listed); (c) the hard quote-day lock and mandatory purpose; (d) an access-log line per call. What is implemented but not enforced anywhere: the `registry/v2` role/protocol/component/expiry/revocation policy and the `registry/v3` ledger.

## Findings and the missing links

- **F1 — The registry files are not in the repository.** `registry/hypotheses.jsonl` and `registry/access_log.jsonl` are untracked; the loader and `register_hypothesis.py` resolve them from a sanitized placeholder or `PISHADOW_REGISTRY_DIR`. `test_access_policy.py:9,176-186` therefore cannot run from a clean clone (the pre-existing failure recorded earlier). The legacy registry content is not verifiable from the repository.
- **F2 — Missing link 1: no call from the loader to the policy.** The Phase 1A document states this itself (`docs/V3_PHASE_1A_ACCESS_POLICY.md:27`); the searches above confirm it for the current commit.
- **F3 — Missing link 2: no producer of `registry/v2` records.** Nothing writes a registration or revocation that the policy could evaluate.
- **F4 — Missing link 3: the loader has no identity or role inputs.** `decide` needs a `VerifiedIdentity` (component, commit, tree, entrypoint, env_sha256) and an `AccessRequest` role; every loader signature offers only `hypothesis_id` (and `purpose` for quotes). The only identity constructor is `attest()`, documented as not a security boundary in-process (`access_policy.py:3-6,32`). No source-name mapping exists between loader functions and `vision_5m` / `vision_funding` / `vision_premium` / `quotes_1m`.
- **F5 — Incompatibility between the active loader and the new formats (supplementary probe).** `_check` assumes every line with a matching `id` has `file`, `sha256` and `allowed_months` (`loader.py:47-53`). With a synthetic `registry/v2` registration, and with a registration followed by a revocation for the same id, `_check` raised an uncaught `KeyError: 'file'`; the synthetic access log stayed at 0 lines. A `registry/v3` envelope line has no top-level `id`, so the list comprehension at `:47` would fail on it for every guarded request; a non-JSON line fails at `:46`. By source reading (not run for the envelope and parse cases). Effect: fail-closed by crash (the exception occurs before any data read), but the denial is **not logged**, contradicting the module's own rule that every call is logged (`loader.py:3`), and any attempt to put v2/v3 lines into `hypotheses.jsonl` would break guarded loads.
- **F6 — The policy denies every legacy record (probe and `access_policy.py:96-98`).** A legacy record yielded `LEGACY_RECORD`; a valid v2 registration yielded `ALLOW`. Wiring `decide` into the loader as is would therefore deny all existing registrations (for example the hypotheses registered for earlier protocols); migration or coexistence is an unresolved design question, not an implementation detail.
- **F7 — Duplicated constants.** The quote lock exists twice (`loader.py:92` and `registry_contract.py:35`) and the month sources twice (`loader.py:10` directories, `registry_contract.py:20`); there is no test linking them.
- **F8 — The territory dimension is orthogonal.** The policy has no symbol dimension; territory is enforced in the loader only. Adding policy checks does not weaken `loaded_symbols ⊆ get_observation_territory()` provided the territory check stays first and unconditional.

Status vocabulary: F1-F8 are VERIFIED by source reading unless stated; "by source reading" items are not run. Anything about Lab or the real registry content is UNKNOWN.

## Recommended smallest next task

**V3-ACCESS-002 — make the legacy `_check` fail closed with a logged denial on any registry line it cannot interpret** (no policy wiring, no new schema, no new persistence).

Implementation outline (not a design decision): in `loader._check`, treat only dict records that have all legacy keys as candidates; if the matching id has no legacy-shaped record, or the file contains a non-JSON/non-object line or a line without `id`, call the existing `_deny` with a distinct reason. Territory checks and every other behaviour stay unchanged.

Measurable acceptance criteria (synthetic temp registry, no real data):
1. Registry with a v2 registration for the requested id → `SystemExit` containing `LOADER GUARD`, exactly one new `access_log` line with `allowed=false`, no data file opened.
2. v2 registration then revocation for the id → same.
3. A `registry/v3`-style envelope line (no top-level `id`) anywhere in the file → every guarded request is denied and logged; unguarded months (`< 2026-08`) still load.
4. Non-JSON line and non-object line → denied and logged.
5. Existing 38 tests in `test_observation_territory.py` and the legacy-guard assertions (`test_holdout_and_registration_guards_unchanged`) still pass unchanged; `test_loader_guard.py` is not required.
6. `git diff` touches only `data_contract/loader.py` and one new synthetic test file; the territory authority and `registry_contract`/`access_policy` are unmodified.

Dependencies: none beyond the territory authority already in place; independent of the Owner decisions below, because it does not choose an authorization model.

### Owner / architecture decisions that block any wiring of `access_policy.decide` into the loader (not decided here)

1. Which mechanism is the authoritative authorization source for real-data reads: legacy hypothesis registry, `registry/v2` policy, or the `registry/v3` ledger (a source-of-truth and new-persistence matter).
2. How a loader call obtains a trustworthy identity (the broker/attestation design is an unapproved draft; `attest()` is not a boundary).
3. What happens to legacy registrations (denied by the policy by design) and to protocol scripts that pass no id.
4. How loader functions map to policy sources, roles and purposes, and where the single authoritative copy of the quote lock and month sources lives.

## Discovered defects

F1 (untracked registry, non-runnable historical-registry test), F5 (unlogged crash on non-legacy lines), F7 (duplicated constants). None changes the territory invariant.

## Outstanding risks

- The real `hypotheses.jsonl` and `access_log.jsonl` contents are UNKNOWN to this review; whether any production process already writes v2/v3 lines into `hypotheses.jsonl` is NOT VERIFIED (not searched outside this repository).
- F5's envelope and parse-error cases are derived from source, not executed.
- Absence of callers is bounded to tracked Python files at the reviewed commit; shell scripts, notebooks, other clones and external launchers were not searched.

## Recommended next step

ChatGPT review of this report; if the bounded V3-ACCESS-002 above is approved, issue it as a Channel A task. Keep the four Owner decisions explicit and separate.
