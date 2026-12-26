# V3-RESEARCH-ARCH-001-R47 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R47
**Execution status:** COMPLETE
**Date:** 2026-12-26

## Interpretation notes

- Design / documentation task under DL-044, DL-045, DL-046. DL-046 requires an explicit rejection taxonomy and a bounded reason allow-list but approves **no** vocabulary; every result name and reason value in the draft is a PROPOSED working name and Owner-reserved.
- Execution-start HEAD: `b24ed978250a2782cf0da50bc38d556e3a43313f`. The task setup base `6381ff17755b80a1117d89eb2635974b6de18631` is a different commit.
- Reading taken for DL-045: after the normal fence checks, exact closing state + exact recorded reason is a no-write successful replay; same closing state with a different reason is a no-write rejection; a different target is an illegal edge. The success-token name is left open.
- Because the repository has no implemented F4 caller or consumer, the allow-list is deliberately minimal and says so; no value is presented as source-backed beyond contract-level evidence.

## Changes made

New draft `reviews/V3-RESEARCH-ARCH-001-R47-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-DRAFT.md`: a complete append-only copy of the R46 draft (2064 lines; R47: 2240) with these changes only:

1. Header, read-first sentence, new §0 (R47 change map); the R46 map relabelled §0i (earlier maps keep their positions).
2. New §7.9a (A evidence classes; B source tracing; C result taxonomy R1 to R9 with check position, write/no-write and retry implication; D ordered check table D-1 to D-9; E reason policy: producer separation, caller set versus stored set, proposed allow-list, exclusions; F 20-row consistency matrix; G Owner-reserved choices O-1 to O-7; H unchanged items).
3. R46 "NOT DECIDED" wording updated to DL-045 in the §7.9 F4 bullet (step (3) label, step (4) annotation, notes (b), (d), (e)), §1a item 1, the §9.2 comment line and the §11 P-36 row. Excluded replacement text (§7.8b, §8.1) still mentions the historical `ALREADY_TRANSITIONED` and is unchanged.
4. §14 heading, one note at the top of §14i (R46 record preserved), new §14j.

Proposal highlights: nine mutually distinguishable results; the terminal-repeat branch sits after the fence check and before edge and reason validation; caller allow-list = one value per closing state (`EXECUTION_FAILED`, `EXECUTION_ABORTED`, pairing-restricted), `→RUNNING` carries no reason; F5's `CONFLICT_HOLD_OPENED` is outside the caller allow-list (F5 takes no fence token and is not an F4 call) but inside the stored set; `REPLACEMENT_TARGET_LOST` stays excluded and unstored.

Not changed: any signature, grant, ordinary edge, fence/authority rule, lock, transaction boundary, schema object, index, trigger or accepted decision. R37 to R46 files are untouched.

## Changed file paths

```
A  reviews/V3-RESEARCH-ARCH-001-R47-POSTGRES-DDL-F4-REJECTION-AND-REASON-POLICY-DRAFT.md
A  handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R47-REPORT.md
```

## Commit SHA

A report cannot contain the SHA of the commit that contains it. Both files are in one commit; its SHA is given in the Owner message that accompanies this report.

## Tests and their actual results

Paper checks only. SQL, database, Lab, tests and Production were NOT RUN.

| Check | Result |
|---|---|
| Source tracing: repository search for `transition_artifact_attempt`, `rss.op_result` and the attempt table names in Python, SQL, shell and service files | PASS: no match; **no implemented F4 caller, wrapper, producer or consumer exists**; all references are Markdown design text |
| Read of the R46 draft (F4, F5, F1, F2, F3, op_result, reason_code, attempt tables, edge table, grants, §8, §11, §12), DL-044/045/046, R16, R18 §13.2, R20 §4.1 | Done; findings in §7.9a B |
| Line diff R46 → R47 | PASS: 2064 → 2240 lines; 16 lines replaced (header, five alignment lines, the F4 bullet and notes, §14 heading), 192 added |
| `GRANT` / `REVOKE` statements compared with R46 | PASS: identical |
| Heading order | PASS: §0, §0i, §0h, §0g, §0f, §0a to §0e; §14, §14b to §14j |
| Search for remaining current-text "NOT DECIDED" on terminal repeat | PASS: none outside historical change maps and review records |
| Privacy scan of the R47 draft | PASS: no forbidden literal |
| Privacy scan of this report, staged diff, "exactly two paths" check, pre-commit hook | NOT YET RUN when this report was written |

## Evidence

- Start HEAD and remote task ref at task discovery: `b24ed978250a2782cf0da50bc38d556e3a43313f`.
- R46 commit used as the base design: `b250c7b05a83162048091cd50c04fbf512e5ec96`.
- `main` `44d82124b77f7e29da50e5b936c2f664dfe47c6e` and `development/v3-build` `53e63f9bfcfd5bea0061885a1238e953abba37ad` were last recorded after the R46 push; their state after this push is given in the Owner message.

## Discovered defects

- The R46 contract names no first-write success result for F4, no result for an unknown attempt id, and no result for a bad reason; the R40 step (3) wording "also when a newer attempt exists" is subsumed by the attempt-own-token fence check. Recorded in §7.9a C and D.
- `rss.edge_allowed` contains `RUNNING→SUCCEEDED`, which F4 does not perform; a literal reading of DL-045 could let F4 "replay" `SUCCEEDED`. Surfaced as O-4, not decided.
- The §7.9 text implied but did not state that `CREATED→RUNNING` is refused during `CONFLICT_HOLD`. Surfaced as O-5.

## Outstanding risks

- O-1 to O-7 (reason values and pairing, result vocabulary including both success tokens, replay-before-allow-list ordering, `SUCCEEDED` target, `CREATED→RUNNING` in a hold, enforcement location, reason on `→RUNNING`) are Owner-reserved; no F4 implementation can depend on a name or value until decided.
- The allow-list has no implemented producer or consumer behind it; it is contract-derived only.
- All SQL in the draft is NOT RUN; the draft is PROPOSED — NOT APPROVED; NOT EXECUTED.

## Recommended next step

Independent review of the R47 draft, then an Owner decision on O-1 to O-7 (O-1, O-2 and O-3 first, since the others follow from them) before any F4 implementation task.
