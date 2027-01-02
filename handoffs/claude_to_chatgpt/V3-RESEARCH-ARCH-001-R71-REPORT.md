# V3-RESEARCH-ARCH-001-R71 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R71
**Execution status:** COMPLETE WITH DEVIATIONS (acceptance criteria 1–10 are met on the evidence below; the one deviation is that the state documents were not updated, because the task restricts the change set to one file; independent review NOT VERIFIED)
**Date:** 2027-01-02

## Interpretation notes
- Execution base: the R70 task branch tip `9d394efcab44e263c789b11892bd5bc8ed475037` (it carries the Channel A file and the state-document records on top of the task's stated base `d0018d8bb71c6fe7cda84a641fa46b7911a53c7e`). The task names no branch; the work is on `task/V3-RESEARCH-ARCH-001-R71-L2-UNICODE-VALIDATION-CORRECTION`, created from that tip. The R70 branch itself is not modified.
- "Unicode scalar validity" of the envelope is implemented as rejection of the surrogate range U+D800–U+DFFF in every decoded string and member name. The task's own wording ("lone surrogate code points … including escaped forms") is taken as the whole requirement; no other code point is rejected envelope-wide.
- The noncharacter rule is applied in `_validate_semantic` (the existing semantic string stage, where NFC and control characters are already checked), so it applies to `semantic` string values only. `_load_envelope` alone does not run that stage, as before; the tests call the stage explicitly.
- Member names in `semantic` stay restricted to the ASCII profile by the existing member-name rule, so the noncharacter rule is not applied to member names.
- The R70 independent review and the R70 addendum are preserved; R70 stays PARTIAL / NOT ACCEPTED. Nothing in R71 changes or retroactively satisfies R70 criterion 9.

## Changes made
1. `_parse_raw()` now calls a new `_check_unicode_scalars()` on the parsed document. It walks every string value and every object member name, at any depth, in `semantic` and in `non_semantic`, and rejects any code point in U+D800–U+DFFF. Python's JSON decoder joins a valid escaped surrogate pair into one supplementary-plane scalar value, so valid pairs are accepted; lone halves, reversed pairs and split pairs are rejected. Duplicate-member, invalid-JSON and non-finite-constant rejection are unchanged and the number lexemes are still kept as raw text.
2. New `_is_noncharacter()` (U+FDD0–U+FDEF and xFFFE/xFFFF in planes 0–16) and a new assertion in `_validate_semantic()` string branch that rejects any noncharacter. NFC and C0/C1 control checks are unchanged.
3. Six new tests: lone surrogates at every depth, in both sections, in member names of both sections and through the semantic-only loader; a valid escaped pair (value, non_semantic member name, U+10000 and U+10FFFF boundaries, canonical UTF-8 bytes); the exact set of 66 noncharacters; semantic rejection at the BMP and all supplementary-plane boundaries in literal and escaped form with the neighbouring accepted code points and the unchanged NFC/control behaviour; non-semantic noncharacters accepted, not affecting the digest, with lone surrogates still rejected there; and recomputation of the 1.0.2 canonical bytes and digest plus reproduction of 1.0.0 and 1.0.1.
4. No `data_contract/l2/` file, SQL source, decision-log entry, state document, evidence file or earlier report was changed.

## Changed file paths
- M sql/test_rss_register_finalize_generation.py (code commit)
- A handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R71-REPORT.md (this report, separate commit)

## Commit SHA
- Code and tests: `5561e1169b974d9ce08afe5d0985d84703c41486`, parent `9d394efcab44e263c789b11892bd5bc8ed475037`. Staged diff SHA-256 before that commit: `805c5e737ee5e69b8edd447323bb4c0a3dfb2cb19aa5a8f31f984c07c9f74c9f` (177 lines, one file).
- This report is committed separately after it; a report cannot contain its own commit's SHA.
- Nothing was published when this report was written; see the chat reply for the publication step.

## Tests and their actual results
- `python3 -I -m pytest -q sql/test_rss_register_finalize_generation.py` (committed state): 41 passed (35 before R71 plus 6 new).
- `python3 -I -m pytest -q sql` (committed state): 153 passed (147 before R71 plus 6 new).
- Mutation checks (tree copy, one mutation per copy, the focused file must fail): 20 of 20 caught.
  - Regression mutants from R70, still caught: remove the `-0` assertion; remove the raw-digit range assertion; apply number restrictions to `non_semantic`; remove the duplicate-key check; convert integers at parse time; accept non-finite constants; accept fractions in `semantic`. The R70 data mutant "put the format object back into 1.0.2" was not re-run, because R71 changes no data file.
  - New mutants for the surrogate rule, all caught: no surrogate check at all; surrogates checked in `semantic` only; member names not checked; string values not checked; valid pairs rejected too; only high surrogates rejected; only low surrogates rejected.
  - New mutants for the noncharacter rule, all caught: no noncharacter check; U+FDD0–U+FDEF range missing; BMP noncharacters only; xFFFF missed; U+FDEF boundary off by one; noncharacter rule applied to `non_semantic` as well.
- 1.0.2 digest: the committed canonical file is 568 bytes and its SHA-256 is `e94110371a20665f207956250584ec686c9705ed21a92018bd5003362ca7c0d9`, recomputed from the unchanged definition by the test suite (Python), by `jq -cS` on the `semantic` member, and by Node on the committed canonical file; all three equal the digest file content. The three 1.0.2 files and all 1.0.0/1.0.1 files are unchanged against the execution base (`git diff` of `data_contract` and `sql` between the task's stated base and the execution base tip is empty).
- Hook, privacy scan and `git diff --cached --check`: run on the exact staged state of the code commit (hook exit 0, 0 privacy matches, `--check` exit 0); the same three checks and the results for the report commit are given in the chat reply.
- Not run, by the task's restriction: any Lab, PostgreSQL, F1/F2/F3 or harness run. No Lab database was accessed.

## Evidence
- Raw outputs of the committed-state runs are kept in the session workspace only (they are not committed, because the task permits one changed file). SHA-256 of the focused pytest output: `ed1c75fda3b4ed3509c39f7e15c80bec75c42dd122fa03c579be7d496cd8747a`; of the full `sql` output: `e10aaf9770978fed566bd17defa33906102d78146b994d8b15eaf965f8028cd7`; of the mutation run output: `888e8c9c7b57fb1b0d662b8da11fe586bfdd5e59d5281fb0a86a45b53573926d`; of the mutation driver: `1b0459c772edc6a8fb119c58cd78e80e9744bb40dd7735770842bcc097afa990`. The mutation results are listed by name above, so they can be re-derived from the committed source.
- The full staged diff of the code commit was read in full before the commit (criterion 9); this is a pre-commit read.

## Discovered defects
- None in R71's scope beyond the two findings it corrects.
- Observation, not a defect: `_load_envelope` does not itself run the semantic string stage. The semantic string rules (NFC, controls, noncharacters) are applied by `_validate_semantic`, as in R70; the conformance test for the committed definitions calls both.

## Outstanding risks
- The helper is a source/definition check, not a production validator. Any future production validator must implement the same rules independently and be tested against these cases.
- The rules follow the task text and the review's citation of C1 §4.1 E-3 and §5.4 S-1/S-2. Whether the whole C1 profile is Owner-accepted is not asserted here.
- The R71 result has not been independently reviewed. NEXT_ACTIONS item 139 stays open and R70 stays PARTIAL / NOT ACCEPTED.
- The state documents (`CURRENT_STATE.md`, `NEXT_ACTIONS.md`) do not yet record R71; the task restricts the change set to the test file.

## Recommended next step
Independent review of R71. A suggestion for ChatGPT's judgement, not a decision: the helper keeps growing rule by rule (numbers, duplicates, scalars, noncharacters). Before the production validator is designed, consider reusing an existing strict I-JSON / RFC 8785 implementation and keeping these test cases (including the exact 66-noncharacter set and the surrogate and integer boundary vectors) as its conformance vectors, instead of extending a hand-written helper further.
