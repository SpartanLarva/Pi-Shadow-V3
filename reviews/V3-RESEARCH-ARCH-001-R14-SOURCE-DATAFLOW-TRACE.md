# V3-RESEARCH-ARCH-001-R14 — Discovery / freeze / confirmation source trace

**Date:** 2026-12-23  
**Author:** ChatGPT  
**Result:** **SOURCE TRACE COMPLETE — NO IMPLEMENTED S0–S7 CONFIRMATION PIPELINE; FRESH CONFIRMATION NOT INSTANTIABLE FROM CURRENT EXPERIMENT CODE ALONE**

## 1. Scope and source baseline

This is a read-only source/document trace for NEXT_ACTIONS #49. It maps the actual V3 paths that generate discovery candidates, select/freeze parameters or specifications, construct outcomes, and gate access to later periods. It does not access guarded data or runtime registries and does not change code, architecture, persistence, territory or Production.

Repository: `SpartanLarva/Pi-Shadow-V3`.

- `development/v3-build` was verified at `53e63f9bfcfd5bea0061885a1238e953abba37ad`.
- `main` was verified at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.
- The R13 review ref used for the source trace, `8a7f9dac60ba7e449d2f7853c51872e0de95dfac`, compares as 72 commits ahead and 0 behind development; the compare result lists documentation/review changes, not changes to the source files inspected below. The source trace therefore reflects the same implementation files as the verified development HEAD.
- Draft 09 is PROPOSED — NOT APPROVED. `docs/V3_BACKBONE_SPEC_DRAFT.md` is explicitly a draft and states that it does not prove loader enforcement or implementation.

## 2. Actual discovery and parameter-selection paths

### 2.1 EXP-0001: data-driven G selection, then discovery-period testing

Relevant sources:
- `protocols/exp0001_g_selection.py` — blob SHA `76f95e93676412c6ea554dcf6b81ab620df87d3e`
- `protocols/exp0001_events.py` — blob SHA `ec05709f3796d14671f42eb9d0b0e1ce1184f687`
- `protocols/exp0001_primary.py` — blob SHA `cce6badbebbf1da24be3588e204e95d0a35a1026`
- `protocols/EXP_0001_protocol.md` — blob SHA `a5f44b39618630d1e0a078181ee00bd9ff974581`

Observed flow:
1. `exp0001_g_selection.py` loads the first six months (January–June 2026) through `exp0001_common` / the V3 loader. It derives tick and gate from the preceding 30 days and records distribution-only quantities. It does not read returns or create events.
2. It evaluates the predeclared candidate set `G ∈ {3,5,10,20}` and chooses the smallest G whose p90 of the symbol-month share of bars with range ≤2 ticks is ≤10%.
3. `exp0001_events.py` hardcodes `G=10`, `H=12`, `WS=(2016,8640)`, and `QS=(0.05,0.10,0.20)`. It reads January–June only, builds events using past-only rolling fits and writes `EXP_0001_events_discovery.parquet`. The output includes forward return fields.
4. `exp0001_primary.py` reads that same discovery event artifact and calculates the bootstrap tests over its variants. It does not load a separate July–September confirmation input.
5. The protocol text describes July–September as a verification period for the frozen variant and October–November as repetition. In the inspected executable paths, the event builder uses `C.MONTHS[:6]` (January–June), and the primary script reads only the resulting discovery artifact. No separate EXP-0001 verification runner or fresh confirmation input path was found in the tracked `protocols/` tree.

Interpretation:
- EXP-0001 demonstrates a useful existing pattern: a parameter can be selected by a predeclared rule using distributional data without reading returns, then hardcoded into the event-building script.
- This is a one-off experiment workflow, not an autonomous multi-cycle candidate scan / promotion / spec-freeze engine.
- The protocol's stated freeze commit/tag is not evidence that a reusable immutable SPEC record or confirmation boundary is implemented.

### 2.2 EXP-0002/H1: rolling discovery construction and same-artifact inference

Relevant sources:
- `protocols/exp0002_events.py` — blob SHA `e57b6204b22112b1f5d4ef22d3b4d8339a043a0e`
- `protocols/exp0002_primary.py` — blob SHA `65e53786ba9d66f581f1c18c7f8a0e80a10663e9`
- `protocols/exp0002_a3_run.py` — blob SHA `4b21a023dc7490093c39bb5e47a79863a9501a9e`
- `protocols/exp0002_a3_report.py` — blob SHA `72631c107149ebccd8f8f54cbbcb88962f41636d`
- `protocols/EXP_0002_H1_protocol_v1_1.md` — blob SHA `fc97b5d21dda37cd6adb4cd17353f8447ba0ec7d`
- `protocols/EXP_0002_H1_amendment_a3.md` — blob SHA `79615dda75a4b6b05a08069e920bef2c147cb8a1`

Observed flow:
1. `exp0002_events.py` reads January–July 2026 (`MONTHS = 2026-01…2026-07`) through `data_contract/loader.py`. For each symbol/day it estimates beta, Qg, QB and the placebo median from the preceding 30-day window, applies predeclared eligibility/event/cooldown rules, and writes the discovery event and eligibility artifacts.
2. The event rows include forward coin and BTC returns for the registered horizons. The builder's output is explicitly named `EXP_0002_H1_events_discovery.parquet`.
3. `exp0002_primary.py` loads that same event artifact and computes the four predeclared (q_B, H) variants, day-level event-minus-placebo statistic, moving-block bootstrap with fixed `L=5`, and Holm correction. It does not select a new spec from a candidate-cell ledger, freeze a SPEC object, or read a separate confirmation period.
4. `exp0002_a3_run.py` uses the same January–July data. Its shifts retain the real event/signal/threshold construction and move future return windows by circular whole-day offsets within the same finite period; invalid windows are dropped. `exp0002_a3_report.py` uses those shift accumulations for calibration and reads the same discovery event artifact for the secondary nominal analysis.
5. The registered H1 v1.1 protocol explicitly states that no months ≥2026-08 were authorised. Its a3 amendment describes shifted future windows as a null construction, not a fresh out-of-sample confirmation period.

Interpretation:
- EXP-0002 has data-adaptive rolling estimates within its registered event definition, but its tested variant family is fixed in code.
- The primary inference uses outcomes from the same discovery-period event artifact. The a3 circular shifts are an internal calibration construction, not independent future confirmation.
- EXP-0002 therefore does not instantiate the S3 freeze → confirmation boundary proposed in Draft 09 and cannot be treated as evidence of conditional validity under DL-031.

## 3. Specification freeze and hypothesis registration

### 3.1 Existing legacy registration helper

`registry/register_hypothesis.py` (blob SHA `8a72ed5654d51da78d7bdb5e69310ae29534993b`) appends a legacy record containing:
- hypothesis id;
- file path and SHA-256;
- allowed months;
- Git HEAD and registration timestamp.

This can pin one committed hypothesis file and restrict the months requested by the legacy loader. It does not, by itself, represent the complete S0/S3 record proposed in Draft 09: candidate cells scanned, promotion rationale, full canonical spec, family membership, parameter estimates, confirmation boundary and prior-cycle history are not captured as one cycle/spec lineage.

### 3.2 Registry v2 / access-policy code is not the active loader path

- `data_contract/registry_contract.py` (blob SHA `984e16c14881e9236c8506e7064ffd768ab7de18`) defines a pure registry/v2 contract with component identity, protocol commit/tree/entrypoint/environment hash and role-specific period claims.
- `data_contract/access_policy.py` (blob SHA `0f4b488cf1cd41af7fadbd96696ad3ebcdb30f9a`) is a pure decision layer. Its own header says the in-process `attest()` is not a security boundary and that a future broker must build identities from OS process context.
- The inspected `data_contract/loader.py` (blob SHA `e63ac7a62e9409a7bbe3430c705d43fda2ba0091`) imports the observation-territory module but does not call `registry_contract` or `access_policy`. Its active `_legacy_registry` path explicitly rejects any registry record containing a `schema` key, including registry/v2, and interprets only the legacy record shape.
- The tracked `registry/` directory contains the registration helper and loader-guard test; no tracked `hypotheses.jsonl` registration data was present in the inspected tree. The live/runtime registry was not accessed and remains NOT VERIFIED.

This is a real source-level distinction: role-aware registry/v2 and its access policy exist as pure components, but they are not the access path used by the current loader. Do not treat the role matrix in the backbone draft or registry/v2 contract as proof that a role-separated confirmation run is already enforced end-to-end.

## 4. Data territory and access boundary

The current loader routes symbol membership through `observation_territory.get_observation_territory()` and checks territory before reading data, consistent with DL-018. This is the actual observation-scope authority and must remain unchanged.

The loader's month guard begins at `2026-08`. A guarded read requires a hypothesis id and a matching legacy registration whose file hash and allowed-month list cover the request. This is a data-access gate, not a confirmation workflow: it does not establish that discovery and confirmation samples are independent, that a gap has grown appropriately, or that a spec was frozen before confirmation.

No guarded month was read for this review. No runtime registry or access log was inspected.

## 5. Existing ledger capability is not a research-cycle ledger

`data_contract/ledger_v3.py` describes a Phase 1B append-only registry/access ledger. Its record types are registration, revocation, launch, resume, exposure, close and release; its claims govern period/source/operation/symbol access. It does not currently define the Draft 09 research records CYCLE, CELL, SPEC, ATTEMPT and OUTCOME.

It may be reusable for access/claim lineage within its stated contract. It must not be silently repurposed as a research-result ledger or extended with new record types under this source-trace task. Any such persistence/ownership change would require a separately scoped design and the necessary Owner decision.

## 6. Complete pre-confirmation history: what exists and what is missing

For the existing experiments, the source-level history is fragmented across:
- registered protocol text and amendments;
- source scripts and their Git versions;
- data/period selection in the scripts;
- generated discovery event artifacts and run-info files;
- calibration and primary result artifacts.

EXP-0001's G selection uses a predeclared distribution-only rule and the frozen value is hardcoded in the event builder. EXP-0002 computes rolling historical parameters and candidate events, then evaluates outcomes from the same discovery artifact. Neither has a cycle object or a complete history object that captures all adaptive choices and prior-cycle outcomes.

For a future P1 cycle, the conditioning history H_k must include, at minimum:
- all prior discovery observations and derived features that influenced candidate generation;
- the full candidate-cell universe scanned and each promotion/non-promotion disposition;
- selected spec and family identity, canonical spec hash, code/protocol/environment identity;
- all data-adaptive parameter estimates and the rule/version that selected them;
- discovery/confirmation period boundaries, gap and any overlap/purge decisions;
- prior confirmation attempts, outcomes and all S7 choices that influence the next cycle;
- the pre-confirmation alpha_k allocation and the information used to set it.

Draft 09 proposes records for these items (CYCLE, CELL, SPEC, ATTEMPT, OUTCOME) and an explicit S0–S7 boundary, but marks relevant code as NEW. No corresponding autonomous workflow implementation was found in the current tracked source tree.

## 7. Can a growing gap and fresh confirmation segment be instantiated now?

**Not through the current experiment code alone.**

- EXP-0001's protocol describes a July–September verification period, but the inspected event and primary scripts are discovery-only (January–June); no executable verification path is present in the tracked protocol scripts.
- EXP-0002's protocol has no permission for months ≥2026-08, and its event builder, primary test and a3 shifts all use January–July.
- The loader has a guarded-period mechanism, but the active mechanism is legacy registration, not the role-aware registry/v2 policy. A guarded month gate is not a time-series split design.
- No current source defines or estimates a growing deletion gap g_n, freezes a confirmation segment after a complete history, or demonstrates a separate future confirmation run.
- The backbone draft describes Discovery, Validation Holdout and Final Confirmation roles, but is explicitly a draft and states that loader enforcement is not established.

A fresh future period could be considered in a new, separately authorised protocol, but that would require an explicit specification of the data boundary, freeze point, access registration and dependence/gap argument. It is not a configuration-only activation of an existing confirmation pipeline. No guarded data was accessed to test feasibility.

## 8. R14 conclusion and next step

R14 is complete with the following source-grounded conclusion:

1. There are useful existing experiment components to reuse: past-only rolling estimates, data-driven G selection, territory-enforcing loader reads, protocol file hashing and a guarded-month gate.
2. There is no implemented autonomous S0–S7 candidate scan, promotion, immutable spec freeze, per-cycle history, or fresh confirmatory run in the inspected V3 source paths.
3. The current experiments do not supply a valid empirical confirmation split for P1. EXP-0001's verification is protocol-only in the inspected code; EXP-0002's primary outcomes and a3 shifts remain within the discovery data period.
4. The registry/access and ledger components must be respected as they currently exist; their presence does not mean the proposed role-separated workflow is wired end-to-end.

**Recommended next bounded action:** prepare a non-binding, evidence-backed implementation-readiness comparison for a research-only first vertical slice: identify which existing components can be reused unchanged, which gaps require code, and which would require Owner approval because they change architecture, persistence or access policy. Do not implement, read guarded data, extend the ledger, wire the broker, or select a p-value as part of that comparison.

No tests were run. This was source/document inspection only.
