# V3-RESEARCH-ARCH-001-R56 — Independent review

**Review date:** 2026-12-29  
**Reviewed task branch:** `task/V3-RESEARCH-ARCH-001-R56-f4-disposable-cluster-behavioral-verification`  
**Reviewed task HEAD:** `ca00391c7ed7ed0249ef354da90237c2845066ec`  
**Execution-start HEAD:** `6bfb46b997883ab7a0588fb7343e4e05db01968b`  
**Verdict:** **PASS WITH LIMITATIONS — bounded F4 behavioral evidence is credible; R56 remains COMPLETE WITH DEVIATIONS, not fully acceptance-complete.** The stored result data supports the reported R1–R9 outcomes and exact R9 table-count deltas when independently parsed. However, the harness counts an unconditional informational check as a pass, asserts provisional `op_result` fields that the task explicitly excluded from acceptance, and the raw load-step stdout/stderr was not retained verbatim. These limitations must remain explicit.

## 1. Scope and evidence reviewed

Reviewed the R56 Channel A task, R56 Channel B report, all nine added R56 paths, the R56 fixture generator, generated schema, grants, helper SQL, harness and stored structured results; the pinned R50-C1 specification (blob `1f02e3888dd561fd379340296e2847f59d50dd1d`); the DL-059/DL-060 clarification; R57 SQL (blob `6de7ef91fa9dda2f2f8af9b3fce01efdc8fcb68c`); and the R49 fixture/review for comparison.

The reviewer did not access the Lab cluster, rerun PostgreSQL, or independently observe the 88-check execution. Runtime statements remain attributed to Claude's retained report/evidence. The structured result JSON was independently parsed and checked against the R56 acceptance criteria.

## 2. Repository scope and lineage

GitHub compare from R56 execution-start HEAD `6bfb46b997883ab7a0588fb7343e4e05db01968b` to task HEAD `ca00391c7ed7ed0249ef354da90237c2845066ec` reports **4 commits ahead, 0 behind**, exactly nine added paths, no modified or deleted paths:

- `sql/r56_build_fixture.py`
- `sql/r56_f4_fixture_1_schema.sql`
- `sql/r56_f4_fixture_2_grants.sql`
- `sql/r56_f4_fixture_3_helpers.sql`
- `sql/r56_f4_pg_lab_harness.py`
- `evidence/R56/R56_environment_and_load.txt`
- `evidence/R56/R56_harness_results.min.json`
- `evidence/R56/R56_harness_stdout.txt`
- `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R56-REPORT.md`

The report and evidence are append-only additions. R49 files, R57 SQL and its offline test, the approved specification, DL-059/DL-060 clarification and DECISION_LOG were not changed. The reported execution source is the exact R57 SQL blob above.

## 3. Fixture review and the two specification defects

The generator and generated fixture were compared against the exact pinned specification fences. The generated schema is reconstructible from the named fences with the declared parameter-GRANT omission, one whole-fence reorder and one parenthesis substitution. It contains 25 table definitions and the required F4-reachable slot/incident objects absent from the R49 subset. R49 evidence therefore cannot be treated as equivalent to R56.

### R56-F01 — forward foreign-key reference in the specification

The pinned specification places the `outcome_evidence` table definition in fence 642–698. That table declares foreign keys to:

- `rss.artifact_publication_slot`, defined in fence 710–749; and
- `rss.artifact_generation`, defined in fence 819–862.

PostgreSQL requires referenced relations to exist when the foreign key is declared. Executing the DDL fences in document order therefore fails when `outcome_evidence` is created. The reported first-load error identifies the missing `rss.artifact_generation` relation and is consistent with the source.

**Recommended minimal correction:** preserve `research_outcome` and `outcome_review` in their current location. Move only the complete `CREATE TABLE rss.outcome_evidence` block and its `outcome_evidence_generation_ix` index to immediately after the `artifact_generation` definition/index block (fence 819–862). At that point, `research_outcome`, `artifact_publication_slot` and `artifact_generation` all exist. Preserve every column, constraint, FK target, index definition and name byte-for-byte; change only the location/order. This is narrower than moving the whole 642–698 fence and makes the dependency explicit.

Alternative (not recommended unless the successor author demonstrates a reason): create `outcome_evidence` first without the two forward FKs and add those constraints later with `ALTER TABLE`. This introduces additional DDL edits and is not the smallest correction.

### R56-F02 — unparenthesized CASE expression in PL/pgSQL IF

The pinned `rss.check_slot_state` body contains:

```sql
IF v_proj IS DISTINCT FROM CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END THEN
```

The first `THEN` is encountered while PL/pgSQL is reading the `IF` condition, so the expression is not accepted as written. The recorded PostgreSQL syntax error is consistent with this source. The fixture's added parentheses make the CASE expression a grouped subexpression:

```sql
IF v_proj IS DISTINCT FROM (CASE WHEN v_kind = 'CONFLICT_HOLD_ENTERED' THEN 'CONFLICT_HOLD' ELSE 'OPEN' END) THEN
```

**Recommended minimal correction:** apply only those parentheses in the normative DDL fence. Preserve the CASE branches, comparison operator and resulting semantics unchanged.

### Governance and document form

Do not edit the DL-058-pinned R50-C1 file in place. Prepare a new append-only successor/erratum document that identifies the pinned baseline blob, DL-059 and DL-060, and limits itself to R56-F01 and R56-F02. It must state explicitly that it is **PROPOSED — NOT OWNER-ACCEPTED** and has no effect on the current normative specification until the Owner accepts it. After Owner acceptance, add a separate decision-log entry recording the exact accepted successor and its scope. Do not silently amend DL-058, DL-059 or DL-060.

## 4. Behavioral evidence — independently checked from retained JSON

The structured result file contains 88 records and no record marked failed. It contains 46 matrix records:

- **37 R1–R8 cases:** every stored pre-snapshot equals its post-snapshot, including the five table counts and the content digest field.
- **9 R9 cases:** independently parsing the stored pre/post `rows=` fields gives the same exact delta for every case: `[+1, 0, 0, 0, 0]` across `artifact_attempt_transition`, `artifact_production_attempt`, `artifact_publication_slot`, `artifact_slot_event` and `artifact_conflict_incident`. Each target attempt's recorded history also shows the expected single new transition and expected `is_current` state. This post-hoc check supports the report's one-history-row claim for the observed cases, even though the harness did not enforce the global count delta in its assertion.
- The observed result-code distribution is consistent with the matrix: R1 3, R2 1, R3 4, R4 4, R5 3, R6 12, R7 9, R8 1, R9 9.

This is an independent analysis of Claude's retained JSON, not a reviewer-run database test.

## 5. Harness and evidence limitations

1. **Provisional payload assertions.** The harness's `record()` function asserts that `artifact_attempt_id` is NULL for R1/R2 and echoes the argument for R3–R9, and that `artifact_generation_id`, `fence_token`, `incident_id` and `detail_code` are NULL. R56 explicitly restricted acceptance to the contractually fixed `result_code` and required all other `op_result` fields to be treated as observed implementation behavior only. These payload assertions must not be presented as contract tests. The recorded values may remain as observations; remove them from pass/fail criteria in a successor harness/report.
2. **C4 is not an assertion.** The harness calls `check('C4', True, ...)` unconditionally. The retained note says PostgreSQL did detect the negative-control deadlock, but C4 would be marked PASS even if it did not. Count C4 as informational evidence, not as one of the 88 passing checks.
3. **G04/G05 failure classification is weak.** G04 checks only non-zero exit status. G05's expression `rc != 0 and 'illegal attempt transition' in e or rc != 0` is equivalent to `rc != 0`, so it does not assert the expected guard classification. The reported rejection is useful evidence but does not prove the expected error classification. Correct these assertions in a future harness if these classifications remain acceptance requirements.
4. **Load output is incomplete.** `R56_environment_and_load.txt` records the PostgreSQL version, isolation/network settings, error summaries for the two failed loads, final psql command tags and hashes. The report explicitly says the raw load-step outputs were summarized, not retained as untruncated stdout/stderr. This does not invalidate the final successful load evidence, but it fails the R56 requirement to retain exact untruncated load output. Do not reconstruct or claim missing raw output.
5. The environment and cleanup claims (one cluster, no TCP listener, no sudo, stop and removal) are internally consistent with the retained record but are Claude-reported, not independently observed.
6. Only PostgreSQL 18.7/default isolation was tested. Seeding and guard probes ran as bootstrap superuser. Other writers, views, full §9.2 role layout and the procedural writer-drain mechanism remain NOT VERIFIED / NOT SELECTED. The committed-barrier cross-session behavior remains NOT VERIFIED.

## 6. Verdict and next steps

**PASS WITH LIMITATIONS for the bounded behavioral evidence; R56 remains COMPLETE WITH DEVIATIONS.** The exact R57 function was reportedly installed and exercised in one isolated PostgreSQL 18.7 cluster. The stored JSON supports all 46 expected matrix outcomes, unchanged R1–R8 snapshots and exact one-row R9 table-count deltas. The new fixture corrects the material R49 coverage gap for conflict-hold slot events.

Do not upgrade this to unqualified COMPLETE or Production readiness. Preserve the stated limits, and do not claim that all 88 entries are substantive pass/fail checks: C4 is unconditional and the payload assertions exceed the authorized contract scope. The missing verbatim load outputs cannot be recreated from the summary.

**Recommended next action:** issue a bounded documentation-only Channel A task for Claude to draft an append-only, non-normative R56-C1 specification erratum implementing only R56-F01 and R56-F02 as specified in §3. ChatGPT will independently review the successor document. Only after that review should the Owner be asked to accept or reject it. No SQL, DDL, database, Lab, runtime or Production work is authorized by this recommendation.
