# V3-RESEARCH-ARCH-001-R59-C1-O01 — DL-065 Owner decision incorporation

**Status: OWNER-ACCEPTED CONTRACT CLARIFICATION — DL-065 (2026-12-30).**

This append-only clarification records the Owner's explicit resolution of R59-C1-O01. It supplements, and supersedes only the OPEN classification in §5.1 and rows 4–6 of §5 of the R59-C1 proposed clarification. It does not edit the original C1 artifact or alter any SQL source.

## Accepted classification

Under DL-064, the following F5 `rss.open_conflict` conditions are persisted-entity integrity violations:

| F5 condition | Accepted outcome | SQLSTATE |
|---|---|---|
| `p_artifact_key` identifies no persisted publication slot | Raise `integrity_constraint_violation` | `23000` |
| Non-NULL `p_close_artifact_attempt_id` identifies no persisted attempt | Raise `integrity_constraint_violation` | `23000` |
| The identified attempt belongs to a different publication slot from `p_artifact_key` | Raise `integrity_constraint_violation` | `23000` |

These are not SQLSTATE `22023` invalid-argument errors and are not ordinary business outcomes returned through `rss.op_result`. No new result code is introduced.

## Source and evidence impact

- F5 source remains unchanged at blob `91b5a4f3ec0cd9536b3eb296f7d7136cfe05d5f7`.
- The existing five class-23 F5 RAISE paths remain as implemented; this decision makes the first three of those persisted-entity cases explicit in the contract.
- No Lab or PostgreSQL rerun is required to record this contract decision because executable behavior is unchanged.
- The original R59-C1 clarification remains preserved as published; its §5.1 OPEN marker is superseded only by this DL-065 incorporation.

## Remaining open matters

1. The proposed “invalidity follows from invocation arguments alone” boundary for `22023` remains a proposed interpretation and has not been separately accepted by the Owner.
2. R59-R02, active-hold precedence versus validation of new incident-only arguments, remains OPEN and requires a separate Owner decision.
3. R59/F5 as a whole remains unaccepted and is not a settled dependency until the remaining contract questions are resolved and the applicable independent review/acceptance is complete.

**Authority:** Owner-accepted DL-065. This clarification authorizes no SQL, database, Lab, runtime, rollout, deployment or Production activity.
