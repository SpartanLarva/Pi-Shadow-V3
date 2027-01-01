# V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1 — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2027-01-01

This status is the implementer's self-assessment against the acceptance criteria; it is not an acceptance decision and the successor has not been independently reviewed. The deviations are source-provenance limits, listed below.

## Interpretation notes

1. **Base.** The task names base `d40b945cc290ca16035057f7a980c9d35c3bef3b`. The remote task-branch tip at start was `f85ff72e60e6810a2a6e3c60fd945fac468880a4`, the task-issuance commit, whose parent is that base (and whose grandparent is the original task tip `7ff1d934…`). The issuance commit had already updated `CURRENT_STATE.md` (§20EV) and `NEXT_ACTIONS.md` (row 139) for the review outcome; I appended to them and did not rewrite those texts.
2. **Deviation — UAX #15 provenance.** The unicode.org page could not be fetched directly (the fetch tool looped on a redirect). The revision (58), date (2026-08-12), Unicode version (18.0.0) and the versioned URL come from a search-result snippet of the page header. They are **NOT VERIFIED beyond that snippet**, and the section and table numbers for revision 58 (NFC in Table 1 of §1.2) are not confirmed; they are stated as such in the proposal §2.
3. **Deviation — RFC provenance.** RFC text was read through the page-fetch tool (answers derived from pages, not the pages), so quotations are short paraphrases, not guaranteed verbatim, and no source-file SHA-256 exists (the shell cannot reach the RFC Editor host). RFC 8785 Appendix B (minus zero serializes as `0`) was read this way in this task. The independent review's own check of RFC 8785, RFC 7493 and RFC 8949 is cited as the reviewer's evidence. RFC 8259 and ECMA-262 were not fetched.
4. **Sources not re-read.** R66-R2 §§4.1–4.5, 5.3–5.4, 8 and CONTRACT-6 §§4, 7.2–7.3, 17 were not re-read in full in this task; the proposal relies on R66-R3 §4 and the DL-079/DL-080 rows for their content and says so (proposal §12). Read in this task: the task, the independent review in full, R66-R3 §4.1–§4.4, the R18 §3 Scope row and canonicalization paragraph and the R18 lines that mention scope and calendar/session, and DL-079.
5. **Design choices made inside the task's latitude** (flagged as proposals in the text): (a) value grammars VG-TEXT, VG-ID, VG-ENUM, VG-VERSION defined, with VG-ID allowing dot, underscore and hyphen so that the example conforms (IR-05 option 1); (b) `non_semantic` may contain `null`, fractions, large numbers and non-NFC strings, none of which are hashed (IR-06), with a note that restricting it further is a separate choice under D-2; (c) the association of a definition with its row runs from the row's key to its `definition_digest`, with an explicit consequence that two rows with identical semantic content have equal digests (IR-01); (d) how the adapter selects the local definition file for a key is left open and not decided.
6. **Alternative recorded, not chosen.** Accepting `-0` as `0` (JCS behavior) is listed as alternative G under D-2, as the review allowed; the recommended text keeps the lexical rejection of `-0`.

## Changes made

- New `reviews/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-PROPOSAL-C1.md` (corrected successor; PROPOSED — OWNER DECISION REQUIRED): **IR-01** row-key fields removed from the hashed value and the row/definition association explained (§3.3, §7); **IR-02** timezone/calendar/session identity permitted with deterministic representations, naive local timestamps invalid (§5.9); **IR-03** the false distinct-text claim replaced by an explicit equivalence relation (§6); **IR-04** four-stage validation with a lexical stage that inspects raw number lexemes before numeric conversion, rejecting `-0`, fraction and exponent lexemes and out-of-range integers, stated as a profile rule above JCS, with the parser-suitability requirement as specification text only (§4.2); **IR-05** value grammars and a conforming example (§5.2); **IR-06** envelope (Stage E) versus semantic (Stages L and M) rules separated, `non_semantic` never hashed (§3–§4); **IR-07** UAX #15 cited by revision, date and Unicode version and the NFC scope stated (§2, §5.4). The JCS-over-restricted-JSON candidate, the comparison with deterministic CBOR and raw hashing, alternatives, versioning, D-1…D-4 and the F2-R-11d flag are kept.
- `CURRENT_STATE.md`: §20EW appended.
- `NEXT_ACTIONS.md`: a status sentence appended inside row 139 (stays open).
- Original proposal, its report and the independent review were not modified. No `DECISION_LOG.md` entry.

## Changed file paths

Substantive commit (relative to the start tip `f85ff72e…`):

- A `reviews/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-PROPOSAL-C1.md`
- M `CURRENT_STATE.md`
- M `NEXT_ACTIONS.md`

Report commit (separate, later): A `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-C1-REPORT.md`.

## Commit SHA

- Execution-start remote tip: `f85ff72e60e6810a2a6e3c60fd945fac468880a4` (parent `d40b945cc290ca16035057f7a980c9d35c3bef3b`).
- Substantive commit: `460220cb3fadd30a46bd253752a30b0b31f41cec`.
- This report is committed separately afterwards; a report cannot contain its own commit SHA. That SHA and the final remote tip are given in the Owner message.

## Tests and their actual results

Substantive commit, on the exact staged state:

1. Remote task-branch tip verified equal to `f85ff72e…` before and at the start of work.
2. Complete staged diff (`git diff --cached -U0`, 353 lines) saved outside the repository and read in full with the file-reading tool before committing. After that read I changed two items (the R18 source wording of A-9 and one section cross-reference in §4.4); the diff was regenerated and compared with the read version: only those three lines and the blob index line differ, and all were displayed. The staged diff was compared with the saved copy by `cmp` immediately before committing: identical.
3. Project privacy scan over added staged lines (the project's standard pattern): 0 matches.
4. `git diff --cached --check`: exit 0.
5. `.githooks/pre-commit`, run directly as its Python script, no bypass: exit 0.
6. `DECISION_LOG.md`, `PROJECT_INSTRUCTIONS.md`, `CLAUDE.md`, `PISHADOW_V3.md`, all of `handoffs`, CONTRACT-5, CONTRACT-6, R18, the original proposal and the independent review compared with the start tip: unchanged.
7. Digest reproduction: the 385-byte canonical text was typed into `printf '%s' '…' | sha256sum`, giving `24998aed5b29c350ab2b467336d8baa9c651706cba57e0225e1602923a4fc78a`, and `wc -c` gave 385; command and output are in proposal §7.2. The committed command lines and the displayed canonical block were parsed back out of the proposal file and compared byte for byte with the scratch script's canonical output: equal; SHA-256 of that output equals the value above. The four semantic-difference digests in the file were each found in the file text.
8. Calculation aid (throw-away Python standard-library script, not committed, not a canonicalizer or test suite; it read number lexemes through the library's raw-token hooks): equivalent inputs EQ-1 (reordered, spaced, escaped `é`), EQ-2 and EQ-3 (full envelopes with `non_semantic` containing `null`, a fraction, an exponent and a 20-digit number) gave identical canonical bytes and digest; DF-1…DF-4 gave four different digests; rejections reported for duplicate key, `-0`, `1.5`, `1e2`, `null` in the semantic value, decomposed é, `9007199254740992` and a non-ascending set; the boundary integers ±9007199254740991 were accepted. **Not exercised:** control characters and noncharacters, lone surrogates, naive-local-timestamp rejection (no time-typed grammar exists), envelope-shape rejection, unknown/missing members (no member list exists).

Report commit: the complete staged diff of the report-only commit (the whole new file) is saved outside the repository and read in full before the commit; the report is not edited after that read; the staged diff is compared with the read copy by `cmp` immediately before committing. The byte and line counts and the results of the hook (run directly as a Python script, no bypass), the project privacy scan and `git diff --cached --check` on that exact staged state are given in the Owner message; they are implementer-reported and not inside this file.

**Not run:** any SQL, DDL, PostgreSQL, tests, Lab, runtime, host inspection, real or guarded data; no parser, canonicalizer or test suite was designed, implemented or tested; no separate link checker beyond the repository hook.

## Evidence

- Sources: RFC 8785 https://www.rfc-editor.org/rfc/rfc8785 (incl. Appendix B), RFC 7493 https://www.rfc-editor.org/rfc/rfc7493, RFC 8949 https://www.rfc-editor.org/rfc/rfc8949, UAX #15 https://www.unicode.org/reports/tr15/tr15-58.html (revision and date from a search snippet); no file hashes claimed.
- Acceptance criteria, self-assessed: (1) IR-01…IR-04 corrected with the row-key fields removed and R18 scope identity preserved (A-8, A-9); (2) IR-05…IR-07 clarified without new architecture or Owner decisions; (3) deterministic bytes and fail-closed lexical handling specified (§4–§6); (4) example and digest reproducible from the published bytes; (5) references given with identifiers, clauses and URLs, with the provenance limits stated and no source hash claimed; (6) semantic/build separation, digest boundary, S-2, REP-1, S-7 untouched; (7) no protected file modified; (8) PROPOSED — OWNER DECISION REQUIRED, no decision-log entry; (9) hook, scan and `--check` run on each staged state; (10) this report is separate.

## Discovered defects

- None new in repository files. The issuance commit's row-139 text and §20EV are preserved as written.
- The UAX #15 revision details cannot yet be confirmed from the primary page (note 2).

## Outstanding risks

- The successor is not independently reviewed; nothing is Owner-accepted.
- Standards clauses and UAX #15 details are not verified verbatim or by downloaded file; the reviewer should confirm RFC 8785 Appendix B, the UAX #15 revision/section numbers and the NFC definition against the primary pages.
- The integer-only serialization claim (N-2) rests on RFC 8785's reference to ECMA-262, which was not fetched, plus the worked example.
- Open Owner items: D-1/D-2 (accept the form and the stricter-than-JCS rules, or alternatives D and G), D-3 (the real member list, grammars, timezone/calendar/session identifiers, and which R18 scope dimensions the L2 model carries), D-4 (visibility of the canonicalization version from the row). Adapter selection of a definition for a row key remains undefined.
- CONTRACT-6 F2-R-11d still conflicts with the accepted immutability of the kind-contract row (flag only; CONTRACT-6 not edited).
- Local hook, privacy and whitespace results are implementer-reported and cannot be re-run from GitHub.
- Row 140 (Owner-side synchronization of the installed Project Instructions) is unchanged and still open.

## Recommended next step

One independent review of proposal C1 with primary-source confirmation of the UAX #15 and RFC 8785 Appendix B details; then the Owner's decision on D-1/D-2 (and D-4); then, if accepted, a documentation task for the real member list (D-3) and removal or reframing of F2-R-11d before any implementation-test task. No recursive review-record task is requested.
