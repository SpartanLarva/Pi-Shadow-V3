# NEXT ACTIONS

Prioritized, actionable tasks with status and dependencies. Priority P0 is highest. Status values: `OPEN`, `IN PROGRESS`, `BLOCKED`, `DONE`, `WAITING FOR OWNER`. Items that are Owner decisions are not tasks for ChatGPT or Claude to resolve.

| # | Priority | Action | Owner of action | Status | Depends on |
|---|---|---|---|---|---|
| 1 | P0 | Independent review of the BOOTSTRAP-001 report and the repository contents | ChatGPT | OPEN | [Report](handoffs/claude_to_chatgpt/BOOTSTRAP-001-REPORT.md) |
| 2 | P0 | Make the BOOTSTRAP-001 commits available to the reviewer (published to GitHub on 2026-12-16; see report 3) | Owner | DONE | none |
| 3 | P1 | Decide the relationship between this repository and the existing private V3 working tree and continuity records (migrate, mirror, or keep separate), and what may be published in a public repository | Owner | WAITING FOR OWNER (publication scope answered by the REPO-IMPORT-001 task text; migrate/mirror/separate not answered) | none |
| 4 | P1 | **REPO-IMPORT-001** (documentation only): import of V3 historical baseline | Claude | DONE and published (checkpoint: branch HEAD `cf9c4c4` at the time of the push, 2026-12-16; not the live HEAD, see [CURRENT_STATE.md](CURRENT_STATE.md)); independent ChatGPT review of the published result still pending | [Report 2](handoffs/claude_to_chatgpt/REPO-IMPORT-001-REPORT-2.md) |
| 7 | P1 | Owner decisions on open import points: (a) `New Text Document.md` and the four ZIP packages stay excluded unless the Owner decides otherwise after a publication review; (b) the five historical manifest hash conflicts and two missing manifest references stay unresolved and visible until evidence from the source host exists or the Owner decides; (c) whether to start the separate security and publication review required before production deployment (`NOT STARTED`). The §6 wording question is closed by DL-015 | Owner | WAITING FOR OWNER | #4 |
| 8 | P1 | Independent content review by ChatGPT of REPO-STATE-002, REPO-STATE-003 and REPO-STATE-004 and of REPO-STATE-005. Publication status: REPO-STATE-002, -003 and -004 are DONE and published (historical checkpoints `773027f16aadf1be6413de5e480dda8558f62538`, `e21edf9169ee73013ba4e62f4e5cac66f7a1562b`, `1a9b9859ab870c8fa99dc17c43e4b37bcc1ce0cd`; none is necessarily the live HEAD). Push of REPO-STATE-005 is NOT AUTHORIZED until the reviewer/Owner authorizes it. The content review itself has not been completed | ChatGPT; Owner/reviewer for the push of REPO-STATE-005 | OPEN | [REPO-STATE-003 report](handoffs/claude_to_chatgpt/REPO-STATE-003-REPORT.md), [REPO-STATE-004 report](handoffs/claude_to_chatgpt/REPO-STATE-004-REPORT.md), [REPO-STATE-005 report](handoffs/claude_to_chatgpt/REPO-STATE-005-REPORT.md) |
| 5 | P2 | Resume the E2-D04 technical/proof thread only when an actual V3 implementation source exists or a separately approved design task exists. D-02.A and D-01 are recorded as KEEP OPEN; D-02.B, D-02.C and D-03 wait for technical evidence | ChatGPT / Owner | OPEN — nothing scheduled | Owner direction in [DECISION_LOG.md](DECISION_LOG.md) DL-014 |
| 6 | P2 | Add a lightweight repository check (link and secret-pattern scan) to be run before commits; infrastructure only, to be approved as a task | ChatGPT to define | OPEN — not issued | #1 |

## Recommended next highest-priority technical task

Complete the independent content review by ChatGPT (items 4 and 8: the published REPO-IMPORT-001 result and the REPO-STATE-002 to -005 state documents), then the Owner points in item 7. If a further task is wanted, item 6 (lightweight link and secret-pattern check, to be defined by ChatGPT) is the existing infrastructure candidate; it is not started and not authorized. The task text records the Owner decision that the repository stays public and that architecture, technical-decision and historical documentation may be imported now (a separate security and publication review before real deployment); whether the private working tree is migrated, mirrored or kept separate (item 3) is not answered by it and stays with the Owner. No new technical task is proposed by Claude.

## Not scheduled

Implementation, production actions and any change to accepted decisions: `NOT AUTHORIZED`.
