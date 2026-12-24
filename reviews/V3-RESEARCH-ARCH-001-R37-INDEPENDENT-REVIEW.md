# V3-RESEARCH-ARCH-001-R37 — Independent review

**Review status:** FAIL — REVISION REQUIRED  
**Review date:** 2026-12-24  
**Reviewed commit:** `7e1e98cecbae2b481d1a14d84d36e1eef1ee525b`  
**Execution-start HEAD:** `de61db429cb82c8f54b5f0db4c95c429ea75a689`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R37-independent-review`

## 1. Executive result

R37 is a substantial and useful first relational design: the 23-relation model separates research execution from artifact publication, preserves the external checkpoint journal boundary, records the three DL-040–DL-042 decisions, and makes most provisional choices visible. The exact two-file task diff and the submitted report were independently verified.

However, the draft is **not acceptable as the current design baseline yet**. One central lifecycle path is internally impossible under its own partial unique index, several cross-record lineage invariants are not enforced or specified at the controlled-writer boundary, and the trigger/function layer is still a pseudocode outline rather than a complete design. These are not cosmetic deviations. R38 should correct them before any later schema implementation proposal.

No SQL was parsed or executed during this review. No database, Lab, runtime, raw/guarded data or Production resource was accessed.

## 2. Independently verified repository facts

- Repository: `SpartanLarva/Pi-Shadow-V3`.
- R37 task branch HEAD is exactly `7e1e98cecbae2b481d1a14d84d36e1eef1ee525b`.
- Compare from the stated execution-start HEAD `de61db429cb82c8f54b5f0db4c95c429ea75a689` reports one commit ahead, zero behind, and exactly two added files:
  - `reviews/V3-RESEARCH-ARCH-001-R37-POSTGRES-DDL-DRAFT.md`
  - `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R37-REPORT.md`
- The draft explicitly states PROPOSED — NOT APPROVED; NOT EXECUTED.
- `main` remains `44d82124b77f7e29da50e5b936c2f664dfe47c6e`.
- `development/v3-build` remains `53e63f9bfcfd5bea0061885a1238e953abba37ad`.
- The report's claim that SQL/database/Lab checks were NOT RUN is consistent with the task's design-only boundary. Pre-commit and privacy-scan results are implementer-reported; they were not independently rerun.

## 3. Findings

### R37-R01 — CRITICAL: successor supersession cannot satisfy the current uniqueness and function rules

**Locations:** Draft §§6.3, 7.5, 7.8; especially the partial unique index at lines 475–477 and F8 rule at line 818.

The partial unique index permits at most one row per `artifact_key` whose projected state is `FINALIZED`. F8, however, requires the successor generation to be **already FINALIZED** before the old generation may transition `FINALIZED → SUPERSEDED`. That successor cannot become FINALIZED while the old generation remains FINALIZED because the partial unique index rejects the second row.

F3 compounds the contradiction: it says it re-checks that no other FINALIZED generation exists, then immediately describes a branch for an existing different FINALIZED generation. As written, the conflict branch is unreachable after the stated precondition, and the supersession path is not defined.

**Required correction:** define one atomic, slot-locked replacement transaction with an explicit order that is compatible with the partial unique index. A viable design shape is: verify the current successor and all predicates; append the old generation's terminal SUPERSEDED transition and update its projection; then append the successor's DRAFT→FINALIZED transition and update its projection; commit both together. The old transition must identify the successor, and deferred checks must validate the final state at commit. If another order is intended, prove it against the unique index. F3/F8 must describe one coherent path, not two incompatible ones.

### R37-R02 — HIGH: artifact execution parent is not checked against the slot's SPEC identity

**Locations:** Draft §§6.1–6.2 and §§7.3–7.5; especially lines 387–394 and 404–417.

The artifact slot independently carries nullable `spec_id`; the artifact-production attempt independently carries required `research_attempt_id`. The FK on the attempt only proves that the research execution exists. Nothing in the declared FK/unique structure, nor in F1/F2's written rules, proves that a SPEC-bearing artifact request is produced by a research execution bound to the same SPEC (or that a pre-SPEC artifact is not accidentally attached to an incompatible confirmatory execution).

This permits a row set in which an execution for SPEC A publishes an artifact slot whose request is bound to SPEC B. That breaks R18's SPEC identity and research-stage lineage.

**Required correction:** state the precise matching rule for stage-bearing and SPEC-bound artifact kinds, then enforce it in the controlled reservation/publication boundary or through a composite relational key. Explicitly allow only the cases that the artifact-kind contract says are not SPEC-bound. Do not silently force equality for artifact kinds where SPEC is legitimately not applicable.

### R37-R03 — HIGH: outcome evidence can reference a non-finalized or wrong-SPEC artifact

**Locations:** Draft §5.4 lines 319–354 and §9.2/§9.3 lines 888–892.

`outcome_evidence` has an FK to an artifact generation identity/digest, but no declared rule proves that the generation is FINALIZED, still eligible, and compatible with the outcome's SPEC/stage. A DRAFT, QUARANTINED, INVALIDATED or different-SPEC artifact can therefore be attached unless the omitted `record_outcome` function performs all checks. P-25 says those research-lifecycle functions are only listed, not detailed, so the necessary enforcement is not actually specified in this draft.

**Required correction:** specify the `record_outcome` contract and its transaction checks. At minimum, evidence must resolve to an eligible finalized generation, match the required SPEC/stage and immutable digest, and preserve the distinction between scientific outcome status and artifact availability. If some evidence kinds intentionally permit a different relation, state that explicitly.

### R37-R04 — HIGH: artifact parent lineage is not demonstrably bound to the canonical artifact request

**Locations:** Draft §§2, 6.1, 6.5 and 7.5; lines 32–37, 373–394, 557–573 and 788–790.

The draft correctly says parent artifact identities and content digests belong inside the R18 artifact identity. It also says canonical request bytes are opaque and are not parsed by PostgreSQL. F2 receives a caller-supplied `parents[]` list and checks parent existence/state, but the written design does not establish how that list is proven to be exactly the ordered/role-labelled parent set committed by the slot's canonical request bytes.

Checking that each supplied parent is FINALIZED and that its key/digest matches its own row is not the same as checking that the supplied set is the set hashed into the child's `artifact_key`.

**Required correction:** make the trust boundary explicit. Either provide a verifiable binding between the structured parent list and canonical request identity, or explicitly designate the canonicalizer/writer as trusted and describe how the same canonical object supplies both the hashed request bytes and the persisted parent rows. The design must not claim database-enforced lineage identity if it relies on an unchecked caller assertion.

### R37-R05 — HIGH: orphan adoption omits explicit checks for all R20 §2.2 identity/representation dimensions

**Locations:** Draft §§6.3, 7.7 and 11; especially lines 451–458 and 802–814.

R20 §2.2 requires exact match of not only `artifact_key` and `content_digest`, but also parent identities/digests and order/roles, producer/semantic/dependency/environment/deterministic settings, byte length, artifact kind, representation/format contract, completeness metadata, immutable storage generation and current fence.

F7's signature names only `expected_content_digest`, while its written checks emphasize key and digest. Some other fields may be inherited from the source generation, but the draft does not state the full verification contract or how the current request's required representation/completeness is compared.

P-20 also adds a unique partial index allowing only one adopter ever for a source generation. R20 does not impose that permanent one-adopter rule. It can block a legitimate later current-fence retry if an earlier adopter attempt fails before finalization, even though the source remains an eligible DRAFT orphan.

**Required correction:** enumerate and check every R20 §2.2 predicate in F7, including byte length, format and completeness; define whether these values are inherited or compared to explicit current-request values. Reassess P-20: remove the permanent unique-adopter restriction unless a source-backed invariant justifies it. Fencing and source-row locking should prevent simultaneous adoption; retry semantics must not be accidentally prohibited.

### R37-R06 — HIGH: trigger/function layer is not yet a complete controlled-writer design

**Locations:** Draft §§7.1–7.4 and §9.2; lines 703–770 and 879–888.

The generic guard functions `guard_projection`, `guard_transition_chain` and `check_projection_equals_history` are placeholders (comments rather than function bodies). No `CREATE TRIGGER` statements attach the guards or deferred constraint triggers to the listed tables. F1–F9 are described in a table and prose, but their SQL signatures/bodies are not supplied. P-25 also defers all research-lifecycle writer functions, including the `record_outcome` path required by R37-R03.

This is acceptable as an explicitly non-executable conceptual sketch, but it does not yet satisfy the claimed DDL-level enforcement design. The draft must not be treated as a complete schema specification or a migration starting point.

**Required correction:** either provide complete, internally consistent trigger declarations and controlled-function signatures/bodies for the invariants claimed as database-enforced, or clearly split the document into executable DDL candidate versus non-executable pseudocode and mark every omitted enforcement point as an implementation blocker. The next revision should at least specify exact trigger attachment points, event timing (including deferred constraint triggers), arguments/return contracts and privilege boundary.

### R37-R07 — MEDIUM: cycle immutability is stricter than R16 and should not silently replace it

**Location:** Draft §5.1 lines 151–174; P-06 at line 916.

R16 §3.1 says cycle-defining fields become immutable after the first candidate is evaluated. R37 makes the entire header immutable from creation. That is a stricter lifecycle rule, not a mechanical translation of R16, and may prevent correction of a cycle declaration before any candidate has been evaluated.

**Required correction:** align with the R16 boundary, or explicitly retain P-06 as an unresolved workflow choice rather than presenting it as the default DDL behavior. A safe implementation design can freeze the header at the first candidate-evaluation transaction.

### R37-R08 — MEDIUM: P-17 misstates the recovery-link source requirement

**Location:** Draft §6.3 line 457 and P-17 at line 927.

P-17 says `recovers_generation_id` is not in R18/R20. R20 §6.2 explicitly requires a new generation after quarantine/recovery to carry an explicit recovery/supersession link. R20 does not dictate this exact column name or full cardinality, so the column shape is still a design choice; however, the existence of an explicit link is source-backed, not an entirely new optional idea.

**Required correction:** correct the traceability statement. Define when a recovery link is mandatory (at least when a new generation replaces a quarantined generation after restore) and distinguish that case from ordinary generations. Keep the exact column/edge shape provisional if necessary.

### R37-R09 — MEDIUM: the generic `opaque_ref` domain does not guarantee the privacy exclusions claimed for it

**Location:** Draft §4 lines 109–114 and §6.4 lines 495–503.

The regex excludes slash, whitespace and `@`, but it still accepts hostnames, IPv4-like strings and host:port forms (for example, strings composed of letters, digits, dots and colons). Therefore it does not, by itself, “block hosts” or guarantee that a caller-supplied `public_incident_ref` is safe for the public summary view.

The privacy scan finding no known literal in this draft is useful, but it does not prove that the schema's public-output boundary is safe for future values.

**Required correction:** treat `opaque_ref` as a syntactic opaque-token type only, not a privacy sanitizer. Make public incident references generated by a constrained non-sensitive identifier rule and ensure public views expose only those generated references and allow-listed fields. Keep private opaque references out of public views.

### R37-R10 — MEDIUM: P-13 active-attempt attachment is compatible with DL-040, with one required clarification

**Locations:** Draft §6.7 lines 614–655 and §7.4 lines 772–784.

The chosen representation is sound in principle: an artifact-production ATTEMPT keeps its one immutable research-execution parent; a later request that attaches to the same active attempt is recorded as a separate idempotency request with `requesting_research_attempt_id`. This preserves DL-040's exact-one-parent rule while implementing R20 §4.1's attach behavior. It does not create a second provenance parent.

**Disposition:** accept this interpretation as a compatible design resolution, not as a new Owner policy decision. Clarify that `requesting_research_attempt_id` records the request caller only and never changes computation provenance. Ensure the scope CHECK also prevents unrelated result-reference columns from being populated for a different idempotency scope.

### R37-R11 — LOW: idempotency scope CHECK permits unrelated result columns

**Location:** Draft §6.7 lines 619–650.

The CASE expression requires the relevant result column to be non-NULL for each scope, but for non-artifact scopes it does not require the other result-reference columns to be NULL. For `ARTIFACT_RESERVE`, it permits both attempt and generation references simultaneously. That leaves ambiguous rows possible despite the stated single-result contract.

**Required correction:** make the per-scope result shape exact: required columns non-NULL, unrelated columns NULL, and artifact reservation result state explicitly represented (attempt-only, finalized-generation-only, or a separately justified pair).

## 4. Owner-reserved and provisional choices

The following should remain proposals, not be silently promoted to decisions:

- P-06: stricter cycle-header immutability; recommended correction is to follow R16's first-evaluation freeze point.
- P-07/P-08/P-11: exact cell/outcome and research-purpose vocabularies, and whether a SPEC-less discovery execution may create an OUTCOME. The current R16 contract is SPEC-bound for OUTCOME; a conservative initial design may keep outcomes SPEC-bound and represent pre-SPEC discovery through CELLs/artifacts, but that is still a proposal to state explicitly.
- P-14: which actors hold conflict-release and restore-operator privileges.
- P-17: exact recovery-link representation; R20 requires explicit recovery/supersession provenance for recovery replacement.
- P-19: stalled-attempt heartbeat/takeover policy.
- P-20: permanent one-adopter-per-orphan restriction; not source-mandated.
- P-23/P-24: reconciliation batch size and lock timeout.
- Tamper-evidence / independent audit copy and migration/rollout remain separate decisions.

## 5. Restore-barrier audit relations — direct answer to the R37 report

The three relations `restore_barrier`, `restore_barrier_event` and `restore_reconciliation_item` are **acceptable in principle** as a local audit and operational gate for the R20 post-restore reconciliation procedure. They do not become an external-journal mirror merely by recording opaque references to the externally selected checkpoint and selection event.

That acceptance is conditional on all of the following remaining true:
1. they record only the local restore operation and reconciliation work;
2. no PostgreSQL row or view is used to select a checkpoint, establish recoverability, advance the external journal head or replace DL-035/DL-042 authority;
3. external references remain opaque audit references, not copied journal payloads or status projections;
4. the restore barrier blocks ordinary writers and reuse until reconciliation is complete; the current draft's procedural writer-disable requirement must be made explicit in the control design and the limits of DB enforcement must remain visible.

The current tables do not need to be removed solely because they are checkpoint-adjacent. The wording “no checkpoint/recoverability projection” should be clarified to mean “no authoritative or status projection of the external journal/checkpoint state”; the local restore-operation audit is a distinct R20 requirement.

## 6. Positive findings

- Exact two-file R37 deliverable scope and branch isolation independently verified.
- PostgreSQL 18 UUIDv7 and SHA-256 binary functions are available in the target version; P-02/P-03 are not defects on that basis. See the PostgreSQL 18 [UUID functions](https://www.postgresql.org/docs/18/functions-uuid.html) and [binary string functions](https://www.postgresql.org/docs/18/functions-binarystring.html).
- DL-040's one-to-many execution-to-publication relationship is represented with distinct primary identities and a required research-execution parent.
- P-13's attach-to-active interpretation can preserve the single-parent rule.
- The external checkpoint journal is not duplicated as a PostgreSQL event table or authoritative recoverability selector.
- Artifact payload bytes remain outside PostgreSQL; no raw market data, credentials or private path values were found in the reviewed draft.
- The distinction between current-state projections and append-only history is a useful design direction, although the missing trigger/function implementation prevents acceptance of its enforcement claims.

## 7. Required next step

R37 requires a bounded correction revision before it can pass independent review. The next task should address R37-R01 through R37-R11, with priority on:
1. make supersession possible and internally consistent;
2. close the SPEC/evidence/parent-lineage integrity gaps;
3. fully specify adoption checks and retry behavior;
4. complete or clearly delimit the trigger/function enforcement design;
5. correct cycle-freeze and recovery-link traceability;
6. harden public reference generation and idempotency row shape.

No Owner decision is required to correct the direct contradictions or to make the schema match already accepted R16/R18/R20/DL-040 contracts. P-07/P-08/P-11, P-14/P-19/P-20 and other explicitly reserved choices must remain labelled as proposals unless the Owner decides otherwise.

**Final verdict: FAIL — REVISION REQUIRED.** R37 is a valuable first draft, but it is not yet a coherent design baseline and does not authorize SQL execution, a test cluster, Lab work, adapter implementation or deployment.
