# V3-RESEARCH-ARCH-001-R47-C2 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R47-C2
**Execution status:** COMPLETE
**Date:** 2026-12-26

## Interpretation notes

- Documentation / evidence only. The task asked for an append-only successor of the R47-C1 draft that incorporates Owner decisions DL-047 to DL-052 and nothing else. DL-047 to DL-052 were read from `DECISION_LOG.md` (rows 92 to 103) and applied as written; no Owner decision was made or inferred.
- Execution-start HEAD, read from the remote task branch immediately before work: `a5de3039d97d9fcead7fb06eb57156c3c99a5d88`.
- The task text names a base commit different from the R47-C1 commit `5a0945f480a4e01df3fb20eb41882312d7f76c33`. Both commits exist; the R47-C1 draft on the task branch is byte-identical to the R47-C1 commit (empty diff). The successor was built from that file.
- The six decisions do not approve the draft as a whole and do not authorize SQL/DDL, implementation, database/Lab/runtime access, tests, deployment or Production. The draft stays PROPOSED — NOT APPROVED; NOT EXECUTED.
- Only DL-047 names a variant (O-1 variant A). No variant label was added for the other decisions.

## Changes made

New draft `reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md`: a complete, self-contained copy of the R47-C1 draft (2301 lines; R47-C2: 2346) with these changes only:

1. New §0 (R47-C2 change map: decision-to-text table, final ordered flow, textual corrections required, checked-unchanged list, residual). The R47-C1 map is relabelled §0k with a supersession note; §0j, §14j, §14k carry a supersession note.
2. Header, "Driven by", successor line, read-first note, §14 heading.
3. §1a item 1 and the §7.9 F4 bullet and notes (b), (c), (e): accepted names, reasons, replay-first order, hold rule, NULL-only `CREATED→RUNNING`, enforcement inside F4.
4. §7.9a: heading, status paragraph; C (R1 to R9 with the accepted names; the placeholders and "working name" labels removed from current text); D-4, D-6, D-7 and the D heading; E.2, E.3, E.5; matrix rows 9, 16, 17, 18 changed and rows 15a and 18a added; G rewritten as a status table (O-1, O-2, O-3, O-5, O-6, O-7 DECIDED; O-4 remains withdrawn); H sentence; B.R carry-forward note.
5. §9.2 comment and the §11 P-36 row (no longer say the token is not prescribed).
6. New §14l.

Textual corrections that the change map identifies as required: note (c) ("decides no reason allow-list"), note (e) and the status paragraph (open matters), the §9.2 comment and P-36 row (token not prescribed), E.2 (stored set conditional on an Owner choice), and the two new matrix rows 15a and 18a (consequences of the accepted order, not new policy).

Not changed: any signature, `GRANT` / `REVOKE`, the F4 first-write edge set, the D-2 resolve/lock sequence, fence/authority rules, transaction boundaries, schema objects, the F5 `CONFLICT_HOLD_OPENED` separation, the exclusion of `REPLACEMENT_TARGET_LOST`, DEFERRED / inactive P-36, the B.R search record (not re-run), SQL/DDL (none present). `DECISION_LOG.md`, the R47-C1, R47 and R46 files and the review files are not edited.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R47-C2-POSTGRES-DDL-F4-OWNER-DECISIONS-INCORPORATED-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-C2-REPORT.md
```

## Commit SHA

A report cannot contain the SHA of the commit that contains it. Both files are in one commit; its SHA is given in the Owner message that accompanies this report.

## Occurrence inventory (O-1, O-2, O-3, O-5, O-6, O-7 and old labels)

Counts of lines matching `O-[123567]` (grep -c): R47-C1 draft 31 lines; R47-C2 draft 32 lines after the new §0 and §G. Classification in the R47-C2 draft:

| Where | Status |
|---|---|
| §0 (new), header "Driven by", §7.9 note (e) | Current text; each occurrence says DECIDED / OWNER-ACCEPTED with the DL number |
| §7.9a G | Current text; every row is DECIDED (DL-047 to DL-052); O-4 withdrawn |
| §0k, §0j, §14j, §14k | Historical records; each carries an R47-C2 supersession note; open wording kept as history |
| §7.9a C, D, E, F | No O-n reference remains in current text (the rows cite DL-047 to DL-052) |

Old labels: `<REPLAY_SUCCESS>` and `<FIRST_WRITE_SUCCESS>` remain only in historical §0j and in the G row that names them as superseded; "working name" remains only in historical §0j. `ALREADY_TRANSITIONED` remains in the excluded §7.8b text, the §8.1 deferred rows and historical records, each marked not adopted or deferred. "PROPOSED; O-1" and "PROPOSED rule; O-7" in E.3 were replaced.

## Comparison R47-C1 → R47-C2

Line diff: 55 lines removed, 100 lines added, 2301 → 2346 lines. Compared items:

| Item | Result |
|---|---|
| R1 to R9 names | R1 `REJECTED_RESTORE_BARRIER`, R2 `REJECTED_NO_SUCH_ATTEMPT`, R3 `STALE_FENCE`, R4 `REPLAYED_TERMINAL_STATE`, R5 `REJECTED_REASON_MISMATCH`, R6 `REJECTED_ILLEGAL_EDGE`, R7 `REJECTED_REASON_NOT_ALLOWED`, R8 `REJECTED_CONFLICT_HOLD`, R9 `TRANSITION_APPLIED`, as in DL-048 |
| Reason mappings | `FAILED`→`EXECUTION_FAILED`, `ABORTED`→`EXECUTION_ABORTED`, `CREATED→RUNNING`→NULL; no NULL for closing states (DL-047, DL-052) |
| Order | D-1 R1, D-2 R2, D-3 R3, D-4 R4/R5, D-5 R6, D-6 R7, D-7 R8, D-8 R3, D-9 R9; unchanged sequence |
| Enforcement location | Inside the F4 function; no reference table, no storage CHECK (DL-051) |
| Edge set and grants | `GRANT` / `REVOKE` lines compared between the two drafts: no difference in SQL grant statements (the prose lines that mention the words are only the new §0 and §14l text) |

## Tests and their actual results

Paper checks only. SQL parsing, linting or execution, database, Lab, runtime, tests and Production were NOT RUN / NOT ACCESSED.

| Check | Result |
|---|---|
| Remote task-branch HEAD read before work | `a5de3039d97d9fcead7fb06eb57156c3c99a5d88` |
| DL-047 to DL-052 read from `DECISION_LOG.md` | Done |
| Asserted-replacement build (scratch script, not committed) | Ran; one assertion failure on the first run (matrix-row prefix matched three lines); fixed by restricting the lookup to §7.9a F; second run built the file |
| Post-edit grep inventory and heading order | Done: §0, §0k, §0j, §0i, §0h, §0g, §0f, §0a to §0e; §14 and §14j to §14l |
| Scan of current §7.9a for stale "proposed / open / not chosen" wording | Done; remaining hits are D-2 analysis ("Proposed sequence", an R47-C1 design not decided by the Owner), the section G history column and the historical records |
| Privacy scan of the draft for the forbidden literals | No match (observed output empty) |
| Privacy scan of this report, review of the complete `git diff --cached`, exactly-two-paths check, pre-commit hook, GitHub compare | NOT YET RUN when this report was written; results are given in the Owner message |

## Evidence

- Start HEAD `a5de3039d97d9fcead7fb06eb57156c3c99a5d88`; R47-C1 commit `5a0945f480a4e01df3fb20eb41882312d7f76c33`.
- `main` `44d82124b77f7e29da50e5b936c2f664dfe47c6e` and `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` were last recorded after the R47-C1 push; their state after this push is given in the Owner message.

## Discovered defects

- No defect in DL-047 to DL-052. One observation, not a decision: after an applied `CREATED→RUNNING`, a repeat of the same call is not a terminal repeat and resolves to R6 under D-5; this is the unchanged edge set and is stated in the R9 row and §14l.
- Matrix row 18a (`CREATED→RUNNING` with a non-NULL reason while the slot is in `CONFLICT_HOLD` returns R7, not R8) follows from the accepted order D-6 before D-7; it is recorded for the Owner and not decided by this report.

## Outstanding risks

- The draft is PROPOSED — NOT APPROVED; NOT EXECUTED. Independent review and any further required approval are pending.
- Immutability of `artifact_key` rests on CANDIDATE guard text that is NOT PARSED and NOT EXECUTED.
- Raw terminal transcripts of earlier runs are not retained in the repository.
- The allow-list has no implemented producer or consumer; function-internal enforcement means a future second writer would not be constrained by storage.
- The B.R search record was not re-run.

## Recommended next step

Independent review of the R47-C2 draft against DL-047 to DL-052, in particular matrix rows 15a, 18 and 18a, then an Owner decision on whether the F4 contract is accepted as a whole before any implementation task.
