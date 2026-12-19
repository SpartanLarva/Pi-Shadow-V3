# V3-VERTICAL-002 — Completion report

**Task ID:** V3-VERTICAL-002
**Execution status:** BLOCKED (no code or test change made; evidence report only, as the task prescribes for a blocked slice)
**Date:** 2026-12-19

## Interpretation notes

1. **Starting HEAD.** The task's expected head is the commit that added the task file. Remote `development/v3-build` was `27e5c6737850067ee5dfd782af417adb024e7538` ("V3-VERTICAL-002: reissue territory-safe data-access task on current branch") when I began; it is the task-issuing commit and was still the remote head when I wrote this report. (V3-VERTICAL-001 is superseded by this task and was left unchanged.)
2. **Owner's chat message.** The Owner pasted a six-point instruction list (trace the path, locate `get_observation_territory()` and confirm it is the sole authority, check callers/producers/consumers including Lab source read-only, measure before changing, change minimally only if safe, repeat the measurement). I read it as the same slice as this task and followed the stricter text of the task file where they differ.
3. **Scope of Lab inspection.** The task allows read-only Lab source inspection. I searched Lab source text only with `grep`/`sed`/`ls`/`git status`; I did not read any market data, guarded period, hypothesis record or access log, and I wrote nothing on Lab. I searched the Lab V3 repository first, then the Lab V2 platform source, because the V3 repository has no definition (finding 1).

## Findings (evidence)

1. **`get_observation_territory()` does not exist in V3.** No definition, caller or test of that name exists in the published V3 source (GitHub, outside `history/`). The same search of the Lab V3 repository (all `*.py` and `*.md`, excluding registry records and logs) also finds none, and no `available_symbols`. Repository documents agree: the architecture reconstruction lists this as gap G-08 ("the Owner states V3 has no implementation"; needs either a V3 definition of observation territory or a statement that the name is a requirement on future code). Status: `NOT PROVEN` as a V3 authority.
2. **Where it does exist: Lab V2, in two places.** Read-only search of the Lab V2 platform source (a separate system, HEAD `e56bcb2`, clean worktree) finds two definitions:
   - `workers/territory.py`, function `get_observation_territory(data_dir, manifest=None)`: territory = universe manifest ∩ `<SYMBOL>.feather` files present in the V2 feature-store directory; raises `TerritoryError` for a missing or empty manifest or an empty result; logs (and ignores) files outside the manifest; it consults a `universe` module for symbol status.
   - `workers/interaction_discovery_worker.py:424`, a zero-argument function of the same name that delegates to the one above using the V2 feature-store directory constant.
   V2 callers found by search: the observation, discovery, autonomous-discovery and interaction-discovery workers and an ops dry-run script, plus V2 tests (`test_g3_territory.py` and others). `available_symbols` is still present in three V2 files by search (observation worker, interaction worker, one static test); I did not analyse whether those are guard comments or live calls.
   So even in V2 the name has two definitions (one a wrapper). Whether the wrapper counts as "sole authority" or a second authority is a V2 design question I have not decided.
3. **The real V3 data-access path does not involve territory at all.** In the published source:
   - `data_contract/loader.py` (`load`, `load_funding`, `load_premium`, `load_quotes`) takes a **single symbol (or optional symbol list) from the caller**, and checks only month-level holdout access (guard month, registered hypothesis id, registered file hash, allowed months) and logs the call. It has no symbol-scope input, no manifest and no territory check.
   - Its callers are protocol scripts (25 files under `protocols/` call a `loader.load*` function directly; further files import it, together with `audits/` and `data_contract/` builders and tests). They take symbols from their own sources: frozen universe files under `protocols/`, a universe manifest on the data volume, or directory listings (for example `protocols/exp0001_common.py::symbols()` globs the data directory). A separate pre-guard reader in that same file bypasses `loader.py` entirely.
   - Therefore "loaded_symbols" is today defined by each protocol, and the V3 universe concept (frozen per-protocol universe files) is a different thing from the V2 manifest-based territory. Whether they are meant to be the same is not stated anywhere I could find.
4. **Different data layers.** The V2 authority intersects a manifest with 15-minute feature-store files. The V3 loader reads 5-minute exchange-archive zip files and funding/premium/quote files. Reusing the V2 function on the V3 loader would be a cross-system, architecture-level choice (new dependency, new source-of-truth coupling), not a minimal change.
5. **Baseline.** A behavioural baseline for `loaded_symbols ⊆ observation_territory` is impossible without (a) an authoritative territory and (b) either real data (forbidden by the task) or synthetic fixtures. Static parse/import checks are not a baseline, and I ran none for this task. Existing `registry/test_loader_guard.py` and `data_contract/test_access_policy.py` exercise month/holdout controls, not symbol scope, and cannot run from the sanitized copies anyway (V3-FOUNDATION-003). No before/after measurement exists.

## Decision for the Owner (minimum)

The task forbids creating a substitute, so I stopped. To unblock, the Owner must decide one of:

- **A.** Observation territory for V3 is the existing V2 authority (`workers/territory.py` through the V2 manifest), imported or reproduced for V3, and V3 loading must check against it. This needs confirmation that V3's data layer (5-minute archive files) may be gated by the V2 manifest, how the two V2 definitions are reconciled, and who owns the manifest. Source-of-truth ownership is Owner-reserved.
- **B.** V3 needs its own territory definition (for example, the frozen per-protocol universe files become the V3 territory source). This is a new architecture/policy decision.
- **C.** Record that the name is currently a requirement on future code (resolving G-08) and approve a slice that only adds an explicit, tested symbol-scope parameter to the loader with a caller-supplied territory, with no data or source access; the territory source stays undefined.

My recommendation is A or C only after the Owner confirms what V3's observation territory is; I did not choose.

## Changes made

None to code, tests, configuration, state documents or history. This report is the only new file.

## Changed file paths

```
A  handoffs/claude_to_chatgpt/V3-VERTICAL-002-REPORT.md
```

## Commit SHA

No work commit exists (no implementation). This report is committed on its own on top of `27e5c6737850067ee5dfd782af417adb024e7538`; a report cannot contain its own commit SHA.

## Tests and their actual results

- `grep` for `get_observation_territory`, `observation_territory`, `available_symbols` over the published V3 source excluding `history/`: only governance documents and task files match; no source file.
- Same search on the Lab V3 repository (read-only, names/counts only): no matches in source files.
- Same search on the Lab V2 platform source (read-only): two definitions and the callers listed above.
- `loader.load*` call-site search over published V3 source: protocol scripts call it with a caller-supplied symbol; no territory call.
- No test executed. Behavioural baseline: NOT RUN (no authoritative territory; no safe data/fixtures). Post-change measurement: NOT APPLICABLE (no change).

## Evidence

- Remote head before and after: `27e5c6737850067ee5dfd782af417adb024e7538`; `main` `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.
- Lab V2 platform source: HEAD `e56bcb2`, worktree clean at inspection. Lab V3 repository: unchanged (HEAD `d0f4d15`).
- Locations: V2 `workers/territory.py` (`get_observation_territory`) and `workers/interaction_discovery_worker.py:424`; V3 `data_contract/loader.py`.

## Discovered defects and observations

1. Gap G-08 is confirmed by source: the V3 invariant text names a function that V3 does not have.
2. Two V2 definitions of `get_observation_territory` exist; the interaction-worker one is a wrapper.
3. V3 protocol entrypoints select symbols independently of any territory; one common helper globs the data directory and reads files directly, outside the guarded loader.
4. Leftover transfer files, created by earlier Owner-run transfer commands, exist in the Lab account home (archive/hash files and two oddly named items); not touched by me. Together with the three FOUNDATION-002 temporary items, cleanup is an Owner decision.

## Outstanding risks

- Until a territory authority is defined for V3, no V3 protocol can claim the territory invariant.
- Applying the V2 function to V3 without a decision would create a hidden cross-system source of truth.
- I did not analyse the remaining `available_symbols` mentions in V2; they may or may not be live calls.

## Recommended next step

Owner decision A, B or C above, recorded in `DECISION_LOG.md` by the Owner, then a new task. Until then no implementation. Stopping for independent review.
