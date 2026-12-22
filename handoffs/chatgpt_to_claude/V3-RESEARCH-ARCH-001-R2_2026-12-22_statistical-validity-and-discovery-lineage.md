# V3-RESEARCH-ARCH-001-R2 — Statistical validity and discovery lineage corrections

**Task ID:** V3-RESEARCH-ARCH-001-R2  
**Date issued:** 2026-12-22  
**Issued by:** ChatGPT (within the Owner-approved bounded architecture project)  
**Priority:** P0

## Objective

Make a narrow, append-only correction to Draft 02 so the inferential claims, simulation evidence and candidate provenance are technically precise. This remains a non-binding architecture proposal. The system's goal remains autonomous market research: the system, not a human researcher, should discover candidate phenomena and generate falsifiable hypotheses within Owner-approved boundaries.

## Source and context

- R1 Draft 02: `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_02.md`
- R1 completion report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R1-REPORT.md`
- R1 independent review: `reviews/V3-RESEARCH-ARCH-001-R1-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-R1-independent-review`, commit `aa579b0b212fcee99f7344e01a8ea8b72ffba10e`.
- Source ref for this task: `task/V3-RESEARCH-ARCH-001-R1-sequential-inference`, commit `d6b51920d56797d5680ff24640144cf3cbe2b4ab`.
- Current source branch at review: `development/v3-build`, commit `53e63f9bfcfd5bea0061885a1238e953abba37ad`.

## Required corrections

1. **Separate FDR and mFDR.**
   - Define classical FDR and modified FDR (ratio of expectations) separately.
   - For each online procedure family named (e.g. alpha-investing, LORD, SAFFRON, ADDIS), state only the guarantees and dependence/adaptivity assumptions supported by the relevant published result.
   - Distinguish conditional super-uniformity, independence, positive/local dependence and arbitrary dependence; do not imply these are interchangeable.
   - Keep the choice of inferential target and procedure OWNER-RESERVED.

2. **Qualify anytime-valid / e-process alternative.**
   - Explain that optional-stopping validity requires a valid e-process/e-value construction under a stated filtration and null model.
   - Do not imply that e-process terminology alone permits arbitrary reuse of the same observations across adaptively selected hypotheses.
   - State that any reuse design needs a specific proof covering selection, dependence, filtration and repeated looks. No such design is selected or implemented.

3. **Separate simulation diagnostics from formal validity.**
   - Retain A-6/A-7 only as empirical calibration/stress-test criteria.
   - State explicitly that finite synthetic simulations cannot prove conditional super-uniformity under the unknown real-market null or establish a formal FWER/FDR guarantee.
   - Formal guarantees remain conditional on a justified p-value/e-value validity argument. A failed calibration is a stop condition; a passed simulation is not proof.
   - Do not invent a null generator or claim that EXP-0002's sign-randomised mode is automatically a valid null for the full selection/data-generating process.

4. **Complete discovery-side provenance.**
   - Bind each cycle/candidate to immutable discovery input identity: artifact hashes or another demonstrably immutable data-version fingerprint, producer/code commit, and relevant data-contract/loader identity.
   - Ensure `cell_id` changes if the discovery input bytes or relevant producer semantics change; a date range/window label alone is insufficient.
   - Preserve the separation between discovery provenance and confirmatory run provenance.
   - Do not choose a persistence mechanism or add a new registry/ledger.

5. **Correct identifier semantics.**
   - Distinguish unique sequence/event IDs (e.g. monotonic `cycle_id`, per-spec `attempt_no`) from content fingerprints/hashes.
   - Correct the claim that every identifier is content-derived.
   - State exactly which content changes require a new fingerprint or identity and how append-only lineage preserves earlier attempts.

## Scope and deliverables

Create only two new files:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_03.md` — full append-only revision; preserve Draft 01 and Draft 02 unchanged; remain **PROPOSED / NOT APPROVED**.
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R2-REPORT.md` — source evidence, literature references, changes, limitations and verification.

No other file changes.

## Restrictions

- Evidence and documentation only. No code, tests, configuration, data, result, registry, manifest, protocol or runtime changes.
- Do not execute collectors or protocols; do not access market data, binary artifacts, guarded/holdout months, Lab, databases, services, networks, exchanges, runtime or Production.
- No hypothesis registration, access-log changes or access-control work.
- Do not modify EXP-0001, EXP-0002, ABS-H2 or any existing protocol or historical result.
- Do not use V2 readers, workers, feature stores, downstream readers or other V2 runtime components. No collector migration.
- Do not choose an inferential target, procedure, alpha/q, window plan, persistence/source of truth, access-control policy, scheduler, compute budget, risk limit or production path.
- Preserve `get_observation_territory()` as the sole territory authority; no observation reads are required or authorized.
- Keep scientific validation, economic evaluation and production decisions separate. No PF/ROI selection, production approval or deployment.
- Follow public-repository restrictions in `PISHADOW_V3.md` §6.

## Acceptance criteria

- FDR and mFDR are distinct targets, with accurately stated procedure assumptions and guarantees.
- P4 does not imply unrestricted reuse or adaptivity.
- A-6/A-7 are explicitly empirical diagnostics, not proofs of formal validity.
- The null mode is not represented as a proven null DGP.
- Candidate/cycle identity commits to immutable discovery input and producer provenance.
- Sequence IDs and content fingerprints are distinguished consistently.
- Owner-reserved decisions remain open; no implementation authorization is implied.
- Draft 01 and Draft 02 are unchanged; only the two expected new files are added.
- The report states the exact source ref, actual commands, external literature consulted, limitations, and explicitly confirms no code/tests/data/guarded access/runtime/Lab/DB/network/Production activity.

## Required verification

- Record the exact source branch/ref before inspection.
- Check every statistical guarantee against primary literature or a high-quality technical review; cite the exact result and its assumptions in Draft 03.
- Recheck only the sections and sources relevant to the five corrections.
- Review the full two-file diff and run the public-repository privacy scan.
- Report actual commands and findings. Do not claim tests were run.