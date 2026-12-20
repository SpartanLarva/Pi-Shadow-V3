# REPO-CHECK-001 — Lightweight staged-change pre-commit checks

**Task ID:** REPO-CHECK-001
**Date issued:** 2026-12-20
**Issued by:** ChatGPT (on behalf of / within scope approved by the Owner)
**Priority:** P2

## Objective

Implement a small local Git pre-commit hook that checks staged Markdown changes for broken repository-local links and scans added staged text lines for a bounded set of common credential patterns. The hook must fail closed on checker errors, never disclose matched credential values, and introduce no third-party dependency or CI infrastructure.

## Context

- Owner approved this exact bounded specification on 2026-12-20.
- Repository: `SpartanLarva/Pi-Shadow-V3`; target branch: `development/v3-build`.
- Starting HEAD when issued: `fc29d1e3d1d22f905b44a8364c04dc6d7a4e4918`.
- Existing `.gitignore` already excludes common local credential files (`.env`, key/certificate formats and credential/secret filenames); this task adds a staged-content check, not a replacement for those safeguards.
- No tracked `.github/` workflow, pre-commit configuration, hook directory, `scripts/` directory or dependency manifest for this purpose was present at the inspected starting tree.
- Follow `CLAUDE.md` and `PISHADOW_V3.md`, especially the public-repository restrictions and mandatory staged-diff review.
- This is a local developer safeguard only. It is not a security certification and is not guaranteed against intentional bypass (`--no-verify`).

## Scope

1. Add one executable hook at `.githooks/pre-commit`, implemented using the Python standard library only.
2. Document the single local activation command in the hook's adjacent concise usage comment or an existing appropriate developer document; do not create a broad new process document:
   `git config core.hooksPath .githooks`.
3. Inspect only staged changes:
   - Identify staged Markdown files and validate supported repository-relative local link targets against the Git index/commit candidate, including files added in the same commit.
   - Detect missing/deleted local targets. Resolve paths safely within the repository; do not follow paths outside it.
   - Do not make network requests or validate external URL availability.
   - Scan added lines from staged text changes for a documented, bounded set of common credential indicators: PEM/private-key headers, GitHub token formats, AWS access-key identifiers, Slack token formats, and suspicious assignments to credential fields such as `api_key`, `access_token`, `client_secret`, and `password`.
   - Keep patterns narrow enough to avoid treating obvious placeholders and documentation examples as credentials; add explicit positive and negative fixtures.
   - Diagnostics may include rule ID, path and line number only. Never print matched values or surrounding source text.
4. Add focused synthetic tests using temporary Git repositories/indexes or an equivalently isolated fixture. Tests must not modify project evidence or scan historical files.
5. Keep implementation minimal and deterministic. Use no third-party packages.

## Restrictions

- Do not modify Production, Lab, runtime services, databases, or production configuration.
- Do not access or modify any live system outside this repository.
- Do not scan or rewrite the full Git history or perform a repository-wide historical secret cleanup.
- Do not change files outside the narrowly required hook, its focused tests, and at most one existing developer-instructions file if activation instructions cannot reasonably live in the hook itself.
- Do not add GitHub Actions, CI, branch protection, required status checks, dependencies, a secret store, or a new framework.
- Do not print, log, persist, or include in reports any detected credential value.
- Do not automatically fix files, stage files, commit, push, amend, rebase, reset, or rewrite history.
- Do not change policy, architecture, approval gates, or Owner decisions.
- Do not classify the hook as comprehensive secret detection or claim it prevents deliberate bypass.
- Preserve all historical evidence and lineage.

## Expected deliverables

- `.githooks/pre-commit`
- Focused synthetic tests in the existing appropriate test area (prefer a single new test file; do not introduce a test framework dependency).
- A concise Channel B report at `handoffs/claude_to_chatgpt/REPO-CHECK-001-REPORT.md` describing changed paths, implementation behavior, exact commands run, results, limitations, and commit SHA.
- No changes to `main`.

## Acceptance criteria

- **AC-01:** Hook runs only against staged/index content; unstaged-only edits do not affect its result.
- **AC-02:** A valid local Markdown target passes.
- **AC-03:** A missing or deleted local Markdown target fails with a path-only diagnostic.
- **AC-04:** A valid target added in the same commit passes.
- **AC-05:** External URLs are ignored and no network request is made.
- **AC-06:** A synthetic credential fixture for each supported pattern family is detected.
- **AC-07:** Obvious placeholders and benign examples in the negative fixture set do not trigger findings.
- **AC-08:** A detected credential blocks the commit, and captured stdout/stderr contain no matched value or source-line excerpt.
- **AC-09:** Unexpected Git/index/read/parse errors fail closed with a concise non-sensitive diagnostic.
- **AC-10:** Paths containing spaces and non-ASCII characters are handled correctly.
- **AC-11:** The hook is deterministic, uses only the Python standard library, and makes no network calls.
- **AC-12:** Tests use isolated synthetic data and leave repository evidence/history untouched.
- **AC-13:** No CI, production, Lab, runtime, or `main` changes are made.

## Required verification

1. Review the current branch/ref immediately before writing; stop if the target branch moved unexpectedly or concurrent work conflicts with the target paths.
2. Run the focused synthetic test suite and report exact commands and actual results.
3. Exercise the hook through real staged Git fixtures, including staged-vs-unstaged behavior and same-commit added targets.
4. Verify a positive secret fixture is blocked and verify programmatically that its exact sentinel value is absent from all captured diagnostics.
5. Verify negative fixtures pass.
6. Verify no network access is attempted and no third-party dependency is imported.
7. Review the complete `git diff --cached` before committing. Use one logical commit with subject `REPO-CHECK-001: add lightweight staged pre-commit checks`.
8. Push only the task work to `development/v3-build` under the standing authorization; do not publish to `main`.
9. Return the Channel B report and exact final branch HEAD. Do not mark the task complete unless every acceptance criterion has evidence; list any deviation or limitation explicitly.
