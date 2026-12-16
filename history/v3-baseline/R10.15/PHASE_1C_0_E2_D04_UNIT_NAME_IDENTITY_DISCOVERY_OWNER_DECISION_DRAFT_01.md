# PHASE 1C-0 / E2-D04 — UNIT-NAME IDENTITY DISCOVERY — OWNER DECISION NOTE — DRAFT 0.1

Status: DRAFT 0.1 / OWNER DECISION REQUIRED / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION
Date: 2026-12-15 (owner timezone Europe/Sofia).
Author: Claude (technical executor and challenger). Submitted for ChatGPT review before any continuity update.
Primary source: `PHASE_1C_0_E2_D04_EXISTING_DISCOVERY_RECONCILIATION_AUDIT_DRAFT_02.md`, SHA-256 `d76cbe2f934cf820c7acbc3d78969ca7a6abc140ccf215aa978a54914e88ac93` (verified before writing). Other sources: Master Continuity R10.15 (§3.1, §40; accepted `HD-E2-D04-UNIT-SCOPE-05` Option B text at R10.15 lines 2340–2352). No new verification and no runtime observation is made in this note; all evidence is that of the Audit Draft 0.2.

## 1. Decision question

Should the future unit-name generator be required to derive the systemd unit name deterministically from `launch_id`, and must the mapping permit recovery of `launch_id` from an enumerated unit name?

This decision concerns identity discovery only (capability 1 of Audit Draft 0.2 §9A).

## 2. Fixed context (not reopened by this note)

- Accepted Option A (2026-12-15): `launch_attempt_ref = launch_id`; `launch_id` is a correlation identifier created and held by the trusted launcher before Ledger append; no independent durability; no promise of recovery if lost before the durable append; pre-append uniqueness is the generator's responsibility; no new field, journal, registry or identity abstraction. The durable pre-append anchor question remains `OPEN / NOT PROVEN`.
- Accepted `HD-E2-D04-UNIT-SCOPE-05` Option B: permanent unit-name non-reuse is scoped to durable Access Ledger launch/resume attempts; a pre-append activation that fails before durable Ledger append is an aborted preparation (no worker `ExecStart=`, no broker authorization); the project does not require permanent identity history for such helper-only activations; reuse is outside the accepted policy until systemd has released/unloaded the failed unit. It is not reinterpreted here. It is a different decision from the three alternatives below; none of them replaces, narrows or extends it.
- The unit mechanism (static / template / transient), the unit-name generator itself, and the name↔`launch_id` mapping are OPEN and not implemented. Fact from earlier work (Data Contract Trace Draft 0.1): `launch_id` is a caller-supplied opaque string matching `[A-Za-z0-9-]{8,64}`; the Ledger does not generate it.

## 3. The four capabilities (from Audit Draft 0.2 §9A)

Identity discovery; lifecycle-state recovery; proof of release; safe reuse. Only the first is the subject of this note. A naming rule is at most a prerequisite for identity discovery. It is not, by itself, proof of attestation success, E2 gate completion, Ledger append initiation or completion, unit unload/release, safe reuse, or durable recovery across host restart.

## 4. Alternatives

### Alternative 1 — Reversible / embedded mapping
Require a deterministic unit-name rule such that an enumerated unit name identifies or recovers its originating `launch_id`.
- Capability it could provide: after a Coordinator restart, a unit found by enumerating the live manager (while loaded) can be tied back to its `launch_id`; a journal record of a past invocation (`_SYSTEMD_UNIT`, `_SYSTEMD_INVOCATION_ID`) could be tied to a `launch_id` post hoc. This is conditional on the rule being specified and on the unit still being loaded or journaled.
- Not implemented, not verified: neither the rule nor the generator exists. Specification would still be needed for naming constraints (character set and length limits of unit names versus the `launch_id` pattern), uniqueness, collision behaviour, and the handling of names that match the pattern but were not created by this system.
- Does not prove: lifecycle state, attestation, E2 completion, Ledger append, release, safe reuse, or host-restart recovery.
- Point for the owner: recovering `launch_id` from an existing unit name does not make `launch_id` durable before activation (window 1 is unaffected) and must not be read as a recovery promise contradicting Option A.

### Alternative 2 — Forward-only deterministic mapping
Require the unit name to be derived deterministically from `launch_id`, without requiring `launch_id` to be recoverable from the name.
- A holder of `launch_id` could compute the unit name (for example, to query a known unit).
- An enumerated unit name would not necessarily reveal its `launch_id`.
- Given accepted Option A, `launch_id` is not guaranteed to survive a pre-append Coordinator restart. Forward-only naming therefore does not by itself solve orphan discovery after that restart: the restarted Coordinator has no `launch_id` to compute from.
- It provides no lifecycle, release or safe-reuse proof.
- Its value is limited to cases in which `launch_id` is still known (for example a Coordinator that did not restart, or after a durable Ledger record exists).

### Alternative 3 — No deterministic naming requirement
Do not impose a deterministic relationship between unit name and `launch_id`.
- The generator keeps freedom over naming.
- Identity discovery by enumerating unit names and mapping them to `launch_id` remains NOT ESTABLISHED through this naming approach.
- This does not itself prove that reconciliation is impossible; other already accepted sources are not excluded by this choice, and none is identified in Audit Draft 0.2.
- It leaves the identity-discovery question open.

## 5. Comparison table

Values: YES / NO / CONDITIONAL / NOT ESTABLISHED.

| # | Question | Alt 1 reversible / embedded | Alt 2 forward-only | Alt 3 no requirement |
|---|---|---|---|---|
| 1 | Can a known `launch_id` identify the unit name? | YES by requirement; rule not specified or implemented | YES by requirement; rule not specified or implemented | NOT ESTABLISHED (no required relationship) |
| 2 | Can an enumerated unit name identify/recover `launch_id`? | YES by requirement; CONDITIONAL on rule, naming constraints and collision handling | NO (not required; not guaranteed) | NO / NOT ESTABLISHED |
| 3 | Can it support identity discovery after Coordinator restart? | CONDITIONAL: unit must still be enumerable (loaded) or journaled; mapping must be specified | NO by itself: restarted Coordinator may no longer hold `launch_id` | NOT ESTABLISHED |
| 4 | Does it depend on `launch_id` surviving elsewhere? | NO for recovery from the name; the name must still be discoverable in manager state or journal | YES | NOT ESTABLISHED (no mapping defined) |
| 5 | Does it prove lifecycle-state recovery? | NO (state comes from manager/journal, not the name) | NO | NO |
| 6 | Does it prove release? | NO | NO | NO |
| 7 | Does it prove safe reuse? | NO (name uniqueness per `launch_id` is the generator's responsibility; no non-overlap proof) | NO (same) | NO |
| 8 | Does it change accepted Option A identity semantics? | NO, provided recovery from a name is not read as durability or a recovery promise; owner to confirm | NO | NO |
| 9 | Does it introduce persistence or a new architecture? | NO new field, journal, registry or persistence. CONDITIONAL: unit name becomes a carrier of identity; the owner should confirm that this is not a new "identity abstraction" | NO | NO |

## 6. Technical comparison and recommendation

Technical comparison only: among the three, Alternative 1 is the only one that could, in principle, support identity discovery of an orphaned activation after a Coordinator restart without relying on `launch_id` surviving elsewhere. Alternative 2 cannot do that under Option A. Alternative 3 leaves the question open.

The evidence does not justify a preferred alternative for the Owner. Reasons: (a) Alternative 1's benefit is conditional on unspecified naming constraints and on an unverified enumeration/journal path; (b) the benefit is limited to identity discovery and leaves windows 2, 3 and 4 as `NOT PROVEN reconcilable / NOT PROVEN unreconcilable`, because lifecycle recovery, release proof and safe reuse still have no source; (c) whether the unit name should carry identity is partly an architecture-boundary question (row 9) that is the Owner's to decide. This note therefore does not select an alternative. No technical preference here is an accepted decision.

## 7. Mandatory boundaries

- This is a naming-policy decision only.
- It is not a decision about the static / template / transient systemd unit mechanism.
- It is not a persistence decision.
- It is not a UID-pool or lease decision.
- It is not a lifecycle / release / reuse decision.
- It does not authorize implementation.
- It does not resolve G-D.
- It does not change the verdicts for windows 2, 3 or 4 (`NOT PROVEN reconcilable / NOT PROVEN unreconcilable`).
- It does not change G-E or G-F.
- No alternative makes deterministic naming sufficient for reconciliation.
- No alternative proves safe activation reuse.
- Accepted Option A and accepted `HD-E2-D04-UNIT-SCOPE-05` Option B are preserved exactly.

## 8. Owner action

Choose one alternative (1, 2 or 3), or request changes, or defer. Until the Owner records a choice, nothing in this note is a decision, and the Master Continuity and Current State are not updated by it.

## 9. Non-authorization and status statement

This note authorizes no code, configuration, runtime/systemd action, DB or Ledger access, tests, permission change, persistence, architecture, naming-rule implementation, production action, commit or push. It changes no status: G0 OPEN; G0-VAL-E2 OPEN; E2-D04 OPEN; D-02.A OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; implementation NOT AUTHORIZED; production NOT APPROVED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED. Documentary classification discrepancies are preserved, not resolved.