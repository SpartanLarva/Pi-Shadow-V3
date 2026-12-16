# PHASE 1C-0 / E2-D04 — OWNER DIRECTION RECORD — D-02.A AND D-01 — KEEP OPEN — 2026-12-16 (R10.25)

Status: OWNER DIRECTION RECORDED (deferral of selection only) / NOT AN ARCHITECTURE ACCEPTANCE / NOT AUTHORIZED FOR IMPLEMENTATION
Date of direction: 2026-12-16 (owner timezone Europe/Sofia); handoff message received 08:47.
Recorded by: Claude (technical executor and challenger), documentary record only.
Provenance: the owner's direct handoff message of 2026-12-16 08:47 ("Record Owner Decisions: D-02.A and D-01 — KEEP OPEN"). No message identifier, external timestamp or evidence reference is recorded or invented here.

## 1. Recording convention applied

The established V3 convention (as found in Owner Decision Record R10.19, SHA-256 `60691e9365c6d98775d16da31e85cb6be559af4a3dda65cf321317148139278d`; Master Continuity §§40–42; Collaboration Protocol §3.H and §6) is: a standalone owner decision/direction record in the continuity folder; the exact owner wording; a statement of scope and non-decisions; no new identifier unless an existing accepted convention requires one; a Master section and a new complete Current State snapshot; historical documents not edited in place. The repository `/home/lab/pishadow_v3` holds no owner-decision register (inspected read-only: top-level folders and `docs/`). The Human Decision Sheet (HD-E2-xx) and Decision & Criteria Register carry the HD-E2 decisions; neither carries D-01/D-02/D-03 identifiers, and both are historical candidates not edited here. **No decision identifier is assigned.** The labels "D-02.A" and "D-01" are the topic labels used in Brief Draft 0.3, not HD identifiers.

## 2. Owner wording recorded (verbatim from the handoff)

> The owner has explicitly accepted the technical recommendation presented during the Owner Review of: `PI_SHADOW_V3___Production_Deployment-Topology_Decision_Brief_DRAFT_03.md`

> **D-02.A — Coordinator lifecycle:** Selected direction: Option C — KEEP OPEN. Persistent and On-demand are not selected. No coordinator lifecycle architecture is approved. Technical feasibility remains NOT PROVEN.

> **D-01 — Configuration-source principle:** Selected direction: Option C — KEEP OPEN. Neither existing V3 configuration authority nor dedicated deployment configuration is selected. No path, key, directory or value is approved. D-01 remains coupled to D-03.

> These are explicit owner decisions to defer selection. Do not describe them as technical acceptance of either architecture.

## 3. Decision and classification

- **D-02.A:** Option C, KEEP OPEN, as defined in Owner Decision Review Draft 0.6 (SHA-256 `111cf9aeaa542edaab26112a53977ed2cb626ebb3c8fe5a7f56eacabdf491f90`) §§1, 3 and 7: no topology selected; the owner may reopen D-02.A at any time, with or without new technical evidence.
- **D-01:** Option C, KEEP OPEN, as defined in Brief Draft 0.3 (SHA-256 `d24526adc661a056f1beb1c3aceb6f8b13e847662277111219d7cd4da7ed4aed`) §5.1: no existing configuration authority and no dedicated deployment configuration selected.
- Classification: `OWNER-ACCEPTED` as an explicit decision to defer selection. Item status of both topics remains **OPEN**. The owner direction is recorded; the items are not awaiting an owner response.
- Effect on Brief §10: a KEEP OPEN direction is not an accepted selection for D-01 or D-02. The Brief §10 prerequisite (D-01, D-02 and D-03 each recorded as accepted owner decisions before a path-specific permissions review) is therefore **not met** and not weakened.

## 4. Scope

Coordinator lifecycle (D-02.A) and Ledger configuration-source principle (D-01) only. This record does not touch D-02.B, D-02.C, D-03, any HD-E2 decision, G0, G0-VAL-E2 or E2-D04.

## 5. Rationale preserved (from the owner handoff; evidence references)

- **D-02.A:** neither Persistent nor On-demand has been demonstrated as a complete safe lifecycle. C1 (trusted launch-request intake), C2 (durable pending-attempt identity) and C3 (UID allocation and lease authority) remain `MINIMAL V3 CAPABILITY REQUIRED` (Owner Decision Review Draft 0.6 §2; bounded to repository HEAD `d0f4d158…`, not host-wide). Technical recommendation in that document: Option C.
- **D-01:** no existing suitable configuration authority has been evidenced (Contract Draft 2.4, SHA-256 `9968f3be6f38dc9fe2aae81d665e692f09dafeefd5b35a470a5f2bf2264fedb3`, Draft 1.7 addendum; Brief Draft 0.3 §5.1). Any concrete path requires D-03 writer-principal and parent-directory authorization evidence (Brief §7 coupling D-01 ↔ D-03).
- D-02.B, D-02.C and D-03 are not ready for an owner decision; D-01 concrete values are not ready (Brief §§6, 9; internal review `87d1061e…`).
- Global Non-Reuse Audit remains `CLOSED — NOT PROVEN` (closeout record SHA-256 `d212aa4e4d4cbee1e928f29be617cf14396cf994b92bb1d72cfff157a63b8e07`); its proof obligation remains `OPEN / NOT PROVEN`. The audit was not repeated.

## 6. Explicit non-decisions and authorization boundaries

This record does NOT: select Persistent or On-demand; approve any coordinator lifecycle architecture, delegation or supervisor; select an existing V3 or a dedicated configuration source; approve any path, key, directory, account, unit name or value; decide or advance D-02.B, D-02.C or D-03; approve a systemd mechanism (`ExecStartPre=!` stays NOT ADOPTED); invent a producer, caller, mechanism or persistence layer; repeat or broaden the closed audit; change any accepted decision or gate; authorize implementation, code, configuration, tests, DB/Ledger/runtime/systemd/host/permission/account operations, production, commit or push.

Statuses unchanged: D-02.A OPEN; D-01 OPEN; D-02.B OPEN; D-02.C OPEN; D-03 OPEN; E2-D04, G0-VAL-E2, G0 OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; implementation NOT AUTHORIZED; production NOT APPROVED / NOT AUTHORIZED. All accepted decisions (HD-E2-09, RUNNING-01, ABORT-02, UNIT-IDENTITY-03 Option A, ORDER-04 Option A, UNIT-SCOPE-05 Option B, OS-level sole-writer, same-writer `recover_uncertain()`, UID-pool authority scope, Option A, Alternative 1 + Reading X, Variant A) are unchanged.

## 7. Baselines preserved unchanged

Master/Current State/README/manifest/ZIP R10.24 (Master `5b7a839745729f74ca504fa5f0c39a38be589ed1bb4acebca891f064778995cb`; Current State `e58354369ab07cfb7afa22668004106b3ef4b387f108a270ed4edd92bfcea5ab`; manifest `b9a235fa9b5f9d741c5601b83d84301e475d800f85a5bf54493d1e6484878ca4`; ZIP `5c8c9135601f54f73c94c40eb5dfc2417ec58437e861427fc43681f0e008d2b6`) and Brief Draft 0.3 (`d24526adc661a056f1beb1c3aceb6f8b13e847662277111219d7cd4da7ed4aed`) are historical baselines and are not edited. Where R10.24 text says D-02.A and the D-01 principle are "ready for an owner decision" or that Brief review is the active next step, that text is superseded for the next-step pointer by this record and Master §50; the readiness finding itself is not revised.

## 8. Session closeout (Collaboration Protocol §6)

1. OBJECTIVE: record the owner KEEP OPEN directions. 2. WORK COMPLETED: this record and the R10.25 package. 3. ROOT CAUSE: not applicable (documentary). 4. EVIDENCE: hashes in §§3, 5, 7 and the R10.25 manifest. 5. MEASUREMENTS: none; no runtime or implementation progress is claimed. 6. DECISIONS: owner direction D-02.A and D-01 = KEEP OPEN (items OPEN); nothing else decided. 7. CHANGES: new files under `/tmp/Project/R10.25` only. 8. SAFETY: no repository, DB, Ledger, systemd, permission, account, test, build, commit or push operation; one read-only look at repository folder names and `git status` to confirm the convention. 9. REMAINING BLOCKERS: D-02.B, D-02.C, D-03, D-01 values, global non-reuse proof obligation, production generator/caller source. 10. NEXT SINGLE TASK: none scheduled (the owner may reopen D-02.A or D-01 at any time; the technical/proof phase resumes only when an actual V3 implementation source exists or a separately approved design task exists). 11. CURRENT STATE DOCUMENT UPDATED: yes (R10.25). 12. PHASE / KNOWLEDGE DOCUMENTS UPDATED: Master R10.25 §50 (successor); the Human Decision Sheet, Register and the V2 knowledge-base/archaeology documents are not part of the V3 convention for this thread and were not edited. 13. GIT: no commit or push.