# GOVERNANCE-004 — Bounded publication checkpoints

**Task ID:** GOVERNANCE-004-BOUNDED-PUBCHECK  
**Status:** Owner-approved; in progress  
**Date:** 2026-12-19  
**Base:** `docs/GOVERNANCE-003-PUBCHECK-001` at `8d2050c9fd9e7e6589e7e72a9580e6701841b63b`

## Objective

Amend `CLAUDE.md` §5 so publication checkpointing has a finite terminal state while preserving evidence for substantive task-branch publications and actual `main` publications.

## Owner authorization

The Owner explicitly approved this limited §5 policy amendment in the ChatGPT conversation on 2026-12-19. Record the decision as DL-017. The approval is limited to the checkpoint scope and wording below; it does not authorize unrelated policy, architecture, safety, production or repository-setting changes.

## Required rule

1. **Task-branch checkpoints:** Record successful pushes that publish substantive task execution or deliverables to an authorized task branch. A checkpoint records the published commit range, verified remote branch SHA, authorization basis, verification source/date, and any unknown push time or actor without inference.
2. **Non-recursive administrative exclusions:** A push consisting only of task-issuance/clarification commits, independent-review records, or checkpoint-only documentation commits does not create another task-branch checkpoint obligation. These categories are excluded to prevent the checkpoint record from recursively requiring its own record. If a push mixes substantive execution with administrative/checkpoint-only commits, record the substantive publication range and identify the administrative commits separately as excluded.
3. **Main publication:** After an independently reviewed and authorized fast-forward publication to `main`, record that publication in one subsequent checkpoint-only documentation commit on `main`. That commit is terminal and exempt from any further checkpoint obligation, including for its own push.
4. **Evidence discipline:** Never infer push timestamps, actors, or publication-time SHAs. Distinguish commit timestamps from push timestamps. Preserve existing historical rows; do not rewrite history or claim a historical checkpoint is the live HEAD.
5. **No bypass:** This convention does not relax independent review, required checks, DL-016 scope limits, the main fast-forward procedure, public-repository restrictions, Owner-reserved decisions, or any production/Human Approval gate.

## Scope

- Amend only `CLAUDE.md` §5 publication-checkpoint wording.
- Record the Owner-approved policy in `DECISION_LOG.md` as DL-017.
- Persist the independent R4 review and close NEXT_ACTIONS item 21 only after verification.
- Update the existing `CURRENT_STATE.md` snapshot only where necessary to reflect verified repository/document state.
- Do not publish to `main` in this task.

## Acceptance criteria

- The revised §5 defines substantive task-branch publications, explicit administrative/checkpoint-only exclusions, and one terminal main-publication checkpoint commit.
- No checkpoint-only commit recursively triggers another checkpoint.
- DL-017 accurately records Owner approval and boundaries.
- R4 is independently reviewed and its review is stored in the existing review file; item 21 is marked DONE.
- Full changed-file diff is reviewed; relative links and `git diff --check` are checked where available.
- Task branch is pushed only after confirming the expected branch base; `main` remains unchanged.
