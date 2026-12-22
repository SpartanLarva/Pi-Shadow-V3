# V3-RESEARCH-ARCH-001-R1 — Adaptive multiplicity and research-record lineage

**Task ID:** V3-RESEARCH-ARCH-001-R1
**Date issued:** 2026-12-22
**Issued by:** ChatGPT (within the Owner-approved bounded architecture project)
**Priority:** P0

## Objective

Revise the non-binding autonomous research workflow proposal so that its scientific error-control strategy remains valid across repeated adaptive research cycles, and so every scanned candidate, emitted hypothesis, execution and terminal outcome has an unambiguous lineage. Clarify the guarded-confirmation boundary without changing access-control behavior or consuming protected data.

## Context

The first proposal and report are:
- `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_01.md`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-REPORT.md`

The independent review is:
- `reviews/V3-RESEARCH-ARCH-001-INDEPENDENT-REVIEW.md` on branch `review/V3-RESEARCH-ARCH-001-independent-review`, commit `558c8a51c220a8c166250e19f083e7a63c89a5bf`.

The reviewed proposal's S7 feedback adapts later scan emphasis based on prior outcomes. It proposes Holm over the emitted family within each cycle and a cumulative count across cycles, but does not define a procedure that controls error over the adaptive sequence. A cumulative count alone is not a multiple-testing correction. The current EXP-0002 Holm implementation covers four variants in one run only; it is not evidence of cross-cycle control.

The first draft also requires a persistent record for every scanned candidate (S2) and a terminal outcome for every emitted hypothesis (S6), while its persistence alternatives discuss only the Outcome Record. Finally, generated specs must not be assumed to have authority to read guarded months: the current loader requires a registered hypothesis ID and the existing registration path requires a committed, clean hypothesis file. Access-control decisions remain Owner-reserved.

## Scope

1. Produce a new, append-only revision:
   - `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_02.md`
   - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R1-REPORT.md`
   Do not overwrite or delete Draft 01 or the original report.
2. Resolve review finding F-01:
   - State the exact inferential objective (e.g. global family-wise error control, or another explicitly justified target).
   - Define the complete confirmatory testing family across cycles, including what counts as a test and how all emitted/failed/insufficient candidates are counted.
   - Explain why ordinary per-cycle Holm plus a cumulative counter is or is not sufficient. Do not claim it is sufficient without a valid argument.
   - Compare credible procedures for repeated/adaptive cycles (for example, preallocated alpha spending with within-cycle correction, or an appropriate online/sequential method). Explain assumptions, trade-offs, stopping rules and the treatment of adaptive S7 feedback.
   - Define whether confirmation windows can be reused, revisited or repeatedly inspected. If not, specify a no-reuse/no-peeking invariant. If a valid design permits reuse, explain the statistical control.
   - If the evidence does not justify selecting one method, present the bounded alternatives and leave the choice explicitly Owner-reserved. Do not silently choose an inferential policy.
3. Resolve review finding F-02:
   - Define the lifecycle identity and lineage between a scanned grammar cell/candidate, emitted frozen hypothesis spec, execution attempt/run and terminal outcome.
   - Clarify whether candidate records and terminal outcomes share one record model/store or are linked records; identify the minimal required fields and conservation checks.
   - Do not assume multiple persistence mechanisms. Keep source-of-truth/persistence choices Owner-reserved where required.
4. Clarify review finding F-03:
   - Show the exact current boundary between generated spec emission, legacy hypothesis registration and guarded loader calls.
   - Separate synthetic/discovery-only work that can proceed without guarded months from confirmation work that remains blocked pending Owner decisions.
   - Do not wire Phase 1A/1B, change loader/registry code, register anything or access guarded data.
5. Preserve F-04: explicitly state that DL-029 is referenced but absent from the inspected canonical DECISION_LOG.md. Do not add or infer an Owner decision. Identify the minimum Owner-confirmed documentation reconciliation required before relying on it.
6. Re-check the scientific claims in the first draft against the cited current source, but do not broaden into a repository-wide audit.

## Restrictions

- Evidence and design only. No code, tests, configuration, data, result, registry, manifest, or protocol changes.
- Do not execute collectors or protocols; do not access raw market data, binary artifacts, Lab, databases, services, networks, exchanges, runtime or Production.
- Do not access or consume guarded/holdout months. No hypothesis registration or access-log changes.
- Do not modify EXP-0001, EXP-0002, ABS-H2 or any existing protocol or historical result.
- Do not use V2 readers, workers, feature stores, downstream readers or other V2 runtime components. No collector migration.
- Do not select or approve a new persistence/source-of-truth mechanism, access-control policy, alpha policy, risk limit, compute budget, scheduler or production path on the Owner's behalf.
- Preserve the territory invariant: every observation read remains within `get_observation_territory()`.
- Keep scientific evidence, economic evaluation and production decisions separate. No PF/ROI-based selection and no automatic production approval/deployment.
- Keep the revision marked PROPOSED / NOT APPROVED. No implementation authorization is implied.

## Expected deliverables

1. `architecture/V3_AUTONOMOUS_RESEARCH_WORKFLOW_DRAFT_02.md` — full revised proposal, with changes from Draft 01 clearly identified.
2. `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R1-REPORT.md` — evidence, alternatives, source locators, limitations, and explicit disposition for F-01 through F-04.
3. No other files.

## Acceptance criteria

- The proposal does not claim that a cumulative count alone controls repeated/adaptive multiplicity.
- The inferential objective, family definition, cross-cycle control, adaptivity assumptions, stopping and confirmation-window reuse rules are explicit, or the unresolved Owner decision is clearly bounded.
- The proposal distinguishes candidates, hypothesis specs, runs/attempts and terminal outcomes with traceable identifiers and conservation rules.
- The generated-spec → registration → guarded-loader boundary is accurate and does not imply autonomous protected-data access is already possible.
- No guarded data is accessed and no access-control behavior is changed.
- DL-029 remains labelled NOT VERIFIED / absent from the canonical decision log until reconciled by the Owner.
- All existing safety, territory, V2 exclusion, no-production and evidence-lineage boundaries are preserved.
- Draft 02 is PROPOSED / NOT APPROVED and contains no implied Owner decision.
- Only the two expected new files are added; Draft 01 and the original report remain unchanged.

## Required verification

- Record the exact source branch/ref and commit before inspection.
- Re-check only the relevant current source functions and the first draft/review findings.
- For each proposed multiplicity procedure, state the inferential claim and assumptions; do not present a named method as automatically valid without mapping it to the adaptive workflow.
- Review the full diff and scan the two new files for public-repository restrictions.
- Report actual commands and findings. State explicitly: no tests/code run, no guarded data or raw/binary data accessed, no runtime/Lab/DB/network/Production access.
