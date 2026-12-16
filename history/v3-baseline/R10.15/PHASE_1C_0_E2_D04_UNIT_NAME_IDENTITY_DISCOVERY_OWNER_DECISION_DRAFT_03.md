# PHASE 1C-0 / E2-D04 — UNIT-NAME IDENTITY DISCOVERY — OWNER DECISION NOTE — DRAFT 0.3

Status: DRAFT 0.3 / OWNER DECISION REQUIRED / NOT APPROVED / NOT AUTHORIZED FOR IMPLEMENTATION
Date: 2026-12-15 (owner timezone Europe/Sofia).
Author: Claude (technical executor and challenger). Submitted for ChatGPT review before any continuity update.
Draft 0.2 revises Draft 0.1 (preserved unchanged, SHA-256 `157a07fc9bb87d038ca5e99b1c57df87eb7cc0d27d00c2317df748ea170bdc9b`) to clarify how Alternative 1 relates to accepted Option A, existing systemd manager state and the existing persistent journal. No new audit or runtime verification; evidence is that of Audit Draft 0.2. Draft 0.3 revises Draft 0.2 (preserved unchanged, SHA-256 `a7e5964302d52013847d02a9b63cdf357d7d699cdc415e388986f87ac926cdbc`) only in §4A, Readings X and Y, to state the manager/journal conditions precisely. Changes are listed in §10.
Primary source: `PHASE_1C_0_E2_D04_EXISTING_DISCOVERY_RECONCILIATION_AUDIT_DRAFT_02.md`, SHA-256 `d76cbe2f934cf820c7acbc3d78969ca7a6abc140ccf215aa978a54914e88ac93` (verified before writing). Other sources: Master Continuity R10.15 (§3.1, §40; accepted `HD-E2-D04-UNIT-SCOPE-05` Option B text at R10.15 lines 2340–2352). No new verification and no runtime observation is made in this note; all evidence is that of the Audit Draft 0.2.

## 1. Decision question

Should the future unit-name generator be required to derive the systemd unit name deterministically from `launch_id`, and must the mapping permit recovery of `launch_id` from an enumerated unit name?

This decision concerns identity discovery only (capability 1 of Audit Draft 0.2 §9A).

## 2. Fixed context (not reopened by this note)

- Accepted Option A (2026-12-15): `launch_attempt_ref = launch_id`; `launch_id` is a correlation identifier created and held by the trusted launcher before Ledger append; no independent durability; no promise of recovery if lost before the durable append; pre-append uniqueness is the generator's responsibility; no new field, journal, registry or identity abstraction. The durable pre-append anchor question remains `OPEN / NOT PROVEN`.
- Accepted `HD-E2-D04-UNIT-SCOPE-05` Option B: permanent unit-name non-reuse is scoped to durable Access Ledger launch/resume attempts; a pre-append activation that fails before durable Ledger append is an aborted preparation (no worker `ExecStart=`, no broker authorization); the project does not require permanent identity history for such helper-only activations; reuse is outside the accepted policy until systemd has released/unloaded the failed unit. It is not reinterpreted here. It is a different decision from the three alternatives below; none of them replaces, narrows or extends it.
- Relationship of Option A to the host (clarification added in Draft 0.2): Option A gives `launch_id` no independent durability. Systemd manager state is memory and is not durable across host restart. The existing persistent journal may survive host restart, but its retention and completeness are NOT VERIFIED (Audit Draft 0.2 §§5, 7, 11). Neither is a Pi Shadow durability promise and neither is a durable pre-append anchor.
- The unit mechanism (static / template / transient), the unit-name generator itself, and the name↔`launch_id` mapping are OPEN and not implemented. Fact from earlier work (Data Contract Trace Draft 0.1): `launch_id` is a caller-supplied opaque string matching `[A-Za-z0-9-]{8,64}`; the Ledger does not generate it.

## 3. The four capabilities (from Audit Draft 0.2 §9A)

Identity discovery; lifecycle-state recovery; proof of release; safe reuse. Only the first is the subject of this note. A naming rule is at most a prerequisite for identity discovery. It is not, by itself, proof of attestation success, E2 gate completion, Ledger append initiation or completion, unit unload/release, safe reuse, or durable recovery across host restart.

## 4. Alternatives

### Alternative 1 — Reversible / embedded mapping
Require a deterministic unit-name rule such that an enumerated unit name identifies or recovers its originating `launch_id`. The `launch_id` is embedded or encoded in the unit name.
- Capability it could provide: after a Coordinator restart, a unit found by enumerating the live manager (while loaded) can be tied back to its `launch_id`; a journal record of a past invocation (`_SYSTEMD_UNIT`, `_SYSTEMD_INVOCATION_ID`) could be tied to a `launch_id` post hoc. This is conditional on the rule being specified and on the unit still being loaded or journaled.
- What it does and does not introduce (distinctions 1–7):
  1. No new persistence structure or mechanism is introduced: no new field, journal, registry or store.
  2. The existing systemd/journal infrastructure may carry the identity as part of the unit name. If the name is retained in manager state or recorded in the journal, it becomes another representation of the identifier.
  3. Manager memory is not durable across host restart.
  4. Journal persistence may survive host restart; its retention and completeness are NOT VERIFIED.
  5. This is not a guaranteed durable pre-append anchor and does not resolve G-D.
  6. It does not guarantee recovery if the identifier is lost before the unit name is materialized (window 1, and any loss before activation). It only operates on names that already exist.
  7. It does not establish lifecycle recovery, release proof or safe reuse.
- Not implemented, not verified: neither the rule nor the generator exists. Specification would still be needed for naming constraints (character set and length limits of unit names versus the `launch_id` pattern), uniqueness, collision behaviour, and the handling of names that match the pattern but were not created by this system.
- Does not prove: lifecycle state, attestation, E2 completion, Ledger append, release, safe reuse, or host-restart recovery.
- Open architecture-boundary question (§4A): whether this is only the use of an existing host-managed identity representation or must be treated as a new identity abstraction. This note does not decide it.
- Point for the owner: recovering `launch_id` from an existing unit name must not be read as a recovery promise contradicting Option A.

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

## 4A. Semantic question for the Owner (added in Draft 0.2)

Question: does Alternative 1 merely use an existing host-managed identity representation, or must the Owner treat it as a new identity abstraction?

Facts that hold under both readings: a systemd unit must have a name anyway; Alternative 1 only constrains how that name is formed; no new store, writer, index or journal is added; the name is held by the host (memory for a loaded unit, journal if recorded), not by Pi Shadow; Option A's statement that `launch_id` has no independent durability is not contradicted, because nothing durable is promised.

Reading X — existing host-managed representation. The unit name is a value the generator has to produce regardless; embedding `launch_id` in it adds no mechanism. `launch_id` remains a correlation identifier. Systemd manager state carries the name only while the unit is loaded; the journal may carry it if the corresponding records were created and retained (retention and completeness NOT VERIFIED). Any resulting durability is the host's incidental property, not an anchor.

Reading Y — new identity abstraction. Once discovery depends on parsing the name, the name format becomes an interface and the unit name a second place from which identity is read and relied on; the host's manager state (while the unit is loaded) and, only where the corresponding records were created and retained, the journal would then act as a de facto identity carrier and a possible path for later discovery, not a guaranteed recovery path (retention and completeness NOT VERIFIED), a role Option A did not give them and expressly did not promise. This reading would also need to be reconciled with `HD-E2-D04-UNIT-SCOPE-05` Option B (no permanent identity history is required for pre-append helper-only activations), which the name rule does not itself change.

Evidence status: the inspected evidence (Audit Draft 0.2) does not decide between X and Y; the difference is the Owner's architecture-boundary judgment. This note leaves the question OPEN. Choosing Alternative 1 would not by itself answer it, and the answer must be recorded explicitly if Alternative 1 is chosen.

## 5. Comparison table

Values: YES / NO / CONDITIONAL / NOT ESTABLISHED.

| # | Question | Alt 1 reversible / embedded | Alt 2 forward-only | Alt 3 no requirement |
|---|---|---|---|---|
| 1 | Can a known `launch_id` identify the unit name? | YES by requirement; rule not specified or implemented | YES by requirement; rule not specified or implemented | NOT ESTABLISHED (no required relationship) |
| 2 | Can an enumerated unit name identify/recover `launch_id`? | YES by requirement; CONDITIONAL on rule, naming constraints and collision handling | NO (not required; not guaranteed) | NO / NOT ESTABLISHED |
| 3 | Can it support identity discovery after Coordinator restart? | CONDITIONAL: unit must still be enumerable (loaded) or journaled; mapping must be specified | NO by itself: restarted Coordinator may no longer hold `launch_id` | NOT ESTABLISHED |
| 4 | Does it depend on `launch_id` surviving elsewhere? | CONDITIONAL: not on a separately stored `launch_id`, but on the name having been materialized and still being retained (manager state while loaded and not across host restart; journal if retained, retention/completeness NOT VERIFIED). If `launch_id` is lost before the name exists, nothing recovers it | YES | NOT ESTABLISHED (no mapping defined) |
| 5 | Does it prove lifecycle-state recovery? | NO (state comes from manager/journal, not the name) | NO | NO |
| 6 | Does it prove release? | NO | NO | NO |
| 7 | Does it prove safe reuse? | NO (name uniqueness per `launch_id` is the generator's responsibility; no non-overlap proof) | NO (same) | NO |
| 8 | Does it change accepted Option A identity semantics? | NO, provided recovery from a name is not read as durability or a recovery promise; owner to confirm | NO | NO |
| 9 | Does it introduce persistence or a new architecture? | NO new field, journal, registry, store or persistence mechanism. OPEN (§4A): existing systemd/journal infrastructure would carry the identity as part of the unit name; whether that is only use of an existing host-managed representation or a new identity abstraction is the Owner's architecture-boundary question | NO | NO |

## 6. Technical comparison and recommendation

Technical comparison only: among the three, Alternative 1 is the only one that could, in principle, support identity discovery of an orphaned activation after a Coordinator restart without a separately held `launch_id`. That capability exists only for names already materialized and still retained: manager state does not survive host restart, journal retention and completeness are NOT VERIFIED, and an identifier lost before the unit name exists is not recovered. It is not a durable pre-append anchor. Alternative 2 cannot discover orphans under Option A. Alternative 3 leaves the question open.

The evidence does not justify a preferred alternative for the Owner. Reasons: (a) Alternative 1's benefit is conditional on unspecified naming constraints and on an unverified enumeration/journal path; (b) the benefit is limited to identity discovery and leaves windows 2, 3 and 4 as `NOT PROVEN reconcilable / NOT PROVEN unreconcilable`, because lifecycle recovery, release proof and safe reuse still have no source; (c) whether embedding identity in the unit name is only use of an existing host-managed representation or a new identity abstraction (§4A) is the Owner's architecture-boundary judgment and is unresolved. This note therefore does not select an alternative. No technical preference here is an accepted decision.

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
- Alternative 1 is not a durable pre-append anchor, does not guarantee recovery of an identifier lost before the unit name is materialized, and does not make manager memory or the journal a durability mechanism for `launch_id`.
- The architecture-boundary question in §4A (existing host-managed representation versus new identity abstraction) is OPEN and is not decided by this note.
- Accepted Option A and accepted `HD-E2-D04-UNIT-SCOPE-05` Option B are preserved exactly.

## 8. Owner action

Choose one alternative (1, 2 or 3), or request changes, or defer. Until the Owner records a choice, nothing in this note is a decision, and the Master Continuity and Current State are not updated by it.

## 9. Non-authorization and status statement

This note authorizes no code, configuration, runtime/systemd action, DB or Ledger access, tests, permission change, persistence, architecture, naming-rule implementation, production action, commit or push. It changes no status: G0 OPEN; G0-VAL-E2 OPEN; E2-D04 OPEN; D-02.A OPEN; D6.6b NOT APPROVED; HD-E2-01…08 OPEN; Per-Class Draft 0.12 NOT APPROVED; pre-start Ledger append NOT AUTHORIZED; implementation NOT AUTHORIZED; production NOT APPROVED; Broker Draft 0.6 §3 NOT ADOPTED; Collaboration Protocol 2.1 DRAFT / NOT ACTIVE; Project Instructions Draft 02 PROPOSED REPLACEMENT / NOT INSTALLED. Documentary classification discrepancies are preserved, not resolved.

## 10. Draft 0.2 / 0.3 change record

| Section | Change | Why |
|---|---|---|
| Title / Status | 0.1 → 0.2; reference to preserved Draft 0.1 hash | lineage |
| §2 | added bullet on Option A versus manager memory and journal | state the host-durability facts as non-promises |
| §4 Alternative 1 | stated embedding explicitly; added the seven distinctions; pointer to §4A | required clarification |
| §4A (new) | the semantic question, Readings X and Y, evidence status, left OPEN | present the distinction without deciding it |
| §5 rows 4 and 9 (Alt 1) | row 4 CONDITIONAL on materialized, retained name; row 9 OPEN pointing to §4A | remove the implication that the name is independent of retention |
| §6 | restated the benefit as limited to materialized, retained names; added §4A as a reason for no preference | consistency |
| §7 | two bullets added | boundaries made explicit |
| §10 | this table | traceability |
| Draft 0.3: header, §4A Readings X and Y | manager state carries the name only while loaded; journal only if records were created and retained (retention/completeness NOT VERIFIED); journal is a possible discovery path, not a guaranteed recovery path | make the conditionality of the host evidence precise; no new technical claim |

Unchanged: all three alternatives, no preferred alternative, accepted Option A, accepted `HD-E2-D04-UNIT-SCOPE-05` Option B, windows 2–4 verdicts, G-D `OPEN / NOT PROVEN`, G-E and G-F, all gates and statuses, and the non-authorization statement in §9.