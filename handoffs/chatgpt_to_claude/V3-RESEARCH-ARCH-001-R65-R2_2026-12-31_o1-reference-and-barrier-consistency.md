# V3-RESEARCH-ARCH-001-R65-R2 — O-1 reference selector and DL-059 barrier consistency

**Task ID:** V3-RESEARCH-ARCH-001-R65-R2  
**Repository:** SpartanLarva/Pi-Shadow-V3  
**Task branch:** task/V3-RESEARCH-ARCH-001-R65-R2-o1-reference-and-barrier-consistency  
**Execution-start HEAD (after DL-074 and CURRENT_STATE synchronization):** be3d60537e38432edc05a97c5f21458efdb71bc2  
**Base review branch:** review/V3-RESEARCH-ARCH-001-R65-R1-independent-review  
**Authority:** DL-074, DL-073, DL-072, DL-059, DL-063–DL-071, R18/R20 and the R65-R1 independent review.

## Objective

Produce an append-only, source-consistent successor to reviews/V3-RESEARCH-ARCH-001-R65-R1-F2-F3-SUCCESSOR-CONTRACT-2.md that resolves the remaining O-1 reference-selector ambiguity and corrects the F2-D-03 description that conflicts with the accepted DL-059 restore-barrier drain protocol. This is a documentation/contract-traceability task only.

## Context

- DL-073 accepted O-1 Option B: compare a candidate digest against every other persisted generation with the same artifact_key, regardless of generation state; any differing digest triggers F5 conflict hold.
- DL-074 now explicitly selects the reference as the smallest artifact_generation_id among the differing-digest generations only. Same-digest generations are excluded from this minimum. Example: prior g1=A, g2=B, candidate A → conflict hold, reference g2.
- R65-R1 independent review finding R65-R1-IR-01: describing a restore barrier becoming open between F2's P0 and nested F5's P0 as a normal concurrent schedule contradicts DL-059. DL-059 requires admission to stop and all already-started writer transactions to finish before the barrier opens; DL-063 applies P0 to F1–F8.
- The F2/F5 atomic rollback boundary is technically sound as a defensive fail-safe and must be retained. The nested-F5 barrier refusal is not a compliant ordinary concurrency schedule under DL-059; F2-D-03 must be explicitly classified as fault injection / a deliberately violated or bypassed drain precondition.
- The equal-digest branch in §11.1 is unreachable if §11.2's reference set contains only differing-digest generations; reconcile the predicate and remove that unreachable branch.

## Scope

1. Create a full append-only successor contract file (new path; do not overwrite either original R65 contract or R65-R1 successor) that preserves unaffected content and corrects only the relevant clauses.
2. Incorporate DL-074 exactly: all-state same-key comparison; hold if any digest differs; minimum reference ID among differing-digest rows only.
3. Retain the defensive F2/F5 rollback boundary and exact public REJECTED_RESTORE_BARRIER result semantics.
4. Correct §13.2 and F2-D-03 so the interleaving is explicitly a fault-injected state / deliberate violation of the DL-059 drain precondition, not a supported two-session restore schedule. State the compliant drain protocol as the normal guarantee. Do not modify or weaken DL-059/DL-063.
5. Reconcile §11.1–§11.2 so the differing-digest predicate is defined once and no unreachable equal-digest continuation remains.
6. Preserve O-2 as BLOCKED under DL-073's strict evidence condition. Do not invent a trusted adapter, kind-contract source, registry, schema field or trust boundary.
7. Preserve O-3–O-8 and F2/F3 rss.op_result field mapping as Owner-pending. Do not convert review recommendations or drafting defaults into decisions.
8. Create a new Channel B report using the existing report template convention, with actual changed paths, commit hashes, checks performed, deviations and remaining risks.
9. Update CURRENT_STATE only for verified R65-R2 facts. Do not edit NEXT_ACTIONS.md unless the LINK001 blocker has been safely resolved within an explicitly bounded scope; do not bypass hooks or fix unrelated dead links. If still blocked, disclose that item 135 remains stale and give the exact reason.

## Restrictions

- Documentation/evidence only. No source code, SQL, DDL, migrations, tests, SQL parsing, PostgreSQL, database, Lab, runtime, data reads, loader/root/configuration, registry/broker, rollout, deployment or Production activity.
- No real or guarded data. No new persistence mechanism, registry, abstraction or trust boundary.
- Do not change accepted decisions or safety invariants. DL-059 and DL-063 remain unchanged.
- Preserve all historical files and lineage. Never overwrite the earlier R65/R65-R1 successor or Channel B reports.
- No main/development merge or pull request. Push only this task branch under standing DL-016 authorization.
- Review the complete diff and ensure no private paths, host/account identifiers, credentials or sensitive data are committed.

## Expected deliverables

- New full append-only successor contract, e.g. reviews/V3-RESEARCH-ARCH-001-R65-R2-F2-F3-SUCCESSOR-CONTRACT-3.md.
- New Channel B report: handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R65-R2-REPORT.md.
- CURRENT_STATE update if verified state changes and the update is within scope.

## Acceptance criteria

- DL-074's exact reference candidate set is represented without ambiguity or drift.
- Conflict hold condition remains “any differing digest among all other persisted same-key generations, any state.”
- Reference ID is the smallest ID among differing-digest generations only.
- F2/F5 rollback protection remains intact; no generic exception conversion or SQLSTATE relabel is introduced.
- F2-D-03 is explicitly fault-injected and outside the compliant DL-059 drain protocol; no compliant restore schedule is described that opens the barrier while F2 is in flight.
- §§11.1–11.2 have one coherent predicate and no unreachable equal-digest branch.
- O-2 remains BLOCKED; O-3–O-8 and field mapping remain pending.
- All unrelated accepted clauses remain unchanged; report identifies any unavoidable textual differences.
- Full diff is reviewed; no prohibited activity occurred; actual checks are reported truthfully.

## Required verification

- Compare the task branch to the execution-start HEAD and report exact ahead/behind counts and changed paths.
- Check the successor against DL-074, DL-073, DL-059 and DL-063 and the R65-R1 review findings.
- Check that the original R65 and R65-R1 successor files are unchanged.
- Review the complete diff and run an appropriate documentation/link/privacy check only if already available and in scope; do not run SQL/tests/DB/Lab.
- Report all checks actually run and all checks not run. Do not claim runtime or implementation verification.

## Reporting

Use Channel B and the repository's existing report format. Report status must reflect whether every acceptance criterion is met. Include exact commit(s), changed paths, evidence, remaining risks, and the next concrete action. Do not claim R65-R2 independently accepted or F2/F3 implementation-ready; ChatGPT will perform the independent review.
