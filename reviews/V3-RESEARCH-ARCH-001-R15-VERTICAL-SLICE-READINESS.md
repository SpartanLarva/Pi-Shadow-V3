# V3-RESEARCH-ARCH-001-R15 — Research-only vertical-slice readiness

**Date:** 2026-12-23  
**Author:** ChatGPT  
**Result:** **REUSE MAP COMPLETE — IMPLEMENTATION IS BLOCKED ONLY AT OWNER-RESERVED PERSISTENCE / ACCESS CHOICES**

## 1. Scope

This is a non-binding readiness comparison for a research-only first vertical slice, following R14. It identifies existing capabilities that can be reused unchanged, gaps that require implementation, and decisions that DL-017 reserves to the Owner.

No code, tests, guarded data, runtime registry/access log, Lab, database, external retrieval or Production activity occurred. No p-value object, statistical method, architecture or persistence model is selected.

## 2. What can be reused unchanged

| Existing capability | Evidence | Reuse boundary |
|---|---|---|
| Global observation territory | `data_contract/observation_territory.py`; `data_contract/loader.py` | Keep `get_observation_territory()` as the sole membership authority. Continue routing all observation reads through the loader. Never infer scope from file listings or protocol-local symbol sets. |
| Discovery-period data reads | `data_contract/loader.py`; `protocols/exp0001_common.py`; `protocols/exp0002_events.py` | Existing unguarded periods can support a bounded research-only discovery run, subject to current territory and source guards. Do not use the legacy guard as a substitute for a fresh confirmation design. |
| Past-only, data-adaptive calculations | `protocols/exp0001_g_selection.py`; `protocols/exp0001_events.py`; `protocols/exp0002_events.py` | Reuse the demonstrated pattern of estimating tick/gate/rolling beta/quantiles from pre-event history. Each rule must be re-specified for the new hypothesis and its selection history recorded; EXP-0001/2 parameters are not automatically transferable. |
| Existing feature arithmetic | `protocols/exp0001_tr_atr.py` and its accepted callers/tests | Reuse only where the new discovery question actually needs TR/ATR14. Preserve existing arithmetic and separate workflow entry points. |
| Existing hypothesis file hash helper | `registry/register_hypothesis.py` | Useful historical mechanism for pinning a committed file and allowed months under the legacy loader. It is not a full S0/S3 spec-freeze or role-aware authorization system. |
| Pure registry/v2 validation and access-policy logic | `data_contract/registry_contract.py`; `data_contract/access_policy.py` | Reusable as pure validation/decision code for a future approved integration. Not currently an active loader authorization path; `attest()` is explicitly not a trusted security boundary. |
| Append-only access/claim ledger mechanics | `data_contract/ledger_v3.py`; `data_contract/ledger_store.py` | Reusable for their existing registration, claim, launch, exposure, close and release semantics. Do not assume they persist candidate cells, specs or scientific outcomes. |

## 3. What is missing for a genuine research-only vertical slice

### 3.1 Discovery and candidate lineage

No implemented module currently performs the Draft 09 S0/S1/S2 flow:
- define and persist a cycle's discovery window and pre-confirmation budget;
- enumerate the full grammar/candidate-cell universe;
- compute and record every cell's descriptive statistics;
- apply a predeclared promotion rule;
- preserve promoted and non-promoted dispositions and the selection history.

EXP-0001's G selection is a useful local example of a predeclared data-driven rule, but it does not provide a general candidate-cell engine or a multi-cycle history. EXP-0002's rolling event construction is similarly a one-off experiment, not a generic S1/S2 workflow.

### 3.2 Canonical specification freeze

Draft 09 proposes a canonical SPEC record and `spec_id = sha256(canonical JSON)`. Existing protocol files and the legacy hypothesis registration helper can pin source files, but no current workflow constructs and freezes a complete spec object that includes:
- hypothesis/null and statistic;
- selected features/grammar cell and parameter values;
- candidate family and all tested variants;
- discovery/confirmation boundaries and gap;
- source, code, environment and data-contract identity;
- the full selection rule and the information available when it was selected.

A source-file hash alone is not equivalent to this complete spec identity.

### 3.3 Confirmation data flow

No separate confirmation runner or fresh confirmation input exists in the inspected EXP-0001/2 paths. A future confirmation path must be a new, explicit dataflow, not a relabelled calibration shift or a second read of the discovery artifact.

The confirmation boundary must be established before confirmation data are read. The selected spec and family must be frozen first. Any gap, overlap/purge and data-availability semantics must be defined and included in the conditional-validity argument under DL-031.

### 3.4 Complete history and persistence

Draft 09 proposes CYCLE, CELL, SPEC, ATTEMPT and OUTCOME records. No current research source of truth records this sequence.

The existing V3 Ledger v3 is a strict access/claim ledger. Its current record types are registration, revocation, launch, resume, exposure, close and release. It does not store scientific candidate/selection/outcome records. Its source semantics explicitly leave event-time/availability-time alignment outside its contract.

The current state also records that there is no non-test launch writer/caller, UID-pool producer, E2 evidence producer/lookup or broker request consumer. The ledger store's durability does not make it an implemented research-cycle ledger.

## 4. Access-control readiness and Owner-reserved decisions

The current active loader:
- enforces the global observation territory before data-file reads;
- applies the legacy hypothesis-id/file-hash/allowed-month guard for guarded Vision months;
- does not call `access_policy.decide` or consume registry/v2/v3 records.

The pure registry/v2 and access-policy code is not wired into the loader. The current legacy loader explicitly rejects schema-bearing records. V3-ACCESS-001 already identified four Owner-reserved decisions that block policy wiring:

1. **Authoritative authorization source:** legacy hypothesis registry, registry/v2 policy, or registry/v3 ledger.
2. **Trustworthy identity:** how the loader receives identity derived from OS process context, rather than caller-supplied values or the in-process `attest()` stand-in.
3. **Legacy handling:** what happens to existing legacy registrations and protocol scripts that pass no hypothesis id.
4. **Source/role mapping:** how each loader function maps to policy sources, period roles and purposes, and where the quote lock and month-source definitions have one authoritative copy.

These are not routine implementation details. R15 does not choose among them. The real registry and access log remain NOT VERIFIED.

## 5. Implementation options compared

### Option A — discovery-only slice using existing data access, with no new persistent research state

**Scope:** run one bounded discovery scan using the existing loader and selected existing feature calculations; generate candidate statistics and a report as a controlled, one-off artifact.

**Advantages:** lowest implementation risk; no guarded data; no access-policy changes; reuses existing data and calculation code.

**Limitations:** cannot provide the autonomous S0–S7 lifecycle, durable per-cell lineage, cycle history or confirmation. If the outputs are not made durable under an approved source of truth, it is only a disposable technical demonstration, not an accepted research-engine slice.

**Assessment:** safe as a temporary computation demonstration, but insufficient as the first genuine vertical slice unless persistence/lineage is separately resolved.

### Option B — add research records to the existing Ledger v3

**Scope:** extend the current append-only ledger schema with research-specific records and transitions.

**Advantages:** existing store already provides append-only durability, chain validation, single-writer coordination and explicit recovery behaviour.

**Limitations:** the existing ledger is an access/claim authority with strict record types and claim semantics. Adding CYCLE/CELL/SPEC/ATTEMPT/OUTCOME changes its contract and couples scientific state to access-control state. It is not reuse unchanged; it is a new schema/architecture decision. The ledger is not currently connected to a production broker or loader either.

**Assessment:** technically conceivable, but not a routine extension and not authorized by DL-017. Do not implement without an explicit Owner decision.

### Option C — separate research-state persistence, leaving the access ledger unchanged

**Scope:** retain Ledger v3 for access claims and define a separate append-only research-state source for cycle, candidate, spec, attempt and outcome lineage.

**Advantages:** clear separation between authorization/exposure evidence and scientific research state; avoids overloading the access ledger; supports compute-once/persist-once lineage.

**Limitations:** introduces a new persistence mechanism and a new source-of-truth boundary. Schema, writer/recovery semantics, ownership, retention and relationship to GitHub evidence would need design and Owner approval. DL-017 expressly does not authorize new persistence/source-of-truth mechanisms.

**Assessment:** clean separation of concerns, but explicitly Owner-reserved. This note does not select it.

### Option D — use Git-tracked files as the research-state store

**Scope:** persist immutable cycle/cell/spec/attempt/outcome artifacts as repository files and commits.

**Advantages:** uses the existing project repository and Git history; no runtime database or separate service.

**Limitations:** the current repository is public; raw market data and private operational details are prohibited. Git commits are not a transactional runtime ledger, and per-cycle file commits may create operational and lineage problems. This would make Git history part of the research runtime source of truth, which has not been approved. The current `research/` directory is only a placeholder.

**Assessment:** not recommended as an assumed runtime design. It requires an explicit Owner decision about public/private research-state persistence and does not remove the need for strict record schemas.

## 6. Recommendation

Do not start S0–S7 implementation by silently extending the access ledger, reviving the legacy registry, or writing new runtime state into the public repository.

The safest path is:
1. retain the current loader and territory invariant unchanged for any discovery-only, unguarded data work;
2. keep the current V3 Ledger v3 limited to access/claim lineage unless the Owner explicitly changes that scope;
3. before a persistent autonomous research slice is implemented, obtain an Owner decision on the research-state source of truth (Options B, C or D, or another Owner-selected approach);
4. before any fresh confirmation read, resolve the four access-control decisions and define the complete-history/gap/freeze boundary; do not use guarded periods until the approved access path is implemented and independently verified;
5. only after these boundaries are resolved, define the smallest S0–S3 discovery/freeze slice, then add S4/S5 confirmation when the p-value method and DL-031 argument are supported.

This recommendation does not select a p-value or weaken the scientific requirements. It preserves the possibility of data-adaptive thresholds and parameters while requiring their selection rules and full history to be recorded.

## 7. Exact Owner decisions required before implementation

**Decision 1 — Research-state persistence/source of truth:** choose whether to extend Ledger v3 (B), create a separate research-state store (C), use Git-tracked artifacts (D), or direct a different approach. State whether Ledger v3 remains strictly an access/claim ledger.

**Decision 2 — Access-control authority:** choose the authoritative mechanism from the four V3-ACCESS-001 decisions, or direct a separate bounded design to resolve them. In particular, no implementation may assume registry/v2 or v3 is active in the loader.

No immediate Owner decision is required to continue non-production source analysis. These decisions are required before implementation that creates new persistent research state or opens a fresh guarded confirmation period.

## 8. Conclusion

Existing components provide a useful base for discovery calculations and territory-enforced data access. They do not yet provide an autonomous research workflow or its persistent lineage. The principal blocker is not a lack of statistical formulas; it is the absence of an approved, integrated research-state and confirmation-access path.

No code, tests, guarded data, runtime, Lab, database, external retrieval, architecture change, persistence change or Production activity was performed.
