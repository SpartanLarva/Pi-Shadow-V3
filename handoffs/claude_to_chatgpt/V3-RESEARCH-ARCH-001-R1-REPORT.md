# V3-RESEARCH-ARCH-001-R1 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R1
**Execution status:** COMPLETE
**Date:** 2026-12-22

## Interpretation notes

- The Owner message contained only the task title; the task text was read from Channel A on the task branch (`handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R1_2026-12-22_adaptive-multiplicity-and-lineage.md`) and the review from `reviews/V3-RESEARCH-ARCH-001-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-independent-review` (commit `558c8a51c220a8c166250e19f083e7a63c89a5bf`, read with `git show`, not merged).
- The task branch name is `task/V3-RESEARCH-ARCH-001-R1-sequential-inference` (as published by ChatGPT); I used it as is.
- Statistical statements about published multiple-testing procedures are labelled *(general result)* in the draft: they come from general knowledge, were not re-derived and were not looked up in this task. They need reviewer confirmation before an Owner decision relies on them.
- No inferential method, alpha policy, persistence mechanism or access-control behaviour was selected.

## Changes made

Two new documents; Draft 0.1 and the original report are unchanged:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_02.md` (PROPOSED / NOT APPROVED; §0 lists every change from Draft 0.1)
- this report

## Changed file paths

```
A  architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_02.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R1-REPORT.md
```

## Commit SHA

A report cannot contain its own commit SHA. Both files are in one documentation commit on `task/V3-RESEARCH-ARCH-001-R1-sequential-inference`; its SHA is given in the Owner message and by `git log -1` on the branch.

## Source ref

- Branch `task/V3-RESEARCH-ARCH-001-R1-sequential-inference`, commit `12a3178b20c4f05e27ffb662ece17536fd010ab7` (VERIFIED with `git rev-parse HEAD` before inspection). `5ae37eb17bfe440ee77ef95fa7da48b3ef5b80e1` is an ancestor (VERIFIED with `git merge-base --is-ancestor`).
- Source files inspected were unchanged by the R1 branch commits (they differ from the reviewed commit only in `CURRENT_STATE.md`, `NEXT_ACTIONS.md` and the added R1 task file, by `git diff --name-only`).
- Remote refs at start: `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad`, `main` `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.

## Disposition of review findings

| Finding | Disposition | Where | What is and is not resolved |
|---|---|---|---|
| **F-01** adaptive multiplicity | **Addressed in the proposal; method choice OWNER-RESERVED** | Draft 02 §4 | Defines the claim (null hypothesis, "false confirmation"), the family (every frozen spec/variant, with failed or insufficient tests kept at p = 1), why per-cycle Holm plus a counter is not sufficient (with the 1−(1−α)^K example and the divergence of α/n), four bounded procedures (P1 alpha allocation + Holm, P2 online FDR, P3 non-adaptive batch, P4 anytime-valid) plus the insufficient P0, assumptions and trade-offs for each, no-reuse/no-peeking/one-decision/embargo/consumption invariants I-1…I-6, the two S7 channels, stopping rules. The evidence does not select a method; none is selected. p-value validity of the existing bootstrap is NOT PROVEN and made an explicit precondition (A-6). |
| **F-02** lineage | **Addressed in the proposal; persistence OWNER-RESERVED** | Draft 02 §5 | Defines cycle, candidate, spec, attempt and terminal outcome with content-derived identifiers, minimum fields and conservation checks C1–C8. One append-only typed stream is shown to be sufficient in principle (L1) but is listed beside L2 and L3; no store is chosen, tracked/untracked is left to the Owner. |
| **F-03** guarded boundary | **Clarified; Owner gate remains OPEN** | Draft 02 §6 | Exact current interface from source (no emission code; manual one-id-one-committed-file registration; month-granular stateless guard; no caller passes an id; the registry-directory override), what can proceed with synthetic or unguarded data, and the confirmatory work that remains BLOCKED. No loader, registry, Phase 1A/1B or registration change. |
| **F-04** DL-029 | **Preserved as documentation discrepancy** | Draft 02 §10 | DL-029 is cited by the task text and `NEXT_ACTIONS.md`; `git grep DL-029 -- DECISION_LOG.md` finds nothing at the inspected commit. Labelled NOT VERIFIED / absent. Minimum reconciliation (Owner confirms existence, wording, date; then the decision-log process adds the entry or the citations are corrected) is stated; not performed. Nothing in the draft depends on it. |

## Source facts re-checked (scope item 6) and corrections to Draft 0.1

| Claim in Draft 0.1 | Source check | Result |
|---|---|---|
| Null model: "sign-randomised or time-shifted" as existing | `protocols/exp0002_primary.py` lines 2–3 and 24–25: `null` randomises the sign on both event and placebo rows; `plant` does so and adds +5 bps (0.0005) to events; no time shift anywhere | **Corrected**: time-shifted null is a proposal only |
| "Expected false-positive rate ≈ α" | `boot()` (lines 6–8): `p=(1+#{|m−o|≥|o|})/(B+1)` over moving-block (L=5) bootstrap means; no recorded calibration run in the repository | **Corrected**: validity NOT PROVEN, made a precondition |
| Holm "over the whole emitted family" | `holm(ps)` (lines 9–12) accepts any length; the only use is four variants in `run()` | Single-run idiom only; no cross-cycle evidence |
| "Disjoint, read-once confirmation window" enforced by existing guard | `data_contract/loader.py` `_check` (lines 61–72): month-granular, consults only the registry record, file hash and `allowed_months`; keeps no read count | **Corrected**: not enforced (new gap G11) |
| Guarded reads via registration | `registry/register_hypothesis.py` lines 2–15; `loader.py` `_legacy_registry` lines 42–60 | Confirmed; details in Draft 02 §6.1 |
| `trial_ledger.csv` has no writer | `git grep trial_ledger`: only reader is `protocols/mde_table.py`; `ABS_H2_protocol.md` prose calls for a row per variant | Confirmed, with the prose convention noted |
| EXP-0002 counts-only rule ≥ 40 BTC-event days | `exp0002_power_table.py` line 23 | Confirmed |
| No protocol passes `hypothesis_id` | `git grep hypothesis_id -- '*.py'`: only `exp0001_common.py` pass-through and tests | Confirmed |

New gaps recorded in Draft 02: **G11** no read-once/window-consumption enforcement; **G12** no program-level error control or alpha accounting; **G13** no generated-spec → registration handoff.

## Commands actually run

`git fetch`, `git ls-remote`, `git checkout -B` of the task branch, `git show` of the review file, `git merge-base --is-ancestor`, `git diff --name-only`, `sed`/`grep`/`git grep` on the source files above, plus a Python snippet used only to edit one sentence in Draft 02 and a privacy scan before commit. No project code was executed.

## Tests and their actual results

**Not run.** No tests, collectors, protocols or scripts were executed.

## Evidence

- File and line locators in the table above and in Draft 02 §0.1, §6.1.
- The arithmetic example in Draft 02 §4.3: 1 − 0.95^20 ≈ 0.64 (hand arithmetic, no source dependence).
- Privacy scan of the two new files for private path prefixes and internal address patterns: result recorded in the Owner message; paths in the files are placeholders only.

## Discovered defects

- DL-029 reference without a decision-log entry (F-04), unchanged and not corrected.
- Draft 0.1 contained the three inaccuracies listed above; Draft 0.1 itself was not edited (append-only), the corrections are in Draft 02 §0.1.
- Previously reported and still out of scope: the hook `maxsplit` DeprecationWarning, test ResourceWarnings, the broken link in `CURRENT_STATE.md` line 16 (staging that file would be blocked by the hook until it is fixed; not touched here).

## Outstanding risks

- The statistical statements about P1–P4 are general results not re-verified here; the reviewer should confirm them before the Owner chooses.
- Fresh confirmation data may be scarce: months from `2026-08` are guarded, their prior consumption is NOT VERIFIED, and new months arrive by an external manual step.
- The bootstrap p-value's calibration is unmeasured.

## Recommended next step

ChatGPT independent review of Draft 02 and this report. Then the Owner decisions in Draft 02 §10, first items 2 (inferential target and procedure family) and 4 (persistence), and the DL-029 reconciliation. After that, the first implementation task that needs no guarded data is Draft 02 §8 steps 1–2 (run header; parameterised functions with parity tests), followed by the null-calibration and synthetic adaptive-sequence simulation (A-6, A-7) before any real confirmatory work.

*Execution statement: no code or tests run; no guarded or other market data and no binary artifacts accessed; no Lab, database, network, exchange, runtime or Production access; no guarded month consumed; no registration, access-log or access-control change.*
