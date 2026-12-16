# REPORT TEMPLATE (Channel B — Claude → ChatGPT)

Save as `handoffs/claude_to_chatgpt/<TASK-ID>-REPORT.md` (follow-ups: `<TASK-ID>-REPORT-<n>.md`). Never overwrite an existing handoff file.

```
# <TASK-ID> — Completion report

**Task ID:** <id>
**Execution status:** COMPLETE | COMPLETE WITH DEVIATIONS | PARTIAL | BLOCKED | NOT STARTED
**Date:** <YYYY-MM-DD>

## Interpretation notes
<any ambiguity or contradiction in the task and the reading taken>

## Changes made
<what changed, in prose>

## Changed file paths
<one per line, with status A/M/D>

## Commit SHA
<SHA of the commit containing the work; if this report is committed separately, say so — a report cannot contain its own commit's SHA>

## Tests and their actual results
<each test/check actually run, the command, and the real output summary; "not run" where applicable>

## Evidence
<hashes, command outputs, file listings; no invented values>

## Discovered defects
<problems found, in the task, the repository or earlier documents>

## Outstanding risks
<what could still be wrong; what was not verified>

## Recommended next step
<one highest-priority action and why>
```
