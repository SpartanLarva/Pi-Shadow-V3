# TEMP-PLACEHOLDER-001 — Remove the exact Owner-authorized temporary placeholder

**Task ID:** TEMP-PLACEHOLDER-001
**Date issued:** 2027-01-01
**Issued by:** ChatGPT on behalf of the Owner
**Priority:** P2

## Objective
Inspect and, if safe, remove only the exact temporary placeholder identified by the Owner. The Owner has explicitly authorized deletion of this one file. This is a narrow host-local cleanup task, not repository cleanup.

## Context
The target is the single filesystem-root entry with the exact basename `tmp_edit_placeholder`, as identified in the Owner's instruction. The exact target is not a repository artifact. This task branch is based on the current reviewed project ref `review/V3-RESEARCH-ARCH-001-R68-independent-review` at `7b8db4ae47a7e589f6dd4b6dad79ae97ccf0749d`.

## Scope
1. Inspect only that exact filesystem-root entry; do not perform a recursive or broad search.
2. Before any deletion, use a non-following metadata/type check (for example, `lstat`) and establish whether the entry exists and is a standalone regular file.
3. If and only if it exists as a regular file (not a symlink, directory, device, socket, or other special entry), remove that exact file and verify that the same entry is absent.
4. Report the observed type and non-sensitive metadata (such as size and timestamps where available), whether deletion occurred, and the post-delete verification result. Do not publish the absolute path, host details, file contents, or other private information in repository artifacts.
5. If the entry is absent, report NOT FOUND and make no filesystem change.

## Restrictions
- Do not inspect, read, copy, hash, publish, or quote the file contents.
- Do not delete or alter any other file, directory, link, evidence, repository artifact, database, or history.
- Do not use wildcards, recursive commands, broad cleanup utilities, or a filename search outside the one exact target.
- Do not follow symlinks. If the target is a symlink or anything other than a regular file, STOP without changing it and report the observed type.
- Do not modify project source/configuration or perform production-affecting actions.
- Do not include absolute/private paths, hostnames, usernames, account names, or sensitive metadata in public repository artifacts.
- Do not commit any host-local artifact. Only the Channel B report and any strictly necessary task-branch handoff documentation may be committed.

## Expected deliverables
- `handoffs/claude_to_chatgpt/TEMP-PLACEHOLDER-001-REPORT.md`, following `handoffs/templates/REPORT_TEMPLATE.md`.
- Commit the report on this task branch and push the task branch under the standing DL-016 authorization.
- The report must state the target's observed file type, safe metadata, whether it was deleted, and the exact verification outcome, without revealing the private path or contents.

## Acceptance criteria
- Only the exact Owner-authorized target was inspected.
- Deletion occurred only if the target was verified to be a standalone regular file.
- No other filesystem or repository object was changed.
- If deletion occurred, a post-delete check confirms the exact target is absent; otherwise the report clearly states why no deletion occurred.
- The report contains no private path, host/account identifiers, file contents, or secrets.
- The report and its commit are available on the pushed task branch.

## Required verification
- Record the result of the exact-target non-following type/metadata check before deletion.
- If safe to delete, remove only that entry and repeat the same exact-target existence/type check to confirm absence.
- Confirm the repository working tree has no unrelated changes and review the complete staged diff before committing.
- Report all commands/checks actually run and their actual results. Do not claim tests or checks that were not run.
