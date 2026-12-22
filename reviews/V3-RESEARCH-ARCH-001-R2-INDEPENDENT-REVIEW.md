# V3-RESEARCH-ARCH-001-R2 — Independent Review

**Verdict: PASS WITH LIMITATIONS — Draft 03 resolves the five R2 correction requests at proposal level, but contains two material statistical-description inconsistencies and one unresolved adaptive-hypothesis applicability boundary. The R2 network-use deviation also remains for Owner disposition.**

## 1. Recovery and scope receipt

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Reviewed task branch: `task/V3-RESEARCH-ARCH-001-R2-statistical-validity-lineage`.
- Reviewed commit: `d7b699b098da5a9bb4fac7b59201f8577dbe4fa6`.
- Source ref stated in R2: `5b9c4f6070afb14cdb21a98c1eb4104150d410e3`.
- GitHub comparison: exactly one commit ahead of the source ref; exactly two added files:
  - `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_03.md` (374 lines)
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R2-REPORT.md` (101 lines)
- Draft 01 and Draft 02 remain unchanged.
- Current branch heads verified: `development/v3-build` = `53e63f9bfcfd5bea0061885a1238e953abba37ad`; `main` = `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`. Neither changed.
- No project source, code, tests, configuration, market data, binary artifact, guarded data, registry, access log, Lab, database, runtime or Production resource was accessed or changed.

## 2. R2 correction requests — disposition

### 2.1 FDR and mFDR separation — ACCEPTED WITH LIMITATIONS

Draft 03 correctly distinguishes:
- classical FDR: expectation of the realised false-discovery proportion;
- mFDR: ratio of expected false discoveries to expected discoveries, with denominator variants kept visible;
- T-FWER, T-FDR, T-mFDR and per-cycle T-local as different targets.

The procedure table materially improves the prior draft by separating LOND, LORD/LORD++, alpha-investing, SAFFRON and ADDIS guarantees and their conditions. The cited primary texts support the central distinctions:
- Javanmard–Montanari define FDR and mFDR separately; LOND's Theorem 2.1 gives both under a conditional bound given the previous discovery count; the harmonic-adjusted LOND result in Theorem 2.7 gives FDR under arbitrary p-value dependence; LORD's mFDR result and its FDR-at-discovery-time result are distinct.
- SAFFRON's Theorem 1 gives mFDR under conditional super-uniformity, and its FDR result additionally requires independence of null p-values from one another and non-nulls plus monotonicity.
- ADDIS distinguishes conditionally uniformly conservative nulls for mFDR from the additional independence/monotonicity conditions for its FDR result.
- Fisher's positive-dependence result is for LORD and SAFFRON (and alpha-investing as a SAFFRON special case), under conditional super-uniformity, conditional PRDS and relaxed monotonicity, with fixed-time FDR control.

References checked:
- Javanmard & Montanari, arXiv:1502.06197: https://arxiv.org/abs/1502.06197
- Ramdas et al., SAFFRON, PMLR 80 (2018): https://proceedings.mlr.press/v80/ramdas18a.html
- Tian & Ramdas, ADDIS, NeurIPS 2019: https://proceedings.neurips.cc/paper/2019/hash/1d6408264d31d453d556c60fe7d0459e-Abstract.html
- Fisher, arXiv:2110.08161: https://arxiv.org/abs/2110.08161

**R2-F01 — the positive/local-dependence explanation is imprecise.** Draft 03 §4.4.2 says that under Fisher [F21], “local” means each p-value is independent of the information used to set its own threshold. That is not the theorem's general condition. Fisher's result assumes conditional super-uniformity with respect to a specified filtration, conditional PRDS, and relaxed monotonicity. Independence of earlier batches from a current test statistic is described separately as one *planning-ahead construction* that can make conditional super-uniformity easier to establish; it is not the definition of the positive/local-dependence result. The current wording conflates the theorem's assumptions with one sufficient way to satisfy a conditional-validity requirement. Correct before Owner selection.

**R2-F02 — contradiction in the arbitrary-dependence summary.** Draft 03 §4.4.1 and the P2b row correctly state that harmonic-corrected LOND controls FDR under arbitrary dependence. But §4.4.3 then says P1 is “the only procedure whose within-cycle structure is covered by a stated arbitrary-dependence result.” That is internally inconsistent: the same draft has already identified the arbitrary-dependence LOND result. Clarify that P1 has the simple within-cycle Holm/FWER construction, while the harmonic-corrected LOND alternative is a distinct online FDR route with its own sequential assumptions and potentially greater conservatism. Do not retain “only procedure” as written.

**R2-F03 — adaptive hypothesis selection must be mapped to the exact online theorem.** Javanmard–Montanari describe hypotheses arriving sequentially and explicitly discuss hypotheses chosen based on previous decisions; their threshold functions, however, are defined in terms of prior rejection decisions. Draft 03 S7 permits confirmatory feedback through prior terminal outcomes, which may contain more than binary rejections (for example p-values, effect estimates and other outcome information). The draft correctly labels applicability NOT PROVEN in §4.4.3, but the P2b row should not imply that any S7 rule using all prior outcome fields is covered by LOND/LORD/SAFFRON results. State which past information may select the next hypothesis under each candidate procedure, and retain an explicit unresolved condition where the theorem does not cover the proposed selection rule. Fresh data alone does not establish a theorem's selection assumptions.

### 2.2 P4 / e-process — ACCEPTED

Draft 03 no longer treats optional-stopping validity as permission to reuse observations for adaptively selected hypotheses. This is the correct conservative position. The e-LOND paper does prove FDR control under arbitrary dependence among e-values, but explicitly states that its online hypotheses are not assumed to be adaptively or adversarially chosen. The draft identifies this limitation and does not claim that e-LOND resolves the proposed S7 feedback. A future reuse design would need its own validity argument.

Sources:
- Ramdas et al., *Game-Theoretic Statistics and Safe Anytime-Valid Inference*: https://doi.org/10.1214/23-STS894
- Xu & Ramdas, *Online multiple testing with e-values*, PMLR 238 (2024): https://proceedings.mlr.press/v238/xu24a.html

### 2.3 Simulation versus formal validity — ACCEPTED

Draft 03 §§4.8 and 8 correctly classify A-6/A-7 as empirical diagnostics only, state that passing finite synthetic simulations does not prove conditional super-uniformity under the unknown market null, and retain failed calibration as a stop condition. The sign-randomised EXP-0002 `null` mode is not represented as a proven null DGP. This resolves the prior overclaim at proposal level.

### 2.4 Discovery provenance and fingerprints — ACCEPTED WITH A LINEAGE CLARIFICATION

Draft 03 §5.2 materially improves discovery provenance: the proposal binds the discovery manifest to hashes of bytes read, producer/code identity, loader/contract identity and territory; it distinguishes discovery provenance from confirmatory run provenance. It correctly distinguishes assigned sequence identifiers from computed content fingerprints and describes append-only retention.

**R2-F04 — C9 and I-5 need one consistent overlap rule.** C9 says discovery and confirmation input manifests are disjoint at the declared window granularity, while I-5 allows trailing-history feature inputs to overlap earlier data. Because the manifest is proposed to record every artifact and time range actually read, these statements can conflict unless the proposal distinguishes (a) outcome-bearing observations that must be disjoint, (b) declared historical lookback/covariate inputs that may overlap, and (c) any data that influenced hypothesis selection. Define exactly which classes may overlap and how C9 checks them. Do not weaken the no-peeking invariant.

### 2.5 Identifier semantics — ACCEPTED

Draft 03 §5.1 and §5.1.1 correctly separates sequence/event identifiers from content fingerprints. The change table and append-only lineage preserve earlier attempts rather than rewriting them. No persistence mechanism is selected.

## 3. P1 / Holm cross-cycle argument — ACCEPTED WITH CONDITIONS

The alpha-spending plus within-cycle Holm argument is sound in principle:
- each cycle's α_k is fixed before that cycle's confirmatory data are inspected;
- the within-cycle p-values are valid conditional on the complete pre-confirmation history and selected family;
- Holm gives strong within-cycle FWER control without requiring independence among p-values;
- the predeclared allocation satisfies Σα_k ≤ α, so a union bound controls the probability of any false confirmation over the sequence.

The original Holm paper defines strong protection for every combination of true hypotheses. Its abstract and formal definition are available at https://www.ime.usp.br/~abe/lista/pdf4R8xPVzCnX.pdf. This review independently checked that source, rather than relying only on a secondary description.

This remains a conditional mathematical argument, not evidence that the current EXP-0002 bootstrap p-value satisfies the required validity premise.

## 4. Procedural deviation — public literature retrieval

R2's report discloses that Claude retrieved public papers despite the task's literal restriction “do not access ... networks,” interpreting it as excluding runtime/exchange/Lab networks. The task also required checking statistical guarantees against primary literature, creating an instruction conflict. The report did not conceal the action. The only described external access was retrieval of public papers; no market, private, runtime, exchange, Lab or Production resource was accessed.

This reviewer also consulted public copies of the cited statistical papers to independently check the theorem statements. That too is external network access under a strict literal reading. No other network access was performed.

**Disposition:** this is a documented procedural deviation, not silently waived by this review. The Owner should decide whether the narrow public-literature retrieval is accepted as within the intended meaning of the task restriction, or whether future tasks must obtain explicit permission before any external retrieval. No further external retrieval is necessary for the bounded corrections listed here.

## 5. Required bounded follow-up

A narrow append-only Draft 04 should:
1. correct the Fisher positive/local-dependence description: conditional super-uniformity + conditional PRDS + relaxed monotonicity; distinguish the separate planning-ahead independence construction;
2. reconcile the statement that P1 is the only arbitrary-dependence route with the harmonic-corrected LOND result already described under P2b;
3. map S7's permitted feedback to the exact prior-information/selection assumptions of each online procedure; keep applicability NOT PROVEN where the theorem does not cover the proposed adaptation;
4. reconcile C9 and I-5 by separating outcome-bearing data, declared lookback/covariate inputs and hypothesis-selection data, without weakening no-peeking.

No inferential target, procedure, alpha/q value, persistence mechanism, access-control policy, window plan, scheduler, compute budget, risk limit, architecture or production path is selected. Draft 03 remains PROPOSED / NOT APPROVED. No implementation authorization is implied.

## 6. Verdict

**PASS WITH LIMITATIONS — R2 resolves the five requested correction groups at proposal level. Draft 03 is materially stronger and is close to an Owner-decision package, but the four bounded technical clarifications in §5 should be completed first. The public-literature retrieval deviation remains explicitly Owner-disposed.**