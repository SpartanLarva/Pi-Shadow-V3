# V3-FOUNDATION-003 — Controlled sanitized transfer of missing V3 source files

**Task ID:** V3-FOUNDATION-003
**Date issued:** 2026-12-19
**Issued by:** ChatGPT under the Owner's explicit approval in the current session
**Priority:** P0
**Working branch:** development/v3-build
**Expected starting HEAD:** 47f28439f56a43863312ab28c866e663743159de
**Depends on:** V3-FOUNDATION-002 and its PARTIAL report

## Objective

Continue the V3 source transfer by publishing the missing V3-owned source, tests, operational definitions and essential documentation as **sanitized copies** where the only publication blocker is a private Lab path or account/host identifier. The Owner has explicitly approved this controlled sanitization approach.

This task does not authorize edits to the Lab originals. It does not authorize publication of secrets, credentials, personal/account activity records, raw market data, private data, production state, internal network identifiers, or binary result datasets.

## Owner authorization and exact boundary

The Owner approved:
- sanitizing copies of necessary excluded V3 files;
- retaining an auditable SHA-256 mapping from each exact Lab original to its published sanitized copy;
- recording exactly what was changed and why;
- preserving the Lab source unchanged.

This is not approval to:
- alter or commit any original file on Lab;
- publish actual secrets, credentials, personal/account records, internal IPs/hostnames or raw data;
- modify scientific definitions, algorithms, experiment protocols, thresholds, results, statistical logic, data values or historical evidence;
- change architecture, persistence, data ownership, service state or production;
- delete any of the three Lab-side temporary items reported by V3-FOUNDATION-002 (path list, archive, hash list). Leave them untouched.

## Source and target

- Source: the Lab-local V3 repository/worktree inspected for V3-FOUNDATION-002.
- Target: public repository `SpartanLarva/Pi-Shadow-V3`, branch `development/v3-build`.
- Starting target HEAD: `47f28439f56a43863312ab28c866e663743159de`.
- Do not create another branch. Do not modify or push to `main`.
- Re-read the remote branch head immediately before writing. If it differs from the expected HEAD, stop before any write and report the observed head; do not overwrite or rebase concurrent work.

## Files to prioritize

Use the exact exclusion inventory in `handoffs/claude_to_chatgpt/V3-FOUNDATION-002-REPORT.md` as the candidate list. Prioritize the following V3-owned source and operational dependencies:

1. Data contract:
   - `data_contract/loader.py`
   - `data_contract/build_classification.py`
   - `data_contract/build_symbol_month_contract.py` (or its exact Lab-relative path)
   - `data_contract/test_access_policy.py`
2. Registry implementation and guard:
   - `registry/register_hypothesis.py`
   - `registry/test_loader_guard.py`
   - inspect `registry/hypotheses.jsonl` only to determine its role and sensitivity. Do not publish it if it contains private/account data, a private path, non-public research records, or if its sanitization would break a frozen hash/lineage contract. Do not rewrite tests or invent a replacement fixture to bypass that dependency.
3. Collectors and operational definitions:
   - V3-native exchangeInfo collector source;
   - its systemd service unit and README/documentation;
   - other V3-native collector source files needed to understand the existing V3 data path.
   - The existing timer file is already in GitHub; do not overwrite it.
4. Essential V3 documentation:
   - `docs/V3_PHASE_1B_LEDGER.md`;
   - the V3 incident/change record `docs/incidents/2026-12-08-holdout-metadata-read.md`, only if a faithful sanitized derivative can preserve its evidential meaning and provenance;
   - other source documentation required to operate or interpret the above components.

After those dependencies, include other excluded V3-owned executable Python source and non-historical technical documentation from the report when they can be sanitized under the same narrow rules without changing scientific semantics. Do not spend this task on excluded logs/results merely to maximize the file count.

## Sanitization rules

1. Work from read-only Lab originals. Create sanitized copies only in an isolated staging/workspace outside the Lab worktree. Never edit, rename, delete, commit, reset, clean, stash or reconfigure Lab.
2. First inspect each candidate and classify it:
   - `PATH_HOME`, `PATH_DATAROOT`, `PATH_HOME_DATAROOT`: private absolute path references;
   - `ACCOUNT_NAME` / `DATAROOT_ACCOUNT`: account/bridge identity references;
   - other content requiring exclusion.
3. For source/configuration files, make the smallest possible substitutions limited to machine-specific path/account literals. Prefer an existing documented configuration/environment mechanism if one already exists in the source. Do not introduce a new configuration framework or persistence mechanism.
4. A replacement must not silently point to a made-up path or change scientific behavior. If a safe path substitution cannot preserve intended semantics, do not publish that file; report the exact reason and the minimum Owner decision required.
5. For prose documentation, replace only the identifying literal with a neutral description (for example, “the configured research-data root” or “the Lab service account”) and clearly label the copy as sanitized where necessary. Preserve dates, event sequence, technical facts and evidential qualifications.
6. Do not sanitize historical result logs, audit records, access logs, registry event records or data-bearing outputs when doing so would alter evidence or conceal who/what was recorded. In particular, do not publish `registry/access_log.jsonl`. Keep such records excluded and identify them in the report.
7. Do not publish any file containing credentials, tokens, private keys, internal IPs/hostnames, account balances, trading positions, raw market data, personal data or other private records, even after path-only sanitization.
8. Do not change algorithms, scientific semantics, thresholds, protocol definitions, data rows, timestamps, identifiers or test expectations. If a path reference is embedded in a hash-frozen fixture or historical lineage, stop that file and report it rather than changing the fixture.
9. Do not overwrite any existing GitHub path. If the original relative path is free, preserve it for the sanitized copy. If the path already exists with different content, do not invent a parallel name; report the conflict for independent review.
10. Keep original Lab files byte-for-byte unchanged.

## Integrity and lineage

For every candidate inspected, report:
- Lab-relative path;
- source status (committed, modified, untracked or ignored);
- source byte size;
- original Lab SHA-256;
- disposition (sanitized and transferred / excluded / deferred);
- for each transferred sanitized copy: published SHA-256 and byte size;
- exact transformation description (old value must never be printed; describe only the category and replacement);
- confirmation that no other content changed.

For every sanitized file, independently verify:
- original SHA-256 against the Lab-side source;
- published SHA-256 after sanitization;
- a diff between original and sanitized copy showing only the approved path/account-literal substitutions;
- no secrets, private data, internal network identifiers or raw market data in the published copy.

Keep the mapping in the Channel B report. Do not add a separate permanent manifest file unless an existing project mechanism explicitly requires it. Do not claim byte identity for sanitized copies.

## Validation

- Re-read the complete staged diff before commit.
- Verify that all changed lines are limited to the approved sanitization.
- Run safe, non-production tests in an isolated copy only. Do not run tests on Lab if they may write there.
- Re-run the ledger test suite only if its exact required fixture is available without publishing or altering that fixture. Otherwise report the two known fixture-dependent tests as BLOCKED/NOT RUN; do not fabricate a fixture.
- Run targeted import/syntax checks for transferred code where dependencies permit. Record exact commands and actual results.
- Verify `history/v3-baseline/` remains unchanged.
- Verify `main` remains unchanged at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.
- Verify Lab worktree status and HEAD remain unchanged from the baseline recorded in V3-FOUNDATION-002. Do not remove the three temporary items.
- Do not claim that GitHub alone can run the complete V3 pipeline while raw data and deliberately excluded records remain external.

## Restrictions

- No sudo, no production access, no production-affecting actions.
- No changes to Lab, V2, databases, services, processes, schedules or environment settings.
- No edits to existing GitHub files or historical baseline.
- No architecture changes, refactors, dependency upgrades, migrations or changes to scientific logic.
- No deletion, rewriting or normalization of historical evidence.
- If a file cannot be safely sanitized within these rules, skip that file and continue with other independent safe candidates. If a real policy/architecture decision is needed, stop that file and report it.

## Deliverables

1. Sanitized copies of the prioritized safe V3 source, tests, operational definitions and essential documentation, committed on `development/v3-build`.
2. Channel B report at the new path:
   `handoffs/claude_to_chatgpt/V3-FOUNDATION-003-REPORT.md`
   Do not overwrite the V3-FOUNDATION-002 report.
3. The report must include:
   - starting and resulting branch HEADs;
   - every candidate inspected and its disposition;
   - original and sanitized SHA-256 values and byte sizes for each transferred sanitized copy;
   - exact, non-sensitive descriptions of transformations;
   - exclusions/deferred files and reasons;
   - diff/security review results;
   - actual tests/checks and results;
   - confirmation Lab, main, Production and history baseline were not modified;
   - remaining dependencies and whether the loader/collector/ledger paths are now inspectable from GitHub.
4. Commit the source changes first, then the report in a separate commit. State the source commit SHA in the report; do not put the report's own commit SHA inside itself.

## Acceptance criteria

- Each published sanitized file has a verified original-to-published SHA-256 mapping.
- Its diff contains only the approved machine-specific path/account-literal substitutions.
- No secrets, private data, internal network identifiers, raw market data or prohibited records are published.
- Core V3 loader/builders, safe registry code, collector/service definitions and Phase 1B documentation are transferred where safe; every untransferred candidate is accounted for.
- No existing GitHub file, `history/v3-baseline/`, Lab, `main` or Production is modified.
- All test claims are supported by actual runs.
- The report is published on this branch and the task stops for ChatGPT's independent review.

## Handoff

Execute only this controlled sanitization/transfer task. Do not begin implementation, refactoring or production work afterwards. Stop after publishing the Channel B report for independent ChatGPT review.
