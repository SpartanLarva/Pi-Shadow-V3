# V3-RESEARCH-ARCH-001-R50 — F4 writer-context bootstrap prerequisite

**Task ID:** V3-RESEARCH-ARCH-001-R50
**Date issued:** 2026-12-27
**Issued by:** ChatGPT (on behalf of the Owner, within DL-053 and DL-016)
**Priority:** P0

## Objective

Produce an append-only successor to the R47-C2 F4 contract that incorporates Owner decision DL-053 by explicitly defining the one-time, cluster-level parameter privilege prerequisite and the correct order for creating SECURITY DEFINER writer functions as `rss_owner`. Preserve the existing F4 behavior and every previously accepted decision.

## Context

- Canonical repository: `SpartanLarva/Pi-Shadow-V3`.
- Task branch: `task/V3-RESEARCH-ARCH-001-R50-f4-writer-context-bootstrap-prerequisite`.
- Exact task base / execution-start HEAD: `a7683869a2773ade99ebebe460ee38599f872a93` (the R49 task branch after DL-053 and state synchronization).
- Owner-approved decision: [DL-053](DECISION_LOG.md).
- R49 evidence: [R49 report](handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R49-REPORT.md), especially §§1, 4, 5 and 10; independent review: [R49 independent review](reviews/V3-RESEARCH-ARCH-001-R49-INDEPENDENT-REVIEW.md), verdict PASS WITH LIMITATIONS.
- Normative predecessor: [R47-C2 F4 contract](reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md), blob SHA `e97b952c315ebde26c43cba6b4a4babfff537ee8`.
- Implemented F4 source artifact, which must remain unchanged: [R48 SQL](sql/rss_transition_artifact_attempt.sql), blob SHA `2871feffccf6280d11dfaaa935e536977d56e62b`.
- R49-D01: creation of the R48 function as non-superuser `rss_owner` failed until the disposable-cluster fixture applied `GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;`. That path then succeeded and was the only resolution actually tested.
- The grant is cluster-wide, not database-local. The custom GUC remains user-settable and is not an authentication secret. Security continues to depend on SECURITY DEFINER ownership and the absence of direct table DML grants to `rss_writer`.

## Scope

1. Read the full R47-C2 draft, DL-044–DL-053, the R49 report/review and the unchanged R48 SQL.
2. Create exactly one append-only successor draft in `reviews/`, with a clear change map identifying the DL-053 incorporation. Do not edit or replace R47-C2 or any earlier draft.
3. Add the following prerequisite and order, without broadening it:
   - Create/provision the intended `rss_owner` role as a NOLOGIN, non-superuser role (per the existing contract).
   - Once that role exists, the PostgreSQL bootstrap superuser executes exactly:
     ```sql
     GRANT SET ON PARAMETER rss.writer_ctx TO rss_owner;
     ```
   - This is a cluster-level parameter ACL, performed once per applicable PostgreSQL cluster during bootstrap, before `rss_owner` creates any SECURITY DEFINER writer function whose function configuration contains `SET rss.writer_ctx = 'controlled'`.
   - Thereafter create/replace the F4 function as `rss_owner`, preserving the existing SECURITY DEFINER owner, pinned search_path and writer-context setting.
   - Grant no `ALTER SYSTEM`, no `WITH GRANT OPTION`, and no privilege to `PUBLIC` or `rss_writer`.
4. Explain explicitly that this GUC is not an authentication secret and that its ACL does not replace function ownership or table-DML restrictions as the security boundary.
5. Update only the affected bootstrap/role/function-creation instructions and their cross-references. If the predecessor does not contain a sufficiently explicit installation sequence, add the smallest self-contained sequence in the successor and map its location in the change log.
6. Produce one Channel B report describing the exact changes and checks.

## Restrictions

- Do not change any F4 state transition, D-1–D-9 order, R1–R9 result semantics, reason policy, lock order, fence/authority check, transaction boundary, function signature, table, type, index, trigger, constraint, grant to the runtime caller, or accepted decision DL-044–DL-053.
- Do not change `sql/rss_transition_artifact_attempt.sql` or any R48 test/source file.
- Do not implement F1–F3 or F5–F9, any other writer, schema bootstrap/migration framework, database adapter or runtime integration.
- Documentation/design correction only: no Lab, PostgreSQL connection, database, DB server, package installation, deployment or Production activity.
- No use of `sudo` or privilege escalation. If any unexpected step appears to require sudo, stop and report the exact command that would be required and its intended effect for the Owner to run; do not execute it or seek an alternate privileged route. (This task should not require any privileged operation.)
- Do not update `DECISION_LOG.md`, `CURRENT_STATE.md` or `NEXT_ACTIONS.md`; ChatGPT will independently review and synchronize state.
- Do not modify `main` or `development/v3-build`, open a PR, or merge.
- Preserve all historical evidence and follow the never-overwrite Channel A/Channel B rules. Review the complete staged diff and run public-repository privacy checks before each commit.

## Expected deliverables

1. One append-only successor draft, suggested path:
   `reviews/V3-RESEARCH-ARCH-001-R47-C2-D1-F4-WRITER-CONTEXT-BOOTSTRAP-PREREQUISITE.md`.
2. One Channel B report:
   `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R50-REPORT.md`.
3. Commits on this R50 task branch only.

## Acceptance criteria

- The successor explicitly records the exact grant and its cluster-level scope.
- The order is unambiguous: role exists → bootstrap-superuser grant → create/replace SECURITY DEFINER writer function as `rss_owner`.
- The grant is limited exactly as DL-053 specifies; no extra role or parameter privileges are introduced.
- The GUC's non-secret nature and the actual security boundary are accurately stated.
- All existing F4 semantics and DL-044–DL-053 remain unchanged.
- The predecessor and all prior reports/reviews remain untouched.
- The successor is labelled as a proposal/design document, not executable migration or authorization to change a real cluster.
- The report records changed paths, commit(s), parent/base, actual verification, deviations and remaining limitations.

## Required verification

1. Immediately before work, verify the R50 branch HEAD equals the task base above and confirm no concurrent changes. Stop if it differs.
2. Compare the successor against the full R47-C2 predecessor and trace every changed statement to DL-053 or R49 evidence.
3. Check that the exact grant is not accidentally described as database-local, that it is not repeated as a per-function grant, and that no broader privilege appears.
4. Verify F4 semantics, R48 SQL and all earlier decision content are unchanged.
5. Run focused textual consistency checks and repository privacy checks; report exact commands and actual results. Do not claim SQL parsing or Lab execution.
6. Review the complete staged diff before every commit; report what was reviewed.
7. Push only the R50 task branch and report the exact commit SHA, parent, changed paths and branch comparison. Never force-push.
