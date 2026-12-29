# V3-RESEARCH-ARCH-001-R56-C1 — Independent review

**Review date:** 2026-12-29  
**Reviewed task branch:** task/V3-RESEARCH-ARCH-001-R56-C1-spec-ddl-erratum-proposal  
**Reviewed task HEAD:** 1f315b064187f680dce75c4f37fecf0064113ad8  
**Execution-start HEAD:** 722a195b23165c38dc6be829280f2b3b17c79544  
**Verdict:** **PASS WITH LIMITATIONS — the append-only erratum proposal is accurate, minimal and suitable for Owner consideration.** It is not normative and has not been Owner-accepted. The narrower F01 reordering is supported by direct DDL dependency inspection but was not executed in R56 or independently validated in PostgreSQL.

## 1. Scope and repository lineage

Reviewed the R56-C1 Channel A task, both R56-C1 deliverables, the complete proposal text, the pinned R50-C1 baseline blob 1f02e3888dd561fd379340296e2847f59d50dd1d, the accepted DL-060 clarification blob aa18e0b0ead23dc5264064fef6c0684be90bf619, the R56 report and R56 independent review.

GitHub compare from execution-start HEAD 722a195b23165c38dc6be829280f2b3b17c79544 to task HEAD 1f315b064187f680dce75c4f37fecf0064113ad8 reports **1 commit ahead, 0 behind**, exactly two added files and no modified/deleted files:

- reviews/V3-RESEARCH-ARCH-001-R56-C1-F4-SPEC-DDL-ERRATUM-PROPOSAL.md
- handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-C1-REPORT.md

The report and proposal blob hashes are respectively 173514a53c80e98df023baa35a18a0ea04cb2d86 and 7c601dc4570cbf35a7ed01d72b0acbc0cbee8d70.

At review time, main remained 3e350b1cd7ab77cb3b99c17b3ab59f1c9c2f4281; development/v3-build remained 53e63f9bfcfd5bea0061885a1238e953abba37ad. Neither branch was changed by R56-C1.

## 2. R56-F01 — exact and minimal DDL reordering

I fetched the pinned baseline by blob SHA and independently compared the proposal's SQL blocks to the source.

Results:

- The proposal's original section 5.4 block is an exact match to the baseline lines 643–697.
- The moved unit is an exact match to baseline lines 669–687: the record_outcome comment, complete CREATE TABLE rss.outcome_evidence definition, and outcome_evidence_generation_ix index.
- The corrected section 5.4 block is exactly the original block with only that unit and its separating blank line removed. research_outcome, its index and outcome_review remain in their original relative position.
- The corrected section 6.3 tail is exactly the original artifact_generation tail followed by the verbatim moved unit.
- The insertion point is immediately after the final artifact_generation index at baseline line 861, before the section 6.3 fence closes.

The dependency explanation is correct: research_outcome is defined earlier; artifact_publication_slot is defined in the intervening fence at lines 710–749; and artifact_generation is defined in the 819–862 fence. Moving outcome_evidence after the generation block means all three referenced relations exist before its foreign keys are declared.

No column, constraint, FK target, index name or index expression changes in the proposal. This is the narrow correction requested and is narrower than the whole-fence reorder used by the R56 fixture generator.

**Limitation:** R56 executed the broader whole-fence reorder, not this exact narrow variant. The proposal correctly discloses that distinction. The narrow ordering is supported by the pinned DDL's dependency order, but remains NOT VERIFIED by PostgreSQL execution.

## 3. R56-F02 — exact PL/pgSQL syntax correction

The proposal's original rss.check_slot_state function is an exact match to the pinned baseline lines 1266–1275. The corrected line is exactly:

    IF v_proj IS DISTINCT FROM (CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END) THEN

Only parentheses around the CASE expression are added. The tested value, IS DISTINCT FROM comparison and both CASE branches are unchanged. No additional function-body changes are proposed.

## 4. Governance and preservation

The proposal accurately records:

- The R50-C1 baseline is pinned by its exact blob and was Owner-accepted under DL-058.
- The R55-C2-R1 clarification is already accepted under DL-060; DL-059 remains governing.
- This erratum is PROPOSED — NOT OWNER-ACCEPTED, does not amend or supersede any accepted document/decision, and requires separate explicit Owner acceptance.
- The R56 fixture is test-only evidence, not a normative amendment.
- The composite form after acceptance is the unchanged R50-C1 baseline plus the already accepted DL-060 clarification plus this erratum only if accepted.
- The non-F4 §7.4 P0 relationship, procedural drain mechanism, §7.3 contract-only items and bounded R56 verification limitations remain open/unselected as stated.

No DECISION_LOG entry, policy change, F4 behavior change, privilege change, restore-barrier ordering change or additional writer contract is introduced.

## 5. Report and execution evidence

The Channel B report accurately distinguishes text comparison from SQL/database execution and states that no SQL, DB, Lab, runtime, sudo or Production activity occurred. It records that the narrower reordering was not executed and does not claim Owner acceptance.

The report notes that the R56 review commit existed but that Claude did not read the review document. This does not invalidate R56-C1: this independent review has itself read the R56 review and checked the proposal against its findings.

The Owner-provided execution account says the full staged proposal diff was reviewed untruncated and privacy grep found no matches in both new files. The report says the hook was not observed and correctly makes no hook-success claim. I did not rerun Claude's local commands or observe the local staged state; those execution details remain attributed to the Owner/Claude report.

## 6. Verdict

**PASS WITH LIMITATIONS.** R56-C1 meets its documentation-only acceptance criteria. Both corrections are exact and traceable, F01 moves only the intended unit, F02 changes only the required parentheses, governance is represented accurately, and repository scope is exactly two added files.

The limitation is substantive and must remain visible: the narrow F01 placement has not been executed. This review does not certify PostgreSQL parse/load success, does not amend the normative specification, and does not authorize Lab, database, SQL, runtime, rollout or Production work.

**Next step:** present the proposal to the Owner for an explicit accept/reject decision. If accepted, record the exact accepted successor and scope in a separate governance update. Any PostgreSQL verification of the exact narrow corrected text requires a separate, explicit Owner authorization and separately scoped task.
