# Pi Shadow V3

Pi Shadow V3 is a research laboratory project. Its objective is to discover real market edges and carry them through scientific validation, economic evaluation, technical conformance and human review. The goal is economically validated strategies, not document production.

This repository is the **canonical project knowledge base** and the shared handoff channel between the project participants (Owner, ChatGPT, Claude). It is **public**. For new documents and future commits, nothing private, secret or operational may be committed here: no authentication secrets, and no internal addresses, host or account names or private paths. There is one narrow exception, approved by the Owner in [DL-015](DECISION_LOG.md): the 403 original historical records under [`history/v3-baseline/`](history/v3-baseline/), which stay byte-for-byte unchanged and may contain historical internal addresses and private paths. Authentication secrets are never permitted anywhere, including in those records. The exception covers those 403 records only and does not approve further historical imports; it is not a security review of them (see [PISHADOW_V3.md](PISHADOW_V3.md) §6).

> Status of this repository: initialized by task BOOTSTRAP-001 on 2026-12-16. A historical baseline of 403 original V3 project records was imported by task REPO-IMPORT-001 into [`history/`](history/README.md) (published to `main` on 2026-12-16; see [CURRENT_STATE.md](CURRENT_STATE.md) for the verified publication checkpoints and for what is and is not verified; the live HEAD is read from GitHub `main`). Imported records are historical evidence, not current state.

## Start here

| Read | Why |
|---|---|
| [PROJECT_ENTRY.md](PROJECT_ENTRY.md) | Minimal session-start reading order and scope-limited recovery procedure |
| [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md) | Stable operating rules; repository mirror of the active ChatGPT Project Instructions |
| [NEXT_ACTIONS.md](NEXT_ACTIONS.md) | Prioritized tasks, status and dependencies |
| [CURRENT_STATE.md](CURRENT_STATE.md) | Derived snapshot of verified state; consult only relevant sections |
| [DECISION_LOG.md](DECISION_LOG.md) | Architectural decisions, dates, rationale, owner approval status |
| [PISHADOW_V3.md](PISHADOW_V3.md) | Working philosophy, roles, governance, safety rules |
| [CLAUDE.md](CLAUDE.md) | Operational instructions for Claude, including the handoff protocol |

## Repository layout

| Path | Purpose |
|---|---|
| `architecture/` | Architecture descriptions and design documents |
| `research/` | Research notes and source analyses |
| `findings/` | Evidence-backed findings |
| `experiments/` | Experiment definitions and results |
| `reports/` | Reports on completed work |
| `reviews/` | Independent reviews of documents and results |
| `handoffs/chatgpt_to_claude/` | Channel A: tasks from ChatGPT to Claude |
| `handoffs/claude_to_chatgpt/` | Channel B: completion reports from Claude to ChatGPT |
| `handoffs/templates/` | Task and report templates ([task](handoffs/templates/TASK_TEMPLATE.md), [report](handoffs/templates/REPORT_TEMPLATE.md)) |
| `history/` | Imported original historical records (byte-identical), [provenance register](history/PROVENANCE_REGISTER.md) and [manifest cross-check](history/MANIFEST_CROSSCHECK.md) |
| `archive/` | Superseded material; kept for lineage, never deleted for tidiness |

Directories that hold no content yet contain a `.gitkeep` placeholder.

## Handoff protocol in one paragraph

ChatGPT writes a task file into `handoffs/chatgpt_to_claude/`; Claude executes it within the stated scope and writes a completion report into `handoffs/claude_to_chatgpt/`; ChatGPT reviews the report and the repository evidence independently. Handoff files are never overwritten; every file has a unique name. Full rules are in [CLAUDE.md](CLAUDE.md) §4 and [PISHADOW_V3.md](PISHADOW_V3.md) §4.

## First handoff

[BOOTSTRAP-001 task](handoffs/chatgpt_to_claude/BOOTSTRAP-001_2026-12-16_repository-initialization.md) and [BOOTSTRAP-001 report](handoffs/claude_to_chatgpt/BOOTSTRAP-001-REPORT.md).
