# V3-RESEARCH-ARCH-001-R59 — Independent review

**Review date:** 2026-12-30  
**Task branch tip reviewed:** `4d980524059535ec732022440b1fb5e54a453f90`  
**Execution-start HEAD:** `dee8f6c0de0daaedeb3dfb3590a9d971cc1078b9`  
**Claude commits:** `fd9c704c58920c58c80c1c0701b50bf8990ed834`, `e5d82e89785908c7799279d84a2055e5dc6b0c7c`, `4d980524059535ec732022440b1fb5e54a453f90`  
**Verdict:** **FAIL — CONTRACT CONFORMANCE CORRECTION REQUIRED**

## Scope and evidence inspected

- Read the R59 Channel A task and the complete R59 Channel B report.
- Compared execution-start HEAD `dee8f6c0de0daaedeb3dfb3590a9d971cc1078b9` with task tip `4d980524059535ec732022440b1fb5e54a453f90`: exactly three commits ahead, zero behind, and exactly seven added files; no modified or deleted files.
- Read the complete F5 SQL source and all 18 offline source-level tests.
- Inspected the Lab harness, fixture helpers, sanitized run record and stdout transcription. The run record and stdout transcription are manually assembled/transcribed artifacts; raw host captures remain outside the repository and their hashes cannot be independently recomputed from repository evidence.
- Re-read the normative contract §7.4 P0/common-prologue rules, §7.9 F5 contract, §7.6 step 8 register-then-hold path, relevant incident/FK/event schema, and §9.2 security boundary.
- Reconciled ACCESS-002 against NEXT_ACTIONS items 29, 30 and 105 and the R1 independent review.
- A local rerun of pytest was not possible in this review environment because GitHub network access from the local container was unavailable. The 37 offline test result and Lab results are therefore treated as implementer-reported, not independently reproduced.

## Findings

### R59-R01 — F5 raises a non-integrity SQLSTATE for invalid arguments

**Severity: HIGH — blocking.**

The normative common prologue in contract §7.4 item 4 states: “Conflict outcomes are returned (and committed); only integrity violations RAISE.”

The F5 source raises:
- `invalid_parameter_value` for unsupported incident reason;
- `invalid_parameter_value` when `IDENTITY_CONFLICT` carries generation IDs or `CONTENT_DIGEST_MISMATCH` lacks either generation ID.

These are argument-validation errors, not integrity-constraint violations (SQLSTATE class 22 rather than class 23). The source therefore violates the explicit §7.4 rule. The report's claim that the contract defines no result code for these faults does not authorize silently expanding the RAISE class. Nor is there a defined F5 result code to return for them.

**Required disposition:** do not choose a new result token or broaden the exception policy in code by inference. The Owner must select the governing contract rule (see decision request below), after which the contract/decision record and F5 source can be aligned. Missing slot/attempt and cross-slot attempt faults use `integrity_constraint_violation` and are consistent with the stated exception boundary.

### R59-R02 — active-hold idempotency is conditional on pre-lock argument validation

**Severity: MEDIUM — contract ambiguity / Owner decision required.**

F5 currently validates the new `p_reason` and generation-ID shape before locking the slot. Only after those checks does it discover that the slot is already in `CONFLICT_HOLD` and return the existing incident. Thus an active hold with an unsupported reason or malformed generation-ID combination raises instead of returning the existing incident; no optional attempt closure is then performed.

Contract §7.9 says that when a hold is already active, F5 returns the existing incident idempotently and still performs requested attempt closure. It does not explicitly define whether the new incident arguments are validated before or after this active-hold branch. The current source's “ignore new incident arguments” behavior is only true for arguments that pass its earlier validation.

The Owner should settle whether active-hold detection takes precedence over validation of the new incident-only arguments. The attempt-to-close must still be checked for existence, same-slot ownership and lock order, and a CREATED/RUNNING attempt must still be closed in the same transaction.

### R59-R03 — result payload and equality behavior are implementation choices

**Severity: LOW — documented limitation, not independently found to violate the contract.**

The result payload (echoing the optional attempt ID and returning the incident ID) and acceptance of equal observed/reference IDs are identified by Claude as implementation choices. No contradiction was found in the inspected text. Preserve these as implementation choices unless a caller contract or Owner decision requires otherwise; do not silently elevate them into normative decisions.

### R59-R04 — first-run harness defect was corrected and retained

**Severity: LOW — disclosed deviation.**

The first Lab run reports 66/68 because two pre-snapshots were taken before seeding a second slot. The second run reports 68/68 with exit 0. The first run and its failures are preserved in the run record. This is a harness defect, not evidence that the F5 function failed. The evidence run is still implementer-reported because raw host captures are not in the repository.

### R59-R05 — required complete pre-commit staged-diff review was not performed

**Severity: MEDIUM — process deviation.**

The task acceptance criteria required the complete staged diff to be reviewed untruncated before commit. Claude reports that only the F5 SQL and offline-test staged diff were shown in full before the first commit; the harness/helper review was limited to the fix diff, and the transcription was checked by line count and privacy grep. Report and run record were reviewed before the evidence commit. This requirement was not met for the complete first and final staged sets. The current independent review has inspected the committed source artifacts, but that cannot retroactively establish the required pre-commit review. Preserve this as a process deviation; do not claim the acceptance criterion passed.

### R59-R06 — ACCESS-002 is not open in the repository task state

**Severity: REPORT CORRECTION.**

The R59 report's final outstanding-risk bullet says ACCESS-002 is still open and asks whether the Owner should cancel it or request independent re-verification. That is contradicted by the current task branch's own `NEXT_ACTIONS.md`:
- item 29: V3-ACCESS-002 is DONE — ACCEPTED, PASS WITH LIMITATIONS;
- item 30: V3-ACCESS-002-R1 is DONE — ACCEPTED, F-01 RESOLVED, PASS WITH LIMITATIONS;
- item 105: the later duplicate issuance is SUPERSEDED BEFORE EXECUTION.

The R1 independent review explicitly says the correction satisfies its bounded task and that V3-ACCESS-002 and R1 may be marked DONE. The residual fact that the real `registry/hypotheses.jsonl` contents remain UNKNOWN / NOT VERIFIED is a documented compatibility/evidence risk, not an open ACCESS-002 acceptance task. No cancellation or duplicate re-verification report is warranted on the current evidence. If actual registry compatibility is later required, that must be a separately scoped and authorized task; it is not a reason to reopen the accepted synthetic correction.

## Verified implementation and Lab report summary

- Task compare: exactly seven added files; no pre-existing files changed or deleted.
- F5 source declares SECURITY DEFINER, pinned `search_path`, and `rss.writer_ctx = 'controlled'`; P0 is the first executable statement and appears once before locks and writes.
- Lock sequence is slot then optional attempt. Incident creation, next slot-event sequence, slot projection, and optional CREATED/RUNNING attempt closure are in the same caller transaction. No generation row is read or changed by F5.
- The report says 18 F5 offline tests and 19 unchanged F4 tests passed (37 total), with five mutation checks failing as intended. Not independently rerun.
- The report says the second Lab run passed 68/68 and that catalog ownership/configuration/EXECUTE boundaries, F4 invariance, concurrency and same-cluster shutdown were checked. These are supported by the retained sanitized record/transcription but remain host-reported, not independently reproduced.
- The function's default PUBLIC EXECUTE grant was revoked and EXECUTE granted to `rss_writer` in the Lab. This is an observed per-function ACL correction; future writer tasks must explicitly verify/revoke PUBLIC EXECUTE after each function creation. No blanket future default-privilege change is inferred.
- Synthetic rows and helper schema `r59t` remain in the persistent Lab database. No cleanup was reported. F4 source and catalog-check output were reported unchanged.

## Owner decision required

Resolve R59-R01 and R59-R02 before treating F5 as accepted or using it as a normative caller dependency.

**Decision A — exception boundary for invalid F5 arguments**
1. **Keep §7.4 unchanged:** only integrity violations may RAISE. The contract must define a bounded returned conflict/rejection outcome for unsupported incident reason and invalid generation-ID shape, including whether the hold is left unchanged. This adds/chooses result semantics and requires explicit Owner acceptance.
2. **Broaden §7.4:** explicitly permit a documented class of invalid-argument exceptions (including SQLSTATE `invalid_parameter_value`) for F5's malformed reason/ID inputs. This changes the common exception policy and requires explicit Owner acceptance.

**Decision B — precedence on an already-active hold**
1. **Active hold first (recommended):** after P0 and slot/optional attempt validation/locking, return the existing incident and perform any requested eligible attempt closure; ignore new incident-only reason, generation IDs and evidence reference because no new incident is created.
2. **Argument validation first (current behavior):** validate reason and generation-ID shape before slot locking; malformed new incident arguments raise even if the slot already has a hold, and optional attempt closure does not occur in that call.

No choice is made by this review. A decision on A does not automatically decide B.

## Final disposition

**FAIL — CONTRACT CONFORMANCE CORRECTION REQUIRED.** R59 demonstrates substantial implementation and Lab progress, but F5's current invalid-argument exception behavior contradicts the explicit common prologue. The active-hold precedence also needs an Owner decision before the function is treated as the settled caller contract. Preserve all R59 code and Lab evidence; do not overwrite or discard the first run. ACCESS-002 remains accepted as recorded in items 29/30, with item 105 superseded; no cancellation or re-verification task should be opened for it.
