# GOVERNANCE-002 — Standing Owner Authorization and Workflow Publication Reconciliation

**Task ID:** GOVERNANCE-002
**Date issued:** 2026-12-17
**Issued by:** ChatGPT (within the Owner's standing authorization for routine project work)
**Priority:** P0

## Objective

Record the Owner's standing authorization for autonomous routine project work in the repository governance, while preserving explicit Owner control over critical decisions. Independently reconcile the WORKFLOW-001 publication record with the live GitHub history and bring the repository's state documents into agreement with verified facts.

## Context

The Owner stated on 2026-12-17 that routine project work should not require separate approval for every upload or push, and that ChatGPT and Claude should consult the Owner only for critical matters. This is a standing authorization for routine work within the existing approved architecture, safety rules, and project scope; it is not permission to change architecture, policy, reserved decisions, production state, or safety invariants.

Relevant files:
- `PISHADOW_V3.md` — especially §§2–6.
- `CLAUDE.md` — especially §§3–5 and §9.
- `DECISION_LOG.md` — append-only decision history, currently through DL-015.
- `CURRENT_STATE.md` — verified state and historical publication checkpoints.
- `NEXT_ACTIONS.md` — prioritized work and dependencies.
- `handoffs/claude_to_chatgpt/WORKFLOW-001-REPORT.md` — prior workflow report.
- `handoffs/templates/TASK_TEMPLATE.md` and `handoffs/templates/REPORT_TEMPLATE.md`.

The task branch is `docs/GOVERNANCE-002-standing-owner-authorization`, created from the live `main` HEAD observed as `abe082f5d216323b29475aef3d59b913376d1938`. Do not assume that SHA remains the live HEAD; verify before any publication decision.

## Scope

Documentation and repository-governance reconciliation only.

1. Record the Owner's standing authorization as a new append-only decision (next available ID, expected DL-016) in `DECISION_LOG.md`. Preserve the exact meaning and limits below.
2. Update `PISHADOW_V3.md` and `CLAUDE.md` so their autonomy rules no longer impose blanket per-task approval for routine work already covered by the standing authorization.
3. Reconcile the WORKFLOW-001 report against actual GitHub commit/branch history. In particular, determine whether its statement that the work branch was unpublished is stale or incorrect relative to the live `main` history. Correct only by adding a new follow-up record or clearly scoped correction; never rewrite the existing report.
4. If evidence supports it, add the missing historical publication checkpoint to `CURRENT_STATE.md` as a new row. Do not invent timestamps, authorizations, or verification commands. If evidence is insufficient, record the precise unknown instead.
5. Update `NEXT_ACTIONS.md` to reflect the verified state and the remaining work, without silently closing unrelated items.
6. Verify current repository branch protection/ruleset state using available read-only evidence and report it. Do not change repository settings.

Standing authorization semantics to encode:
- ChatGPT may independently analyze, diagnose, prioritize, define technical tasks, review Claude's work, and perform routine repository/documentation operations within existing Owner-approved scope.
- Claude may execute assigned tasks within the explicit task scope and established architecture/policy.
- Routine work may include creating task branches, committing, pushing authorized task branches, updating documentation/state, running non-production tests/checks, and publishing routine reviewed changes after independent review and required checks.
- No separate Owner approval is required for each routine upload, commit, push, or task-branch publication.
- A task's scope and restrictions remain binding. Standing authorization does not authorize scope expansion or bypass verification, security review, independent review, or evidence preservation.
- Owner consultation remains mandatory for: architecture or policy changes; changes to accepted decisions or safety invariants; scope expansion; new persistence/source-of-truth mechanisms; production deployment or production-affecting actions; destructive changes to evidence, lineage, databases, or history; publication of secrets/private/sensitive information; irreversible external actions; and material unresolved risk.
- Human Approval remains the sole production gate. `approve.py` remains the only component authorized to approve production deployment.
- No participant may make a reserved Owner decision on the Owner's behalf.

## Restrictions

- Do not modify code, runtime configuration, databases, Access Ledger, systemd units, hosts, permissions on machines, or production systems.
- Do not implement E2-D04, change any E2-D04 decision/status, or treat this governance task as authorization to resume its technical/proof work.
- Do not change architecture or policy beyond recording the Owner's explicit standing authorization and aligning the autonomy wording with it.
- Do not merge this task branch into `main`; ChatGPT will independently review the branch and decide routine publication after checks.
- Do not force-push, rewrite history, delete files, overwrite existing handoff records, or alter the imported historical baseline.
- Do not change repository settings or branch protection.
- Do not add internal network addresses, host/account names, private filesystem paths, credentials, tokens, keys, or other sensitive information to new public content. Existing DL-015 exception for the 403 imported historical records remains unchanged.
- If evidence contradicts the task assumptions or a critical Owner decision is required, stop and report rather than improvising.

## Expected deliverables

1. Updated `DECISION_LOG.md` with append-only DL-016 (or next available ID).
2. Updated `PISHADOW_V3.md` and `CLAUDE.md` with consistent standing-autonomy language.
3. A new WORKFLOW-001 reconciliation note in `handoffs/claude_to_chatgpt/` or another clearly named historical correction record; do not edit the existing report.
4. Updated `CURRENT_STATE.md` with a new verified publication checkpoint if evidence permits.
5. Updated `NEXT_ACTIONS.md`.
6. A completion report `handoffs/claude_to_chatgpt/GOVERNANCE-002-REPORT.md`.
7. A work commit and a separate report commit, following the repository's commit/report convention.
8. Push the task branch so ChatGPT can independently inspect all deliverables. This push is covered by the Owner's standing authorization for routine task-branch publication.

## Acceptance criteria

- The Owner's standing authorization is recorded accurately and append-only.
- `PISHADOW_V3.md` and `CLAUDE.md` are internally consistent and do not require per-task Owner approval for routine actions within approved scope.
- Critical Owner-reserved matters and all production gates remain explicit and unchanged.
- WORKFLOW-001's publication history is reconciled using actual GitHub commit ancestry and changed-path evidence; stale claims are not silently retained as current facts.
- CURRENT_STATE publication checkpoint is added only when supported by evidence and does not present a historical SHA as the live HEAD.
- NEXT_ACTIONS reflects actual remaining work without closing unrelated items.
- No prohibited files or systems are changed.
- The full diff is reviewed for public-repository safety before each commit.
- The task branch is pushed; actual branch HEAD and commit SHAs are reported.

## Required verification

- Inspect the live `main` HEAD and task branch HEAD from GitHub immediately before and after relevant operations.
- Verify commit ancestry and exact changed paths for WORKFLOW-001 publication.
- Run `git diff --check` and available repository link/secret-pattern checks; report exact commands and actual results. If a check is unavailable, state that it was not run.
- Review the full staged diff before every commit; explicitly verify no secrets, private data, internal addresses, private paths, or changes under `history/v3-baseline/`.
- Verify that no production/runtime/DB/E2-D04 artifact or status was changed.
- Verify the task branch is pushed and fetchable from GitHub.
- Report repository branch protection/ruleset findings from read-only inspection; do not change settings.
- Report all tests/checks as actually run, not as intended or assumed.
