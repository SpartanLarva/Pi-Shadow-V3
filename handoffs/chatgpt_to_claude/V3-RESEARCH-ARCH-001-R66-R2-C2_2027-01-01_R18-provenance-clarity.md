# V3-RESEARCH-ARCH-001-R66-R2-C2 — R18 representation semantics and validation-evidence precision

**Task ID:** V3-RESEARCH-ARCH-001-R66-R2-C2
**Date issued:** 2027-01-01
**Base:** `812816997e3d11df3ce68e27f0ce23a11ae7f48a`
**Task type:** bounded documentation correction only.

## Objective

Resolve two remaining internal inconsistencies in the R66-R2 proposal after R66-R2-C1. Do not reopen the withdrawn revision-pin design or broaden the architecture.

## Finding 1 — R-2 must not silently contradict R18 §4

The corrected proposal correctly states that physical format/codec is representation metadata and does not by itself define the semantic request (R18 §4). It then recommends R-1 with R-2 as the only evolution path, where R-2 treats a format/definition change as a new kind-contract version and therefore a new semantic identity/key.

These statements are not equivalent. A change to the logical payload/schema contract may justify a new kind-contract version under R18 §3. A physical encoding/codec change alone is explicitly representation metadata under R18 §4 and cannot be relabelled as a logical contract change without an Owner-approved change to the accepted identity rules.

Required:
1. Separate at least these cases:
   - logical payload/schema semantics change;
   - physical format/codec/encoding changes while logical semantics stay the same;
   - L2 definition file changes only because of metadata, validator reference or packaging, with no semantic change.
2. For the first case, state the existing R18-supported identity consequence.
3. For the second case, do not say a new kind-contract version is an existing/only permitted path. State that current R18/DL-044/F1 constraints leave same-key representation evolution unavailable, and that resolving it requires an explicit Owner decision and, if necessary, a successor to R18/DL-044/F1. Do not choose a new representation key, table or dimension.
4. For the third case, define whether the digest change is a semantic contract change or an implementation/package change. If the current L2 digest binding cannot distinguish them without changing identity, record the gap as unresolved; do not claim a new kind version is automatically correct.
5. Correct §1, §4, §5.3–§5.4, §9, §10 and §11 cross-references, the report and the findings disposition. Keep the revision-pin design withdrawn.
6. Keep S-2 as an Owner-reserved decision, but describe the exact alternatives honestly: (a) approve a deliberate identity-policy change; (b) keep one representation per semantic key and accept the limitation; or (c) commission a separately scoped representation-identity design. Do not present option (a) as an interpretation already supported by R18 §4.

## Finding 2 — O-2 evidence language must not overstate per-generation validation

The proposal correctly says no per-generation validator-build binding exists and self-attestation is not independent proof. However, §7.4 says O-2 can establish that a controlled non-production run “validated conformant bytes,” while §7.1 still includes validator identity as an element of the definition of “Validated”.

Required:
1. Distinguish:
   - what source-level review can establish about intended adapter behavior;
   - what a controlled test run can establish about that particular test execution;
   - what cannot be established for an arbitrary persisted generation after the fact.
2. State clearly that without a durable attempt/generation-correlated record, O-2 cannot establish that a specific persisted generation was validated by a specific build, nor independently prove the adapter's assertion.
3. If describing a controlled test run as successful, bind the claim to the test evidence and test object/run only; do not generalize it to all generations.
4. Make the word “Validated” in §7.1 explicitly a trusted adapter runtime assertion/contract in the first slice, not an independently auditable per-generation fact. If that wording is not safe, use a narrower term and define it.
5. Ensure §8 rows S-4, S-5, R-3 and P-1 express the same limit and do not imply P-1 is a passable evidence item.
6. Preserve the separation between format conformance, scientific validation, economic evaluation and production approval.

## Clarity correction

The evidence-gate rows in §8 currently use identifiers S-1…S-5 while the reserved Owner decisions in §9 also use S-1…S-7. Rename the evidence-gate identifiers to a non-colliding scheme (for example SRC-1…SRC-5, CAT-1a…); update all references. Preserve the reserved decision IDs S-1…S-7.

## Deliverables

1. Edit only the existing R66-R2 proposal in place.
2. Edit only the existing R66-R2 Channel B report in place.
3. Add a concise R66-R2-C2 disposition to the existing independent-review findings section.
4. Keep the proposal PROPOSED, O-2 BLOCKED and all Owner decisions unmade.

## Restrictions

- Documentation/research only. No code, SQL, DDL, database, PostgreSQL, Lab, runtime, tests, benchmarks, host/filesystem inspection, payload bytes, real/guarded/market data or Production activity.
- Do not edit DECISION_LOG.md, CURRENT_STATE.md or NEXT_ACTIONS.md.
- Do not create any schema, table, column, role, grant, adapter, registry, representation mechanism, sidecar or configuration.
- Do not change accepted R18, DL-044, DL-072, DL-073, DL-075, DL-076 or F1/F2/F3 signatures/results. Any change must be described as a possible successor decision only.
- No PR, merge, main or development changes.

## Acceptance criteria

- Physical-format-only evolution is not described as an R18-supported new kind-contract version.
- Semantic payload/schema changes and physical representation changes are clearly distinguished.
- Any policy change required to support same-semantic-key representation evolution remains Owner-reserved and unselected.
- O-2 claims distinguish source intent, test-run evidence and per-generation provenance; no overclaim remains.
- Evidence-gate identifiers no longer collide with Owner decision IDs.
- The full affected sections and report are internally consistent; stale claims are corrected.
- Full staged diff reviewed; privacy scan and required pre-commit hook pass without bypass.
- Report exact commit, parent, changed paths and actual checks.

No tests or runtime verification are authorized or expected.
