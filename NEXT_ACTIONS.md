# NEXT ACTIONS

Prioritized, actionable tasks with status and dependencies. Priority P0 is highest. Status values: `OPEN`, `IN PROGRESS`, `BLOCKED`, `DONE`, `WAITING FOR OWNER`. Items that are Owner decisions are not tasks for ChatGPT or Claude to resolve.

| # | Priority | Action | Owner of action | Status | Depends on |
|---|---|---|---|---|---|
| 1 | P0 | Independent review of the BOOTSTRAP-001 report and the repository contents | ChatGPT | OPEN | [Report](handoffs/claude_to_chatgpt/BOOTSTRAP-001-REPORT.md) |
| 2 | P0 | Make the BOOTSTRAP-001 commits available to the reviewer (published to GitHub on 2026-12-16; see report 3) | Owner | DONE | none |
| 3 | P1 | Decide the relationship between this repository and the existing private V3 working tree and continuity records (migrate, mirror, or keep separate), and what may be published in a public repository | Owner | WAITING FOR OWNER (publication scope answered by the REPO-IMPORT-001 task text; migrate/mirror/separate not answered) | none |
| 4 | P1 | **REPO-IMPORT-001** (documentation only): import of V3 historical baseline | Claude | DONE locally (commit recorded in the report); push NOT AUTHORIZED; awaiting ChatGPT review | [Report](handoffs/claude_to_chatgpt/REPO-IMPORT-001-REPORT.md) |
| 7 | P1 | Owner: authorize push of the REPO-IMPORT-001 commits; decide on the remaining open points in the import reports (`New Text Document.md` and the ZIP packages stay excluded; unresolved historical manifest conflicts stay documented). The §6 wording question is closed by DL-015 | Owner | WAITING FOR OWNER | #4 |
| 5 | P2 | Resume the E2-D04 technical/proof thread only when an actual V3 implementation source exists or a separately approved design task exists. D-02.A and D-01 are recorded as KEEP OPEN; D-02.B, D-02.C and D-03 wait for technical evidence | ChatGPT / Owner | OPEN — nothing scheduled | Owner direction in [DECISION_LOG.md](DECISION_LOG.md) DL-014 |
| 6 | P2 | Add a lightweight repository check (link and secret-pattern scan) to be run before commits; infrastructure only, to be approved as a task | ChatGPT to define | OPEN — not issued | #1 |

## Recommended next highest-priority technical task

Independent review of REPO-IMPORT-001 by ChatGPT (item 4), then the Owner points in item 7. The task text records the Owner decision that the repository stays public and that architecture, technical-decision and historical documentation may be imported now (a separate security and publication review before real deployment); whether the private working tree is migrated, mirrored or kept separate (item 3) is not answered by it and stays with the Owner. No new technical task is proposed by Claude.

## Not scheduled

Implementation, production actions and any change to accepted decisions: `NOT AUTHORIZED`.
