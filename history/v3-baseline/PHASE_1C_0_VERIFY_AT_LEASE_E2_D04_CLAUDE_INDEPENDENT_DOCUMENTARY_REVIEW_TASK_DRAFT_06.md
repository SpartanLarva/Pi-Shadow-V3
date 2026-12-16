# Claude Independent Documentary Review Task --- R10.11 Candidate Package (Draft 0.6)

## Purpose

Perform a complete, independent, read-only documentary review of the exact
R10.11 candidate package listed below. The prior R10.9 review returned
`FAIL — MATERIAL FINDINGS (narrowed)` with findings F-01...F-17. The R10.10
review dispositioned those findings and raised N-01...N-11. Determine
whether each prior finding is resolved and whether any new material
inconsistency was introduced.

## Exact permitted source set

Inspect only these seven Markdown documents and the SHA-256 manifest in the
owner-provided Lab `/tmp/Project` staging directory:

1.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_ACCESS_LEDGER_LAUNCH_WRITER_INTEGRATION_CONTRACT_DRAFT_23.md`
2.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_PRODUCTION_V3_INTEGRATION_DESIGN_PROPOSAL_DRAFT_07.md`
3.  `PI_SHADOW_V3_MASTER_CONTINUITY_CURRENT_AUTHORITY_2026-12-13_R10.11.md`
4.  `PHASE_1C_0_D6_6b_G0_DECISION_AND_CRITERIA_REGISTER_DRAFT_059.md`
5.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_HUMAN_DECISION_SHEET_DRAFT_44.md`
6.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_V3_UID_PRODUCER_AND_BROKER_INVOCATION_BINDING_CONTRACT_DRAFT_05.md`
7.  `PHASE_1C_0_VERIFY_AT_LEASE_E2_D04_CLAUDE_INDEPENDENT_DOCUMENTARY_REVIEW_TASK_DRAFT_06.md`
8.  `SHA256SUMS_R10.11_CANDIDATE.txt`

If any exact file is absent, STOP and report the missing filename. Do not search
other directories or substitute another version.

## Required review method

-   Read every listed Markdown document in full, line by line.
-   Record exact filename, line count, byte count and SHA-256 for each.
-   Run `sha256sum -c SHA256SUMS_R10.11_CANDIDATE.txt` in the staging directory.
-   Verify current pointers, semantic versions, filename suffixes, revision
    records, section identifiers and historical/current labels across documents.
-   Explicitly adjudicate R10.9 findings F-01...F-17 and R10.10 findings N-01...N-11, one by one, as RESOLVED,
    PARTIALLY RESOLVED or OPEN, with exact file/section/line evidence.
-   Recheck F-13's residual R10.9 package labels and confirm they are
    explicitly historical rather than current package pointers.
-   Specifically adjudicate N-01...N-11: Broker Draft 0.5 identity/hash/size;
    Master Sheet pointer; historical Draft 0.42 pointer block; Proposal
    broker and Contract references; historical Register pointers; Contract
    §21/§22 labels; Broker §3 NOT ADOPTED marking; Master malformed heading
    and dangling subsection references; Sheet Draft 0.1 template label;
    Register E2-D04 historical-row formatting.
-   Check that the eight accepted decisions remain aligned and no OPEN or
    NOT APPROVED gate was silently changed.
-   Check Contract §23 is the current revision record; §§20--22 are historical;
    Contract §§1--11 and §19 retain their current normative status.
-   Check Broker §8 describes only owner-reported method presence and does not
    imply actual invocation or effective authorization.
-   Check Broker §3 candidate launch/helper sequence remains NOT ADOPTED and is
    not cited as current authority.
-   Check the Proposal historical Draft 0.4 repair-boundary paragraph has an
    unambiguous heading.
-   Check Sheet Draft 0.43 has current pointers in its header and the old blank
    owner-choice block is explicitly superseded.
-   Check Register section numbering has no duplicate numeric headings and
    the former missing §5 / duplicate §7 issue is resolved.
-   Check Master R10.11 §3.1 and §4.2.1 agree on the exact current package and
    the current next action.

## Strict prohibitions

This is a DOCUMENT-ONLY task. Do not inspect or search the repository, source
code, git, DB, runtime, systemd, `/proc`, permissions, ACLs, mounts, users,
services or production. Do not execute tests, application code or benchmarks.
Do not create, edit, rename, delete or upload any file. Do not commit or push.
Do not infer Lab/runtime facts from these documents.

## Required report

Return:
1. Overall verdict: PASS / PASS WITH FINDINGS / FAIL --- MATERIAL FINDINGS.
2. Exact inventory with full SHA-256, bytes and lines; full-read confirmation.
3. F-01...F-17 and N-01...N-11 disposition tables with evidence and residual risk.
4. New findings, if any, with severity and minimal correction.
5. Cross-document alignment and accepted-decision check.
6. Gate status check.
7. Scope/limitations and any deviation.

## Invariants --- do not change

-   HD-E2-09 and accepted E2-D04 decisions remain ACCEPTED.
-   HD-E2-01...08 remain OPEN.
-   E2-D04, G0-VAL-E2 and G0 remain OPEN.
-   D6.6b remains NOT APPROVED.
-   Pre-start Ledger append remains NOT AUTHORIZED.
-   No implementation, DB/runtime, permission or production authority is created.

The report itself is evidence only; it is not an approval or authorization.
