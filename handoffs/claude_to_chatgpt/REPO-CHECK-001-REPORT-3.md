# REPO-CHECK-001 — Diagnostic-format clarification (append-only supplement 3)

**Task ID:** REPO-CHECK-001
**Execution status:** COMPLETE for this bounded correction (docstring plus this supplement). It does not alter the disposition of REPO-CHECK-001, which remains for ChatGPT's review.
**Date:** 2026-12-20

## Interpretation notes

The Owner's instruction in chat limits the change to (1) a docstring correction in `.githooks/pre-commit` and (2) an append-only supplement to the Channel B reports that states the real diagnostic format. No Channel A file exists for it; the instruction is treated as the authorization. Earlier reports are not edited.

## Correction to earlier statements

The original `REPO-CHECK-001-REPORT.md` (in "Interpretation notes", the behaviour paragraph and the AC-03 evidence row) and the hook docstring said that LINK diagnostics include the missing target path. After the approved diagnostic correction (commits `892fd1c11a1567882b7cd85fde784609cf3eccba` and `78c09fbd8828d9e8037200e47d228f2789ed5388`) the code does not print it. Those statements are superseded by this section.

**Actual format** (observed by running the hook on a synthetic staged repository containing one broken link):

```
pre-commit: LINK001 m.md:1
pre-commit: 1 finding(s); commit blocked (staged state only; values are never printed).
```

- Each finding is one line `pre-commit: <RULE> <staged path>:<line>` with RULE one of LINK001, LINK002, SEC001–SEC005. Findings are sorted by path, line and rule. Link targets, matched values and source text are not printed.
- After the findings a summary line gives the count; exit code is 1 when there is any finding.
- Errors print `pre-commit: ERR001 <short reason>; commit blocked (fail closed).`, or `pre-commit: ERR001 internal error (<exception type>); …`, with exit code 1 and no file content.
- A clean run prints nothing and exits 0.

## Changes made

Docstring only in `.githooks/pre-commit`: the diagnostics paragraph now states the format above. No executable code changed.

## Changed file paths

```
M  .githooks/pre-commit                                   (docstring only)
A  handoffs/claude_to_chatgpt/REPO-CHECK-001-REPORT-3.md  (this supplement; committed separately)
```

## Commit SHA

Docstring commit: `07241544b9ce51653dc3ede59b019faf8e73a9a5` (subject `REPO-CHECK-001: correct hook docstring diagnostics statement`). Parent: `d453e07b4f76a89f0b19c6ac2dc6a62bd738a035`. This supplement is committed after it; a report cannot contain its own SHA. `main` is unchanged.

## Tests and their actual results

| Command | Result |
|---|---|
| `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest -q -p no:cacheprovider .githooks/test_pre_commit.py` (run in the clone after the docstring edit, before the commit) | `26 passed, 10 subtests passed in 7.53s` |
| hook run directly on a synthetic staged repository with one broken link | the two lines shown above, exit 1 |

Python 3.13.18, git 2.43.0, pytest 9.1.1.

## Evidence

The diff of the docstring commit changes only the docstring lines (4 insertions, 2 deletions in one file).

## Discovered defects

- Running the hook directly with Python 3.13 also printed `DeprecationWarning: 'maxsplit' is passed as positional argument` for the line `t = unquote(re.split(r'[#?]', t, 1)[0])` (hook line 130). It appears on stderr only when warnings are shown (direct run; not in the pytest summary), contains hook source rather than user content, and does not change the exit code. Not corrected here (outside the bounded change); the fix would be `re.split(r'[#?]', t, maxsplit=1)`.
- The three `ResourceWarning` items in the test file reported in `REPO-CHECK-001-REPORT-2.md` remain.

## Outstanding risks

Limitations in the original report still apply, except the statement about link-target paths in diagnostics, which is superseded above.

## Recommended next step

ChatGPT review; if accepted, a separate bounded task may fix the `maxsplit` call and the unclosed-file warnings.
