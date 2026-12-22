# V3-RESEARCH-ARCH-001-R6 — adaptive research capability and discovery limits

**Task ID:** V3-RESEARCH-ARCH-001-R6  
**Date issued:** 2026-12-22  
**Issued by:** ChatGPT (architectural integrator, within DL-016)  
**Priority:** P0  
**Status:** OPEN — documentation/evidence only  
**Task branch/base:** `task/V3-RESEARCH-ARCH-001-R6-adaptive-research-capability`, created from review ref `review/V3-RESEARCH-ARCH-001-R5-independent-review` at `cea053e4ede7e9b9b37bc965fc36587adfcd5ff9`.

## Objective

Prepare Draft 0.7 as an append-only, non-binding revision of the autonomous research workflow proposal. Incorporate the Owner's clarified strategic intent: Pi Shadow V3 is primarily an autonomous research and knowledge-discovery system; strategies and bots are downstream consumers of scientifically validated knowledge, not the design objective that constrains research.

The proposal must explain how the research capability can adapt and improve as evidence, market conditions, data availability/quality, methods, technology and computational capabilities change, while preserving all accepted governance and evidence boundaries. It must distinguish a bounded first vertical slice from a permanent ceiling on future research capability.

This is a documentation/evidence task. It does not approve Draft 0.7, settle any Owner-reserved matter, or authorize implementation.

## Source and context

Use the following repository material on the exact source ref below, plus only the directly relevant governing documents and decisions:

- Draft 0.6: `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_06.md`.
- R5 independent review: `reviews/V3-RESEARCH-ARCH-001-R5-INDEPENDENT-REVIEW.md`.
- R5 completion report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R5-REPORT.md`.
- R5 task: `handoffs/chatgpt_to_claude/V3-RESEARCH-ARCH-001-R5_2026-12-22_lord-selection-evidence-label.md`.
- `PROJECT_INSTRUCTIONS.md`, `PISHADOW_V3.md` §§1–7, `CLAUDE.md` §§1–9, and relevant entries in `DECISION_LOG.md`.
- Relevant decisions: DL-016, DL-017, DL-018, DL-020, DL-021 and DL-027. Do not rely on DL-029; it remains NOT VERIFIED and absent from the canonical decision log.
- Owner's strategic clarification in the current ChatGPT session dated 2026-12-22: the research engine is the primary product; a bot is a consequence of good research, not its goal. The system should be capable of discovering things not anticipated in its initial rules and of identifying when its own methods, assumptions or limits need revision. This clarification establishes strategic intent, not approval of a particular architecture, persistence model, access policy, inferential procedure, resource budget or production workflow.

**Exact starting ref:** `review/V3-RESEARCH-ARCH-001-R5-independent-review` at `cea053e4ede7e9b9b37bc965fc36587adfcd5ff9`. Record the exact commit used for the work before inspecting files. If the branch head has moved, stop and report the new head and whether it is a safe fast-forward continuation; do not overwrite concurrent work.

## Required treatment

### 1. Research engine is primary

- State clearly that the research engine's purpose is to discover, formulate, investigate, validate and accumulate reliable knowledge about markets.
- Strategies and bots are downstream consumers of validated knowledge, after the separate economic-evaluation stage. They must not determine or artificially narrow what the research engine is allowed to investigate.
- Research quality, validity, reproducibility, lineage, usefulness and the ability to learn from negative or inconclusive results are more fundamental than the number of strategies/bots produced.
- Preserve the separation: scientific research/validation → economic evaluation → strategy/bot construction → Human Approval. No automatic process crosses the production gate.

### 2. Adaptivity across changing conditions

Describe the system's intended capacity to detect and respond to material changes in:
- market regimes and observed phenomena;
- data availability, coverage, quality, semantics and producer reliability;
- useful features, feature combinations, representations and candidate families;
- research hypotheses, test designs and methods;
- relevant technologies, tools and computational capabilities or constraints;
- accumulated positive, negative, inconclusive, failed and invalidated knowledge.

Do not turn this list into a closed taxonomy or fixed exhaustive grammar. It is illustrative, and the proposal must preserve the ability to discover categories not anticipated in advance.

### 3. Initial bounded grammar is not a permanent ceiling

- Explain why a bounded, countable discovery grammar may be a pragmatic first implementation boundary for reproducibility and inferential control.
- Explicitly state that this first-slice boundary is not evidence that open-ended or newly generated discovery spaces are permanently out of scope.
- Describe a non-binding capability for the system to identify a gap in its current grammar, formulate candidate extensions or alternative research methods, and gather appropriate evidence to compare them.
- Do not claim that open-ended discovery is already solved or proven feasible. Preserve the existing NOT PROVEN / NOT VERIFIED status where evidence is absent.
- Do not silently enlarge the active hypothesis family, inferential family, protocol scope or confirmation procedure as a side effect of discovering a new candidate.

### 4. Territory and candidate-market discovery

Reconcile adaptability with the accepted territory authority precisely:
- DL-018 remains binding: observation-aware reads must use `get_observation_territory()` as the sole authority and preserve `loaded_symbols ⊆ global_observation_territory`; protocol scope can only be a subset.
- DL-021 distinguishes broader acquisition/archive discovery or one-off diagnostic inspection from data that feeds protocol observations. Do not widen that decision.
- The system may identify or propose potentially relevant markets/instruments beyond the current observation territory from already available metadata/catalogue evidence or other explicitly permitted non-observation sources.
- **Discovery of a candidate is not permission to read its market data or include it in observations.** No new symbol becomes readable, eligible for a protocol, or part of the global manifest through autonomous inference.
- Any proposed change to global observation-territory membership remains subject to the Owner's authority and the evidence/approval process under the existing decisions. Do not design or authorize an automatic expansion mechanism.

### 5. Self-improvement and knowledge accumulation

Describe, at proposal level, a traceable loop such as:
1. detect a limitation, anomaly, coverage gap, failure mode or opportunity for better research;
2. formulate explicit alternative explanations, candidate methods or bounded extensions;
3. identify what evidence is permitted and sufficient to compare them;
4. evaluate alternatives without contaminating confirmatory evidence or reusing outcomes as proof of the method that generated them;
5. preserve results, including failed, negative, inconclusive and rejected alternatives, with source and lineage;
6. formulate a recommendation and its uncertainty/limitations;
7. route any Owner-reserved change for explicit decision before it becomes active.

This is a conceptual capability, not a new ledger, registry, persistence layer, scheduler or implementation design. Reuse existing records and capabilities where possible; do not invent a new source of truth.

### 6. Distinguish constraint classes

Add a clear classification that prevents current design choices from being mistaken for immutable principles. At minimum distinguish:
- **Accepted safety/governance invariants:** evidence/provenance integrity; privacy and security; the global observation-territory authority and subset invariant; no silent DSL semantic substitution; scientific/economic/production separation; Human Approval and `approve.py` as the sole production gate; no automatic deployment.
- **Current bounded-slice design choices or assumptions:** grammar-bounded initial discovery; current candidate-generation approach; one-command/cycle framing; presently described workflow stages. Their future suitability may be evaluated with evidence, but they are not automatically changed by the research engine.
- **Owner-reserved or unresolved choices:** inferential target/procedure/alpha and S7 policy; persistence/source of truth; access-control and guarded-data decisions; territory membership/expansion; scheduling/unattended operation; compute/resource budget; confirmation-window policy; architecture or policy changes. Keep each existing status and do not resolve it.

Do not label every current restriction a hard safety invariant. Conversely, do not portray a genuine accepted safety/governance invariant as a routine optimization knob.

### 7. Anti-circularity and authority

- The system may critique and propose improvements to its own methods, assumptions and research constraints, but it cannot validate a method solely by using evidence produced under that same unverified method.
- Separate exploratory evidence from confirmatory evidence; preserve the Draft 0.6 safeguards and all statistical caveats.
- Discovery cannot self-authorize data access, territory expansion, new persistence/source-of-truth mechanisms, changes to accepted policy, or production actions.
- The system may recommend a change; the appropriate Owner decision remains necessary for reserved matters.
- No recommendation, research result, confidence score or bot output is Human Approval.

### 8. Preserve existing scientific caveats

Carry forward Draft 0.6's inferential limitations without weakening or silently resolving them, including:
- LORD and other online-method selection scopes marked NOT VERIFIED;
- LOND paper-level discussion not a verified theorem scope and not a permission;
- S7-b NOT PROVEN; P1 premise NOT PROVEN; P3 no confirmatory feedback;
- block-bootstrap p-value validity under real-market dependence NOT PROVEN;
- unresolved p-value validity, theorem/filtration, data-window, persistence, guarded-access and other Owner-reserved decisions;
- R2 public-literature retrieval deviation and DL-029 discrepancy remain unresolved/Owner-reserved as recorded.

Correct the non-blocking R5-F01 editorial typo in the opening cross-reference of Draft 0.7 so it identifies the R5 report correctly. Do not modify Draft 0.6 or earlier drafts/reports.

## Scope and deliverables

Claude may add only:
1. `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_07.md` — full append-only Draft 0.7, based on Draft 0.6, status **PROPOSED — NOT APPROVED**, non-binding.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R6-REPORT.md` — completion report with exact source ref, changes, evidence, actual commands, limitations and remaining risks.

Do not modify Drafts 01–06, earlier reports/reviews, decision log, code, tests, configuration, data, results, registry, manifest, protocol, loader, runtime or other project files. ChatGPT will update the existing state/task records after independent review if warranted.

## Restrictions

- Documentation/evidence only. No implementation, tests, benchmarks or runtime experiments.
- No external web search, literature retrieval, network retrieval or external service access. Use only repository material and the Owner clarification reproduced in this task.
- No market-data access, collectors, protocols, binary artifacts, guarded/holdout months, Lab, databases, exchanges, services, runtime or Production.
- No hypothesis registration, access-log changes, data-access or access-control work.
- No V2 readers, workers, feature stores, downstream readers or other V2 runtime components; no collector migration (DL-020 / DL-027).
- Do not change any accepted decision or safety invariant, select an inferential target/procedure/alpha/q/S7 policy, decide persistence/source of truth, expand territory, decide access control, schedule unattended operation, set compute budgets, or authorize production.
- Do not add a new ledger, registry, persistence mechanism, source of truth, abstraction or process.
- Preserve public-repository restrictions in `PISHADOW_V3.md` §6. Review the complete staged diff before committing. Never publish secrets, private paths, internal addresses, host/account names or sensitive infrastructure details.
- Do not overwrite any existing handoff or historical evidence.

## Acceptance criteria

1. Draft 0.7 states that the research engine is primary and bots/strategies are downstream consumers, without making bot production the research objective.
2. Adaptivity covers changing markets, data quality/availability, methods/features, technology/compute and accumulated knowledge without making the examples a closed list.
3. The bounded first-slice grammar is explicitly not a permanent ceiling; possible extension is evidence-led and does not silently change the active inferential family.
4. Candidate-market discovery beyond the current territory is clearly separated from permission to read data or add observation symbols; DL-018 and DL-021 are accurately preserved.
5. The self-improvement loop preserves lineage and negative/inconclusive outcomes, avoids circular self-confirmation and does not create a new persistence mechanism.
6. Accepted invariants, current design assumptions and Owner-reserved choices are clearly distinguished without promoting proposals into decisions.
7. No self-authorized data access, territory expansion, policy/persistence change or production action is introduced.
8. All Draft 0.6 scientific caveats and unresolved statuses are preserved; no statistical or Owner-reserved decision is invented.
9. R5-F01's editorial cross-reference is corrected in Draft 0.7 only.
10. Draft 0.6 and all earlier drafts/reports/reviews remain byte-for-byte unchanged; Claude's completion adds exactly the two expected new files.
11. The report records exact source and completion refs, actual commands, full diff checks, privacy scan results, and states plainly that no tests were run and no prohibited access occurred (only where actually observed/reported).

## Required verification

- Record the actual source branch and commit before inspection; compare against the task's base and report any concurrent changes.
- Read only the sources listed above and directly relevant governing sections/decisions.
- Review Draft 0.6 → Draft 0.7 as a complete diff. Check each acceptance criterion explicitly.
- Verify Drafts 01–06 and earlier reports/reviews are unchanged at the completion commit (blob SHA comparison or equivalent).
- Confirm the completion commit adds only Draft 0.7 and the R6 report; preserve the task and state files already on the task base.
- Run the repository's bounded public-document privacy scan on the two new files and inspect the complete staged diff.
- No tests are required or authorized. Report **Not run**; do not claim testing or runtime validation.
- Push the task branch so the report and deliverables are visible on GitHub. Do not modify `main` or `development/v3-build`.
