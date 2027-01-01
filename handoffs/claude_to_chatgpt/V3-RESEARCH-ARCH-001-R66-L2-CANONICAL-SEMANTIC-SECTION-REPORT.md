# V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION — Completion report

**Task ID:** V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION
**Execution status:** COMPLETE WITH DEVIATIONS
**Date:** 2027-01-01

This status is the implementer's self-assessment against the acceptance criteria; it is not an acceptance decision and the work has not been independently reviewed. The deviations are limits of source provenance, listed below.

## Interpretation notes

1. **Base.** Task branch tip at start: `d6b0e4e58e056ed036906eecc3869bd9a96697e6` (task issuance); its parent is the stated starting point `f86e4404f6510273243a8293bbda4f035b45f027`. `main` and `development/v3-build` were not touched.
2. **Deviation — standards provenance.** The session shell could not reach the RFC Editor host (proxy refusal), so no standard was downloaded and **no source-file SHA-256 exists**. RFC 8785, RFC 7493 and RFC 8949 were read through the page-fetch tool, which returns an answer derived from the page, not the page. Section numbers and short quotations are therefore **NOT VERIFIED (verbatim)** and are flagged in the proposal §2 for the reviewer to check against the RFC text. ECMA-262 §7.1.12.1 and Unicode UAX #15 were not fetched. One JCS note (no Unicode normalization) was located only loosely; the proposal says so.
3. **Sources not re-read.** R66-R2 §§4.1–4.5, 5.3–5.4, 8 and CONTRACT-6 §§4, 7.2–7.3, 17 were not re-read in full; the proposal relies on consolidation §4 and the DL-079/DL-080 rows (stated in proposal §11). R18 §3 (the canonicalization paragraph), DL-079 and consolidation §4.1–4.4 were read.
4. **Recommendation scope.** The proposal fixes the canonicalization rules and a restricted data model but deliberately leaves the real member list of the L2 semantic model to a later task (D-3). The worked example uses an illustrative member list.
5. **CURRENT_STATE / NEXT_ACTIONS.** The task allows updates only if verified state changes. A proposal now exists, so I appended §20EU to `CURRENT_STATE.md` and added one status sentence to row 139 of `NEXT_ACTIONS.md`; row 139 stays open and waiting for the Owner. No other row changed.

## Changes made

- New `reviews/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-PROPOSAL.md`: accepted inputs with sources; comparison of JCS (RFC 8785 over RFC 7493 I-JSON), deterministic CBOR (RFC 8949 §4.2) and hashing raw text; recommended canonical form `L2-CANON-1` (restricted JSON model, fail-closed validation, digest over the JCS bytes of the `semantic` value only); boundary of the semantic section within the L2 file; handling of ordering, arrays and sets, strings and NFC, integers only, null/absent/default, enumerations, validator contract id and semantic version (inside), validator build/release and non-semantic material (outside); versioning rules; alternatives, edge cases and failure modes; Owner-reserved items D-1…D-4; the F2-R-11d flag; the verification record. Status: PROPOSED — OWNER DECISION REQUIRED.
- `CURRENT_STATE.md`: §20EU appended.
- `NEXT_ACTIONS.md`: a status sentence appended inside row 139.
- No `DECISION_LOG.md` entry (none is due: nothing was accepted).

## Changed file paths

Substantive commit:

- A `reviews/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-PROPOSAL.md`
- M `CURRENT_STATE.md`
- M `NEXT_ACTIONS.md`

Report commit (separate, later): A `handoffs/claude_to_chatgpt/V3-RESEARCH-ARCH-001-R66-L2-CANONICAL-SEMANTIC-SECTION-REPORT.md`.

## Commit SHA

- Execution-start remote tip: `d6b0e4e58e056ed036906eecc3869bd9a96697e6` (parent `f86e4404f6510273243a8293bbda4f035b45f027`).
- Substantive commit: `761a0209ae5c01a707d69c663f4187407aee5a50`.
- This report is committed separately afterwards; a report cannot contain its own commit SHA. That SHA and the final remote tip are given in the Owner message.

## Tests and their actual results

Substantive commit, on the exact staged state:

1. Remote tip verified equal to `d6b0e4e5…` and its parent to `f86e4404…` before writing.
2. Complete staged diff (`git diff --cached -U0`, 336 lines) saved outside the repository and read in full with the file-reading tool before committing. After the first full read I changed three small items (a sentence about digest storage and the labels of the example variants); the diff was regenerated, compared line by line with the first version (only those lines differ, all displayed) and then used for the commit. The staged diff was compared with the saved copy by `cmp` immediately before committing: identical.
3. Project privacy scan over added staged lines (the project's standard pattern): 0 matches.
4. `git diff --cached --check`: exit 0.
5. `.githooks/pre-commit`, run directly as its Python script, no bypass: exit 0.
6. `DECISION_LOG.md`, `PROJECT_INSTRUCTIONS.md`, `CLAUDE.md`, `PISHADOW_V3.md`, all of `handoffs`, CONTRACT-5, CONTRACT-6 and R18 compared with the start tip: unchanged.
7. Digest reproduction (documentation calculation): the 341-byte canonical text of the example was typed into `printf '%s' '…' | sha256sum`, giving `ded49e29df11005ad8a5ea669ae812d72c32d359879a5e44b07bc3ba998e346c` and `wc -c` = 341; the command and output are in proposal §6.2. The committed command line was also parsed back out of the document and re-hashed with a scratch script: same digest and length (so the published text equals the hashed bytes).
8. Equivalence and difference: a throw-away scratch script (Python standard library; not committed; not an implementation of JCS) gave the same digest for the reordered/escaped variant and for two full-envelope variants with different `non_semantic` content, different digests for a changed semantic version, a reordered ordered array and a changed scale, and rejections for a duplicate key, `3.0`, `1e2`, `null` and a decomposed é. **Not exercised:** rejection of `-0` (the scratch script does not do it; the proposal says so), set-ordering rejection, control-character and noncharacter rejection, lone surrogates, integer-range rejection.

Report commit: the complete staged diff of the report-only commit (the whole new file) is saved outside the repository and read in full before the commit; the report is not edited after that read; the staged diff is compared with the read copy by `cmp` immediately before committing. The byte and line counts and the results of the hook (run directly as a Python script, no bypass), the project privacy scan and `git diff --cached --check` on that exact staged state are given in the Owner message; they are implementer-reported and not inside this file.

**Not run:** any SQL, DDL, PostgreSQL, tests, Lab, runtime, host inspection, real or guarded data. No separate link checker was run beyond the repository hook.

## Evidence

- Sources: RFC 8785 (https://www.rfc-editor.org/rfc/rfc8785), RFC 7493 (https://www.rfc-editor.org/rfc/rfc7493), RFC 8949 (https://www.rfc-editor.org/rfc/rfc8949), read through the page-fetch tool on 2027-01-01; no file hashes (see note 2). Repository sources listed in proposal §11.
- Acceptance criteria, self-assessed: (1) normative rules carry source ids A-1…A-7 or are marked PROPOSAL; (2) two standards (JCS, deterministic CBOR) plus a raw-hash option compared from official RFC pages, with the verbatim limitation; (3) deterministic bytes for every permitted input and rejection of invalid or ambiguous input defined in §4–§5; (4) boundary explicit, validator semantic version inside, build/release and non-semantic outside; (5) digest reproducible from the published bytes with `sha256sum`; (6) versioning in §7 keeps old digests meaningful; (7) nothing new in database, persistence, dependency or infrastructure; (8) CONTRACT-6 and earlier records unchanged and F2-R-11d flagged (proposal §10) and not edited; (9) PROPOSED / OWNER DECISION REQUIRED throughout; (10) hook, scan and `--check` run on each staged state; (11) this report is committed separately.

## Discovered defects

- CONTRACT-6 case F2-R-11d conflicts with the accepted immutability of the referenced kind-contract row (already observed by the reviewer; flagged, not edited).
- Gap: the three kind-contract columns named by DL-079 (i) do not record the canonicalization version; it is visible only inside the L2 file (proposal F-4, D-4, Owner-reserved).

## Outstanding risks

- The standards clauses are not verified verbatim against the RFC text or against downloaded files (note 2); ECMA-262 and UAX #15 not fetched; the integer-only serialization claim rests on RFC 8785's reference to ECMA-262 plus the worked example.
- RFC 8785 has Informational status; the recommendation depends on it and on RFC 7493.
- The proposal is not independently reviewed and nothing is Owner-accepted. D-1 and D-2 (form and the stricter-than-JCS rules) need an Owner decision; D-3 (real member list) still needs its own documentation task; D-4 is a schema question.
- Local hook, privacy and whitespace results are implementer-reported and cannot be re-run from GitHub.
- Row 140 (Owner-side synchronization of the installed Project Instructions) is unchanged and still open.

## Recommended next step

Independent review of the proposal, with a verbatim check of the cited RFC clauses; then the Owner's decision on D-1/D-2 (and D-4). If accepted, a documentation task for the real L2 member list (D-3), and removal or reframing of F2-R-11d before any implementation-test task.
