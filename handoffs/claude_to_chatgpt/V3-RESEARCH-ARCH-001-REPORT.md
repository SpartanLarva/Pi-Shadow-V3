# V3-RESEARCH-ARCH-001 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001
**Execution status:** COMPLETE
**Date:** 2026-12-22

## Interpretation notes

- The task asks for evidence and design only. No code, configuration, test, data or runtime was touched. The workflow is a proposal; "autonomous" is read as: the system selects phenomena and writes hypotheses inside a human-declared boundary. Who or what *triggers* a cycle is treated as a separate, Owner-reserved question (draft §8 D).
- `DL-029` is cited by the task but is **not present in `DECISION_LOG.md` at the inspected commit** (search of all Markdown files found it only in the task file and `NEXT_ACTIONS.md`). Its wording is therefore taken from the task text as quoted; its recorded Owner approval is **NOT VERIFIED** in the repository.
- The task names `V3-CAPABILITY-001-REPORT.md` as being on branch `task/V3-CAPABILITY-001-current-capability-map`. Its classifications are reused as stated (my own earlier report) and not re-derived; where this task re-checked an edge, it is marked.

## Changes made

Two new documents only:
- this report;
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_01.md` (PROPOSED — NOT APPROVED).

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-REPORT.md
A  architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_01.md
```

## Commit SHA

A report cannot contain the SHA of its own commit. The two files are committed together in one documentation commit on `task/V3-RESEARCH-ARCH-001-autonomous-research-workflow`; that SHA is given in the Owner message and can be read with `git log -1` on the branch. The source ref inspected is below.

## 1. Source ref and method

- **Exact source ref (VERIFIED, `git rev-parse HEAD`):** `6ae1966e2170449efc0b7d012e9c66fa6ff4518e`, tree `faf8ae3e3f8792d116c7e78f8d8c1570d35812b1`. Recorded before inspection. `development/v3-build` = `53e63f9bfcfd5bea0061885a1238e953abba37ad`; `main` = `33539df3df07e23677f595a26a7f7ab9a1d2b0b7` (both unchanged by this task).
- **Method:** reading source with `grep`/`sed` on the checked-out working tree; `git ls-files`, `git grep`. Edges were re-checked at call/read/write sites listed below. Producer→consumer claims are made only where a call, read or write was seen in source.
- **Inspected paths:** `PROJECT_ENTRY.md`, `PISHADOW_V3.md`, `CLAUDE.md`, `NEXT_ACTIONS.md`, `DECISION_LOG.md`, the task file, `architecture/V3_ARCHITECTURE_RECONSTRUCTION_DRAFT_01.md` (section outline, §3.2–3.3), `data_contract/loader.py`, `data_contract/observation_territory.py` (call sites), `registry/register_hypothesis.py`, `protocols/exp0001_common.py`, `exp0001_g_selection.py`, `exp0001_events.py`, `exp0001_power_table.py`, `exp0001_primary.py`, `exp0001_independent_check.py`, `exp0002_events.py`, `exp0002_power_table.py`, `exp0002_primary.py`, `exp0002_a1_run.py`, `exp0002_a1_report.py`, `exp0002_independent_check.py`, headers of `a1_0_freeze_universe.py`, `a2_0_data_sufficiency.py`, `overlap1.py`, `clustering1.py`, `abs_h2_placebo_count.py`, the protocol spec file list, headings of `EXP_0001_protocol.md` / `EXP_0002_H1_protocol_v1_1.md`, the `audits/` listing, and the tracked unit files list.
- **Exclusions:** no raw data, binary artifact, Lab, database, service, network or Production access; no code or test executed; collectors and protocols not run; no V2 component read or used. The CAPABILITY-001/002 reports were not re-opened in this session; their statements are taken from my earlier verified work and labelled as such.
- **Limitation:** not a repository-wide audit. Absence statements (NOT FOUND) are for the searched directories and patterns listed in §4.

## 2. Source facts — producer → consumer edges (each re-checked in this task unless marked)

| Id | Edge | Evidence (file : symbol/line) | Status |
|---|---|---|---|
| E1 | territory manifest → `get_observation_territory()` → consumers | `data_contract/observation_territory.py:92`; callers: `loader.py:27` (default symbol set), `observation_territory.py:103`, `protocols/exp0001_common.py:14` (`symbols()`). No other non-test caller found by `git grep` | VERIFIED |
| E2 | loader per-call territory check, guard, log | `loader.py` `_terr_symbol`, `_terr_quotes`, `_terr_rows`; `_check` (guard from `2026-08`: needs `hypothesis_id`, unchanged file sha256, covering `allowed_months`); `_deny` logs and exits; `load` at line 73 reads `<DATA_ROOT>/vision_5m/<month>/<SYM>-5m-<month>.zip` | VERIFIED |
| E3 | `register_hypothesis.py` → `registry/hypotheses.jsonl` → `loader._legacy_registry` | script appends `{id,file,sha256,allowed_months,git_head,registered_utc}`; loader reads the same file and denies any non-legacy line | VERIFIED |
| E4 | any protocol → `hypothesis_id` into loader | `git grep hypothesis_id protocols/*.py` outside the `exp0001_common` pass-through shows only a test monkeypatch. No protocol script passes an id | NOT FOUND |
| E5 | `exp0001_common.symbols()/load()` → territory / loader | `exp0001_common.py:12–19` | VERIFIED |
| E6 | EXP-0001 chain: `g_selection`, `events`, `power_table` → events parquet (+`.runinfo`) → `primary`, `independent_check` | `exp0001_events.py:71–72` writes parquet and `.runinfo`; `exp0001_primary.py:4,46` and `exp0001_independent_check.py:6` read a hard-coded path; no hash check | VERIFIED |
| E7 | `exp0002_events.py` → events + eligibility parquet + `.runinfo` | reads `loader.load` (lines 22, 27) for months 2026-01..07; writes at lines 77–79; constants `T=91,K_TRADES=5,COOL=12,QBS,HS`; `END` purge | VERIFIED |
| E8 | `exp0002_power_table.py` → reads events/eligibility parquet and imports the events module | lines 3–7 | VERIFIED |
| E9 | `exp0002_primary.py` → reads hard-coded `EV` parquet; `boot` (5-day block bootstrap, B=10000), `holm`, `plant`/`null` modes; imported as a module by the reports | lines 2–5, 6–26 | VERIFIED |
| E10 | counts-only sufficiency rule | `exp0002_power_table.py` line 2 and 23 (variant kept if ≥40 unique BTC-event days) | VERIFIED |
| E11 | `exp0002_independent_check.py` samples 500 events and re-derives from the loader | lines 4–5; coverage as corrected in V3-CAPABILITY-002-R1 | VERIFIED (coverage from earlier verified work) |
| E12 | `exp0002_a1_run.py` recomputes from loader (not from events parquet) → `*_accum.npz` + `.runinfo` → `a1_report` | `a1_run.py:7,26,29,113,115`; `a1_report.py:7,40` | VERIFIED |
| E13 | collectors → files the loader reads | no in-repository transfer step found between collector/inventory output and the loader's data root (V3-TERRITORY-010); external/manual | NOT PROVEN as an automated edge |
| E14 | scheduled execution | only tracked unit pair: `collectors/systemd/pishadow-v3-exchangeinfo.{service,timer}` | VERIFIED; no unit for any protocol |

## 3. Source facts — what is executable, specification-only, absent

- **Executable:** reading and guarding (E1–E3, E5), single-hypothesis event/placebo/test chains (E6–E12), sufficiency counts (E10), sampled independent re-derivation (E11), plant/null modes (E9).
- **Specification-only:** protocols are prose documents (`protocols/*_protocol.md`, `*_spec.md`; e.g. `EXP_0002_H1_protocol_v1_1.md` states registered status and tag in prose). Their parameters are re-typed as constants in scripts.
- **Defined but unused:** Phase 1A `registry_contract.py`, `access_policy.py`; Phase 1B ledger library — no non-test importer (CAPABILITY-001 classification, preserved).
- **Absent (NOT FOUND in searched paths):** automated discovery; hypothesis generation; machine-readable hypothesis spec; generic outcome record; persisted trial count; orchestration beyond manual runs; feedback from results to next research; StrategySpec, Factory, Conformance, Final Confirmation, Candidate Review, Human Approval, Dry Run, monetization (all CAPABILITY-001).

## 4. Absence searches performed (this task)

- `git grep -nEi "def [a-z_]*(hypoth|candidate|discover|generate|propose|scan)" -- '*.py'` excluding `test_` files: **no matches**.
- Non-test `.py` under `protocols/ data_contract/ registry/ collectors/` for `subprocess|os.system|schedule|while True|crontab|importlib|runpy`: `subprocess` in `registry/register_hypothesis.py` (git calls), `data_contract/measure_ledger_v3.py` (ledger measurement), `protocols/a1_2_measure.py` (git calls); `importlib` only in `clustering1_diag*.py` (loads a sibling script); `while True` in polling/retry loops. No script launches another protocol script as a pipeline.
- `*.service`/`*.timer`: exchange-info collector only.

## 5. Gaps (each tied to a demonstrated absence or limitation)

| Id | Gap | Why it blocks the loop |
|---|---|---|
| G1 | No discovery code | the system cannot find phenomena itself |
| G2 | No machine-readable hypothesis | hypotheses cannot be generated, hashed or enumerated |
| G3 | Features, placebo, bootstrap and Holm live in single-hypothesis scripts with hard-coded constants and paths | reuse needs parameterised, parity-tested functions |
| G4 | No orchestration | stage handoff is by filename convention and manual reading |
| G5 | Run provenance incomplete: `.runinfo` lacks input hashes; events `.runinfo` has no script hash; `.sha256` sidecars are read by no code; result↔code↔data↔hypothesis not bound (CAPABILITY-001 most material gap) | results of an automated loop cannot be tied to what produced them |
| G6 | No outcome record for negative/failed results (`trial_ledger.csv` is a reader-only historical file, 38 lines) | silent dropping cannot be detected |
| G7 | No persisted trial-count / correction-family denominator across runs | multiple-testing error grows invisibly as the loop scales |
| G8 | No feedback path | the loop would not be iterative |
| G9 | Phase 1A/1B defined but unused | cannot be assumed as the solution; suitability NOT PROVEN |
| G10 | `hypothesis_id` is never passed by any protocol (E4), and the access log is untracked | consumption of guarded months by past work cannot be verified from the repository |

## 6. Inferences (not source facts)

- The smallest credible loop reuses E1–E3 and the statistical idioms of E7–E10; the new parts are scan, spec, record, feedback (draft §3–§6).
- A grammar-bounded scan keeps the trial count countable (G7); open-ended search is NOT PROVEN feasible with current evidence.
- Automation will consume finite holdout months quickly; this is a policy question, not an engineering one.
- `a1_0_freeze_universe.py` and `a2_0_*` read a 15-minute feather store path that belongs to the V2-era layout (header shows the feature-store directory placeholder); their admissibility under DL-020 is UNRESOLVED and they were **not** used as a basis.

## 7. Proposals

All proposals are in `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_01.md`, marked PROPOSED — NOT APPROVED. This report makes none beyond pointing to it. The proposal's new mechanisms are: scan module, hypothesis-spec template/emitter, parameterised shared functions, run header, outcome record (three alternatives), feedback rule. Each is tied to a gap above; none is presumed.

## 8. Compliance with restrictions

- Territory invariant: the proposal reads only through the loader and `get_observation_territory()`.
- DL-018, DL-020, DL-027: respected; no V2 component, no collector migration. DL-029: not invoked as a retrofit; DL-029 text not found in the log (see Interpretation notes).
- Scientific evidence / economic evaluation / production decision stay separate; no PF/ROI as a selection criterion; no process approves or deploys.
- No Owner decision was made or implied; Owner-reserved list is draft §9.

## Tests and their actual results

**Not run.** No test, collector, protocol or script was executed. The only commands were read-only `git` and shell inspection of source files and `git diff --cached` review before commit.

## Evidence

- Source ref and tree hashes in §1.
- Edge table §2 with file/line locators; absence searches §4.
- Privacy check: both new files were scanned for private filesystem prefixes and internal address patterns (the project's standing list); no match after this line was reworded. Paths are written as placeholders (`<V3_REPO>`, `<DATA_ROOT>`).
- No raw market data, positions, balances, credentials or binary artifacts are included.

## Discovered defects

- `DL-029` is referenced by the task, `NEXT_ACTIONS.md` row 34 and the task text, but has no row in `DECISION_LOG.md` at the inspected commit (documentation inconsistency; not corrected here — the log is outside scope).
- Previously reported and still unfixed (out of scope): hook `maxsplit` DeprecationWarning, test ResourceWarnings, broken link in `CURRENT_STATE.md` line 16.

## Outstanding risks

- Multiple-testing inflation (G7) and holdout exhaustion (G10) are the main scientific risks if the loop is built without the contracts in draft §4–§7.
- The a1 text/NPZ mismatch (CAPABILITY-002-R6) remains UNRESOLVED and illustrates G5.
- The draft's numeric thresholds are placeholders, not recommendations.

## Recommended next step

ChatGPT independent review of both files; then Owner decisions in draft §9 (first: whether to approve the workflow shape and the persistence option C), before any implementation task. If approved, the smallest first implementation task is draft §7 step 1–2 (run header and parity-tested shared functions on synthetic data), with no existing protocol modified.

*Execution statement: no code or tests run; no raw data or binary artifacts accessed; no Lab, database, network, exchange or Production access.*
