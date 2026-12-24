# V3-RESEARCH-ARCH-001-R39 — Independent review

**Review status:** FAIL — REVISION REQUIRED  
**Review date:** 2026-12-24  
**Reviewed commit:** cc2cc86341fd05b1a2766492aa85a0566d2d1f70  
**Execution-start HEAD:** 3ace190d04db397a1a05a581aefbd6681021d1bf  
**Review branch:** review/V3-RESEARCH-ARCH-001-R39-independent-review

## 1. Executive result

R39 resolves the main end-to-end reachability defect in R38. F1R is a separate candidate writer, ordinary F1 retains R20 §4.1 finalized-reuse precedence, F3 refuses replacement attempts, and F3R accepts only replacement attempts. The state path F1R → F4 → F2 → F3R is coherent at the stated contract level, and the F3R demote-before-promote transaction remains compatible with the one-FINALIZED partial unique index.

The P-29 register-then-hold sequence also fixes the immediate-FK ordering problem: the candidate DRAFT exists before the incident references it, and the attempt is closed in the same transaction. The typed NEW-field correction removes the R38 decode initializer.

However, R39 has not fully specified replacement idempotency. F1R's idempotency payload is the slot's canonical artifact request, while the replacement operation also has semantic inputs (target, reason, authority reference and actor reference). The replay comparison checks only the canonical bytes and target, and the active-attempt attachment check also checks only the target. Reusing the same key with changed reason/authority/actor can therefore return or attach to a different replacement intent without detecting a different request. This is a material contract defect.

There is also a direct inconsistency: the function catalogue says F3R is callable by rss_writer, while the grants section says F3R is granted to no role pending P-26/P-33. The race table also omits the required closure of a still-current replacement attempt when its target is quarantined/invalidated after F2 but before F3R.

**Verdict: FAIL — REVISION REQUIRED.** R39 is a substantial improvement and the R38 critical reachability finding is resolved conditionally, but the replacement contract and grant catalogue need a bounded correction before acceptance.

## 2. Independently verified repository facts

- Repository: SpartanLarva/Pi-Shadow-V3.
- R39 task branch HEAD is exactly cc2cc86341fd05b1a2766492aa85a0566d2d1f70.
- Compare from execution-start HEAD 3ace190d04db397a1a05a581aefbd6681021d1bf reports one commit ahead, zero behind, and exactly two added files:
  - reviews/V3-RESEARCH-ARCH-001-R39-POSTGRES-DDL-REACHABILITY-CORRECTED-DRAFT.md
  - handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R39-REPORT.md
- Draft status is PROPOSED — NOT APPROVED; NOT EXECUTED.
- main remains 44d82124b77f7e29da50e5b936c2f664dfe47c6e.
- development/v3-build remains 53e63f9bfcfd5bea0061885a1238e953abba37ad.
- SQL, database, Lab, runtime and Production checks are reported NOT RUN. This is consistent with the task's design-only boundary. Privacy scan and pre-commit results are implementer-reported, not independently rerun.

## 3. Findings

### R39-R01 — HIGH: F1R idempotency does not bind all semantic replacement inputs

**Locations:** §7.5R F1R signature and steps 5, 7, 9; §6.7 idempotency_record; §6.2 replacement columns.

F1R accepts:
- p_canonical_request, which §7.5R explicitly requires to equal the slot's stored canonical artifact request;
- p_target_generation_id;
- p_replacement_reason;
- p_authority_ref;
- p_actor_ref.

But step 5's replay comparison is only: canonical bytes equal AND recorded attempt target equals p_target_generation_id. It does not compare the replacement reason, authority reference or actor reference. Since p_canonical_request is the slot's artifact identity bytes, it cannot distinguish these replacement-operation inputs. The draft does not define a separate canonical replacement-intent byte string or a deterministic operation identity covering all semantic fields.

A concrete counterexample: the same ARTIFACT_REPLACE_RESERVE key is replayed with the same artifact canonical bytes and target, but STORAGE_REPLACEMENT instead of REPRESENTATION_REPLACEMENT (or a different authority/actor reference). Step 5 returns the earlier result instead of ID reuse with a different request. This silently collapses two different intents.

Step 9 has the related issue: a second F1R with the same target but a different reason/authority/actor attaches to the existing attempt because only replacement_target_generation_id is compared. The immutable attempt retains the first request's intent, but the later caller is not told that its intent differs.

**Required correction:** define a canonical replacement-operation request whose identity covers at least the artifact slot identity, target generation, reason and the authority/actor references (or explicitly define which audit fields are intentionally excluded and why). Persist and compare those exact bytes/digest for the replacement idempotency scope. On attach-to-active, require semantic intent equality with the existing attempt, or define an explicit, non-ambiguous attach rule that cannot misrepresent the caller's requested intent. Keep the ordinary ARTIFACT_RESERVE scope separate. Do not treat opaque authority references as proof of authorization.

### R39-R02 — MEDIUM: replacement idempotency CHECK admits a NULL artifact_result_kind

**Location:** §6.7, ARTIFACT_REPLACE_RESERVE CHECK (lines 790–794).

The CHECK requires:
artifact_result_kind IN ('NEW_REPLACEMENT_ATTEMPT','ATTACHED_REPLACEMENT_ATTEMPT')
but unlike the ARTIFACT_RESERVE CHECK immediately above, it does not explicitly require artifact_result_kind IS NOT NULL.

In PostgreSQL, a CHECK passes when its expression evaluates TRUE or NULL. With artifact_result_kind NULL, the IN expression is NULL, and the overall conjunction can therefore evaluate NULL rather than FALSE. The CHECK does not reliably enforce the claimed exact result shape.

**Required correction:** add an explicit NOT NULL predicate (or equivalent NULL-safe expression) and re-read all scope-specific result-kind checks for three-valued CHECK behavior. Update the static review statement.

### R39-R03 — MEDIUM: F3R callable-by catalogue contradicts the no-grant decision

**Locations:** §7.4 function catalogue row F3R (line 1110); §7.8 F3R heading; §9.2 grants (lines 1504–1505); P-26/P-33.

The catalogue says F3R is callable by rss_writer. The grants section explicitly says replace_finalized_generation is not granted to any role until P-26 is decided and the Owner-reserved P-33 authorization boundary is defined. The F3R heading also says no grantee.

These statements cannot all be true. The catalogue should list F3R as no grant / Owner decision required, matching F1R and §9.2. Do not infer an rss_writer grant.

### R39-R04 — MEDIUM: target invalidation/quarantine race leaves a replacement attempt current unless an explicit abort is performed

**Location:** §7.8a race table, row “O is quarantined/invalidated by F8 during S1–S3” (line 1304); F4 contract §7.9.

The race row says F3R returns REJECTED_TARGET_NOT_FINALIZED, N stays DRAFT, and an ordinary F1 may then create an ordinary attempt that can adopt N or register a new generation.

If F8 acts after F2 has created N (S3) but before F3R, the replacement attempt A2 is still RUNNING and current. F3R's precondition rejection is stated to perform no mutation. F1 then sees no FINALIZED generation, but its step 11 sees the current A2 and attaches to it; it cannot create an ordinary attempt. The race table's stated next step is therefore unreachable unless A2 is explicitly aborted first.

**Required correction:** add the required cleanup transition (for example, caller invokes F4 to ABORT the replacement attempt after F3R rejects due to target no longer being FINALIZED), state who initiates it and when, and only then permit a new ordinary F1 reservation. Alternatively specify a controlled atomic abort in the rejection branch, if consistent with the function's general rejection semantics. Preserve N as an orphan DRAFT and its lineage; do not silently delete it.

## 4. Positive findings and accepted corrections

- R38-R01 is resolved conditionally: F1R is the only defined producer of a replacement attempt alongside an existing FINALIZED row; ordinary F1 retains normal reuse; F3 and F3R are correctly separated by replacement marker.
- F1R's no-grantee state and P-33 Owner-reserved authority boundary are appropriately disclosed. No role or authority proof has been invented.
- F3R retains the statement-by-statement safe index ordering (FINALIZED count 1, 1, 0, 0, 1, 1, 1).
- P-29 register-then-hold inserts the candidate DRAFT and its transition/parents before the immediate incident FKs are checked, then records the incident, hold, and ABORTED attempt in one transaction. The quarantined source remains untouched.
- The check_slot_state decode initializer is removed; typed NEW.artifact_key is used on both attachment tables. The same typed-field correction is applied to the two sibling check functions.
- F3 now refuses replacement attempts; F7 refuses generations named in incidents; F5 closes the active attempt when opening a conflict.
- DL-040's single research-execution parent is preserved; later requesters remain separate idempotency audit references.
- R20 §4.1 ordinary finalized reuse is preserved.
- The external checkpoint journal remains authoritative; no PostgreSQL journal/recoverability projection is introduced.
- Function bodies remain explicitly contract-only implementation blockers; SQL remains NOT RUN.

## 5. Owner-reserved matters

No Owner decision is inferred.

- **P-26:** whether identical-content replacement/supersession is permitted at all, allowed reasons and scope. F1R/F3R remain ungranted until decision.
- **P-33:** who may request replacement and what authority evidence must mean. Opaque references are audit fields, not authorization proof.
- **P-29:** whether a recovery replacement with a different digest may ever be accepted. R39 correctly retains fail-closed conflict behavior pending decision.
- P-06 and other existing reserved choices remain unchanged.

## 6. Required next step

R40 should be a bounded append-only correction:

1. Bind all semantic F1R replacement-intent inputs to a canonical operation request and idempotency comparison.
2. Require semantic intent equality when attaching to an active replacement attempt, or document a safe explicit attach policy.
3. Fix the replacement-scope CHECK for NULL/three-valued CHECK behavior.
4. Correct the F3R function catalogue to match the no-grant policy.
5. Correct the F8/F3R target-invalidation race so a still-current replacement attempt is explicitly closed before ordinary F1 can reserve a new attempt.
6. Keep P-26/P-29/P-33 Owner-reserved; no role assignment or authority policy decision.
7. No SQL parsing/execution, database, Lab, runtime or Production activity.

**Final verdict: FAIL — REVISION REQUIRED.** The central R38 reachability problem is conditionally resolved in R39, but replacement idempotency and the stated race/grant contracts still need correction.
