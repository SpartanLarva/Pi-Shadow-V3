# PI SHADOW V3 — Production Deployment-Topology Decision Brief

**Draft 0.3** — successor of Draft 0.2 (SHA-256 `13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d`, 18,573 bytes, 284 lines, LF, final newline; preserved unchanged; historical baseline, not the current authority source). Change map: `PI_SHADOW_V3___Topology_Brief_DRAFT_02_TO_03_CHANGE_MAP.md`.

**Phase:** 1C-0 / E2-D04  
**Status:** DOCUMENT-ONLY DECISION BRIEF — PROPOSED / NOT APPROVED  
**Authorization:** owner-authorized DOCUMENT-ONLY architectural design preparation and source-alignment review (task "Production V3 Deployment-Topology Decision Brief Draft 0.3", received 2026-12-16 07:16 Europe/Sofia as a pasted task text); scoped to that text. Architectural lead ChatGPT; executor/challenger Claude.  
**Baseline (verified on Lab, 2026-12-16):** Master Continuity R10.22 and Current State R10.22 (manifest 3/3 OK); R10.23 continuity records (manifest 15/15 OK); Mapping Feasibility Draft 0.4; the five phase-specific sources of §2. No document was reconstructed from chat history.

## 0. Status vocabulary used in this brief

- **OWNER-ACCEPTED** — an owner decision explicitly accepted and recorded in a source document; scope limited to its exact wording (Mapping Draft 0.4 §3.1 convention). It does not elevate the document that records it.
- **SOURCE-VERIFIED** — a fact read from a named source in this task or carried from a named earlier verification; bounded to what that source covers.
- **PROPOSED** — set out in a source or here as a candidate; not accepted.
- **OPEN** — undecided or unestablished.
- **NOT PROVEN** — a technical claim for which no sufficient evidence exists (neither shown true nor shown false).
- **NOT APPROVED / NOT AUTHORIZED / NOT ADOPTED** — approval, permission or adoption has not been given.
- **NOT VERIFIED** — a statement whose evidence was not checked by the executor.

## 1. Purpose

Identify, without inventing production values, which owner decisions are genuinely ready for the move from the logical Production V3 integration design to a deployment-specific design, and which must wait for missing technical evidence. Three related but separate questions remain: (1) the canonical Production Access Ledger location and configuration source (D-01); (2) the coordinator and worker deployment/unit topology (D-02.A, D-02.B, D-02.C); (3) the trusted Ledger writer OS principal (D-03).

This brief selects no production value and authorizes no implementation, Lab change or deployment. It does not force the five subdomains into owner decisions: only those that are ready appear in the agenda (§8).

## 2. Source verification and version alignment

Verified before drafting (details, paths and hashes in `PI_SHADOW_V3___Topology_Brief_DRAFT_03_SOURCE_INVENTORY.md`):
- Draft 0.2 baseline: SHA-256 `13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d`, 18,573 bytes, 284 lines, LF endings, final newline.
- R10.22 manifest `sha256sum -c`: 3/3 OK. R10.23 manifest `sha256sum -c`: 15/15 OK.
- The R10.12 candidate manifest (`SHA256SUMS_R10.12_CANDIDATE.txt`): all six files OK.
- The five candidate sources of the task are the latest versions present in the Lab archive (`/tmp/Project`, all sub-folders searched by file-name family): Contract 2.4 (file suffix `24`), Proposal 0.8 (`08`), Register 0.60 (`060`), Human Decision Sheet 0.44 (file suffix `45`; the header says Draft 0.44, the task's candidate number), UID Producer/Broker Contract 0.6 (`06`). No newer file of any of these families exists. Their hashes equal the pointers recorded in Master R10.22 §4.2.1 and §38. No version transition was therefore needed.
- Draft 0.2's baseline line stated Master R10.13 and "Collaboration Protocol 2.0 active (2.1 draft not installed)". R10.22/R10.23 Current State §5 records the presence/current version of the Protocol 2.0 Project copy as `NOT VERIFIED`; this brief does not repeat the "active" claim, and Protocol 2.1 stays `DRAFT / NOT ACTIVE`.

**Source-age caveat (version transition inside the pointers).** All five phase-specific sources were last revised on 2026-12-13 (R10.12). They predate Launch Attempt Identity Option A (R10.15), Alternative 1 + Reading X (R10.16), Variant A (2026-12-16), Mapping Draft 0.4 and the closed global non-reuse audit. Where they still say that unit-name reuse is "outside the accepted policy until systemd has released/unloaded the failed unit" or that identity reuse "remains blocked until systemd release/unload is positively established" (Contract 2.4 §9 items 10 and 13, §19.1 and the Draft 0.8 note; Proposal 0.8 §5 coordinator/helper crash row, §9 item 8; Owner Decision Review 0.6 §4), that wording is historical. The operative rule is Variant A (§3). These sources are not edited.

| Code | Source | Path (under `/tmp/Project`) | SHA-256 | Bytes | Lines |
|---|---|---|---|---|---|
| S-A | Access Ledger Launch-Writer Integration Contract Draft 2.4 (file suffix 24) | `R10.12/PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_24.md` | `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3` | 100649 | 1905 |
| S-B | Production V3 Integration Design Proposal Draft 0.8 (file suffix 08) | `R10.12/PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_08.md` | `afd3024c44c37eb5f389aa7c7802d39b822a6983cd1a4c0c13ba42986950d4cc` | 38445 | 731 |
| S-C | Decision and Criteria Register Draft 0.60 (file suffix 060) | `R10.12/PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_060.md` | `d0541ac1e7d1075878dcbac57dda537eca8878271e35c3ce96f05f1c719d8051` | 176697 | 2131 |
| S-D | Human Decision Sheet Draft 0.44 (file suffix 45) | `R10.12/PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_45.md` | `fe3b75a139f6183328c58f67d844d6fe18402b505ab602fea58b2ba192f1a005` | 71105 | 1339 |
| S-E | UID Producer/Broker Invocation-Binding Contract Draft 0.6 (§§2, 4 only; §3 NOT ADOPTED) | `R10.12/PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_06.md` | `b21a380ba8d46c5114c552358a47c843df5d840f2b52e18d13066c79272e1733` | 13975 | 130 |
| S-F | Master Continuity R10.22 | `R10.22/PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.22.md` | `291a82c4a91b0fe2c97a1e102447a50aabd00d13c0c95836bae0317b63431c07` | 235912 | 3569 |
| S-G | Current State R10.22 | `R10.22/PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.22.md` | `4128d0cb9e4d9d82c40e2e93a0fc6d2d0108ff65b95f49bc0d93fb101717d92e` | 13918 | 127 |
| S-H | Mapping Feasibility Draft 0.4 (NOT APPROVED) | `R10.23/PHASE_1C_0_E2_D04_REVERSIBLE_UNIT_NAME_MAPPING_CONTRACT_FEASIBILITY_DRAFT_04.md` | `9c556051cc66c253177724a7987832a4a2a2317e9d221ce2128d01241e6864c9` | 40363 | 141 |
| S-I | Owner Decision Record R10.19 (Variant A, §9) | `R10.19/PHASE_1C_0_E2_D04_UNIT_NAME_IDENTITY_DISCOVERY_OWNER_DECISION_RECORD_2026-12-16_R10.19.md` | `60691e9365c6d98775d16da31e85cb6be559af4a3dda65cf321317148139278d` | 8728 | 94 |
| S-J | Global Non-Reuse Audit Draft 0.2 (CLOSED — NOT PROVEN) | `R10.20/PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_HELPER_UNIT_NAMES_FEASIBILITY_AUDIT_DRAFT_02.md` | `6d70a9761322ab1ce19d20428149d411164b4284f9647f5f54099b51bba42b92` | 22168 | 126 |
| S-K | Global Non-Reuse Audit Closeout Record Draft 0.1 | `R10.20/PHASE_1C_0_E2_D04_GLOBAL_NONREUSE_AUDIT_CLOSEOUT_RECORD_DRAFT_01.md` | `d212aa4e4d4cbee1e928f29be617cf14396cf994b92bb1d72cfff157a63b8e07` | 7062 | 67 |
| S-L | D-02.A Coordinator Lifecycle Owner Decision Review Draft 0.6 (decision record PENDING) | `R10.13/PHASE_1C_0_E2_D04_COORDINATOR_TOPOLOGY_OWNER_DECISION_REVIEW_DRAFT_06.md` | `111cf9aeaa542edaab26112a53977ed2cb626ebb3c8fe5a7f56eacabdf491f90` | 27488 | 327 |
| S-M | Production Deployment-Topology Decision Brief Draft 0.2 (baseline; not current authority) | `R10.13/PI_SHADOW_V3___Production_Deployment-Topology_Decision_Brief_DRAFT_0.2.md` | `13f9c4421a379d5bf9efe67f9ec6ce35e38e2f5915bb3f72556803cb3c06811d` | 18573 | 284 |
| S-N | Master Continuity R10.12 (historical pointer source for S-A…S-E) | `R10.12/PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R10.12.md` | `97e7a549b60050588ce0faa219d842c7897a71791ffad6715998351c2ec2cc39` | 184128 | 3142 |
| S-O | Master Continuity R10.23 | `R10.23/PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-16_R10.23.md` | `50ed69bbfcce9349cd78f6a218e1a9a0431b4a8b249e447746cf7ff947ab1c3e` | 242941 | 3604 |
| S-P | Current State R10.23 | `R10.23/PI_SHADOW_V3_CURRENT_STATE_2026-12-16_R10.23.md` | `94c13307ce28091de5095c3988a4f79787c440d91eec3b5273efb611c29100f7` | 16353 | 136 |

Status of every source above as a document: working/draft; none approved. Register 0.60 and Human Decision Sheet 0.44 carry no D-01/D-02/D-03 identifiers (searched); those identifiers originate in the topology brief and its derived artifacts and appear in Master R10.22 only as `OPEN`.

## 3. Current accepted architecture constraints (preserved exactly; not widened)

**OWNER-ACCEPTED decisions (scope as stated):**
1. **Launch Attempt Identity, Option A** (R10.15; Master §40): `launch_attempt_ref = launch_id`; correlation identity only, created and held by the trusted launcher before Ledger append; no independent durability; pre-append uniqueness is the generator's responsibility; no new field, journal, registry or identity abstraction; the durable pre-append anchor stays `OPEN / NOT PROVEN`.
2. **Alternative 1 + Reading X** (R10.16; Master §41; naming policy only): a deterministic and reversible unit-name mapping; an enumerated, already-materialized unit name identifies/recovers its originating `launch_id`; the unit name is an existing host-managed representation, not a new identity abstraction, registry, journal or persistence mechanism; no recovery or durability guarantee.
3. **HD-E2-D04-UNIT-IDENTITY-03, Option A:** one distinct, globally non-reused worker unit identity per durable Ledger launch/resume attempt (cardinality only; no mechanism selected).
4. **HD-E2-D04-UNIT-SCOPE-05, Option B:** permanent non-reuse is scoped to durable Access Ledger `launch`/`resume` attempts; a pre-append activation that fails before durable append is an aborted preparation, not an authorized worker launch; it must not reach worker `ExecStart=` and has no broker authorization; no permanent project-level identity history is required for such helper-only activations. The original wording's final sentence ("Reuse is outside the accepted policy until systemd has released/unloaded the failed unit.") is retained only as historical source wording and is superseded by item 5.
5. **Variant A** (2026-12-16; Owner Decision Record R10.19 §9): a systemd unit name once materialized for any Pi Shadow launch preparation is never reused, including after release/unload and for failed pre-append helper-only activations; a later attempt needs a fresh `launch_id` and a fresh deterministically mapped unit name. How global non-reuse is guaranteed without permanent project-level history is not decided (§3.3).
6. **HD-E2-D04-ORDER-04, Option A (event ordering only):** `systemd unit activation → actual PIDFD / GetUnitByPIDFD() InvocationID attestation + cgroup cross-check → independent E2 read-only gate → durable Access Ledger append → worker ExecStart`. No systemd directive, helper process model or credential mechanism is thereby approved.
7. **OS-level Access Ledger sole-writer requirement:** one OS-enforced writer principal; the worker has no Ledger file or directory mutation authority.
8. **`recover_uncertain()` responsibility** belongs to the same trusted writer identity as append/commit; it authorizes no recovery trigger, automatic recovery or mutation procedure.
9. **HD-E2-09:** per-invocation UID-pool lease; worker is a direct broker client; no broker proxy; broker authorization principal `(unit, InvocationID)`.
10. **HD-E2-D04-ABORT-02:** responsibility boundary only — one trusted V3 launch coordinator carries orchestration and failure-reconciliation responsibility; no second Ledger, UID journal, proxy or independent recovery authority.
11. **HD-E2-D04-RUNNING-01:** `RUNNING` means durable authorization/lease recorded, not proof that the worker has started; lease time begins at durable append.
12. **UID-pool authority scope** (`OWNER-ACCEPTED / SCOPE ONLY`, as recorded in Current State R10.22 §4): UID allocation and lease lifecycle; no Ledger mutation authority; a durable lease anchor is conditional and `NOT PROVEN`.

**Not decisions, preserved as status:** Mapping Feasibility Draft 0.4 — `DOCUMENTARY FEASIBILITY SPECIFICATION / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION`. UID Producer/Broker Contract 0.6 §3 (`ExecStartPre=!`) — `NOT ADOPTED`. Wider E2 design and "Access Ledger is the single scientific launch-authorization source" — documentary classification discrepancy preserved (Proposal constraint `NOT APPROVED` in Draft 0.2 §2 versus `OWNER-ACCEPTED` in other sources, as recorded in Review 0.6 §4); not resolved here.

### 3.3 Global non-reuse audit boundary
The bounded Global Non-Reuse Feasibility Audit is `CLOSED — NOT PROVEN` and was not repeated or broadened (no repository, host, branch, directory, service, systemd state or journal was searched for this brief). The global non-reuse proof obligation remains `OPEN / NOT PROVEN`. No production `launch_id` generator and no trusted helper-only caller were found in the inspected V2/V3 trees; the owner's assessment that they likely do not yet exist is `OWNER-REPORTED ASSESSMENT / NOT SOURCE-VERIFIED`. Variant A is not proof that a globally unique name-generation mechanism exists.

## 4. Architecture constraints that apply to every domain

- No second Ledger; no parallel UID journal; no new identity registry or persistence authority; no general-purpose orchestration layer.
- No implicit production configuration; no production path inferred from tests, V2, Phase 1A `PISHADOW_REGISTRY_DIR` or the Exchange Info collector (`EXCHANGE_INFO_DIR`).
- E2 remains an independent read-only observer under its existing canonical design. Read-only consumers (E2, broker) use the read-only `load_state()` API, not `Ledger()` (which opens the file `O_RDWR`).
- Scientific evidence, economic evaluation and production approval remain separate; Human Approval remains the only production gate.
- No `root`, `v3-research`, `pishadow-data` or new account is selected without evidence and an owner decision. No path, key, directory, account, unit name or deployment value is invented.

## 5. Domain assessments

Source codes S-A…S-P are defined in §2.

### 5.1 D-01 — Canonical Ledger path and configuration source

- **Current status:** OPEN (owner decision).
- **Evidenced facts:** a bounded read-only review (2026-12-13T14:39Z, repository HEAD `d0f4d1581f08df5c54cec14849de086327051f23`) found no configured production Ledger path or key, no production caller, no V3 coordinator or worker unit; the only filtered V3 units were the Exchange Info collector and its timer; the result is bounded to that scope, not host-wide (S-A Draft 1.7 addendum; S-B §§1, 2.2). Phase 1A `PISHADOW_REGISTRY_DIR`, `EXCHANGE_INFO_DIR`, test and measurement paths are not Ledger paths (S-A). The current store mutates the Ledger parent directory (intent markers, sidecars, rename/unlink, `ftruncate`, `fsync`), so file-only append rights are insufficient (S-B §2.1 item 2; S-A §4.2). `ledger_v3.py` and `ledger_store.py` are untracked research code (S-A §9 item 8; carried from Mapping Draft 0.4 S4).
- **Unresolved assumptions:** that a V3 configuration authority exists and is suitable (none evidenced); any path, key or parent-directory chain; who may modify the configuration.
- **Technical dependencies:** coupled with D-03: no candidate path may be accepted unless its parent-directory chain is identified and evaluated in the same authorization boundary (S-M §3; S-B §6). Required before the permissions review (§10).
- **Security implications:** the configured path defines which directory chain must be writer-only; a configuration source writable by a worker or by `v3-research` would let the path be redirected (inference). One source of truth and one canonical path shared by writer and read-only consumers are the stated conditions.
- **Available alternatives:**
  - **A — existing V3 configuration authority:** viable only if a real existing authority is identified and shown suitable; currently `NOT EVIDENCED`. Consequence if retained: the identification must come first; no value can be set before it.
  - **B — dedicated deployment configuration entry:** one entry defining one canonical path. Consequence: a new configuration element enters the design (not a new Ledger or journal); its location, ownership and protection become part of the D-03 boundary.
  - **C — keep OPEN.** Consequence: the permissions review stays blocked.
- **Ready for owner decision:** **principle level only** (A / B / C). Not ready for any path, key or value.

### 5.2 D-02.A — Coordinator lifecycle

- **Current status:** OPEN. The Owner Decision Review Draft 0.6 (S-L) presents the decision; its owner decision record is `PENDING`; its technical recommendation (not an owner decision) is Option C.
- **Evidenced facts (S-L §2, bounded to repository HEAD `d0f4d158…`, 151 text-like files, not host-wide):** trusted launch-request intake (C1), durable pending-attempt identity (C2) and UID allocation/lease authority (C3) are each `MINIMAL V3 CAPABILITY REQUIRED`; no production launch caller exists; the Ledger's append serialization applies at append time only; neither Persistent, On-Demand nor Persistent-with-delegated-execution is demonstrated as a complete safe lifecycle.
- **Unresolved assumptions:** which model survives coordinator interruption and resume ownership; that a persistent service is needed merely because it is convenient is explicitly not accepted (S-M §4).
- **Technical dependencies:** none upstream among the D-items; downstream it informs the coordinator/writer process relationship (D-03) and the pre-start context (D-02.C).
- **Security implications:** persistent — a long-lived trusted process with its own supervision and stall detection; on-demand — a trusted invocation trigger and detection of missing or interrupted invocations; delegated execution is not approved and would receive no independent coordinator authority (S-L §3).
- **Available alternatives and consequences (S-L §3):** A Persistent service; B On-demand process; C keep OPEN. Selecting A or B is an architecture direction only (`ARCHITECTURE DIRECTION SELECTED — TECHNICAL FEASIBILITY NOT PROVEN`); it does not select a mechanism, principal or implementation and does not settle D-02.B, D-02.C, D-01 or D-03.
- **Ready for owner decision:** **YES** (Options A / B / C, as already framed in S-L). Constraint update: S-L §4 quotes the pre-Variant A UNIT-SCOPE-05 wording; a decision record for D-02.A should cite Variant A (§3 item 5) as the operative rule.

### 5.3 D-02.B — Worker-unit mechanism

- **Current status:** OPEN. No mechanism is selected. Technical proposal and feasibility evidence required before this is an owner-selection question.
- **Evidenced facts:** per-attempt distinct non-reused identity (UNIT-IDENTITY-03), Variant A, and ORDER-04 (ordering only) are accepted. The research Ledger's `_UNIT` expression (`pishadow-exp-[A-Za-z0-9._-]{1,120}\.service`; untracked research code, as cited in Mapping Draft 0.4 §3 R5, not an accepted implementation) rejects `@`; a conventional template-instance name therefore does not match it unless a separate Ledger contract change is proposed and accepted — none is proposed (S-A Draft 0.8 addendum; S-H §3 R5). systemd rules and case-distinctness at source level are in Mapping Draft 0.4 §4 (documentation and upstream/Ubuntu source level; installed-binary and runtime behavior NOT VERIFIED). A static unique-name unit fits `_UNIT` syntactically but no V3 design for unit-file generation, daemon-reload, cleanup or durable attempt-name binding exists; a transient unit's lifetime does not itself establish permanent historical non-reuse across stop/reboot and no V3 caller exists (S-A, S-B). Duplicate-activation behavior of static or transient units was not inspected (S-H §8 item 6).
- **Unresolved assumptions:** that any candidate can satisfy Variant A without a new persistence authority; that PIDFD/InvocationID attestation works end to end (method presence only is owner-reported; invocation, authorization and cgroup binding are OPEN — S-A §19.2–19.3).
- **Technical dependencies:** global non-reuse proof obligation (`OPEN / NOT PROVEN`); Mapping Draft 0.4 open items (prefix/suffix, encoding, parser/rejection, enforcement point, unit mechanism); UID-pool pending-attempt anchor and producer (`NOT PROVEN`); Lab systemd invocation/authorization evidence. Absence of a production generator/caller source is the single blocking evidence gap for the proof obligation.
- **Security implications:** creating or activating system units requires a principal with authority over the system manager; which principal is undecided and belongs to D-02.C/D-03 (inference). A mapping creates no uniqueness and no history (Draft 0.4 §7).
- **Available alternatives (all `NOT PROVEN`; none selected):** static unique-name unit; template-instance unit (incompatible with the research `_UNIT` unless a separate Ledger contract change is accepted); transient unit. Consequences are as stated in the evidenced facts; none is shown to satisfy Variant A.
- **Ready for owner decision:** **NO.**

### 5.4 D-02.C — Pre-start execution and credential mapping

- **Current status:** OPEN. Technical proposal and feasibility evidence required.
- **Evidenced facts:** ORDER-04 accepts the event order only. A pre-start helper is a candidate execution point, not a decided one; it is not a second OS writer principal (any Ledger mutation runs under the one trusted writer identity); it must not run under the leased target UID because that would collapse the separation between the pre-start observer/control context and the experiment worker identity; it must not touch protected research data or the broker data path (S-A §4.3; S-B §§3, 4 Stage C, 7). `ExecStartPre=!` appears only as a historical candidate in S-E §3 and is `NOT ADOPTED`.
- **Unresolved assumptions:** that any systemd mechanism can combine a worker-bound `(unit, InvocationID)` attestation with helper credentials different from the worker's, under least privilege (S-B §7: a feasibility question for later review).
- **Technical dependencies:** D-02.B (where the pre-start context exists — inference), D-03 (principal), D-02.A (process relationship), and Lab evidence on effective credentials, capabilities, filesystem view and Ledger authorization (S-A §19.3: OPEN).
- **Security implications:** helper impersonation or modification by the worker; independence of E2 must be preserved; whether the helper's identity separation can be evidenced decides whether the E2 gate may be treated as completed (S-B Stage C).
- **Available alternatives:** none presented. The only historical candidate is `NOT ADOPTED`; no alternative systemd mechanism is adopted or suggested here.
- **Ready for owner decision:** **NO.**

### 5.5 D-03 — Trusted writer OS principal

- **Current status:** OPEN. The sole-writer requirement and same-writer recovery responsibility are accepted; no principal is selected.
- **Evidenced facts (security model preserved from Draft 0.2 §5):**

| Role | Ledger mutation |
|---|---|
| Trusted coordinator/writer principal | Sole permitted writer, including the parent-directory operations the current store needs |
| Pre-start helper (if used) | No independent mutation authority and no separate writer principal; any mutation runs under the trusted writer principal, never under the leased worker UID |
| `v3-research` | DENIED Ledger file and directory mutation unless a future explicit owner decision changes the policy (none exists; Proposal 0.8 §6) |
| Workers and other non-privileged processes | DENIED write, replacement, rename, unlink or parent-directory mutation |
| E2 observer | Read-only, through `load_state()` |
| Broker | No Ledger mutation; read-only access through `load_state()` |
| UID-pool authority | Owns UID lease lifecycle only; must not mutate the Ledger or be replaced by Ledger state |

- **Unresolved assumptions:** same process versus separate process contexts under one principal; how a helper performs the writer operation under that principal; how the writer executable, configuration and control channel are protected from worker modification or impersonation; how effective authorization for the file and parent directory is proven.
- **Technical dependencies:** D-01 (path chain), D-02.A, D-02.C; no UID/GID, owner/group/mode, ACL, capability, mount or sandbox value exists (all OPEN).
- **Security implications:** the writer principal's executable and configuration are part of the trusted boundary; `root` is a separate administrative boundary not covered by the ordinary-principal denial claim (S-B §6).
- **Available alternatives:** none presented as selectable. The structural choices (one process; separate contexts under one principal; helper acting under the same principal) are unselected deployment choices whose consequences depend on D-02.A/C and are not assessable without them.
- **Ready for owner decision:** **NO.**

## 6. Decision-readiness matrix

| Domain | Current status | Ready for owner decision? | Why / what is missing | Evidence class |
|---|---|---|---|---|
| D-01 Canonical Ledger path and configuration source | OPEN. No production Ledger path, configuration key, caller, coordinator or worker unit was found in the bounded inspected scope (not a host-wide absence claim) | **READY — principle level only** (identify an existing authority first / dedicated deployment configuration / keep OPEN). **NOT READY** for any path, key, directory or value | Option A (existing V3 configuration authority) has no evidenced candidate. Any concrete path needs its parent-directory chain evaluated with the writer principal (D-03 coupling), and no deployment structure exists | SOURCE-VERIFIED (absence in bounded scope; parent-directory mutation); OPEN (all values) |
| D-02.A Coordinator lifecycle | OPEN. Owner Decision Review Draft 0.6 presents Options A / B / C; owner decision record PENDING; its technical recommendation is Option C (keep OPEN) | **READY** (selection of Option A, B or C; technical recommendation is C; the owner may choose any) | Neither topology is technically demonstrated; C1–C3 capabilities are `MINIMAL V3 CAPABILITY REQUIRED`; a selection would be an architecture direction only | PROPOSED (options); NOT PROVEN (feasibility of either); OPEN (decision) |
| D-02.B Worker-unit mechanism | OPEN. No mechanism selected; static, template-instance and transient candidates are each `NOT PROVEN` | **NOT READY** — needs a concrete technical proposal and feasibility evidence first | Global non-reuse proof obligation `OPEN / NOT PROVEN`; no producer/caller source; Mapping Draft 0.4 open items (prefix/suffix, encoding, parser/rejection, enforcement point, mechanism); duplicate-activation and installed-binary behavior NOT VERIFIED; PIDFD/InvocationID method invocation and authorization OPEN | NOT PROVEN; OPEN |
| D-02.C Pre-start execution and credential mapping | OPEN. ORDER-04 fixes event order only; no helper model, directive or credential mechanism is approved; Broker 0.6 §3 `ExecStartPre=!` is NOT ADOPTED | **NOT READY** — needs a concrete technical proposal and feasibility evidence first | Depends on D-02.B (where the pre-start context exists), D-03 (principal) and D-02.A (process relationship); helper must stay outside the leased UID and must not become a second writer principal; effective credentials unproven | NOT PROVEN; OPEN; NOT ADOPTED (historical candidate) |
| D-03 Trusted writer OS principal | OPEN. Sole-writer requirement and same-writer recovery responsibility are accepted; no principal or account is selected | **NOT READY** | Depends on D-02.A, D-02.C and D-01 (parent-directory chain); effective file/directory authorization is unproven; writer executable/configuration/control-channel protection undefined | OWNER-ACCEPTED (requirement only); NOT PROVEN (effective authorization); OPEN |

## 7. Dependency graph

```
 OWNER-ACCEPTED constraints (fixed inputs, not decided here):
   ORDER-04 order · UNIT-IDENTITY-03 · UNIT-SCOPE-05 Option B · Variant A · Option A (launch_id) ·
   Alt 1 + Reading X · OS-level sole-writer · same-writer recover_uncertain() · HD-E2-09 · ABORT-02
        |
        |                     [E1] Global non-reuse proof obligation  OPEN / NOT PROVEN
        |                     [E2] Mapping Draft 0.4 open items (prefix/suffix, encoding, parser/rejection,
        |                          enforcement point, unit mechanism)  OPEN
        |                     [E3] UID-pool pending-attempt anchor / producer (C2, C3)  NOT PROVEN
        |                     [E4] Lab systemd method invocation + authorization (GetUnitByPIDFD etc.)  OPEN
        |                                |
        v                                v
   D-02.A  Coordinator lifecycle     D-02.B  Worker-unit mechanism   (WAITS for E1-E4 + a concrete proposal)
   (READY; no upstream D-item)             |
        |                                  v
        |                            D-02.C  Pre-start execution + credential mapping   (WAITS)
        |                                  |
        +-----------------+----------------+
                          v
   D-01  Ledger path/config (principle READY; value WAITS) ---couples with---> D-03 Trusted writer principal (WAITS)
                          \                                   /
                           +---------------+-----------------+
                                           v
        Path-specific permissions review (Brief §6): requires D-01, D-02 (A, B, C) and D-03 each recorded as an
        accepted owner decision
```

| Edge | Type | Basis |
|---|---|---|
| D-02.A → D-03 | COUPLING (process relationship) | Whether coordinator and writer are one process or separate contexts under one principal depends on the coordinator model (Review 0.6 §3; Proposal 0.8 §3, §7) |
| D-02.B → D-02.C | DEPENDENCY (inference) | Where a pre-start context can exist depends on how the per-attempt unit is created and activated; not stated as a rule in any source |
| D-02.C → D-03 | COUPLING | A helper may mutate the Ledger only under the same trusted writer principal and never under the leased UID (Contract 2.4 §4.3; Proposal 0.8 §3) |
| D-01 ↔ D-03 | COUPLING (stated) | Ledger parent-directory mutation is part of the effective boundary; no candidate path may be accepted without evaluating its parent-directory chain (Contract 2.4 §4.2 and Draft 1.5 matrix; Proposal 0.8 §2.1, §6; Draft 0.2 §3) |
| E1–E4 → D-02.B | EVIDENCE GATE | Proof obligation, Mapping Draft 0.4 open items, UID-pool anchor and systemd invocation evidence are all still open |
| D-01, D-02.A/B/C, D-03 → permissions review | HARD GATE (stated) | Draft 0.2 §6, carried unchanged |
| D-02.A ↔ D-01 | NO DEPENDENCY established | No source makes either a precondition of the other |

## 8. Owner decision agenda — only genuinely ready decisions

1. **D-02.A — Coordinator lifecycle** (Option A persistent service / Option B on-demand process / Option C keep OPEN). Basis: S-L; technical recommendation is C; the owner may choose any option, with or without new evidence. A selection is an architecture direction only and settles nothing else. The decision record should cite Variant A as the operative reuse rule.
2. **D-01 — configuration-source principle only** (identify an existing V3 configuration authority first / prepare a dedicated deployment-configuration design as the single source / keep OPEN). No path, key or value is asked for or implied. The owner may reasonably defer this until D-03 coupling is better evidenced.

Being ready does not mean recommended now. No new owner decision identifier is created.

## 9. Decisions that must wait for missing technical evidence

| Item | Missing evidence before it can be put to the owner |
|---|---|
| D-01 values (path, key, parent-directory chain) | A deployment structure; the parent-directory chain evaluated with the writer principal (D-03); identification of any existing configuration authority |
| D-02.B | A concrete technical proposal and feasibility review that can satisfy Variant A without a new persistence authority; a production generator/caller source (blocking gap of the closed audit); Mapping Draft 0.4 open items; duplicate-activation and installed-binary behavior; PIDFD/InvocationID invocation and authorization evidence |
| D-02.C | A concrete technical proposal and feasibility review; D-02.B outcome; effective credentials, capabilities and filesystem view evidence; independence of E2 evidenced |
| D-03 | D-02.A, D-02.C and D-01 outcomes; effective file/directory authorization evidence; writer executable/configuration/control-channel protection design |

## 10. Required output before a permissions review (carried unchanged from Draft 0.2 §6)

Before a path-specific permissions review there must be one canonical Ledger path and one configuration source; a defined coordinator deployment model; a defined worker-unit identity model; a clear process/credential relationship among coordinator, writer and helper; a provable distinction between the writer principal and the leased worker UID; and a clearly defined actual unit/InvocationID attestation path. A path-specific review may be scheduled only after D-01, D-02 and D-03 are each recorded as accepted owner decisions in the Human Decision Sheet or an equivalent authoritative owner decision record. A draft brief, a technical proposal or a Claude challenge result is not an owner decision record.

## 11. Explicit non-decisions

This brief selects no: production path or configuration key; unit name, activation mechanism, encoding, prefix or suffix; service account, UID/GID or UID range; file or directory permission, ACL or capability; mount, namespace or sandbox; E2 persistence location or schema; recovery trigger or procedure; implementation caller or deployment. Values are not filled with placeholders presented as decisions.

## 12. Open dependencies (Draft 0.2 §8 list, updated; none is resolved by this brief)

1. Production Ledger path and configuration source.
2. UID-pool producer capability and durable pending-attempt anchor (Option A leaves the durable anchor `OPEN / NOT PROVEN`).
3. Pending-activation reservation and crash/uncertain-outcome reconciliation.
4. Actual PIDFD provenance and effective authorization for the systemd identity lookup.
5. Recovery's three-way classification (committed / proven-absent / uncertain-degraded) and the trigger/procedure for each.
6. E2 persistence, schema, lineage and durable terminal evidence.
7. Broker PIDFD validation and per-invocation FD recipient isolation (D6.6b).
8. Concrete coordinator/writer/helper process and credential mapping.
9. Effective file and parent-directory authorization for the selected production path.
10. Unit creation, activation failure, cleanup and lifetime behavior for whichever mechanism is eventually proposed; and the global non-reuse proof obligation (Variant A, no permanent project-level history) — `OPEN / NOT PROVEN`, audit `CLOSED — NOT PROVEN`.

## 13. Current authority boundary

E2-D04, G0-VAL-E2, G0: OPEN. D6.6b: NOT APPROVED. Pre-start Ledger append: NOT AUTHORIZED. Per-Class Draft 0.12: NOT APPROVED. HD-E2-01…08: OPEN. D-02.A, D-02.B, D-02.C, D-01, D-03: OPEN. Accepted decisions of §3: unchanged. Broker Draft 0.6 §3: NOT ADOPTED. Collaboration Protocol 2.1: DRAFT / NOT ACTIVE. Mapping Feasibility Draft 0.4: NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION. Implementation: NOT AUTHORIZED. Production: NOT APPROVED / NOT AUTHORIZED.

This brief is a proposal for owner decisions only. It does not authorize implementation, code or configuration changes, tests, DB/Ledger/journal/runtime access, systemd or host changes, permission or account changes, new persistence, production operations, commit or push.
