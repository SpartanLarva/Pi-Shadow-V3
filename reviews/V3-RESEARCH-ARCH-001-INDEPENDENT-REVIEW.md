# V3-RESEARCH-ARCH-001 — Independent review

**Review date:** 2026-12-22  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-autonomous-research-workflow`  
**Reviewed commit:** `5ae37eb17bfe440ee77ef95fa7da48b3ef5b80e1`  
**Source ref claimed by report:** `6ae1966e2170449efc0b7d012e9c66fa6ff4518e`  
**Development branch:** `53e63f9bfcfd5bea0061885a1238e953abba37ad`  
**Main:** `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`  
**Verdict:** **PASS WITH LIMITATIONS — EVIDENCE REPORT ACCEPTED; ARCHITECTURE DRAFT REQUIRES REVISION BEFORE OWNER DECISION**

## Recovery receipt

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- Reviewed branch HEAD: `5ae37eb17bfe440ee77ef95fa7da48b3ef5b80e1`.
- Active architectural thread: first autonomous market-research workflow.
- Next action: issue R1 to resolve sequential/adaptive multiple-testing control and clarify candidate/outcome persistence and guarded-window registration.
- Material blocker: the draft's current multiple-testing description does not establish error control across repeated adaptive cycles. It must not be approved or implemented as written.

## Evidence inspected

- GitHub refs for the task branch, `development/v3-build`, and `main`.
- Complete commit comparison from source ref `6ae1966e2170449efc0b7d012e9c66fa6ff4518e` to reviewed commit: exactly two added files, the Channel B report and architecture draft.
- Complete Channel B report and architecture draft.
- Channel A task and current `NEXT_ACTIONS.md` / `DECISION_LOG.md` on the task branch.
- Targeted current source at `development/v3-build`: `protocols/exp0002_primary.py`, `exp0002_events.py`, `exp0002_power_table.py`, `exp0002_independent_check.py`, `data_contract/loader.py`, `registry/register_hypothesis.py`, and `data_contract/observation_territory.py`.
- No code or tests were run. No raw data, binary artifacts, Lab, database, network, exchange, runtime or Production was accessed.

## Findings

### F-01 — Adaptive repeated-cycle multiplicity control: MAJOR / REVISION REQUIRED

The draft correctly identifies multiplicity as a central scientific risk and proposes Holm correction over the full emitted family within a cycle. It also says a cumulative count is maintained across cycles. However, **a cumulative count stored in each spec does not itself control family-wise error across cycles**.

S7 adaptively changes the next scan emphasis using prior S6 outcomes. This makes later tested families dependent on earlier results. Running ordinary Holm separately within each cycle, while recording a cumulative number, does not establish a global error guarantee over the full adaptive sequence. The draft does not define whether:
- the confirmatory family is global across all cycles or local to each cycle;
- a cycle-level alpha budget is allocated before the cycle;
- alpha is spent across cycles under a predeclared schedule;
- an online/sequential multiple-testing procedure is used; or
- confirmation windows may be reused or repeatedly inspected.

This is not a request to choose a particular method prematurely. R1 must define the inferential target (for example, global FWER versus an explicitly chosen alternative), state the assumptions, compare credible procedures for adaptive cycles, and define the exact family/denominator and stopping/reuse rules. If the evidence is insufficient to select one, present the bounded alternatives and leave the method explicitly Owner-reserved. Until then, criterion 6 and the proposed feedback loop are not scientifically complete.

Source check: `exp0002_primary.py` applies Holm to its four variants in one run. That implementation is a valid source of the existing single-run idiom, but it does not demonstrate control across a sequence of adaptive research cycles.

### F-02 — Candidate records versus terminal outcome records: MODERATE

S2 requires one persistent record for every scanned grammar cell, including cells not promoted. S6 requires a terminal outcome for every emitted hypothesis. §8 C compares persistence options only for the “Outcome Record”. The draft does not say whether candidate records and terminal outcomes share one record model/store, are linked records, or have separate lifecycle and conservation counts.

R1 must define the minimum distinction and lineage between:
- scanned cell/candidate;
- emitted frozen hypothesis spec;
- execution attempt/run;
- terminal scientific outcome.

Do not create multiple stores by default. State whether one append-only record can cover these lifecycle states, and preserve the Owner-reserved source-of-truth decision.

### F-03 — Generated hypothesis registration and guarded confirmation reads: MODERATE / OWNER GATE

The report correctly verifies that `register_hypothesis.py` registers a committed, clean hypothesis file and appends to the legacy registry, while existing protocol calls do not pass `hypothesis_id`. The loader requires a matching registered ID for months from 2026-08 onward. The draft proposes generated specs and guarded confirmation reads but does not define a currently authorized end-to-end handoff from generated spec → registration → loader call.

This is correctly listed among Owner-reserved access-control decisions and guarded-window consumption. It must remain a hard gate, not be treated as a routine implementation detail. R1 should show the exact unresolved interface and identify which synthetic/discovery-only work can proceed without consuming guarded data. Do not wire Phase 1A/1B or alter the loader in this revision.

### F-04 — DL-029 is not present in the canonical decision log: DOCUMENTATION DISCREPANCY

The report's warning is correct: the task branch's `DECISION_LOG.md` does not contain a DL-029 entry, although the task and `NEXT_ACTIONS.md` cite it. The draft does not depend on DL-029 to authorize a retrofit and expressly says existing protocols are untouched, so this does not invalidate the evidence work. However, project state must not cite a missing accepted decision as if it were recorded. This review does not create or infer a decision. The discrepancy needs a separate Owner-confirmed documentation reconciliation before any future task relies on DL-029.

### F-05 — Core capability and dataflow findings: PASS WITH LIMITATIONS

Targeted source inspection supports the report's important claims:
- `get_observation_territory()` is the central membership authority and the loader checks territory before reading;
- the loader's guarded-month path requires a registered `hypothesis_id`, and its access log is written to the local registry directory;
- the legacy registration script requires a clean committed hypothesis file for the normal repository path;
- EXP-0002 contains event/placebo construction, a counts-only sufficiency step, block bootstrap, Holm over four variants, plant/null modes and sampled independent re-derivation;
- the existing protocol scripts are not an autonomous multi-stage discovery/hypothesis/orchestration loop.

The report appropriately labels the broader absence claims as bounded searches and reuses the CAPABILITY-001 classification rather than presenting it as freshly re-derived. No broader audit was performed here.

### F-06 — Scope, lineage and separation: PASS

The commit diff from the recorded source ref contains exactly the two expected new documents. The architecture draft is clearly labelled PROPOSED / NOT APPROVED. It does not claim implementation, does not authorize use of V2 readers, does not migrate collectors, does not modify existing experiment protocols or artifacts, and keeps scientific evidence separate from economic evaluation and production decisions. The stated non-execution and no-data-access limits are consistent with the work reviewed.

## Acceptance assessment

| Area | Result |
|---|---|
| Source ref and exact two-file diff | PASS |
| Bounded source evidence and explicit limitations | PASS WITH LIMITATIONS |
| Correct distinction between existing capability and absent automation | PASS |
| Autonomous discovery and hypothesis generation as the intended system objective | PASS |
| Scientific validity across adaptive repeated cycles | **REVISION REQUIRED (F-01)** |
| Candidate/spec/run/outcome lineage | REVISION REQUIRED (F-02) |
| Guarded confirmation integration | Owner gate remains OPEN (F-03) |
| Existing protocol, V2 and production boundaries | PASS |
| DL-029 source-of-truth reference | DOCUMENTATION DISCREPANCY (F-04) |

## Conclusion and next action

The Channel B evidence report is accepted as a bounded source/dataflow inventory with the limitations stated. The architecture draft is a useful first proposal and correctly places market discovery and hypothesis generation inside the system rather than requiring the Owner or ChatGPT to author each experiment.

**The architecture draft is not ready for Owner approval or implementation.** R1 must resolve F-01 and F-02, clarify F-03 without changing access-control behavior, and retain F-04 as an explicit Owner-confirmed documentation issue. The revised proposal must remain non-binding. No code, tests, guarded data access, new persistence mechanism, access-control wiring, collector migration, or existing-protocol retrofit is authorized by this review.

The review branch is separate from `development/v3-build` and `main`; neither branch is modified.
