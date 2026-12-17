# NEXT ACTIONS

Prioritized, actionable tasks with status and dependencies. Priority P0 is highest. Status values: `OPEN`, `IN PROGRESS`, `BLOCKED`, `DONE`, `WAITING FOR OWNER`. Items that are Owner decisions are not tasks for ChatGPT or Claude to resolve.

| # | Priority | Action | Owner of action | Status | Depends on |
|---|---|---|---|---|---|
| 1 | P0 | Independent review of the BOOTSTRAP-001 report and the repository contents | ChatGPT | OPEN | [Report](handoffs/claude_to_chatgpt/BOOTSTRAP-001-REPORT.md) |
| 2 | P0 | Make the BOOTSTRAP-001 commits available to the reviewer (published to GitHub on 2026-12-16; see report 3) | Owner | DONE | none |
| 3 | P1 | Decide the relationship between this repository and the existing private V3 working tree and continuity records (migrate, mirror, or keep separate), and what may be published in a public repository | Owner | WAITING FOR OWNER (publication scope answered by the REPO-IMPORT-001 task text; migrate/mirror/separate not answered) | none |
| 4 | P1 | **REPO-IMPORT-001** (documentation only): import of V3 historical baseline | Claude | DONE and published (checkpoint: branch HEAD `cf9c4c4` at the time of the push, 2026-12-16; not the live HEAD, see [CURRENT_STATE.md](CURRENT_STATE.md)); independent ChatGPT review of the published result still pending | [Report 2](handoffs/claude_to_chatgpt/REPO-IMPORT-001-REPORT-2.md) |
| 7 | P1 | Owner decisions on open import points: (a) `New Text Document.md` and the four ZIP packages stay excluded unless the Owner decides otherwise after a publication review; (b) the five historical manifest hash conflicts and two missing manifest references stay unresolved and visible until evidence from the source host exists or the Owner decides; (c) whether to start the separate security and publication review required before production deployment (`NOT STARTED`). The §6 wording question is closed by DL-015 | Owner | WAITING FOR OWNER | #4 |
| 8 | P1 | Independent content review by ChatGPT of the state-document tasks REPO-STATE-002, REPO-STATE-003, REPO-STATE-004 and REPO-STATE-005. All four are published (historical checkpoints `773027f16aadf1be6413de5e480dda8558f62538`, `e21edf9169ee73013ba4e62f4e5cac66f7a1562b`, `1a9b9859ab870c8fa99dc17c43e4b37bcc1ce0cd`, `08803145f8ea7fc777b6b05d00021116bcfbe429`; none is necessarily the live HEAD). The review is closed on the basis of the independent ChatGPT review stated in the REPO-STATE-006 task; the review text itself was not supplied to Claude. This item does not cover BOOTSTRAP-001 (item 1) or REPO-IMPORT-001 (item 4), whose independent reviews remain OPEN | ChatGPT | DONE | [REPO-STATE-006 report](handoffs/claude_to_chatgpt/REPO-STATE-006-REPORT.md) |
| 9 | P1 | Independent review of REPO-STATE-006 and decision on its push. REPO-STATE-006 exists as local commits only; its push is NOT AUTHORIZED until the reviewer/Owner authorizes it | ChatGPT; reviewer/Owner for the push | OPEN | [REPO-STATE-006 report](handoffs/claude_to_chatgpt/REPO-STATE-006-REPORT.md) |
| 5 | P2 | Resume the E2-D04 technical/proof thread only when an actual V3 implementation source exists or a separately approved design task exists. D-02.A and D-01 are recorded as KEEP OPEN; D-02.B, D-02.C and D-03 wait for technical evidence | ChatGPT / Owner | OPEN — nothing scheduled | Owner direction in [DECISION_LOG.md](DECISION_LOG.md) DL-014 |
| 6 | P2 | Add a lightweight repository check (link and secret-pattern scan) to be run before commits; infrastructure only, to be approved as a task | ChatGPT to define | OPEN — not issued | #1 |

## Recommended next highest-priority technical task

After this state synchronization, V3 architecture reconstruction (direction set by the REPO-STATE-006 task, not an Owner decision; no task has been issued, so scope and sources are to be defined by ChatGPT). Still open and not closed by this direction: the independent reviews of BOOTSTRAP-001 (item 1) and REPO-IMPORT-001 (item 4), and the Owner points in items 3 and 7. Item 6 (lightweight link and secret-pattern check) remains the existing infrastructure candidate; it is not started and not authorized.

## Not scheduled

Implementation, production actions and any change to accepted decisions: `NOT AUTHORIZED`.
