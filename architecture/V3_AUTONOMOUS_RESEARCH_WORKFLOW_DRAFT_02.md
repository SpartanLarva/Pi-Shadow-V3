# Pi Shadow V3 — Autonomous Research Workflow, Draft 0.2

**Status: PROPOSED — NOT APPROVED. Non-binding.** Task: V3-RESEARCH-ARCH-001-R1. This revision is append-only: [Draft 0.1](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_01.md) is unchanged and remains the reference for what was reviewed. Nothing here is an Owner decision, an accepted architecture, an inferential policy, an alpha policy, a persistence choice, or an implementation authorization. Evidence, locators and dispositions for review findings F-01…F-04 are in [the R1 report](../handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R1-REPORT.md).

Source ref inspected: branch `task/V3-RESEARCH-ARCH-001-R1-sequential-inference`, commit `12a3178b20c4f05e27ffb662ece17536fd010ab7` (descends from the reviewed commit `5ae37eb17bfe440ee77ef95fa7da48b3ef5b80e1`; protocol/loader/registry source is unchanged since `development/v3-build` `53e63f9`). Labels: **FACT** (inspected source), **INFERENCE**, **PROPOSAL**, **UNRESOLVED**, **NOT PROVEN**, **OWNER-RESERVED**. Statistical statements marked *(general result)* are standard textbook/literature results stated from general knowledge; they were **not** re-derived or looked up in this task and must be confirmed by the reviewer before an Owner decision relies on them.

## 0. Changes from Draft 0.1

| Draft 0.1 | Draft 0.2 | Finding |
|---|---|---|
| §5 "multiple testing: Holm over the cycle's family plus a cumulative count" | §4: defines the inferential target, the confirmatory family, why per-cycle Holm plus a counter is **not** sufficient, four bounded procedures, no-reuse/no-peeking invariants, stopping rules; method choice left OWNER-RESERVED | F-01 |
| §3 S7 "reads S6 only" | §3/§4.6: S7 split into an *exploratory* channel (free) and a *confirmatory* channel (only through the declared budget rule) | F-01 |
| §3 S2/S6 + §8 C persistence for "Outcome Record" only | §5: one lineage model for candidate → spec → attempt → terminal outcome, with identifiers, minimum fields, conservation checks; one-stream vs linked-records vs no-store alternatives, all OWNER-RESERVED | F-02 |
| §5 / §9 guarded reads listed as an Owner item | §6: exact current interface between spec emission, registration and the guarded loader; what may proceed without guarded data; what stays blocked | F-03 |
| DL-029 noted as not found | §10: stated again, with the minimum Owner-confirmed reconciliation; nothing in this draft relies on DL-029 | F-04 |
| §5 "null model: sign-randomised or time-shifted"; "expected false-positive rate ≈ α" | §7: corrected against source (see §0.1) | scope item 6 |
| §7 criteria 6–7 | §8: replaced by criteria that test error control over an adaptive sequence, window consumption and lineage conservation | F-01, F-02 |

### 0.1 Corrections to Draft 0.1 after re-checking source (scope item 6)

1. **Null mode.** FACT: `protocols/exp0002_primary.py` `null` mode replaces the outcome sign on *both* event and placebo rows with random ±1 (`rs=np.random.default_rng(seed+1).choice([-1.0,1.0],...)`); `plant` mode does the same and adds +5 bps to event rows. There is **no time-shifted null** in source. Draft 0.1 listed it as if existing; it is a proposal only.
2. **p-value calibration.** FACT: `boot()` returns `p=(1+#{|m−o|≥|o|})/(B+1)`, where `m` are moving-block (L=5 days, B=10000) bootstrap means of the day-level difference `D=X−Z` and `o` is the observed mean. This is a two-sided p-value built from the bootstrap spread around the observed mean. INFERENCE: it behaves like a test using the bootstrap standard error. **NOT PROVEN** that it is a valid (super-uniform) p-value under the null with ≥40 days, serial dependence and heavy tails; the repository contains the `null` mode but no recorded calibration result. Draft 0.1's "expected false-positive rate ≈ α" was an expectation, not a demonstrated property. Every error-control statement below is conditional on p-value validity, which therefore needs its own measured calibration check (§8 A-6) before any guarantee is relied on.
3. **Holm reuse.** FACT: `holm(ps)` takes a vector of any length; existing use is four variants in one run (`run()`), so it is a single-run idiom and is not evidence of cross-cycle control.
4. **Guard granularity and statefulness.** FACT: the loader guard works on whole months from `2026-08` and is stateless with respect to earlier reads (`_check` consults only the registry record and the file hash; it keeps no read counter). Draft 0.1 implied that "disjoint, read once" confirmation windows are enforceable by existing code; they are not (gap G11, §6).

## 1. Purpose and non-goals (unchanged in substance)

**Purpose (PROPOSAL).** One loop in which the system scans the approved territory, detects candidate phenomena by explicit rules, emits frozen machine-readable falsifiable hypotheses, checks sufficiency, applies controls, runs a repeatable confirmatory test on data not used to form the hypothesis, records every outcome with lineage, and steers later cycles — with a stated error-control guarantee over the *whole* adaptive sequence.

**Non-goals.** No economic evaluation (no PF/ROI/costs/sizing); no Strategy, Factory, Conformance, Candidate Review, Human Approval, Dry Run or Production behaviour; no automatic approval or deployment; no change to EXP-0001/EXP-0002/ABS-H2 or any existing protocol, output or evidence; no V2 component (DL-020); no collector migration (DL-027); no wiring of Phase 1A/1B; no loader/registry change; no registration; no guarded-data access; no approval of schemas, storage owner, compute budget, risk limits, access policy or production path.

## 2. Current-state capability map (delta from Draft 0.1 §2)

Draft 0.1 §2 stands. Additions (FACT unless stated):

| Item | Status | Basis |
|---|---|---|
| Within-run Holm over a vector of p-values | executable | `exp0002_primary.py` `holm` |
| Cross-cycle error control, alpha budget, family definition | **NOT FOUND** | no code or document defines them (G12) |
| Read-once / no-reuse enforcement for a confirmation window | **NOT FOUND** | loader guard is month-granular and stateless (G11) |
| Window consumption record | **NOT FOUND** | the access log records calls, is not tracked in Git, and is not a consumption ledger |
| Generated-spec → registration handoff | **NOT FOUND** | registration is a manual CLI taking one id and one committed file (G13) |
| Candidate/spec/attempt/outcome lineage | **NOT FOUND** | `protocols/results/trial_ledger.csv` is tracked; no code writer was found, its only code reader is `protocols/mde_table.py`, and `protocols/ABS_H2_protocol.md` (prose) requires a row per variant — a convention, not an executable record |

## 3. Workflow (revised)

```
 [S0 Window & budget plan]  discovery window D_k, confirmation window W_k (unconsumed), alpha_k
        │                    recorded BEFORE any S1 read                       [NEW record: CYCLE]
        ▼
 [S1 Candidate scan]  discovery window only; grammar cells → descriptive stats  [NEW code]
        │                                                              ─▶ record CELL (every cell)
        ▼
 [S2 Promotion]  predeclared numeric rule on discovery statistics only
        │                                                              ─▶ CELL.disposition
        ▼
 [S3 Spec freeze]  spec JSON → spec_id = sha256(canonical JSON); m_k fixed; levels fixed
        │                                                              ─▶ record SPEC
        ▼   ════ confirmation boundary: nothing below is computed before S3 is complete ════
 [S4/S5 Single confirmatory run per spec on W_k]  counts → sufficiency verdict → statistic
        │                                                              ─▶ record ATTEMPT
        ▼
 [S6 Terminal outcome]  one per spec, incl. INSUFFICIENT_DATA / RUN_FAILED / NOT_CONFIRMED
        │                                                              ─▶ record OUTCOME
        ▼
 [S7 Next-cycle planning]  exploratory channel (D_k statistics) + confirmatory channel
                           (declared budget rule only; §4.6)
        ╳ no output toward Strategy / Factory / approval / production
```

Differences from Draft 0.1: confirmation-window allocation and alpha allocation happen in S0 (before scanning); S4 counts and S5 statistic for a spec are one run with one read of the confirmation window; the confirmation boundary is explicit; S7 has two channels.

## 4. Inferential design (F-01)

### 4.1 What is being claimed (PROPOSAL; the target itself is OWNER-RESERVED)

A confirmatory test is the test of one frozen spec's null hypothesis **H0(spec)**: "in the confirmation window, the mean day-level difference between event and matched-placebo forward outcomes at the spec's horizon is zero" (the existing EXP-0002 statistic `D=X−Z`). A *false confirmation* is rejecting a true H0(spec). The claim covers the sampled confirmation windows; persistence into future periods is an extrapolation outside any guarantee here and would need separate evidence.

Candidate targets:
- **T-FWER (global):** P(at least one false confirmation, over every confirmatory test ever run in the program) ≤ α.
- **T-FDR (online):** expected proportion of false confirmations among all confirmations (or the modified ratio of expectations) ≤ q, at all times along the sequence.
- **T-local:** error control per cycle only (not a global guarantee).

INFERENCE: T-local is the only target the current code idiom supports, and it gives no program-level statement. T-FWER is the strongest and simplest to audit; T-FDR is weaker and permits more confirmations. Which statement a "confirmed" record may carry is an inferential policy: **OWNER-RESERVED**.

### 4.2 The confirmatory family (PROPOSAL)

- **A test** = one (spec_id, variant) pair with its own p-value on the spec's registered primary statistic. Variants sharing a spec (e.g. several threshold/horizon pairs, as the four EXP-0002 variants) are separate tests unless the spec defines a single combined primary statistic.
- **The family** = every confirmatory test of every spec frozen at S3 in every cycle, from the program's start. A spec that is frozen is in the family whatever happens next: `NOT_CONFIRMED`, `INSUFFICIENT_DATA`, `CONTROL_FAILED` and `RUN_FAILED` all count; for multiplicity purposes a test that did not produce a valid p-value is entered as p = 1 (non-rejection) and keeps its place in the denominator. Dropping them after seeing data would let the data choose the family. (A pre-outcome exclusion rule is conceivable only if its trigger is provably independent of the outcome; that is not shown and is not proposed.)
- **Not in the confirmatory family:** scanned S1 cells that were not promoted, and all discovery-window statistics. They are exploratory. Selection from them is handled by *data separation* (S3 freezes before any confirmation read), not by correction; the number of cells scanned is still recorded because it drives winner's-curse bias in discovery effect sizes.
- **Historical hand-authored tests** (EXP-0001, EXP-0002, ABS-H2, the 38-line `trial_ledger.csv` record, etc.) are outside the automated family unless the Owner decides otherwise. Whether the program-level guarantee should include them is **OWNER-RESERVED**. NOT PROVEN that they are independent of the new data.

### 4.3 Why per-cycle Holm plus a cumulative counter is not sufficient

1. Running Holm at level α inside each cycle gives within-cycle FWER ≤ α. Over K cycles the chance of at least one false confirmation is not bounded by α: if every cycle's nulls were independent and each cycle had probability α, it would be 1−(1−α)^K — for α = 0.05 and K = 20, about 0.64 (arithmetic, no source dependence). Dependence can raise or lower it; no bound by α follows.
2. A counter stored in each spec records how many tests were run; it controls nothing unless a rule *uses* it to set levels. Even then the rule must be valid for a sequence of unknown length: setting level α/n at the n-th test is invalid, because Σ α/n over n diverges. A valid use of an index is a pre-declared summable sequence of levels, e.g. α/(n(n+1)), whose sum is at most α.
3. Because S7 makes later families depend on earlier outcomes, the guarantee must not assume a fixed list of hypotheses known in advance. A procedure is acceptable only if its proof allows the next test to be chosen from past results.

### 4.4 Bounded alternatives (no selection made)

| Id | Procedure | Target | What must hold | Handles adaptive S7? | Window reuse | Trade-offs |
|---|---|---|---|---|---|---|
| P0 | Per-cycle Holm + cumulative counter | T-local only | p-value validity | not applicable | n/a | **Not sufficient** for a program-level claim (§4.3). Listed for completeness. |
| P1 | Pre-allocated alpha across cycles, Holm within each cycle at its share α_k | T-FWER | α_k fixed before cycle k, Σα_k ≤ α; each cycle-k p-value valid *conditionally on everything known before cycle-k confirmation data are read* | Yes: next specs may depend on any past outcome. Argument *(general result)*: P(any false rejection in cycle k | past) ≤ α_k by Holm, so by the union bound P(any false confirmation overall) ≤ Σα_k ≤ α, with no independence assumption | **No** (fresh confirmation data per cycle; see §4.5) | Simple, strongest statement, audit-friendly. Costs: α_k shrinks as cycles accumulate; a finite or summable schedule means a bounded number of useful cycles; unspent budget can be rolled forward only by a rule declared in advance. Illustrative schedules (not recommended): α_k = α/(k(k+1)) summing to α over all k; or α/K for a declared K. |
| P2 | Online FDR procedure (alpha-investing / LORD / SAFFRON / ADDIS family) over the sequence of all tests | T-FDR (or mFDR) | p-values conditionally valid given past; published guarantees assume independence or specific dependence among p-values *(general result)*; some variants allow batches and adaptive choice of the next hypotheses | Yes, if conditional validity holds | **No** | More confirmations per unit of data than P1; weaker statement (a fraction of confirmations may be false). Specs from one scan share symbols, days and events, so dependence is expected; the guarantee under that dependence is **NOT PROVEN** here and would need a dependence-robust variant or a measured simulation. Per-test levels depend on past rejections, which complicates the alpha record. |
| P3 | Non-adaptive single batch: freeze one family (all cycles' discovery done first), test once on one window with Holm (T-FWER) or Benjamini–Hochberg-type control (T-FDR) | T-FWER or T-FDR | S7 uses discovery-window information only; no confirmatory result feeds any later selection | Confirmatory channel disabled | No | Simplest valid argument; but there is **no confirmatory feedback** and a single large family reduces power. Fits the case where fresh data are very scarce. |
| P4 | Sequential / anytime-valid inference (e-values, e-processes, online e-FDR) | FWER or FDR, valid under optional stopping | an e-value (or e-process) for each statistic | Yes | **Possibly yes** (the main reason to consider it) | Would allow peeking and window re-use with a valid guarantee *(general result)*; but the current block-bootstrap p-value is not an e-value, and a valid e-process for it is **NOT PROVEN** and out of scope. Listed as the only family that could relax §4.5 and is not proposed. |

INFERENCE on the evidence: the repository evidence does not decide between P1, P2 and P3; the choice follows from the Owner's answers on (a) which statement a "confirmed" label may make, (b) how much fresh confirmation data will exist (§4.5), and (c) whether confirmatory feedback is wanted. **Method selection is OWNER-RESERVED.** P0 is excluded as insufficient.

### 4.5 Confirmation-window rules (PROPOSAL; they follow from the validity conditions of P1/P2/P3)

- **I-1 No reuse.** A confirmation window (a declared set of symbol-days, identified by a window id) supports at most one cycle's confirmatory decisions. Re-reading the same data for a *new* confirmatory decision, or reusing it across cycles whose later specs were chosen after seeing earlier outcomes on it, breaks conditional validity (the later p-value is computed on data that already influenced the choice of test).
- **I-2 No peeking.** No outcome-bearing statistic (forward returns, event−placebo differences) on a confirmation window may exist before S3 completes. Counts-only sufficiency is evaluated *inside* the single run, before the statistic, by a rule declared in the spec.
- **I-3 One decision per spec.** After a run computes an outcome statistic, the spec is terminal. A retry is permitted only for an infrastructure failure that produced and emitted no statistic (INFERENCE: this cannot be proven by code alone; it is a recorded policy plus an attempt log).
- **I-4 Audit replay is not a new decision.** Re-executing an identical frozen spec with identical code to verify the same terminal outcome is allowed, recorded as `AUDIT_REPLAY`, and cannot change the outcome. (It is still a read of the window and, for guarded months, needs the registration to cover it.)
- **I-5 Embargo.** A gap of at least the longest forward horizon (and the exit purge already used in EXP-0002) between D_k outcomes and W_k outcomes; trailing-history inputs of features may overlap earlier data but must be declared in the spec.
- **I-6 Consumption before read.** The window id is recorded as consumed before the first confirmation read of its cycle.
- **Supply (FACT/INFERENCE).** FACT: the loader reads monthly kline files from the data root; no in-repository transfer from collector output to that root was found (V3-TERRITORY-010) — new months arrive by an external/manual step. INFERENCE: the number of valid confirmatory cycles is therefore bounded by externally supplied fresh data, not by compute. FACT: guarded months start at `2026-08`; whether any of them was already opened by earlier work is **NOT VERIFIED** (the access log is not in the repository and no protocol passes a hypothesis id). Existing guarded months may therefore not be "fresh" for this purpose. UNRESOLVED.
- Reuse can be allowed only by moving to P4, or by a design that splits one window into disjoint parts consumed once each. Not proposed.

### 4.6 Adaptive S7 (PROPOSAL)

- **Exploratory channel:** S7 may use any discovery-window statistic (S1/S2 data) freely to choose what to scan next. This is not confirmatory and carries no error guarantee.
- **Confirmatory channel:** S7 may use terminal outcomes (S6) of earlier cycles only through a rule declared before the program starts, e.g. which grammar region receives the next cycle's spec allotment. Under P1/P2 that is allowed because each later cycle's confirmation data are fresh (I-1) and its levels are fixed before it runs. The rule may not change α_k, the family definition, the windows, or any approval state.
- Cells and specs with negative outcomes are never removed from the grammar; they are deprioritised by the declared rule at most.

### 4.7 Stopping rules (PROPOSAL; parameters OWNER-RESERVED)

Confirmatory cycles stop when any holds: (a) the declared K_max or alpha budget is exhausted (P1) or the online procedure's budget rule forbids further tests (P2); (b) no unconsumed confirmation window remains; (c) the null-calibration harness (§8 A-6) fails or is not current; (d) an Owner stop. Discovery-only (exploratory) activity may continue after (a)–(b). Under P1 a confirmed finding does not by itself require stopping.

## 5. Lineage and record model (F-02)

### 5.1 Entities and identifiers (PROPOSAL)

| Entity | Identity | Parent | Meaning |
|---|---|---|---|
| Cycle | `cycle_id` (monotonic) + hash of its S0 plan | — | one pass S0…S7; fixes grammar version, territory hash, D_k, W_k, α_k |
| Candidate (scanned cell) | `cell_id = sha256(grammar_sha, coordinates, D_k id, territory_sha, feature_code_sha)` | cycle | one grammar cell evaluated on D_k |
| Spec | `spec_id = sha256(canonical spec JSON)`; spec contains `cell_id` | exactly one cell | frozen falsifiable hypothesis, with m_k, level rule, W_k, statistic, sufficiency rule |
| Attempt | `(spec_id, attempt_no)` + run header (code sha256, input file sha256s, territory sha256, seed, windows) | exactly one spec | one execution that read W_k |
| Terminal outcome | `outcome_id` = `(spec_id)` (one per spec) | the deciding attempt | final status and numbers |

All identifiers are content-derived, so that a changed input produces a new identifier rather than silently replacing an old one. A changed spec is a new spec.

### 5.2 One model or linked stores? (OWNER-RESERVED)

INFERENCE: one append-only, typed record stream can carry all five entities, because each is an immutable fact with a parent reference; "state" is the replay of the stream. This avoids parallel sources of truth. Alternatives:
- **L1 — single append-only stream** of typed records (`CYCLE`, `CELL`, `SPEC`, `ATTEMPT`, `OUTCOME`, plus the budget/window facts of §5.4 as record types). One store; conservation checks run on replay.
- **L2 — linked per-entity files.** Separate files for cells, specs, attempts, outcomes joined by identifier. More than one store; conservation checks need cross-file joins. Contrary to the project's preference for a single source of truth unless justified.
- **L3 — no new store:** conventions over per-cycle result files, as today. Cannot enforce the conservation checks below.

Whether any of these is placed in an existing mechanism (for instance the Phase 1B ledger library, which has no non-test importer and is designed around launch authorization) is **NOT PROVEN** suitable. Whether the stream is committed to Git, kept outside the repository, or both (the existing access log and legacy registry are untracked) is also **OWNER-RESERVED**. No choice is made here.

### 5.3 Minimum fields (PROPOSAL)

- **CYCLE:** `cycle_id`, grammar sha256, territory sha256, `D_k` and `W_k` window ids and definitions, `alpha_k`, the procedure id (P1/P2/P3), declared parameters hash, creation order index.
- **CELL:** `cell_id`, `cycle_id`, coordinates, counts (eligible units, events, placebos), discovery statistic(s), promotion rule id and the values it used, `disposition` ∈ {PROMOTED, NOT_PROMOTED}.
- **SPEC:** `spec_id`, `cell_id`, `cycle_id`, population/event/placebo/horizon/statistic definitions, sufficiency rule, `W_k`, `m_k`, per-test level rule, feature-code sha256, freeze order index.
- **ATTEMPT:** `spec_id`, `attempt_no`, run header, status ∈ {STARTED, FINISHED, FAILED}, sufficiency verdict, `statistic_computed` flag, reason code on failure.
- **OUTCOME:** `spec_id`, deciding `attempt_no`, `status` ∈ {CONFIRMED_STATISTICAL, NOT_CONFIRMED, INSUFFICIENT_DATA, CONTROL_FAILED, RUN_FAILED}, raw p-values, adjusted result under the declared procedure, effect estimate and interval, family position and `m_k`, the budget used.
- No field carries PF, ROI, costs, positions or balances.

### 5.4 Budget and window facts

Alpha allocation (§4) and window consumption (§4.5 I-6) are facts the conservation checks need. Whether they are record types in the same stream or live elsewhere is part of the same OWNER-RESERVED persistence decision; the model assumes they exist, not where.

### 5.5 Conservation and lineage checks (PROPOSAL; to be computed by independent code on replay)

- **C1** every CELL has exactly one disposition; `cells = promoted + not_promoted`.
- **C2** every PROMOTED cell has exactly one SPEC; every SPEC has exactly one parent CELL that is PROMOTED.
- **C3** every SPEC in a closed cycle has exactly one OUTCOME; a closed cycle with a SPEC lacking an OUTCOME is a violation, not an omission.
- **C4** `specs = Σ outcomes by status`; each OUTCOME has a deciding ATTEMPT of the same spec.
- **C5** budget: Σ levels of the tests of cycle k ≤ α_k; Σ_k α_k ≤ α; allocation recorded before the first ATTEMPT of that cycle.
- **C6** each window id is consumed by at most one cycle; its consumption record precedes its first ATTEMPT.
- **C7** ordering: CELL < SPEC freeze < ATTEMPT < OUTCOME for each lineage; no OUTCOME-bearing statistic precedes the SPEC freeze.
- **C8** every identifier and header hash recomputes from its inputs.

## 6. Guarded-confirmation boundary (F-03)

### 6.1 Exact current interface (FACT, inspected source)

1. **Spec emission:** does not exist in source. There is no code that produces a machine-readable hypothesis.
2. **Registration:** `registry/register_hypothesis.py ID FILE MONTH[,MONTH...]` takes one id and one file. Unless the environment variable `PISHADOW_REGISTRY_DIR` is set, it exits if `git status --porcelain -- FILE` shows the file as not clean; it refuses an id that is already registered; it appends `{id, file (absolute path), sha256, allowed_months, git_head, registered_utc}` to `hypotheses.jsonl` in the registry directory. The file must therefore be committed first, and the registration is a separate manual step per hypothesis.
3. **Guarded loader call:** `loader.load(symbol, months, hypothesis_id)` — for any month ≥ `2026-08` it requires an id whose registry record exists, whose file still has the registered sha256, and whose `allowed_months` covers each guarded month; each guarded request re-reads the registry and denies on any non-legacy or blank line; every call is logged to `access_log.jsonl` in the registry directory. It keeps no count of earlier reads and has no notion of a consumed window (G11).
4. **Callers:** FACT: no protocol script passes `hypothesis_id` (only the optional pass-through in `exp0001_common.load` and a test monkeypatch mention it). No existing code path performs spec → registration → guarded load.
5. **Overrides (FACT, relevant to access policy):** `PISHADOW_REGISTRY_DIR` relocates both the registry and the access log for the loader and for registration, and removes the clean-file check in the registration script. It is documented in source as a test facility. Whether it may play any role in generated-spec registration is an access-control question: **OWNER-RESERVED**; this draft does not use it.
6. **Quotes:** `load_quotes` hard-denies days ≥ `2026-12-05`; irrelevant to the kline-based first slice but binding on any future extension.

### 6.2 What this means (INFERENCE)

- A generated spec cannot currently reach a guarded read autonomously. A person (or an authorised process, not defined) must commit the spec file, run the registration, and the confirmation script must pass the id.
- N specs per cycle would mean N committed files and N registrations, each restricted to whole months; sub-month windows cannot be expressed in `allowed_months`.
- The four Owner-reserved access-control decisions (authoritative permission source, loader identity, legacy-registration migration, source/role/purpose mapping) are all on this path; this draft neither decides nor presumes them, and does not wire Phase 1A/1B.

### 6.3 What can proceed without guarded data (PROPOSAL)

| Work | Guarded read needed? | Status |
|---|---|---|
| Run header, shared parameterised functions with parity tests, synthetic-data grammar scan, spec emitter, record model and conservation checker, null-calibration harness, synthetic adaptive-sequence simulation (§8) | No (synthetic data only) | can be a future task once the Owner approves the shape |
| Real-data discovery scans (S1–S3) on unguarded months (≤ `2026-07`), through the loader and the territory authority | No | needs Owner scope for windows and persistence; **no guarded access** |
| Confirmatory runs (S4/S5) on real guarded months | **Yes** | **BLOCKED** pending: the four access-control decisions, a generated-spec registration path, the window-consumption policy, the procedure choice (§4) and the supply question (§4.5) |

## 7. Controls (revised from Draft 0.1 §5)

| Concern | Handling | Basis |
|---|---|---|
| Selection | Discovery and confirmation windows disjoint (I-1, I-5); spec frozen before any confirmation read (I-2) | proposal |
| Multiplicity | §4 (family, procedure, budget) | proposal; method OWNER-RESERVED |
| Matched placebo | same eligibility, cooldown and horizon; excluded near real events | FACT: EXP-0002 event/placebo construction |
| Null model | sign-randomised outcomes (existing `null` mode); **time-shifted null is a proposal, not existing** | §0.1.1 |
| Positive control | planted effect through the same pipeline (existing `plant` mode: +5 bps on events) | FACT |
| p-value validity | measured calibration under synthetic nulls with the dependence of the real data, before any guarantee is relied on | §0.1.2, §8 A-6 |
| Sufficiency | counts-only verdict inside the single confirmatory run, by a rule fixed in the spec; failing specs are recorded and stay in the family | FACT for the idiom (`exp0002_power_table.py`), rest proposal |
| Independent check | sampled re-derivation by separate code, coverage stated (EXP-0002's check covers returns, gap, sign, coin volume at the entry slot, trade count at the signal slot and beta, not thresholds, eligibility, cooldown, purge or counts) | FACT |
| Provenance | run header with code and input hashes; the lineage checks C1–C8 | proposal (G5) |
| Territory | every read via the loader and `get_observation_territory()`; a denied read is a recorded failure | FACT/DL-018 |

## 8. Implementation sequence and acceptance criteria (revised)

None of this is scheduled or authorised.

| Step | Content | Guarded data? |
|---|---|---|
| 1 | Run header for new scripts only | no |
| 2 | Parameterised feature, placebo, bootstrap and Holm functions with parity tests against the existing arithmetic (as done for TR/ATR) | no |
| 3 | Lineage model, conservation checker and spec emitter on synthetic data (after the persistence decision) | no |
| 4 | Null-calibration harness and the synthetic adaptive-sequence simulation (below) | no |
| 5 | Real discovery scans on unguarded months | no |
| 6 | Confirmatory runs on guarded months | yes — blocked (§6.3) |

**Acceptance criteria for the first vertical slice (thresholds are placeholders, OWNER-RESERVED):**
- **A-1 Autonomy.** One command yields ≥ N specs with no per-spec human-authored content; the grammar file shows no per-spec edits.
- **A-2 Conservation/lineage.** C1–C8 hold on replay, computed by code independent of the writer, on synthetic data including injected omissions that the checker must detect.
- **A-3 Negative retention.** Every non-promoted cell and every non-confirmed, insufficient, control-failed or failed spec is present and queryable.
- **A-4 Traceability and repeatability.** Every OUTCOME carries spec, code, input, territory hashes, seed and windows; an independent re-derivation of a random sample matches; re-running identical inputs reproduces the records (timestamps excluded).
- **A-5 Alpha accounting.** The budget actually spent per cycle and in total is recorded before the first attempt and never exceeds the declared allocation.
- **A-6 p-value calibration.** Under synthetic null data with serial dependence and cross-sectional dependence resembling the real data, the rejection frequency of each test at its allocated level is within a declared Monte Carlo tolerance; with a failed calibration the procedure is not used for any guarantee (§4.7 c).
- **A-7 Sequence-level error control (addresses F-01).** A synthetic program of K cycles on pure-noise data, with fresh confirmation windows per cycle and an adaptive S7 that reacts to previous outcomes, run over R repetitions with fixed seeds: the frequency of at least one false confirmation is ≤ α (P1) or the false-confirmation proportion is ≤ q (P2) within tolerance. **Negative control:** the same program with confirmation-window reuse must be shown by the same simulation to inflate the error, which demonstrates that the invariant I-1 is doing work.
- **A-8 Window ledger.** No window is consumed twice (C6) and no outcome statistic precedes spec freeze (C7).
- **A-9 Territory and guard.** 0 reads outside the territory; 0 guarded reads in all steps 1–5.
- **A-10 Feedback.** Cycle k+1's allocation differs from cycle k's in a way fully determined by the declared S7 rule applied to cycle k's records (recomputable).
- **A-11 Separation.** No PF/ROI/cost field in any record; no S0–S7 output is read by any strategy, economic or approval component.

## 9. Alternatives retained from Draft 0.1 (updated)

- Standalone new modules with parity tests versus refactoring frozen scripts (the latter needs a separate DL-029-style decision, not proposed).
- Grammar-bounded versus open-ended discovery: grammar-bounded keeps the family countable (§4.2); open-ended is **NOT PROVEN** feasible with the present evidence.
- Trigger: one command per cycle versus a scheduler (the latter is an orchestration layer; OWNER-RESERVED).
- Procedure (§4.4) and record model (§5.2) as above.

## 10. Owner-reserved decisions and documentation discrepancy

**Owner-reserved (none decided here):**
1. Approval of the workflow shape and of this lineage model.
2. Inferential target (T-FWER / T-FDR / other) and procedure (P1 / P2 / P3; P4 out of scope), α or q, the schedule, K_max or the budget rule, stopping parameters, whether tests with no valid p-value are entered as p = 1.
3. Whether historical hand-authored tests belong to the program-level family.
4. Persistence and source of truth for CYCLE/CELL/SPEC/ATTEMPT/OUTCOME and the budget/window facts (L1/L2/L3 or another), tracked or untracked.
5. Discovery/confirmation window plan, the meaning of "fresh" given the unverified consumption of guarded months, and the policy that a window is consumed once.
6. The generated-spec → registration → guarded-loader path and the four open access-control decisions; whether the registry-directory override has any role.
7. Orchestration/trigger, compute budget, unattended operation.
8. Anything beyond S6: Strategy, economics, Factory, approval, production.

**F-04 — DL-029.** FACT: the cited DL-029 has no row in `DECISION_LOG.md` at the inspected commit; it appears in the task text and `NEXT_ACTIONS.md`. It is therefore **NOT VERIFIED** and absent from the canonical decision log. This draft relies on it for nothing. Minimum reconciliation required before anything relies on it (Owner-confirmed, not done here): the Owner confirms whether the decision was made and its exact wording and date, and then either an entry is added through the project's normal decision-log process or the citations are corrected. This draft neither adds nor infers the decision.

## 11. Unresolved evidence

- Whether the block-bootstrap p-value is valid under the real data's dependence (no calibration result in the repository).
- Whether any guarded month has already been opened.
- Whether the dependence among specs from one scan permits P2's published guarantees.
- Feasibility, runtime, memory and power: none measured; none permitted in this task.
- The a1 text/NPZ mismatch from V3-CAPABILITY-002-R6 remains UNRESOLVED and illustrates the unbound result–code–data link (G5).
