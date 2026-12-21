# V3-CAPABILITY-002-R1 — Correct independent-check coverage description

**Task ID:** V3-CAPABILITY-002-R1  
**Base branch:** `task/V3-CAPABILITY-002-exp0002-evidence-reconciliation` at review commit `138d67cca903c58163d8d2807012b6de040d2f4b`  
**Task branch:** `task/V3-CAPABILITY-002-R1-independent-check-description`  
**Owner:** Claude (append-only documentary correction); ChatGPT (independent verification)

## 1. Objective

Correct one narrow imprecision identified in the independent review of V3-CAPABILITY-002. The original report describes `exp0002_independent_check.py` as checking activity conditions `volume>0` and `count>=5`, but the source checks those conditions at different time positions.

## 2. Exact correction required

In `protocols/exp0002_independent_check.py`:

- `e=t+1`;
- `d.loc[e,'volume'] > 0` checks coin volume at the forward entry slot;
- `d.loc[t,'count'] >= 5` checks trade count at the signal slot.

The script does **not** check `d.loc[t,'volume'] > 0`, which is the signal-slot coin-volume condition in `exp0002_events.py`. It also does not validate the complete event-admission, eligibility, cooldown or purge logic.

Append a concise clarification as a new Channel B follow-up:

`handoffs/claude_to_chatgpt/V3-CAPABILITY-002-REPORT-2.md`

The addendum must state the exact time positions and the omitted signal-slot volume check. Do not edit or overwrite the original report.

## 3. Scope

- Documentation-only correction to the report's description of the independent-check script.
- Use the existing source at `1a30afb42492b73903478d6e3bc27190e9ffb636` as the source reference.
- The report-2 addendum is the only changed path.

## 4. Restrictions

- Do not change protocol source, tests, parameters, results, configuration or data.
- Do not run any protocol script, test, collector, real-data job or audit.
- Do not access Lab, databases, runtime, host, network, exchange, credentials, Production or private/untracked registry files.
- Do not open or materialize binary artifacts.
- Do not expand the review into protocol semantics, statistical validity or implementation proposals.
- Preserve the territory invariant and all existing governance/safety boundaries.

## 5. Acceptance criteria

- The exact checks at `e=t+1` and `t` are described correctly.
- It explicitly says signal-slot coin volume is not checked by the independent-check script.
- It does not imply full event-admission or eligibility verification.
- Original report remains unchanged.
- Only `V3-CAPABILITY-002-REPORT-2.md` is added.
- No scripts, tests, data or binary artifacts are executed or accessed.

## 6. Required verification and handoff

Verify the task branch HEAD before committing. Commit and push only this task branch. Report the source ref, commit SHA, changed path, exact correction and confirmation that no code/tests/data were run or accessed. Do not merge or publish to `development/v3-build` or `main`.
