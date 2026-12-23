# V3-RESEARCH-ARCH-001-R26 — Independent review

**Review date:** 2026-12-23  
**Reviewed execution commit:** `1d73ad34e881009538f6bceddb3bc2a9e0f21b70`  
**Execution branch:** `task/V3-RESEARCH-ARCH-001-R26-candidate-c-prototype-tests`  
**Review branch:** `review/V3-RESEARCH-ARCH-001-R26-independent-review`  
**Governing decision:** DL-035  
**Design baseline:** R25 Candidate C; R24 process-crash evidence  
**Review scope:** R26 task and Channel B report; consistency with R25 Candidate C semantics, R24 limitations and DL-035. No Lab access, prototype/harness inspection, test execution, database operation, DDL, or physical implementation.

## 1. Verdict

**PASS WITH LIMITATIONS — R26 provides useful reported evidence that Candidate C resolves R24's specific orphan-blocking behavior in the tested single-host process-crash prototype.** The report is appropriately candid about one failed assertion, the post-hoc supplementary I4b criterion, orphan accumulation, retry fairness, linear chain-verification cost and untested failure domains.

This verdict accepts the R26 results **as reported; they were not independently rerun or reproduced on Lab**. The prototype and machine-readable test results were retained in a private scratch directory and intentionally not published. Consequently, this review independently verifies the repository task/report, commit, changed-path scope and consistency of the written claims; it does not independently verify the Lab environment, containment, privacy scan, code behavior or numerical test outcomes.

R26 does **not** select Candidate C, resolve the final orphan-retention policy, select a head-anchor failure domain, prove power-loss durability, or authorize DDL, adapter, production journal, backup implementation or deployment.

## 2. Repository and deliverable verification

Compared the execution branch against its stated pre-execution commit `18d9d280460ec193521e10b8d7fcfb9acf000ede`.

- Execution commit: `1d73ad34e881009538f6bceddb3bc2a9e0f21b70`.
- Exactly one changed path: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R26-REPORT.md`.
- Change: one added file, 99 lines; no other path changed.
- The report correctly identifies the pre-execution commit (short SHA).
- The task required exactly this one Channel B deliverable and prohibited publishing harnesses, result JSON or private paths. The observed repository diff matches that requirement.
- `development/v3-build` was verified at `53e63f9bfcfd5bea0061885a1238e953abba37ad`, unchanged from the previously recorded value.
- `main` was verified at `44d82124b77f7e29da50e5b936c2f664dfe47c6e`. This is the already-advanced main ref reported before R26; the R26 execution commit is on the task branch and was not found to be a main change in this comparison.

GitHub branch/ref, commit and changed-path facts are independently verified. Lab filesystem observations, scratch containment, test invocations/results, privacy scan, staged-diff inspection and cleanup are Claude-reported evidence and were not independently reproduced.

## 3. Alignment with the task and Candidate C

### 3.1 Candidate identity and sequence

R25 describes a candidate as bound to operation identity, canonical payload digest, journal epoch and expected parent identity; it explicitly separates candidate existence from committed order. R26 reports:

- candidate identity is the SHA-256 of canonical candidate bytes;
- the candidate filename is scoped by parent event ID and a hash prefix of the operation ID;
- `seq = parent seq + 1`, so multiple candidate files may carry the same proposed next sequence while competing against the same parent;
- the verified head-linked chain, not candidate-file presence or the index, determines committed truth.

This is consistent with R25. The sequence interpretation is not a deviation: R25 does not require sequence reservation at candidate creation, and the reported model derives the next sequence from the expected parent. Only the head transition can make one contender committed.

### 3.2 Orphan behavior

The key R25/R26 objective is met by the reported H1/H2 results:

- a killed writer leaves an uncommitted candidate;
- a different operation can commit from the still-current head;
- the old candidate remains uncommitted and its reported digest, size and mtime remain unchanged;
- a retry of the original operation after the parent advances creates a new parent-bound candidate without duplicating the committed operation.

This directly addresses R24's reported behavior where an orphan blocked a different operation. The evidence supports a test-level resolution of that specific weakness, not a complete orphan lifecycle policy.

### 3.3 Idempotency, conflicts and fencing

The report describes same-operation/same-payload reuse against the current parent, conflict on different payload, stale-parent rejection and stale-epoch rejection. The lock is `flock` and is explicitly limited to single-host serialization. This matches the bounded task; it is not evidence of multi-host fencing or lock-free CAS.

### 3.4 Commit predicate and derived index

The reported commit predicate requires the verified head to reference the candidate and validates the chain back to genesis, including candidate digest, parent, sequence, epoch, payload digest, operation uniqueness and filename consistency. The index is not consulted for commit decisions and is rebuilt from the verified chain. Reported K1–K5 cover byte-for-byte rebuild equivalence and deletion/corruption/wrong-head recovery without changing committed truth.

This is materially aligned with the Candidate C requirement that the index be a derived cache rather than a second authority. As noted below, the evidence is the reported test design/results; the harness was not available for independent code inspection.

### 3.5 Integrity and crash behavior

Five parseable-but-altered JSON cases are reported as rejected by digest/chain verification. This fills the specific valid-JSON corruption gap left open by R24 for the tested committed-chain cases.

The six SIGKILL boundaries report either the prior or new head as authoritative, no partial final candidate and no invalid head. The report correctly avoids extending this to power loss, page-cache loss or device-cache loss. In particular, visibility of the replacement after C5 is not a power-loss durability proof.

## 4. Findings and limitations

### R26-R01 — One failed I4 assertion and post-hoc I4b (LOW)

I4 is correctly reported as **FAIL as executed**: the literal expected result was `COMMITTED`, while the observed result was one `ADOPTED_ORPHAN` and seven `IDEMPOTENT`. The R26 task acceptance criterion required same-operation/same-payload idempotency/adoption; it did not prescribe the literal response label `COMMITTED`. On the stated semantics, the observed result is consistent with the task's functional requirement and does not indicate a duplicate-commit defect.

I4b is supplementary evidence only. Its corrected criterion was introduced after observing I4, so it must not be used to rewrite the original I4 result or presented as a pre-registered test. The report handles this distinction appropriately.

**Disposition:** accepted with transparent deviation. Preserve I4 as FAIL as executed and I4b as post-hoc supplementary evidence.

### R26-R02 — Truncated operation-ID hash in candidate filename (MEDIUM)

The reported filename uses only the first 16 hexadecimal characters of SHA-256(operation ID), i.e. a 64-bit filename discriminator. The full operation identity remains in the candidate body and the report says filename consistency is checked, so this is not evidence of a silent overwrite. However, two distinct operation IDs with the same 64-bit prefix could collide at the filesystem slot and cause a false conflict or availability failure.

**Required before any implementation design is accepted:** use the full operation digest or a collision-safe encoding/registry, and explicitly verify that a filename collision cannot cause adoption, overwrite or identity confusion. A focused synthetic collision test should be included if a truncated discriminator is retained. This is a design-hardening finding, not a reason to reject the reported R26 result.

### R26-R03 — Orphan accumulation and retry fairness are unresolved (MEDIUM)

The race reports 600 published candidates, 100 commits and 500 uncommitted orphans across 100 rounds. The H1/H2 tests show that orphans no longer block a different operation, but they accumulate. The report also states that 302 losing operations remained uncommitted and no fairness guarantee exists.

These are two distinct concerns:
- **retention/capacity:** how long stale candidates remain and what auditable, safe collection/quarantine mechanism may eventually be allowed;
- **liveness/fairness:** whether repeated contenders are guaranteed or merely given opportunities to retry.

Neither is answered by the crash-consistency experiment, and neither should be silently converted into an implementation default.

**Disposition:** remain open for Owner review before selecting a production-relevant journal policy. No cleanup or deletion is authorized by this review.

### R26-R04 — Self-consistent mutation of an uncommitted orphan not tested (LOW)

The five valid-JSON alteration cases concern candidates on the committed chain (including a middle event and the head-referenced tip). The report explicitly says a self-consistent alteration of an uncommitted orphan was not tested. This is not a failure of the stated committed-chain integrity test, because an orphan is not part of committed truth. It is still a useful future test of retry/adoption behavior: a retry must not adopt bytes that no longer match the submitted operation and payload, even if the altered candidate is internally self-consistent.

**Disposition:** add to any follow-up verification before implementation; current report correctly discloses the gap.

### R26-R05 — Chain verification cost and scale are not established (MEDIUM)

The reported 38.4 ms per commit at 200 commits is not a controlled comparison with R24's A/B figures because the harnesses differ. Full chain verification under the lock is linear in chain length. Only 200 commits were measured, and directory growth, longer histories, recovery time and retention horizon remain untested.

**Disposition:** no performance winner can be declared. Before implementation, measure realistic expected event volume and compare full verification, cached verification with a defensible integrity boundary, and any segmented/checkpointed approach. Do not introduce a cache or segment layer without evidence.

### R26-R06 — Process-crash and single-host scope remains limited (LOW)

R26 uses SIGKILL and a single-host `flock`. It does not prove power-loss durability, multi-host fencing, independent head-anchor protection or whole-device rollback detection. These limitations are explicitly retained in the report and remain governed by DL-035 and the R24 review.

**Disposition:** accepted limitation. No durability or failure-domain claim is expanded.

## 5. Acceptance-criteria assessment

| Requirement | Review result | Basis |
|---|---|---|
| Exactly one Channel B report added | PASS | GitHub comparison: exactly one added path, 99 lines |
| Candidate C semantics documented and exercised | PASS WITH LIMITATIONS | Report describes parent-bound candidate, head-linked commit predicate and derived index; harness not independently inspected |
| Different operation proceeds after orphan | PASS AS REPORTED | H1 |
| Orphan bytes remain unchanged | PASS AS REPORTED | H1/H2 digest, size and mtime report |
| Same-operation idempotency and different-payload conflict | PASS WITH I4 DEVIATION | I4 literal status assertion failed; task-level semantic behavior is consistent; I4b supplementary only |
| At most one winner per parent race | PASS AS REPORTED | 100/100 rounds, 100 winners, 500 stale rejections |
| Derived index rebuild/loss/corruption | PASS AS REPORTED | K1–K5 |
| Valid-JSON committed-chain alteration rejected | PASS AS REPORTED | Five cases |
| SIGKILL boundaries leave valid prior/new head | PASS AS REPORTED | C1–C6; process-crash only |
| No write outside scratch / no existing data touched | NOT INDEPENDENTLY VERIFIED | Claude's report and declarations; raw evidence not available to reviewer |
| Power-loss durability / whole-device rollback | NOT ESTABLISHED | Explicitly out of scope and not claimed |

The execution status **COMPLETE WITH DEVIATIONS** is appropriate. The single I4 assertion failure and post-hoc supplementary check are disclosed rather than concealed.

## 6. Conclusions and next gate

1. R26 demonstrates, at the reported test level, that Candidate C's parent-scoped immutable candidates can leave stale orphans without blocking a different operation.
2. The head-linked chain and rebuildable index provide a coherent single committed-truth predicate in the prototype as described.
3. Candidate C has not been selected. R26 does not establish that it is superior overall to A, B, D or E.
4. Before a physical design can be accepted, the following remain explicit:
   - orphan retention, quarantine and eventual collection policy;
   - expected retry fairness/liveness behavior;
   - head-anchor failure domain and accepted rollback/loss risk;
   - full operation-ID collision handling in candidate naming;
   - scale/performance evidence at a realistic event volume;
   - optional focused test for self-consistent mutation of an uncommitted orphan.
5. No DDL, adapter, production journal writer, backup implementation, deployment or Production action is authorized by this review.

## 7. Final status

- R26 execution report: **COMPLETE WITH DEVIATIONS** — correctly disclosed.
- Independent review: **PASS WITH LIMITATIONS**.
- Candidate C: **NOT SELECTED**; promising test candidate, not an approved architecture.
- R24 orphan-blocking weakness: **resolved in the reported Candidate C test model**, not yet a production guarantee.
- Orphan retention/collection: **OPEN — Owner decision required**.
- Retry fairness/liveness: **OPEN — Owner decision required**.
- Head-anchor failure domain: **OPEN — Owner-reserved under DL-035**.
- Operation filename collision hardening: **OPEN before implementation**.
- Power-loss durability: **NOT VERIFIED**.
- Multi-host fencing and whole-device rollback/loss protection: **NOT PROVIDED / NOT VERIFIED**.
- DDL, adapter, implementation and Production: **NOT AUTHORIZED**.
