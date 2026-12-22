# Pi Shadow V3 — Autonomous Research Workflow, Draft 0.9

**Status: PROPOSED — NOT APPROVED. Non-binding.** Task: V3-RESEARCH-ARCH-001-R9. This revision is append-only: [Draft 0.1](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_01.md), [Draft 0.2](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_02.md), [Draft 0.3](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_03.md), [Draft 0.4](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_04.md), [Draft 0.5](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_05.md) and [Draft 0.6](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_06.md) and [Draft 0.7](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_07.md) and [Draft 0.8](V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_08.md) are unchanged. Nothing here is an Owner decision, an accepted architecture, an inferential target or policy, an alpha or q value, a persistence choice, an access-control decision, a window plan, or an implementation authorization. Evidence and verification of this revision are in [the R9 report](../handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R9-REPORT.md); the content it corrects is described in [the R8 report](../handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R8-REPORT.md) and its [independent review](../reviews/V3-RESEARCH-ARCH-001-R8-INDEPENDENT-REVIEW.md); the earlier p-value review is [the R7 report](../handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R7-REPORT.md).

Source ref inspected: branch `task/V3-RESEARCH-ARCH-001-R9-draft09-wording-corrections`, execution HEAD `bf50114311f0b6b8b27410037dfa4e0869e52476`; task base R8 independent review commit `00e1e953a23d74161196787688913021ac81204c`; R8 completion commit `f2c17330d782640f919d925bd90f081abe6610a1` (Draft 0.8). **No external retrieval was made for this revision; no code, script, simulation or test was run; no market data, event table or binary archive was opened.** Labels as in Draft 0.8. Everything not listed in §0.A is carried forward from Draft 0.8 unchanged, including the evidence classifications and the NOT PROVEN / NOT VERIFIED status.

## 0. Changes

### 0.A Changes from Draft 0.8 (this revision, task R9)

Two bounded wording corrections requested by the independent R8 review (`reviews/V3-RESEARCH-ARCH-001-R8-INDEPENDENT-REVIEW.md`, PASS WITH LIMITATIONS). Both are in the §4.9.4 evidence map; no evidence classification (PS in both rows), status or decision changes.

| Draft 0.8 | Draft 0.9 | Review item |
|---|---|---|
| §4.9.4 row N5 called the plus-one convention "the exact-test form" | now describes it as a plus-one Monte Carlo adjustment that keeps the reported p-value above zero (smallest value 1/(B+1)), and states that the adjustment alone does not establish finite-sample exactness or validity for N; N4 and the theoretical claims stay NOT VERIFIED | R8-R01 |
| §4.9.4 row N6 said the a1/a2 shifted series had nonzero mean `D` "so `H0_N` did not hold there" | now says the recorded shifted-series means were materially displaced from zero and the constructions failed their pre-registered checks, so these runs do not provide calibration evidence for N under `H0_N`; no claim about a population expectation; a1/a2 failure records and the a3 distinction are kept | R8-R02 |

Draft 0.8's text is otherwise preserved. §4.9.5 (unchanged) still says the a1/a2 shifted series had "nonzero mean `D`"; read it as the recorded averages of the shifted `D` values, not as a statement about a population expectation (the same qualification as row N6). DL-030 is unchanged; no p-value object is selected; no formal T-FWER guarantee is established; no Owner-reserved choice is made.

### 0.B Changes from Draft 0.7 (task R8, retained from Draft 0.8)

| Draft 0.7 | Draft 0.8 | Review item |
|---|---|---|
| §0.1 items 1–2 and §11 said no calibration result is recorded and no time-shifted null exists | corrected with visible markers (the original wording is kept so the error stays traceable): the repository records a1/a2/a3 shift-based calibration diagnostics for EXP-0002; none of them establishes validity of any p-value for P1 | R7-R02 |
| the p-value was treated as one object ("the block-bootstrap p-value") | new §4.9 defines two separate objects: **N** (nominal moving-block bootstrap, on two statistic variants) and **C** (shift-calibrated `p_cal`, stratified statistic), with separate formal nulls, constructions, resolutions and non-claims; no common null is assumed | R7-R01 |
| validity assumptions not itemised | §4.9.4: marginal and conditional-given-P1-history assumptions per object, each mapped to DIRECTLY SUPPORTED / CONTRADICTED / PARTIALLY SUPPORTED (DIAGNOSTIC ONLY) / NOT VERIFIED (NO EVIDENCE) | task B, C |
| none | §4.9.5: a1/a2/a3 records characterised accurately; shift/randomisation validity kept apart from the binomial interpretation of rejection counts and from marginal-versus-conditional validity | R7-R04 |
| none | §4.9.6: primary-source requirements; **no retrieval made**; the source-access decision is OWNER-RESERVED | task D |
| §4.4 shows P1 among four alternatives with no selection | status marker: DL-030 selected P1 as the *direction*; no p-value object is selected for P1 and no T-FWER guarantee is established (§4.9.7) | DL-030 |
| R7 report F2 wording ("at most one … can be valid") | superseded here per the R7 review (R7-R01): numerical disagreement between two constructions does not imply one is invalid; both could be valid with different conservativeness; the open issue is the formal null and assumptions of each | R7-R01 |
| §10 | items 12–14 added (p-value object, source access, window/history conditioning of the object); §10 item 2 annotated | task E |

Owner-reserved choices (p-value object, α, α_k, K_max, stopping, windows, S7 class, number of shifts, persistence, access, territory, source access, acceptance of the retrieval deviation, DL-029 reconciliation) remain open. No p-value is selected. This draft does not approve any implementation.

### 0.C Changes from Draft 0.6 (task R6, retained from Draft 0.7)

| Draft 0.6 | Draft 0.7 | Review item / task item |
|---|---|---|
| purpose framed as one loop ending at S6, with strategies only a non-goal | new §1A: the research engine is the primary product; strategies and bots are downstream consumers of scientifically validated knowledge after the separate economic-evaluation stage and are not the research objective and must not narrow what is investigated; the separation scientific → economic → strategy/bot → Human Approval is preserved | task §1 |
| no statement of adaptivity | new §1A.2: capacity to detect and respond to material change (illustrative, not a closed list) | task §2 |
| grammar-bounded discovery noted as one alternative in §9 | new §1A.3: the bounded countable grammar is a first-slice boundary for reproducibility and inferential control, not a permanent ceiling; extension is evidence-led and never silently changes the active family; open-ended discovery stays NOT PROVEN | task §3 |
| territory rule stated in §7 only | new §1A.4: candidate markets may be identified or proposed from permitted non-observation material; discovery of a candidate is not permission to read data or add an observation symbol; DL-018 and DL-021 preserved unchanged | task §4 |
| none | new §1A.5: a conceptual, traceable self-improvement loop reusing existing records and fingerprints; no new ledger, registry, persistence or scheduler | task §5 |
| none | new §1A.6: constraint classes (accepted invariants / current bounded-slice choices / Owner-reserved or unresolved) | task §6 |
| none | new §1A.7: anti-circularity and authority limits | task §7 |
| all caveats | all Draft 0.6 caveats carried forward unchanged (§1A.8, §4, §10, §11, §13) | task §8 |
| opening paragraph labelled the R5 report link "the R3 report" | corrected: the opening paragraph names the R6 report and the R5 report correctly | R5-F01 |
| §9, §10, §11, §8 | §9 bullet clarified; §10 items 9–11 and §11 items added; §8 A-14 added (documentary/logic criterion) | task §3–§7 |

Owner-reserved choices (target, procedure, alpha/q, S7 policy, windows and alignment, persistence, access control, territory membership and expansion, scheduler, budget, acceptance of the retrieval deviation, DL-029 reconciliation) remain open. No procedure is selected. This draft does not approve any implementation.

### 0.D Changes from Draft 0.5 (task R5, retained from Draft 0.6)

| Draft 0.5 | Draft 0.6 | Review item |
|---|---|---|
| §4.4.4 LORD row labelled S7-a RECORDED-DISCUSSED "as for LOND", while the same row says the R2 review's JM18 description is not specific to LORD and LORD's selection scope is NOT VERIFIED | LORD S7-a is **NOT VERIFIED**; the explanation (paper-level description, not specific to LORD) is kept; nothing is inferred from the LOND row or the paper-level discussion | R4-F01 |
| LOND's RECORDED-DISCUSSED label could be read as method support | LOND's label is explicitly a record that the R2 review describes a paper-level discussion of hypotheses selected from previous decisions; it is not a verified theorem scope and grants no permission | R4-F01 |
| consequence text and §4.6 grouped "LOND and LORD" | consequence text and §4.6 name LOND only as having a recorded discussion; LORD is grouped with the NOT VERIFIED methods; no online method receives permission by default; S7-b stays NOT PROVEN for all online methods; P1's S7-b premise stays NOT PROVEN; P3 has no confirmatory feedback; the S7 policy stays OWNER-RESERVED | R4-F01 |
| §11 listed the LOND/LORD discussion as one open item | §11 lists them separately | R4-F01 |

Owner-reserved choices (target, procedure, alpha/q, S7 policy, windows and alignment, persistence, access control, scheduler, budget, acceptance of the retrieval deviation, DL-029 reconciliation) remain open. No procedure is selected.

### 0.E Changes from Draft 0.4 (task R4, retained from Draft 0.5)

| Draft 0.4 | Draft 0.5 | Review item |
|---|---|---|
| §4.4.4 consequence granted S7-a to "an online family (P2a/P2b)" generally, although the table marks the ADDIS indicator set and the harmonic-corrected LOND selection scope NOT VERIFIED | §4.4.4: the S7-a column is made method-specific using only what the recorded material states; S7-a is *recorded as discussed* for LOND and LORD only (JM18, as reported by the R2 review, and not a verified theorem scope) [superseded for LORD by §0.A of Draft 0.6: LORD is NOT VERIFIED]; LORD++, SAFFRON, ADDIS, Fisher conditions and harmonic-corrected LOND are **NOT VERIFIED** and therefore not permitted by implication; P2a and P2b are not one uniform class | R3-03 |
| §4.6 allowed use of prior terminal outcomes under "P1/P2" because confirmation data are fresh and levels fixed | §4.6: confirmatory feedback is stated per procedure and cannot exceed §4.4.4; fresh data are not a reason for theorem applicability; P1 keeps S7-b only under its explicit premise (NOT PROVEN); P3 has no confirmatory feedback; online methods are limited to the exact inputs recorded for the method, otherwise NOT VERIFIED / NOT PROVEN | R3-03 |
| P2a row said S7 compatibility holds "if the conditional condition holds with the filtration that includes S7's choices" | P2a row: the compatibility is restricted to the §4.4.4 per-method scope | R3-03 |
| §10 3b asked for a class (S7-a / S7-b) only | §10 3b: the S7 class is Owner-reserved and, for an online method, can be no broader than that method's recorded scope | R3-03 |

Owner-reserved choices (target, procedure, alpha/q, S7 policy, windows and window alignment, persistence, access control, scheduler, budget, acceptance of the retrieval deviation, DL-029 reconciliation) remain open. No procedure is selected.

### 0.F Changes from Draft 0.3 (task R3, retained from Draft 0.4)

| Draft 0.3 | Draft 0.4 | Review item |
|---|---|---|
| §4.4.2 defined Fisher's "local" as independence of each p-value from the information used to set its own threshold | §4.4.2: Fisher's general result is stated as conditional super-uniformity relative to a stated filtration, conditional PRDS and relaxed monotonicity; "local" is **not** defined here (its exact meaning is NOT VERIFIED without the paper); the "planning ahead" construction is a separate sufficient route to conditional super-uniformity; the fixed-time nature of the FDR statement and the adaptive-stopping limits are kept | R2-F01 |
| §4.4.3 said P1 is "the only procedure" covered by an arbitrary-dependence result | §4.4.3 and the P1/P2b rows: P1's within-cycle Holm argument (T-FWER) and the harmonic-corrected LOND route (T-FDR, sequential, conservative) are separate results with different targets and operational assumptions; "only procedure" removed | R2-F02 |
| S7 confirmatory feedback "through a declared rule", with applicability NOT PROVEN in one bullet | new §4.4.4: for each procedure family, what information the cited result lets set the threshold and what is supported for selecting or ordering the next hypothesis; threshold adaptivity is separated from hypothesis selection; S7 rules are bounded into S7-a (selection from prior rejection indicators only), S7-b (selection from full terminal outcomes) with applicability NOT PROVEN for the online families; fresh data does not replace the theorem assumptions | R2-F03 |
| C9 (disjoint manifests) vs I-5 (lookback may overlap) | §4.5 I-5, §5.2, §5.5: three overlap classes — outcome-bearing observations, declared lookback/covariate inputs, selection-influencing data — each with an allowed/prohibited rule and a checker (C9a, C9b, C9c); no-peeking, no-reuse and the embargo/purge are unchanged | R2-F04 |
| R2 network use disclosed in the R2 report only | §13: the literature-retrieval deviation is recorded as a procedural deviation whose acceptance is OWNER-RESERVED | §4 of the R2 review |

Owner-reserved choices (target, procedure, alpha/q, windows and window alignment, persistence, access control, scheduler, budget, acceptance of the retrieval deviation) remain open.

### 0.G Changes from Draft 0.2 (retained from Draft 0.3)

| Draft 0.2 | Draft 0.3 | Review item |
|---|---|---|
| T-FDR "(or the modified ratio of expectations)"; P2 "(or mFDR)" | §4.1 and §4.4: classical FDR and modified FDR (mFDR) are separate targets with separate definitions; P2 is split into P2a (mFDR) and P2b (FDR); §4.4.1 maps each named online procedure to the guarantee and assumption stated in the cited paper; §4.4.2 separates independence, conditional super-uniformity, positive/local dependence and arbitrary dependence | R1-F01a |
| P4: "Window reuse: possibly yes"; "Reuse can be allowed only by moving to P4" | §4.4 P4 and §4.5: optional-stopping validity is conditional on a valid e-value/e-process, a stated null and filtration; it does not license reuse of the same observations across adaptively chosen hypotheses; any reuse design needs its own proof; none is selected | R1-F01b |
| A-6/A-7 described as calibration evidence with an expected property | §4.8, §7, §8: simulations are empirical diagnostics only; they cannot prove conditional super-uniformity under the unknown real-market null or a formal FWER/FDR/mFDR guarantee; failed calibration is a stop condition, a pass is not proof; no null generator is specified or claimed valid | R1-F01c |
| `cell_id` bound to a window label; discovery inputs not hashed | §5.1–§5.4: cycle and cell lineage commit to discovery input artifact hashes (read-time), producer/code identity and loader/contract identity; a window label is never treated as an input identity; discovery and confirmatory provenance remain separate | R1-F02a |
| "All identifiers are content-derived" | §5.1: sequence/event identifiers (assigned, never derived) are distinguished from content fingerprints (computed); §5.1.1 states which change creates which new fingerprint or identity and how append-only lineage preserves earlier attempts | R1-F02b |
| C1–C8 | §5.5 adds C9 (discovery/confirmation input disjointness) and C10 (discovery statistic reproducibility); C8 split into fingerprint and sequence checks | R1-F02 |

Owner-reserved choices (target, procedure, alpha/q, windows, persistence, access control, scheduler, budget) remain open.

### 0.H Changes from Draft 0.1 (retained from Draft 0.2)

| Draft 0.1 | Draft 0.2 | Finding |
|---|---|---|
| §5 "multiple testing: Holm over the cycle's family plus a cumulative count" | defined the inferential claim, the confirmatory family, why per-cycle Holm plus a counter is not sufficient, bounded procedures, no-reuse/no-peeking invariants, stopping rules | F-01 |
| §3 S7 "reads S6 only" | S7 split into an exploratory channel and a confirmatory channel | F-01 |
| persistence discussed for the "Outcome Record" only | one lineage model for candidate → spec → attempt → outcome with conservation checks | F-02 |
| guarded reads listed as an Owner item | exact current interface between spec emission, registration and the guarded loader | F-03 |
| DL-029 noted | restated; see §10 | F-04 |
| §5 "null model: sign-randomised or time-shifted"; "expected false-positive rate ≈ α" | corrected against source (§0.1) | scope item 6 |

### 0.1 Corrections to Draft 0.1 after re-checking source (retained from Draft 0.2)

1. **Null mode.** FACT: `protocols/exp0002_primary.py` `null` mode replaces the outcome sign on *both* event and placebo rows with random ±1; `plant` mode does the same and adds +5 bps to event rows. There is **no time-shifted null** in source. **[CORRECTED in Draft 0.8 (R8): this holds for `exp0002_primary.py` only. The amendment scripts `protocols/exp0002_a1_run.py` and `protocols/exp0002_a3_run.py` implement shift-based nulls; see §4.9.5. The unqualified statement above was inaccurate.]** Draft 0.3 adds (§4.8) that the sign-randomised mode is not represented as a proven null data-generating process.
2. **p-value calibration.** FACT: `boot()` returns `p=(1+#{|m−o|≥|o|})/(B+1)`, where `m` are moving-block (L=5 days, B=10000) bootstrap means of the day-level difference `D=X−Z` and `o` is the observed mean. **NOT PROVEN** that it is a valid (conditionally super-uniform) p-value under the null with ≥40 days, serial dependence and heavy tails; no calibration result is recorded in the repository. **[CORRECTED in Draft 0.8 (R8): calibration diagnostics for EXP-0002 are recorded in the repository (a1, a2, a3; `protocols/results/EXP_0002_H1_a{1,2,3}_calibration*`). They are diagnostics under constructed nulls and do not establish validity (§4.9.5). The quoted statement was inaccurate; it was carried from Draft 0.2 and from the R1 report.]**
3. **Holm reuse.** FACT: `holm(ps)` takes a vector of any length; existing use is four variants in one run.
4. **Guard granularity and statefulness.** FACT: the loader guard works on whole months from `2026-08` and keeps no read counter (gap G11, §6).

## 1. Purpose and non-goals (unchanged in substance; read with §1A)

**Purpose (PROPOSAL).** One loop in which the system scans the approved territory, detects candidate phenomena by explicit rules, emits frozen machine-readable falsifiable hypotheses, checks sufficiency, applies controls, runs a repeatable confirmatory test on data not used to form the hypothesis, records every outcome with lineage, and steers later cycles — with an error-control statement over the *whole* adaptive sequence that is explicitly conditional on p-value validity (§4.8).

**Non-goals.** No economic evaluation (no PF/ROI/costs/sizing); no Strategy, Factory, Conformance, Candidate Review, Human Approval, Dry Run or Production behaviour; no automatic approval or deployment; no change to EXP-0001/EXP-0002/ABS-H2 or any existing protocol, output or evidence; no V2 component (DL-020); no collector migration (DL-027); no wiring of Phase 1A/1B; no loader/registry change; no registration; no guarded-data access; no approval of schemas, storage owner, compute budget, risk limits, access policy or production path.

## 1A. Strategic intent: research engine first, adaptive and bounded (new in Draft 0.7)

**Status of this section: PROPOSAL, non-binding.** It records, at proposal level, the Owner's clarified strategic intent of 2026-12-22 (as reproduced in the R6 task) and how the existing workflow and governance fit it. The clarification establishes strategic intent only. It does not approve this draft, an architecture, a persistence model, an access policy, an inferential procedure, a resource budget or a production workflow.

### 1A.1 The research engine is the primary product

- **PROPOSAL (purpose).** The engine's purpose is to discover, formulate, investigate, validate and accumulate reliable knowledge about markets.
- Strategies and bots are **downstream consumers** of scientifically validated knowledge, reached only after the separate economic-evaluation stage. They are a consequence of good research, not its goal. They must not determine, or artificially narrow, what the engine may investigate. Number of strategies or bots produced is not a measure of the engine's success; the more fundamental qualities are validity, reproducibility, lineage, usefulness, and the ability to learn from negative or inconclusive results.
- **ACCEPTED separation (PISHADOW_V3.md §1, PROJECT_INSTRUCTIONS.md §§4, 7):** scientific research and validation → economic evaluation → strategy/bot construction → Human Approval. Scientific evidence, economic evaluation and production decisions are different and none substitutes for another. Human Approval remains the only production gate and `approve.py` the only component authorized to approve production deployment (CLAUDE.md §3). No automatic process crosses that gate; no recommendation, research result, confidence score or bot output is Human Approval.
- This section does not change §1 non-goals: this workflow still contains no economic evaluation, Strategy, Factory, approval or production behaviour.

### 1A.2 Adaptivity across changing conditions (illustrative, not a closed taxonomy)

**PROPOSAL (capability, not implementation).** The system is intended to be able to notice, and to bring to the right decision-maker, material change in, for example:
- market regimes and observed phenomena;
- data availability, coverage, quality, semantics and producer reliability;
- useful features, feature combinations, representations and candidate families;
- research hypotheses, test designs and methods;
- relevant technologies, tools, and computational capabilities or constraints;
- the accumulated body of positive, negative, inconclusive, failed and invalidated knowledge.

This list is illustrative. It is **not** a closed taxonomy and **not** an exhaustive grammar: the intent includes the ability to discover categories of change or of phenomena not anticipated when the initial rules were written.

What adaptivity does **not** mean: the system does not change itself. It may detect, formulate, compare and recommend (§1A.5); any change to an accepted invariant or Owner-reserved matter needs the Owner's decision (§1A.6, §1A.7); a change to a current bounded-slice choice is evaluated with evidence and is not applied by the engine on its own authority. Whether the system can *reliably* detect regime change, data-quality change or method inadequacy is **NOT PROVEN**; no detector, threshold or monitoring design is proposed here, and any such design would itself be a method needing validation (§1A.7).

### 1A.3 The first-slice grammar is a boundary, not a ceiling

- **Why a bounded grammar is pragmatic first (INFERENCE from §4.2, §4.3).** A bounded, countable grammar makes the number of cells and specs finite and recordable, which is what makes the confirmatory family definable, the discovery provenance fingerprintable (§5.2, A-12) and the multiplicity statement writable. It is a practical boundary for reproducibility and inferential control in a first vertical slice.
- **It is not evidence of a permanent limit.** That the first slice is bounded is not evidence that open-ended or newly generated discovery spaces are permanently out of scope. Whether open-ended discovery is feasible, and how its error control would be stated, is **NOT PROVEN** and is not claimed as solved.
- **Non-binding capability.** The system may identify a gap in its current grammar (for example a recurring unexplained pattern in exploratory material, a coverage gap, or a family that cannot be expressed), formulate candidate extensions or alternative research methods as explicit proposals, and gather the evidence permitted to compare them (§1A.5).
- **No silent enlargement.** Discovering a candidate extension does not enlarge the active hypothesis family, the inferential family, the protocol scope or the confirmation procedure. The existing mechanism already makes this visible: the grammar sha256 is an input of `cycle_fp` and `cell_fp`, so any change to the grammar creates a new cycle identity (§5.1.1, A-12); a new element enters a confirmatory family only by being frozen in a spec under the program-level family and budget rules of §4.2 and the chosen procedure, which are OWNER-RESERVED.

### 1A.4 Territory and candidate-market discovery

- **ACCEPTED (DL-018):** observation-aware reads use `get_observation_territory()` as the sole authority and preserve `loaded_symbols ⊆ global_observation_territory`. A protocol may restrict its effective symbol set to a subset of the global manifest; no protocol-specific file, caller, directory listing or reader may add symbols outside it.
- **ACCEPTED (DL-021), not widened here:** the DL-018 constraint applies to protocol observation reads and to any data path that feeds protocol observations. Collector acquisition or archive discovery may collect or discover data beyond the current observation territory when needed for inventory, provenance work or selective collector-migration assessment, and one-off diagnostic audits may inspect broader raw data when they remain diagnostic and do not feed protocol observations. This draft does not extend either permission and does not assign them to this workflow.
- **PROPOSAL.** The system may *identify or propose* potentially relevant markets or instruments beyond the current observation territory from metadata or catalogue evidence that is already available, or from other sources the Owner has explicitly permitted for non-observation use. Which sources count as permitted is not decided here (NOT VERIFIED / OWNER-RESERVED).
- **Discovery of a candidate is not permission to read its market data or to include it in observations.** No new symbol becomes readable, eligible for a protocol, or part of the global manifest through autonomous inference. A proposal about a candidate market is information for the Owner, produced and kept through existing repository channels (reports and the proposals section of the decision log); persistence of any in-system record remains OWNER-RESERVED (§5.3).
- Any change to global observation-territory membership remains subject to the Owner's authority and the evidence and approval process of the existing decisions (DL-018, DL-019). No automatic expansion mechanism is designed, proposed or authorized here.

### 1A.5 A traceable self-improvement loop (conceptual; no new ledger, registry, persistence layer or scheduler)

| Step | Content | Anchor in what exists / constraint |
|---|---|---|
| 1 | Detect a limitation, anomaly, coverage gap, failure mode or opportunity for better research | outcomes already recorded as INSUFFICIENT_DATA / RUN_FAILED / NOT_CONFIRMED (§3 S6); CELL dispositions (§5); any detection method is itself unvalidated (§1A.2) |
| 2 | Formulate explicit alternative explanations, candidate methods or bounded extensions | stated as explicit proposals; not applied |
| 3 | Identify what evidence is permitted and sufficient to compare them | evidence classes and window rules of §4.5 (I-1 to I-6); guarded-data access stays OWNER-RESERVED (§6) |
| 4 | Evaluate alternatives without contaminating confirmatory evidence and without reusing outcomes as proof of the method that generated them | exploratory evidence stays exploratory (§4.6); a method is never confirmed on evidence its own selection used (I-1, I-5, §1A.7); synthetic checks are diagnostics only (§4.8) |
| 5 | Preserve results — including failed, negative, inconclusive and rejected alternatives — with source and lineage | the existing record and fingerprint concepts (§5.1, §5.4) and the evidence-preservation rule; **no new source of truth is created**, and where the record lives is OWNER-RESERVED (§5.3) |
| 6 | Formulate a recommendation with its uncertainty and limitations | status vocabulary of CLAUDE.md §6; a recommendation is not a decision |
| 7 | Route any Owner-reserved change for an explicit decision before it becomes active | §1A.6 class C; DL-016 reserved matters |

Negative and inconclusive alternatives are kept, not discarded (consistent with §4.6: cells and specs with negative outcomes are never removed from the grammar, only deprioritised by a declared rule). The loop is a conceptual capability description: it adds no ledger, registry, persistence layer, scheduler or implementation design, and whether and how it is run, and by whom, is not decided here.

### 1A.6 Constraint classes (so that current design choices are not mistaken for immutable principles)

**PROPOSAL (the classification itself is non-binding).** Where the class of an item is unclear it is treated as **C** (Owner-reserved) until the Owner or the governing documents say otherwise, never silently as B.

| Class | Meaning | Members (non-exhaustive) | Change path |
|---|---|---|---|
| **A. Accepted safety and governance invariants** | rules fixed by the governing documents or Owner-accepted decisions; not tuning knobs | evidence and provenance integrity, and the preservation of evidence and lineage (PISHADOW_V3.md §1); privacy and security of the public repository (PISHADOW_V3.md §6); `get_observation_territory()` as sole authority and `loaded_symbols ⊆ global_observation_territory` (DL-018, as bounded by DL-021); no silent DSL semantic substitution (PROJECT_INSTRUCTIONS.md §5); separation of scientific evidence, economic evaluation and production decision (PISHADOW_V3.md §1); Human Approval and `approve.py` as the sole production gate; no automatic deployment; V2 not part of the V3 runtime (DL-020, DL-027) | only the Owner (CLAUDE.md §3 reserved matters, DL-016) |
| **B. Current bounded-slice design choices or assumptions** | choices made for the first vertical slice; their future suitability may be evaluated with evidence; they are **not** automatically changed by the engine and are not laws | grammar-bounded initial discovery; the current candidate-generation approach; the one-command-per-cycle framing; the stage structure S0–S7 as described in §3; the use of EXP-0002-style statistics as the example idiom; window and cycle shapes as *proposed* in §4.5 (the plan itself is class C) | evidence-led proposal (§1A.5); adoption needs the approval route of the changed item's own class |
| **C. Owner-reserved or unresolved** | each keeps its existing status; none is resolved here | inferential target, procedure, alpha/q and the S7 policy (§4, §10 items 2, 3b); persistence and source of truth (§5.3, §10 item 4); access control and guarded-data decisions (§6, §10 item 6); territory membership and any expansion (§1A.4, DL-018/019); scheduling and unattended operation; compute and resource budget; confirmation-window policy (§4.5, §10 items 3a, 5); architecture or policy changes; acceptance of the R2 retrieval deviation (§13); the DL-029 discrepancy (§10 F-04) | the Owner's explicit decision |

The table does not label every current restriction a hard invariant; neither does it present an accepted invariant as an optimisation knob. A restriction that appears in this draft only because it was proposed in an earlier draft is class B or C according to what it governs, not class A.

### 1A.7 Anti-circularity and authority

- The system may critique and propose improvements to its own methods, assumptions and research constraints. It **cannot validate a method solely with evidence produced under that same unverified method**: evidence used to select or tune a method, a feature set, a grammar extension or a test design cannot also be the confirmation of the claim that it is better. Comparisons of methods are exploratory unless run on data and under a frozen spec that satisfy the confirmation-window rules of §4.5, and a confirmation counts toward the program-level family and budget rules (§4.2, §4.4), which are OWNER-RESERVED.
- Exploratory and confirmatory evidence stay separate, with the safeguards and statistical caveats of §4 carried forward unchanged (§1A.8).
- **Discovery cannot self-authorize** data access, guarded-data reads, territory expansion, a new persistence or source-of-truth mechanism, a change to an accepted policy or invariant, a procedure or alpha choice, or any production action.
- The system may *recommend* a change. For reserved matters (class C) the Owner's decision is necessary before the change becomes active. A recommendation, research result, confidence score or bot output is never Human Approval.

### 1A.8 Scientific caveats carried forward without weakening

All of the following are preserved exactly as in Draft 0.6 and are not resolved by this section: LORD and the other online-method S7 selection scopes marked NOT VERIFIED (§4.4.4); the LOND paper-level discussion is not a verified theorem scope and not a permission; S7-b NOT PROVEN for all online methods; the P1 premise (validity conditional on the full pre-confirmation history) NOT PROVEN; P3 has no confirmatory feedback; validity of the block-bootstrap p-value under real-market dependence NOT PROVEN (§11); the p-value validity, theorem/filtration, window, persistence and guarded-access questions of §4, §5, §6 and §11; the R2 public-literature retrieval deviation (§13) and the DL-029 discrepancy (§10 F-04) remain unresolved and Owner-reserved as recorded.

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


### 4.4 Bounded alternatives (no selection made in Drafts 0.1–0.7; status update in Draft 0.8: DL-030 selected P1 as the direction — see §4.9.7)

Throughout, every guarantee is *conditional on p-value (or e-value) validity* for the true nulls in the sense stated in §4.4.2. Validity of the existing bootstrap p-value is NOT PROVEN (§0.1.2).

| Id | Procedure | Target | What must hold | Adaptive S7? | Window reuse | Trade-offs |
|---|---|---|---|---|---|---|
| P0 | Per-cycle Holm + cumulative counter | T-local only | p-value validity | n/a | n/a | **Not sufficient** for a program-level claim (§4.3). Listed for completeness. |
| P1 | Pre-allocated alpha across cycles, Holm within each cycle at its share α_k | T-FWER | α_k fixed before cycle k, Σα_k ≤ α; each cycle-k true-null p-value valid conditionally on everything known before cycle-k confirmation data are read | Yes: next specs may depend on any past outcome. Argument: Holm gives P(any false rejection in cycle k \| past) ≤ α_k [H79], so the union bound gives P(any false confirmation overall) ≤ Σα_k ≤ α | **No** (fresh confirmation data per cycle, §4.5) | Simple, strongest statement, audit-friendly. α_k shrinks; a bounded number of useful cycles; budget roll-over only by a rule declared in advance. Holm needs no independence among p-values (it controls FWER in the strong sense under arbitrary dependence, LITERATURE [H79]; each true-null p-value must still be valid). This is a one-shot within-cycle correction combined by a union bound across cycles; it is a different result, with a different target and different operational assumptions, from the harmonic-corrected LOND route of P2b. Illustrative schedules (not recommended): α/(k(k+1)) or α/K. |
| P2a | Online mFDR-controlling procedure (LOND, LORD/LORD++, alpha-investing, SAFFRON, ADDIS families) | T-mFDR | conditional super-uniformity of each true-null p-value given the relevant past (§4.4.2, §4.4.1); no independence required by the cited mFDR results | Only within the per-method S7 scope of §4.4.4; selection from information beyond it is NOT PROVEN (the condition must hold with a filtration that includes S7's choices, which is not shown) | **No** | More confirmations per unit of data than P1. Weaker statement (§4.1). Per-test levels depend on past rejections, so the budget record must store the rule state. |
| P2b | Online FDR-controlling procedure (LOND, LORD/LORD++, alpha-investing, SAFFRON, ADDIS families) | T-FDR | the cited FDR results for LORD, LORD++, SAFFRON and ADDIS need independence of the null p-values (plus monotone level functions), or the Fisher conditions (conditional super-uniformity relative to a stated filtration, conditional PRDS, relaxed monotonicity) for LORD and SAFFRON; separately, one harmonic-corrected LOND variant is stated to control FDR for any dependence among the p-values, at the cost of smaller levels (§4.4.1) | Thresholds: as the cited result allows (§4.4.4). Selecting the next hypothesis from information beyond what the cited result conditions on: **NOT PROVEN** | **No** | Specs frozen in one cycle share symbols, days and events and are evaluated on one window; independence is unlikely and the Fisher conditions are **NOT PROVEN** for these statistics. The harmonic-corrected LOND variant avoids a dependence assumption but is conservative, is a T-FDR (not T-FWER) statement, and its handling of several specs per cycle and of S7-b selection is **NOT VERIFIED**. |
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
| LORD and SAFFRON under the Fisher conditions [F21 Thm 3] | not the subject | FDR(t) ≤ α for each **fixed** t, under (i) conditional super-uniformity relative to a stated filtration, (ii) conditional PRDS, (iii) relaxed monotonicity of the rejection count; alpha-investing is covered as a special case of SAFFRON; the guarantee is not a bound on the supremum over t, and adaptive stopping is covered only in the weaker form the paper states (not worked out here: NOT VERIFIED); the paper is reported to note that conditional super-uniformity is nontrivial to verify when the joint law is unknown |

#### 4.4.2 Assumption classes are not interchangeable (LITERATURE and definition)

- **Independence:** null p-values independent of each other and of non-null p-values. Strongest of the four; some FDR results need it plus monotone level functions.
- **Conditional super-uniformity (CS):** each true-null p-value satisfies P(P_t ≤ u | past) ≤ u, where "past" is a specified filtration (past rejections, candidacy indicators, or the full history). It is a statement about validity *given the past*, not an independence statement; it is the base condition for the cited mFDR results and is still required by [F21]. Marginal super-uniformity implies it under independence, not in general [RZWJ18].
- **Fisher conditions ([F21]) — often called "positive, local dependence":** conditional super-uniformity relative to a **stated filtration** F; conditional positive regression dependence on a subset (PRDS); and relaxed monotonicity of the rejection count in the p-values. These three are the theorem's assumptions. The result gives FDR at each fixed time for LORD and SAFFRON (hence alpha-investing), not an FWER statement and not an arbitrary-dependence statement. What the word "local" denotes in the paper is **NOT VERIFIED here** (no retrieval was made in R3) and is deliberately not defined in this draft. **Separate from the theorem:** the paper also describes a "planning ahead" construction (as reported in the R2 independent review): choosing the information that sets thresholds only from earlier batches that are known to be independent of the current statistic is *one sufficient way to obtain conditional super-uniformity*. That construction is a route to satisfy assumption (i); it is not the definition of the theorem's dependence conditions, and satisfying it does not by itself establish conditional PRDS or monotonicity.
- **Arbitrary dependence:** no assumption on the joint law of p-values or e-values. Three *distinct* results are cited under this heading and must not be merged: (1) Holm's FWER control (target T-FWER; one-shot correction of a fixed family) [H79]; (2) a harmonic-corrected LOND variant (target T-FDR; sequential online rule with levels reduced by a harmonic-sum factor) [JM18 Thm 2.7]; (3) the e-BH and e-LOND FDR theorems for **e-values** (not p-values) [RGVS23, XR24]. They differ in target, in sequential structure and in what must be valid.

#### 4.4.3 Mapping to this workflow (INFERENCE; **NOT PROVEN**)

- The adaptivity in S7 is covered only if the filtration used in the validity argument contains everything that influenced the choice and parameters of the next cycle's specs (earlier outcomes, S7's rule) and each new p-value is valid conditionally on it. Fresh confirmation data per cycle (I-1) is the mechanism proposed to make that plausible; **no proof** is supplied here.
- Specs frozen in one cycle are evaluated on one window and share symbols, days and events. Whether their p-values are independent, satisfy the Fisher conditions, or are only conditionally super-uniform given each other is **NOT PROVEN**. P1 does not need a dependence assumption among the within-cycle p-values because Holm's result is stated for arbitrary dependence; the harmonic-corrected LOND variant is a separate arbitrary-dependence result for a different target (T-FDR) in a sequential structure, with its own assumptions (§4.4.2). Neither makes the other redundant, and neither is "the only" route.
- The cited online procedures are stated for a sequence of tests; handling of several specs per cycle (batches) must follow the specific result chosen. Not worked out here.
- The existing bootstrap p-value's conditional super-uniformity is not established (§0.1.2), so none of the above is currently supported for it.

#### 4.4.4 What S7 may use to set thresholds and to select the next hypothesis (INFERENCE from the cited statements; **applicability NOT PROVEN** where stated)

Two things must be kept apart: **threshold adaptivity** (the level assigned to the next test depends on the past) and **hypothesis selection** (which hypothesis is tested next, and in what order, depends on the past). A theorem that covers the first does not automatically cover the second, and a theorem that covers selection from past *rejection decisions* does not automatically cover selection from past p-values, effect estimates or other terminal-outcome fields.

Status words in the S7-a column: **RECORDED-DISCUSSED** = the R2 review is recorded as describing a *paper-level* discussion of this kind of selection; it is used for LOND only, is *not* a verified theorem scope, is not mapped to any other method, and is not a permission. **NOT VERIFIED** = the repository material does not establish the scope; the use is **not permitted by implication**. Nothing in the column grants a permission; permission is an Owner decision (§10).

| Procedure | What the cited result conditions on / lets set the threshold | Selecting or ordering the next hypothesis (recorded material) | S7-a (selection from prior rejection indicators only) | S7-b (selection from full terminal outcomes: p-values, effect estimates, intervals, counts) |
|---|---|---|---|---|
| LOND [JM18 Thm 2.1] | the condition is stated conditional on the past discovery count; level a function of that count | the R2 review reports that the paper discusses hypotheses chosen from previous decisions; the theorem's exact scope for selection is NOT VERIFIED; anything beyond decisions: NOT VERIFIED | **RECORDED-DISCUSSED** (paper-level discussion of selection from previous decisions, as described by the R2 review; not a verified theorem scope; grants no permission) | **NOT PROVEN** |
| LORD [JM18 Thm 2.4] | conditional on the index of the most recent discovery; level a function of discovery times | the R2 review's description of JM18 is not specific to LORD; the scope for LORD's selection is NOT VERIFIED beyond that | **NOT VERIFIED** (the paper-level description is not mapped to the LORD theorem and is not inferred from the LOND row) | **NOT PROVEN** |
| LORD++ [RYWJ17 Thm 2] | levels predictable from the past discoveries; p-values super-uniform conditional on all past discoveries | not recorded for this paper (the JM18 discussion is not transferred to it) | **NOT VERIFIED** | **NOT PROVEN** |
| SAFFRON [RZWJ18 Thm 1] | levels and the candidate threshold predictable from past rejection **and candidacy** indicators; conditional super-uniformity given those indicators | the recorded statements concern what sets thresholds, not which hypothesis is tested; they do not extend to selection | **NOT VERIFIED** (the recorded indicator set is for thresholds; its use for selection is not recorded) | **NOT PROVEN** |
| ADDIS [TR19 Thm 1, 2] | conditional uniform conservativeness relative to the past filtration; level, candidate and discarding thresholds predictable from the past; for FDR monotone functions of the past | the recorded statements do not extend to selection; the exact indicator set is NOT VERIFIED | **NOT VERIFIED** | **NOT PROVEN** |
| Fisher conditions [F21] | conditional super-uniformity relative to a stated filtration plus conditional PRDS and relaxed monotonicity; the exact content of the filtration the paper allows is **NOT VERIFIED** here | not established by the recorded statements | **NOT VERIFIED** (only if the filtration and the batch structure are shown to match) | **NOT PROVEN** |
| Harmonic-corrected LOND [JM18 Thm 2.7] | fixed level sequence with a harmonic factor | not stated in the recorded material | **NOT VERIFIED** (the LOND discussion above is not transferred to this theorem) | **NOT PROVEN** |
| e-LOND [XR24 Thm 1] — an e-value procedure, **not** a p-value online procedure | levels depend on past rejections; each decision uses only past e-values | the paper does **not** assume hypotheses are adaptively or adversarially chosen [XR24 App. A.2]; selection by past outcomes (rejections included) is not covered by the recorded FDR statement | not covered | not covered |
| P1 (alpha allocation + Holm) | not an online theorem; a direct argument: each cycle's family is frozen before its confirmation data are read, its level α_k is fixed before it, and Σα_k ≤ α | any information in the pre-confirmation history may select the next cycle's specs, **provided** every true-null p-value is valid conditionally on the full pre-confirmation history (the premise, not a cited theorem about selection rules); whether the premise holds is **NOT PROVEN** | allowed *under the premise* | allowed *under the premise*; whether it holds for a given selection rule and statistic is what must be argued (§4.8); no validity proof is claimed |
| P3 (single batch, no confirmatory feedback) | the family is frozen once | no confirmatory feedback | n/a | n/a (S7 uses discovery information only) |

P2a and P2b are **not** one uniform selection class: each is a label for a set of family-specific results, and the S7 scope is read row by row. A row marked NOT VERIFIED does not inherit permission from a neighbouring row, from a different paper, or from the fact that the same family name appears in P2a and P2b.

Consequences (PROPOSAL, bounded; no procedure is chosen):
- **If an online family (P2a or P2b) is selected**, no S7 confirmatory feedback is permitted by this draft by default. What could be proposed to the Owner is bounded method by method: for LOND only, selection and ordering from **previous rejection decisions** could be put to the Owner, on the basis of the R2 review's record of a paper-level discussion (RECORDED-DISCUSSED; not a verified theorem scope; no permission), with thresholds only as the chosen theorem lets them depend on the past. For LORD, LORD++, SAFFRON, ADDIS, the Fisher conditions and harmonic-corrected LOND the S7-a scope is **NOT VERIFIED**: no selection or ordering from the past is proposed beyond a fixed, pre-declared order independent of confirmation outcomes, until a check against the full text of the chosen result establishes it. For every online method, selection from prior p-values or effect estimates (S7-b) stays **NOT PROVEN**. The e-value procedure e-LOND is distinct: its recorded statement does not cover outcome-dependent selection at all.
- **If P1 is selected**, S7-b may be proposed only **under the explicit premise** that every true-null p-value is valid conditionally on the full pre-confirmation history. P1's union-bound argument does not itself supply that premise; whether it holds for the specific selection rule and statistic (§4.8) is **NOT PROVEN**, and no validity proof is claimed. **If P3 is selected**, there is no confirmatory feedback.
- **A possible route, labelled INFERENCE and NOT PROVEN (not stated in any recorded result):** validity conditional on the full history implies validity conditional on any coarser filtration (such as the rejection indicators), and a proof for a threshold rule predictable from the coarser filtration might then admit hypotheses selected from the finer history. Whether the cited proofs admit this is **not established** by the recorded statements and requires a check of the full texts.
- **Fresh confirmation data (I-1) is a mechanism that makes conditional validity plausible; it does not replace a theorem's assumptions** (predictable levels, the stated filtration, the dependence class, monotonicity). Each candidate procedure keeps its own list of assumptions to be met.
- The choice among P1, P2a, P2b and P3, and therefore the permitted S7 rule, is **OWNER-RESERVED**. This section only bounds what could be proposed; it grants nothing.

### 4.5 Confirmation-window rules (PROPOSAL; they follow from the validity conditions of P1/P2/P3)

- **I-1 No reuse.** A confirmation window (a declared set of symbol-days, identified by a window id) supports at most one cycle's confirmatory decisions. Re-reading the same data for a *new* confirmatory decision, or reusing it across cycles whose later specs were chosen after seeing earlier outcomes on it, breaks conditional validity (the later p-value is computed on data that already influenced the choice of test).
- **I-2 No peeking.** No outcome-bearing statistic (forward returns, event−placebo differences) on a confirmation window may exist before S3 completes. Counts-only sufficiency is evaluated *inside* the single run, before the statistic, by a rule declared in the spec.
- **I-3 One decision per spec.** After a run computes an outcome statistic, the spec is terminal. A retry is permitted only for an infrastructure failure that produced and emitted no statistic (INFERENCE: this cannot be proven by code alone; it is a recorded policy plus an attempt log).
- **I-4 Audit replay is not a new decision.** Re-executing an identical frozen spec with identical code to verify the same terminal outcome is allowed, recorded as `AUDIT_REPLAY`, and cannot change the outcome. (It is still a read of the window and, for guarded months, needs the registration to cover it.)
- **I-5 Embargo and overlap classes.** Three classes of data are kept apart, each with its own rule:
  - **(a) Outcome-bearing observations (role OUTCOME):** the slots whose realised values enter an outcome statistic — forward returns, the event and placebo outcome values, anything in the test statistic that is an outcome. **Prohibited overlap:** the OUTCOME slots of a cycle's discovery window D_k and of its confirmation window W_k must be disjoint at (symbol, slot) granularity; no OUTCOME slot of a consumed confirmation window may be OUTCOME of any later confirmation window (I-1). The forward horizon and exit of every discovery event must end inside D_k (purge, as in the existing EXP-0002 rule that the exit slot must precede the window end), so no discovery outcome reaches into W_k. After W_j is consumed, its data may later serve as exploratory discovery data or as lookback, never again as a confirmation OUTCOME.
  - **(b) Declared lookback/covariate inputs (role LOOKBACK):** trailing-history inputs used to compute features and normalisations for an event (for example trailing medians, tick, beta). **Allowed overlap:** a LOOKBACK range may include slots of D_k, of the purge region and of earlier windows, because the existing features are point-in-time. **Conditions:** it is declared in the spec with a maximum length; every LOOKBACK slot lies strictly before the signal slot of the event it serves (no look-ahead); the LOOKBACK range is recorded in the manifest with role LOOKBACK. Whether lookback quantities that are themselves realised outcomes of discovery slots may enter confirmation features without affecting conditional validity is **NOT PROVEN**; a conservative alternative (no realised-return quantities from discovery slots as confirmation covariates) is OWNER-RESERVED.
  - **(c) Selection-influencing data:** everything whose values influenced which cells were scanned and promoted and what the spec says — the discovery inputs read in S1–S3 of the cycle and of earlier cycles, and any terminal outcomes of earlier cycles that S7 reads. **Prohibited overlap:** no observation of this class may be an OUTCOME slot of the confirmation window W_k. Data that shaped the *design* of the grammar and rules before the program (including human knowledge of earlier experiments) cannot be detected by any checker; the windows already seen by earlier work are to be declared as `burned_windows` by the Owner (OWNER-RESERVED; their consumption is NOT VERIFIED).
  - **Window alignment (OWNER-RESERVED):** the loader reads whole monthly files. If D_k and W_k share a file, the discovery run loads confirmation bytes even if its code slices them away, and "loaded but unused" cannot be verified by a checker. A month-aligned plan (D_k and W_k never share a file) makes file-level disjointness checkable. Sub-month windows leave this part **NOT PROVEN**.
- **I-6 Consumption before read.** The window id is recorded as consumed before the first confirmation read of its cycle.
- **Supply (FACT/INFERENCE).** FACT: the loader reads monthly kline files from the data root; no in-repository transfer from collector output to that root was found (V3-TERRITORY-010) — new months arrive by an external/manual step. INFERENCE: the number of valid confirmatory cycles is therefore bounded by externally supplied fresh data, not by compute. FACT: guarded months start at `2026-08`; whether any of them was already opened by earlier work is **NOT VERIFIED** (the access log is not in the repository and no protocol passes a hypothesis id). Existing guarded months may therefore not be "fresh" for this purpose. UNRESOLVED.
- **Reuse:** no reuse design is selected or implied. Optional-stopping validity of an e-process (P4) does not by itself make it valid to reuse the same observations for newly selected hypotheses; any reuse design would need its own proof covering the selection rule, dependence, the filtration and repeated looks [RGVS23, XR24 as retrieved]. A design that splits one window into disjoint parts consumed once each is a conceivable alternative; not proposed.


### 4.6 Adaptive S7 (PROPOSAL)

- **Exploratory channel:** S7 may use any discovery-window statistic (S1/S2 data) freely to choose what to scan next. This is not confirmatory and carries no error guarantee.
- **Confirmatory channel (bounded by §4.4.4; no procedure is selected and nothing is permitted by this section):** whether and how S7 may use outcomes of earlier confirmatory cycles is stated per procedure, and cannot exceed §4.4.4.
  - **P3:** no confirmatory feedback.
  - **P1:** a rule declared before the program starts may use terminal outcomes (S6) of earlier cycles (S7-b) only under the explicit premise that every true-null p-value of a later cycle is valid conditionally on the full pre-confirmation history; the premise is **NOT PROVEN** and no validity proof is claimed. Levels α_k are fixed before the cycle runs.
  - **P2a / P2b:** method-specific. Only the inputs recorded for the chosen method in §4.4.4 can be considered (for LOND only: previous rejection decisions, as a paper-level recorded discussion and not a verified theorem scope; no permission is granted); for LORD and the other online families the selection scope is NOT VERIFIED and the only structure considered is a fixed pre-declared order independent of confirmation outcomes; terminal outcomes (S7-b) are NOT PROVEN for all online methods.
  - **Fresh confirmation data (I-1) and levels fixed before the cycle** are conditions this workflow imposes; they do not establish that a cited theorem applies to a rule that selects hypotheses from outcomes, and they do not replace the theorem's own assumptions.
  - In every case the rule may not change α_k, the family definition, the windows, or any approval state.
  - The S7 policy (which of these, if any) is **OWNER-RESERVED** (§10).
- Cells and specs with negative outcomes are never removed from the grammar; they are deprioritised by the declared rule at most.


### 4.7 Stopping rules (PROPOSAL; parameters OWNER-RESERVED)

Confirmatory cycles stop when any holds: (a) the declared K_max or alpha budget is exhausted (P1) or the online procedure's budget rule forbids further tests (P2); (b) no unconsumed confirmation window remains; (c) the null-calibration harness (§8 A-6) fails or is not current; (d) an Owner stop. Discovery-only (exploratory) activity may continue after (a)–(b). Under P1 a confirmed finding does not by itself require stopping.


### 4.8 Formal validity versus empirical diagnostics

- **Formal guarantees** (§4.4) are conditional statements: *if* every true-null p-value (or e-value) is valid in the stated sense, *then* the stated error rate is controlled. Nothing in this proposal establishes that premise for the market data.
- **Simulation (A-6, A-7 in §8) is diagnostic only.** A finite Monte Carlo experiment under chosen synthetic generators can reveal gross miscalibration or a design flaw, and can show that a particular mechanism (for example confirmation-window reuse) inflates error in the simulated setting. It cannot prove conditional super-uniformity under the unknown real-market null and cannot establish a formal FWER, FDR or mFDR guarantee for the real system. A simulation that passes is necessary-at-most evidence, not proof; a simulation that **fails calibration is a stop condition** (§4.7 c).
- **No null generator is specified or claimed valid here.** The existing `null` mode (FACT, §0.1.1) randomises outcome signs after events and placebos were built from real data; it keeps magnitudes, volatility clustering and the selected event set, and therefore tests one narrow null ("outcome sign is independent of the event rule's sign"). It is **not** represented as a proven null data-generating process for the real market, for the S1–S3 selection process, or for the dependence among specs and cycles. Any generator used for A-6/A-7 must be specified and justified in a separate step, with its limits stated; none is chosen or invented here.
- A justified validity argument for the actual statistic (for example a proof or a documented, assumption-stated result for the block bootstrap used, or a different test with a known guarantee) is a **precondition** of any claim that a "confirmed" record carries a formal error guarantee. Until then the honest label for a confirmation is "statistical result under an unvalidated p-value", not "error-controlled".

### 4.9 The P1 p-value object (specification and evidence map; new in Draft 0.8, task R8)

**Status: PROPOSAL / EVIDENCE MAP. Nothing here selects a p-value, establishes validity, or changes DL-030.** The aim is to state exactly which objects exist in the repository, what each tests, what each would need to be valid, and what the repository evidence supports. All source references are to tracked text files; none was executed in R7 or R8, and binary artifacts were not opened. Line numbers refer to the files at the R8 task head.

#### 4.9.1 Object N — nominal moving-block bootstrap p-value

- **Observational unit and statistic.** The unit is a calendar day *d*. Two variants of the day-level series exist:
  - **N-U (unstratified):** `D_d = X_d − Z_d`, where `X_d` is the equal-weight mean over symbols of the per-(symbol, day) mean of the outcome `y` over *event* rows, `Z_d` the same over *placebo* rows, days with both sides only (`protocols/exp0002_primary.py` lines 13, 17–18; outcome `y = −sign_gap·(ret_coin − beta·ret_btc)`, line 23). Placebo rows are chosen by horizon H only, not by q_B (line 17). Recorded as the "secondary / unstratified" result of amendment a3 (`protocols/exp0002_a3_report.py` lines 40–41; `protocols/results/EXP_0002_H1_a3_primary.txt`).
  - **N-S (stratified):** `D_d = Σ_b n_db (X_db − Z_db) / Σ_b n_db` over five gap-ratio bins *b* (bin edges 1.25, 1.5, 2.0, 3.0), bins with both sides only, `n_db` the number of event units; unit = (symbol, day, bin) (`protocols/exp0002_a3_report.py` lines 9–15; `protocols/exp0002_a3_run.py` lines 13, 96, 110–111; amendment a1 §3).
- **Construction** (`protocols/exp0002_primary.py` lines 5–8; B is a module global overwritten to 2000 or 10000 by the report scripts, `exp0002_a3_report.py` lines 18, 32, 41): `o = mean(D_d)` over the days; resample B series of the same length from non-circular moving blocks of length L = 5 days (start indices uniform on `0 … n−L`, truncated to n); `m` = mean of each resample; `p_N = (1 + #{|m − o| ≥ |o|}) / (B + 1)`. One seeded generator is shared across the four variants.
- **Formal null (FACT about what is computed; the wording is a reading of the code).** `H0_N: E[D_d] = 0`, the mean of the day-level difference over the sampled day-process, with days treated as a stationary, weakly dependent sample. The bootstrap does **not** impose H0 on the resamples; it centres the resampled means at the observed mean and compares their deviations with |o|.
- **Resolution.** Smallest attainable value `1/(B+1)` = 1/10001 (B = 10 000) or 1/2001 (B = 2000, used in the calibration runs).
- **What it does not test.** It does not test any sharp or distributional null, "no relation between signal and outcome" in a randomisation sense, independence of the outcome from the signal at the event level, or anything about selection effects. It carries no information on conditional validity (§4.9.4).

#### 4.9.2 Object C — shift-calibrated `p_cal`

- **Statistic and unit.** The stratified day-level series `D_d` of N-S (same function for the real and the shifted data: `D(si, v)`, `exp0002_a3_report.py` lines 9–15), summarised by its mean over days, `T(s) = mean_d D_d` for shift index *s* (shift 0 = real data).
- **Transformation.** For shifts *s* = 1…200: event set, signal times, gaps, beta, thresholds and gap-ratio bins are **the real ones**; only the **future-return window** is replaced. For an event at slot *t* and horizon H the window starts at `e' = (t + 1 + 288·k) mod M` and ends at `e' + H`, for the coin **and** BTC over the same window; windows that cross the end of the series or lack prices are dropped for that shift (`protocols/exp0002_a3_run.py` lines 99–108; amendment a3). **The same shift *k* is applied to every symbol and to BTC in a given shift run** (`ks = k·288` at line 72 is used for all symbols), so same-day cross-sectional co-movement of the replaced windows is kept. `y_k = −sign(gap_t)·(ret_coin − β_t·ret_BTC)` over the shifted window.
- **Shift set.** 200 values of *k*, sampled without replacement with seed 20261207 from `np.arange(3, NDAYS_TOT − 2)` (`exp0002_a3_run.py` lines 15–16; NDAYS_TOT = M // 288 = 212, the number of days 2026-01-01 … 2026-07-31). By arithmetic on those lines this is 207 admissible values (k = 3 … 209), of which 200 are used; shifts of 1–2 days, of 210+ days and the identity are not in the set (arithmetic by hand; not executed).
- **Construction** (`exp0002_a3_report.py` line 36; amendment a1 §4): `p_C = (1 + #{s ∈ {1..200} : |T(s)| ≥ |T(0)|}) / 201`, two-sided, with `T(0)` the mean returned by the same `boot()` call (the mean of the real stratified `D_d`). Holm is then applied to the four `p_C` values (line 38). Per amendment a1 §4 (inherited by a3) `p_C` is the **registered primary p-value** and the nominal `p_N` is reported separately.
- **Formal null.** The amendment gives a procedural and verbal null: the link between "lag at *t*" and the return after *t* is broken, while event frequency and size, beta, thresholds and daily seasonality are kept; its stated added assumption is that the volatility of the shifted window "comes from another day" with approximately the same distribution (amendment a3). **A formal statement is not in the repository.** The statement that would make `p_C` a randomisation (Monte Carlo) p-value is an *invariance* null, which is a **candidate formalisation, written here, not found in the repository, and not claimed to be implied by the amendment**: `H0_C`: conditional on the realised event set and every signal-time quantity, the joint law of the future-return windows (all symbols and BTC) is invariant under the whole-day circular shift transformations used, in the sense required for the real data and each shifted data set to be exchangeable. Whether `H0_C` is the intended null is **NOT VERIFIED**; the connection between `H0_C` and the mean-zero null `H0_N` is **NOT VERIFIED** (either may imply or not imply the other).
- **Resolution.** `1/201 ≈ 0.00498`; with Holm over m variants a rejection requires `α_k/m ≥ 1/201` (a constraint to be kept visible in any α_k schedule; no schedule is chosen).
- **What it does not test.** It does not test `H0_N`, it does not model dependence of `W_k` on earlier windows, and it makes no statement about which hypotheses were selected or how.

#### 4.9.3 The two objects are not conflated

N and C use different statistics in places (N-U vs N-S), different nulls (mean-zero vs invariance/shift), different resolutions, and different sources of randomness (resampled days vs shifted future windows). No equivalence is claimed. **Correction of an R7 wording (R7-R01):** the R7 report said, in effect, that at most one of the two p-values can be valid for the same null. That implication is withdrawn. Two different procedures can both give valid, differently conservative p-values for a common null; the observed numerical disagreement (recorded values in §4.9.5) shows only that they come from different constructions. What is unresolved is the formal null, the common conditioning, and the assumptions attached to each.

#### 4.9.4 Assumptions and evidence map

Evidence classes: **DS** = DIRECTLY SUPPORTED (a fact read in source or a tracked record); **CT** = CONTRADICTED; **PS** = PARTIALLY SUPPORTED / DIAGNOSTIC ONLY; **NV** = NOT VERIFIED / NO EVIDENCE. "Marginal" refers to validity under the object's own null for a fixed spec; "conditional" to P1's premise: validity given the full pre-confirmation history, with spec, thresholds and α_k fixed before the confirmation read.

| ID | Object | Assumption needed | Level | Class | Evidence and limits |
|---|---|---|---|---|---|
| N1 | N | Day-level series stationary over the window (constant mean/dependence structure) | marginal | NV | no stationarity diagnostic is recorded; `daily()` gives each day equal weight although the numbers of contributing symbols and events per day vary (code facts: DS), so day-to-day heterogeneity is structural; its size is not measured |
| N2 | N | Weak dependence adequate for L = 5 days | marginal | NV | L is fixed by the protocol, not selected from data; no dependence diagnostic recorded |
| N3 | N | Enough days for the bootstrap's approximation | marginal | PS | recorded runs: 107–173 days; the sufficiency rule keeps variants with ≥ 40 unique BTC-event days (protocol v1.1 item 5, counts-only; not a validity result) |
| N4 | N | Non-studentised centred mean approximately pivotal under `H0_N` | marginal | NV | theory not in the repository (§4.9.6, S1–S2) |
| N5 | N | Finite-sample implementation does not distort the law | marginal | PS | DS as properties: non-circular blocks (edge days under-sampled), truncation to n, `n < L` invalid for the index draw; the formula `(1 + #)/(B+1)` is a plus-one Monte Carlo adjustment that keeps the reported p-value above zero (smallest value 1/(B+1)), but **the adjustment alone does not establish finite-sample exactness or validity for N** (that depends on the unverified theory of N4 / §4.9.6 S1–S2); size of any distortion NV |
| N6 | N | Calibration under a constructed null | marginal | PS | a3: rejection counts 11 / 8 / 11 / 10 of 200 at 5% under the a3 shift null (§4.9.5); a1/a2 high rates occurred under constructions whose pre-registered checks failed; the recorded shifted-series means (−1.0 … −8.8 bps) were materially displaced from zero, and these runs therefore do not provide calibration evidence for N under `H0_N` (no inference about a population expectation is drawn from finite observed means); they neither support nor contradict N under the real null |
| N7 | N | Under the P1 history, the law of the days of `W_k` given the history satisfies N1–N4 and `H0_N` is the null of the frozen spec | conditional | NV | no confirmation-window p-value exists; no experiment on adaptive selection; serial dependence across the discovery/confirmation boundary and lookback overlap (§4.5 I-5) are unaddressed |
| C1 | C | Invariance/exchangeability: real and shifted statistics exchangeable under `H0_C` | marginal | NV | no argument in the repository; the amendment states an approximate-distribution assumption for the shifted volatility |
| C2 | C | The shift scheme (partial transformation: signal fixed, future window moved; joint shift across symbols and BTC) satisfies the conditions of a randomisation/Monte Carlo test | marginal | NV | design facts DS (§4.9.2); validity argument absent. Points that an argument would have to address: the shift set is a restricted random subset (200 of 207 values, without replacement, excluding 1–2-day and identity shifts), windows are dropped at the series end or for missing prices, and whole-day shifts do not preserve day-of-week structure unless k is a multiple of 7 (INFERENCE from the design; no evidence on its effect) |
| C3 | C | The statistic of the real data and the shifted data is computed by identical code on comparable event sets | marginal | PS | count ratio null/real 0.978–0.981 (a3 pre-registered ±25 % rule) and null mean D within 1 sd: DS as records, but they are diagnostics of comparability, not of invariance |
| C4 | C | Monte Carlo finite-sample correction `(1+#)/(S+1)` is the right one | marginal | NV | the form is the standard Monte Carlo form for an exchangeable setting (not verified from a primary source here); its validity depends on C1–C2 |
| C5 | C | Variance of the shift null matches the variance of the real statistic under `H0_C` | marginal | PS | recorded values: null-D sd 0.84 / 1.61 / 1.55 / 2.74 bps versus bootstrap-implied sd ≈ 1.27 / 2.10 / 1.94 / 3.72 bps (arithmetic from recorded CI widths with a normal reading; ratio 1.25–1.52): consistent with possible non-exchangeability or with bootstrap over-dispersion; not conclusive (diagnostic only) |
| C6 | C | Under the P1 history, `H0_C` and C1–C2 hold conditionally on the history and on the selection of the spec | conditional | NV | signal-time quantities are held fixed by construction (the null is conditional on the realised event set), which is a conditioning of the right kind in form, but whether the invariance holds given the history, serial dependence across windows and the adaptive choice is not addressed; no evidence |
| H1 | both | Holm within a cycle (arbitrary dependence among the p-values) | marginal and conditional | PS | implementation reads as a correct step-down (`exp0002_primary.py` lines 9–12); strong FWER control is LITERATURE [H79] and applies only to valid input p-values; no independent re-implementation recorded |
| H2 | both | Union bound over cycles | conditional | NV | arithmetic given conditional validity; the conditional validity itself is the open premise |

No row is CT. A CT classification would require a demonstrated contradiction; none was found (R7).

#### 4.9.5 What the recorded calibration evidence is, and is not

**Correction (Draft 0.7 §0.1 item 2, §11 and earlier drafts; R1 report):** calibration records for EXP-0002 **are** present in the repository. They are historical evidence and are preserved unchanged. Characterisation (tracked records: `protocols/results/EXP_0002_H1_a1_calibration*.txt`, `…_a2_calibration*.txt`, `…_a3_calibration.csv/.txt`; amendments `protocols/EXP_0002_H1_amendment_a1.md`, `…_a2.md`, `…_a3.md`):

- **a1 and a2** (BTC-series shifts): the null constructions did not resemble the real population (event counts 1.4–2.2× the real; nonzero mean `D` of the shifted series) and failed their recorded checks; the records are kept as `…_FAILED_spec`. They concern the nominal bootstrap `p_N` on shifted series.
- **a3** (future-return window shift, events fixed): passed its own **pre-registered diagnostic rule** (null/real event-count ratio within ±25 %: 0.978–0.981; null mean `D` within one sd). Nominal-bootstrap rejections at the 5 % level: 11, 8, 11, 10 of 200 (rates 0.055, 0.040, 0.055, 0.050), with recorded one-sided 95 % Clopper–Pearson upper bounds 0.089, 0.071, 0.089, 0.083; B = 2000, 131–172 days per shifted series.
- **a3 does not establish** validity of either object under the real market null, nor conditional validity given the P1 history, nor behaviour under adaptive selection.
- **The recorded false-positive rates are for the nominal object N under the shift null.** The repository does not record a rejection-rate diagnostic for `p_C` itself.
- Recorded primary values on the discovery data (a3; `…_a3_primary.txt`, `…_a3_primary_variants.csv`), variants (q_B, H) = (0.95, 3), (0.95, 12), (0.99, 3), (0.99, 12): `p_N` stratified 0.304, 0.166, 0.129, 0.154 (Holm 0.517 for each); `p_C` 0.085, 0.075, 0.060, 0.060 (Holm 0.239 for each); `p_N` unstratified (secondary) 0.151, 0.115, 0.046, 0.090 (Holm 0.269, 0.269, 0.182, 0.269). The values differ because the constructions, and for N-U vs N-S the statistics, differ (see §4.9.3).

Three separate questions, kept apart:
1. **Validity of the observed `p_C` as a randomisation/shift p-value.** Dependence among the shifted statistics does **not by itself** invalidate it: a randomisation test can obtain validity from an invariance or exchangeability argument over the transformation scheme, without requiring the transformed statistics to be independent. Whether the a3 scheme has such a property is **NOT VERIFIED** (C1, C2).
2. **The binomial / Clopper–Pearson reading of the rejection counts.** That reading treats the 200 shifted series as independent Bernoulli trials of rejection by `p_N`. The shifted series are transformations of one observed sample; the independence premise is not established, so the recorded bounds are **not** interpretable as confidence bounds in the stated sense. This is a statement about the diagnostic's interpretation, not about `p_C`.
3. **Marginal versus conditional validity.** A marginal diagnostic on one constructed null cannot establish conditional validity given an adaptive history (§4.9.4, N7 and C6).

#### 4.9.6 Primary evidence required (nothing retrieved; source access is OWNER-RESERVED)

Repository summaries and secondary descriptions are **not** primary proof. For each claim below the primary result and the matching of its assumptions to the V3 design are needed. The authors and years in the last column are pointers from general recollection, **unverified**, not citations, and no content is attributed to them here.

| ID | Claim to be assessed | Result needed | V3 assumptions to match | Possible primary-source pointers (unverified) |
|---|---|---|---|---|
| S1 | N: validity of the moving-block bootstrap for the mean | consistency and p-value (tail-probability) behaviour of the non-studentised, centred, non-circular moving-block bootstrap for the mean of a dependent sequence | mixing/moment conditions on `D_d`, rule for block length vs n (L = 5 fixed, n 107–173 or ≥ 40), truncation to n, equal-weight daily aggregation | block-bootstrap literature (e.g. Künsch 1989; Liu & Singh 1992) |
| S2 | N: heterogeneous days | behaviour of such a bootstrap when the days are not identically distributed (varying numbers of contributing units) | exact `daily()` weighting | to be identified |
| S3 | C: randomisation/Monte Carlo test validity | theorem that the `(1+#)/(S+1)` p-value is valid under an invariance/exchangeability condition, including the case of S transformations sampled from a set (without replacement, restricted, identity excluded) | the exact partial transformation: signal fixed, joint whole-day window shift, dropped windows, calendar structure | randomisation-test and Monte Carlo test literature (e.g. Hoeffding 1952; Barnard 1963; Besag & Clifford 1989; Lehmann & Romano) |
| S4 | C vs N: relation of the nulls | conditions under which a randomisation test of an invariance null is also valid (exactly or asymptotically) for the mean-zero null | `H0_N` vs `H0_C` of §4.9.1–4.9.2 | to be identified |
| S5 | Conditional validity under adaptive selection | a result giving conditional super-uniformity given the history for a p-value computed on later data with a spec frozen from earlier data, under serial dependence across windows | window separation, lookback overlap, embargo/purge (§4.5), earlier cycles' outcomes | selective-inference / sample-splitting literature (e.g. Fithian, Sun & Taylor 2014) |
| S6 | Interpretation of calibration counts | conditions for a binomial/Clopper–Pearson statement about rejection frequency from dependent pseudo-replicates | the dependence of the 200 shifted series | to be identified |
| S7 | Holm conditional on history | Holm [H79] as used with conditional validity; union bound across cycles | P1 | [H79] (already in §12, via a secondary description) |

The decision whether the Owner supplies these sources or authorises external retrieval is **OWNER-RESERVED**. Each claim above stays **NOT VERIFIED** until then. No theoretical conclusion in this draft depends on them.

#### 4.9.7 P1 status and boundaries

- **ACCEPTED (DL-030, preserved exactly):** P1 is the selected direction: program-level T-FWER, `α_k` fixed before cycle *k* with `Σα_k ≤ α`, Holm within each cycle; the formal guarantee requires every cycle-*k* true-null p-value to be valid conditionally on the full pre-confirmation history.
- **Not established:** neither N nor C is established as conditionally super-uniform (R7 verdict NOT PROVEN / NOT VERIFIED; no invalidity demonstrated). **No p-value object is selected as the P1 implementation**, and **no formal T-FWER guarantee is established**.
- **Not decided here:** α, `α_k`, K_max, stopping, windows, S7 feedback, the number of shifts, persistence, access, territory, architecture, production; the confirmatory pipeline is not implemented. The resolution floors of §4.9.1–4.9.2 are constraints to be kept visible, not choices.
- Empirical diagnostics (including any future simulation) cannot by themselves establish the premise (§4.8).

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
- **Manifest entry roles.** Each manifest entry records the file name inside the data root, the sha256 of the bytes read, the symbol, the slot range actually used, and a **role** ∈ {OUTCOME, LOOKBACK}. Selection-influencing inputs (class c) are recorded as references to earlier cycle manifests (by `cycle_fp`) and to the OUTCOME records S7 read. Roles are declared by the code that reads the data and are re-derived on a sample by independent code (C10).
- **Separation.** Discovery provenance lives on CYCLE and CELL. Confirmatory provenance lives on ATTEMPT. A SPEC points to its CELL; an ATTEMPT never rewrites or adds to the discovery provenance. The overlap rules between the two are those of §4.5 I-5 and checks C9a–C9c.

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
- **C9a (outcome disjointness)** the OUTCOME-role slot ranges of the discovery manifests of a cycle and of its confirmation manifest are disjoint at (symbol, slot) granularity; no OUTCOME-role slot of a consumed confirmation window reappears as a confirmation OUTCOME in a later cycle; every discovery event's forward window ends inside D_k. Detected from manifest slot ranges and the recorded event exit slots.
- **C9b (lookback point-in-time)** every LOOKBACK range recorded for an ATTEMPT ends strictly before the earliest signal slot it serves and does not exceed the declared maximum length. At manifest granularity this is checked on ranges; the feature code is additionally subjected to a look-ahead perturbation test (altering data at or after a signal slot must not change that event's features), see A-13.
- **C9c (selection data)** the discovery manifests of the cycle and of earlier cycles, and the outcome records S7 read, contain no OUTCOME-role slot of W_k; no file of W_k appears in a discovery manifest when windows are month-aligned; no read of an OUTCOME slot of W_k is recorded before the SPEC freeze (C7). Reads of W_k lookback are not a violation. Not detectable by any checker: design-time knowledge from earlier work (see `burned_windows`, OWNER-RESERVED).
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
- **A-13 Overlap classes (deterministic logic and code tests, not statistical claims).** On synthetic data: the checker flags an injected OUTCOME overlap between D_k and W_k, an injected reuse of a consumed window as a later OUTCOME, a LOOKBACK range reaching a signal slot, and a W_k file in a discovery manifest (month-aligned plan); a look-ahead perturbation (changing data at or after a signal slot) leaves that event's features unchanged; allowed LOOKBACK overlap with D_k is accepted without a flag.
- **A-14 Extension and territory traceability (documentary/logic criterion).** A proposed grammar extension is recorded as a proposal and cannot enter an active family without changing the grammar sha256 and `cycle_fp` (A-12); a candidate market named in a proposal is not readable and not in the observation set unless it is in the global manifest (existing loader/territory behaviour, DL-018); no confirmation counts as validation of a method on evidence that selected it. Checked on synthetic data by independent code; no statistical claim.
- **A-8 Window ledger.** No window is consumed twice (C6) and no outcome statistic precedes spec freeze (C7).
- **A-9 Territory and guard.** 0 reads outside the territory; 0 guarded reads in all steps 1–5.
- **A-10 Feedback.** Cycle k+1's allocation differs from cycle k's in a way fully determined by the declared S7 rule applied to cycle k's records (recomputable).
- **A-11 Separation.** No PF/ROI/cost field in any record; no S0–S7 output is read by any strategy, economic or approval component.

## 9. Alternatives retained from Draft 0.1 (updated)

- Standalone new modules with parity tests versus refactoring frozen scripts (the latter needs a separate DL-029-style decision, not proposed).
- Grammar-bounded versus open-ended discovery: grammar-bounded keeps the family countable (§4.2) and is the first-slice boundary; it is not a permanent ceiling (§1A.3); open-ended discovery is **NOT PROVEN** feasible with the present evidence and is neither adopted nor ruled out.
- Trigger: one command per cycle versus a scheduler (the latter is an orchestration layer; OWNER-RESERVED).
- Procedure (§4.4) and record model (§5.2) as above.

## 10. Owner-reserved decisions and documentation discrepancy

**Owner-reserved (none decided here):**
1. Approval of the workflow shape and of this lineage model.
2. Inferential target (T-FWER / T-FDR / T-mFDR / other — three distinct criteria) and procedure (P1 / P2a / P2b / P3; P4 not selected, and no reuse design) — **status update (Draft 0.8): DL-030 (OWNER-ACCEPTED 2026-12-22) selected P1, T-FWER with α pre-allocation and Holm within a cycle, as the direction only; the remaining parts of this item are open**: α or q, the schedule, K_max or the budget rule, stopping parameters, whether tests with no valid p-value are entered as p = 1, and which p-value validity argument is acceptable.
3. Whether historical hand-authored tests belong to the program-level family.
3a. The window plan for each cycle, including month alignment (§4.5 I-5), the embargo/purge rule, the `burned_windows` declaration, and whether realised-return quantities from discovery slots may be used as confirmation covariates.
3b. The permitted S7 confirmatory feedback class (none, S7-a or S7-b) given the chosen procedure; for an online method it can be no broader than that method's recorded scope in §4.4.4, and for methods marked NOT VERIFIED only after the scope is established.
3c. Acceptance or rejection of the literature-retrieval deviation recorded in §13.
4. Persistence and source of truth for CYCLE/CELL/SPEC/ATTEMPT/OUTCOME and the budget/window facts (L1/L2/L3 or another), tracked or untracked.
5. Discovery/confirmation window plan, the meaning of "fresh" given the unverified consumption of guarded months, and the policy that a window is consumed once.
6. The generated-spec → registration → guarded-loader path and the four open access-control decisions; whether the registry-directory override has any role.
7. Orchestration/trigger, compute budget, unattended operation.
8. Anything beyond S6: Strategy, economics, Factory, approval, production.
9. Territory membership and any expansion of the global observation territory, including which non-observation sources may be used to identify candidate markets (§1A.4).
10. Whether, how and by whom the self-improvement loop of §1A.5 is run, where its records live (§5.3), and which grammar extensions or method changes, if any, are adopted.
11. The classification of any item as class A, B or C in §1A.6 where it is not already fixed by a governing document or an Owner-accepted decision.
12. Which p-value object (N, C, or another, with which statistic and null) is the P1 test object (§4.9); this is not selected.
13. Whether to supply primary statistical sources or to authorise external retrieval so that the open theoretical claims of §4.9.6 can be assessed (source access is OWNER-RESERVED; nothing was retrieved in R8).
14. How the history conditioning of §4.9.4 is to be handled (window separation and lookback overlap are already OWNER-RESERVED under items 3a and 5).

**F-04 — DL-029.** FACT: the cited DL-029 has no row in `DECISION_LOG.md` at the inspected commit; it appears in the task text and `NEXT_ACTIONS.md`. It is therefore **NOT VERIFIED** and absent from the canonical decision log. This draft relies on it for nothing. Minimum reconciliation required before anything relies on it (Owner-confirmed, not done here): the Owner confirms whether the decision was made and its exact wording and date, and then either an entry is added through the project's normal decision-log process or the citations are corrected. This draft neither adds nor infers the decision.

## 11. Unresolved evidence

- Whether either candidate p-value (§4.9) is valid under the real data's dependence and conditionally on the P1 history — **NOT PROVEN / NOT VERIFIED**. **[CORRECTED in Draft 0.8 (R8): the earlier parenthesis "no calibration result in the repository" was inaccurate; recorded a1/a2/a3 diagnostics exist and are characterised in §4.9.5; they do not establish validity.]**
- Whether any guarded month has already been opened.
- Whether the dependence among specs from one scan permits P2's published guarantees.
- The S7 selection scope of LORD, LORD++, SAFFRON, ADDIS, the Fisher conditions and harmonic-corrected LOND — **NOT VERIFIED** (no retrieval in R4 or R5).
- The theorem scope behind the paper-level discussion of selection from previous decisions recorded for LOND (and for the JM18 paper generally) — **NOT VERIFIED**; it is not mapped to LORD.
- Feasibility, runtime, memory and power: none measured; none permitted in this task.
- Whether the system can reliably detect regime change, data-quality change or method inadequacy, and whether open-ended or newly generated discovery spaces can be given a valid error-control statement — **NOT PROVEN**; no design for either is proposed.
- Which non-observation sources are permitted for identifying candidate markets — **NOT VERIFIED** / OWNER-RESERVED.
- The a1 text/NPZ mismatch from V3-CAPABILITY-002-R6 remains UNRESOLVED and illustrates the unbound result–code–data link (G5).
- Whether any p-value used here is conditionally super-uniform given the filtration that includes S7's choices; whether within-cycle p-values satisfy independence, conditional PRDS or only conditional super-uniformity (§4.4.3).
- Whether an e-process can be constructed for the block-bootstrap statistic; no design permitting data reuse is known.
- Feasibility and cost of read-time hashing of all discovery inputs (not measured); whether an externally verifiable immutable data-version identifier can exist.
- The exact meaning of "local" in the Fisher paper; the exact filtration and indicator sets allowed by each cited online theorem; the treatment of batches and of adaptive stopping — **NOT VERIFIED** (no retrieval in R3).
- Whether the cited online proofs admit hypotheses selected from the full history (§4.4.4); whether lookback quantities that are realised discovery outcomes affect conditional validity of confirmation statistics; whether sub-month windows can be certified free of loaded-but-unused confirmation bytes.
- The literature statements were read as retrieval-tool summaries of theorem statements, not as full proofs; theorem numbering may differ in journal versions.

## 12. References (LITERATURE consulted for R2; see the R2 report for what was and was not read)

Note for R3, R4 and R5 (R4 and R5 made no retrieval either): the R2 independent review lists public locations for several of these sources (the original Holm paper, the Statistical Science paper by Ramdas, Grünwald, Vovk and Shafer, the PMLR pages of SAFFRON and e-LOND, and the NeurIPS page of ADDIS) and states that it checked them. R3 did **not** retrieve any of them. Statements in this draft that depend on them are as recorded in Draft 0.3, the R2 report and the R2 review; any detail beyond that is marked NOT VERIFIED.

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


## 13. Procedural deviation record (R2 literature retrieval)

The R2 task text prohibited access to networks while also requiring that statistical guarantees be checked against primary literature. The R2 report disclosed that public papers were retrieved by Claude, on the reading that the restriction concerns runtime, exchange and Lab networks. The R2 independent review records that it too consulted public copies. **This is a procedural deviation. Its acceptance is OWNER-RESERVED and is not assumed, granted or implied by this draft or by the R3 report.** R3 made no external retrieval of any kind; where the material in the repository was insufficient, the statement is marked NOT VERIFIED. Whether future tasks may retrieve public literature, and under what permission, is an Owner decision.

R4 note: the procedural deviation above is unchanged. R4 used only Draft 0.4, the R3 report, the R3 independent review (`reviews/V3-RESEARCH-ARCH-001-R3-INDEPENDENT-REVIEW.md` on the review branch, which found the S7 permission inconsistency corrected here) and repository summaries already cited there.

R5 note: R5 used only Draft 0.5, the R4 report and the R4 independent review (`reviews/V3-RESEARCH-ARCH-001-R4-INDEPENDENT-REVIEW.md`, which found the LORD evidence-label inconsistency corrected here) and the R2/R3 review material already recorded in the repository.

R6 note: R6 used only Draft 0.6, the R5 review, report and task, the governing documents and decision entries named in the source ref, and the Owner's strategic clarification as reproduced in the R6 task. It made no external retrieval and changed no accepted decision, invariant or Owner-reserved status.

R8 note: R8 used only Draft 0.7, the R7 report and independent review, DL-030, and tracked EXP-0002 text sources. It made no external retrieval, ran nothing, and changed no accepted decision, invariant or Owner-reserved status.

R9 note: R9 changed only the two §4.9.4 rows named in §0.A plus title, status, source-ref and heading metadata. It made no external retrieval, ran nothing, and changed no accepted decision, invariant, evidence classification or Owner-reserved status.
