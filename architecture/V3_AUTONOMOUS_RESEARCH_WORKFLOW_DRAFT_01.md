# Pi Shadow V3 — Autonomous Research Workflow, Draft 0.1

**Status: PROPOSED — NOT APPROVED. Non-binding.** Task: V3-RESEARCH-ARCH-001. Nothing in this document is an Owner decision, an accepted architecture, or an implementation. Every mechanism marked **[NEW]** is an option that needs the Owner's approval before any work starts. Evidence for every statement about current capability is in [the Channel B report](../handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-REPORT.md) (edge ids `E1`…`E14`, gap ids `G1`…`G10`).

Source ref inspected: task branch commit `6ae1966e2170449efc0b7d012e9c66fa6ff4518e` (= `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` plus handoff/task documents). Labels used: **FACT** (inspected source), **INFERENCE**, **PROPOSAL**, **UNRESOLVED**, **NOT PROVEN**.

## 1. Purpose and non-goals

**Purpose (PROPOSAL).** Describe one first end-to-end loop in which the system, not the Owner or ChatGPT, (a) scans the approved observation territory, (b) detects candidate phenomena against explicit rules, (c) emits machine-readable falsifiable hypotheses, (d) checks data sufficiency and runs controls and null models, (e) runs a repeatable statistical test, (f) records every outcome including negative, inconclusive and failed ones, and (g) lets recorded outcomes steer the next cycle.

**Non-goals.**
- No economic evaluation. PF, ROI, costs, sizing and net returns are out of this loop. Gross forward-return effect sizes are scientific effect sizes only.
- No Strategy, Factory, Conformance, Candidate Review, Human Approval, Dry Run or Production behaviour. No automatic process can approve or deploy; Human Approval remains the only production gate.
- No approval of lifecycle stages, schemas, storage owner, compute budget, risk limits or production path.
- No change to EXP-0001, EXP-0002, ABS-H2 or other existing protocols, outputs or evidence (DL-029 does not itself authorise a retrofit).
- No V2 reader, worker, feature store or runtime component (DL-020). No collector migration (DL-027).

## 2. Current-state capability map for this workflow

Detail and locators are in the report §3–§5. Summary:

| Workflow need | Status | Basis |
|---|---|---|
| Fixed approved universe (910 symbols), enforced per read | **FACT** executable | `get_observation_territory()`; loader `_terr_*` checks every call (E1, E2) |
| Read 5m kline months with holdout guard and access log | **FACT** executable | `loader.load`, guard from `2026-08`, log file (E2) |
| Registering a hypothesis before guarded months are opened | **FACT** executable, manual | `registry/register_hypothesis.py` writes the legacy record the loader reads (E3); no protocol passes `hypothesis_id` (E4) |
| Event detection, placebo matching, block bootstrap, Holm, plant/null modes | **FACT** executable but embedded in single-hypothesis scripts | `exp0002_events.py`, `exp0002_primary.py` (E7, E8, E9) |
| Counts-only data-sufficiency table | **FACT** executable, per protocol | `exp0002_power_table.py`, rule "≥40 unique BTC-event days" (E10) |
| Independent re-derivation of sampled rows | **FACT** executable, partial coverage | `exp0002_independent_check.py` (E11) |
| Run provenance | **FACT** partial | `.runinfo` has timing and counts; no input hashes; events `.runinfo` has no script hash (G5) |
| Automated candidate-phenomenon scan | **NOT FOUND** | no discovery code in `protocols/`, `data_contract/`, `registry/`, `collectors/` (G1) |
| Machine-readable hypothesis specification | **NOT FOUND** | hypotheses are prose `*_protocol.md` / `*_spec.md` plus hard-coded constants (G2) |
| Generic outcome record for negative/failed results | **NOT FOUND** | `trial_ledger.csv` is a historical file with no writer (G6) |
| Count of all tested candidates (multiple-testing denominator) | **NOT FOUND** as a persisted value | Holm is computed inside each script over its own variants (G7) |
| Stage-to-stage orchestration | **NOT FOUND** | hand-run scripts; only timer unit is the exchange-info collector (G4) |
| Feedback from outcomes to next scan | **NOT FOUND** | (G8) |
| Phase 1A registry contract, Phase 1B ledger | defined, **no non-test importer** | CAPABILITY-001 C-classification preserved (G9) |

**INFERENCE.** The reusable core is the *reading and guarding* layer and the *statistical idiom* (matched placebo, block bootstrap, Holm, plant/null checks). Everything that makes the loop autonomous — scan, hypothesis emission, outcome recording, feedback — is absent.

## 3. Proposed first workflow (one loop, one data family)

**PROPOSAL.** Data family: 5m USD-M klines through the existing loader (columns already exposed: OHLC, volume, quote volume, trade count, taker-buy volumes). This is the family EXP-0001/0002 already use, so the loop reuses proven reading, gating and placebo ideas without touching those experiments.

```
 [S0 Territory + window plan]                       reuse: get_observation_territory, loader
        │  symbols ⊆ territory; discovery months only
        ▼
 [S1 Candidate scan]  ─────────────────────────────  [NEW] scan module (code)
        │  grammar cells → measured descriptive stats
        ▼
 [S2 Candidate Record]  (one per scanned cell, kept even if weak)    [NEW] record (option A/B/C, §7)
        │  rule-based promotion, not human choice
        ▼
 [S3 Hypothesis Spec emitter]                       [NEW] data template + emitter
        │  frozen spec, sha256, trial count fixed BEFORE any confirmation read
        ▼
 [S4 Sufficiency + controls]                        reuse idiom: counts-only table, matched placebo, plant/null
        │  verdict: SUFFICIENT / INSUFFICIENT
        ▼
 [S5 Confirmation test]                             reuse idiom: block bootstrap, Holm over the whole emitted family
        │  on a window disjoint from S1 data; guarded months only via registration
        ▼
 [S6 Outcome Record]  terminal status for every spec (incl. negatives, failures)
        │
        ▼
 [S7 Feedback rule]  → next cycle's grammar/priority   (reads S6 only)
        │
        ╳  STOP: nothing here feeds economics, strategy or production
```

### 3.1 Stage responsibilities

| Stage | Responsibility | Must not |
|---|---|---|
| S0 | Fix the symbol set (= territory or a declared subset), the discovery window and the confirmation window for this cycle, and record them | read any symbol outside the territory; open a guarded month |
| S1 | Evaluate a *declared grammar* of conditions (§4) on the discovery window and measure descriptive statistics per cell, with a matched placebo statistic | use confirmation data; look at PF/ROI; rank by profit |
| S2 | Persist one record per scanned cell, with scan parameters and counts, whether or not it is promising | drop cells silently |
| S3 | Promote cells by a **pre-declared numeric rule** into frozen hypothesis specs | let a human pick; change a spec after emission |
| S4 | Count eligible units, check minimum sufficiency, run placebo/plant/null controls on the discovery data | read confirmation outcomes |
| S5 | Run the registered statistic once on the confirmation window | tune anything after seeing it; test a spec not in the frozen family |
| S6 | Record status and numbers for every spec: `CONFIRMED_STATISTICAL`, `NOT_CONFIRMED`, `INSUFFICIENT_DATA`, `CONTROL_FAILED`, `RUN_FAILED` | convert a statistical result into an economic or production claim |
| S7 | Choose the next scan emphasis from S6 by a declared rule (§6) | change the territory, the holdout rules, or approve anything |

## 4. How discovery and hypothesis generation are automated

**PROPOSAL.** A *grammar-driven* scan rather than free-form search, because it keeps the trial count countable and every cell falsifiable.

- **Grammar (declared, versioned data):** a feature from a closed list (e.g. own-history-normalised volume ratio, normalised range, taker-imbalance sign and size, trade-count ratio); a quantile threshold from a closed list; a forward horizon from a closed list; a direction convention (sign of an earlier component, or none). The grammar is the human-reserved *boundary*; which cells within it look interesting is decided by the system.
- **Feature definitions** reuse the point-in-time idioms already in the protocols (trailing medians over the previous 30 days, no look-ahead), but through a **new** parameterised feature function — the existing ones live inside single-hypothesis scripts with hard-coded constants and input paths (e.g. `MONTHS`, `T`, `K_TRADES`, the `EV` event-file path), so reuse needs parameterisation, which is why parity tests are proposed rather than imports (G3).
- **Candidate description (S2):** per cell — grammar coordinates, eligible units, event count, placebo count, raw event-minus-placebo mean on the discovery window, and the exact window and territory used. Explicit testable criterion: "event−placebo mean forward return over horizon H is non-zero".
- **Promotion rule (S3):** a numeric rule declared before the cycle (for example: minimum eligible units, minimum distinct days, discovery effect sign and size above a declared floor, at most the top *k* by a declared score). The numbers are Owner/ChatGPT parameters (§9); the rule is applied by code.
- **Hypothesis spec (S3):** a JSON document with fixed fields: `spec_id`, grammar coordinates, population rule, event rule, placebo rule, horizon, statistic, test, correction family id, discovery window, confirmation window, territory manifest sha256, feature-code sha256, `n_family` (total specs emitted this cycle). Frozen by hashing; a changed spec is a new spec.

**INFERENCE.** This makes the Owner author the grammar and the parameters once, not each hypothesis. If the Owner wants *no* grammar at all (open-ended discovery), that is a different and harder design; it is not proposed here (§8 B).

## 5. Scientific controls, null models, sufficiency, repeatability

| Concern | Proposed handling | Existing basis |
|---|---|---|
| Selection bias | S1 and S5 use **disjoint** windows; S5 data are not read until S3 specs are frozen; purge so exits do not cross the window end | EXP-0002 purge (`END`), loader guard |
| Multiple testing | Correction family = **all** specs emitted in the cycle, plus a cumulative count across cycles; the count is part of the spec | Holm exists per script (E9); cross-cycle count is **new** |
| Matched placebo | Same eligibility, cooldown and horizon, opposite/neutral trigger, excluded near real events | EXP-0002 placebo construction (E7), ABS-H2 placebo counting |
| Null model | Re-run S5 on sign-randomised or time-shifted data; expected false-positive rate ≈ α | `exp0002_primary.py` `null` mode (E9) |
| Positive control | Plant a known small effect in the same pipeline; it must be recovered | `plant` mode (E9) |
| Sufficiency | Counts-only gate before any outcome is read; failing specs get `INSUFFICIENT_DATA`, not deletion | `exp0002_power_table.py` (E10) |
| Independent check | Sampled re-derivation of rows by separate code, with a stated list of what it does and does not check | `exp0002_independent_check.py` (E11) |
| Repeatability | Same inputs and code give identical records; record carries code sha256, input file sha256, spec sha256, territory sha256, seed | **new** run header; `.runinfo` extension is the candidate-next-task already named in CAPABILITY-001 (G5) |
| Territory | Every read via loader; any denied read is itself a recorded failure | DL-018 (E1, E2) |

## 6. Feedback loop (S7)

**PROPOSAL.** S7 reads S6 only and changes only *which grammar cells are scanned next and how much budget they get*. Declared rules, for example: cells adjacent to a `CONFIRMED_STATISTICAL` cell get finer thresholds; cells with `NOT_CONFIRMED` on ≥ *m* adjacent specs are deprioritised but **never removed**; `INSUFFICIENT_DATA` cells wait for more data. S7 may not alter the territory, the window rules, the holdout, the correction family definition or any approval state.

A confirmed statistical result is a scientific record. It is **not** an economic result and not a production recommendation; S7 has no output toward Strategy, Factory or Human Approval.

## 7. Minimal implementation sequence and acceptance criteria

**PROPOSAL (not scheduled, not approved).** Each step is a separately scoped future task; each can be reviewed before the next. None touches existing protocols.

| Step | Content | New mechanism? |
|---|---|---|
| 1 | Run header (script sha256, git HEAD, input hashes, spec hash) for new scripts only | extends existing `.runinfo` idiom |
| 2 | Importable feature + placebo + bootstrap/Holm functions, synthetic-parity-tested against the existing scripts' arithmetic (as done for TR/ATR) | new code, no persistence |
| 3 | Grammar file + S1 scan on **synthetic** data with a planted effect | new code + data file |
| 4 | Outcome Record (choice in §8 C) + S3 emitter + S6 writer on synthetic data | persistence option — Owner decision |
| 5 | S4/S5 on synthetic: plant recovered, null false-positive rate within tolerance | reuse idioms |
| 6 | First cycle on real discovery-window data (unguarded months) | needs Owner scope for windows |
| 7 | First confirmation on a guarded window through the existing registration | consumes holdout — Owner decision |

**Measurable acceptance criteria for the first vertical slice (PROPOSED thresholds are placeholders for Owner/ChatGPT):**
1. **Autonomy.** One command produces ≥ *N* hypothesis specs with zero human-authored per-hypothesis content; a diff of the grammar file shows no per-hypothesis edits.
2. **Conservation.** `cells scanned = records written`; `specs emitted = Σ terminal statuses`; no spec lacks a terminal status; deletion or omission is detected by count mismatch.
3. **Negative retention.** Every non-promoted cell and every `NOT_CONFIRMED` / `INSUFFICIENT_DATA` / `RUN_FAILED` spec is present and queryable.
4. **Traceability.** For 100 % of S6 records, spec sha256, code sha256, input file sha256, territory sha256, seed and windows are present and recomputable; a random sample re-derived by independent code matches.
5. **Repeatability.** Re-running a cycle on identical inputs reproduces the S6 records byte-for-byte (excluding timestamps).
6. **Controls.** On synthetic data, a planted effect is recovered in ≥ *p*% of runs; on null data the family-wise false-positive rate ≤ α over ≥ *R* runs (parameters Owner-reserved).
7. **Territory.** 0 symbol reads outside `get_observation_territory()`; 0 reads of guarded months without registration; verified from the access log of the cycle.
8. **Feedback.** Cycle 2's scan emphasis differs from cycle 1's in a way fully determined by the declared S7 rule applied to cycle 1's S6 records (checkable by recomputing the rule).
9. **Separation.** No PF/ROI/cost field exists in any S1–S7 record; no S1–S7 output is read by any strategy, economic or approval component.

Criteria 1–5 and 8 are properties of the loop; 6–7 are scientific/safety properties; scripts merely executing, or documents merely existing, satisfy none of them.

## 8. Alternatives where evidence leaves a genuine choice

**A. Where the scan runs relative to existing protocols.**
- *A1 (proposed):* new standalone modules reuse the loader and re-implement shared functions with parity tests. Pros: no change to frozen scripts. Cons: duplication until parity is proven.
- *A2:* refactor existing scripts to share functions. Cons: touches frozen evidence code; needs a DL-029-style separate decision. Not proposed.

**B. Open-ended versus grammar-bounded discovery.**
- *B1 (proposed):* grammar-bounded (countable trials).
- *B2:* open-ended search (e.g. model-driven). Cons: trial count not countable without a much larger mechanism; **NOT PROVEN** feasible within current evidence.

**C. Outcome Record persistence (G6, G7) — reserved.**
- *C1:* append-only JSONL under `protocols/results/` with a strict schema validated on read. Smallest; new source-of-truth.
- *C2:* reuse the Phase 1B ledger library. Defined and tested but has no non-test importer and is designed around launch authorization (DL-002…DL-013 chain); suitability **NOT PROVEN**.
- *C3:* no store; one CSV per cycle by convention (as today). Cannot enforce conservation; weakest.

**D. Trigger.** *D1:* the Owner or ChatGPT runs one command per cycle (selection is still system-made). *D2:* a timer-driven scheduler. D2 introduces an orchestration layer (reserved).

## 9. Owner-reserved decisions (not decided here)

1. Approval of this workflow, its stages and the S0–S7 contracts as an architecture.
2. The grammar contents and the promotion/feedback parameters (thresholds, *k*, *N*, *m*, α, *p*, *R*).
3. Outcome Record persistence and source-of-truth (C1/C2/C3) — a new persistence mechanism.
4. Discovery/confirmation window plan and any consumption of guarded months (holdout is finite; the access log is untracked, so prior consumption of guarded months by earlier protocols is **NOT VERIFIED**).
5. Orchestration and trigger model (D1/D2), compute budget and unattended operation.
6. The four open access-control decisions already recorded (permission source, loader identity, legacy registration migration, source/role/purpose mapping) as they bear on registration of generated specs.
7. Any retrofit of existing protocols (DL-029 requires a separate scoped task).
8. Anything beyond S6: strategy research, economic evaluation, Factory, approval, production.

## 10. Unresolved evidence

- Whether the 15m V2-era feather inputs used by `a1_0_*`/`a2_0_*` (feature-store paths) are admissible at all under DL-020 — they were not used as a basis here.
- Whether any prior experiment consumed guarded months (access log not in the repository).
- The a1 text/NPZ mismatch from V3-CAPABILITY-002-R6 remains UNRESOLVED and is a reminder that a result and its producing code/data are not yet bound (G5).
- No feasibility measurement (runtime, memory, power) was made; none was permitted.
