# REPO-CHECK-001 — Completion report

**Task ID:** REPO-CHECK-001
**Execution status:** COMPLETE
**Date:** 2026-12-20

## Interpretation notes

- The task names starting HEAD `fc29d1e3d1d22f905b44a8364c04dc6d7a4e4918`; it is an ancestor of the real branch tip `d8286f8bf45950d9e51814ce19b1d6c660ea8025` (later documentation commits). The remote head was re-checked equal to the local head immediately before the source commit and before the push.
- The test file is placed next to the hook (`.githooks/test_pre_commit.py`): the repository has no existing test area for tooling, and the task allows a single new test file.
- "Path-only diagnostic" for missing links is read as: rule ID, Markdown path, line number and the missing target path; no surrounding text.
- Link scope: only Markdown files staged in the commit are checked. An unchanged Markdown file that links to a file deleted in this commit is not detected (see Limitations).

## Changes made

A stdlib-only Python hook and a focused synthetic test file. Nothing else was changed (no CI, no dependency, no documentation file; activation is documented in the hook's usage docstring).

Hook behaviour (everything is read from the Git index, never the working tree):

| Rule | Meaning |
|---|---|
| LINK001 | staged Markdown file links to a repository-local target absent from the index (missing or deleted; files added in the same commit count as present) |
| LINK002 | link resolves outside the repository; not followed |
| SEC001 | private-key block header (any `-----BEGIN … PRIVATE KEY-----`, including PGP block) |
| SEC002 | GitHub token formats (`ghp_/gho_/ghu_/ghs_/ghr_` + 36 characters; `github_pat_` fine-grained form) |
| SEC003 | AWS access-key identifier (`AKIA`/`ASIA` + 16 characters) |
| SEC004 | Slack token formats (`xox[abprs]-…`, `xapp-…`) |
| SEC005 | `api_key`, `access_token`, `client_secret`, `password` assigned a quoted value of 12+ non-space characters, or an unquoted token-like value of 16+ characters |
| ERR001 | any Git, index, read, UTF-8 decode or internal error; blocks the commit (fail closed) |

Link parsing ignores external URL schemes, `//` and `/`-rooted links, `#anchor`-only links, fenced code blocks and inline code spans; `#fragment` and `?query` are dropped, percent-encoding and `<…>` targets are handled, anchors are not validated. Secret scanning reads only added lines of the staged diff (`-U0`) and applies a placeholder filter (for example values containing `example`, `your`, `xxxx`, `redacted`, `changeme`, placeholder markers such as `<…>`, `${…}`, `...`, or with five or fewer distinct characters). Output is sorted and deterministic. Diagnostics contain only the rule ID, path, line number (and the link target path for LINK rules); matched values and source text are never printed. No network call, no file written, nothing staged, fixed or committed by the hook. Activation: `git config core.hooksPath .githooks`.

## Changed file paths

```
A  .githooks/pre-commit            (mode 100755)
A  .githooks/test_pre_commit.py
A  handoffs/claude_to_chatgpt/REPO-CHECK-001-REPORT.md   (this report; committed separately)
```

## Commit SHA

Work commit (hook and tests), subject `REPO-CHECK-001: add lightweight staged pre-commit checks`: `a2a2c1840d7a9ad58811c3dff172a18a3ed7d81c`, pushed to `development/v3-build`. This report cannot contain the SHA of its own commit; it is committed separately afterwards and its SHA is the branch head. `main` is unchanged at `33539df3df07e23677f595a26a7f7ab9a1d2b0b7`.

## Tests and their actual results

| Command | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider .githooks/test_pre_commit.py` | 26 passed, 10 subtests passed |
| `PYTHONDONTWRITEBYTECODE=1 python3 .githooks/test_pre_commit.py` | Ran 26 tests, OK |
| hook run on its own staged files (`.githooks/pre-commit`) | exit 0, no output |
| real commit of the work through the activated hook (`core.hooksPath` set locally) | exit 0 (hook ran and allowed it) |

Environment: Python 3.13.18, git 2.43.0, pytest 9.1.1. Each test builds its own temporary Git repository with a scrubbed `GIT_*` environment; the project repository and its history are not read by the tests.

## Evidence

| AC | Evidence (test) |
|---|---|
| AC-01 | `test_unstaged_break_ignored`, `test_staged_break_fixed_only_in_worktree_still_fails`, `test_staged_secret_removed_in_worktree_still_fails`, `test_commit_dash_a_uses_its_own_index`, `test_only_added_lines_are_scanned` |
| AC-02 | `test_valid_target_passes` (file, fragment/title and directory targets) |
| AC-03 | `test_missing_target_fails_path_only` (output has no line text), `test_target_deleted_in_same_staged_change_fails` |
| AC-04 | `test_target_added_in_same_commit_passes` |
| AC-05 | `test_external_and_special_links_ignored_no_network`: a `sitecustomize` hook makes any socket connect/`getaddrinfo` write a marker file; marker absent, exit 0 |
| AC-06 | `test_each_family_detected` (one fixture per rule SEC001–SEC005) and `test_other_families_variants` (OPENSSH key, fine-grained GitHub token, `ASIA` key, unquoted `client_secret`, JSON-style `access_token`) |
| AC-07 | `test_negative_fixtures_pass` (17 placeholder and benign lines; exit 0 and empty stderr) |
| AC-08 | `test_output_never_contains_value_or_excerpt`: a real `git commit` is blocked; captured stdout+stderr contain none of the sentinels, the 36-character body, or the surrounding words; nothing committed |
| AC-09 | `FailClosedTests`: not a repository, corrupt index, git not runnable, invalid UTF-8 Markdown, unmerged index; each exits 1 with `ERR001 … fail closed` and no content |
| AC-10 | `test_spaces_and_non_ascii_paths` (spaces and Cyrillic in both the Markdown path and the target, raw `<…>` and percent-encoded forms; missing variant reports the exact path); the SEC002 path with spaces and Cyrillic in AC-08 test |
| AC-11 | `test_stdlib_only_and_no_network_modules` (AST import check: only `os`, `posixpath`, `re`, `subprocess`, `sys`, `urllib.parse`), `test_deterministic_and_ordered` |
| AC-12 | all fixtures are synthetic temporary repositories; `test_hook_is_executable_and_leaves_repo_untouched` (status and index bytes unchanged after a run) |
| AC-13 | diff of the work commit is the two `.githooks` files; no CI, production, Lab, runtime or `main` change |

Credential-looking fixtures are assembled at run time from fragments, so neither the hook nor the test file contains a matching literal; the hook accepted its own staged files.

Informational measurement (read-only, current index, `history/` excluded, not a test): the link check over 119 tracked Markdown files reported 1 finding: `CURRENT_STATE.md` line 16 links to `reviews/REPO-IMPORT-001-FIX-02-INDEPENDENT-REVIEW.md`, which is not in the index. Not fixed (out of scope).

## Discovered defects

- Pre-existing broken link in `CURRENT_STATE.md` (line 16), described above. With the hook activated, the next commit that stages `CURRENT_STATE.md` will be blocked until that link is corrected.

## Outstanding risks

- Local safeguard only: it is not active until `git config core.hooksPath .githooks` is run in a clone, and `--no-verify` bypasses it. It is not comprehensive secret detection; formats outside the listed families, short or low-entropy values, and values split across lines are not detected, and the placeholder filter could in principle suppress a real value that contains a placeholder word.
- An unchanged Markdown file that links to a file deleted in the same commit is not detected; anchors, `/`-rooted links, and links inside code are not validated.
- Added lines of non-UTF-8 text are decoded with replacement before scanning; binary files are not scanned.
- The local `core.hooksPath` setting was applied only in this working copy (an untracked local configuration); no repository setting on GitHub was touched.

## Recommended next step

ChatGPT independent review. Separately, the Owner or a documentation task may correct the broken link in `CURRENT_STATE.md` before the next state-document update.
