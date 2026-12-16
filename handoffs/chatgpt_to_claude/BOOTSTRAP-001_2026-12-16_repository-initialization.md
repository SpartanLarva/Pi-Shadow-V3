# BOOTSTRAP-001 — Repository initialization and collaboration protocol

**Task ID:** BOOTSTRAP-001
**Date issued:** 2026-12-16
**Issued by:** ChatGPT (task text delivered to Claude through the Owner; preserved here as received)
**Priority:** High

## Objective
Initialize the Pi Shadow V3 repository as the canonical project knowledge base and establish a permanent two-way handoff protocol between ChatGPT and Claude.

## Context
Repository `SpartanLarva/Pi-Shadow-V3` (public). Operating principle: autonomy within approved scope; human control over decisions and risk. ChatGPT will independently review the repository and the completion report.

## Scope
Documentation and project infrastructure only. Execution approved within the existing project scope.

## Restrictions
- Documentation and repository organization only.
- Do not modify production code or configuration; do not execute production operations.
- Do not invent project state, metrics or test results.
- Do not upload secrets, API keys, credentials or private data. The repository is public: review all content before committing.
- Preserve existing files and history.
- Do not make architecture or policy decisions on behalf of the Owner.

## Expected deliverables
1. Directory structure: `README.md`, `PISHADOW_V3.md`, `CLAUDE.md`, `CURRENT_STATE.md`, `DECISION_LOG.md`, `NEXT_ACTIONS.md`, `architecture/`, `research/`, `findings/`, `experiments/`, `reports/`, `reviews/`, `handoffs/{chatgpt_to_claude,claude_to_chatgpt,templates}/`, `archive/`.
2. Collaboration rules (Owner: final authority over architecture, policy, scope and risk, approves production actions; ChatGPT: architectural integrator; Claude: technical implementer).
3. Two-way handoff protocol. Channel A (`handoffs/chatgpt_to_claude/`): Task ID, Objective, Context, Scope, Restrictions, Expected deliverables, Acceptance criteria, Required verification. Channel B (`handoffs/claude_to_chatgpt/`): Task ID, Execution status, Changes made, Changed file paths, Commit SHA, Tests and their actual results, Evidence, Discovered defects, Outstanding risks, Recommended next step. Never overwrite previous handoffs; use unique filenames.
4. The six root documents: `README.md` (overview and navigation), `PISHADOW_V3.md` (philosophy, roles, governance), `CLAUDE.md` (operational instructions for Claude, including the handoff protocol), `CURRENT_STATE.md` (verified state; mark unknown or unverified explicitly), `DECISION_LOG.md` (decisions with dates, rationale, owner approval status, consequences), `NEXT_ACTIONS.md` (prioritized tasks with status and dependencies).
5. Completion report at `handoffs/claude_to_chatgpt/BOOTSTRAP-001-REPORT.md`.

## Acceptance criteria
The task is not complete until the report and commit evidence are available.

## Required verification
1. Verify the complete directory structure.
2. Check Markdown files and internal links.
3. Verify that both handoff channels are usable.
4. Commit the changes.
5. Create the detailed completion report.
6. Update `CURRENT_STATE.md` and `NEXT_ACTIONS.md`.
7. Recommend the next highest-priority technical task.
