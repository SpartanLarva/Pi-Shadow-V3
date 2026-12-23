# V3-RESEARCH-ARCH-001-R21 — Ubuntu POSIX durability and coordinated checkpoint tests

**Task ID:** V3-RESEARCH-ARCH-001-R21  
**Date issued:** 2026-12-23  
**Issued by:** ChatGPT (on behalf of the Owner)  
**Priority:** P0

## Objective

Use Claude's available Lab access to establish the actual target-host/filesystem facts and execute isolated, non-production tests for the R20 POSIX publication/durability requirements and, where the installed tooling permits, a disposable PostgreSQL + artifact checkpoint/restore proof of concept. Return reproducible evidence and explicit PASS / FAIL / NOT VERIFIED results. Do not substitute a different host or filesystem for the Owner-confirmed Ubuntu 26.04 LTS target.

## Context

- Canonical repository: `SpartanLarva/Pi-Shadow-V3`.
- Base R20 review: `review/V3-RESEARCH-ARCH-001-R20-physical-risk-closure` at `e580d1ec5ed52ecedf1bf77fb87d75baf5e7a642`.
- R20 physical risk closure: `reviews/V3-RESEARCH-ARCH-001-R20-PHYSICAL-RISK-CLOSURE.md`, especially §§6–7, 13–18.
- Owner-confirmed target topology: Pi Shadow research system on one computer; bots run on a separate computer.
- Owner-confirmed target OS: Ubuntu 26.04 LTS.
- PostgreSQL is the selected Research State Store engine (DL-033); immutable derived artifacts are separately managed files.
- R18 logical artifact contract is Owner-accepted (DL-034).
- DL-016 authorizes routine non-production tests within scope. The Owner's latest instruction in this session specifically directs Claude, who has Lab access, to perform the tests. This task grants a narrow, task-specific allowance for temporary isolated test files/processes and a disposable local PostgreSQL test cluster in Lab solely for these tests. It does NOT authorize changes to existing Lab data, services, configuration, installed packages, V2, Production or any persistent environment state.

## Scope

### Phase 0 — read-only target identification

1. Read the current R20 and the relevant governance decisions.
2. Inspect Lab read-only to determine whether it is the actual intended Ubuntu 26.04 LTS research host. Record OS release, kernel, filesystem type, source volume, mount point/options and storage layer for the candidate artifact location.
3. Identify whether the candidate staging and final paths can be created on the same filesystem. Do not assume ext4.
4. Inventory (read-only) available relevant tools and versions: Python/compiler if needed, PostgreSQL server/client/initdb/pg_basebackup or equivalent, and filesystem utilities.
5. If Lab is not the actual target Ubuntu 26.04 LTS host, or the intended target filesystem cannot be identified, do NOT present tests on another environment as target-host proof. Report the exact mismatch and stop the corresponding target-host tests.

### Phase 1 — isolated POSIX durability/publication tests

Only on the identified target filesystem and inside a newly created isolated scratch directory that contains no pre-existing user/project data:

1. Verify staging and final locations are on the same filesystem/device.
2. Test the intended Linux no-overwrite primitive: prefer `renameat2(RENAME_NOREPLACE)` where supported. Test a regular-file `link(staging, final)` + `unlink(staging)` fallback only if the preferred primitive is unsupported and hard-link semantics are supported on the actual filesystem. Never use ordinary overwriting `rename(2)` as a no-overwrite substitute and never silently fall back to it.
3. Race concurrent independent publishers against the same final name. Acceptance: exactly one publisher succeeds; losers receive an explicit EEXIST/conflict; winner bytes remain unchanged; no overwrite occurs.
4. Test atomic visibility with concurrent readers during publication. Acceptance: reader sees either no final object or a complete object whose length/digest is correct; never a partial final object.
5. Exercise the required durability ordering: write staging bytes, fsync the file, publish with the selected no-replace primitive, fsync the containing directory, then read back and verify digest/length.
6. Test controlled process interruption at meaningful boundaries (before file fsync, after file fsync but before publication, after publication before directory fsync, after directory fsync). Record exactly what is observed after restart. A process-kill test MUST NOT be described as proof of power-loss durability.
7. Verify digest/length after a controlled process restart.
8. Preserve raw local test logs as needed for evidence, but sanitize all public repository output: no private hostnames, usernames, internal addresses, mount source paths, personal paths, secrets or private configuration.

### Phase 2 — disposable PostgreSQL + artifact checkpoint/restore proof of concept

This phase is conditional on suitable PostgreSQL tools being already available and an isolated disposable cluster being feasible without root, package installation, or touching an existing service/database.

1. Create a temporary disposable PostgreSQL cluster in the scratch area, using an isolated port/socket and temporary WAL/archive paths. Do not connect to, inspect or modify any existing Lab database/service.
2. Create only synthetic test rows and synthetic immutable artifact files. No market data, credentials, guarded data or V2 records.
3. Implement a small test-only harness (not production code) that:
   - establishes a documented database snapshot/recovery anchor;
   - captures the complete synthetic artifact generation inventory with digest and byte length;
   - persists and verifies the manifest before creating a PREPARING checkpoint record;
   - produces the disposable database and artifact backups;
   - marks the checkpoint RECOVERABLE only after both sides and their bindings verify;
   - restores both sides into a fresh disposable location and checks that every finalized metadata reference resolves to the exact restored immutable generation/digest/length.
4. Inject controlled interruption/failure before manifest completion, after PREPARING, after only one backup side completes, and before the RECOVERABLE transition. Acceptance: none of these incomplete states is selectable/reported as recoverable.
5. Verify the complete checkpoint can be restored and reconciled. Record any limits of the selected proof-of-concept method; do not imply that this selects the final backup product, WAL/PITR architecture, RPO/RTO or operational policy.
6. If the necessary tooling is absent or the proof of concept would require installation, root access, existing DB/service changes, or an Owner-reserved decision, stop this phase and report BLOCKED with the exact prerequisite. Do not install packages or alter system configuration.

## Restrictions

- No Production code/configuration, deployment or production-affecting actions.
- No changes to existing Lab files/data, existing PostgreSQL databases/services, system configuration, installed packages, V2, exchange/network services or credentials.
- The only Lab writes permitted are newly created isolated temporary test files/processes and a disposable local PostgreSQL cluster created for this task. Do not write into an existing project/data directory. Do not overwrite pre-existing paths. Preserve evidence; remove only scratch material created by this task if safe and document any retained temporary material.
- No root/sudo escalation. If a test requires elevated privileges, stop and report.
- No DDL or implementation of the actual Research State Store; no production adapter code; no schema selection.
- No bot export implementation or direct bot-host access.
- No destructive cleanup of existing data, no history rewrite, no secret publication, no raw market data, no guarded data.
- Do not select or claim final filesystem/backend/backup architecture. Tests provide evidence only.
- Public repository output must follow PISHADOW_V3.md §6 redaction rules. Do not publish hostnames, usernames, internal addresses, mount source/device paths, private directory paths, secrets or raw environment dumps.

## Expected deliverables

1. A sanitized Channel B report: `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R21-REPORT.md`.
2. If useful, a sanitized evidence summary under the existing `reviews/` structure; do not add a new evidence registry or persist raw logs publicly.
3. Exact commands/scripts or pseudocode sufficient for ChatGPT to reproduce the tests, with private paths and host identifiers replaced by neutral placeholders.
4. Test matrix with PASS / FAIL / NOT VERIFIED / BLOCKED per acceptance criterion.
5. Commit(s) on this task branch only. No changes to `main` or `development/v3-build`.

## Acceptance criteria

- Actual target host identity is established from direct OS evidence, and explicitly matched (or not matched) to Ubuntu 26.04 LTS.
- Actual candidate filesystem/mount characteristics are established without assuming a filesystem.
- No-overwrite publication behavior is tested with the exact primitive used; standard `rename(2)` is not accepted as no-overwrite.
- Concurrent publication and reader visibility tests produce recorded, reproducible outcomes.
- File/directory fsync ordering and controlled interruption observations are recorded with honest durability limitations.
- Read-back digest/length checks are recorded.
- If Phase 2 is feasible, the checkpoint protocol's manifest-before-record and RECOVERABLE-last ordering is exercised with injected failure points and a successful disposable restore.
- If either phase cannot safely run, the exact blocker is reported; no substitute environment is misrepresented as target proof.
- No existing Lab/Production/V2/database/configuration state is changed.
- Public evidence is sanitized and the full diff is reviewed before commit.

## Required verification

- Record command, tool/version, exit status and concise real output for every test.
- Record filesystem identity and mount characteristics in sanitized form.
- Demonstrate exactly one winner in the concurrent no-overwrite test and unchanged winner digest.
- Demonstrate no partial final object was observed during reader stress.
- Record fsync and interruption test matrix, clearly distinguishing process interruption from power-loss testing.
- Record PostgreSQL version and exact disposable-cluster method if Phase 2 runs.
- Demonstrate failure injection leaves incomplete checkpoints non-recoverable and successful checkpoint restores with all references reconciled.
- Run a public-repository privacy scan on every changed file and inspect the complete diff.
- Update `CURRENT_STATE.md` and `NEXT_ACTIONS.md` only with verified facts and the actual remaining gate. Do not change `DECISION_LOG.md` unless an actual Owner decision has been made.
