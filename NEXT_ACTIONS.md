# NEXT ACTIONS

Prioritized, actionable tasks with status and dependencies. Priority P0 is highest. Status values: `OPEN`, `IN PROGRESS`, `BLOCKED`, `DONE`, `WAITING FOR OWNER`. Items that are Owner decisions are not tasks for ChatGPT or Claude to resolve.

| # | Priority | Action | Owner of action | Status | Depends on |
|---|---|---|---|---|---|
| 1 | P0 | Independent review of the BOOTSTRAP-001 report and the repository contents | ChatGPT | OPEN | [Report](handoffs/claude_to_chatgpt/BOOTSTRAP-001-REPORT.md) |
| 2 | P0 | Make the BOOTSTRAP-001 commits available to the reviewer: the commits are local until the Claude GitHub App is installed for this repository or the Owner pushes them (see the report §Push status) | Owner | WAITING FOR OWNER | none |
| 3 | P1 | Decide the relationship between this repository and the existing private V3 working tree and continuity records (migrate, mirror, or keep separate), and what may be published in a public repository | Owner | WAITING FOR OWNER | none |
| 4 | P1 | Recommended technical task **REPO-IMPORT-001** (documentation only): import a minimal verified baseline of project state and the accepted-decision records into this repository with a provenance table (source file, SHA-256, import date, redaction notes); no private data | ChatGPT to issue; Claude to execute | OPEN — not issued | #3 |
| 5 | P2 | Resume the E2-D04 technical/proof thread only when an actual V3 implementation source exists or a separately approved design task exists. D-02.A and D-01 are recorded as KEEP OPEN; D-02.B, D-02.C and D-03 wait for technical evidence | ChatGPT / Owner | OPEN — nothing scheduled | Owner direction in [DECISION_LOG.md](DECISION_LOG.md) DL-014 |
| 6 | P2 | Add a lightweight repository check (link and secret-pattern scan) to be run before commits; infrastructure only, to be approved as a task | ChatGPT to define | OPEN — not issued | #1 |

## Recommended next highest-priority technical task

**REPO-IMPORT-001**, after the Owner answers #3. Reason: this repository is declared the canonical knowledge base, but it holds no project history. Until a verified, redacted baseline is imported, CURRENT_STATE.md must refer to material held elsewhere. The task changes documentation only and requires an explicit publication decision by the Owner because the repository is public.

## Not scheduled

Implementation, production actions and any change to accepted decisions: `NOT AUTHORIZED`.
