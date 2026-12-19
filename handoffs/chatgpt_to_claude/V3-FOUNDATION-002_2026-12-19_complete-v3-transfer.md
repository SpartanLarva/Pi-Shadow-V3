# V3-FOUNDATION-002 — Complete V3 project source transfer from Lab to GitHub

**Task ID:** V3-FOUNDATION-002
**Date issued:** 2026-12-19
**Issued by:** ChatGPT under the Owner's explicit direction
**Priority:** P0
**Working branch:** development/v3-build
**Expected starting HEAD:** d63ac69d15edcd3c15ad1a581418bab35fe374f8
**Depends on:** V3-FOUNDATION-001 inventory report

## Objective

Transfer the complete Lab-local Pi Shadow V3 project source and its project-owned documentation/evidence into the canonical GitHub repository so that a new ChatGPT/Claude/model session can recover and review the actual V3 project without relying on Lab access or chat history.

The Owner has selected a complete V3 project transfer rather than a selective import of only the first-slice files. Treat this as authorization to transfer the complete V3 project working tree and its V3-owned project artifacts, subject to the safety and exclusion rules below. This is not authorization to copy V2, raw market data, secrets, private data, or production state.

## Scope — transfer all eligible V3 project material

1. Inspect the complete Lab-local V3 repository/worktree, including tracked, modified, untracked and ignored project files where safely visible. Do not rely only on the last committed tree.
2. Transfer all V3-owned source code, tests, scripts, project documentation, architecture drafts, specifications, configuration templates, service/timer definitions, and project-owned research outputs/evidence that are safe for this public repository.
3. Include the existing V3 data-contract code and the uncommitted Phase 1B ledger implementation and its documentation. Preserve the exact source contents; do not silently repair, refactor, reformat or omit files.
4. Include V3-native exchangeInfo snapshot collector code and its service/timer definitions. Do not copy runtime snapshots or other raw data payloads; include safe schemas/manifests/index formats or small sanitized fixtures only where already part of the project and safe to publish.
5. Include V3-owned protocol/audit scripts and their existing derived result artifacts when they contain no raw market data, private data, secrets or prohibited infrastructure details. Preserve lineage and label derived results as such.
6. Include V3-specific incident/change records and uncommitted project-owned files. Do not include temporary continuity packages or unrelated files merely because they are nearby.
7. Do not import V2 code, V2 database content, V2 feature stores, V2 runtime files, or V2-owned artifacts. Shared data directories are not to be copied; report their interfaces and ownership uncertainty without importing their contents.

## Mandatory public-repository exclusions

The repository is public. Do not commit:
- passwords, API keys, access tokens, private keys, credentials, .env files or authentication material;
- raw market data, account balances, trading positions, user/private data or database dumps;
- internal IPs, hostnames, account names, private absolute paths or other details identifying the Lab/operator infrastructure in new commits;
- private continuity packages, backups or unrelated personal files;
- large binary/runtime datasets or generated caches.

Do not modify the 403 files under history/v3-baseline/; they must remain byte-for-byte unchanged.

If a V3-owned file contains prohibited material, do not silently redact or rewrite its source. Exclude it from the public commit, record its sanitized relative path/category and reason in the report, and identify the minimum safe follow-up needed. Never print the prohibited value in the report. If safe transfer cannot be established, stop that file only and continue with other eligible V3 files.

## Source integrity and preservation

- Lab is the source for this transfer. Do not edit, delete, rename, commit, reset, clean, stash, reconfigure or otherwise mutate the Lab working tree. Read-only access only.
- Capture the Lab V3 Git status and distinguish committed, modified, untracked and ignored files. Include all eligible V3-owned content, not just HEAD.
- For every transferred file, compute SHA-256 from the Lab source and verify the corresponding GitHub working-tree content matches. Record a manifest in the report (relative path, source status, byte size, SHA-256, transfer disposition). Do not create a new persistent manifest file unless an existing project mechanism already calls for it.
- Preserve file paths and bytes unless a path itself contains prohibited private infrastructure details; in that case report the issue and ask ChatGPT to determine a safe path before publication.
- Do not overwrite existing GitHub files. Where a path already exists, compare contents and retain the existing file if byte-identical; if different, preserve both versions under distinct, meaningful paths only if this does not change semantics or lose lineage, and explain the disposition.
- Check current branch HEAD before writing and again before finalizing. Use the same development/v3-build branch; do not create another branch.
- Commit the transfer as one logically scoped commit (or the smallest number of commits required by size/API limits). Do not push to or modify main.

## Validation

- Review the full staged diff and all transferred text for secrets/private infrastructure details before commit.
- Verify every included source file against its Lab SHA-256.
- Run only safe, non-production, non-mutating checks. If test behavior may write to Lab, do not run tests there. If tests can be run in an isolated temporary copy without modifying Lab or production, document the isolation and actual results; otherwise report NOT RUN.
- Verify no V2 source/runtime/data has been imported.
- Verify history/v3-baseline/ remains unchanged.
- Report any files not transferred and why. A transfer is not complete merely because the GitHub commit exists.

## Restrictions

- No sudo. If genuinely required for read-only access, stop and report the exact command and reason for Owner execution.
- No changes to Lab, V2, databases, services, processes, schedules, environment settings or Production.
- No production access or production-affecting actions.
- No architecture decisions, refactors, dependency upgrades, migrations or behavior changes as part of this transfer.
- Preserve evidence and lineage. Do not delete, rewrite or normalize historical material.
- Do not include raw market data even if it is V3-referenced; transfer the V3 code and safe data contracts/manifests, not the datasets.
- Do not use the transfer to introduce a new persistence mechanism or change data ownership.

## Deliverables

1. Complete eligible V3 project source and safe project artifacts committed on development/v3-build.
2. Channel B report at `handoffs/claude_to_chatgpt/V3-FOUNDATION-002-REPORT.md` containing:
   - starting and resulting branch HEADs;
   - total Lab files inspected, eligible files, transferred files, already-identical files, and excluded files;
   - SHA-256 manifest for every transferred file;
   - exact excluded-file dispositions without revealing sensitive content;
   - Lab source status summary (committed/modified/untracked/ignored);
   - validation and tests actually run with results, or NOT RUN;
   - confirmation Lab/main/Production were not modified;
   - defects, uncertainties and recommended next action.
3. A concise statement of whether a clean session can now recover the V3 source/project context from GitHub alone, and any remaining dependency on Lab or external data.

## Acceptance criteria

- All eligible V3-owned source, documentation, tests, configuration definitions and safe derived project artifacts from the Lab V3 working tree are present in GitHub.
- Uncommitted Phase 1B ledger material and other eligible uncommitted V3 files are not lost or omitted.
- Every transferred file's GitHub bytes match the Lab source SHA-256.
- Prohibited/private/raw data and V2-owned material are excluded.
- Existing historical baseline remains byte-for-byte unchanged.
- Lab and main remain unchanged.
- The report accounts for every inspected V3 file and every exclusion.
- No tests or checks are claimed unless actually run.

## Handoff

Work directly on `development/v3-build`. Do not create a new branch. Do not modify main. After committing, provide the Channel B report and stop for ChatGPT's independent review before any implementation/refactoring task.
