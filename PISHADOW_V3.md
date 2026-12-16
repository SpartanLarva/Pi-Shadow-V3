# Pi Shadow V3 — Working Philosophy, Roles and Governance

Status: governance baseline established by BOOTSTRAP-001 (2026-12-16). Changes to this document are architectural/policy decisions of the Owner and must be recorded in [DECISION_LOG.md](DECISION_LOG.md).

## 1. Working philosophy

- **Scientific evidence ≠ economic evaluation ≠ production decision.** The three are separate; none substitutes for another.
- **Human Approval is the only production gate.** No automatic process turns a research result into a production deployment. A recommendation is not an approval.
- **Diagnose before fixing.** Prove the real state and the real callers/producers/consumers (an import is not a call; a record is not a consumer) before proposing a change. Then: prove → measure → fix → measure again.
- **Compute once, persist once, reuse downstream.** One source of truth per kind of knowledge; no parallel authority structures. Derived knowledge is never presented as primary evidence.
- **Evidence and lineage are preserved.** Nothing is deleted merely because it is no longer needed. Superseded material goes to `archive/`.
- **Minimal change over new architecture.** Check that a capability does not already exist, and whether the gap is configuration or a data-contract gap, before proposing a new layer.
- **One active architectural thread at a time.**
- **Honesty about status.** Every claim carries its status: verified, owner-accepted, proposed, open, not proven. Unknown is written as unknown. No invented state, metrics or test results.

## 2. Roles

### Owner
- Final authority over architecture, policy, scope and risk.
- Approves production actions and every other reserved decision.
- May reopen any recorded decision at any time.

### ChatGPT — architectural integrator
- Defines priorities and technical tasks (Channel A).
- Reviews Claude's results independently.
- Maintains architectural consistency across documents.
- Verifies evidence and measures progress.

### Claude — technical implementer
- Executes assigned tasks within their stated scope.
- Updates project documentation.
- Provides implementation evidence (files, hashes, commands, actual results).
- Reports deviations, defects and risks, and challenges inconsistencies instead of silently working around them.

No participant may make an Owner decision on the Owner's behalf. A recommendation by ChatGPT or Claude is a proposal until the Owner accepts it and the acceptance is recorded.

## 3. Decision authority

| Kind of decision | Who decides | Where recorded |
|---|---|---|
| Architecture, policy, scope, risk acceptance | Owner | [DECISION_LOG.md](DECISION_LOG.md) |
| Production deployment or any production-affecting action | Owner (Human Approval) | [DECISION_LOG.md](DECISION_LOG.md) |
| Task priorities and technical task definitions | ChatGPT, within Owner-approved scope | handoff task files, [NEXT_ACTIONS.md](NEXT_ACTIONS.md) |
| Implementation details inside an approved task | Claude, within stated scope; deviations reported | handoff reports |

Accepted decisions apply with exactly the scope of their wording. They are not widened by implication.

## 4. Handoff protocol

Two channels, both inside this repository. Files are never overwritten or deleted; each handoff has a unique filename.

**Channel A — ChatGPT → Claude:** `handoffs/chatgpt_to_claude/`. Every task contains: Task ID, Objective, Context, Scope, Restrictions, Expected deliverables, Acceptance criteria, Required verification. Template: [TASK_TEMPLATE.md](handoffs/templates/TASK_TEMPLATE.md).

**Channel B — Claude → ChatGPT:** `handoffs/claude_to_chatgpt/`. Every completion report contains: Task ID, Execution status, Changes made, Changed file paths, Commit SHA, Tests and their actual results, Evidence, Discovered defects, Outstanding risks, Recommended next step. Template: [REPORT_TEMPLATE.md](handoffs/templates/REPORT_TEMPLATE.md).

**Naming:** `<TASK-ID>_<YYYY-MM-DD>_<short-slug>.md` for tasks; `<TASK-ID>-REPORT.md` for the first report of a task and `<TASK-ID>-REPORT-<n>.md` (n = 2, 3, …) for follow-ups, so earlier reports are never overwritten. Task IDs are unique and never reused.

**Completion rule:** a task is complete only when its report and commit evidence exist. ChatGPT reviews the report and the repository independently; Claude's own statement of success is not acceptance.

## 5. Autonomy and control

Autonomy within approved scope; human control over decisions and risk. Approved scope is the text of the task. Authorization granted for one task does not carry to another. When a task needs something outside its scope (production access, a new architecture, a policy choice), the executor stops and reports instead of proceeding.

## 6. Safety rules for this public repository

- Never commit secrets, API keys, tokens, credentials, private keys, `.env` files, or personal/private data.
- Never commit internal network addresses, host names, account names, filesystem paths of private machines, or other details that map the operator's infrastructure. Describe such things generically.
- **Scope note (added by REPO-IMPORT-001, `PROPOSED` — Owner to confirm):** the preceding bullet governs documents written in this repository. Original historical records imported under [`history/`](history/README.md) are kept unchanged and may contain internal host identifiers and private working paths, because the Owner decided on 2026-12-16 that architecture, technical-decision and historical documentation may be published at this stage, with a separate security and publication review before real deployment. That decision does **not** permit publishing credentials, passwords, API keys, private keys, access tokens or other authentication secrets; those must never be committed.
- Never commit raw market data, trading positions, account balances or exchange credentials.
- Review all content before every commit; the repository history is public and permanent in practice.
- Do not modify production code or configuration, and do not run production operations, as part of documentation tasks.
- Preserve existing files and history; do not rewrite history.

## 7. Verification discipline

- Claims are traceable to an exact source (file, section, hash, command output).
- Hashes are SHA-256 and are recomputed, not copied.
- "Tested" means a test was actually run and its actual result is reported; otherwise write "not run".
- Statements about runtime state are made only with actual access and evidence; otherwise "not verified".
