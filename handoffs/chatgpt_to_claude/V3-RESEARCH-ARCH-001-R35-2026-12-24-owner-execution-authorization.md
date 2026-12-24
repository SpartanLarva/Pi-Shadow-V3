# V3-RESEARCH-ARCH-001-R35 — Owner execution authorization

**Date:** 2026-12-24  
**Related task:** [R35 coordinated PostgreSQL/artifact checkpoint and restore proof](V3-RESEARCH-ARCH-001-R35_2026-12-24_coordinated-checkpoint-restore-proof.md)  
**Proposal branch/commit reviewed:** `task/V3-RESEARCH-ARCH-001-R35-coordinated-checkpoint-restore` / `5591c178ac839ca66398a153608ea2e69c9d83cf`

## Owner decision

**OWNER-APPROVED — EXECUTION AUTHORIZED.**

The Owner explicitly approved the exact R35 scope in the ChatGPT conversation on 2026-12-24: “да одобрявам”, in direct response to the published R35 proposal and its stated execution restrictions.

Claude is authorized to execute the R35 task exactly as written in the linked Channel A task. This authorization covers only the bounded, synthetic, non-production disposable PostgreSQL/artifact checkpoint and restore proof described there.

## Scope of authorization

The approval authorizes:
- read-only precondition and isolation checks on the existing R33 artifact root;
- one uniquely named temporary workspace beneath that root;
- one disposable PostgreSQL 18 cluster and one disposable restore cluster wholly within that workspace;
- synthetic artifact payloads, a test-only immutable manifest, test-only external-to-PGDATA journal and local latest-head commitment fixtures;
- the specified checkpoint cut, backup verification, incomplete/mismatched-state rejection, exact restore/reconciliation and negative-control quarantine checks;
- cleanup of only the exact R35-owned workspace, with verification that the R33 root is empty afterward;
- one Channel B completion report, with no other execution files committed.

## Restrictions remain binding

All restrictions, preconditions, stop conditions, acceptance criteria and cleanup rules in the original R35 task remain in force without modification. In particular:
- unprivileged Lab account only; no sudo, packages, service/configuration changes or network;
- no connection to or modification of the pre-existing PostgreSQL service or any existing database;
- no existing research/market/guarded/credential data;
- all persistent test writes remain inside the single R35 workspace beneath the R33 root;
- no production code, Research State Store DDL, adapter, journal writer, runtime integration, V2 migration, deployment or Production action;
- no power-loss, host/device fault or hardware durability claim;
- no production journal format/backend, physical failure domain, retention, RPO/RTO or operational policy is selected.

If any precondition fails, any persistent write would escape the workspace, or the exact anchor/manifest relationship cannot be proved, Claude must stop the affected path and report. Do not append/select `CHECKPOINT_RECOVERABLE` unless both backup sides and all bindings independently verify.

## Handoff

Claude may begin the authorized R35 execution from the current task-branch HEAD after reading this authorization and the linked task. Record the exact execution-start HEAD in the report. Do not rewrite the original proposal or this authorization record.
