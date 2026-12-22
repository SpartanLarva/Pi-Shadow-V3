# Pi Shadow V3 — Autonomous Research Workflow, Draft 0.3

**Status: PROPOSED — NOT APPROVED. Non-binding.** Task: V3-RESEARCH-ARCH-001-R2. This revision is append-only: [Draft 0.1](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_01.md) and [Draft 0.2](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_02.md) are unchanged. Nothing here is an Owner decision, an accepted architecture, an inferential target or policy, an alpha or q value, a persistence choice, an access-control decision, or an implementation authorization. Evidence, literature and verification are in [the R2 report](../handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R2-REPORT.md).

Source ref inspected: branch `task/V3-RESEARCH-ARCH-001-R2-statistical-validity-lineage`, commit `5b9c4f6070afb14cdb21a98c1eb4104150d410e3`, which descends from the reviewed R1 commit `d6b51920d56797d5680ff24640144cf3cbe2b4ab`. Source code was not changed by the R1/R2 task commits; `development/v3-build` is `53e63f9bfcfd5bea0061885a1238e953abba37ad`. Labels: **FACT** (inspected source), **LITERATURE** (stated by the cited paper, see §12; read through a retrieval tool as theorem-level statements, not re-proved), **INFERENCE**, **PROPOSAL**, **UNRESOLVED**, **NOT PROVEN**, **OWNER-RESERVED**.

## 0. Changes

### 0.A Changes from Draft 0.2 (this revision, task R2)

| Draft 0.2 | Draft 0.3 | Review item |
|---|---|---|
| T-FDR "(or the modified ratio of expectations)"; P2 "(or mFDR)" | §4.1 and §4.4: classical FDR and modified FDR (mFDR) are separate targets with separate definitions; P2 is split into P2a (mFDR) and P2b (FDR); §4.4.1 maps each named online procedure to the guarantee and assumption stated in the cited paper; §4.4.2 separates independence, conditional super-uniformity, positive/local dependence and arbitrary dependence | R1-F01a |
| P4: "Window reuse: possibly yes"; "Reuse can be allowed only by moving to P4" | §4.4 P4 and §4.5: optional-stopping validity is conditional on a valid e-value/e-process, a stated null and filtration; it does not license reuse of the same observations across adaptively chosen hypotheses; any reuse design needs its own proof; none is selected | R1-F01b |
| A-6/A-7 described as calibration evidence with an expected property | §4.8, §7, §8: simulations are empirical diagnostics only; they cannot prove conditional super-uniformity under the unknown real-market null or a formal FWER/FDR/mFDR guarantee; failed calibration is a stop condition, a pass is not proof; no null generator is specified or claimed valid | R1-F01c |
| `cell_id` bound to a window label; discovery inputs not hashed | §5.1–§5.4: cycle and cell lineage commit to discovery input artifact hashes (read-time), producer/code identity and loader/contract identity; a window label is never treated as an input identity; discovery and confirmatory provenance remain separate | R1-F02a |
| "All identifiers are content-derived" | §5.1: sequence/event identifiers (assigned, never derived) are distinguished from content fingerprints (computed); §5.1.1 states which change creates which new fingerprint or identity and how append-only lineage preserves earlier attempts | R1-F02b |
| C1–C8 | §5.5 adds C9 (discovery/confirmation input disjointness) and C10 (discovery statistic reproducibility); C8 split into fingerprint and sequence checks | R1-F02 |

Owner-reserved choices (target, procedure, alpha/q, windows, persistence, access control, scheduler, budget) remain open.

### 0.B Changes from Draft 0.1 (retained from Draft 0.2)

| Draft 0.1 | Draft 0.2 | Finding |
|---|---|---|
| §5 "multiple testing: Holm over the cycle's family plus a cumulative count" | defined the inferential claim, the confirmatory family, why per-cycle Holm plus a counter is not sufficient, bounded procedures, no-reuse/no-peeking invariants, stopping rules | F-01 |
| §3 S7 "reads S6 only" | S7 split into an exploratory channel and a confirmatory channel | F-01 |
| persistence discussed for the "Outcome Record" only | one lineage model for candidate → spec → attempt → outcome with conservation checks | F-02 |
| guarded reads listed as an Owner item | exact current interface between spec emission, registration and the guarded loader | F-03 |
| DL-029 noted | restated; see §10 | F-04 |
| §5 "null model: sign-randomised or time-shifted"; "expected false-positive rate ≈ α" | corrected against source (§0.1) | scope item 6 |

### 0.1 Corrections to Draft 0.1 after re-checking source (retained from Draft 0.2)

1. **Null mode.** FACT: `protocols/exp0002_primary.py` `null` mode replaces the outcome sign on *both* event and placebo rows with random ±1; `plant` mode does the same and adds +5 bps to event rows. There is **no time-shifted null** in source. Draft 0.3 adds (§4.8) that the sign-randomised mode is not represented as a proven null data-generating process.
2. **p-value calibration.** FACT: `boot()` returns `p=(1+#{|m−o|≥|o|})/(B+1)`, where `m` are moving-block (L=5 days, B=10000) bootstrap means of the day-level difference `D=X−Z` and `o` is the observed mean. **NOT PROVEN** that it is a valid (conditionally super-uniform) p-value under the null with ≥40 days, serial dependence and heavy tails; no calibration result is recorded in the repository.
3. **Holm reuse.** FACT: `holm(ps)` takes a vector of any length; existing use is four variants in one run.
4. **Guard granularity and statefulness.** FACT: the loader guard works on whole months from `2026-08` and keeps no read counter (gap G11, §6).

## 1. Purpose and non-goals (unchanged in substance)

**Purpose (PROPOSAL).** One loop in which the system scans the approved territory, detects candidate phenomena by explicit rules, emits frozen machine-readable falsifiable hypotheses, checks sufficiency, applies controls, runs a repeatable confirmatory test on data not used to form the hypothesis, records every outcome with lineage, and steers later cycles — with an error-control statement over the *whole* adaptive sequence that is explicitly conditional on p-value validity (§4.8).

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

A confirmatory test is the test of one frozen spec's null hypothesis **H0(spec)**: "in the confirmation window, the mean day-level difference between event and matched-placebo forward outcomes at the spec's horizon is zero" (the existing EXP-0002 statistic `D=X−Z`). A *false confirmation* is rejecting a true H0(spec). The claim covers the sampled confirmation windows; persistence into future periods is an extrapolation outside any guarantee here.

Let V(t) be the number of false confirmations and R(t) the number of confirmations after t tests. The candidate targets are **different quantities** and a guarantee for one is not a guarantee for another:

- **T-FWER (global):** P(V(t) ≥ 1) ≤ α over every confirmatory test ever run.
- **T-FDR (classical):** FDR(t) = E[ V(t) / max(R(t), 1) ] ≤ q — the expectation of the false-discovery *proportion*.
- **T-mFDR (modified):** mFDR(t) = E[V(t)] / E[R(t)] ≤ q — a *ratio of expectations* (variants add a constant to the denominator; the exact form must follow the cited result). It does not bound the false proportion of any one realised run; it is generally not equal to FDR.
- **T-local:** error control per cycle only (not a global guarantee).

LITERATURE: the cited online-testing papers treat FDR and mFDR as separate criteria with separate assumptions (§4.4.1); Javanmard and Montanari report a rule that holds FDR below α while its mFDR is about 0.45 in one simulation, which shows one guarantee does not carry over to the other [JM18, §6.1.2, as retrieved].

INFERENCE: T-local is the only target the current code idiom supports and gives no program-level statement. Which statement a "confirmed" label may carry — T-FWER, T-FDR, T-mFDR or another — is an inferential policy and is **OWNER-RESERVED**; nothing below selects it.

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

Throughout, every guarantee is *conditional on p-value (or e-value) validity* for the true nulls in the sense stated in §4.4.2. Validity of the existing bootstrap p-value is NOT PROVEN (§0.1.2).

| Id | Procedure | Target | What must hold | Adaptive S7? | Window reuse | Trade-offs |
|---|---|---|---|---|---|---|
| P0 | Per-cycle Holm + cumulative counter | T-local only | p-value validity | n/a | n/a | **Not sufficient** for a program-level claim (§4.3). Listed for completeness. |
| P1 | Pre-allocated alpha across cycles, Holm within each cycle at its share α_k | T-FWER | α_k fixed before cycle k, Σα_k ≤ α; each cycle-k true-null p-value valid conditionally on everything known before cycle-k confirmation data are read | Yes: next specs may depend on any past outcome. Argument: Holm gives P(any false rejection in cycle k \| past) ≤ α_k [H79], so the union bound gives P(any false confirmation overall) ≤ Σα_k ≤ α | **No** (fresh confirmation data per cycle, §4.5) | Simple, strongest statement, audit-friendly. α_k shrinks; a bounded number of useful cycles; budget roll-over only by a rule declared in advance. Holm needs no independence among p-values (it controls FWER in the strong sense under arbitrary dependence, LITERATURE [H79] via a secondary description; each true-null p-value must still be valid). Illustrative schedules (not recommended): α/(k(k+1)) or α/K. |
| P2a | Online mFDR-controlling procedure (LOND, LORD/LORD++, alpha-investing, SAFFRON, ADDIS families) | T-mFDR | conditional super-uniformity of each true-null p-value given the relevant past (§4.4.2, §4.4.1); no independence required by the cited mFDR results | Yes, if the conditional condition holds with the filtration that includes S7's choices | **No** | More confirmations per unit of data than P1. Weaker statement (§4.1). Per-test levels depend on past rejections, so the budget record must store the rule state. |
| P2b | Online FDR-controlling procedure (same families) | T-FDR | cited FDR results need independence of the null p-values (plus monotone level functions), or a conditional-PRDS "positive, local dependence" condition, in addition to conditional super-uniformity; one harmonic-corrected LOND variant is stated for arbitrary dependence among p-values (§4.4.1) | as P2a | **No** | Specs frozen in one cycle share symbols, days and events and are evaluated on one window; independence is unlikely and positive/local dependence for these statistics is **NOT PROVEN**. The harmonic-corrected LOND variant is conservative. |
| P3 | Non-adaptive single batch: freeze one family, test once on one window with Holm (T-FWER) or a Benjamini–Hochberg-type rule (T-FDR, with its own dependence conditions) | T-FWER or T-FDR | S7 uses discovery-window information only; no confirmatory result feeds later selection | Confirmatory channel disabled | No | Simplest valid argument; no confirmatory feedback; one large family reduces power. Fits scarce fresh data. |
| P4 | E-value / e-process based sequential or online procedures (e-BH, e-LOND, test supermartingales) | FWER or FDR, depending on the construction | a valid e-value or e-process for each hypothesis: nonnegative with expectation at most 1 (or bounded by a test supermartingale) under every distribution in the stated null, with respect to a stated filtration; validity holds only relative to that filtration and null model | Only as covered by the specific theorem (e.g. the cited e-LOND theorem does **not** assume adaptively or adversarially chosen hypotheses) | **Not established.** Optional-stopping validity of a single e-process does not by itself license reusing the same observations for adaptively selected new hypotheses | Needs a constructed e-process for the block-bootstrap statistic; none exists in the repository (**NOT PROVEN** that one can be built); any reuse design needs its own proof covering the selection rule, dependence among e-values or e-processes, the filtration, and repeated looks. No such design is selected, implemented or implied. Not proposed. |

INFERENCE on the evidence: the repository and the literature checked here do not decide between P1, P2a, P2b and P3. The choice follows from the Owner's answers on (a) which statement a "confirmed" label may make (§4.1), (b) how much fresh confirmation data will exist (§4.5), (c) whether confirmatory feedback is wanted, and (d) whether the dependence conditions behind P2b could be justified. **Method selection is OWNER-RESERVED.** P0 is excluded as insufficient.

#### 4.4.1 What the cited results say (LITERATURE; see §12)

Theorem numbers refer to the retrieved arXiv text and may differ in journal versions. Only the guarantees and assumptions stated by the papers are listed; none is extended.

| Procedure (source) | mFDR guarantee and its assumption | FDR guarantee and its assumption |
|---|---|---|
| Alpha-investing (Foster–Stine, as described by [JM18]) | mFDR controlled when wealth stays nonnegative, initial wealth is at most αη and the rejection probability is bounded by the level | no general FDR guarantee stated [JM18]; covered as a special case of SAFFRON under the [F21] conditions |
| LOND [JM18 Thm 2.1, Cor 2.2, Thm 2.7] | FDR and mFDR ≤ α if, conditional on the past discovery count, the chance of rejecting a true null is at most the current level; independent p-values satisfy this | same condition; with harmonic-corrected levels, FDR control for any dependence among the p-values |
| LORD [JM18 Thm 2.4, Cor 2.5] | mFDR₁(n) ≤ α under a conditional bound given the last discovery index; independent p-values satisfy it | FDR ≤ α at each discovery time under the same condition |
| LORD++ [RYWJ17 Thm 2] | mFDR ≤ α for all T if each p-value is super-uniform conditional on past discoveries; no independence or monotonicity | FDR ≤ α for all T needs independent p-values and monotone levels; no FDR guarantee under general dependence is proved |
| SAFFRON [RZWJ18 Thm 1] | mFDR(t) ≤ α for all t under conditional super-uniformity given past rejection and candidacy indicators (predictable λ); usable with dependent p-values that are conditionally super-uniform | needs, in addition, null p-values independent of each other and of the non-nulls, and monotone α_t, λ_t |
| ADDIS [TR19 Thm 1, 2] | mFDR(t) ≤ α for all t under uniformly conservative nulls (conditional form), with τ_j > λ_j ≥ α_j; mFDR at stopping times with finite expectation under a margin condition | FDR(t) ≤ α needs independence of nulls from each other and non-nulls, plus monotone level functions; no FDR claim under general dependence |
| LORD and SAFFRON under positive, local dependence [F21 Thm 3] | not the subject | FDR(t) ≤ α for each fixed t under conditional super-uniformity, conditional PRDS and relaxed monotonicity; "local" means each p-value is independent of the information used to set its own threshold (e.g. thresholds depend only on earlier batches); not a bound on sup over t; the paper notes conditional super-uniformity is nontrivial to verify when the joint law is unknown |

#### 4.4.2 Assumption classes are not interchangeable (LITERATURE and definition)

- **Independence:** null p-values independent of each other and of non-null p-values. Strongest of the four; some FDR results need it plus monotone level functions.
- **Conditional super-uniformity (CS):** each true-null p-value satisfies P(P_t ≤ u | past) ≤ u, where "past" is a specified filtration (past rejections, candidacy indicators, or the full history). It is a statement about validity *given the past*, not an independence statement; it is the base condition for the cited mFDR results and is still required by [F21]. Marginal super-uniformity implies it under independence, not in general [RZWJ18].
- **Positive / local dependence ([F21]):** CS plus conditional positive regression dependence on a subset (PRDS) plus relaxed monotonicity of the rejection count, with p-values independent of the information that sets their own threshold. Yields FDR, not an FWER or arbitrary-dependence statement.
- **Arbitrary dependence:** no assumption on the joint law of p-values. Holm's FWER control is stated for it [H79]; one harmonic-corrected LOND variant is stated for it [JM18 Thm 2.7]; the e-BH and e-LOND FDR theorems state it for *e-values* [RGVS23, XR24], not for p-values.

#### 4.4.3 Mapping to this workflow (INFERENCE; **NOT PROVEN**)

- The adaptivity in S7 is covered only if the filtration used in the validity argument contains everything that influenced the choice and parameters of the next cycle's specs (earlier outcomes, S7's rule) and each new p-value is valid conditionally on it. Fresh confirmation data per cycle (I-1) is the mechanism proposed to make that plausible; **no proof** is supplied here.
- Specs frozen in one cycle are evaluated on one window and share symbols, days and events. Whether their p-values are independent, PRDS, or merely conditionally super-uniform given each other is **NOT PROVEN**; this is why P2b is marked as needing a dependence justification and why P1 (which needs no dependence assumption among p-values within a cycle) is the only procedure whose within-cycle structure is covered by a stated arbitrary-dependence result.
- The cited online procedures are stated for a sequence of tests; handling of several specs per cycle (batches) must follow the specific result chosen. Not worked out here.
- The existing bootstrap p-value's conditional super-uniformity is not established (§0.1.2), so none of the above is currently supported for it.

### 4.5 Confirmation-window rules (PROPOSAL; they follow from the validity conditions of P1/P2/P3)

- **I-1 No reuse.** A confirmation window (a declared set of symbol-days, identified by a window id) supports at most one cycle's confirmatory decisions. Re-reading the same data for a *new* confirmatory decision, or reusing it across cycles whose later specs were chosen after seeing earlier outcomes on it, breaks conditional validity (the later p-value is computed on data that already influenced the choice of test).
- **I-2 No peeking.** No outcome-bearing statistic (forward returns, event−placebo differences) on a confirmation window may exist before S3 completes. Counts-only sufficiency is evaluated *inside* the single run, before the statistic, by a rule declared in the spec.
- **I-3 One decision per spec.** After a run computes an outcome statistic, the spec is terminal. A retry is permitted only for an infrastructure failure that produced and emitted no statistic (INFERENCE: this cannot be proven by code alone; it is a recorded policy plus an attempt log).
- **I-4 Audit replay is not a new decision.** Re-executing an identical frozen spec with identical code to verify the same terminal outcome is allowed, recorded as `AUDIT_REPLAY`, and cannot change the outcome. (It is still a read of the window and, for guarded months, needs the registration to cover it.)
- **I-5 Embargo.** A gap of at least the longest forward horizon (and the exit purge already used in EXP-0002) between D_k outcomes and W_k outcomes; trailing-history inputs of features may overlap earlier data but must be declared in the spec.
- **I-6 Consumption before read.** The window id is recorded as consumed before the first confirmation read of its cycle.
- **Supply (FACT/INFERENCE).** FACT: the loader reads monthly kline files from the data root; no in-repository transfer from collector output to that root was found (V3-TERRITORY-010) — new months arrive by an external/manual step. INFERENCE: the number of valid confirmatory cycles is therefore bounded by externally supplied fresh data, not by compute. FACT: guarded months start at `2026-08`; whether any of them was already opened by earlier work is **NOT VERIFIED** (the access log is not in the repository and no protocol passes a hypothesis id). Existing guarded months may therefore not be "fresh" for this purpose. UNRESOLVED.
- **Reuse:** no reuse design is selected or implied. Optional-stopping validity of an e-process (P4) does not by itself make it valid to reuse the same observations for newly selected hypotheses; any reuse design would need its own proof covering the selection rule, dependence, the filtration and repeated looks [RGVS23, XR24 as retrieved]. A design that splits one window into disjoint parts consumed once each is a conceivable alternative; not proposed.


### 4.6 Adaptive S7 (PROPOSAL)

- **Exploratory channel:** S7 may use any discovery-window statistic (S1/S2 data) freely to choose what to scan next. This is not confirmatory and carries no error guarantee.
- **Confirmatory channel:** S7 may use terminal outcomes (S6) of earlier cycles only through a rule declared before the program starts, e.g. which grammar region receives the next cycle's spec allotment. Under P1/P2 that is allowed because each later cycle's confirmation data are fresh (I-1) and its levels are fixed before it runs. The rule may not change α_k, the family definition, the windows, or any approval state.
- Cells and specs with negative outcomes are never removed from the grammar; they are deprioritised by the declared rule at most.


### 4.7 Stopping rules (PROPOSAL; parameters OWNER-RESERVED)

Confirmatory cycles stop when any holds: (a) the declared K_max or alpha budget is exhausted (P1) or the online procedure's budget rule forbids further tests (P2); (b) no unconsumed confirmation window remains; (c) the null-calibration harness (§8 A-6) fails or is not current; (d) an Owner stop. Discovery-only (exploratory) activity may continue after (a)–(b). Under P1 a confirmed finding does not by itself require stopping.


### 4.8 Formal validity versus empirical diagnostics

- **Formal guarantees** (§4.4) are conditional statements: *if* every true-null p-value (or e-value) is valid in the stated sense, *then* the stated error rate is controlled. Nothing in this proposal establishes that premise for the market data.
- **Simulation (A-6, A-7 in §8) is diagnostic only.** A finite Monte Carlo experiment under chosen synthetic generators can reveal gross miscalibration or a design flaw, and can show that a particular mechanism (for example confirmation-window reuse) inflates error in the simulated setting. It cannot prove conditional super-uniformity under the unknown real-market null and cannot establish a formal FWER, FDR or mFDR guarantee for the real system. A simulation that passes is necessary-at-most evidence, not proof; a simulation that **fails calibration is a stop condition** (§4.7 c).
- **No null generator is specified or claimed valid here.** The existing `null` mode (FACT, §0.1.1) randomises outcome signs after events and placebos were built from real data; it keeps magnitudes, volatility clustering and the selected event set, and therefore tests one narrow null ("outcome sign is independent of the event rule's sign"). It is **not** represented as a proven null data-generating process for the real market, for the S1–S3 selection process, or for the dependence among specs and cycles. Any generator used for A-6/A-7 must be specified and justified in a separate step, with its limits stated; none is chosen or invented here.
- A justified validity argument for the actual statistic (for example a proof or a documented, assumption-stated result for the block bootstrap used, or a different test with a known guarantee) is a **precondition** of any claim that a "confirmed" record carries a formal error guarantee. Until then the honest label for a confirmation is "statistical result under an unvalidated p-value", not "error-controlled".

## 5. Lineage and record model (F-02, revised in R2)

### 5.1 Two kinds of identifier (PROPOSAL)

- **Sequence / event identifiers** are *assigned*, unique and ordered; they are not derived from content and never change: `cycle_id` (monotonic), `attempt_no` (per spec, sequential), and a record order index. They say *when* something happened in the lineage.
- **Content fingerprints** are *computed* (sha256 of a canonical serialisation) and are recomputable from stored inputs; the same content gives the same fingerprint, different content a different one: `cycle_fp`, `cell_fp`, `spec_fp`, `attempt_fp`, and the input fingerprints below.

| Entity | Sequence identifier | Content fingerprint (what it commits to) | Parent |
|---|---|---|---|
| Cycle | `cycle_id` | `cycle_fp` = fingerprint of the S0 plan: grammar sha256; territory manifest sha256; **discovery input identity** (§5.2); **discovery producer identity**; **loader/contract identity** (§5.2); window definitions (D_k, W_k); α_k; procedure id and parameters | — |
| Candidate (scanned cell) | record order index | `cell_fp` = sha256(grammar sha256, coordinates, `discovery_input_fp`, `producer_fp`, `contract_fp`, territory sha256) | cycle (via `cycle_id`) |
| Spec | freeze order index | `spec_fp` = sha256(canonical spec JSON); the spec contains `cell_fp`, W_k definition, statistic, sufficiency rule, m_k and level rule | exactly one cell |
| Attempt | `attempt_no` (per spec) | `attempt_fp` = fingerprint of the confirmatory run header: code sha256, confirmatory input hashes, territory sha256, seed, window | exactly one spec |
| Terminal outcome | record order index | one per `spec_fp`; fingerprint optional over its content fields | the deciding attempt |

The earlier statement "all identifiers are content-derived" (Draft 0.2 §5.1) was wrong: `cycle_id` and `attempt_no` are sequences. A **window label** (e.g. a month range or a window id) is a name, not an identity: it can never stand in for input bytes.

### 5.1.1 What changes create a new fingerprint or identity (PROPOSAL)

| Change | Fingerprints that change | Consequence in the lineage |
|---|---|---|
| Any byte of any discovery input artifact | `discovery_input_fp` → `cycle_fp` → every `cell_fp` of that cycle | earlier cells, specs and outcomes stay as recorded and keep pointing at the old fingerprints; new scans create new cells and a new `cycle_id` |
| Producer/scan/feature code (any byte, or a different commit) | `producer_fp` → `cycle_fp`, `cell_fp` | same; semantic equivalence is never assumed from a code change |
| Loader, data contract, territory manifest or contract CSV | `contract_fp` → `cycle_fp`, `cell_fp` | same |
| Grammar file | grammar sha256 → `cycle_fp`, `cell_fp` | same |
| Spec content (including its window or level rule) | `spec_fp` | a changed spec is a **new spec**: new family member counted in the multiplicity budget; the old spec keeps its terminal outcome |
| Confirmatory code or input hashes | `attempt_fp` | allowed only as a new `attempt_no` under I-3 (infrastructure failure with no statistic emitted); otherwise it is an I-3 violation, not a retry |
| Re-running identical inputs and code | none | identical fingerprints, but a **new** sequence identifier (new `cycle_id` or `attempt_no` or an `AUDIT_REPLAY` marker); duplicates of a `cell_fp` are flagged by a check, not silently merged |

Append-only: records are never edited or deleted. A later fact (a new attempt, an outcome, a replay, a correction) is a new record that references earlier ones by fingerprint and sequence identifier; earlier attempts remain in the lineage even when a later attempt decides the outcome.

### 5.2 Discovery-side provenance (PROPOSAL; keeps discovery and confirmation separate)

- **`discovery_input_fp`.** FACT: the loader reads the monthly zip files without verifying them against any published checksum (`loader.load` uses `hashlib` only for the hypothesis-file check and the caller-script hash in the access-log record), and `.sha256` sidecars are read by no code (CAPABILITY-001). A label such as the `data_version` string in `protocols/EXP_0001_protocol.md` or `protocols/EXP_0002_H1_protocol.md` names a data version in prose; it is not a hash. PROPOSAL: the discovery run records, for every artifact it reads, the sha256 of the bytes it actually consumed (hashing at read time, so that the hashed bytes are the used bytes), the file's relative name inside the data root, and the time range used; `discovery_input_fp` is the fingerprint of the sorted list of these entries (a manifest). The manifest itself is part of the cycle lineage and must be retrievable; where it is stored is part of the OWNER-RESERVED persistence decision. An externally verifiable immutable data-version identifier could replace read-time hashing only if it demonstrably commits to the bytes; none is present in the inspected source (UNRESOLVED). Hashing cost and feasibility were not measured.
- **`producer_fp`.** The git commit of the producing code, the sha256 of the scan script and of the feature/placebo function files, and recorded library versions. FACT (partial precedent): the loader's access log already records `script_sha256` of the calling script; `.runinfo` files do not carry input hashes (CAPABILITY-001).
- **`contract_fp`.** sha256 of `data_contract/loader.py` (and its git commit), the territory manifest sha256 (FACT: `PINNED_SYMBOLS_SHA256` is pinned in `data_contract/observation_territory.py`), and the sha256 of any contract table the producer reads (FACT: `exp0002_events.py` reads `data_contract/vision_symbol_month_contract_v1_1_20261206.csv`).
- **Separation.** Discovery provenance lives on CYCLE and CELL. Confirmatory provenance lives on ATTEMPT. A SPEC points to its CELL; an ATTEMPT never rewrites or adds to the discovery provenance, and the discovery and confirmation input manifests must be disjoint at the declared window granularity (check C9).

### 5.3 One model or linked stores? (OWNER-RESERVED)

INFERENCE: one append-only, typed record stream can carry all five entities, because each is an immutable fact with a parent reference; state is the replay of the stream. This avoids parallel sources of truth. Alternatives:
- **L1 — single append-only stream** of typed records (`CYCLE`, `CELL`, `SPEC`, `ATTEMPT`, `OUTCOME`, plus the budget and window facts as record types).
- **L2 — linked per-entity files** joined by identifier. More than one store.
- **L3 — no new store:** conventions over per-cycle result files, as today. Cannot enforce the checks below.

Whether any option sits in an existing mechanism (for example the Phase 1B ledger library, which has no non-test importer and is designed around launch authorization) is **NOT PROVEN** suitable. Tracked or untracked is also **OWNER-RESERVED**. No choice and no new registry or ledger is made or implied here.

### 5.4 Minimum fields (PROPOSAL)

- **CYCLE:** `cycle_id`, `cycle_fp`, grammar sha256, territory sha256, `discovery_input_fp` and the retrievable manifest, `producer_fp` components, `contract_fp` components, recorded library versions, D_k and W_k definitions, α_k, procedure id and parameters hash.
- **CELL:** `cell_fp`, `cycle_id`, coordinates, counts (eligible units, events, placebos), discovery statistic(s), promotion rule id and the values it used, `disposition` ∈ {PROMOTED, NOT_PROMOTED}.
- **SPEC:** `spec_fp`, `cell_fp`, `cycle_id`, population/event/placebo/horizon/statistic definitions, sufficiency rule, W_k, m_k, per-test level rule, freeze order index.
- **ATTEMPT:** `spec_fp`, `attempt_no`, `attempt_fp` and run header, confirmatory input manifest, status ∈ {STARTED, FINISHED, FAILED}, sufficiency verdict, `statistic_computed` flag, reason code on failure.
- **OUTCOME:** `spec_fp`, deciding `attempt_no`, `status` ∈ {CONFIRMED_STATISTICAL, NOT_CONFIRMED, INSUFFICIENT_DATA, CONTROL_FAILED, RUN_FAILED}, raw p-values, adjusted result under the declared procedure, effect estimate and interval, family position and m_k, the budget used. "CONFIRMED_STATISTICAL" carries the qualification of §4.8.
- Alpha allocation and window consumption are facts the checks need; whether they are record types of the same stream or live elsewhere is part of the same OWNER-RESERVED decision.
- No field carries PF, ROI, costs, positions or balances.

### 5.5 Conservation and lineage checks (PROPOSAL; to be computed by independent code on replay)

- **C1** every CELL has exactly one disposition; `cells = promoted + not_promoted`.
- **C2** every PROMOTED cell has exactly one SPEC; every SPEC has exactly one parent CELL that is PROMOTED.
- **C3** every SPEC in a closed cycle has exactly one OUTCOME; a closed cycle with a SPEC lacking an OUTCOME is a violation.
- **C4** `specs = Σ outcomes by status`; each OUTCOME has a deciding ATTEMPT of the same spec.
- **C5** budget: Σ levels of the tests of cycle k ≤ α_k; Σ_k α_k ≤ α (or the declared rule of the chosen procedure); allocation recorded before the first ATTEMPT of that cycle.
- **C6** each window id is consumed by at most one cycle; its consumption record precedes its first ATTEMPT.
- **C7** ordering: CELL < SPEC freeze < ATTEMPT < OUTCOME in the sequence order of each lineage; no OUTCOME-bearing statistic precedes the SPEC freeze.
- **C8a** every content fingerprint recomputes from its stored inputs; **C8b** sequence identifiers are unique and strictly increasing within their scope (no reuse, no reordering).
- **C9** the discovery input manifest and the confirmatory input manifest are disjoint at the declared window granularity, with the declared embargo respected.
- **C10** a sample of CELL discovery statistics recomputed by independent code from the manifest-identified bytes matches the stored values.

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
| Null model | the existing `null` mode (sign-randomised outcomes) is one narrow diagnostic; it is **not** a proven null data-generating process; **no other null generator is specified or claimed valid here** | §0.1.1, §4.8 |
| Positive control | planted effect through the same pipeline (existing `plant` mode: +5 bps on events) | FACT |
| p-value validity | a justified validity argument is the precondition of any formal guarantee; calibration simulations are empirical diagnostics only and cannot replace it | §0.1.2, §4.8, §8 A-6 |
| Sufficiency | counts-only verdict inside the single confirmatory run, by a rule fixed in the spec; failing specs are recorded and stay in the family | FACT for the idiom (`exp0002_power_table.py`), rest proposal |
| Independent check | sampled re-derivation by separate code, coverage stated (EXP-0002's check covers returns, gap, sign, coin volume at the entry slot, trade count at the signal slot and beta, not thresholds, eligibility, cooldown, purge or counts) | FACT |
| Provenance | discovery manifest and producer/contract fingerprints (§5.2); confirmatory run header; lineage checks C1–C10 | proposal (G5) |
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

**Acceptance criteria for the first vertical slice (thresholds are placeholders, OWNER-RESERVED; A-6 and A-7 are diagnostics, not validity proofs):**
- **A-1 Autonomy.** One command yields ≥ N specs with no per-spec human-authored content; the grammar file shows no per-spec edits.
- **A-2 Conservation/lineage.** C1–C10 hold on replay, computed by code independent of the writer, on synthetic data including injected omissions, reordered or reused sequence identifiers, and altered input or code bytes that the checker must detect.
- **A-3 Negative retention.** Every non-promoted cell and every non-confirmed, insufficient, control-failed or failed spec is present and queryable.
- **A-4 Traceability and repeatability.** Every OUTCOME traces to its SPEC, CELL and CYCLE and to discovery and confirmatory input manifests, producer, contract and territory fingerprints, seed and windows; a random sample re-derived by independent code matches; re-running identical inputs reproduces the records (timestamps and sequence identifiers excluded).
- **A-5 Alpha accounting.** The budget actually spent per cycle and in total is recorded before the first attempt and never exceeds the declared allocation.
- **A-6 p-value calibration — empirical diagnostic only.** Using a null generator that has been specified and justified in a separate step (none is chosen here), the rejection frequency of each test at its allocated level is reported with a Monte Carlo interval and compared with a declared tolerance. This can detect gross miscalibration; it cannot prove conditional super-uniformity under the real-market null (§4.8). A failed calibration is a stop condition (§4.7 c); a pass is not proof and does not by itself license any formal-guarantee wording.
- **A-7 Sequence-level stress test — empirical diagnostic only.** A synthetic program of K cycles on generated noise (generator as for A-6), with fresh confirmation windows per cycle and an adaptive S7 that reacts to previous outcomes, run over R repetitions with fixed seeds: the observed frequency of at least one false confirmation (P1), or the observed false-confirmation measure matching the chosen target (P2a: ratio of expectations; P2b: expectation of the proportion), is reported against the nominal level. **Negative control:** the same program with confirmation-window reuse is run to show whether the simulated mechanism inflates error; this illustrates why I-1 exists and is not a proof of anything beyond the simulated setting. Neither result establishes a formal guarantee for the real system.
- **A-12 Discovery binding.** Changing one byte of a discovery input, of the scan code, of the loader/contract identity or of the grammar changes `cycle_fp` and every affected `cell_fp`, and the checker reports the mismatch; a window label change without input change does not substitute for an input fingerprint. (A deterministic logic test of the lineage, not a statistical claim.)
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
2. Inferential target (T-FWER / T-FDR / T-mFDR / other — three distinct criteria) and procedure (P1 / P2a / P2b / P3; P4 not selected, and no reuse design), α or q, the schedule, K_max or the budget rule, stopping parameters, whether tests with no valid p-value are entered as p = 1, and which p-value validity argument is acceptable.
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
- Whether any p-value used here is conditionally super-uniform given the filtration that includes S7's choices; whether within-cycle p-values satisfy independence, conditional PRDS or only conditional super-uniformity (§4.4.3).
- Whether an e-process can be constructed for the block-bootstrap statistic; no design permitting data reuse is known.
- Feasibility and cost of read-time hashing of all discovery inputs (not measured); whether an externally verifiable immutable data-version identifier can exist.
- The literature statements were read as retrieval-tool summaries of theorem statements, not as full proofs; theorem numbering may differ in journal versions.

## 12. References (LITERATURE consulted for R2; see the R2 report for what was and was not read)

- [H79] S. Holm, "A simple sequentially rejective multiple test procedure", Scandinavian Journal of Statistics 6(2), 65–70 (1979). Strong FWER control under arbitrary dependence read via a secondary description (encyclopedia page), not the original.
- [FS08] D. Foster and R. Stine, "α-investing: a procedure for sequential control of expected false discoveries", J. R. Stat. Soc. B 70(2) (2008). Not read directly; its mFDR guarantee is taken from the description in [JM18].
- [JM18] A. Javanmard and A. Montanari, online FDR control (LOND, LORD), arXiv:1502.06197 (the journal version is titled "Online rules for control of false discovery rate and false discovery exceedance"); Theorems 2.1, 2.4, 2.7 and Corollaries 2.2, 2.5, and §6.1.2 as numbered in the retrieved arXiv text.
- [RYWJ17] A. Ramdas, F. Yang, M. Wainwright, M. Jordan, "Online control of the false discovery rate with decaying memory" (LORD++), arXiv:1710.00499, Theorems 1 and 2.
- [RZWJ18] A. Ramdas, T. Zrnic, M. Wainwright, M. Jordan, "SAFFRON: an adaptive algorithm for online control of the false discovery rate", ICML 2018 (PMLR 80), arXiv:1802.09098, Theorem 1 and Proposition 1.
- [TR19] J. Tian and A. Ramdas, "ADDIS: an adaptive discarding algorithm for online FDR control with conservative nulls", arXiv:1905.11465, Theorems 1 and 2.
- [F21] Fisher, "Online false discovery rate control for LORD and SAFFRON under positive, local dependence", arXiv:2110.08161, Theorem 3 and Condition 1–2.
- [RGVS23] A. Ramdas, P. Grünwald, V. Vovk, G. Shafer, "Game-theoretic statistics and safe anytime-valid inference", Statistical Science (2023), arXiv:2210.01948 (sections 2.1–2.10, 6.2 as retrieved; the first 100000 characters of the text only).
- [XR24] Z. Xu and A. Ramdas, "Online multiple testing with e-values", arXiv:2311.06412 (e-LOND, Theorem 1, Appendix A.2).
- Pointer from the independent review, **not read in this task:** "Fixed-b subsampling and the block bootstrap: improved confidence sets based on p-value calibration", J. R. Stat. Soc. B 75(1), 161 (volume and page from the reviewer's link); online review "Online multiple hypothesis testing" (PMC7615519).
