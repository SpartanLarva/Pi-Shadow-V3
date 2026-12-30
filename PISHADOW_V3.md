# Pi Shadow V3 — Working Philosophy, Roles and Governance

Status: governance baseline established by BOOTSTRAP-001 (2026-12-16). Changes to this document are architectural/policy decisions of the Owner and must be recorded in [DECISION_LOG.md](DECISION_LOG.md).

## 1. Working philosophy

- **Scientific evidence ≠ economic evaluation ≠ production decision.** The three are separate; none substitutes for another.
- **Human Approval is the only production gate.** No automatic process turns a research result into a production deployment. A recommendation is not an approval.
- **Diagnose before fixing.** Prove the real state and the real callers/producers/consumers (an import is not a call; a record is not a consumer) before proposing a change. Then: prove → measure → fix → measure again.
- **Compute once, persist once, reuse downstream.** One source of truth per kind of knowledge; no parallel authority structures. Derived knowledge is never presented as primary evidence.
- **Evidence and lineage are preserved.** Nothing is deleted merely because it is no longer needed. Superseded material goes to `archive/`.
- **Minimal change over new architecture.** Check that a capability does not already exist, and whether the gap is configuration or a data-contract gap, before proposing a new layer.
- **Evidence-based adaptation.** Keep governing principles stable while allowing research models and methods to evolve when evidence demonstrates necessity. Market behavior can repeat while market conditions change; distinguish temporary deviations from structural changes and do not react to every short-lived fluctuation. Preserve proven qualities and evidence lineage through the smallest justified adaptation.
- **Evidence over test volume.** Tests protect specific contracts and material risks; their number alone does not prove real-world robustness. Combine relevant tests with observation and measurement of actual behavior. Diagnose, establish a baseline, adapt only when justified, and repeat the same measurement.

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
| Routine repository operations within approved scope (branches, commits, task-branch pushes, documentation, non-production checks, reviewed routine publications) | ChatGPT and Claude, under the standing authorization of [DL-016](DECISION_LOG.md) | [DECISION_LOG.md](DECISION_LOG.md), handoff reports |

Accepted decisions apply with exactly the scope of their wording. They are not widened by implication.

## 4. Handoff protocol

Two channels, both inside this repository. Files are never overwritten or deleted; each handoff has a unique filename.

**Channel A — ChatGPT → Claude:** `handoffs/chatgpt_to_claude/`. Every task contains: Task ID, Objective, Context, Scope, Restrictions, Expected deliverables, Acceptance criteria, Required verification. Template: [TASK_TEMPLATE.md](handoffs/templates/TASK_TEMPLATE.md).

**Channel B — Claude → ChatGPT:** `handoffs/claude_to_chatgpt/`. Every completion report contains: Task ID, Execution status, Changes made, Changed file paths, Commit SHA, Tests and their actual results, Evidence, Discovered defects, Outstanding risks, Recommended next step. Template: [REPORT_TEMPLATE.md](handoffs/templates/REPORT_TEMPLATE.md).

**Naming:** `<TASK-ID>_<YYYY-MM-DD>_<short-slug>.md` for tasks; `<TASK-ID>-REPORT.md` for the first report of a task and `<TASK-ID>-REPORT-<n>.md` (n = 2, 3, …) for follow-ups, so earlier reports are never overwritten. Task IDs are unique and never reused.

**Completion rule:** a task is complete only when its report and commit evidence exist. ChatGPT reviews the report and the repository independently; Claude's own statement of success is not acceptance.

## 5. Autonomy and control

Autonomy within approved scope; Owner control over decisions and risk.

**Standing authorization ([DL-016](DECISION_LOG.md), 2026-12-17).** Routine project work within the already accepted architecture, scope and safety rules needs no separate Owner approval for each operation. Routine work includes creating task branches, committing, pushing authorized task branches, updating documentation and state documents, running non-production tests and checks, and publishing routine reviewed changes after independent review and required checks. GitHub is the shared working space and official channel for tasks, reports, evidence and review results. ChatGPT may analyze, prioritize, define technical tasks and review independently; Claude executes assigned tasks within their stated scope.

**Limits of the standing authorization.** The scope and restrictions of a task remain binding. The authorization does not allow scope expansion and does not bypass verification, security review, independent review or evidence preservation. A task-specific authorization (for example, publication of one named commit) does not carry to another task. When a task needs something outside its scope, the executor stops and reports instead of proceeding.

**Reserved to the Owner (consultation is mandatory):** architecture or policy changes; changes to accepted decisions or safety invariants; scope expansion; new persistence or source-of-truth mechanisms; production deployment or any production-affecting action; destructive changes to evidence, lineage, databases or history; publication of secrets, private or sensitive information; irreversible external actions; and material unresolved risk. Human Approval remains the sole production gate, and `approve.py` remains the only component authorized to approve production deployment. No participant may make a reserved Owner decision on the Owner's behalf.

## 6. Safety rules for this public repository

- **Actual authentication secrets (all content, no exception):** never commit passwords, API keys, access tokens, private keys or other authentication secrets, nor personal/private data, `.env` files or exchange credentials.
- **Existing imported historical records (Owner decision [DL-015](DECISION_LOG.md), 2026-12-16):** the 403 original records under [`history/v3-baseline/`](history/README.md) are explicitly approved by the Owner to remain byte-for-byte unchanged, including their historical Lab and production LAN addresses and private filesystem paths. They are never edited, redacted or reformatted. This approval covers those imported records only; a separate security review is required before production deployment.
- **New documents and future commits:** never commit internal network addresses, host names, account names, filesystem paths of private machines, or other details that map the operator's infrastructure. Describe such things generically. Importing further historical records requires a task and an Owner publication decision, and the same review for secrets.
- Never commit raw market data, trading positions, account balances or exchange credentials.
- Review all content before every commit; the repository history is public and permanent in practice.
- Do not modify production code or configuration, and do not run production operations, as part of documentation tasks.
- Preserve existing files and history; do not rewrite history.

## 7. Verification discipline

- Claims are traceable to an exact source (file, section, hash, command output).
- Hashes are SHA-256 and are recomputed, not copied.
- "Tested" means a test was actually run and its actual result is reported; otherwise write "not run".
- Statements about runtime state are made only with actual access and evidence; otherwise "not verified".
